"""False-alarm probe for the newest additions."""

from false_alarm_check import flags  # noqa

NEW_NEG = [
    "Esse sofá é ideal para apartamentos pequenos.",
    "O sapato é perfeito para corridas longas no asfalto.",
    "Compramos um aparelho de som verdadeiro pesadão, uso desde os anos noventa.",
    "Fica tranquilo que o bolo assa em quarenta minutos.",
    "A chuva muda tudo no plano do fim de semana.",
    "Ele insistiu em pagar, garantindo a conta do almoço.",
    "O carro novo é bom, o antigo entregava demais problemas.",
    "Confia no processo da receita: primeiro o fermento, depois a farinha.",
    "Reclamou da entrega, dizendo que o pacote chegou molhado.",
    "A loja vende ingresso por tempo limitado na bilheteria física.",
    "Fazemos trabalho humanizado com animais de rua todo domingo.",
    "Falei com a gerente e resolvi tudo simples assim.",
    "Segredo da receita da vó: bata a clara em neve.",
    "O time ficou tranquilo depois do gol no fim do jogo.",
]

total = 0
hits = []
for t in NEW_NEG:
    n, _ = flags("dist/ClicheSans.ttf", t)
    if n:
        hits.append((t, n, _))
    total += n
print("false-flagged:", len(hits), "of", len(NEW_NEG))
for t, n, names in hits:
    print(" ", n, t)
