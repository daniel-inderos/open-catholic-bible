#!/usr/bin/env python3
"""JSON Schema validity.

Every JSON file of the project (data/, reviews/, docs/, licenses.json; git-tracked or new but not ignored)
must match exactly one rule in RULES below and validate against that schema (JSON Schema 2020-12,
schemas/*.schema.json; the human-verdict files use their existing reviews/human/schema.json). A JSON file
that no rule covers fails, so a new kind of file cannot slip in unvalidated. The schemas themselves are
checked against the 2020-12 meta-schema.

Annotation files are validated by format: `"schema_version": 2` (written to the policy brief) against
annotations-v2, anything else against the legacy annotations-v1 schema, which describes the pre-policy
reviews as they are (they are history and are not rewritten).

Needs the `jsonschema` package (requirements-ci.txt).
"""
from __future__ import annotations

import fnmatch
import json
import subprocess
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from checks.common import ROOT, Result, main  # noqa: E402

SCHEMAS = ROOT / "schemas"
HUMAN_SCHEMA = "reviews/human/schema.json"
SKIP = "(not validated)"
META = "(meta-schema)"

# (glob over the repo-relative path, schema file). First match wins.
RULES: list[tuple[str, str]] = [
    ("schemas/*.schema.json", META),
    (HUMAN_SCHEMA, META),
    ("vercel.json", SKIP),  # Vercel's own config format, validated by Vercel
    ("data/*.aligned.json", "aligned.schema.json"),
    ("data/versification/*.json", "versification.schema.json"),
    ("reviews/*.annotations.json", "annotations"),
    ("reviews/*/*.annotations.json", "annotations"),
    ("reviews/comparison/*.claude-vs-gemini.json", "comparison.schema.json"),
    ("reviews/comparison/*.three-way.judgments.json", "three-way-judgments.schema.json"),
    ("reviews/comparison/*.three-way.json", "three-way.schema.json"),
    ("reviews/comparison/*.judgments.json", "judgments.schema.json"),
    ("reviews/adjudication/*.adjudication.json", "adjudication.schema.json"),
    ("reviews/derived/stats.json", "derived-stats.schema.json"),
    ("reviews/derived/tracks.json", "derived-tracks.schema.json"),
    ("reviews/derived/suggestions.json", "derived-suggestions.schema.json"),
    ("reviews/human/*.json", HUMAN_SCHEMA),
    ("reviews/manifest.json", "manifest.schema.json"),
    ("reviews/prompts/index.json", "prompts-index.schema.json"),
    ("reviews/*.review.json", "review.schema.json"),
    ("reviews/*/*.review.json", "review.schema.json"),
    ("docs/glossary.json", "glossary.schema.json"),
    ("licenses.json", "licenses.schema.json"),
]
EXCLUDE_PREFIXES = ("web/", "sources/", "data/local/", "node_modules/")


def project_json_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", "*.json"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    return sorted({f for f in out if f and not f.startswith(EXCLUDE_PREFIXES) and (ROOT / f).exists()})


def rule_for(path: str) -> str | None:
    return next((schema for pattern, schema in RULES if fnmatch.fnmatch(path, pattern)), None)


def annotations_schema(doc) -> str:
    return "annotations-v2.schema.json" if isinstance(doc, dict) and doc.get("schema_version") == 2 else "annotations-v1.schema.json"


def load_validators():
    """{schema name: validator}, with every schema in schemas/ (and the human-verdict schema) registered for $refs."""
    from jsonschema import Draft202012Validator, FormatChecker
    from referencing import Registry, Resource

    docs: dict[str, dict] = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(SCHEMAS.glob("*.schema.json"))}
    docs[HUMAN_SCHEMA] = json.loads((ROOT / HUMAN_SCHEMA).read_text(encoding="utf-8"))
    registry = Registry().with_resources(
        (d.get("$id", name), Resource.from_contents(d)) for name, d in docs.items())
    fc = FormatChecker()
    return docs, {name: Draft202012Validator(d, registry=registry, format_checker=fc) for name, d in docs.items()}


def describe(err) -> str:
    from jsonschema.exceptions import best_match
    if err.validator in ("anyOf", "oneOf") and err.context:
        err = best_match(err.context)  # the closest alternative says what is actually wrong
    loc = "/".join(str(p) for p in err.absolute_path) or "(root)"
    msg = err.message if len(err.message) < 240 else err.message[:240] + "…"
    return f"at {loc}: {msg}"


def validate(validator, doc, limit: int = 8) -> list[str]:
    errors = sorted(validator.iter_errors(doc), key=lambda e: list(map(str, e.absolute_path)))
    out = [describe(e) for e in errors[:limit]]
    if len(errors) > limit:
        out.append(f"... and {len(errors) - limit} more errors")
    return out


def legacy_deviations(r: Result, f: str, doc: dict, common: dict) -> None:
    """Warn (not fail) where a legacy annotations file passes only because annotations-v1 allows its old format."""
    if not isinstance(doc, dict):
        return
    canonical = set(common["$defs"]["issueType"]["enum"])
    if "book" not in doc:
        r.warn(f"{f}: legacy file without a `book` field (the book is implied by the file name)")
    for gid, g in (doc.get("global_issues") or {}).items():
        if isinstance(g, dict) and g.get("issue_type") not in canonical:
            r.warn(f"{f}: global issue {gid} has legacy issue_type {g.get('issue_type')!r} (allowed only by annotations-v1)")


def run() -> Result:
    r = Result("json-schemas", "every project JSON file validates against its schema")
    try:
        from jsonschema import Draft202012Validator
    except ImportError:
        r.fail("the jsonschema package is not installed: pip install -r requirements-ci.txt")
        return r
    docs, validators = load_validators()
    for name, d in docs.items():
        try:
            Draft202012Validator.check_schema(d)
        except Exception as e:  # jsonschema.SchemaError
            r.fail(f"{'schemas/' + name if '/' not in name else name}: not a valid 2020-12 schema: {getattr(e, 'message', e)}")
    used: dict[str, int] = {}
    for f in project_json_files():
        schema = rule_for(f)
        if schema is None:
            r.fail(f"{f}: no schema covers this file (add a rule in scripts/checks/schemas.py)")
            continue
        if schema in (SKIP, META):
            continue
        try:
            doc = json.loads((ROOT / f).read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            r.fail(f"{f}: not valid JSON: {e}")
            continue
        if schema == "annotations":
            schema = annotations_schema(doc)
            if schema == "annotations-v1.schema.json":
                legacy_deviations(r, f, doc, docs["common.schema.json"])
        r.checked += 1
        used[schema] = used.get(schema, 0) + 1
        for e in validate(validators[schema], doc):
            r.fail(f"{f} ({schema}) {e}")
    unused = sorted(set(docs) - set(used) - {"common.schema.json"})
    if unused:
        r.note("schemas with no file to validate yet: " + ", ".join(unused))
    r.note("files per schema: " + ", ".join(f"{k} {v}" for k, v in sorted(used.items())))
    return r


if __name__ == "__main__":
    sys.exit(main(run))
