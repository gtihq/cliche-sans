"""Shaping sanity checks for the PT build."""

import uharfbuzz as hb


def flags(font_path, text):
    blob = hb.Blob.from_file_path(font_path)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"calt": True})
    names = [font.glyph_to_string(gi.codepoint) for gi in buf.glyph_infos]
    return sum(1 for n in names if n.endswith(".flag")), names


POS = [
    "A verdade é que ninguém leu o relatório.",
    "Prepare-se: isso muda tudo.",
    "Imagine só: uma cidade onde ninguém dirige.",
    "Isso é um divisor de águas para o setor.",
    "Não é apenas uma ferramenta, é um hábito.",
    "Você não precisa de mais recursos, você precisa de foco.",
    "O pulo do gato é a disciplina.",
    "No fim das contas, todos queremos clareza.",
    "Aqui está a pedra angular do projeto.",
    "Vale ressaltar que o prazo aperta.",
    "Em um mundo cada vez mais conectado, aprender rápido é vital.",
    "Turbine seus resultados com três hábitos simples.",
    "A abordagem holística contempla todas as áreas.",
    "Ele veio para ficar.",
    "Não é exagero dizer que o mercado mudou.",
    "Deixe-me ser claro: o plano falhou.",
]

NEG = [
    "Hoje vou ao mercado comprar pão e queijo.",
    "A biblioteca municipal abre amanhã à noite.",
    "Não é fácil dizer adeus a quem amamos.",
    "Minha avó faz bolo de milho no fogão a lenha.",
    "O bairro ganhou uma praça nova no ano passado.",
    "Ele chegou atrasado porque perdeu o ônibus.",
    "A receita pede dois ovos e uma xícara de farinha.",
    "Estudamos algoritmos de ordenação na aula de hoje.",
    "Choveu durante a partida, mas o jogo continuou.",
    "Comprei um par de tênis novo ontem.",
    "Não é apenas caro, também é frágil.",
    "Isso não é o que eu pedi.",
]

total_pos = 0
missed = []
for t in POS:
    n, _ = flags("dist/ClicheSans.ttf", t)
    total_pos += n
    if n == 0:
        missed.append(t)
print("positives flagged:", total_pos, "/", len(POS))
print("missed:", missed)

false = []
for t in NEG:
    n, _ = flags("dist/ClicheSans.ttf", t)
    if n:
        false.append((t, n, _))
print("false alarms:", len(false))
for t, n, names in false:
    print("  ", n, t)
    print("   ", " ".join(names))
