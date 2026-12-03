// Shared types for the generated site data (written by scripts/ingest.ts,
// read by the Astro pages through src/lib/data.ts).

export type Verdict = 'ok' | 'minor' | 'significant';
export const VERDICTS: Verdict[] = ['ok', 'minor', 'significant'];

export interface Reviewer {
  /** Folder slug under reviews/, e.g. "claude-opus-5-5". */
  id: string;
  /** Human label, e.g. "Claude Opus 5.5". */
  label: string;
  /** Stable 1-based colour slot (assigned in discovery order). */
  slot: number;
  /** Book slugs this reviewer has a review for. */
  books: string[];
}

export interface CrossCheck {
  source?: string;
  url?: string;
  result?: string;
  note?: string;
}

export interface Recension {
  follows?: string;
  gii_differs?: string;
  note?: string;
}

export interface VerseReview {
  verdict: Verdict;
  final: Verdict;
  issues: string[];
  confidence: string | null;
  literal: string | null;
  revision: string | null;
  rationale: string | null;
  globals: string[];
  crossCheck: CrossCheck | null;
  recension: Recension | null;
  /** Flag track retro-classified from the issue types (scripts/tracks.py, policy §11.2); null when not flagged. */
  track: 'accuracy' | 'policy' | null;
  /** The suggestion as the site shows it (scripts/check_suggestions.py); null when there is none. */
  suggestion: NormalizedSuggestion | null;
}

/** A reviewer suggestion normalized under policy §11.4 (reviews/derived/suggestions.json). */
export interface NormalizedSuggestion {
  /** The original, as the reviewer wrote it. */
  original: string;
  /** One replacement text with alternatives and notes moved out; null when the suggestion was only an instruction. */
  text: string | null;
  /** Alternatives and bracketed notes taken out of the text. */
  notes: string[];
  /** Not a complete verse (ellipsis, a fragment, or an instruction). */
  incomplete: boolean;
  incomplete_reasons: string[];
  /** The policy rules the original breaks. */
  violations: string[];
  /** Tobit: the independent adjudication found that it crosses recensions (§4.3.2, §11.5). */
  cross_recension: boolean;
  adjudicator: { valid: boolean; adoptable: boolean; reason: string } | null;
}

export interface ComparisonNote {
  /** Which comparison the note comes from, e.g. "Claude Opus 5.5 vs Gemini 4 Neon". */
  comparison: string;
  /** Section heading, e.g. "Only Gemini 4 Neon flagged". */
  section: string;
  winner: string | null;
  text: string;
}

export interface KetivQere {
  ketiv: string;
  qere: string;
  type?: string;
}

export interface OriginalText {
  language: 'Hebrew' | 'Greek';
  /** Label of the text form shown, e.g. "WLC (qere)" or "GI — Codex Vaticanus (B)". */
  label: string;
  text: string;
  dir: 'rtl' | 'ltr';
  ketivText?: string | null;
  ketivQere?: KetivQere[];
  refs?: string[];
  apparatus?: { ref: string; text: string }[];
  other?: { label: string; status: string; text: string | null; note: string | null; refs: string[] } | null;
  versificationNote?: string | null;
}

export interface VerseSummary {
  /** Number of reviewers with a final verdict other than ok. */
  flaggedBy: number;
  significantBy: number;
  reviewedBy: number;
  maxFinal: Verdict;
  /** all reviewers gave the same final verdict */
  unanimous: boolean;
  hasRevision: boolean;
  /** Most severe adjudicated verdict across comparison files (null when none adjudicated this verse). */
  adjudicated: Verdict | null;
  /** Each adjudicator's verdict for this verse (only where an adjudication was recorded). */
  adjudications: { by: string; comparison: string; verdict: Verdict }[];
  /** Strict-majority final verdict among reviewers (null on a tie or with fewer than 3 reviewers). */
  majority: Verdict | null;
}

export interface SuggestionJudgment {
  reviewer: string;
  text: string | null;
  valid: boolean;
  adoptable: boolean;
  reason: string;
}

