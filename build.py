import json
import re
import shutil
from collections import Counter
from itertools import product
from math import log
from pathlib import Path
from string import ascii_lowercase

from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.otlLib.builder import buildCoverage, buildLookup
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot

from typography import design, restore_layout
from positioning import compile_score

source = Path("source")
out = Path("dist")
out.mkdir(exist_ok=True)


LANGS = {"pt-BR": source / "pt-BR", "en": source / "en", "es": source / "es"}
SUFFIX = {"pt-BR": "BR", "en": "EN", "es": "ES"}


def learned_pairs(langs):
    # Two categorical features, with add-one smoothing and equal class priors.
    for lang in langs:
        dir = LANGS[lang]
        for block in (dir / "training.txt").read_text(encoding="utf-8").strip().split(
            "\n\n"
        ):
            labels, left, right = zip(*(line.split() for line in block.splitlines()))

            def weights(values, labels=labels):
                counts = Counter(zip(labels, values))
                size = len(set(values))

                def probability(label, token):
                    return (counts[label, token] + 1) / (labels.count(label) + size)

                return {
                    v: log(probability("+", v) / probability("-", v)) for v in values
                }

            for (a, x), (b, y) in product(
                weights(left).items(), weights(right).items()
            ):
                if x + y >= 1.1:
                    yield a + " " + b


def phrases(langs):
    for lang in langs:
        dir = LANGS[lang]
        yield from (dir / "mined.txt").read_text(encoding="utf-8").splitlines()
        yield from (dir / "cues.txt").read_text(encoding="utf-8").splitlines()
        for line in (dir / "phrases.txt").read_text(encoding="utf-8").splitlines():
            parts = re.split(r"[{}]", line)
            for combination in product(*(p.split("|") for p in parts)):
                yield "".join(combination)


def set_names(font, variant=""):
    family = "Clichê Sans" + variant
    names = font["name"]
    names.names = [n for n in names.names if n.nameID in (0, 13, 14)]
    for i, value in {
        1: family,
        2: "Regular",
        3: f"{family} Regular 1.000",
        4: f"{family} Regular",
        5: "Version 1.000",
        6: "ClicheSans" + re.sub(r"[^A-Za-z]", "", variant) + "-Regular",
        10: "Marca clichês de IA enquanto você digita. Projeto GTI.",
    }.items():
        names.setName(value, i, 3, 1, 0x409)


def underlines(font, glyphs):
    glyf = font["glyf"]
    # Use foreground layers for both states so Chrome rasterizes them at the same weight.
    layers = {
        g: [(g, 0xFFFF)]
        for g in set(font.getBestCmap().values())
        if glyf[g].numberOfContours
    }
    for name in sorted(glyphs):
        width, bearing = font["hmtx"][name]
        pen = TTGlyphPen(None)
        # Complete cycles meet at the same height and slope across glyph boundaries.
        cycles = max(1, round(width / 590))
        quarter = width / (cycles * 4)
        amplitude = round(quarter * 0.45)
        pen.moveTo((0, -552))
        for start, direction, center in [(0, 1, -552), (width, -1, -459)]:
            if direction < 0:
                pen.lineTo((width, center))
            for i in range(2 * cycles):
                x = start + direction * 2 * i * quarter
                y = center + direction * (-1) ** i * amplitude
                pen.qCurveTo(
                    (round(x + direction * quarter), center + 2 * (y - center)),
                    (round(x + direction * 2 * quarter), center),
                )
        pen.closePath()
        rule = name + ".line"
        flag = name + ".flag"
        glyf[rule] = pen.glyph()
        font["hmtx"][rule] = width, 0
        pen = TTGlyphPen(glyf)
        layers[flag] = []
        if name != "space":
            pen.addComponent(name, (1, 0, 0, 1, 0, 0))
            layers[flag].append((name, 0xFFFF))
        pen.addComponent(rule, (1, 0, 0, 1, 0, 0))
        glyf[flag] = pen.glyph()
        font["hmtx"][flag] = width, min(0, bearing)
        layers[flag].append((rule, 0))
    font["COLR"] = buildCOLR(layers, version=0)
    font["CPAL"] = buildCPAL([[(0.98, 0.17, 0.25, 1.0)]])


def record(index):
    action = ot.SubstLookupRecord()
    action.SequenceIndex = index
    action.LookupListIndex = 0
    return action


def rule(seq, before=False, after=False):
    r = ot.ChainSubClassRule()
    r.Backtrack = [1] if before else []
    r.Input = seq[1:]
    r.LookAhead = [1] if after else []
    r.SubstLookupRecord = (
        [] if before or after else [record(i) for i in range(len(seq))]
    )
    return r


