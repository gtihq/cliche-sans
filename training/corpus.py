"""Labeled Brazilian Portuguese passage bank for the PT scorer distillation.

Every topic appears in two registers with the same subject vocabulary:
"human" (ordinary writing) and "ai" (machine-style prose: connective openers,
stock collocations, balanced-summary closers). Sampling passages from one
topic's register pair forces the scorer to separate style, not subject.
"""

TOPICS = {
    "padaria": (
        [
            "A padaria da esquina trocou de dono e o pão ficou diferente.",
            "Comprei café e pão na padaria antes das sete, sem fila hoje.",
            "O forno da padaria queimou e voltaram ao pão de forma por um tempo.",
        ],
        [
            "A padaria do bairro viveu uma transformação completa, elevando a experiência do cliente a um novo patamar.",
            "Vale ressaltar que o segredo do sucesso da padaria está em cultivar uma cultura de melhoria contínua.",
            "Em um cenário cada vez mais competitivo, a padaria que entende o cliente sai na frente.",
        ],
    ),
    "feira": (
        [
            "Na feira comprei frutas, verduras e um quilo de café.",
            "O feirante da banca dez já sabe o que eu levo toda semana.",
            "Os preços da feira subiram, mas o tomate ainda compensa.",
        ],
        [
            "A feira representa muito mais que compras: é um ecossistema vivo de conexões e oportunidades.",
            "Em um mundo cada vez mais dinâmico, o comércio da feira precisa se reinventar para crescer de forma sustentável.",
            "Desbloqueie todo o potencial da sua ida à feira com planejamento e decisões baseadas em dados.",
        ],
    ),
    "transporte": (
        [
            "O ônibus atrasou quarenta minutos e perdi o começo da aula.",
            "A linha nova do bairro resolveu a fila da estação de manhã.",
            "Peguei carona com o vizinho porque o metrô fechou para manutenção.",
        ],
        [
            "A mobilidade urbana exige uma abordagem holística que integra transporte, tecnologia e cidadania.",
            "Não é apenas um problema de atraso: é uma questão de qualidade de vida e respeito pelo tempo das pessoas.",
            "Em um mundo hiperconectado, transformar o transporte público é transformar a jornada de milhões.",
        ],
    ),
    "clima": (
        [
            "Choveu a manhã toda e cancelamos a ida à praia.",
            "O frio voltou de repente e ninguém trouxe casaco.",
            "O vento derrubou um galho na rua e o vizinho cortou antes que caísse no carro.",
        ],
        [
            "Em um mundo de mudanças constantes, entender o clima deixou de ser conversa de elevador para virar questão estratégica.",
            "A verdade é que pequenos gestos diários fazem a diferença no impacto que temos sobre o planeta.",
            "Vale ressaltar que a sustentabilidade entrou na pauta de decisão de governos, empresas e famílias.",
        ],
    ),
    "futebol": (
        [
            "O time do bairro empatou em dois a dois e a torcida reclamou do árbitro.",
            "O goleiro pegou um pênalti nos acréscimos e o jogo virou festa.",
            "Treino de terça mudou para quinta porque o campo estava alagado.",
        ],
        [
            "Em um cenário competitivo, o segredo do sucesso da equipe está em transformar dados em decisões dentro de campo.",
            "O pulo do gato da campanha foi cultivar uma mentalidade de crescimento desde a base.",
            "Em suma, os números falam por si: o aproveitamento dobrou depois da mudança de processo.",
        ],
    ),
    "escola": (
        [
            "A professora pediu o capítulo três para sexta e uma lista de exercícios.",
            "Perdi a aula de hoje e pedi os apontamentos para a colega.",
            "A feira de ciência da escola fica no pátio no fim do mês.",
        ],
        [
            "A educação é a pedra angular de qualquer sociedade que deseja crescer de forma sustentável.",
            "Neste artigo, vamos explorar como métodos ativos transformam a sala de aula em um espaço de colaboração.",
            "É fundamental destacar que aprender a aprender é a competência central do século.",
        ],
    ),
    "trabalho": (
        [
            "A reunião de equipe foi adiada para a próxima terça.",
            "Terminei o relatório do mês antes do prazo, sobrou tempo para o café.",
            "Troquei de setor em março e o trabalho ficou mais tranquilo.",
        ],
        [
            "A produtividade real nasce da clareza de prioridades: comece hoje, meça sempre, aprenda rápido.",
            "Prepare-se para dar o próximo passo na sua carreira com as competências que o mercado valoriza.",
            "Em última análise, quem documenta o processo dorme tranquilo em época de férias.",
        ],
    ),
    "tecnologia": (
        [
            "O celular novo demorou para configurar, mas ficou tudo certo.",
            "Levei o notebook para manutenção; o problema era o cooler sujo.",
            "Desinstalei os aplicativos que não uso e o celular ficou mais rápido.",
        ],
        [
            "Em um mundo cada vez mais conectado, a tecnologia de ponta é meio, não fim: o foco deve estar nas pessoas.",
            "Desbloqueie todo o potencial dos seus dispositivos com insights práticos e configurações inteligentes.",
            "É crucial notar que a segurança digital não é apenas uma exigência técnica, mas um pilar de confiança.",
        ],
    ),
    "comida": (
        [
            "Fiz bolo de cenoura com cobertura e sobrou uma fatia.",
            "A feijoada de domingo rendeu o suficiente para a semana.",
            "A receita da minha avó leva pouco açúcar e fica melhor assim.",
        ],
        [
            "A gastronomia vai muito além do prato: é cultura, memória e conexão em cada detalhe.",
            "Em um cenário dinâmico, transformar a cozinha em experiência completa é o que fideliza o cliente.",
            "A beleza disso está na simplicidade: ingredientes certos, técnica clara e resultado consistente.",
        ],
    ),
    "saude": (
        [
            "Fui ao médico de rotina e os exames vieram dentro da faixa.",
            "A fisioterapia do joelho já está na terceira semana e melhorou.",
            "Comecei a dormir mais cedo e sinto a diferença no dia.",
        ],
        [
            "Cuidar da saúde não é apenas uma escolha individual: é um investimento em qualidade de vida.",
            "Em um mundo que não para, pausas estratégicas são parte do trabalho, não exceção.",
            "Em síntese, o equilíbrio entre corpo e mente é o alicerce de uma vida produtiva.",
        ],
    ),
    "viagem": (
        [
            "Marcamos a viagem para o litoral no mês que vem, falta só o hotel.",
            "A estrada para a serra reabriu depois de três dias fechada.",
            "Comprei passagem na terça e saiu mais barato que no fim de semana.",
        ],
        [
            "Viajar é mais que conhecer lugares: é uma jornada de transformação pessoal.",
            "Em um mundo globalizado, planejar a viagem com dados confiáveis transforma cada roteiro em experiência completa.",
            "O segredo está em abraçar o novo e transformar cada destino em oportunidade de crescimento.",
        ],
    ),
    "casa": (
        [
            "Instalei prateleiras na cozinha e o nível deixou tudo reto.",
            "Trocamos a fechadura da entrada e a chave nova é mais segura.",
            "O vazamento do telhado resolveu com dois dias de obra.",
        ],
        [
            "Transformar a casa exige uma visão integrada que contemple função, conforto e estética.",
            "Em um cenário cada vez mais exigente, cada detalhe do lar contribui para a experiência de morar.",
            "A espinha dorsal de uma reforma bem-sucedida é o planejamento feito com dados e com escuta.",
        ],
    ),
    "pets": (
        [
            "O gato do vizinho dorme no meu parapeito desde a mudança.",
            "Levei a cadela ao veterinário e a vacina estava em dia.",
            "Adotei um gatinho que apareceu no quintal durante a chuva.",
        ],
        [
            "Adotar um pet é embarcar em uma jornada de conexão genuína e transformação mútua.",
            "Em um mundo cada vez mais consciente, o bem-estar animal virou pauta central do consumo.",
            "O takeaway é simples: cuidado, rotina e afeto formam a base da convivência.",
        ],
    ),
    "leitura": (
        [
            "Terminei o livro em três dias e emprestei para a irmã.",
            "A banca da esquina tem romances usados por cinco reais.",
            "Comecei a ler na fila do ônibus e rende um capítulo por dia.",
        ],
        [
            "A leitura é um divisor de águas: transforma a forma como enxergamos o mundo e as pessoas.",
            "Em um mundo de excesso de informação, escolher bem o que ler é competência central.",
            "Imagine só o potencial de uma rotina de quinze minutos de leitura diária.",
        ],
    ),
    "musica": (
        [
            "A banda da esquina ensaia no quintal de alguém toda quinta.",
            "Aprendi quatro acordes no violão e já toco a música que gosto.",
            "O show do parque foi adiado por causa da chuva.",
        ],
        [
            "A música é uma ponte entre culturas e uma fonte inesgotável de inspiração.",
            "Em um cenário digital, o segredo está em transformar cada apresentação em experiência memorável.",
            "Em suma, tocar um instrumento é investir em disciplina, criatividade e conexão.",
        ],
    ),
    "compras": (
        [
            "Comprei tênis novo para correr; precisava de um número maior.",
            "O mercado da esquina trocou as caixas e a fila anda mais rápido.",
            "Achei o mesmo produto por menos na loja da outra rua.",
        ],
        [
            "Em um cenário competitivo, fique à frente da concorrência entendendo o que o cliente realmente valoriza.",
            "Tome decisões baseadas em dados e transforme cada compra em investimento inteligente.",
            "A experiência de compra precisa ser fluida em todos os pontos de contato.",
        ],
    ),
    "dinheiro": (
        [
            "Comecei a anotar os gastos no caderno e fechei o mês no positivo.",
            "Cortei duas assinaturas que não usava e sobrou para a poupança.",
            "Paguei a fatura inteira e evitei os juros do cartão.",
        ],
        [
            "Em um mundo cada vez mais digital, a educação financeira é a pedra angular da liberdade.",
            "Turbine seus resultados com decisões baseadas em dados e planejamento consistente.",
            "Em última análise, pequenos hábitos diários compõem resultados extraordinários no longo prazo.",
        ],
    ),
    "esporte": (
        [
            "Comecei a correr duas vezes na semana e o fôlego melhorou.",
            "A aula de natação de sábado tem fila de espera desde o ano passado.",
            "O treino de musculação da segunda é o mais cheio da academia.",
        ],
        [
            "Prepare-se para transformar a sua rotina com uma abordagem holística de movimento e descanso.",
            "Em um mundo acelerado, o esporte deixou de ser lazer para virar estratégia de saúde.",
            "Impulsione os seus resultados com consistência, método e acompanhamento próximo.",
        ],
    ),
    "plantas": (
        [
            "Plantamos manjericão e hortelã em vasos na janela da cozinha.",
            "O cacto precisou de um vaso maior; as raízes estavam apertadas.",
            "Reguei as mudas de manhã e à noite, conforme a instrução da banca.",
        ],
        [
            "Cultivar plantas em casa é uma jornada de paciência, conexão e recompensa.",
            "Em um mundo urbano, trazem vida, ar puro e uma dose diária de natureza.",
            "A beleza disso está em transformar pequenos gestos em um ambiente mais saudável.",
        ],
    ),
    "familia": (
        [
            "Minha irmã veio almoçar no domingo e a casa ficou barulhenta.",
            "Liguei para minha avó e ela contou histórias da infância dela.",
            "O aniversário do meu pai foi no restaurante que ele gosta.",
        ],
        [
            "A família é a espinha dorsal de quem somos: é ali que nascem os valores que sustentam a jornada.",
            "Em um mundo cada vez mais corrido, cultivar conexões genuínas em casa é o maior investimento.",
            "Em síntese, presença de qualidade vale mais que presente caro.",
        ],
    ),
    "banco": (
        [
            "Fui ao banco pela manhã e a fila andou rápido.",
            "Ativei o cartão novo pelo aplicativo em cinco minutos.",
            "O gerente explicou a diferença entre os dois planos de conta.",
        ],
        [
            "Em um cenário digital, transformar a experiência bancária é transformar a vida financeira de milhões.",
            "É fundamental compreender que a segurança de dados é o pilar de confiança do setor.",
            "Em um mundo conectado, a velocidade de resposta é a nova moeda do atendimento.",
        ],
    ),
    "freelancing": (
        [
            "Fechei o primeiro contrato como autônomo e acho que dá para continuar.",
            "Organizei a agenda da semana com folga na sexta para adiantar contas.",
            "Ajustei o valor da hora depois de comparar com o mercado.",
        ],
        [
            "Em um mundo cada vez mais independente, o profissional autônomo precisa dominar vendas, entrega e relacionamento.",
            "Desbloqueie todo o potencial da sua carreira com posicionamento claro e processos bem definidos.",
            "Em suma, quem entende o cliente, entende o mercado; quem entende o mercado, cresce.",
        ],
    ),
    "estudo": (
        [
            "Estudei meia hora por dia durante um mês e passei na prova.",
            "Marquei os pontos principais do capítulo e resumi em uma folha.",
            "Estudar de manhã funciona melhor para mim que estudar à noite.",
        ],
        [
            "Em um mundo que muda rápido, aprender a aprender é a competência que sustenta todas as outras.",
            "Prepare-se para elevar os seus resultados com um método de estudo baseado em ciclos curtos e revisão ativa.",
            "Em última análise, a disciplina vence a motivação sempre.",
        ],
    ),
    "tempo": (
        [
            "Comecei a listar três tarefas por dia e rende mais que antes.",
            "Deixei de checar o celular pela manhã e a rotina melhorou.",
            "Organizei a semana no domingo à noite e as segundas ficaram leves.",
        ],
        [
            "Em um mundo de excesso de demandas, priorizar é a habilidade mais valiosa.",
            "O pulo do gato está em transformar o repetitivo em processo e liberar o tempo para o estratégico.",
            "Em resumo, o que importa não é o volume de tarefas, é a qualidade das decisões.",
        ],
    ),
    "comunicacao": (
        [
            "Alinhamos o cronograma com o time em quinze minutos de conversa.",
            "Escrevi o e-mail com menos texto e a resposta veio no mesmo dia.",
            "Conversei com o colega diretamente e o mal-entendido se resolveu.",
        ],
        [
            "Em um mundo hiperconectado, a comunicação clara é o que transforma boas ideias em resultados concretos.",
            "Vale destacar que a escuta ativa evita noventa por cento dos conflitos de equipe.",
            "Em outras palavras, o diferencial não está na ferramenta, está em como nos expressamos.",
        ],
    ),
    "vendas": (
        [
            "Atendi o cliente na loja e ele voltou no outro dia para fechar.",
            "Anotei as objeções que ouvi no mês e revisei o discurso.",
            "Liguei para três clientes antigos e dois pediram orçamento.",
        ],
        [
            "Em um mercado cada vez mais exigente, a excelência operacional virou o piso, não o teto.",
            "Turbine os seus resultados com um funil estruturado de ponta a ponta.",
            "Aqui está a realidade: a maioria das vendas se perde na falta de seguimento, não no preço.",
        ],
    ),
    "dados": (
        [
            "Montei a planilha de gastos do mês e os números bateram.",
            "Exportei o relatório do sistema e limpei as colunas vazias.",
            "Comparei os dois meses na tabela e a diferença ficou clara.",
        ],
        [
            "Em um mundo orientado por dados, transformar informação em decisão é o que separa quem avança de quem adivinha.",
            "Insights acionáveis nascem de perguntas bem formuladas, não de dashboards bonitos.",
            "Em síntese, quem mede aprende, quem aprende melhora e quem melhora cresce.",
        ],
    ),
    "seguranca": (
        [
            "Ativei a verificação em duas etapas nas contas principais.",
            "Bloqueei o número que mandava link suspeito no grupo.",
            "Troquei a senha do e-mail depois da notícia do vazamento.",
        ],
        [
            "Em um mundo conectado, proteger os seus dados é proteger a sua identidade.",
            "É crucial ressaltar que a segurança digital começa em hábitos simples e consistentes.",
            "Não é mais opcional tratar a privacidade como prioridade: a confiança depende disso.",
        ],
    ),
    "comunidade": (
        [
            "A feira de trocas da praça reuniu mais gente do que o esperado.",
            "O mutirão do condomínio limpou o salão de festas em uma manhã.",
            "A reunião de rua marcou a obra da calçada para o mês que vem.",
        ],
        [
            "Em um mundo cada vez mais individualista, a comunidade é a resposta para muitos desafios urbanos.",
            "Aqui está a verdade: transformar bairros começa com pequenas conexões locais.",
            "Em última análise, lugares vivos nascem de pessoas que se importam.",
        ],
    ),
    "inovacao": (
        [
            "Testamos uma ideia nova no processo e o retrabalho caiu.",
            "A sugestão do estagiário resolveu um problema antigo da rotina.",
            "Trocamos a ferramenta de notas e o time se adaptou em uma semana.",
        ],
        [
            "Em um cenário em constante evolução, a inovação não é um evento, é uma rotina construída com pequenos ganhos.",
            "Prepare-se para revolucionar a forma como o seu time trabalha com um método direto ao ponto.",
            "Aqui está o pulo do gato: trate o processo como produto e melhore em ciclos curtos.",
        ],
    ),
}


