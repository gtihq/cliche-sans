# Clichê Sans

**A font that underlines AI clichés while you type, in English and Brazilian Portuguese.**

Type **let that sink in** and the phrase gets a red squiggle. Write **it's not just a tool, it's a habit** or **não é apenas uma ferramenta, é um hábito** and the whole span gets underlined. Paste a draft into the [offline editor](dist/index.html), spot the stock phrases, and decide what sounds like you.

The marking happens with OpenType contextual alternates (GSUB `calt`), inside the text renderer: no JavaScript, no server, nothing leaves your machine.

> 🇧🇷 Leia em português: [README.pt-BR.md](README.pt-BR.md)

## Which font to pick

The build produces three variants of the same typeface, differing only in which phrase rules they carry:

| File | Phrase rules | Use it when |
| --- | --- | --- |
| [ClicheSans.ttf](dist/ClicheSans.ttf) | English + Brazilian Portuguese (13,590 phrases) | You write in both languages |
| [ClicheSans-BR.ttf](dist/ClicheSans-BR.ttf) | Brazilian Portuguese only (4,674 phrases) | Lighter file, Portuguese only |
| [ClicheSans-EN.ttf](dist/ClicheSans-EN.ttf) | English only (8,916 phrases) | Lighter file, English only |

Same outlines, same underline behavior; a phrase in a language the file does not carry stays unmarked. WOFF2 files ship alongside every TTF.

## Install

**On your computer**, download a TTF, open it, and choose **Install**. Select text in an editor that supports contextual alternates (Chrome on macOS is the tested reference) and switch the font to Clichê Sans. Switch back to your usual typeface when you're done. Install two variants side by side if you want both.

**On the web**, serve the WOFF2 beside your stylesheet.

```css
@font-face {
  font-family: "Clichê Sans";
  src: url("./ClicheSans.woff2") format("woff2");
}

.draft {
  font-family: "Clichê Sans", sans-serif;
  font-feature-settings: "calt" 1;
  letter-spacing: normal;
  line-height: 1.5;
}
```

Some apps disable contextual alternates, split phrases at line breaks, or draw the underline in monochrome. Test in the browser before trusting an editor.

## Offline editor

Open `dist/index.html` in Chrome. The page counts words, keeps drafts in the browser, and checks style locally:

- the editor measures a hidden copy of your text with the stylistic set on and off;
- the learned weight of each character sequence adds up to a score, compared against the chosen mode's cutoff;
- three modes: **Fonte** (default), **Fonte · sensível** and **Fonte · conservador**;
- the check covers the first 160 words of drafts of 45 words or more; shorter drafts still get underlines.

**Each font carries the passage scorer distilled for its own language**: the combined and PT-BR fonts carry the Portuguese model, the EN font carries the English model (distilled on `training/corpus_en.py` the same way). Underlines work in both languages in every font. Neither a mark nor a score proves authorship: they are style cues, never evidence. A score can disagree with the underlines.

The bundled editor (`dist/index.html`) follows the Portuguese model's cutoffs. If you measure scores yourself (ss01/ss02/ss03 width delta against the font), these are the calibrated cutoffs:

| Font | Mode | Cutoff |
| --- | --- | --- |
| ClicheSans / ClicheSans-BR | Fonte · sensível (ss01) | 7609 |
| ClicheSans / ClicheSans-BR | Fonte (ss03, default) | 12027 |
| ClicheSans / ClicheSans-BR | Fonte · conservador (ss02) | 18409 |
| ClicheSans-EN | sensitive (ss01) | 5767 |
| ClicheSans-EN | standard (ss03, default) | 9115 |
| ClicheSans-EN | conservative (ss02) | 13953 |

## How it works

- **Underlines.** The compiler (`build.py`) expands curated templates, combines labeled pairs with a small Naive Bayes model, and emits GSUB rules that swap each glyph for a painted copy (COLR red line, with a monochrome fallback). Phrase data lives per language under `source/<lang>/`.
- **Structural templates.** Beyond fixed phrases, families of rules catch open-ended patterns: "não é apenas X, é Y", "não é sobre X, é sobre Y", "não apenas X, mas também Y", "it's not just X, it's Y", "you don't need more X, you need Y", "menos X, mais Y" and dozens more, with wildcard middles.
- **Passage scorer.** Sets ss01-ss03 carry integer weights per character n-gram, distilled over a labeled Brazilian Portuguese corpus (`training/corpus.py`): "human" and "ai" register passages sharing the same topics, so the model learns style rather than subject. Cutoffs are calibrated on held-out passages and a hand-written evaluation set (`training/holdout.py`).
- **Base face.** Outlines come from [Inter](https://github.com/rsms/inter) under the [SIL Open Font License](dist/OFL.txt), with kerning and mark anchors preserved for both the plain and underlined versions of every glyph.

## Verification

All checks run with HarfBuzz against the compiled fonts ([eval/](eval/)):

| Check | Result |
| --- | --- |
| 16 cliché sentences in both languages | all marked |
| 5 clean human sentences in both languages | 0 marks |
| 46 ordinary human sentences (PT) | 1 accepted style cue |
| 12 hand-written AI-style passages (PT and EN, held out) | 12 above cutoff in each |
| 12 hand-written human passages (PT and EN, held out) | 0 above cutoff in each |
| Compiled GPOS score vs. Python score (PT and EN scorers) | identical on every passage |
| Per-language isolation (EN rules in the BR font, and vice versa) | 0 cross-firings |

## Build

Use Python 3.12 or newer.

```sh
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt   # Linux/macOS: .venv/bin/pip
.venv/Scripts/python build.py                   # Linux/macOS: .venv/bin/python
```

`build.py` writes the combined font and one font per language. Pass a filter to build fewer: `python build.py all pt-BR`.

- `source/<lang>/phrases.txt` — templates with `{a|b}` alternations
- `source/<lang>/cues.txt` — literal phrases
- `source/<lang>/training.txt` — labeled `+`/`-` word pairs for the Naive Bayes pass
- `source/model.json` — the distilled scorer weights (Portuguese)
- `training/distill.py` — refits and recalibrates the scorer from the corpus

To add a language: create `source/<lang>/` with the four text files and register it in `LANGS`, `SUFFIX`, `CUES`, `FAMILIES_A` and `FAMILIES_B` in `build.py`.