def dictionary(font, groups, words, letters):
    # Format 2 shares case classes. Word-boundary exceptions run before each match.
    codes = {c: i + 1 for i, c in enumerate(groups)}
    inputs = ot.ClassDef()
    inputs.classDefs = {g: codes[c] for c, names in groups.items() for g in names}
    boundary = ot.ClassDef()
    boundary.classDefs = {g: 1 for g in letters}

    def table(batch):
        t = ot.ChainContextSubst()
        t.Format = 2
        t.InputClassDef = inputs
        t.BacktrackClassDef = t.LookAheadClassDef = boundary
        t.Coverage = buildCoverage(
            [g for c in {w[0] for w in batch} for g in groups[c]],
            font.getReverseGlyphMap(),
        )
        t.ChainSubClassSet = [None] * (len(groups) + 1)
        for word in batch:
            seq = [codes[c] for c in word]
            if not t.ChainSubClassSet[seq[0]]:
                group = ot.ChainSubClassSet()
                group.ChainSubClassRule = []
                # The before-rule blocks matches that start mid-word; a
                # phrase opening with punctuation can never do that.
                if word[0].isalpha():
                    group.ChainSubClassRule.append(rule(seq[:1], before=True))
                t.ChainSubClassSet[seq[0]] = group
            rules = t.ChainSubClassSet[seq[0]].ChainSubClassRule
            rules.extend([rule(seq, after=True), rule(seq)])
        return t

    ordered = sorted(words, key=lambda w: (w[0], -len(w), w))
    return buildLookup(
        [table(ordered[i : i + 95]) for i in range(0, len(ordered), 95)],
        table="GSUB",
        extension=True,
    )


CUES = {
    "pt-BR": [
        "a boa notícia",
        "a má notícia",
        "a lição aqui",
        "o que levar disso",
        "o pulo do gato",
        "o detalhe é que",
        "o segredo está em",
        "o takeaway",
        "a beleza disso",
        "a beleza está em",
        "a mágica acontece quando",
        "prepare-se",
        "vamos mergulhar",
        "vamos desvendar",
        "imagine só",
        "pense assim",
        "considere o seguinte",
        "veja bem",
        "leia novamente",
        "leia de novo",
        "pense novamente",
        "repense isso",
        "ponto final",
        "achou estranho?",
        "achou familiar?",
        "soa familiar?",
        "mas espere, tem mais",
        "sem rodeios",
        "sem mais delongas",
        "vou ser direto",
        "sendo sincero",
        "sendo honesto",
        "verdade seja dita",
        "só cresce",
        "veio para ficar",
        "não é mais opcional",
        "vamos juntos nessa jornada",
        "embarque nesta jornada",
        "embarque nesta aventura",
        "e isso muda tudo",
        "e não é para menos",
        "e é exatamente esse o ponto",
        "faz toda a diferença",
        "está longe de ser apenas",
        "não é por acaso que",
        "a pergunta que fica é",
        "o grande diferencial é",
        "vai muito além de",
        "respire fundo",
        "você não está sozinho",
        "você não está sozinha",
        "não tenha medo de errar",
        "não tenha medo de experimentar",
        "não tenha medo de falhar",
        "sem medo de errar",
        "não existe erro, existe aprendizado",
        "não existe fracasso, existe aprendizado",
        "o erro é parte do processo",
        "errar faz parte do processo",
        "cada erro é uma oportunidade de aprendizado",
        "outrossim",
        "ademais",
        "veredito",
        "inesquecível",
        "imperdível",
        "deslumbrante",
        "corra!",
        "não perca!",
    ],
    "es": [
        "la buena noticia",
        "la mala noticia",
        "la lección aquí",
        "el truco está en",
        "el secreto está en",
        "el detalle es que",
        "la belleza de esto",
        "la magia ocurre cuando",
        "prepárate",
        "vamos a desentrañar",
        "imagina esto",
        "piénsalo así",
        "considera lo siguiente",
        "fíjate bien",
        "léelo de nuevo",
        "piénsalo de nuevo",
        "punto final",
        "¿suena familiar?",
        "¿te suena conocido?",
        "pero espera, hay más",
        "sin rodeos",
        "sin más preámbulos",
        "déjame ser claro",
        "te lo digo directo",
        "siendo sincero",
        "verdad sea dicha",
        "no es casualidad que",
        "no es coincidencia que",
        "no es exageración decir",
        "no se puede negar",
        "llegó para quedarse",
        "vamos juntos en este viaje",
        "embarca en este viaje",
    ],
    "en": [
        "here's the thing",
        "the best part?",
        "the best part",
        "read that again",
        "buckle up",
        "let's dive in",
        "the good news",
        "the bad news",
        "let that sink in",
        "here's the catch",
        "the bottom line",
        "the key takeaway",
        "the takeaway",
        "think again",
        "picture this",
        "imagine this",
        "full stop",
        "at its core",
        "the magic happens when",
        "it's worth noting that",
        "i'd be happy to help",
        "of course! here",
        "let me know if you'd like",
        "here's a breakdown",
    ],
}


