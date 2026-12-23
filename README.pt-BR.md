# Clichê Sans

**Uma fonte que sublinha clichês de IA enquanto você digita, em inglês e português.**

Digite **a verdade é que** e a frase ganha uma linha vermelha ondulada. Escreva **não é apenas uma ferramenta, é um hábito** ou **it's not just a tool, it's a habit** e o trecho inteiro é marcado. Cole um rascunho no [editor offline](dist/index.html), encontre as frases de efeito e decida o que soa como você.

A marcação acontece com alternates contextuais OpenType (GSUB `calt`), dentro do renderizador de texto: sem JavaScript, sem análise no servidor, sem nada saindo do seu computador.

> 🇬🇧 Read in English: [README.md](README.md)

## Qual fonte escolher

O build gera três variantes da mesma fonte, diferindo apenas nas regras de frases que carregam:

| Arquivo | Regras de frases | Use quando |
| --- | --- | --- |
| [ClicheSans.ttf](dist/ClicheSans.ttf) | Inglês + português brasileiro (13.590 frases) | Você escreve nos dois idiomas |
| [ClicheSans-BR.ttf](dist/ClicheSans-BR.ttf) | Só português brasileiro (4.674 frases) | Arquivo mais leve, só português |
| [ClicheSans-EN.ttf](dist/ClicheSans-EN.ttf) | Só inglês (8.916 frases) | Arquivo mais leve, só inglês |

Mesmos contornos, mesmo comportamento de sublinhado; frase de um idioma que o arquivo não carrega fica sem marca. WOFF2 acompanha cada TTF.

## Instalar

**No computador**, baixe um TTF, abra e escolha **Instalar**. Selecione o texto num editor que suporte alternates contextuais (o Chrome no macOS é a referência testada) e troque a fonte para Clichê Sans. Volte à fonte habitual quando terminar. Instale duas variantes lado a lado se quiser as duas.

**Na web**, sirva o WOFF2 junto da sua folha de estilo.

```css
@font-face {
  font-family: "Clichê Sans";
  src: url("./ClicheSans.woff2") format("woff2");
}

.rascunho {
  font-family: "Clichê Sans", sans-serif;
  font-feature-settings: "calt" 1;
  letter-spacing: normal;
  line-height: 1.5;
}
```

Alguns aplicativos desativam alternates contextuais, quebram frases na quebra de linha ou desenham o sublinhado em monocromático. Teste no navegador antes de confiar no editor.

## Editor offline

Abra `dist/index.html` no Chrome. A página conta palavras, mantém o rascunho no navegador e faz a checagem de estilo localmente, em três modos: **Fonte** (padrão), **Fonte · sensível** e **Fonte · conservador**. A checagem cobre as primeiras 160 palavras de textos com 45 palavras ou mais; textos menores ainda ganham sublinhados.

**Cada fonte carrega o scorer de passagem destilado para o próprio idioma**: a completa e a BR trazem o modelo em português, a EN traz o modelo em inglês (destilado em `training/corpus_en.py` pelo mesmo método). Os sublinhados funcionam nos dois idiomas em qualquer fonte. Nem uma marca nem um score provam autoria: são pistas de estilo, nunca evidência. O score pode discordar dos sublinhados.

O editor incluso (`dist/index.html`) segue os cortes do modelo em português. Se você medir o score por conta própria (diferença de largura com ss01/ss02/ss03 na fonte), estes são os cortes calibrados:

| Fonte | Modo | Corte |
| --- | --- | --- |
| ClicheSans / ClicheSans-BR | Fonte · sensível (ss01) | 7609 |
| ClicheSans / ClicheSans-BR | Fonte (ss03, padrão) | 12027 |
| ClicheSans / ClicheSans-BR | Fonte · conservador (ss02) | 18409 |
| ClicheSans-EN | sensível (ss01) | 5767 |
| ClicheSans-EN | padrão (ss03) | 9115 |
| ClicheSans-EN | conservador (ss02) | 13953 |

## Como funciona

- **Sublinhados.** O compilador (`build.py`) expande templates curados, combina pares rotulados com um modelo Naive Bayes e gera regras GSUB que trocam cada glifo pela versão pintada (COLR vermelha, com fallback monocromático). Os dados de frases ficam por idioma em `source/<idioma>/`.
- **Templates estruturais.** Além de frases fixas, famílias de regras pegam padrões abertos: "não é apenas X, é Y", "não é sobre X, é sobre Y", "não apenas X, mas também Y", "não é X, mas sim Y", "menos X, mais Y", "deixou de ser X e se tornou Y", "it's not just X, it's Y", "you don't need more X, you need Y" e dezenas mais, com meio curinga.
- **Scorer de passagem.** Os conjuntos ss01-ss03 carregam pesos inteiros por n-grama de caracteres, destilados sobre um corpus rotulado em português (`training/corpus.py`): passagens de registro "humano" e registro "IA" nos mesmos tópicos, para que o modelo aprenda estilo e não assunto. Os cortes foram calibrados em passagens de validação e num conjunto de avaliação escrito à mão (`training/holdout.py`).
- **Fonte base.** Os contornos vêm da [Inter](https://github.com/rsms/inter) sob a [SIL Open Font License](dist/OFL.txt), com kerning e âncoras de marcas preservados nas versões simples e sublinhadas de cada glifo.

## Verificação

Todas as checagens rodam com HarfBuzz sobre as fontes compiladas ([eval/](eval/)):

| Checagem | Resultado |
| --- | --- |
| 16 frases com clichês nos dois idiomas | todas marcadas |
| 5 frases humanas limpas nos dois idiomas | 0 marcações |
| 46 frases humanas correntes (PT) | 1 pista de estilo aceita |
| 12 passagens de avaliação estilo IA (PT e EN, fora do corpus) | 12 acima do corte em cada |
| 12 passagens humanas de avaliação (PT e EN) | 0 acima do corte em cada |
| Score do GPOS vs. score em Python (scorers PT e EN) | idêntico em todas as passagens |
| Isolamento por idioma (regras EN na fonte BR e vice-versa) | 0 disparos cruzados |

## Compilar

Use Python 3.12 ou mais recente.

```sh
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt      # Linux/macOS: .venv/bin/pip
.venv/Scripts/python build.py                      # Linux/macOS: .venv/bin/python
```

O `build.py` gera a fonte completa e uma fonte por idioma. Passe um filtro para compilar menos: `python build.py all pt-BR`.

- `source/<idioma>/phrases.txt` — templates com alternância `{a|b}`
- `source/<idioma>/cues.txt` — frases literais
- `source/<idioma>/training.txt` — pares rotulados `+`/`-` para o Naive Bayes
- `source/model.json` — pesos do scorer destilado (português)
- `training/distill.py` — re-ajusta e recalibra o scorer a partir do corpus

Para adicionar um idioma: crie `source/<idioma>/` com os quatro arquivos de texto e registre em `LANGS`, `SUFFIX`, `CUES`, `FAMILIES_A` e `FAMILIES_B` no `build.py`.
