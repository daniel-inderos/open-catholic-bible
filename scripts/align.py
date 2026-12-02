#!/usr/bin/env python3
"""Align the WEB Catholic Edition (USFM) with the Open Scriptures Hebrew Bible
(OSIS/morphhb) verse by verse and write structured JSON.

Usage:
    python3 scripts/align.py --book RUT \
        --usfm sources/web-c/09-RUTeng-web-c.usfm \
        --osis sources/morphhb/Ruth.xml \
        --out data/ruth.aligned.json

Output: one record per verse with
    ref, chapter, verse,
    web: {text, footnotes[]}
    hebrew: {text (reading text, qere where marked), text_ketiv, words[], variants[]}

Only the standard library is used so the script runs anywhere Python 3.9+ does.
Verse mapping is 1:1 for Ruth (English and Hebrew versification agree); for
books where they differ, add a mapping table (see README "Versification").
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

OSIS_NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"

# --------------------------------------------------------------------------
# USFM (WEB) parsing
# --------------------------------------------------------------------------

FOOTNOTE_RE = re.compile(r"\\f\s+\+\s+(.*?)\\f\*", re.S)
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
        notes = [parse_footnote(m.group(1)) for m in FOOTNOTE_RE.finditer(raw)]
        body = FOOTNOTE_RE.sub("", raw)
        verses[current] = {"text": clean_usfm_inline(body), "footnotes": notes}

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

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", default="RUT", help="USFM book code (for the output only)")
    ap.add_argument("--osis-book", default="Ruth", help="OSIS book id used in morphhb")
    ap.add_argument("--usfm", type=Path, default=Path("sources/web-c/09-RUTeng-web-c.usfm"))
    ap.add_argument("--osis", type=Path, default=Path("sources/morphhb/Ruth.xml"))
    ap.add_argument("--out", type=Path, default=Path("data/ruth.aligned.json"))
    args = ap.parse_args(argv)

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
