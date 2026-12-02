#!/usr/bin/env bash
# Re-download the pilot's source texts and verify them against the committed hashes.
# Usage: scripts/fetch_sources.sh   (run from the repo root)
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

echo "Fetching WEB Catholic Edition (USFM)…"
curl -fsSL -o "$tmp/webc.zip" https://ebible.org/Scriptures/eng-web-c_usfm.zip
unzip -q -o "$tmp/webc.zip" -d "$tmp/webc"
mkdir -p "$root/sources/web-c"
cp "$tmp/webc/09-RUTeng-web-c.usfm" "$tmp/webc/copr.htm" "$root/sources/web-c/"

echo "Fetching Open Scriptures Hebrew Bible (morphhb) Ruth…"
mkdir -p "$root/sources/morphhb"
curl -fsSL -o "$root/sources/morphhb/Ruth.xml" https://raw.githubusercontent.com/openscriptures/morphhb/master/wlc/Ruth.xml
curl -fsSL -o "$root/sources/morphhb/LICENSE.md" https://raw.githubusercontent.com/openscriptures/morphhb/master/LICENSE.md

echo "Verifying checksums (a mismatch means upstream changed; re-run align.py and re-review affected verses)…"
cd "$root"
shasum -a 256 -c <<'EOF'
5d018c3ee8eb9f9c064def6eb787403eccf81f528920c0ad77da32c9fb9bbdb7  sources/web-c/09-RUTeng-web-c.usfm
fb6a2660383c7176941cb87b2be182ef634b66d49d057635869f4d9cb1f0a11e  sources/morphhb/Ruth.xml
EOF
