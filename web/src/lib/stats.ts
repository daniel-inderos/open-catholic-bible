// The one source of every count on the site: reviews/derived/stats.json, written by scripts/build_stats.py
// from the review files, the comparisons, the independent adjudication, the flag tracks and the human verdicts.
// Pages print numbers through <Stat k="..."/> so that scripts/check_counts.py can verify the built HTML.
import raw from '../../../reviews/derived/stats.json';

type Counts = { ok: number; minor: number; significant: number };
export interface PairAgreement {
  a: string; b: string; n: number; exact: number; exact_rate: number; kappa3: number;
  binary: number; binary_rate: number; kappa_binary: number; both_flagged: number; only_a: number; only_b: number;
}
export interface Agreement {
  n: number; pairs: PairAgreement[]; fleiss3: number | null; fleiss_binary: number | null;
  mean_pair_exact: number | null; mean_pair_kappa3: number | null; mean_pair_binary: number | null; mean_pair_kappa_binary: number | null;
}
export interface ModelBookStats {
  label: string; source: string; initial: Counts; final: Counts; flagged_initial: number; flagged_final: number;
  withdrawn: string[]; changed_after_cross_check: string[]; issue_types: Record<string, number>;
  cross_check: Record<string, number>; cross_checked: number; tracks: { accuracy: number; policy: number };
  accuracy_final: Counts; recension_follows: Record<string, number> | null; global_issues: number; with_revision: number;
}
export interface Union { flagged_any: number; flagged_all: number; flagged_majority: number; significant_any: number; significant_all: number; all_ok: number }
export interface ReviewerJudgment { by: string; comparison: string; file: string; counts: Counts; needs_change: number; significant: string[]; complete: boolean; judged: number }
export interface BookStats {
  name: string; code: string; verse_count: number; chapter_count: number; reviewers: string[];
  models: Record<string, ModelBookStats>;
  union: Union;
  unanimous_flag_refs: string[];
  tracks: { accuracy: Union; policy_only_verses: number; policy_only_refs: string[]; flags: { accuracy: number; policy: number } };
  agreement: { all: Agreement; accuracy: Agreement };
  chapters: { n: number; verses: number; flagged: number }[];
  independent: {
    file: string; by: string; judged: number; by_verdict: Counts; by_track: { accuracy: number; policy: number; none: number };
    three_way_ties: number; invalid_suggestions: number; needs_human_decision: string[]; recommended_texts: number;
    post_hoc_compared: number | null; post_hoc_agreed: number | null;
  } | null;
  reviewer_judgments: ReviewerJudgment[];
  suggestions: { suggestions: number; legacy_violations: number; with_notes: number; incomplete: number; cross_recension: number; adjudicator_invalid: number; recommended_texts: number };
  human: { file: string | null; unanimous_flags: number; reviewed: number; uphold: number; modify: number; reject: number; upheld: number; fraction_upheld: number | null };
}
export interface Stats {
  reviewers: { id: string; label: string }[];
  totals: {
    canon_books: number; books_reviewed: number; books_remaining: number; verses_reviewed: number; verse_reviews: number;
    reviewers: number; flagged_any: number; flagged_all: number; significant_any: number; adjudicated: number;
    post_hoc_compared: number; post_hoc_agreed: number;
  };
  books: Record<string, BookStats>;
}

export const stats = raw as unknown as Stats;

export function bookStats(slug: string): BookStats {
  const b = stats.books[slug];
  if (!b) throw new Error(`reviews/derived/stats.json has no book ${slug}`);
  return b;
}

/** Look up a dotted path, e.g. "books.ruth.union.flagged_any" or "books.ruth.agreement.all.pairs.0.kappa3". */
export function statValue(path: string): number | null {
  let cur: any = stats;
  for (const part of path.split('.')) {
    if (cur == null) break;
    cur = cur[part];
  }
  if (cur === null) return null;
  if (typeof cur !== 'number') throw new Error(`stats.json: ${path} is not a number (${JSON.stringify(cur)})`);
  return cur;
}

export type StatFormat = 'int' | 'pct' | 'k';

/** Must match format_stat() in scripts/check_counts.py. */
export function formatStat(v: number | null, fmt: StatFormat = 'int'): string {
  if (v == null) return '—';
  if (fmt === 'pct') return `${Math.round(v * 100)}%`;
  if (fmt === 'k') return v.toFixed(2);
  return String(v);
}