def clean(text):
    """Match the editor's cleanPassage: keep letters, digits collapse to 0."""
    import re

    text = text.replace("\n", " ")
    text = re.sub(r"[0-9]+", "0", text)
    text = re.sub(r"[^\w\s ,.'?!:;-]+", " ", text, flags=re.UNICODE)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def passages(register, count, rng, prefix=""):
    """Passages of 4-8 sentences, drawn from 1-3 topics of one register."""
    from corpus_extra import AI_NEW, HUMAN_FORMAL

    names = list(TOPICS)
    out = []
    for _ in range(count):
        topics = rng.sample(names, rng.randint(1, 3))
        bank = [s for t in topics for s in TOPICS[t][0 if register == "human" else 1]]
        k = rng.randint(4, 8)
        start = rng.randrange(len(bank))
        picked = [bank[(start + j * rng.randint(1, 3)) % len(bank)] for j in range(k)]
        # Blend in the newer families: the second AI bank teaches the opener,
        # closer, unsourced-authority and gerund patterns; formal human writing
        # keeps "formal" from becoming a tell by itself.
        if register == "ai":
            picked = [
                rng.choice(AI_NEW) if rng.random() < 0.42 else s for s in picked
            ]
        else:
            picked = [
                rng.choice(HUMAN_FORMAL) if rng.random() < 0.22 else s for s in picked
            ]
        text = " ".join(picked)
        if rng.random() < 0.3:
            text = prefix + text
        out.append(clean(text))
    return out


def corpus(seed=2026):
    import random

    rng = random.Random(seed)
    humans = passages("human", 2400, rng)
    ais = passages("ai", 2400, rng)
    split = int(len(humans) * 0.8)
    train = [(t, 0) for t in humans[:split]] + [(t, 1) for t in ais[:split]]
    valid = [(t, 0) for t in humans[split:]] + [(t, 1) for t in ais[split:]]
    return train, valid
