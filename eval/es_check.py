"""Spanish shaping checks for the ES variant."""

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


POS = [
    "La verdad es que nadie leyó el informe.",
    "No es solo una herramienta, es un hábito.",
    "No se trata de velocidad, sino de constancia.",
    "Es importante destacar que el plazo se acorta.",
    "Cabe resaltar que el proceso cambió.",
    "En un mundo cada vez más conectado, aprender rápido es vital.",
    "Desbloquea todo el potencial de tu equipo.",
    "Sumérgete en los entresijos del oficio.",
    "Prepárate: esto cambia todo el trimestre.",
    "¡Por supuesto! Aquí está el resumen.",
    "Espero que este correo te encuentre bien.",
    "Los números hablan por sí solos.",
]
NEG = [
    "Hoy voy al mercado a comprar pan y queso.",
    "La biblioteca municipal abre mañana por la noche.",
    "No es fácil decir adiós a quien amamos.",
    "Mi abuela prepara tortilla en la cocina de leña.",
]

ok = True
for t in POS:
    a = flags("dist/ClicheSans-ES.ttf", t)
    f = flags("dist/ClicheSans.ttf", t)
    good = a > 0 and f > 0
    ok = ok and good
    print(f"POS es={a:>3} all={f:>3} {'ok' if good else 'FAIL'}  {t}")
for t in NEG:
    a = flags("dist/ClicheSans-ES.ttf", t)
    f = flags("dist/ClicheSans.ttf", t)
    good = a == 0 and f == 0
    ok = ok and good
    print(f"NEG es={a:>3} all={f:>3} {'ok' if good else 'FAIL'}  {t}")
print("ALL OK" if ok else "FAILED")
