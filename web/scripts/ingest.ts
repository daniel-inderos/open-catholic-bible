/**
 * Build-time ingest: reads the repo's data/*.aligned.json and reviews/** and
 * writes the JSON the static site is generated from (web/src/generated/).
 *
 * Reviewers are discovered, not configured: every folder under reviews/ that
 * holds <book>.review.json (or, failing that, <book>.annotations.json) is a
 * reviewer, so a third (or Nth) model appears on the site as soon as its folder
 * exists. Legacy top-level files (reviews/ruth.review.json) are attributed from
 * their `reviewer` field. Comparison files in reviews/comparison/ (pairwise or
 * N-way) are read tolerantly; all agreement statistics are recomputed here
 * from the per-model reviews so they work for any number of models.
 *
 * Run: npm run ingest   (also runs automatically before dev and build)
 */
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { CANON, USFM_ALIASES, slugifyBook } from '../src/lib/canon.ts';
import type {
  Adjudication, BookData, CanonBook, ComparisonInfo, ComparisonNote, GlobalIssue, GlobalIssueCluster, Highlight,
  IndependentAdjudication, IndependentRuling, ModelStats, OriginalText, PairStats, Reviewer, ReviewProvenance,
  SiteSummary, SuggestionJudgment, Verdict, Verse, VerseReview,
} from '../src/lib/types.ts';
import { VERDICTS } from '../src/lib/types.ts';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(process.env.OCB_ROOT ?? path.join(HERE, '..', '..'));
const DATA_DIR = path.join(ROOT, 'data');
const REVIEWS_DIR = path.join(ROOT, 'reviews');
const COMPARISON_DIR = path.join(REVIEWS_DIR, 'comparison');
const ADJUDICATION_DIR = path.join(REVIEWS_DIR, 'adjudication');
const OUT_DIR = path.join(HERE, '..', 'src', 'generated');

const warnings: string[] = [];
const warn = (m: string) => { warnings.push(m); console.warn(`  ! ${m}`); };
const rel = (p: string) => path.relative(ROOT, p).split(path.sep).join('/');
const readJson = (p: string) => JSON.parse(fs.readFileSync(p, 'utf8'));

// ---------------------------------------------------------------- helpers

const ACRONYMS = new Set(['gpt', 'llm', 'ai', 'xl', 'pro']);
const ACRONYM_CASE: Record<string, string> = { gpt: 'GPT', llm: 'LLM', ai: 'AI', xl: 'XL', pro: 'Pro' };

/** "claude-opus-5-5" -> "Claude Opus 5.5"; "gpt-6-2-astra" -> "GPT 6.2 Astra". */
export function labelFromSlug(slug: string): string {
  const parts = slug.split(/[-_]+/).filter(Boolean);
  const out: string[] = [];
  for (const p of parts) {
    const prev = out[out.length - 1];
    if (/^\d+$/.test(p) && prev && /^\d+(\.\d+)*$/.test(prev)) {
      out[out.length - 1] = `${prev}.${p}`;
    } else if (ACRONYMS.has(p.toLowerCase())) {
      out.push(ACRONYM_CASE[p.toLowerCase()]);
    } else {
      out.push(p.charAt(0).toUpperCase() + p.slice(1));
    }
  }
  return out.join(' ');
}

export function slugify(s: string): string {
  return s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
}

const isVerdict = (v: unknown): v is Verdict => typeof v === 'string' && (VERDICTS as string[]).includes(v);
const asArray = <T>(v: T | T[] | null | undefined): T[] => (v == null ? [] : Array.isArray(v) ? v : [v]);
const str = (v: unknown): string | null => (typeof v === 'string' && v.trim() ? v : null);
const vkey = (c: number, v: number) => `${c}:${v}`;
const round = (x: number, d = 4) => Math.round(x * 10 ** d) / 10 ** d;

function gitAddedIn(file: string): ReviewProvenance['addedIn'] {
  try {
    const run = (extra: string[]) => execFileSync('git', ['log', ...extra, '--diff-filter=A', '--format=%H|%h|%aI|%s', '--', rel(file)], {
      cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'],
    }).trim();
    // Plain lookup first; --follow only as a fallback for renamed files (it can mistake similar files for copies).
    const out = run([]) || run(['--follow']);
    if (!out) return null;
    const last = out.split('\n').pop()!;
    const [hash, short, date, ...subject] = last.split('|');
    return { hash, short, date, subject: subject.join('|') };
  } catch {
    return null;
  }
}

function firstSentenceMatching(text: string | null, re: RegExp): string | null {
  if (!text) return null;
  const sentences = text.split(/(?<=[.!?])\s+(?=[A-Z])/);
  return sentences.find((s) => re.test(s)) ?? null;
}

// ---------------------------------------------------------------- aligned data

interface AlignedBook {
  code: string;
  file: string;
  json: any;
}

function loadAligned(): Map<string, AlignedBook> {
  const books = new Map<string, AlignedBook>();
  for (const f of fs.readdirSync(DATA_DIR)) {
    if (!f.endsWith('.aligned.json')) continue;
    const json = readJson(path.join(DATA_DIR, f));
    const code = USFM_ALIASES[json.book] ?? json.book;
    books.set(code, { code, file: path.join(DATA_DIR, f), json });
  }
  return books;
}

// ---------------------------------------------------------------- review discovery

interface ReviewFile {
  reviewerId: string;
  reviewerLabel: string;
  book: string;
  path: string;
  kind: 'review' | 'annotations';
  inFolder: boolean;
  json: any;
}

function walk(dir: string): string[] {
  const out: string[] = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) {
      if (path.resolve(p) === path.resolve(COMPARISON_DIR)) continue;
      out.push(...walk(p));
    } else out.push(p);
  }
  return out;
}

