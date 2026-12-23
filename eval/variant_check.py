"""Per-language variant checks: each font flags its own language only."""

import uharfbuzz as hb


def flags(path, text):
    blob = hb.Blob.from_file_path(path)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": True})
    names = [font.glyph_to_string(gi.codepoint) for gi in buf.glyph_infos]
    return sum(1 for n in names if n.endswith(".flag"))


ALL = "dist/ClicheSans.ttf"
BR = "dist/ClicheSans-BR.ttf"
EN = "dist/ClicheSans-EN.ttf"

PT_POS = [
    "A verdade é que ninguém leu o relatório.",
    "Não é apenas uma ferramenta, é um hábito.",
    "Não é sobre produtividade, é sobre presença.",
    "Mais do que um método, é um hábito.",
    "Não é apenas rápido, mas também confiável.",
    "Não existe erro, existe aprendizado.",
    "Vale ressaltar que o prazo aperta.",
    "Faz-se necessário revisar o contrato.",
    "Não é à toa que o time cresceu.",
    "Cabe destacar que o processo mudou.",
]
EN_POS = [
    "Let that sink in.",
    "Here's the thing: nobody reads the report.",
    "It's not just a tool, it's a habit.",
    "You don't need more meetings, you need focus.",
]
NEG = [
    "Hoje vou ao mercado comprar pão e queijo.",
    "Today I bought bread and cheese at the market.",
]

ok = True
for t in PT_POS:
    a, b, e = flags(ALL, t), flags(BR, t), flags(EN, t)
    good = a > 0 and b > 0 and e == 0
    ok = ok and good
    print(f"PT all={a:>3} br={b:>3} en={e:>3} {'ok' if good else 'FAIL'}  {t}")
for t in EN_POS:
    a, b, e = flags(ALL, t), flags(BR, t), flags(EN, t)
    good = a > 0 and e > 0 and b == 0
    ok = ok and good
    print(f"EN all={a:>3} br={b:>3} en={e:>3} {'ok' if good else 'FAIL'}  {t}")
for t in NEG:
    a, b, e = flags(ALL, t), flags(BR, t), flags(EN, t)
    good = a == 0 and b == 0 and e == 0
    ok = ok and good
    print(f"NEG all={a:>3} br={b:>3} en={e:>3} {'ok' if good else 'FAIL'}  {t}")
print("ALL OK" if ok else "FAILED")
