#!/usr/bin/env bash
# Re-download the pilot's source texts and verify them against the committed hashes.
# Usage: scripts/fetch_sources.sh [--with-morph]   (run from anywhere)
#
#   --with-morph  also download the OpenScriptorium/lxx-morph Tobit morphology (Rahlfs-based)
#                 into sources/lxx-morph/, which is git-ignored. It is NOT committed because its
#                 license chain is unclear (see LICENSES.md); align.py uses it only when asked.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

with_morph=0
[[ "${1:-}" == "--with-morph" ]] && with_morph=1

# Upstream commits are pinned so the extraction is reproducible.
SWETE_COMMIT=1d3efc3c63bd384a4f3f07ed37eef54b0d45ac33      # eliranwong/LXX-Swete-1930 (2017-06-17)
F1K_COMMIT=ed91552c52530c8f5a3ddf2dd767e899372a804c        # OpenGreekAndLatin/First1KGreek (2026-10-27)
MORPH_COMMIT=c91f6b1e8fb3ba37df701e6ae31f675ace71a2b2      # OpenScriptorium/lxx-morph (opt-in only)

echo "Fetching WEB Catholic Edition (USFM)…"
curl -fsSL -o "$tmp/webc.zip" https://ebible.org/Scriptures/eng-web-c_usfm.zip
mkdir -p "$tmp/webc" && unzip -q -o "$tmp/webc.zip" -d "$tmp/webc"
mkdir -p "$root/sources/web-c"
cp "$tmp/webc/09-RUTeng-web-c.usfm" "$tmp/webc/41-TOBeng-web-c.usfm" "$tmp/webc/copr.htm" "$root/sources/web-c/"

echo "Fetching Revised Version 1895 with Apocrypha (WEB-C's base text for Tobit)…"
curl -fsSL -o "$tmp/rv.zip" https://ebible.org/Scriptures/eng-rv_usfm.zip
mkdir -p "$tmp/rv" && unzip -q -o "$tmp/rv.zip" -d "$tmp/rv"
mkdir -p "$root/sources/rv1895"
cp "$tmp/rv/41-TOBeng-rv.usfm" "$root/sources/rv1895/"
cp "$tmp/rv/copr.htm" "$root/sources/rv1895/copr.htm"

echo "Fetching Open Scriptures Hebrew Bible (morphhb) Ruth…"
mkdir -p "$root/sources/morphhb"
curl -fsSL -o "$root/sources/morphhb/Ruth.xml" https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/Ruth.xml
curl -fsSL -o "$root/sources/morphhb/LICENSE.md" https://raw.githubusercontent.com/openscriptures/morphhb/master/LICENSE.md

echo "Fetching Swete's LXX (eliranwong/LXX-Swete-1930) and extracting Tobit (GI = B text, GII = Sinaiticus text)…"
base="https://raw.githubusercontent.com/eliranwong/LXX-Swete-1930/$SWETE_COMMIT"
curl -fsSL -o "$tmp/vers.csv" "$base/00-Swete_versification.csv"
curl -fsSL -o "$tmp/words.csv" "$base/01-Swete_word_with_punctuations.csv"
mkdir -p "$root/sources/swete"
curl -fsSL -o "$root/sources/swete/LICENSE" "$base/LICENSE"
python3 -I "$root/scripts/extract_swete.py" "$tmp/vers.csv" "$tmp/words.csv" Tob "$root/sources/swete/Tobit.GI-B.tsv"
python3 -I "$root/scripts/extract_swete.py" "$tmp/vers.csv" "$tmp/words.csv" Tbs "$root/sources/swete/Tobit.GII-S.tsv"

echo "Fetching First1KGreek TEI of Swete's Tobit (for Swete's critical apparatus: Alexandrinus etc.)…"
mkdir -p "$root/sources/first1kgreek"
curl -fsSL -o "$root/sources/first1kgreek/tlg0527.tlg021.1st1K-grc1.xml" \
  "https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/$F1K_COMMIT/data/tlg0527/tlg021/tlg0527.tlg021.1st1K-grc1.xml"

if [[ $with_morph -eq 1 ]]; then
  echo "Fetching opt-in Rahlfs-based morphology (OpenScriptorium/lxx-morph) into git-ignored sources/lxx-morph/…"
  mkdir -p "$root/sources/lxx-morph"
  for f in tobit.json tobit-sinaiticus.json; do
    curl -fsSL -o "$root/sources/lxx-morph/$f" \
      "https://raw.githubusercontent.com/OpenScriptorium/lxx-morph/$MORPH_COMMIT/db/seeds/lxx_morph/$f"
  done
  curl -fsSL -o "$root/sources/lxx-morph/LICENSE-DATA" \
    "https://raw.githubusercontent.com/OpenScriptorium/lxx-morph/$MORPH_COMMIT/LICENSE-DATA"
fi

echo "Verifying checksums (a mismatch means upstream changed; re-run align.py and re-review affected verses)…"
cd "$root"
shasum -a 256 -c <<'EOF'
5d018c3ee8eb9f9c064def6eb787403eccf81f528920c0ad77da32c9fb9bbdb7  sources/web-c/09-RUTeng-web-c.usfm
fb6a2660383c7176941cb87b2be182ef634b66d49d057635869f4d9cb1f0a11e  sources/morphhb/Ruth.xml
EOF
shasum -a 256 -c sources/SHA256SUMS.tobit
