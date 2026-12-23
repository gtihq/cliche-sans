# Clichê Sans

**Uma fonte que sublinha clichês de IA enquanto você digita, em português.**

Digite **a verdade é que** e a frase ganha uma linha vermelha ondulada. Escreva **não é apenas uma ferramenta, é um hábito** e o trecho inteiro é marcado. Cole um rascunho no [editor offline](dist/index.html), veja as frases de efeito e decida o que soa como você.

A marcação acontece com alternates contextuais OpenType (GSUB `calt`), dentro do renderizador de texto: sem JavaScript, sem análise no servidor, sem nada saindo do seu computador.

## Instalar

**No computador**, baixe [ClicheSans.ttf](dist/ClicheSans.ttf), abra o arquivo e escolha **Instalar**. Selecione o texto num editor que suporte alternates contextuais (o Chrome no macOS é a referência testada) e troque a fonte para Clichê Sans. Volte à fonte habitual quando terminar.

**Na web**, sirva [ClicheSans.woff2](dist/ClicheSans.woff2) junto da sua folha de estilo.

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

Abra `dist/index.html` no Chrome. A página conta palavras, mantém o rascunho no navegador e faz a checagem de estilo localmente:

- o editor mede, com uma cópia oculta do texto, a diferença de largura com o conjunto estilístico ativado e desativado;
- o peso aprendido de cada sequência de caracteres soma um score, comparado ao corte do modo escolhido;
- três modos: **Fonte** (padrão), **Fonte · sensível** e **Fonte · conservador**;
- a checagem cobre as primeiras 160 palavras de textos com 45 palavras ou mais; textos menores ainda ganham sublinhados.

Nem uma marca nem um score provam autoria: são pistas de estilo, nunca evidência. O score pode discordar dos sublinhados.

## Como funciona

- **Sublinhados.** O compilador (`build.py`) expande templates curados, combina pares rotulados com um modelo Naive Bayes e gera regras GSUB que trocam cada glifo pela versão pintada com a linha vermelha (COLR, com fallback monocromático).
- **Scorer de passagem.** Os conjuntos ss01-ss03 carregam pesos inteiros por n-grama de caracteres, destilados sobre um corpus rotulado em português brasileiro (`training/corpus.py`): passagens de registro "humano" e registro "IA" nos mesmos tópicos, para que o modelo aprenda estilo e não assunto. Os cortes foram calibrados em passagens de validação e num conjunto de avaliação escrito à mão (`training/holdout.py`).
- **Fonte base.** Os contornos vêm da [Inter](https://github.com/rsms/inter) sob a [SIL Open Font License](dist/OFL.txt), com kerning e âncoras de marcas preservados para as versões simples e sublinhadas de cada letra.

## Verificação

| Teste | Resultado |
| --- | --- |
| 16 frases com clichês de IA (HarfBuzz, shaping) | 16 marcadas |
| 32 frases de texto humano corrente | 0 marcações |
| 8 passagens de avaliação estilo IA, escritas à mão | 8 acima do corte |
| 8 passagens humanas de avaliação, escritas à mão | 0 acima do corte |
| Score do GPOS vs. score em Python (HarfBuzz) | igual em todas as passagens |

Os detalhes estão em [eval/shaping_check.py](eval/shaping_check.py), [eval/false_alarm_check.py](eval/false_alarm_check.py), [eval/holdout.py](eval/holdout.py) e [eval/scorer_check.py](eval/scorer_check.py).

## Compilar

Use Python 3.12 ou mais recente.

```sh
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt      # Linux/macOS: .venv/bin/pip
.venv/Scripts/python build.py                      # Linux/macOS: .venv/bin/python
```

O build lê `source/` e escreve `dist/ClicheSans.ttf`, `dist/ClicheSans.woff2` e reescreve os cortes em `dist/index.html`. Não precisa de GPU: os pesos do scorer estão salvos em `source/model.json`.

Para re-destilar o scorer: `python training/distill.py` (gera `source/model.json` de novo a partir do corpus).

Para ampliar os clichês marcados: edite `source/phrases.txt` (templates com `{a|b}`), `source/cues.txt` (frases literais) e `source/training.txt` (pares rotulados `+`/`-`).