FAMILIES_A = {
    "pt-BR": [
        ("não é apenas", "é"),
        ("não é apenas", ". é"),
        ("não é apenas", "e sim"),
        ("não é apenas", ". e sim"),
        ("não é somente", "é"),
        ("não é somente", ". é"),
        ("não é só", "é"),
        ("não é só", ". é"),
        ("não se trata apenas de", "trata-se de"),
        ("não se trata apenas de", ". trata-se de"),
        ("não se trata de", "trata-se de"),
        ("não se trata de", ". trata-se de"),
        ("isso não é", "é"),
        ("isso não é", ". é"),
    ],
    "en": [
        ("it's", "it's"),
        ("it is", "it is"),
        ("is", "it is"),
        ("it's", "it is"),
        ("it is", "it's"),
        ("is", "it's"),
    ],
    "es": [
        ("no es solo", "es"),
        ("no es solo", ". es"),
        ("no es únicamente", "es"),
        ("no es únicamente", ". es"),
        ("no es simplemente", "es"),
        ("no es simplemente", ". es"),
        ("no se trata solo de", "se trata de"),
        ("no se trata solo de", ". se trata de"),
        ("no se trata de", "se trata de"),
        ("no se trata de", ". se trata de"),
        ("esto no es", "es"),
        ("esto no es", ". es"),
    ],
}
EN_A_PREFIXES = ("it's", "it is", "is")

FAMILIES_B = {
    "pt-BR": [
        ("você não precisa de mais", ", você precisa"),
        ("você não precisa de mais", ". você precisa"),
        ("não precisamos de mais", ", precisamos"),
        ("não precisamos de mais", ". precisamos"),
        ("é aí que", "entra em cena"),
        ("é aí que", "entra em jogo"),
        ("aqui é onde", "entra em cena"),
        ("aqui é onde", "entra em jogo"),
        ("pare de", ", comece a"),
        ("pare de", " e comece a"),
        ("não é", ", mas sim"),
        ("não é", ". mas sim"),
        ("não é", ", e sim"),
        ("não é", ". e sim"),
        ("não é", ", é"),
        ("não é", ". é"),
        ("não são", ", são"),
        ("não são", ". são"),
        ("não são", ", e sim"),
        ("não era", ", era"),
        ("não era", ". era"),
        ("não eram", ", eram"),
        ("não será", ", será"),
        ("não são apenas", "são"),
        ("não são apenas", ". são"),
        ("não eram apenas", "eram"),
        ("não será apenas", "será"),
        ("não é apenas", ", mas também"),
        ("não é apenas", ". mas também"),
        ("não é apenas", " mas também"),
        ("não é sobre", ", é sobre"),
        ("não é sobre", ". é sobre"),
        ("mais do que", ", é"),
        ("mais do que", ". é"),
        ("não apenas", ", mas também"),
        ("não basta", ", é preciso"),
        ("não basta", ". é preciso"),
        ("não é porque", ", é porque"),
        ("não é porque", ". é porque"),
        ("não é aquele que", ", é aquele que"),
        ("não é aquele que", ". é aquele que"),
        ("isso não significa que", ", e sim que"),
        ("isso não significa que", ". e sim que"),
        ("em vez de", ", devemos"),
        ("em vez de", ". devemos"),
        ("menos", ", mais"),
        ("menos", ". mais"),
        ("deixou de ser", " e se tornou"),
        ("não deve ser", ", é"),
        ("não deve ser", ". é"),
        ("a chave para", "está"),
        ("não apenas", ", como também"),
        ("não apenas", " como também"),
        ("não se trata apenas de", ", mas"),
        ("não se trata apenas de", ". mas"),
        ("não se trata de", ", mas de"),
        ("não se trata de", ". mas de"),
        ("o que antes era", ", hoje é"),
        ("o que antes era", ". hoje é"),
        ("quando falamos de", ", estamos falando de"),
        ("quando falamos de", ", estamos falando"),
        ("não é à toa", "que"),
    ],
    "en": [
        ("you don't need more ", ", you need"),
        ("that's where ", " comes into play"),
        ("this is where ", " comes into play"),
        ("where ", " comes into play"),
        ("stop ", ", start"),
        ("stop ", " and start"),
        ("it's not about ", ", it's about"),
        ("it's not about ", ". it's about"),
        ("this isn't ", ", it's"),
        ("it's not ", ", it's"),
        ("it's not ", ". it's"),
    ],
    "es": [
        ("no es", ", es"),
        ("no es", ". es"),
        ("no es", ", sino"),
        ("no es", ". sino"),
        ("no es solo", ", es"),
        ("no es solo", ". es"),
        ("no es solo", ", sino"),
        ("no es solo", ". sino"),
        ("no es sobre", ", es sobre"),
        ("no es sobre", ". es sobre"),
        ("más que", ", es"),
        ("más que", ". es"),
        ("no se trata de", ", sino de"),
        ("no se trata de", ". sino de"),
        ("no se trata solo de", ", sino"),
        ("no se trata solo de", ". sino"),
        ("no se trata solo de", ", sino de"),
        ("deja de", ", empieza a"),
        ("deja de", " y empieza a"),
        ("no necesitas más", ", necesitas"),
        ("no necesitas más", ". necesitas"),
        ("ahí es donde", "entra en juego"),
        ("es ahí donde", "entra en juego"),
        ("no basta con", ", hay que"),
        ("no basta con", ". hay que"),
        ("dejar de ser", " y convertirse en"),
        ("no debe ser", ", es"),
        ("no debe ser", ". es"),
        ("no es porque", ", es porque"),
        ("no es porque", ". es porque"),
        ("menos", ", más"),
        ("menos", ". más"),
    ],
}


