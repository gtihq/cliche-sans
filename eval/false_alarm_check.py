"""Larger false-alarm sweep with ordinary Brazilian human text."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from shaping_check import flags  # reuse the shaping helper

NEG = [
    "Hoje acordei cedo e fui caminhar no parque antes do trabalho.",
    "A padaria da esquina fechou mais cedo na sexta-feira passada.",
    "Meu irmão comprou um carro usado e está todo orgulhoso.",
    "A reunião de equipe foi adiada para a próxima semana.",
    "Comprei frutas, verduras e um quilo de café na feira.",
    "O time de futebol do bairro empatou em dois a dois ontem.",
    "A professora pediu para lermos o capítulo três até sexta.",
    "Choveu a manhã toda, então ficamos em casa jogando baralho.",
    "O dentista disse que a cárie pequena não precisa de tratamento ainda.",
    "Minha vizinha adotou dois gatinhos que apareceram no quintal dela.",
    "A estrada para a serra foi reaberta depois do deslizamento.",
    "Terminei o curso de massagem no fim do ano passado.",
    "O micro-ondas quebrou de novo, acho que vou trocar de vez.",
    "Nas férias vamos visitar meus tios no interior de Minas.",
    "O eletricista passou de manhã e resolveu o problema do chuveiro.",
    "A criançada passou a tarde correndo atrás do cachorro no quintal.",
    "Comprei um livro usado na feira de trocas do bairro.",
    "O ônibus atrasou quarenta minutos e perdi o começo da aula.",
    "A empada da lanchonete nova está muito boa, recomendo.",
    "Vou trocar a borracha da porta antes do inverno chegar.",
    "O vizinho do terceiro andar aprendeu violão no ano passado.",
    "A farmácia da rua de cima não abre aos domingos.",
    "Meu pai consertou a torneira sozinho no sábado à tarde.",
    "A feira de artesanato da praça acontece todo segundo domingo.",
    "O time feminino de vôlei classificou em primeiro lugar no estadual.",
    "Fiz bolo de cenoura com cobertura de chocolate para o café.",
    "O cachorro do meu primo aprendeu a dar a pata em uma semana.",
    "A linha do metrô fechou para manutenção no fim de semana.",
    "Comprei remédio para gripe e vitamina C na farmácia.",
    "A turma do fundamental organizou uma gincana na quadra da escola.",
    "Não é difícil aprender a cozinhar com prática constante.",
    "Isso não é problema nenhum, consertamos em dez minutos.",
]

total = 0
hits = []
for t in NEG:
    n, names = flags("dist/ClicheSans.ttf", t)
    if n:
        hits.append((t, n, names))
    total += n
print("false-flagged sentences:", len(hits), "of", len(NEG))
for t, n, names in hits:
    print(" ", n, t)
    print("   ", " ".join(names))
