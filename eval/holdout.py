"""Held-out hand-written evaluation for the PT scorer."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path("training").resolve()))
from corpus import clean  # noqa: E402
from holdout import AI_TEXTS, HUMAN_TEXTS  # noqa: E402

from sklearn.feature_extraction.text import CountVectorizer  # noqa: E402

model = json.loads(Path("source/model.json").read_text(encoding="utf-8"))
weights = model["weights"]
vectorizer = CountVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 6),
    lowercase=False,
    vocabulary={n: i for i, n in enumerate(weights)},
)


def score(text):
    counts = vectorizer.transform([clean(text)]).toarray()[0]
    return sum(weights[n] * int(c) for n, c in zip(weights, counts) if c)


# Top learned signals.
top_pos = sorted(weights.items(), key=lambda kv: -kv[1])[:25]
top_neg = sorted(weights.items(), key=lambda kv: kv[1])[:25]
print("strongest AI weights:", [f"{k!r}:{v}" for k, v in top_pos])
print("strongest human weights:", [f"{k!r}:{v}" for k, v in top_neg])

print()
print("Held-out AI passages:")
for t in AI_TEXTS:
    s = score(t)
    print(f"  {s:>8}  {'FLAG' if s >= model['rankCutoff'] else 'miss'}  {t[:60]}...")
print("Held-out human passages:")
for t in HUMAN_TEXTS:
    s = score(t)
    print(f"  {s:>8}  {'FLAG' if s >= model['rankCutoff'] else 'pass'}  {t[:60]}...")