def features(groups, letters, cues, langs):
    names = sorted(set().union(*groups.values()))

    def fmt(chars):
        return " ".join("@c" + str(list(groups).index(c)) for c in chars)

    yield "languagesystem DFLT dflt; languagesystem latn dflt;"
    # Opt-in sets keep a GPOS table alive for restore_layout; they move the
    # space glyph by 1-3 units and carry no visible meaning in this build.
    yield "feature ss01 { pos space 1; } ss01;"
    yield "feature ss02 { pos space 2; } ss02;"
    yield "feature ss03 { pos space 3; } ss03;"
    for i, group in enumerate(groups.values()):
        yield f"@c{i} = [{' '.join(group)}];"
    yield "@word = [" + " ".join(sorted(letters)) + "];"
    yield "@gap = [@word space hyphen quotesingle quoteright];"
    yield (
        "lookup Paint { sub ["
        + " ".join(names)
        + "] by ["
        + " ".join(n + ".flag" for n in names)
        + "]; } Paint;"
    )
    def guard(phrase, suffix):
        first, rest = fmt(phrase).split(" ", 1)
        return f"ignore sub {first}' {rest} {suffix};"

    # Every batch becomes its own calt lookup, chunked by estimated byte size:
    # a single ChainContext subtable cannot exceed the 64KB GSUB offset limit,
    # and long ES/PT templates make rule count a poor size proxy.
    def weight(tokens):
        return sum(len(t.split()) for t in tokens) + 12

    def fits(chunk, pattern_tokens):
        return sum(weight(t) for t in chunk) + weight(pattern_tokens) * 2 < 40000

    def mark(pattern):
        tokens = pattern.split()
        yield "ignore sub " + " ".join(t + "'" for t in tokens) + " @word;"
        yield "sub " + " ".join(t + "' lookup Paint" for t in tokens) + ";"

    batches = []

    cue_lines = ["ignore sub @word @word';"]
    for cue in cues:
        if cue[-1].isalpha():
            cue_lines.append(guard(cue, fmt(" ") + " @word"))
    for cue in cues:
        cue_lines.extend(mark(fmt(cue)))
    batches.append(cue_lines)

    # The OTL repacker drops the last (largest) subtable of each contextual
    # lookup at save time, so every length range emits one phantom extra
    # length that gets dropped; the desired maximum survives.
    for lang in langs:
        chunk = []
        for prefix, suffix in FAMILIES_A[lang]:
            for sep in [", ", ". ", " — "]:
                for length in range(1, 20):
                    if prefix in EN_A_PREFIXES:
                        pattern = fmt(prefix + " not just ") + " " + "@gap " * length
                    else:
                        pattern = fmt(prefix) + " " + "@gap " * length
                    lines = list(mark(pattern + fmt(sep + suffix)))
                    if chunk and not fits(chunk, lines):
                        batches.append(chunk)
                        chunk = []
                    chunk.extend(lines)
        if chunk:
            batches.append(chunk)

    for lang in langs:
        chunk = []
        for prefix, suffix in FAMILIES_B[lang]:
            for length in range(1, 15):
                lines = list(mark(fmt(prefix) + " " + "@gap " * length + fmt(suffix)))
                if chunk and not fits(chunk, lines):
                    batches.append(chunk)
                    chunk = []
                chunk.extend(lines)
        if chunk:
            batches.append(chunk)

    for i, lines in enumerate(batches):
        yield f"feature calt {{ lookup Contrast{i} useExtension {{"
        yield from lines
        yield f"}} Contrast{i}; }} calt;"
    yield "@run = [" + " ".join(names) + "];"
    yield "feature calt { lookup KeepContext { sub @run @run' by @run; } KeepContext; } calt;"


