"""Check that the compiled ss01-ss03 scorers reproduce the Python scores."""

import json
import sys
from pathlib import Path

import uharfbuzz as hb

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


def py_score(text):
    counts = vectorizer.transform([clean(text)]).toarray()[0]
    return sum(weights[n] * int(c) for n, c in zip(weights, counts) if c)


blob = hb.Blob.from_file_path("dist/ClicheSans.ttf")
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
    with_feature = sum(gp.x_advance for gp in buf.glyph_positions)
    return with_feature - base


TESTS = AI_TEXTS[:4] + HUMAN_TEXTS[:4]
ok = True
for t in TESTS:
    expected = py_score(t)
    for tag in ("ss01", "ss03"):
        got = hb_advance(t, tag)
        match = abs(got - expected) <= 1
        ok = ok and match
        if not match or tag == "ss03":
            print(f"{tag} py={expected:>8} hb={got:>8} {'ok' if match else 'MISMATCH'}  {t[:50]}")
print("all match" if ok else "FAILED")
