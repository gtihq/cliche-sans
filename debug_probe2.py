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


for t in [
    "No es solo una herramienta, es un hábito.",
    "No es solo rápido, sino constante.",
    "La verdad es que nadie leyó el informe.",
]:
    print("ES :", flags(r"C:\Users\Gio\Documents\Projetos\cliche-sans\dist\ClicheSans-ES.ttf", t), t)
    print("ALL:", flags(r"C:\Users\Gio\Documents\Projetos\cliche-sans\dist\ClicheSans.ttf", t), t)
