"""Probe the newest PT additions (Sem Lero-Lero families)."""

from false_alarm_check import flags  # noqa

POS = [
    "Ao longo deste artigo, vamos entender os três erros comuns.",
    "Confira a seguir os horários atualizados.",
    "Agora que você já sabe o básico, pratique.",
    "Apesar dos desafios, o projeto avançou bem este trimestre.",
    "Diante de tudo isso, resta revisar o contrato.",
    "E isso é só o começo da temporada.",
    "Fica claro que a decisão foi apressada.",
    "Não restam dúvidas de que o prazo aperta.",
    "Acredita-se que a medida entre em vigor no ano que vem.",
    "Dados revelam queda no custo médio da operação.",
    "É consenso que a reunião foi longa.",
    "Está comprovado que o filtro vaza sob pressão.",
    "Estima-se que a obra termine em março.",
    "Números mostram alta no atendimento pelo aplicativo.",
    "Pesquisadores afirmam que o composto é estável.",
    "Segundo especialistas, o melhor momento é agora.",
    "A ferramenta é uma grande aliado do time fiscal.",
    "Não faltam motivos para trocar de fornecedor.",
    "A solução ideal depende do tamanho do estoque.",
    "O novo format traz inúmeros benefícios.",
    "A empresa veio para revolucionar o setor de entregas.",
    "É verdadeiro testemunho do empenho da equipe.",
    "A marca reforça seu compromisso com a sustentabilidade.",
    "O acordo marca um novo capítulo na parceria.",
    "Nasceu com a missão de simplificar a folha de pagamento.",
    "Presença obrigatória em qualquer coleção que se preze.",
    "A edição é verdadeira joia do catálogo.",
    "Estaremos enviando a documentação amanhã.",
    "Vamos estar disponibilizando o relatório até sexta.",
    "Vem ganhando destaque entre os produtores da região.",
    "A reforma otimizou o layout, ampliando a área útil.",
    "O time melhorou o fluxo, garantindo entregas no prazo.",
    "O relatório classifica o produto, quando deveria medir o uso real.",
    "A chave para o sucesso está na rotina de revisão.",
    "Não apenas reduz custo, como também reduz o retrabalho.",
    "O que antes era manual, hoje é automático.",
    "Quando falamos de clima, estamos falando de saúde pública.",
    "Não se trata apenas de preço, mas de garantia.",
]

# "grande aliado" e "sabemos que" são pistas de estilo das listas medidas:
# ocorrem em fala coloquial, e a marca é aceita como sinal, não como prova.
SOFT_NEG = [
    "Meu primo é um grande aliado nos churrascos de domingo.",
    "Sabemos que a padaria fecha cedo na sexta.",
]
NEG = [
    "Segundo o dono, a loja abre às oito.",
    "O vendedor mostrou números na planilha ontem à tarde.",
    "Resolvemos a conta e fomos embora cedo.",
]

ok = True
for t in POS:
    a = flags("dist/ClicheSans.ttf", t)[0]
    good = a > 0
    ok = ok and good
    print(f"POS {a:>3} {'ok' if good else 'FAIL'}  {t}")
for t in SOFT_NEG:
    a = flags("dist/ClicheSans.ttf", t)[0]
    ok = ok and a > 0
    print(f"SOFT {a:>3} accepted  {t}")
for t in NEG:
    a = flags("dist/ClicheSans.ttf", t)[0]
    good = a == 0
    ok = ok and good
    print(f"NEG {a:>3} {'ok' if good else 'FAIL'}  {t}")
print("ALL OK" if ok else "FAILED")
