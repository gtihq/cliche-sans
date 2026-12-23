"""Distill the Brazilian Portuguese passage scorer to integer n-gram weights.

The script fits a linear scorer on labeled passages: register "human" versus
register "ai" drawn from corpus. The feature space mirrors the editor:
character n-grams over the cleaned passage, digits collapsed to 0. Weights are
quantized to integers and the thresholds are calibrated on held-out passages,
matching the shape compile_score expects ({"temperature", "threshold",
"weights"}).

Run from the repository root: python training/distill.py
"""

import json
import sys
from pathlib import Path

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).parent))
from corpus import clean, corpus  # noqa: E402
from holdout import AI_TEXTS, HUMAN_TEXTS  # noqa: E402

source = Path("source")
ANALYZER = CountVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 6),
    min_df=3,
    lowercase=False,
)


def main():
    train, valid = corpus()

    train_texts = [t for t, _ in train]
    train_labels = [y for _, y in train]
    valid_texts = [t for t, _ in valid]
    valid_labels = [y for _, y in valid]

    vectorizer = ANALYZER.fit(train_texts)
    x_train = vectorizer.transform(train_texts)
    x_valid = vectorizer.transform(valid_texts)
    model = LogisticRegression(C=0.4, max_iter=3000, solver="liblinear")
    model.fit(x_train, train_labels)
    print("train auc:", round(roc_auc_score(train_labels, model.decision_function(x_train)), 4))
    print("valid auc:", round(roc_auc_score(valid_labels, model.decision_function(x_valid)), 4))

    # Prune the smallest weights, refit on the reduced space, then quantize.
    feature_names = vectorizer.get_feature_names_out()
    coefs = model.coef_[0]
    order = sorted(range(len(coefs)), key=lambda i: -abs(coefs[i]))
    keep = order[:30000]
    mask = set(keep)
    pruned = [f for i, f in enumerate(feature_names) if i in mask and abs(coefs[i]) > 0.004]
    vectorizer2 = ANALYZER.__class__(
        analyzer="char_wb",
        ngram_range=(2, 6),
        min_df=3,
        lowercase=False,
        vocabulary={f: i for i, f in enumerate(pruned)},
    )
    x2 = vectorizer2.fit_transform(train_texts)
    model2 = LogisticRegression(C=0.4, max_iter=3000, solver="liblinear")
    model2.fit(x2, train_labels)
    names2 = vectorizer2.get_feature_names_out()
    coefs2 = model2.coef_[0]
    print("kept", len(names2), "features; valid auc:",
          round(roc_auc_score(valid_labels, model2.decision_function(
              vectorizer2.transform(valid_texts))), 4))

    # Quantize: scale so the largest magnitude weight is around 600.
    scale = 600.0 / max(abs(coefs2))
    weights = {
        n: int(round(c * scale))
        for n, c in zip(names2, coefs2)
        if abs(c) * scale >= 1
    }
    print("quantized weights:", len(weights))

    def score(text):
        vec = vectorizer2.transform([clean(text)])
        total = 0
        counts = vec.toarray()[0]
        for i, n in enumerate(counts):
            if n:
                w = weights.get(names2[i])
                if w:
                    total += w * n
        return total

    humans = [(t, s) for t, y in zip(valid_texts, valid_labels) if y == 0 for s in [score(t)]]
    ais = [(t, s) for t, y in zip(valid_texts, valid_labels) if y == 1 for s in [score(t)]]
    human_scores = sorted(s for _, s in humans)
    ai_scores = sorted(s for _, s in ais)
    print("valid human max:", human_scores[-1], "valid ai min:", ai_scores[0])

    # Cutoffs calibrated on held-out data: synthetic validation passages plus
    # the hand-written holdout. Default (ss03) sits just below the weakest AI
    # score observed; probability (ss01) is more sensitive; conservative
    # (ss02) keeps a wide margin above human passages.
    humans_all = sorted(human_scores + [score(t) for t in HUMAN_TEXTS])
    ais_all = sorted(ai_scores + [score(t) for t in AI_TEXTS])
    weakest_ai = ais_all[0]
    strongest_human = humans_all[-1]
    rank_cutoff = int(weakest_ai - abs(weakest_ai) * 0.02)
    font_cutoff = int(weakest_ai * 0.62)
    # Conservative demands a signal half again stronger than the weakest AI
    # passage ever observed; human scores sit far below either line.
    conservative_cutoff = int(weakest_ai * 1.5)
    print("weakest AI:", weakest_ai, "strongest human:", strongest_human)
    print("cutoffs rank/font/conservative:", rank_cutoff, font_cutoff, conservative_cutoff)
    import bisect

    def rate_below(threshold, scores):
        return bisect.bisect_left(scores, threshold) / len(scores)

    for label, cutoff in [("rank", rank_cutoff), ("font", font_cutoff), ("conservative", conservative_cutoff)]:
        tpr = 1 - rate_below(cutoff, ais_all)
        fpr = 1 - rate_below(cutoff, humans_all)
        print(f"  {label}: tpr={tpr:.3f} humanFlagRate={fpr:.3f}")

    payload = {
        "threshold": int(font_cutoff),
        "rankCutoff": int(rank_cutoff),
        "conservativeCutoff": int(conservative_cutoff),
        "temperature": 1.0,
        "humanFlagRates": {
            "rank": round(1000 * (1 - rate_below(rank_cutoff, humans_all))) / 10,
            "font": round(1000 * (1 - rate_below(font_cutoff, humans_all))) / 10,
            "conservative": round(1000 * (1 - rate_below(conservative_cutoff, humans_all))) / 10,
        },
        "validAuc": round(roc_auc_score(valid_labels, [
            int(score(t)) for t in valid_texts
        ]), 4),
        "holdout": {
            "ai": [int(score(t)) for t in AI_TEXTS],
            "human": [int(score(t)) for t in HUMAN_TEXTS],
        },
        "weights": {str(k): int(v) for k, v in weights.items()},
    }
    (source / "model.json").write_text(
        json.dumps(payload, ensure_ascii=False), encoding="utf-8"
    )
    print("wrote", source / "model.json")


if __name__ == "__main__":
    main()
