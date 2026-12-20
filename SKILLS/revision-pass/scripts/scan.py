#!/usr/bin/env python3
"""Positional scanner for filler-prone constructions.

The scanner finds positions, not errors. A hit marks a place where content
can enter without evidence. Adjudication happens afterwards, by reading the
item against a source.

It also reports one document-level statistic: the arity of every list, over
bullet runs and prose comma-series. That figure sizes the per-position work
rather than replacing it, and it prints on every run, including a clean one.

Usage:
    python scan.py draft.md
    python scan.py draft.md --json
    python scan.py draft.md --only triad,contrastive
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict

INTENSIFIERS = [
    "genuinely", "truly", "deeply", "profoundly", "fundamentally",
    "at its core", "honestly", "actually", "really", "straightforward",
    "crucial", "vital", "essential", "load-bearing", "foundational",
    "cornerstone", "linchpin", "robust", "meaningful", "nuanced",
    "powerful", "rich", "seamless", "elegant", "remarkable", "striking",
]

PHRASES = [
    "it's worth noting", "it is worth noting", "worth noting",
    "it's important to note", "it is important to note", "importantly",
    "notably", "of note", "let's be clear", "to be clear",
    "make no mistake", "the key insight", "the real question",
    "here's the thing", "that said", "that being said",
    "with that in mind", "i'd argue", "i'd push back", "i'd note",
    "which is the point", "that's the point", "that's the whole game",
    "at the end of the day", "in a very real sense", "needless to say",
]

UNIVERSALS = [
    "always", "never", "all", "every", "any", "none", "nothing",
    "no ", "cannot", "can't", "impossible", "invariably", "universally",
    "in all cases", "without exception", "inherently",
]

HEDGES = [
    "may", "might", "arguably", "tends to", "tend to", "generally",
    "typically", "in most cases", "often", "usually", "broadly",
    "more or less", "something like", "to some extent",
]

CAUSAL = [
    "because", "since", "which is why", "hence", "therefore", "thus",
    "as a result", "consequently", "so that", "this explains",
]

# Metaphor families that fill the relation slot between two named items.
# The scanner flags the vocabulary; adjudication decides whether the term
# has a technical referent in context (payoff in game theory, resource in
# linear logic, cost with a measure) or stands where a plain relation verb
# belongs. Construction-family words that already fire as intensifiers
# (load-bearing, cornerstone, foundational, linchpin) are not repeated here.
FRAME_FAMILIES = {
    "economic": [
        "buys", "buy ", "bought", "pays for", "paid for", "pays in",
        "at the price of", "at a price", "the price of", "price is",
        "cheap", "cheaply", "cheapness", "costly", "earns", "earned",
        "for free", "comes free", "selling point", "purchased",
        "purchases", "cashing", "cashes", "exchange rate", "currency",
        "dividend", "ledger", "afford",
    ],
    "force": [
        "tension between", "in tension with", "pulls in opposite",
        "friction", "leverage", "leverages", "leveraging",
    ],
    "construction": [
        "scaffolding", "pillar of", "bedrock",
    ],
    "light": [
        "sheds light", "shed light", "illuminates", "illuminating",
        "through the lens of", "blind spot",
    ],
    "combat": [
        "silver bullet", "arsenal", "battle-tested",
    ],
    "organic": [
        "suffers from", "symptom of",
    ],
    "key-unlock": [
        "unlocks", "opens the door to", "gateway to", "the secret to",
    ],
}

# Register residue: vocabulary from promotional and abstract-writing strata
# that marks generated prose regardless of content. Asserts nothing, so the
# fix is deletion or the plain word. Words already on the intensifier list
# (robust, seamless, nuanced, ...) are not repeated here. Literal uses — an
# actual journey, an actual landscape — are not hits; adjudication decides.
REGISTER = [
    "delve", "delves", "delving", "dive into", "deep dive", "tapestry",
    "landscape", "navigate", "navigating", "realm", "journey", "harness",
    "harnessing", "unleash", "foster", "fostering", "cultivate", "elevate",
    "supercharge", "holistic", "multifaceted", "plethora", "myriad",
    "boasts", "testament to", "underscores", "at the intersection of",
    "ever-evolving", "game-changer",
]

SCENE_SETTING = [
    "in today's", "in an era of", "in the world of", "in the age of",
    "fast-paced", "rapidly evolving", "ever-changing", "digital age",
]

SUMMARY_MARKERS = [
    "in conclusion", "in summary", "to summarize", "to sum up", "in closing",
]

# Fire only on paragraph-final sentences: the trend-asserting last slot.
UPLIFT = [
    "will continue to", "will only become", "remains to be seen",
    "the future of", "as the field evolves", "as the field matures",
    "exciting possibilities", "paving the way", "poised to",
]

TOY_EXAMPLE = [
    "alice", "bob", "acme", "john doe", "jane doe", "imagine a scenario",
    "let's say", "consider a case where", "suppose you have",
]

ANALOGY = [
    "think of it like", "think of it as", "it's like a", "it is like a",
    "much like a",
]

COMPROMISE = [
    "hybrid approach", "best of both worlds", "combining the strengths",
    "strikes a balance", "a balanced approach",
]

OVERCLAIM = [
    "thoroughly tested", "fully tested", "rigorously tested",
    "extensively tested", "all edge cases", "comprehensively verified",
    "production-ready",
]

# "from X to Y" spans whose endpoints were chosen for cadence. Numeric
# ranges are legitimate and excluded.
FALSE_RANGE = re.compile(
    r"\bfrom\s+(?![\d(])[^,;.:()\n]{3,45}?\s+to\s+(?![\d(])[^,;.:()\n]{3,45}",
    re.I)

GLOSS = [
    r"\b\w+,\s+which is\b", r"\b\w+,\s+which means\b",
    r"\b\w+,\s+that is\b", r"\b\w+,\s+i\.e\.", r"\bin other words\b",
    r"\bessentially\b", r"\bin effect\b",
]

ATTRIBUTION = [
    "researchers have shown", "studies show", "studies suggest",
    "it is widely accepted", "it is well known", "it's well known",
    "the literature", "experts agree", "the consensus is",
    "the field moved on", "prior attempts", "this was tried",
    "it has long been", "as is well known",
]

CITATION_MARKERS = [
    r"\(\s*\d{4}\s*\)", r"\[\d+\]", r"et al", r"https?://",
    r"\bp\.\s*\d+", r"\bpp\.\s*\d+", r"§", r"\bibid\b", r"doi",
    r"\bJSL\b", r"\bLICS\b", r"\barXiv\b",
]

# Digits that stand as figures. Digits inside a technical name (2EXPTIME,
# FO2, Ed25519) are exempt under the prose standard, so reject a match
# followed immediately by a letter.
NUMERIC = r"(?<![\w.])\d[\d,.]*(?![\w])\s*(%|percent|×)?"


@dataclass
class Finding:
    line: int
    cls: str
    position: str
    text: str
    test: str


def sentences(block):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(\u2200\u2203])", block)
    return [p for p in parts if p.strip()]


def has_citation(text):
    return any(re.search(p, text, re.I) for p in CITATION_MARKERS)


def word_count(text):
    return len(re.findall(r"\b[\w'\u2019-]+\b", text))


def find_series(sent):
    """Detect three-or-more item series. Returns the final item when found."""
    m = re.search(
        r"([^,;:()]+),\s+([^,;:()]+?),?\s+(?:and|or|nor)\s+([^,;.:()]+)", sent
    )
    if not m:
        return None
    items = [m.group(1).strip(), m.group(2).strip(), m.group(3).strip()]
    if any(word_count(i) < 1 for i in items):
        return None
    if all(word_count(i) > 14 for i in items):
        return None
    return items


# --- Arity distribution -------------------------------------------------
#
# A document-level statistic, distinct from the per-list check above. Cadence
# picks the arity when evidence has not, so lengths clustering at three
# indicate generation by shape. Evidence does not arrive in threes reliably.
#
# Two populations, kept apart because their ranges and their error rates
# differ.
#
# A bullet run is read off the markup and is counted exactly. It can hold two
# items or seven, so its distribution is free to show a spread.
#
# A prose comma-series is inferred from punctuation and is not exact. A
# sentence-initial adjunct followed by a conjoined predicate has the same
# surface as a three-item list: "In 1918, Strunk wrote X and Y" reads as a
# triad on punctuation alone. The subordinator guard below exists for that
# case, because that error lands on arity three, which is the arity the test
# looks for.
#
# What survives the guards, measured over one 211-line document: ten spans, six
# counted right, four counted low. The four low counts come from a run that
# stopped at an early coordinator and from a run that crossed two code spans.
# Both push arity up from three, so the residual error works against the
# trigger rather than manufacturing it. The prose row is a prompt to go and
# count by reading; the bullet row is a count.

SERIES_SPAN = re.compile(r"[^,;:()]+(?:,\s+[^,;:()]+)+\s+(?:and|or|nor)\s+[^,;:()]+")
BULLET = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+\S")

PROSE_FLOOR = 8      # noisier population, so it needs more cases to speak
BULLET_FLOOR = 4


def series_arity(span):
    """Item count of one comma-series, with or without the serial comma."""
    parts = [p.strip() for p in re.split(r",\s*", span) if p.strip()]
    if not parts:
        return 0, []
    last = parts[-1]
    m = re.match(r"(?:and|or|nor)\s+(\S.*)$", last, re.I)
    if m:                                       # "A, B, and C"
        return len(parts), parts[:-1] + [m.group(1)]
    m = re.search(r"^(.*?)\s+(?:and|or|nor)\s+(\S.*)$", last, re.I)
    if m:                                       # "A, B and C"
        return len(parts) + 1, parts[:-1] + [m.group(1), m.group(2)]
    return len(parts), parts


# A coordinate item does not open with a subordinator. A comma-run whose parts
# do is a main clause with an adjunct hanging off it, which is the shape that
# masquerades as a triad. This guard removed six of the seven false hits in the
# sample it was written against, and cost none of the nine true ones. One
# document is one document, so expect it to behave worse elsewhere.
SUBORDINATOR = re.compile(
    r"^(?:when|where|whenever|wherever|while|if|unless|once|after|before|"
    r"because|since|although|though|whereas|until|so that|given|assuming|"
    r"including|following|provided)\b", re.I)


def usable_series(span):
    """Arity of a span that survives the guards, else None.

    The first two guards are the ones find_series applies, for the same reason:
    an empty item or a set of clause-length items is a punctuation accident
    rather than a list.
    """
    arity, items = series_arity(span)
    if arity < 3 or not items:
        return None
    if any(word_count(i) < 1 for i in items):
        return None
    if all(word_count(i) > 14 for i in items):
        return None
    if any(SUBORDINATOR.match(i) for i in items):
        return None
    if span.count("`") % 2:
        return None                             # the run crossed a code span
    return arity


def bullet_runs(lines):
    """Item counts of the bullet lists, one entry per list.

    An indent change or a paragraph of running text ends a run.

    A blank line ends a run only where no item has yet spilled onto a second
    line. A tight list separated from the next by a blank is two lists, and
    counting them as one turns four threes into a twelve and hides exactly what
    the scan looks for. A loose list, whose items are multi-line, keeps its
    blanks. The case the rule cannot see is a loose list of one-line items,
    which it splits; that drops runs below the floor rather than inventing
    them.
    """
    runs = []
    indent, start, n, tight = None, 0, 0, True

    def close():
        if n >= 2:
            runs.append((start, n))

    for i, line in enumerate(lines, 1):
        m = BULLET.match(line)
        if m:
            here = len(m.group(1).expandtabs(4))
            if indent is None:
                indent, start, n, tight = here, i, 1, True
            elif here == indent:
                n += 1
            else:
                close()
                indent, start, n, tight = here, i, 1, True
        elif line.strip() == "":
            if indent is not None and tight:
                close()
                indent, start, n, tight = None, 0, 0, True
        else:
            if indent is not None and len(line) - len(line.lstrip()) > indent:
                tight = False                   # the item continues on this line
            else:
                close()
                indent, start, n, tight = None, 0, 0, True
    close()
    return runs


def histogram(pairs):
    """Arity -> count, for display."""
    out = {}
    for _, a in pairs:
        out[a] = out.get(a, 0) + 1
    return dict(sorted(out.items()))


def clustered(pairs, floor):
    """True when enough lists exist and two thirds of them sit at three."""
    if len(pairs) < floor:
        return False
    threes = sum(1 for _, a in pairs if a == 3)
    return threes * 3 >= len(pairs) * 2


def outside_fences(lines):
    """The lines, with fenced code blocks blanked out.

    Blanked rather than removed, so line numbers stay the document's own.
    """
    out, fenced = [], False
    for line in lines:
        if line.lstrip().startswith("```"):
            fenced = not fenced
            out.append("")
            continue
        out.append("" if fenced else line)
    return out


def scan_text(text):
    findings = []
    prose_arity = []
    lines = text.split("\n")
    bullet_arity = bullet_runs(outside_fences(lines))
    paragraphs = []
    buf, start = [], 1
    for i, line in enumerate(lines, 1):
        if line.strip() == "":
            if buf:
                paragraphs.append((start, "\n".join(buf)))
                buf = []
        else:
            if not buf:
                start = i
            buf.append(line)
    if buf:
        paragraphs.append((start, "\n".join(buf)))

    for pstart, para in paragraphs:
        if para.lstrip().startswith(("```", "|", "    ")):
            continue
        sents = sentences(para)
        cursor = 0
        for si, sent in enumerate(sents):
            at = para.find(sent, cursor)
            if at == -1:
                at = cursor
            line = pstart + para[:at].count("\n")
            cursor = at + len(sent)
            low = sent.lower()
            final = si == len(sents) - 1
            pos = "paragraph-final" if final else "mid-paragraph"

            for m in SERIES_SPAN.finditer(sent):
                a = usable_series(m.group(0))
                if a is not None:
                    prose_arity.append((line, a))

            items = find_series(sent)
            if items:
                neg = sum(1 for i in items if i.lower().startswith(("no ", "not ", "never")))
                cls = "negated-series" if neg >= 2 else "triad"
                findings.append(Finding(
                    line, cls, f"{pos}; final item",
                    items[-1][:90],
                    "Restate the final item alone, with its own quantifier. "
                    "Check it against a source before the other two.",
                ))

            for pat, label in [
                (r"\bnot\s+[^,.;]{2,60},?\s+but\b", "not X but Y"),
                (r"\bisn'?t\s+[^,.;]{2,60}\.\s*It'?s\b", "isn't X. It's Y"),
                (r"\bless\s+[^,.;]{2,40}\s+than\b", "less X than Y"),
                (r"\bnot only\b[^.]{2,80}\bbut also\b", "not only / but also"),
                (r"\brather than\b", "rather than"),
                (r"\bis not\s+[^,.;]{2,60},\s", "is not X, ..."),
                (r",\s*not\s+[a-z][^,.;]{2,60}", ", not X"),
            ]:
                if re.search(pat, sent, re.I):
                    findings.append(Finding(
                        line, "contrastive", f"{pos}; caveat slot", label,
                        "Name who asserted the negated half. If nobody did, "
                        "delete it and ask what qualification belongs there.",
                    ))
                    break

            for w in INTENSIFIERS:
                if re.search(r"\b" + re.escape(w) + r"\b", low):
                    findings.append(Finding(
                        line, "intensifier", pos, w,
                        "Delete. Then treat the gap as a place needing a source.",
                    ))
            for p in PHRASES:
                if p in low:
                    findings.append(Finding(
                        line, "phrase", pos, p, "Delete the phrase, keep the content.",
                    ))
            for a in ATTRIBUTION:
                if a in low:
                    findings.append(Finding(
                        line, "attribution", pos, a,
                        "Name the source or cut the claim. An outcome is not an argument.",
                    ))

            for u in UNIVERSALS:
                if re.search(r"\b" + re.escape(u.strip()) + r"\b", low):
                    findings.append(Finding(
                        line, "universal", pos, u.strip(),
                        "Count the supporting instances. Resize the quantifier.",
                    ))
                    break

            if re.search(NUMERIC, sent) and not has_citation(sent):
                m = re.search(NUMERIC, sent)
                findings.append(Finding(
                    line, "unsourced-figure", pos, m.group(0).strip(),
                    "Attach a source in this sentence or the next, or cut the figure.",
                ))

            for c in CAUSAL:
                if re.search(r"\b" + re.escape(c) + r"\b", low):
                    findings.append(Finding(
                        line, "causal", f"{pos}; clause after '{c}'", c,
                        "State the mechanism. Check that it was read off evidence "
                        "and not composed to fit the effect.",
                    ))
                    break

            for g in GLOSS:
                if re.search(g, sent, re.I):
                    findings.append(Finding(
                        line, "gloss", pos, re.search(g, sent, re.I).group(0)[:60],
                        "Check the gloss against the term's definition, not its morphology.",
                    ))
                    break

            if final and any(re.search(r"\b" + re.escape(u.strip()) + r"\b", low)
                             for u in UNIVERSALS[:6]):
                findings.append(Finding(
                    line, "closing-generalisation", "paragraph-final",
                    sent.strip()[:90],
                    "Paragraph-final generalisations inherit force from the "
                    "paragraph. Check this one on its own.",
                ))

            frame_hit = next(
                ((family, term) for family, terms in FRAME_FAMILIES.items()
                 for term in terms
                 if re.search(r"\b" + re.escape(term.strip()) + r"\b", low)),
                None)
            if frame_hit:
                family, term = frame_hit
                findings.append(Finding(
                    line, "frame", f"{pos}; relation slot",
                    f"{family}: {term.strip()}",
                    "Substitute a plain relation verb (requires, loses, adds, "
                    "secures, explains). If nothing is lost, keep the plain verb. "
                    "Exempt terms with a technical referent in context.",
                ))

            simple_lists = [
                ("register", REGISTER,
                 "Register residue: delete, or substitute the plain word. "
                 "A literal use is not a hit."),
                ("scene-setting", SCENE_SETTING,
                 "Delete the sentence. Where the document still starts "
                 "correctly, it was scene-setting."),
                ("summary-marker", SUMMARY_MARKERS,
                 "Compare the closing against the opening. A sentence-for-"
                 "sentence mapping gets cut; a closing that ranks or decides "
                 "stays."),
                ("toy-example", TOY_EXAMPLE,
                 "Ask what the example decides between two readings of the "
                 "claim. One that no misreading would fail is the definition "
                 "repeated."),
                ("analogy", ANALOGY,
                 "Write the mapping: which part corresponds to which, and "
                 "where does it stop? No mapping, no analogy."),
                ("compromise", COMPROMISE,
                 "Ask what the hybrid loses from each parent. A real "
                 "synthesis can answer; a split difference cannot."),
                ("overclaim", OVERCLAIM,
                 "Point to the run: command, output, the failing case that "
                 "now passes. No pointable run — rewrite as what was done."),
            ]
            for cls_name, terms, test_text in simple_lists:
                hit = next((t for t in terms
                            if re.search(r"\b" + re.escape(t) + r"\b", low)),
                           None)
                if hit:
                    findings.append(Finding(line, cls_name, pos, hit, test_text))

            if final:
                uplift_hit = next((t for t in UPLIFT if t in low), None)
                if uplift_hit:
                    findings.append(Finding(
                        line, "uplift", "paragraph-final", uplift_hit,
                        "A trend needs two observations that establish a "
                        "direction. Ask for them.",
                    ))

            range_match = FALSE_RANGE.search(sent)
            if range_match and not any(ch.isdigit() for ch in range_match.group(0)):
                findings.append(Finding(
                    line, "false-range", pos, range_match.group(0)[:80],
                    "Name three things strictly between the endpoints that "
                    "the text treats. Otherwise state the endpoints as a pair.",
                ))

            hedge_hits = [h for h in HEDGES if re.search(r"\b" + re.escape(h) + r"\b", low)]
            if hedge_hits and not has_citation(sent):
                findings.append(Finding(
                    line, "hedge", pos, hedge_hits[0],
                    "Does the hedge name what is unchecked? If it only lowers "
                    "temperature, cut it and state the claim.",
                ))

            wc = word_count(sent)
            if wc > 25:
                findings.append(Finding(
                    line, "long-sentence", pos, f"{wc} words",
                    "STE limit is 25 words for descriptive text. Shorten the sentence inside its paragraph. Do not split the paragraph into one-line paragraphs.",
                ))

        if para.count("\u2014") > 2:
            findings.append(Finding(
                pstart, "em-dash", "paragraph",
                f"{para.count('\u2014')} em-dashes",
                "One em-dash pair per paragraph at most.",
            ))

    # Document-level. The finding carries the line of the first list in the
    # clustering population, so the reader has somewhere to start.
    for pairs, floor, label, caveat in [
        (bullet_arity, BULLET_FLOOR, "bullet runs", ""),
        (prose_arity, PROSE_FLOOR, "prose series",
         " Discount the hits that are a fronted adjunct plus a conjoined "
         "predicate before reading the figure."),
    ]:
        if clustered(pairs, floor):
            threes = sum(1 for _, a in pairs if a == 3)
            findings.append(Finding(
                min(l for l, _ in pairs), "arity-cluster", "document",
                f"{threes} of {len(pairs)} {label} hold exactly three items "
                f"({histogram(pairs)})",
                "Take each list of three and ask what a fourth item would be. "
                "Where one exists and was omitted for rhythm, add it. Where the "
                "third was added for rhythm, cut it." + caveat,
            ))

    return findings, {"prose": histogram(prose_arity),
                      "bullet": histogram(bullet_arity),
                      "prose_lists": len(prose_arity),
                      "bullet_lists": len(bullet_arity)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--only", default="", help="comma-separated class filter")
    args = ap.parse_args()

    with open(args.path, encoding="utf-8") as fh:
        text = fh.read()

    findings, arity = scan_text(text)
    if args.only:
        keep = {c.strip() for c in args.only.split(",")}
        findings = [f for f in findings if f.cls in keep]

    if args.json:
        print(json.dumps({"findings": [asdict(f) for f in findings],
                          "arity": arity}, indent=2))
        return

    # Printed whether or not it clusters. A flat distribution is the result
    # that says the per-list work is not needed, and it is only readable if
    # the figures appear on a clean run too.
    def row(name, hist, n):
        if not n:
            return f"  {name:<14} none"
        spread = "  ".join(f"{a}:{c}" for a, c in hist.items())
        return f"  {name:<14} {n:>3} list{'' if n == 1 else 's'}   {spread}"

    print(f"arity in {args.path}   (length:count)")
    print(row("bullet runs", arity["bullet"], arity["bullet_lists"]))
    print(row("prose series~", arity["prose"], arity["prose_lists"]))
    print("  ~ inferred from punctuation; count these by reading before "
          "acting on them")
    print()

    if not findings:
        print("No positions flagged.")
        return

    order = ["arity-cluster", "contrastive", "triad", "negated-series",
             "universal", "closing-generalisation", "unsourced-figure",
             "attribution", "causal", "gloss", "frame", "overclaim",
             "compromise", "false-range", "uplift", "summary-marker",
             "scene-setting", "toy-example", "analogy", "register",
             "intensifier", "phrase", "hedge", "long-sentence", "em-dash"]
    findings.sort(key=lambda f: (order.index(f.cls) if f.cls in order else 99, f.line))

    counts = {}
    for f in findings:
        counts[f.cls] = counts.get(f.cls, 0) + 1
    print(f"{len(findings)} positions flagged in {args.path}\n")
    print("  " + "  ".join(f"{k}:{v}" for k, v in counts.items()) + "\n")
    for f in findings:
        print(f"L{f.line:<5} [{f.cls}] {f.position}")
        print(f"        {f.text}")
        print(f"        \u2192 {f.test}\n")


if __name__ == "__main__":
    sys.exit(main())
