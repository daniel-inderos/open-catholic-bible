#!/usr/bin/env python3
"""Extract one book from the eliranwong/LXX-Swete-1930 word database into a
small per-verse TSV that can be committed and checksummed.

Usage:
    python3 -I scripts/extract_swete.py <versification.csv> <words.csv> <book-id> <out.tsv>

<book-id> is the id used in Swete_versification.csv, e.g. "Tob" (Tobit, Codex
Vaticanus text, Swete's upper text) or "Tbs" (Tobit, Codex Sinaiticus text,
Swete's lower text). Output: one line per verse, "<chapter>:<verse>\\t<words>",
words separated by single spaces exactly as in the upstream database. Verses
that are empty upstream (lacunae in the manuscript) are written with an empty
second column so the lacuna stays visible.

Standard library only; run with -I because the inputs are downloaded files.
"""
from __future__ import annotations

import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        sys.exit(__doc__)
    vfile, wfile, book, out = Path(argv[1]), Path(argv[2]), argv[3], Path(argv[4])
    rows = [line.rstrip("\n").split("\t") for line in vfile.read_text(encoding="utf-8").splitlines() if line.strip()]
    starts = [(int(n), ref) for n, ref in rows]
    wanted = [(i, ref) for i, (_, ref) in enumerate(starts) if ref.split(".")[0] == book]
    if not wanted:
        sys.exit(f"book {book!r} not found")
    lo = starts[wanted[0][0]][0]
    hi = starts[wanted[-1][0] + 1][0] if wanted[-1][0] + 1 < len(starts) else None
    words: dict[int, str] = {}
    with wfile.open(encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            n = int(parts[0])
            if n >= lo and (hi is None or n < hi):
                words[n] = parts[1] if len(parts) > 1 else ""
    lines = []
    for i, ref in wanted:
        s = starts[i][0]
        e = starts[i + 1][0] if i + 1 < len(starts) else max(words) + 1
        toks = [words[k] for k in range(s, e) if words.get(k)]
        lines.append(f"{ref.split('.', 1)[1]}\t{' '.join(toks)}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(lines)} verses)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
