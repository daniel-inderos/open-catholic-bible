#!/usr/bin/env python3
"""Align the WEB Catholic Edition (USFM) with the original-language text verse by
verse and write structured JSON.

* Hebrew books (pilot: Ruth): Open Scriptures Hebrew Bible (OSIS/morphhb).
* Greek books (pilot: Tobit, --book TOB): Swete's LXX, both Greek forms of Tobit,
  plus the Revised Version 1895 (WEB-C's base text) and Swete's apparatus.
  See align_greek() below and data/versification/tobit.json.

Usage:
    python3 scripts/align.py                 # Ruth (default)
    python3 scripts/align.py --book TOB      # Tobit -> data/tobit.aligned.json
    python3 scripts/align.py --book TOB --morph-dir sources/lxx-morph
                                             # + opt-in morphology -> data/local/ (git-ignored)

Explicit Ruth form:
    python3 scripts/align.py --book RUT \
        --usfm sources/web-c/09-RUTeng-web-c.usfm \
        --osis sources/morphhb/Ruth.xml \
        --out data/ruth.aligned.json

Output: one record per verse with
    ref, chapter, verse,
    web: {text, footnotes[]}
    hebrew: {text (reading text, qere where marked), text_ketiv, words[], variants[]}

Only the standard library is used so the script runs anywhere Python 3.9+ does.
Verse mapping is 1:1 for Ruth (English and Hebrew versification agree). Tobit
uses the explicit mapping table data/versification/tobit.json.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

OSIS_NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"

# --------------------------------------------------------------------------
# USFM (WEB) parsing
# --------------------------------------------------------------------------

FOOTNOTE_RE = re.compile(r"\\f\s+\+\s+(.*?)\\f\*", re.S)
# cross-references: \x + \xo 2:6 \xt Amos 8:10\x*  (kept out of the verse text)
XREF_RE = re.compile(r"\\x\s+\S+\s+(.*?)\\x\*", re.S)
WORD_RE = re.compile(r"\\\+?w\s+([^|\\]*?)(?:\|[^\\]*?)?\\\+?w\*")


def clean_usfm_inline(s: str) -> str:
    """Strip character markup from a USFM fragment, keeping the words."""
    s = WORD_RE.sub(r"\1", s)
    s = re.sub(r"\\\+?wh\s+([^\\]*?)\\\+?wh\*", r"\1", s)  # Hebrew words in notes
    s = re.sub(r"\\[a-z0-9]+\*?", " ", s)  # any remaining markers
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:?!’”)])", r"\1", s)
    s = re.sub(r"([“‘(])\s+", r"\1", s)
    return s.strip()


def parse_footnote(raw: str) -> dict:
    ref = re.search(r"\\fr\s+([^\\]+)", raw)
    body = re.sub(r"\\fr\s+[^\\]+", "", raw)
    return {"ref": ref.group(1).strip() if ref else None, "text": clean_usfm_inline(body)}


def parse_usfm(path: Path) -> dict[tuple[int, int], dict]:
    text = path.read_text(encoding="utf-8")
    verses: dict[tuple[int, int], dict] = {}
    chapter = 0
    current: tuple[int, int] | None = None
    buf: list[str] = []

    def flush():
        if current is None:
            return
        raw = " ".join(buf)
        xrefs = [re.sub(r"\s+", " ", re.sub(r"\\x[ot]\s*", "", m.group(1))).strip() for m in XREF_RE.finditer(raw)]
        raw = XREF_RE.sub("", raw)
        notes = [parse_footnote(m.group(1)) for m in FOOTNOTE_RE.finditer(raw)]
        body = FOOTNOTE_RE.sub("", raw)
        verses[current] = {"text": clean_usfm_inline(body), "footnotes": notes}
        if xrefs:  # only present where the source has them (Ruth has none)
            verses[current]["cross_references"] = xrefs

    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"\\c\s+(\d+)", line)
        if m:
            flush()
            current, buf = None, []
            chapter = int(m.group(1))
            continue
        # paragraph/poetry markers: keep the remainder of the line
        line = re.sub(r"^\\(p|m|q\d?|pi\d?|nb|li\d?|b)\b\s*", "", line)
        if re.match(r"^\\(id|ide|h|toc\d|mt\d?|ms\d?|s\d?|r|d)\b", line):
            continue
        parts = re.split(r"\\v\s+(\d+)\s*", line)
        if parts[0].strip():
            buf.append(parts[0])
        for i in range(1, len(parts), 2):
            flush()
            current, buf = (chapter, int(parts[i])), [parts[i + 1]]
    flush()
    return verses


# --------------------------------------------------------------------------
# OSIS (morphhb) parsing
# --------------------------------------------------------------------------

def word_record(w: ET.Element, kind: str) -> dict:
    return {
        "surface": (w.text or "").replace("/", ""),
        "segmented": w.text or "",
        "lemma": w.get("lemma"),
        "morph": w.get("morph"),
        "id": w.get("id"),
        "kind": kind,  # "plain" | "ketiv" | "qere"
    }


def parse_osis(path: Path, book_osis: str) -> dict[tuple[int, int], dict]:
    root = ET.parse(path).getroot()
    out: dict[tuple[int, int], dict] = {}
    for verse in root.iter(f"{OSIS_NS}verse"):
        osis_id = verse.get("osisID", "")
        if not osis_id.startswith(book_osis + "."):
            continue
        _, c, v = osis_id.split(".")
        words: list[dict] = []
        variants: list[dict] = []
        reading: list[str] = []  # what is read aloud (qere wins)
        written: list[str] = []  # consonantal tradition (ketiv wins)
        pending_ketiv: dict | None = None

        def emit(token: str, target: list[str], joiner: str = " "):
            if target and target[-1].endswith("־"):
                target[-1] += token
            elif target and joiner == "":
                target[-1] += token
            else:
                target.append(token)

        for el in verse:
            tag = el.tag.replace(OSIS_NS, "")
            if tag == "w":
                if el.get("type") == "x-ketiv":
                    rec = word_record(el, "ketiv")
                    words.append(rec)
                    pending_ketiv = rec
                    emit(rec["surface"], written)
                else:
                    rec = word_record(el, "plain")
                    words.append(rec)
                    emit(rec["surface"], reading)
                    emit(rec["surface"], written)
            elif tag == "seg":
                t = el.get("type")
                mark = el.text or ""
                if t == "x-maqqef":
                    reading[-1:] = [reading[-1] + mark] if reading else []
                    written[-1:] = [written[-1] + mark] if written else []
                elif t in ("x-sof-pasuq", "x-paseq"):
                    for tgt in (reading, written):
                        if tgt:
                            tgt[-1] += mark if t == "x-sof-pasuq" else " " + mark
                elif t in ("x-pe", "x-samekh"):
                    for tgt in (reading, written):
                        tgt.append(mark)
            elif tag == "note" and el.get("type") == "variant":
                rdg = el.find(f"{OSIS_NS}rdg")
                qwords = [word_record(w, "qere") for w in rdg.iter(f"{OSIS_NS}w")] if rdg is not None else []
                words.extend(qwords)
                qtext = " ".join(q["surface"] for q in qwords)
                variant = {
                    "ketiv": pending_ketiv["surface"] if pending_ketiv else None,
                    "ketiv_morph": pending_ketiv["morph"] if pending_ketiv else None,
                    "qere": qtext or None,
                    "qere_morph": " ".join(q["morph"] for q in qwords) or None,
                    "type": (
                        "ketiv-qere" if pending_ketiv and qwords
                        else "ketiv-only (written, not read)" if pending_ketiv
                        else "qere-only (read, not written)"
                    ),
                }
                variants.append(variant)
                if qtext:
                    emit(qtext, reading)
                pending_ketiv = None
            # textual-critical <note n="..."> markers from WLC are ignored here
        out[(int(c), int(v))] = {
            "text": " ".join(reading).strip(),
            "text_ketiv": " ".join(written).strip(),
            "words": words,
            "variants": variants,
        }
    return out



# --------------------------------------------------------------------------
# Greek books (Tobit): Swete's LXX, two Greek forms, RV 1895, Swete apparatus
# --------------------------------------------------------------------------

ASCII_INT = re.compile(r"[0-9]{1,2}")
PUNCT = ".,·;:!?()[]“”‘’'\"᾽᾿ʼ—–-«»"
ROMAN = {r: i for i, r in enumerate(
    "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split(), start=1)}


def norm_word(w: str) -> str:
    return unicodedata.normalize("NFC", w).strip(PUNCT)


def read_swete_tsv(path: Path) -> dict[str, list[str]]:
    """sources/swete/*.tsv (from extract_swete.py) -> {"c:v": [words]}."""
    out: dict[str, list[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        ref, _, words = line.partition("\t")
        out[ref] = words.split()
    return out


def cut(words: list[str], seg: dict, label: str) -> tuple[list[str], str]:
    """Apply a versification segment ({"ref", "from"?, "to"?}) to a verse's words."""
    normed = [norm_word(w) for w in words]

    def find(phrase: str) -> int:
        target = [norm_word(w) for w in phrase.split()]
        for i in range(len(normed) - len(target) + 1):
            if normed[i:i + len(target)] == target:
                return i
        raise SystemExit(f"versification anchor {phrase!r} not found in GI {seg['ref']} ({label})")

    start = find(seg["from"]) if seg.get("from") else 0
    end = find(seg["to"]) if seg.get("to") else len(words)
    part = "whole" if (start, end) == (0, len(words)) else "start" if start == 0 else "end" if end == len(words) else "middle"
    return words[start:end], part


def parse_swete_apparatus(path: Path, max_verse: dict[int, int]) -> dict[str, list[str]]:
    """Split the OCR'd critical apparatus of Swete's Tobit (First1KGreek TEI) by verse.

    Swete's footnotes are keyed by verse numbers, with Roman numerals at chapter
    changes ("... 22 οινοχοος] ... II 1 om δε A ..."). This is a heuristic split
    of OCR text: a bare number starts a new verse entry only if it is larger than
    the previous verse number in that chapter and within the chapter's range.
    """
    xml = path.read_text(encoding="utf-8")
    xml = re.sub(r'<note type="marginal">.*?</note>', " ", xml, flags=re.S)
    notes = re.findall(r'<note type="footnote">(.*?)</note>', xml, flags=re.S)
    text = " ".join(" ".join(n.split()) for n in notes)
    text = text.replace("U+05D0", "ℵ")
    text = re.sub(r"(\w)- (\w)", r"\1\2", text)  # rejoin words hyphenated across OCR lines
    out: dict[str, list[str]] = {}
    chapter, verse, buf = 0, 0, []

    def flush():
        if chapter and verse and buf:
            out.setdefault(f"{chapter}:{verse}", []).append(" ".join(buf).strip(" |"))

    toks = text.split(" ")

    def roman(tok: str) -> str:
        # OCR sometimes uses Greek capitals (Ι, Χ) for Roman numerals
        return tok.replace("Ι", "I").replace("Χ", "X") if re.fullmatch(r"[IVXΙΧ]+", tok) else ""

    i = 0
    while i < len(toks):
        t = toks[i]
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        nxt2 = toks[i + 2] if i + 2 < len(toks) else ""
        r1, r2 = roman(t), roman(nxt)
        if r1 and ROMAN.get(r1) == chapter + 1 and ASCII_INT.fullmatch(nxt):
            flush()
            chapter, verse, buf = chapter + 1, int(nxt), []
            i += 2
            continue
        if r1 and r2 and ROMAN.get(r1 + r2) == chapter + 1 and ASCII_INT.fullmatch(nxt2):  # "V III" = VIII
            flush()
            chapter, verse, buf = chapter + 1, int(nxt2), []
            i += 3
            continue
        if ASCII_INT.fullmatch(t) and chapter and verse < int(t) <= max_verse.get(chapter, 0):
            flush()
            verse, buf = int(t), []
            i += 1
            continue
        if chapter:
            buf.append(t)
        i += 1
    flush()
    return out


def load_morph(path: Path) -> dict[str, list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for rec in data:
        ref = rec["ref"].split(" ", 1)[1]
        out[ref] = [{k: w.get(k) for k in ("surface", "lemma", "parsing", "pos", "confidence")} for w in rec["words"]]
    return out


def align_greek(args) -> int:
    vmap = json.loads(args.versification.read_text(encoding="utf-8"))
    web = parse_usfm(args.usfm)
    rv = parse_usfm(args.rv_usfm)
    gi = read_swete_tsv(args.gi)
    gii = read_swete_tsv(args.gii)
    max_verse: dict[int, int] = {}
    for ref in gi:
        c, v = map(int, ref.split(":"))
        max_verse[c] = max(max_verse.get(c, 0), v)
    app = parse_swete_apparatus(args.apparatus, max_verse)
    lacunae = set(vmap["gii_lacunae"]["refs"])
    morph_gi = morph_gii = None
    if args.morph_dir:
        morph_gi = load_morph(args.morph_dir / "tobit.json")
        morph_gii = load_morph(args.morph_dir / "tobit-sinaiticus.json")

    if set(web) != set(rv):
        raise SystemExit("WEB-C and RV 1895 verse sets differ")

    used: dict[str, list[tuple[int, int]]] = {}  # GI ref -> word spans assigned (coverage check)
    records = []
    for c, v in sorted(web):
        key = f"{c}:{v}"
        segs = vmap["web_to_gi"].get(key, [{"ref": key}])
        gwords: list[str] = []
        segments = []
        for seg in segs:
            if seg["ref"] not in gi:
                raise SystemExit(f"{key}: GI {seg['ref']} missing")
            part_words, part = cut(gi[seg["ref"]], seg, key)
            gwords += part_words
            segments.append({"ref": seg["ref"], "part": part, "text": " ".join(part_words),
                             **({"from": seg["from"]} if seg.get("from") else {}),
                             **({"to": seg["to"]} if seg.get("to") else {})})
            used.setdefault(seg["ref"], []).append((len(part_words), part))
        gi_refs = list(dict.fromkeys(s["ref"] for s in segments))
        remap = segs != [{"ref": key}]

        # other Greek form (GII, Sinaiticus): by GI ref, with explicit exceptions
        gii_refs: list[str] = []
        gii_notes: list[str] = []
        for r in gi_refs:
            ex = vmap["gi_to_gii"].get(r)
            if ex:
                gii_refs += ex["refs"]
                gii_notes.append(f"GI {r}: {ex['note']}")
            else:
                gii_refs.append(r)
        gii_refs = list(dict.fromkeys(gii_refs))
        present = [r for r in gii_refs if r not in lacunae and gii.get(r)]
        missing = [r for r in gii_refs if r in lacunae or not gii.get(r)]
        if missing:
            gii_notes.append(f"Not extant in Sinaiticus: {', '.join(missing)}. {vmap['gii_lacunae']['note']}"
                             if any(m in lacunae for m in missing) else f"No Sinaiticus counterpart for {', '.join(missing)}.")
        status = "present" if present and not missing else "partial" if present else "absent"

        notes = []
        if remap:
            desc = " + ".join(
                f"GI {s['ref']}" + ({"start": " (first part)", "end": " (last part)", "middle": " (middle part)"}.get(s["part"], ""))
                for s in segments)
            notes.append(f"WEB-C {key} = {desc} (English KJV/RV verse division differs from Swete/Rahlfs).")

        rec = {
            "ref": f"Tobit {key}",
            "book": "TOB",
            "chapter": c,
            "verse": v,
            "web": web[(c, v)],
            "rv1895": rv[(c, v)],
            "greek": {
                "form": "GI",
                "witness": "Codex Vaticanus (B), Swete's upper text",
                "refs": gi_refs,
                "segments": segments,
                "text": " ".join(gwords),
                "apparatus": [{"ref": r, "text": t} for r in gi_refs for t in app.get(r, [])],
            },
            "greek_other": {
                "form": "GII",
                "witness": "Codex Sinaiticus (ℵ), Swete's lower text",
                "refs": present,
                "status": status,
                "text": " ".join(" ".join(gii[r]) for r in present) or None,
                "note": " ".join(gii_notes) or None,
            },
            "versification_note": " ".join(notes) or None,
        }
        if morph_gi is not None:
            rec["morphology"] = {
                "source": "OpenScriptorium/lxx-morph (Rahlfs-based; opt-in, not redistributed)",
                "gi": {r: morph_gi.get(r) for r in gi_refs},
                "gii": {r: morph_gii.get(r) for r in present},
            }
        records.append(rec)

    # every GI word must land in exactly one WEB-C verse
    for ref, words in gi.items():
        assigned = sum(n for n, _ in used.get(ref, []))
        if assigned != len(words):
            raise SystemExit(f"GI {ref}: {assigned} of {len(words)} words assigned to WEB-C verses")

    out = args.out
    if args.morph_dir and out == Path("data/tobit.aligned.json"):
        out = Path("data/local/tobit.aligned+morph.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        "book": "TOB",
        "sources": {
            "english": "World English Bible, Catholic Edition (eng-web-c), public domain — ebible.org",
            "english_base": "Revised Version 1895 with Apocrypha (eng-rv), public domain — ebible.org. WEB-C's Tobit is a modernization of this text.",
            "greek": "H. B. Swete, The Old Testament in Greek, vol. II (3rd ed., 1907), Tobit: Codex Vaticanus text (GI). Digitization: eliranwong/LXX-Swete-1930, GPL-3.0 (underlying edition public domain).",
            "greek_other": "Same edition, Codex Sinaiticus text (GII), same digitization.",
            "greek_apparatus": "Swete's critical apparatus (Alexandrinus and other variants), OCR via OpenGreekAndLatin/First1KGreek tlg0527.tlg021, CC BY-SA 4.0. Split by verse heuristically; may contain OCR errors.",
        },
        "greek_form_followed": {
            "form": "GI (short text)",
            "evidence": "WEB-C Tobit is a light modernization of the RV 1895 Apocrypha (same verse division, same marginal notes), and the RV follows the short Greek text of Vaticanus/Alexandrinus: e.g. 1:1-2 lack GII's 'son of Raphael, son of Raguel' and 'behind the west, to the left of Phogor'; 4:7-19 are present (lacking in Sinaiticus); 6:9 'Rages' and 7:1 'Sarah met them' follow GI. Where WEB-C/RV agree with Alexandrinus against Vaticanus, Swete's apparatus (greek.apparatus) shows it.",
        },
        "versification": {
            "table": str(args.versification),
            "summary": "WEB-C/RV verse divisions differ from Swete/Rahlfs at 1:6-7, 1:16-17, 5:4-6:17, 7:8-18, 8:8-9 and 13:14-15 (numbers shift by one in 5:9-6:17 and 7:13-18); elsewhere 1:1. See versification_note on each verse.",
        },
        "morphology": "included (opt-in, local only)" if args.morph_dir else
                      "not included: the only Tobit morphology found (OpenScriptorium/lxx-morph) derives from the CATSS/Rahlfs text, whose license chain is not open; see LICENSES.md and fetch_sources.sh --with-morph",
        "verse_count": len(records),
        "verses": records,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    remapped = sum(1 for r in records if r["versification_note"])
    print(f"wrote {out} ({len(records)} verses, {remapped} with remapped versification, "
          f"GII present/partial/absent = {sum(r['greek_other']['status']=='present' for r in records)}/"
          f"{sum(r['greek_other']['status']=='partial' for r in records)}/{sum(r['greek_other']['status']=='absent' for r in records)}, "
          f"{sum(1 for r in records if r['greek']['apparatus'])} verses with apparatus)")
    return 0


# --------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", default="RUT", help="USFM book code (for the output only)")
    ap.add_argument("--osis-book", default="Ruth", help="OSIS book id used in morphhb")
    ap.add_argument("--usfm", type=Path, default=Path("sources/web-c/09-RUTeng-web-c.usfm"))
    ap.add_argument("--osis", type=Path, default=Path("sources/morphhb/Ruth.xml"))
    ap.add_argument("--out", type=Path, default=None)
    g = ap.add_argument_group("Greek books (--book TOB)")
    g.add_argument("--rv-usfm", type=Path, default=Path("sources/rv1895/41-TOBeng-rv.usfm"))
    g.add_argument("--gi", type=Path, default=Path("sources/swete/Tobit.GI-B.tsv"))
    g.add_argument("--gii", type=Path, default=Path("sources/swete/Tobit.GII-S.tsv"))
    g.add_argument("--apparatus", type=Path, default=Path("sources/first1kgreek/tlg0527.tlg021.1st1K-grc1.xml"))
    g.add_argument("--versification", type=Path, default=Path("data/versification/tobit.json"))
    g.add_argument("--morph-dir", type=Path, default=None,
                   help="opt-in: directory with lxx-morph tobit.json files (output goes to data/local/)")
    args = ap.parse_args(argv)

    if args.book == "TOB":
        if args.usfm == Path("sources/web-c/09-RUTeng-web-c.usfm"):
            args.usfm = Path("sources/web-c/41-TOBeng-web-c.usfm")
        args.out = args.out or Path("data/tobit.aligned.json")
        return align_greek(args)
    args.out = args.out or Path("data/ruth.aligned.json")

    web = parse_usfm(args.usfm)
    heb = parse_osis(args.osis, args.osis_book)

    refs = sorted(set(web) | set(heb))
    missing = [r for r in refs if r not in web or r not in heb]
    if missing:
        print(f"WARNING: verses present in only one source: {missing}", file=sys.stderr)

    records = []
    for c, v in refs:
        records.append({
            "ref": f"{args.osis_book} {c}:{v}",
            "book": args.book,
            "chapter": c,
            "verse": v,
            "web": web.get((c, v)),
            "hebrew": heb.get((c, v)),
        })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps({
        "book": args.book,
        "sources": {
            "english": "World English Bible, Catholic Edition (eng-web-c), public domain — ebible.org",
            "hebrew": "Open Scriptures Hebrew Bible (WLC 4.20 + morphology), CC BY 4.0 — github.com/openscriptures/morphhb",
        },
        "verse_count": len(records),
        "verses": records,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {args.out} ({len(records)} verses, {sum(len(r['hebrew']['variants']) for r in records if r['hebrew'])} ketiv/qere variants)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
