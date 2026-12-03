#!/usr/bin/env python3
"""Export an English-only text: no Hebrew, Greek or other source-language script.

This is the route for the project's eventual CC0 English text file. Everything Greek or Hebrew
in this repository either keeps its own license (the Swete digitizations: GPL-3.0 / CC BY-SA 4.0;
OSHB morphology: CC BY 4.0) or is better left out of a reading text, so the CC0 file is built
from the English alone and the script refuses to write anything that contains Greek or Hebrew
characters.

Today the English is WEB-C, unchanged (public domain). When human-approved revisions exist,
they will be applied here, and the output will need a new name: "World English Bible" is a
trademark of eBible.org and may not be used for a modified text.

Output: one line per verse, "<Book> <chapter>:<verse><TAB><text>". WEB-C footnotes are left out
by default; with --footnotes, footnotes are appended after the verse as "[note: ...]", and any
footnote containing Hebrew or Greek (WEB-C quotes the Hebrew in a few) is dropped and reported.

Usage:
  python3 scripts/export_english.py --book ruth            # to stdout
  python3 scripts/export_english.py --book ruth tobit --out exports/english.txt
"""
from __future__ import annotations

import argparse
import re
import sys

import review_data as rd

SOURCE_SCRIPT = re.compile(r"[Ͱ-Ͽἀ-῿֐-׿܀-ݏ]")


def export(books: list[str], footnotes: bool = False) -> tuple[str, list[str]]:
    lines, dropped = [], []
    for slug in books:
        j = rd.load_json(rd.DATA / f"{slug}.aligned.json")
        name = rd.BOOKS[j["book"]][1] if j.get("book") in rd.BOOKS else slug.title()
        for v in j["verses"]:
            text = v["web"]["text"]
            if footnotes:
                for f in v["web"].get("footnotes", []):
                    if SOURCE_SCRIPT.search(f["text"]):
                        dropped.append(f"{name} {v['chapter']}:{v['verse']}: footnote with source-language text left out")
                    else:
                        text += f" [note: {f['text']}]"
            line = f"{name} {v['chapter']}:{v['verse']}\t{text}"
            if SOURCE_SCRIPT.search(line):
                raise SystemExit(f"refusing to export {name} {v['chapter']}:{v['verse']}: it contains Greek or Hebrew script")
            lines.append(line)
    return "\n".join(lines) + "\n", dropped


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--book", nargs="+", default=["ruth", "tobit"])
    ap.add_argument("--footnotes", action="store_true")
    ap.add_argument("--out")
    args = ap.parse_args()
    text, dropped = export(args.book, args.footnotes)
    for d in dropped:
        print(f"note: {d}", file=sys.stderr)
    if args.out:
        out = rd.ROOT / args.out if not args.out.startswith("/") else __import__("pathlib").Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"wrote {args.out}: {text.count(chr(10))} verses", file=sys.stderr)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
