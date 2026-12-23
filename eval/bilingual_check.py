"""Bilingual shaping checks: English and Brazilian Portuguese."""

import uharfbuzz as hb

blob = hb.Blob.from_file_path("dist/ClicheSans.ttf")
face = hb.Face(blob)
font = hb.Font(face)


def flags(text):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": True})
    names = [font.glyph_to_string(gi.codepoint) for gi in buf.glyph_infos]
    return sum(1 for n in names if n.endswith(".flag"))


POS = [
    # English
    "Let that sink in.",
    "Here's the thing: nobody reads the report.",
    "In today's rapidly evolving landscape, teams must adapt.",
    "It's not just a tool, it's a habit.",
    "Let's dive into the intricacies of the topic.",
    "The best part? It works offline.",
    # Portuguese
    "A verdade é que ninguém leu o relatório.",
    "Não é apenas uma ferramenta, é um hábito.",
    "O pulo do gato é a disciplina.",
    "Turbine seus resultados com três hábitos simples.",
]
NEG = [
    "Today I bought bread and cheese at the market.",
    "The library closes at nine tonight.",
    "My grandmother bakes corn cake on the wood stove.",
    "Hoje vou ao mercado comprar pão e queijo.",
    "A biblioteca municipal abre amanhã à noite.",
]

ok = True
for t in POS:
    n = flags(t)
    ok = ok and n > 0
    print(f"POS {n:>3}  {t}")
for t in NEG:
    n = flags(t)
    ok = ok and n == 0
    print(f"NEG {n:>3}  {t}")
print("ALL OK" if ok else "FAILED")