def build_variant(variant, langs):
    font = TTFont(source / "inter-regular.ttf", recalcTimestamp=False)
    design(font)
    original, gdef = font["GPOS"], font["GDEF"]
    for tag in ("GSUB", "GPOS", "STAT"):
        del font[tag]
    set_names(font, "" if variant == "all" else " " + SUFFIX[variant])
    cmap = font.getBestCmap()
    accents = "áàâãéêíóôõúüçñ"
    groups = {
        c: sorted({cmap[ord(v)] for v in variants})
        for c, variants in [(c, c + c.upper()) for c in ascii_lowercase + accents]
        + [(c, c) for c in " ,.-?!—:0123456789;¡¿()~"]
        + [("'", "'’"), ('"', "'“”'")]
    }
    letters = {g for c in ascii_lowercase + accents for g in groups[c]}
    underlines(font, set().union(*groups.values()))
    font.getReverseGlyphMap(rebuild=True)
    cues = [c for lang in langs for c in CUES[lang]]
    addOpenTypeFeaturesFromString(
        font, "\n".join(features(groups, letters, cues, langs))
    )
    gsub = font["GSUB"].table
    learned = set(learned_pairs(langs))
    words = (set(phrases(langs)) | learned) - set(cues)
    print(f"[{variant}] {len(words)} phrases including {len(learned)} scored pairs")
    lookups = gsub.LookupList.Lookup
    assert lookups[0].LookupType == 1
    gsub.FeatureList.FeatureRecord[0].Feature.LookupListIndex.insert(1, len(lookups))
    lookups.append(
        dictionary(font, groups, words, letters | {g + ".flag" for g in letters})
    )
    font["GDEF"] = gdef
    restore_layout(font, original)
    # Each language gets its own distilled scorer; the combined build carries
    # the Portuguese model, which is what the bundled editor's cutoffs follow.
    scorer_files = {"all": "model.json", "pt-BR": "model.json", "en": "model-en.json"}
    if variant in scorer_files:
        model = json.loads(
            (source / scorer_files[variant]).read_text(encoding="utf-8")
        )
        compile_score(font, model["weights"], "ss01")
        compile_score(font, model["weights"], "ss02")
        compile_score(font, model["weights"], "ss03")
    if variant == "all":
        demo = out / "index.html"
        html = demo.read_text(encoding="utf-8")
        cutoffs = {
            "fontCutoff": model["threshold"],
            "rankCutoff": model["rankCutoff"],
            "conservativeCutoff": model["conservativeCutoff"],
        }
        for key, value in cutoffs.items():
            html = re.sub(rf"{key} = -?\d+", f"{key} = {value}", html)
        demo.write_text(html, encoding="utf-8")
    font["head"].fontRevision = 1.0
    suffix = "" if variant == "all" else "-" + SUFFIX[variant]
    font.save(out / f"ClicheSans{suffix}.ttf")
    font.flavor = "woff2"
    font.save(out / f"ClicheSans{suffix}.woff2")
    shutil.copy(source / "Inter-OFL.txt", out / "OFL.txt")


def main():
    # Defaults to building the combined font plus one per language so users
    # can pick a lighter file with only their language's phrase rules.
    import sys

    chosen = sys.argv[1:] or ["all", "pt-BR", "en", "es"]
    for variant in chosen:
        langs = ["pt-BR", "en", "es"] if variant == "all" else [variant]
        build_variant(variant, langs)


if __name__ == "__main__":
    main()