/** One verse in the independent adjudication (Grok 4.7). Absent fields are null, not omitted. */
export interface IndependentRuling {
  ref: string;
  pattern: 'two_vs_one' | 'three_distinct';
  votes: Record<string, Verdict>;
  verdict: Verdict;
  track: 'accuracy' | 'policy' | null;
  sidedWith: string[];
  confidence: 'high' | 'medium' | 'low';
  needsHumanDecision: boolean;
  oneLine: string;
  rationale: string;
  policySections: string[];
  suggestions: SuggestionJudgment[];
  recommendedText: string | null;
  note: string | null;
}

/** Book-level summary of reviews/adjudication/*.adjudication.json. The per-verse text lives on Verse.independent. */
export interface IndependentAdjudication {
  file: string;
  modelId: string;
  provider: string;
  label: string;
  date: string;
  policyVersion: string;
  judged: number;
  counts: Record<Verdict, number>;
  tracks: { accuracy: number; policy: number; null: number };
  sidedWith: Record<string, number>;
  ties: { ref: string; verdict: Verdict; reason: string }[];
  invalidSuggestionCount: number;
  needsHumanDecision: string[];
}

export interface Verse {
  key: string; // "4:5"
  ref: string; // "Ruth 4:5"
  chapter: number;
  verse: number;
  web: { text: string; footnotes: { ref: string; text: string }[] };
  baseText?: { label: string; text: string } | null;
  original: OriginalText;
  reviews: Record<string, VerseReview>;
  notes: ComparisonNote[];
  summary: VerseSummary;
  /** Independent adjudication of a non-unanimous verse, or null when the reviewers agreed or none was written. */
  independent: IndependentRuling | null;
}

export interface GlobalIssue {
  reviewer: string;
  id: string;
  title: string;
  issueType: string | null;
  verses: string[];
  note: string | null;
}

export interface GlobalIssueCluster {
  title: string;
  members: GlobalIssue[];
  verses: string[];
}

export interface Spotlight {
  title: string;
  analysis: string;
}

export interface ComparisonInfo {
  file: string;
  name: string;
  models: string[]; // reviewer ids (or labels when unresolved)
  modelLabels: string[];
  adjudicator: string | null;
  spotlightsHeading: string | null;
  spotlights: Spotlight[];
  takeaways: string[];
  recensionNotes: string[];
  baselineNotes: string[];
  adjudicatedCounts: (Partial<Record<Verdict, number>> & { significant_verses?: string[] }) | null;
  winnerTally: Record<string, number> | null;
  /** Named lists of verses found at the top level of the file (e.g. unanimous, two_vs_one). */
  verseGroups: { name: string; keys: string[] }[];
}

export interface ReviewProvenance {
  reviewer: string;
  path: string;
  reviewerText: string;
  method: string | null;
  blindStatement: string | null;
  addedIn: { hash: string; short: string; date: string; subject: string } | null;
}

export interface Highlight {
  key: string;
  ref: string;
  reasons: string[];
  score: number;
}

export interface BookData {
  code: string;
  slug: string;
  name: string;
  language: 'Hebrew' | 'Greek';
  deuterocanonical: boolean;
  verseCount: number;
  /** Per-chapter counts, copied from stats.json. */
  chapters: { n: number; verses: number; flagged: number }[];
  sources: Record<string, string>;
  greekFormFollowed: { form: string; evidence: string } | null;
  crossCheckSource: string | null;
  reviewers: string[];
  provenance: ReviewProvenance[];
  verses: Verse[];
  globalIssues: GlobalIssue[];
  globalClusters: GlobalIssueCluster[];
  comparisons: ComparisonInfo[];
  /** Independent adjudication. Null when this book has none. Its counts are in stats.json. */
  independentAdjudication: IndependentAdjudication | null;
  highlights: Highlight[];
  recensionMixing: { key: string; by: string[] }[];
}

export interface CanonBook {
  name: string;
  slug: string;
  usfm: string;
  testament: 'OT' | 'NT';
  section: string;
  language: string;
  deuterocanonical: boolean;
  status: 'reviewed' | 'not-started';
  reviewers: number;
}

export interface SiteSummary {
  generatedAt: string;
  reviewers: Reviewer[];
  books: {
    slug: string;
    name: string;
    code: string;
    language: string;
    deuterocanonical: boolean;
    reviewers: string[];
  }[];
  canon: CanonBook[];
  warnings: string[];
}
