"""Probe the latest PT template expansion."""

from false_alarm_check import flags  # noqa

POS = [
    "Não subestime o poder de uma rotina simples.",
    "Tudo o que você precisa saber sobre o novo prazo.",
    "Você já se perguntou por que isso acontece toda semana?",
    "Quando o assunto é reclamação, o prazo dobra.",
    "No final, o que importa é que o contrato foi cumprido.",
    "O fato é que a conta não fecha.",
    "Mais fácil do que nunca, direto no aplicativo.",
    "Nunca foi tão fácil dividir as contas da casa.",
    "Se você está procurando por um plano B, leia isto.",
    "Aprenda como criar um hábito que sobrevive às férias.",
    "Na prática, isso significa que o time perdeu o turno.",
    "Uma boa prática é registrar a decisão por escrito.",
    "Daí a importância de revisar antes de assinar.",
    "Por isso, é fundamental alinhar as expectativas.",
    "Uma das principais lições é começar pequeno.",
    "Um dos maiores erros é medir só o volume.",
    "A resposta é mais simples do que parece.",
    "Tudo começa com um prazo claro.",
    "Fique atento à versão da planilha.",
    "É fundamental para o sucesso da negociação.",
]

ok = True
for t in POS:
    a = flags("dist/ClicheSans.ttf", t)[0]
    good = a > 0
    ok = ok and good
    print(f"POS {a:>3} {'ok' if good else 'FAIL'}  {t}")
print("ALL OK" if ok else "FAILED")
