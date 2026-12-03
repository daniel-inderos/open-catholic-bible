#!/usr/bin/env python3
"""Key-term consistency.

For every glossary key term in scope for a book (docs/glossary.json, kind "key-term"), and every verse
where the source word occurs, the English texts are checked against the term's renderings:

  - a `disallowed` rendering        -> failure in adjudication recommended texts, policy-brief (v2)
                                        suggestions and human modified texts; warning in legacy suggestions
  - a `flagged` rendering           -> warning in the strict texts above; counted only for legacy ones
  - no `preferred` rendering at all -> warning in the strict texts above (not for terms whose preferred
                                        list includes "(untranslated)")

Where the source word occurs is decided from the aligned data, without AI:
  - Hebrew (Ruth): Strong's numbers in the OSHB lemmas, plus morphology where one root gives two glossary
    terms (גֹּאֵל go'el = participle of 1350, גָּאַל ga'al = the other verb forms);
  - Greek (Tobit): the committed data has no lemmas (the only open morphology has an unclear license), so
    the GI text is matched, accents stripped, against fixed inflected forms (GREEK_FORMS).
A term in scope with no detector is checked in every verse and reported in the notes.

Renderings match on whole words. A rendering written in capitals ("LORD", "the Lord GOD") matches
case-sensitively; others ignore case. "father(s)" matches "father" and "fathers". Parenthetical remarks in
a rendering ("stone (for petra in Matt 16:18)") are dropped.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from checks.common import BOOK_CODES, Result, main, targets  # noqa: E402
import policy  # noqa: E402
import review_data as rd  # noqa: E402


# --- detectors: does the source word occur in this verse? ---------------------------------------------

def hebrew_words(v: dict) -> list[tuple[set[str], str]]:
    """[(Strong's numbers, morphology)] per OSHB word of the verse."""
    return [(set(re.findall(r"\d+", w["lemma"])), w["morph"]) for w in v["hebrew"]["words"] if w["kind"] != "ketiv"]


def has(ws, *nums: str, morph: str | None = None, not_morph: str | None = None) -> bool:
    return any(set(nums) & s and (morph is None or re.search(morph, m)) and (not_morph is None or not re.search(not_morph, m))
               for s, m in ws)


def followed_by(ws, first: set[str], second: set[str]) -> bool:
    return any(first & a[0] and second & b[0] for a, b in zip(ws, ws[1:]))


YHWH = {"3068", "3069"}
HEBREW = {
    "yhwh": lambda ws: has(ws, *YHWH),
    "adonai-yhwh": lambda ws: followed_by(ws, {"136"}, YHWH),
    "yhwh-tseva-ot": lambda ws: followed_by(ws, YHWH, {"6635"}),
    "shaddai": lambda ws: has(ws, "7706"),
    "hesed": lambda ws: has(ws, "2617"),
    "go-el": lambda ws: has(ws, "1350", morph=r"Vqr"),
    "ga-al": lambda ws: has(ws, "1350", morph=r"V", not_morph=r"Vqr"),
    "ge-ullah": lambda ws: has(ws, "1353"),
    "mo-aviyyah": lambda ws: has(ws, "4125", morph=r"Ngf"),
    "hinneh": lambda ws: has(ws, "2009"),
    "ben-adam": lambda ws: followed_by(ws, {"1121"}, {"120"}),
    "almah": lambda ws: has(ws, "5959"),
}

# Inflected forms, lower case without accents or breathings.
GREEK_FORMS = {
    "kyrios": r"κυρι(?:ος|ου|ω|ον|ε)",
    "idou": r"ιδου",
    "eleemosyne": r"ελεημοσυν(?:η|ης|ην|αι|ας|ων|αις)",
    "daimonion": r"δαιμονι(?:ον|ου|ω|α|ων|οις)",
    "pater-pateres": r"πατ(?:ηρ|ερ|ρος|ρι|ερα|ερες|ερων|ρασιν|ερας)",
    "adelphos-tobit": r"αδελφ(?:ος|ου|ω|ον|ε|οι|ων|οις|ους|η|ης|ην|αι|ας)",
    "adelphos": r"αδελφ(?:ος|ου|ω|ον|ε|οι|ων|οις|ους)",
    "adelphe": r"αδελφ(?:η|ης|ην|αι|ας|ων)",
    "dikaiosyne": r"δικαιοσυν(?:η|ης|ην|αι|ας)",
    "dikaioo": r"δικαιο(?:ω|ι|υ|θ)\w*",
    "pistis": r"πιστ(?:ις|εως|ει|ιν)",
    "parthenos": r"παρθεν(?:ος|ου|ω|ον|οι)",
    "ekklesia": r"εκκλησι(?:α|ας|ᾳ|αν|αι|ων|αις)",
}


def greek_norm(s: str) -> str:
    """Lower case, no accents or breathings, final sigma as σ."""
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if unicodedata.category(ch) != "Mn")
    return s.lower().replace("ς", "σ")


def greek_detector(pattern: str):
    rx = re.compile(r"(?<!\w)(?:" + greek_norm(pattern) + r")(?!\w)")
    return lambda v: bool(rx.search(greek_norm(v["greek"]["text"])))


def detector(entry: dict):
    """Function(aligned verse) -> bool, or None if this term has no detector."""
    if entry["language"] == "hebrew" and entry["id"] in HEBREW:
        f = HEBREW[entry["id"]]
        return lambda v: "hebrew" in v and f(hebrew_words(v))
    if entry["language"] == "greek" and entry["id"] in GREEK_FORMS:
        g = greek_detector(GREEK_FORMS[entry["id"]])
        return lambda v: "greek" in v and g(v)
    return None


# --- renderings ---------------------------------------------------------------------------------------

def rendering_re(r: str, stem: bool = False) -> re.Pattern | None:
    r = re.sub(r"\s*\((?!e?s\))[^)]*\)", "", r).strip()  # drop "(untranslated)", "(for petra ...)"; keep "(s)"
    if not r:
        return None
    body = re.sub(r"\\\((e?s)\\\)", r"(?:\1)?", re.escape(r))  # "father(s)" -> father(?:s)?
    caps = sum(ch.isupper() for ch in r) >= 2 and r.split()[-1].isupper()
    suffix = r"\w*" if stem and not caps else r"(?:s|es)?"
    return re.compile(r"(?<![\w-])" + body + suffix + r"(?![\w-])", 0 if caps else re.I)


def run() -> Result:
    r = Result("key-terms", "key terms follow the glossary's preferred / disallowed renderings")
    gl = policy.load_glossary()
    per_book: dict[str, list] = {}
    for slug in sorted(BOOK_CODES):
        if not (rd.DATA / f"{slug}.aligned.json").exists():
            continue
        terms = []
        for e in policy.glossary_for(gl, BOOK_CODES[slug]):
            if e["kind"] != "key-term":
                continue
            det = detector(e)
            if det is None:
                r.note(f"{slug}: no source-word detector for {e['id']}; its disallowed renderings are checked in every verse")
            terms.append({
                "e": e, "det": det,
                "disallowed": [(x, rx) for x in e["disallowed"] if (rx := rendering_re(x))],
                "flagged": [(x, rx) for x in e["flagged"] if (rx := rendering_re(x))],
                "preferred": [rx for x in e["preferred"] if (rx := rendering_re(x, stem=True))],
                "check_missing": not any("(untranslated)" in x for x in e["preferred"]),
            })
        al = rd.aligned(slug)
        occurs = {t["e"]["id"]: {k for k, v in al.items() if t["det"] is None or t["det"](v)} for t in terms}
        r.note(f"{slug}: {len(terms)} key terms in scope; source word found in " +
               ", ".join(f"{i} {len(ks)}" for i, ks in occurs.items()) + " verses")
        per_book[slug] = (terms, occurs)
    legacy_flagged: Counter = Counter()
    for t in targets(include_web=False):
        if t.slug not in per_book:
            continue
        terms, occurs = per_book[t.slug]
        r.checked += 1
        for term in terms:
            e = term["e"]
            if t.ref not in occurs[e["id"]]:
                continue
            label = f"{e['id']} ({e['transliteration']})"
            for x, rx in term["disallowed"]:
                if rx.search(t.text):
                    (r.fail if t.strict else r.warn)(f"{t.where}: disallowed rendering \"{x}\" for {label}; "
                                                     f"preferred: {', '.join(e['preferred'])}")
            for x, rx in term["flagged"]:
                if rx.search(t.text):
                    if t.strict:
                        r.warn(f"{t.where}: flagged rendering \"{x}\" for {label} needs a reason (policy {', '.join(e['policy'])})")
                    else:
                        legacy_flagged[e["id"]] += 1
            if t.strict and term["check_missing"] and term["det"] is not None and term["preferred"] \
                    and not any(rx.search(t.text) for rx in term["preferred"]):
                r.warn(f"{t.where}: {label} occurs in the source but none of the preferred renderings "
                       f"({', '.join(e['preferred'])}) is used")
    if legacy_flagged:
        r.note("flagged renderings in legacy suggestions (not reported one by one): " +
               ", ".join(f"{k} {n}" for k, n in sorted(legacy_flagged.items())))
    return r


if __name__ == "__main__":
    sys.exit(main(run))
