import uharfbuzz as hb

blob = hb.Blob.from_file_path(r"C:\Users\Gio\Documents\ai-site\public\cliche-sans\ClicheSans.woff2")
face = hb.Face(blob)
font = hb.Font(face)


def flags(text):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": True})
    names = [font.glyph_to_string(gi.codepoint) for gi in buf.glyph_infos]
    return sum(1 for n in names if n.endswith(".flag"))


for t in [
    'as estruturas ("no es solo X, es Y")',
    '"no es solo X, es Y"',
    'no es solo X, es Y',
    'no es solo X, es Y.',
    'No es solo una herramienta, es un hábito.',
    'no es solo esto, es aquello',
    'no es solo isso, es aquilo',
]:
    print(flags(t), repr(t))