function discoverReviews(): ReviewFile[] {
  const files = walk(REVIEWS_DIR).filter((f) => /\.(review|annotations)\.json$/.test(f));
  const folderIds = new Set(
    files.map((f) => path.relative(REVIEWS_DIR, f).split(path.sep)).filter((p) => p.length > 1).map((p) => p[0]),
  );

  const found: ReviewFile[] = [];
  for (const f of files) {
    const parts = path.relative(REVIEWS_DIR, f).split(path.sep);
    const kind = f.endsWith('.review.json') ? 'review' : 'annotations';
    let json: any;
    try { json = readJson(f); } catch (e) { warn(`could not parse ${rel(f)}: ${(e as Error).message}`); continue; }
    if (!json || !json.verses) continue;
    const reviewerText: string = json.reviewer ?? '';
    let id: string;
    if (parts.length > 1) {
      id = parts[0];
    } else {
      // Legacy top-level file: match a known folder's label, else pull a model name from the reviewer text.
      id = [...folderIds].find((fid) => reviewerText.toLowerCase().includes(labelFromSlug(fid).toLowerCase())) ?? '';
      if (!id) {
        const m = reviewerText.match(/\(([^)]+)\)/) ?? reviewerText.match(/\bby ([A-Z][\w.\- ]+?)(?:,|\(|$)/);
        id = m ? slugify(m[1]) : slugify(path.basename(f).split('.')[0] + '-reviewer');
      }
    }
    let label = labelFromSlug(id);
    // Prefer the casing used in the reviewer text if it contains the derived label.
    const idx = reviewerText.toLowerCase().indexOf(label.toLowerCase());
    if (idx >= 0) label = reviewerText.slice(idx, idx + label.length);
    const book = USFM_ALIASES[json.book] ?? json.book;
    found.push({ reviewerId: id, reviewerLabel: label, book, path: f, kind, inFolder: parts.length > 1, json });
  }

  // One file per (reviewer, book): prefer folder over top-level, review over annotations.
  const best = new Map<string, ReviewFile>();
  const rank = (r: ReviewFile) => (r.inFolder ? 2 : 0) + (r.kind === 'review' ? 1 : 0);
  for (const r of found) {
    const k = `${r.reviewerId}|${r.book}`;
    const cur = best.get(k);
    if (!cur || rank(r) > rank(cur)) best.set(k, r);
  }
  return [...best.values()];
}

// Normalize either a built review verse or a raw annotation entry.
function normalizeReview(raw: any): VerseReview | null {
  if (!raw) return null;
  const verdict = raw.verdict;
  if (!isVerdict(verdict)) return null;
  const final = isVerdict(raw.final_verdict) ? raw.final_verdict : verdict;
  // Some reviewers fill suggested_revision with "Retain WEB-C." on verses they left alone.
  // That is a statement, not replacement text, so it is not treated as a suggestion.
  const rawRevision = str(raw.suggested_revision);
  const revision = rawRevision && /^(retain|keep) (the )?(web-c|text)( text)?\.?$/i.test(rawRevision.trim()) ? null : rawRevision;
  return {
    verdict,
    final,
    issues: asArray(raw.issue_types ?? raw.issues).filter((x: unknown) => typeof x === 'string'),
    confidence: str(raw.confidence),
    literal: str(raw.hebrew_literal) ?? str(raw.greek_literal) ?? str(raw.literal),
    revision,
    rationale: str(raw.rationale),
    globals: asArray(raw.global_issues ?? raw.global).filter((x: unknown) => typeof x === 'string'),
    crossCheck: raw.cross_check && typeof raw.cross_check === 'object' ? raw.cross_check : null,
    recension: raw.recension && typeof raw.recension === 'object' ? raw.recension : null,
  };
}

function reviewVerseMap(r: ReviewFile): Map<string, VerseReview> {
  const map = new Map<string, VerseReview>();
  const verses = r.json.verses;
  const entries: [string, any][] = Array.isArray(verses)
    ? verses.map((v: any) => [v.chapter != null ? vkey(v.chapter, v.verse) : String(v.ref ?? '').replace(/^.*\s/, ''), v])
    : Object.entries(verses);
  for (const [k, v] of entries) {
    const n = normalizeReview(v);
    if (n) map.set(k, n);
    else warn(`${rel(r.path)} ${k}: missing or unknown verdict`);
  }
  return map;
}

// ---------------------------------------------------------------- statistics

function kappa(pairs: [string, string][], labels: string[]): number {
  const n = pairs.length;
  if (!n) return 0;
  const po = pairs.filter(([a, b]) => a === b).length / n;
  const pe = labels.reduce((s, l) => s + (pairs.filter(([a]) => a === l).length / n) * (pairs.filter(([, b]) => b === l).length / n), 0);
  return pe >= 1 ? 1 : (po - pe) / (1 - pe);
}

function fleiss(ratings: Verdict[][]): number | null {
  // ratings: one array of verdicts per verse (all same length >= 2)
  const N = ratings.length;
  if (!N) return null;
  const m = ratings[0].length;
  if (m < 3) return null;
  const pj: Record<string, number> = { ok: 0, minor: 0, significant: 0 };
  let Pbar = 0;
  for (const r of ratings) {
    const c: Record<string, number> = { ok: 0, minor: 0, significant: 0 };
    r.forEach((v) => { c[v]++; pj[v]++; });
    Pbar += (Object.values(c).reduce((s, x) => s + x * x, 0) - m) / (m * (m - 1));
  }
  Pbar /= N;
  const Pe = Object.values(pj).reduce((s, x) => s + (x / (N * m)) ** 2, 0);
  return Pe >= 1 ? 1 : round((Pbar - Pe) / (1 - Pe));
}

