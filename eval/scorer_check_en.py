"""Check the compiled English scorer against the Python model."""

import json
import sys
from pathlib import Path

import uharfbuzz as hb

sys.path.insert(0, str(Path("training").resolve()))
from corpus_en import clean  # noqa: E402
from holdout_en import AI_TEXTS, HUMAN_TEXTS  # noqa: E402

from sklearn.feature_extraction.text import CountVectorizer  # noqa: E402

model = json.loads(Path("source/model-en.json").read_text(encoding="utf-8"))
weights = model["weights"]
vectorizer = CountVectorizer(
    analyzer="char_wb",
    ngram_range=(2, 6),
    lowercase=False,
    vocabulary={n: i for i, n in enumerate(weights)},
)


def py_score(text):
    counts = vectorizer.transform([clean(text)]).toarray()[0]
    return sum(weights[n] * int(c) for n, c in zip(weights, counts) if c)


blob = hb.Blob.from_file_path("dist/ClicheSans-EN.ttf")
face = hb.Face(blob)
font = hb.Font(face)


def hb_advance(text, feature):
    buf = hb.Buffer()
    buf.add_str(" " + clean(text) + " ")
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": 0, feature: 0})
    base = sum(gp.x_advance for gp in buf.glyph_positions)
    buf = hb.Buffer()
    buf.add_str(" " + clean(text) + " ")
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": 0, feature: 1})
    return sum(gp.x_advance for gp in buf.glyph_positions) - base


print("Holdout passages (rank cutoff", model["rankCutoff"], "):")
ok = True
for t in AI_TEXTS:
    s = py_score(t)
    h = hb_advance(t, "ss03")
    match = abs(s - h) <= 1
    ok = ok and match and s >= model["rankCutoff"]
    print(f"  py={s:>8} hb={h:>8} {'FLAG' if s >= model['rankCutoff'] else 'miss'} {t[:45]}")
for t in HUMAN_TEXTS:
    s = py_score(t)
    h = hb_advance(t, "ss03")
    match = abs(s - h) <= 1
    ok = ok and match and s < model["rankCutoff"]
    print(f"  py={s:>8} hb={h:>8} {'FLAG' if s >= model['rankCutoff'] else 'pass'} {t[:45]}")
print("ALL OK" if ok else "FAILED")