function pairStats(a: string, b: string, verses: Verse[]): PairStats {
  const both = verses.filter((v) => v.reviews[a] && v.reviews[b]);
  const pairs: [Verdict, Verdict][] = both.map((v) => [v.reviews[a].final, v.reviews[b].final]);
  const bin = pairs.map(([x, y]) => [x === 'ok' ? 'ok' : 'f', y === 'ok' ? 'ok' : 'f'] as [string, string]);
  const confusion = Object.fromEntries(VERDICTS.map((x) => [x, Object.fromEntries(VERDICTS.map((y) => [y, 0]))])) as PairStats['confusion'];
  pairs.forEach(([x, y]) => confusion[x][y]++);
  const bothFlagged = pairs.filter(([x, y]) => x !== 'ok' && y !== 'ok').length;
  const onlyA = pairs.filter(([x, y]) => x !== 'ok' && y === 'ok').length;
  const onlyB = pairs.filter(([x, y]) => x === 'ok' && y !== 'ok').length;
  const n = pairs.length;
  const exact = pairs.filter(([x, y]) => x === y).length;
  const binary = bin.filter(([x, y]) => x === y).length;
  return {
    a, b, n, exact, exactRate: round(exact / n), kappa3: round(kappa(pairs, VERDICTS)),
    binary, binaryRate: round(binary / n), kappaBinary: round(kappa(bin, ['ok', 'f'])),
    jaccard: round(bothFlagged / Math.max(1, bothFlagged + onlyA + onlyB)), bothFlagged, onlyA, onlyB, confusion,
  };
}

// ---------------------------------------------------------------- comparisons

const VERSE_KEY = /^\d+:\d+[a-z]?$/;

function revisionParts(s: string | null) {
  if (!s) return null;
  const notes: string[] = [];
  let text = s.replace(/\s*\[(fn|footnote|note|or)\s*[:,]?\s*([^\]]*)\]/gi, (_m, kind: string, body: string) => {
    notes.push(kind.toLowerCase() === 'or' ? `Or: ${body.trim()}` : body.trim());
    return '';
  }).trim();
  const partial = /^(\.\.\.|…)/.test(text) || /(\.\.\.|…)$/.test(text);
  return { text, notes, partial };
}

const ELLIPSIS_START = /^(\.\.\.|…)\s*/;
const ELLIPSIS_END = /\s*(\.\.\.|…)$/;
const escapeRe = (x: string) => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/**
 * Many suggested revisions quote only part of a verse ("...but Ruth clung to her.").
 * Splice such a fragment into the WEB-C text at anchor words, or return null when
 * no unambiguous anchor exists (the reader then shows the fragment as a note).
 */
function spliceRevision(web: string, frag: string): string | null {
  const lead = ELLIPSIS_START.test(frag);
  const trail = ELLIPSIS_END.test(frag);
  const core = frag.replace(ELLIPSIS_START, '').replace(ELLIPSIS_END, '');
  const words = core.match(/[\p{L}\p{N}’']+/gu) ?? [];
  if (words.length < 2) return null;
  const find = (ws: string[], from: number, last: boolean) => {
    const re = new RegExp(ws.map(escapeRe).join('[^\\p{L}\\p{N}]+'), 'giu');
    const hits = [...web.slice(from).matchAll(re)];
    if (hits.length !== 1 && !(last && hits.length > 0)) return null; // ambiguous or missing
    const h = last ? hits[hits.length - 1] : hits[0];
    return { start: from + h.index!, end: from + h.index! + h[0].length };
  };
  let start = 0;
  let end = web.length;
  if (lead) {
    let hit = null;
    for (const n of [4, 3, 2]) if (words.length >= n && (hit = find(words.slice(0, n), 0, false))) break;
    if (!hit) return null;
    start = hit.start;
  }
  if (trail) {
    let hit = null;
    for (const n of [4, 3, 2]) if (words.length >= n && (hit = find(words.slice(-n), start, false))) break;
    if (!hit) return null;
    end = hit.end;
  }
  const joined = web.slice(0, start) + core + web.slice(end);
  return joined.replace(/\s+/g, ' ').trim();
}

interface LoadedComparison {
  book: string;
  info: ComparisonInfo;
  notes: ComparisonNote[];
  noteKeys: Map<string, ComparisonNote[]>;
  /** per-verse resolved verdicts (written judgment, else unanimous vote, else majority) */
  resolved: Map<string, { verdict: Verdict; judged: boolean }>;
  judge: string | null;
}

function loadComparisons(reviewers: Map<string, Reviewer>): LoadedComparison[] {
  if (!fs.existsSync(COMPARISON_DIR)) return [];
  const results: LoadedComparison[] = [];
  const byLabel = (label: string): string | null => {
    const l = label.toLowerCase().trim();
    for (const r of reviewers.values()) if (r.label.toLowerCase() === l || r.id === slugify(label)) return r.id;
    for (const r of reviewers.values()) if (r.label.toLowerCase().startsWith(l) || l.startsWith(r.label.toLowerCase())) return r.id;
    return null;
  };
  for (const f of fs.readdirSync(COMPARISON_DIR).sort()) {
    if (!f.endsWith('.json') || /judgments/.test(f)) continue;
    const full = path.join(COMPARISON_DIR, f);
    let json: any;
    try { json = readJson(full); } catch (e) { warn(`could not parse ${rel(full)}`); continue; }
    const bookRaw = json.book ?? f.split('.')[0].toUpperCase();
    const book = USFM_ALIASES[bookRaw] ?? bookRaw;

    // Models: model_a/model_b/model_c..., or a models array (strings or {label}).
    const modelLabels: string[] = [];
    if (Array.isArray(json.reviewers) && json.reviewers.every((m: unknown) => typeof m === 'string' || (m && typeof m === 'object'))) {
      for (const m of json.reviewers) modelLabels.push(typeof m === 'string' ? m : m.label ?? m.name ?? m.id ?? '?');
    } else if (Array.isArray(json.models)) {
      for (const m of json.models) modelLabels.push(typeof m === 'string' ? m : m.label ?? m.name ?? m.id ?? '?');
    } else if (json.models && typeof json.models === 'object') {
      for (const m of Object.values<any>(json.models)) modelLabels.push(typeof m === 'string' ? m : m.label ?? m.name ?? '?');
    } else {
      for (const k of Object.keys(json).filter((k) => /^model_[a-z]$/.test(k)).sort()) {
        modelLabels.push(json[k]?.label ?? String(json[k]));
      }
    }
    const models = modelLabels.map((l) => byLabel(l) ?? slugify(l));
    const name = modelLabels.length > 2 ? `${modelLabels.length}-way: ${modelLabels.join(', ')}` : modelLabels.join(' vs ');
    const adj = json.adjudications ?? json.judgments ?? json.adjudication ?? {};
    const letterLabel = (key: string) => {
      // "only_a" -> "Only Claude Opus 5.5 flagged"; "both_flagged_notes" -> "Both flagged"
      const m = key.match(/^only_([a-z])$/);
      if (m) {
        const i = m[1].charCodeAt(0) - 97;
        return `Only ${modelLabels[i] ?? m[1].toUpperCase()} flagged`;
      }
      const s = key.replace(/_notes?$/, '').replace(/_/g, ' ');
      return s.charAt(0).toUpperCase() + s.slice(1);
    };

    const noteKeys = new Map<string, ComparisonNote[]>();
    const notes: ComparisonNote[] = [];
    for (const [section, val] of Object.entries<any>(adj)) {
      if (!val || typeof val !== 'object' || Array.isArray(val)) continue;
      const keys = Object.keys(val);
      if (!keys.length || !keys.every((k) => VERSE_KEY.test(k))) continue;
      for (const k of keys) {
        const v = val[k];
        const note: ComparisonNote = {
          comparison: name,
          section: letterLabel(section),
          winner: typeof v === 'object' && v ? str(v.winner) ?? str(v.verdict) : null,
          text: typeof v === 'string' ? v : str(v?.reason) ?? str(v?.note) ?? str(v?.analysis) ?? JSON.stringify(v),
        };
        notes.push(note);
        const list = noteKeys.get(k) ?? [];
        list.push(note);
        noteKeys.set(k, list);
      }
    }
    // N-way files: per-verse votes and an optional written judgment (e.g. "gpt_post_hoc_judgment").
    const resolved = new Map<string, { verdict: Verdict; judged: boolean }>();
    let judge: string | null = null;
    const perVerse = json.verses && typeof json.verses === 'object' && !Array.isArray(json.verses) ? json.verses : {};
    for (const [k, v] of Object.entries<any>(perVerse)) {
      if (!VERSE_KEY.test(k) || !v || typeof v !== 'object') continue;
      const jk = Object.keys(v).find((x) => /judge?ment$/i.test(x) && v[x] && typeof v[x] === 'object');
      if (jk) {
        const j = v[jk];
        const prefix = jk.replace(/_?(post_hoc_)?judge?ment$/i, '');
        const who = prefix
          ? [...reviewers.values()].find((r) => r.id.startsWith(slugify(prefix)))?.label ?? labelFromSlug(prefix)
          : null;
        judge = judge ?? who;
        const agree = asArray(j.agreeing_reviewers).filter((x: unknown) => typeof x === 'string');
        const note: ComparisonNote = {
          comparison: name,
          section: `Post-hoc judgment${who ? ` · ${who}` : ''}`,
          winner: isVerdict(j.verdict) ? `judged ${j.verdict}${agree.length ? `, siding with ${agree.join(' and ')}` : ''}` : null,
          text: str(j.reason) ?? '',
        };
        notes.push(note);
        noteKeys.set(k, [...(noteKeys.get(k) ?? []), note]);
        if (isVerdict(j.verdict)) { resolved.set(k, { verdict: j.verdict, judged: true }); continue; }
      }
      const votes = v.votes && typeof v.votes === 'object' ? Object.values<any>(v.votes) : [];
      if (votes.length && votes.every((x) => x === votes[0]) && isVerdict(votes[0])) resolved.set(k, { verdict: votes[0], judged: false });
      else if (isVerdict(v.majority_verdict)) resolved.set(k, { verdict: v.majority_verdict, judged: false });
    }
    const verseGroups = Object.entries<any>(json)
      .filter(([k, v]) => k !== 'verses' && Array.isArray(v) && v.length > 0 && v.every((x) => typeof x === 'string' && VERSE_KEY.test(x)))
      .map(([k, v]) => ({ name: letterLabel(k), keys: v as string[] }));
    // keep empty groups too, so "three distinct: 0" is visible
    for (const [k, v] of Object.entries<any>(json)) {
      if (Array.isArray(v) && v.length === 0 && /unanimous|vs|distinct|solo|only/i.test(k)) verseGroups.push({ name: letterLabel(k), keys: [] });
    }

    const strings = (x: unknown) => asArray(x as any).filter((s: unknown) => typeof s === 'string') as string[];
    const info: ComparisonInfo = {
      file: rel(full),
      name,
      models,
      modelLabels,
      adjudicator: str(adj.adjudicator) ?? (judge ? `${judge} (post-hoc judgment of disputed verses, after all blind reviews were committed)` : null),
      spotlightsHeading: str(adj.spotlights_heading),
      spotlights: asArray(adj.spotlights).filter((s: any) => s && s.title).map((s: any) => ({ title: s.title, analysis: s.analysis ?? '' })),
      takeaways: strings(adj.takeaways ?? json.takeaways),
      recensionNotes: strings(adj.recension_notes),
      baselineNotes: strings(adj.baseline_notes),
      adjudicatedCounts: adj.adjudicated_counts ?? null,
      winnerTally: adj.winner_tally ?? null,
      verseGroups,
    };
    results.push({ book, info, notes, noteKeys, resolved, judge });
  }
  return results;
}

/** "Claude Opus 5.5 (after both blind reviews...)" -> "Claude Opus 5.5" */
function shortAdjudicator(s: string | null): string {
  return s ? s.split(/\s*\(/)[0].trim() || s : 'unattributed';
}

interface LoadedIndependent {
  meta: IndependentAdjudication;
  byRef: Map<string, IndependentRuling>;
}

/** reviews/adjudication/<book>.adjudication.json — the independent rulings, keyed by book name. */
function loadIndependent(): Map<string, LoadedIndependent> {
  const out = new Map<string, LoadedIndependent>();
  if (!fs.existsSync(ADJUDICATION_DIR)) return out;
  for (const f of fs.readdirSync(ADJUDICATION_DIR).sort()) {
    if (!f.endsWith('.adjudication.json')) continue;
    const full = path.join(ADJUDICATION_DIR, f);
    let json: any;
    try { json = readJson(full); } catch (e) { warn(`could not parse ${rel(full)}`); continue; }
    const bookName = String(json.book ?? '');
    if (!bookName) { warn(`${rel(full)} has no book`); continue; }
    const counts = json.summary?.by_verdict ?? {};
    const tracks = json.summary?.by_track ?? {};
    const meta: IndependentAdjudication = {
      file: rel(full),
      modelId: str(json.adjudicator?.model_id) ?? 'grok-4.7',
      provider: str(json.adjudicator?.provider) ?? 'xAI via T3 Code',
      label: str(json.adjudicator?.label) ?? 'Grok 4.7 (xAI)',
      date: str(json.date) ?? str(json.adjudicator?.date) ?? '',
      policyVersion: String(json.policy_version ?? ''),
      judged: Number(json.summary?.judged ?? 0),
      counts: { ok: counts.ok ?? 0, minor: counts.minor ?? 0, significant: counts.significant ?? 0 },
      tracks: { accuracy: tracks.accuracy ?? 0, policy: tracks.policy ?? 0, null: tracks.null ?? 0 },
      sidedWith: json.summary?.sided_with ?? {},
      ties: asArray(json.summary?.ties_resolved).map((t: any) => ({ ref: String(t.ref), verdict: t.verdict as Verdict, reason: String(t.reason ?? '') })),
      invalidSuggestionCount: Number(json.summary?.invalid_suggestion_count ?? 0),
      needsHumanDecision: asArray(json.summary?.needs_human_decision).map(String),
    };
    const byRef = new Map<string, IndependentRuling>();
    for (const v of asArray(json.verses)) {
      if (!v || typeof v !== 'object' || !VERSE_KEY.test(String(v.ref))) { warn(`${rel(full)}: skipped a ruling with ref ${v?.ref}`); continue; }
      const suggestions: SuggestionJudgment[] = asArray(v.suggestions).map((s: any) => ({
        reviewer: String(s.reviewer ?? ''),
        text: str(s.text),
        valid: Boolean(s.valid),
        adoptable: Boolean(s.adoptable),
        reason: String(s.reason ?? ''),
      }));
      byRef.set(String(v.ref), {
        ref: String(v.ref),
        pattern: v.pattern === 'three_distinct' ? 'three_distinct' : 'two_vs_one',
        votes: v.votes ?? {},
        verdict: isVerdict(v.verdict) ? v.verdict : 'ok',
        track: v.track === 'accuracy' || v.track === 'policy' ? v.track : null,
        sidedWith: asArray(v.sided_with).map(String),
        confidence: v.confidence === 'high' || v.confidence === 'low' ? v.confidence : 'medium',
        needsHumanDecision: Boolean(v.needs_human_decision),
        oneLine: String(v.one_line ?? ''),
        rationale: String(v.rationale ?? ''),
        policySections: asArray(v.policy_sections).map(String),
        suggestions,
        recommendedText: str(v.recommended_text),
        note: str(v.note),
      });
    }
    out.set(bookName, { meta, byRef });
  }
  return out;
}

// ---------------------------------------------------------------- global issue clustering

const STOP = new Set(['rendered', 'rendering', 'across', 'several', 'english', 'words', 'inconsistent', 'archaic', 'literal', 'family', 'with', 'from', 'than', 'that', 'this', 'the', 'and', 'for']);
function titleTokens(t: string): Set<string> {
  const latin = t.toLowerCase().normalize('NFKD').replace(/[̀-ͯ]/g, '').replace(/[’'ʼ`]/g, '');
  return new Set((latin.match(/[a-zͰ-Ͽא-ת]{4,}/g) ?? []).filter((w) => !STOP.has(w)));
}

function clusterGlobals(issues: GlobalIssue[]): GlobalIssueCluster[] {
  const parent = issues.map((_, i) => i);
  const find = (i: number): number => (parent[i] === i ? i : (parent[i] = find(parent[i])));
  for (let i = 0; i < issues.length; i++) {
    for (let j = i + 1; j < issues.length; j++) {
      const a = issues[i], b = issues[j];
      if (a.reviewer === b.reviewer) continue;
      const va = new Set(a.verses), vb = new Set(b.verses);
      const inter = [...va].filter((x) => vb.has(x)).length;
      const overlap = inter / Math.max(1, Math.min(va.size, vb.size));
      const ta = titleTokens(a.title), tb = titleTokens(b.title);
      const sharedTok = [...ta].some((t) => tb.has(t));
      const coverage = inter / Math.max(1, Math.max(va.size, vb.size));
      if ((overlap >= 0.6 && inter >= 2 && coverage >= 0.25) || (sharedTok && inter >= 1) || (sharedTok && (va.size === 0 || vb.size === 0))) {
        parent[find(i)] = find(j);
      }
    }
  }
  const groups = new Map<number, GlobalIssue[]>();
  issues.forEach((g, i) => { const r = find(i); groups.set(r, [...(groups.get(r) ?? []), g]); });
  const clusters: GlobalIssueCluster[] = [];
  for (const members of groups.values()) {
    // keep one issue per reviewer in a cluster headline; all members listed
    const verses = [...new Set(members.flatMap((m) => m.verses))].sort(cmpKey);
    clusters.push({ title: members[0].title, members, verses });
  }
  const nRev = (c: GlobalIssueCluster) => new Set(c.members.map((m) => m.reviewer)).size;
  return clusters.sort((x, y) => nRev(y) - nRev(x) || y.verses.length - x.verses.length);
}

function cmpKey(a: string, b: string) {
  const [ac, av] = a.split(':').map((x) => parseInt(x, 10));
  const [bc, bv] = b.split(':').map((x) => parseInt(x, 10));
  return ac - bc || av - bv;
}

// ---------------------------------------------------------------- main

function main() {
  console.log(`Ingesting from ${ROOT}`);
  const aligned = loadAligned();
  const reviewFiles = discoverReviews();

  // Reviewers: stable order (first by number of books, then id) -> colour slots.
  const reviewerIds = [...new Set(reviewFiles.map((r) => r.reviewerId))].sort();
  const reviewers = new Map<string, Reviewer>();
  reviewerIds.forEach((id, i) => {
    const anyFile = reviewFiles.find((r) => r.reviewerId === id)!;
    reviewers.set(id, { id, label: anyFile.reviewerLabel, slot: i + 1, books: [] });
  });

  const comparisons = loadComparisons(reviewers);
  const independent = loadIndependent();
  const books: BookData[] = [];
  const canonByCode = new Map(CANON.map((c) => [c.usfm, c]));

  for (const [code, al] of aligned) {
    const canon = canonByCode.get(code);
    if (!canon) { warn(`unknown book code ${code} in ${rel(al.file)}`); continue; }
    const slug = slugifyBook(canon.name);
    const files = reviewFiles.filter((r) => r.book === code).sort((a, b) => reviewers.get(a.reviewerId)!.slot - reviewers.get(b.reviewerId)!.slot);
    if (!files.length) { console.log(`  ${canon.name}: aligned, no reviews yet (skipped)`); continue; }
    const ids = files.map((f) => f.reviewerId);
    ids.forEach((id) => reviewers.get(id)!.books.push(slug));
    const maps = new Map(files.map((f) => [f.reviewerId, reviewVerseMap(f)]));
    const comps = comparisons.filter((c) => c.book === code).sort((a, b) => b.info.models.length - a.info.models.length);
    const ind = independent.get(canon.name) ?? null;

    const isGreek = Boolean(al.json.verses[0]?.greek);
    const language: 'Hebrew' | 'Greek' = isGreek ? 'Greek' : 'Hebrew';

    const verses: Verse[] = al.json.verses.map((v: any): Verse => {
      const key = vkey(v.chapter, v.verse);
      let original: OriginalText;
      if (isGreek) {
        const g = v.greek ?? {};
        const go = v.greek_other;
        original = {
          language: 'Greek',
          label: `${g.form ?? 'Greek'}${g.witness ? ` · ${g.witness}` : ''}`,
          text: g.text ?? '',
          dir: 'ltr',
          refs: g.refs ?? [],
          apparatus: g.apparatus ?? [],
          other: go ? { label: `${go.form}${go.witness ? ` · ${go.witness}` : ''}`, status: go.status, text: go.text ?? null, note: go.note ?? null, refs: go.refs ?? [] } : null,
          versificationNote: v.versification_note ?? null,
        };
      } else {
        const h = v.hebrew ?? {};
        original = {
          language: 'Hebrew',
          label: 'Westminster Leningrad Codex (reading text, qere)',
          text: h.text ?? '',
          dir: 'rtl',
          ketivText: h.text_ketiv && h.text_ketiv !== h.text ? h.text_ketiv : null,
          ketivQere: (h.variants ?? h.ketiv_qere ?? []).map((x: any) => ({ ketiv: x.ketiv, qere: x.qere, type: x.type })),
          versificationNote: v.versification_note ?? null,
        };
      }
      const reviews: Record<string, VerseReview> = {};
      for (const id of ids) {
        const r = maps.get(id)!.get(key);
        if (r) reviews[id] = r;
      }
      const finals = Object.values(reviews).map((r) => r.final);
      const flaggedBy = finals.filter((f) => f !== 'ok').length;
      const significantBy = finals.filter((f) => f === 'significant').length;
      const maxFinal: Verdict = significantBy ? 'significant' : flaggedBy ? 'minor' : 'ok';
      const notes = comps.flatMap((c) => c.noteKeys.get(key) ?? []);
      const adjudications: { by: string; comparison: string; verdict: Verdict }[] = [];
      for (const c of comps) {
        const by = shortAdjudicator(c.info.adjudicator);
        const sig = c.info.adjudicatedCounts?.significant_verses;
        if (sig?.includes(key)) adjudications.push({ by, comparison: c.info.name, verdict: 'significant' });
        const r = c.resolved.get(key);
        if (r?.judged) adjudications.push({ by, comparison: c.info.name, verdict: r.verdict });
      }
      const rank = { ok: 0, minor: 1, significant: 2 } as const;
      const adjMax = adjudications.length ? adjudications.reduce<Verdict>((m, a) => (rank[a.verdict] > rank[m] ? a.verdict : m), 'ok') : null;
      const tally = VERDICTS.map((x) => [x, finals.filter((f) => f === x).length] as const).sort((a, b) => b[1] - a[1]);
      const majority = finals.length >= 3 && tally[0][1] > finals.length / 2 ? tally[0][0] : null;
      return {
        key,
        ref: v.ref,
        chapter: v.chapter,
        verse: v.verse,
        web: { text: v.web?.text ?? '', footnotes: v.web?.footnotes ?? [] },
        baseText: v.rv1895?.text ? { label: 'Revised Version 1895 (WEB-C’s base text)', text: v.rv1895.text } : null,
        original,
        reviews,
        notes,
        summary: {
          flaggedBy, significantBy, reviewedBy: finals.length, maxFinal,
          unanimous: finals.length > 0 && finals.every((f) => f === finals[0]),
          hasRevision: Object.values(reviews).some((r) => r.revision),
          adjudicated: adjMax,
          adjudications,
          majority,
        },
        independent: ind?.byRef.get(key) ?? null,
      };
    });

    // Warn about review keys that do not exist in the aligned data.
    const keys = new Set(verses.map((v) => v.key));
    for (const [id, m] of maps) for (const k of m.keys()) if (!keys.has(k)) warn(`${canon.name}: ${id} reviews ${k}, not in aligned data`);
    if (ind) for (const k of ind.byRef.keys()) if (!keys.has(k)) warn(`${canon.name}: independent adjudication has ${k}, not in aligned data`);

    // Global issues
    const globalIssues: GlobalIssue[] = files.flatMap((f) =>
      Object.entries<any>(f.json.global_issues ?? {}).map(([gid, g]) => ({
        reviewer: f.reviewerId, id: gid, title: g.title ?? gid, issueType: str(g.issue_type),
        verses: asArray(g.verses).map(String).sort(cmpKey), note: str(g.note),
      })),
    );

    // Per-model stats
    const modelStats: ModelStats[] = ids.map((id) => {
      const rs = verses.map((v) => v.reviews[id]).filter(Boolean);
      const count = (field: 'verdict' | 'final') => Object.fromEntries(VERDICTS.map((x) => [x, rs.filter((r) => r[field] === x).length])) as Record<Verdict, number>;
      const tally = (xs: string[]) => xs.reduce<Record<string, number>>((acc, x) => ((acc[x] = (acc[x] ?? 0) + 1), acc), {});
      const flagged = rs.filter((r) => r.final !== 'ok');
      return {
        reviewer: id,
        initial: count('verdict'),
        final: count('final'),
        flaggedFinal: flagged.length,
        downgraded: verses.filter((v) => v.reviews[id] && v.reviews[id].verdict !== v.reviews[id].final).map((v) => v.key),
        issueTypes: tally(flagged.flatMap((r) => r.issues)),
        crossCheck: tally(rs.filter((r) => r.crossCheck?.result).map((r) => r.crossCheck!.result!)),
        recensionFollows: isGreek ? tally(rs.map((r) => r.recension?.follows).filter((x): x is string => Boolean(x))) : null,
        globalIssueCount: globalIssues.filter((g) => g.reviewer === id).length,
        withRevision: rs.filter((r) => r.revision).length,
      };
    });

    const pairs: PairStats[] = [];
    for (let i = 0; i < ids.length; i++) for (let j = i + 1; j < ids.length; j++) pairs.push(pairStats(ids[i], ids[j], verses));
    const allReviewed = verses.filter((v) => ids.every((id) => v.reviews[id]));
    const fk = ids.length >= 3 ? fleiss(allReviewed.map((v) => ids.map((id) => v.reviews[id].final))) : null;

    const union = {
      flaggedAny: verses.filter((v) => v.summary.flaggedBy > 0).length,
      flaggedAll: verses.filter((v) => v.summary.reviewedBy > 1 && v.summary.flaggedBy === v.summary.reviewedBy).length,
      flaggedMajority: verses.filter((v) => v.summary.reviewedBy > 0 && v.summary.flaggedBy > v.summary.reviewedBy / 2).length,
      significantAny: verses.filter((v) => v.summary.significantBy > 0).length,
      significantAll: verses.filter((v) => v.summary.reviewedBy > 1 && v.summary.significantBy === v.summary.reviewedBy).length,
      allOk: verses.filter((v) => v.summary.reviewedBy > 0 && v.summary.flaggedBy === 0).length,
    };

    // Book-level adjudications, one per comparison that resolves verdicts.
    const adjudications: Adjudication[] = [];
    for (const c of comps) {
      const by = shortAdjudicator(c.info.adjudicator);
      const ac = c.info.adjudicatedCounts as any;
      if (ac && VERDICTS.every((x) => typeof ac[x] === 'number')) {
        const counts = Object.fromEntries(VERDICTS.map((x) => [x, ac[x]])) as Record<Verdict, number>;
        adjudications.push({
          by, comparison: c.info.name, file: c.info.file, counts, significant: ac.significant_verses ?? [],
          complete: VERDICTS.reduce((t, x) => t + counts[x], 0) === verses.length, judged: 0,
        });
      } else if (c.resolved.size) {
        const counts = Object.fromEntries(VERDICTS.map((x) => [x, 0])) as Record<Verdict, number>;
        for (const r of c.resolved.values()) counts[r.verdict]++;
        adjudications.push({
          by, comparison: c.info.name, file: c.info.file, counts,
          significant: [...c.resolved].filter(([, r]) => r.verdict === 'significant').map(([k]) => k).sort(cmpKey),
          complete: verses.every((v) => c.resolved.has(v.key)),
          judged: [...c.resolved.values()].filter((r) => r.judged).length,
        });
      }
    }

    // Recension mixing flagged by reviewers
    const recensionMixing = verses
      .map((v) => ({ key: v.key, by: ids.filter((id) => v.reviews[id]?.final !== 'ok' && v.reviews[id]?.issues.includes('silent recension mixing')) }))
      .filter((x) => x.by.length > 0)
      .sort((a, b) => b.by.length - a.by.length || cmpKey(a.key, b.key));

    // Highlights: data-driven ranking of the verses worth showing first.
    const spotlightText = comps.flatMap((c) => c.info.spotlights.map((s) => s.title)).join(' \n ');
    const highlights: Highlight[] = verses.map((v) => {
      const reasons: string[] = [];
      let score = 0;
      const n = v.summary.reviewedBy;
      const sigBy = v.summary.adjudications.filter((a) => a.verdict === 'significant').map((a) => a.by);
      if (sigBy.length) { score += 4 + 2 * sigBy.length; reasons.push(`Adjudicated significant (${[...new Set(sigBy)].join(', ')})`); }
      const all = n === 2 ? 'both' : `all ${n}`;
      if (v.summary.significantBy) {
        score += 3 * v.summary.significantBy;
        reasons.push(v.summary.significantBy === n && n > 1 ? `Significant for ${all} reviewers` : `Significant for ${v.summary.significantBy} of ${n} reviewers`);
      }
      if (n > 1 && v.summary.flaggedBy === n) { score += 2; if (v.summary.significantBy < n) reasons.push(`Flagged by ${all} reviewers`); }
      const mix = recensionMixing.find((x) => x.key === v.key);
      if (mix && mix.by.length >= 2) { score += 2; reasons.push('Silent recension mixing'); }
      if (new RegExp(`\\b${canon.name} ${v.key.replace(':', '\\:')}\\b`).test(spotlightText)) { score += 3; reasons.push('Comparison spotlight'); }
      return { key: v.key, ref: v.ref, reasons, score };
    }).filter((h) => h.score >= 5).sort((a, b) => b.score - a.score || cmpKey(a.key, b.key)).slice(0, 8);

    const chapters = [...new Set(verses.map((v) => v.chapter))].sort((a, b) => a - b).map((n) => ({
      n,
      verses: verses.filter((v) => v.chapter === n).length,
      flagged: verses.filter((v) => v.chapter === n && v.summary.flaggedBy > 0).length,
    }));

    const provenance: ReviewProvenance[] = files.map((f) => ({
      reviewer: f.reviewerId,
      path: rel(f.path),
      reviewerText: f.json.reviewer ?? '',
      method: str(f.json.method),
      blindStatement: (/blind/i.test(f.json.reviewer ?? '') ? f.json.reviewer : null) ?? firstSentenceMatching(f.json.method, /\bblind\b|without (viewing|reading)/i),
      addedIn: gitAddedIn(f.path),
    }));

    const crossSrc = files.map((f) => f.json.cross_check_source).find(Boolean);
    books.push({
      code, slug, name: canon.name, language, deuterocanonical: Boolean(canon.deuterocanonical),
      verseCount: verses.length, chapters,
      sources: al.json.sources ?? {},
      greekFormFollowed: al.json.greek_form_followed ?? null,
      crossCheckSource: crossSrc ? (crossSrc.name ?? crossSrc.short ?? null) : (files.map((f) => f.json.verses?.find?.((v: any) => v.cross_check?.source)?.cross_check?.source).find(Boolean) ?? null),
      reviewers: ids, provenance, verses, globalIssues, globalClusters: clusterGlobals(globalIssues),
      modelStats, pairs, fleissKappa: fk, union, comparisons: comps.map((c) => c.info), adjudications,
      independentAdjudication: ind?.meta ?? null, highlights, recensionMixing,
    });
    console.log(`  ${canon.name}: ${verses.length} verses, reviewers [${ids.join(', ')}], ${comps.length} comparison file(s), ${union.flaggedAny} flagged by ≥1`);
  }

  // Canon order
  const order = new Map(CANON.map((c, i) => [c.usfm, i]));
  books.sort((a, b) => order.get(a.code)! - order.get(b.code)!);

  const canon: CanonBook[] = CANON.map((c) => {
    const b = books.find((x) => x.code === c.usfm);
    return {
      name: c.name, slug: slugifyBook(c.name), usfm: c.usfm, testament: c.testament, section: c.section,
      language: c.language, deuterocanonical: Boolean(c.deuterocanonical),
      status: b ? 'reviewed' : 'not-started', reviewers: b ? b.reviewers.length : 0,
    };
  });

  const allCross = books.flatMap((b) => b.verses.flatMap((v) => Object.values(v.reviews).filter((r) => r.crossCheck?.result)));
  const mean = (xs: number[]) => (xs.length ? round(xs.reduce((s, x) => s + x, 0) / xs.length) : null);
  const summary: SiteSummary = {
    generatedAt: new Date().toISOString(),
    reviewers: [...reviewers.values()],
    books: books.map((b) => ({
      slug: b.slug, name: b.name, code: b.code, language: b.language, deuterocanonical: b.deuterocanonical,
      verseCount: b.verseCount, chapterCount: b.chapters.length, reviewers: b.reviewers,
      flaggedAny: b.union.flaggedAny, flaggedAll: b.union.flaggedAll, significantAny: b.union.significantAny,
      flaggedMajority: b.union.flaggedMajority,
      adjudication: b.adjudications.find((a) => a.complete) ?? null,
      meanPairKappa: mean(b.pairs.map((p) => p.kappa3)),
      meanPairExact: mean(b.pairs.map((p) => p.exactRate)),
      fleissKappa: b.fleissKappa,
    })),
    totals: {
      canonBooks: CANON.length,
      booksReviewed: books.length,
      versesReviewed: books.reduce((s, b) => s + b.verseCount, 0),
      verseReviews: books.reduce((s, b) => s + b.verses.reduce((t, v) => t + v.summary.reviewedBy, 0), 0),
      reviewers: reviewers.size,
      flaggedAny: books.reduce((s, b) => s + b.union.flaggedAny, 0),
      flaggedAll: books.reduce((s, b) => s + b.union.flaggedAll, 0),
      significantAny: books.reduce((s, b) => s + b.union.significantAny, 0),
      crossChecked: allCross.length,
      crossCheckSupported: allCross.filter((r) => r.crossCheck!.result === 'supported').length,
    },
    canon,
    warnings,
  };

  // Precompute revision parts for the reader (kept out of VerseReview type for brevity).
  for (const b of books) for (const v of b.verses) for (const r of Object.values(v.reviews)) {
    const parts = revisionParts(r.revision);
    if (parts) (r as any).revisionParts = { ...parts, full: parts.partial ? spliceRevision(v.web.text, parts.text) : parts.text };
  }

  fs.rmSync(OUT_DIR, { recursive: true, force: true });
  fs.mkdirSync(path.join(OUT_DIR, 'books'), { recursive: true });
  fs.writeFileSync(path.join(OUT_DIR, 'summary.json'), JSON.stringify(summary, null, 1));
  for (const b of books) fs.writeFileSync(path.join(OUT_DIR, 'books', `${b.slug}.json`), JSON.stringify(b));
  console.log(`Wrote ${rel(OUT_DIR)}: ${books.length} book(s), ${reviewers.size} reviewer(s) [${[...reviewers.values()].map((r) => r.label).join(', ')}], ${warnings.length} warning(s)`);
}

main();
