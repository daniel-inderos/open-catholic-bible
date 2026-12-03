// Per-verse summaries shared by the build-time pages and the client-side reader.
import type { Verdict, Verse, VerseReview } from './types.ts';

export type RevisionParts = { text: string | null; notes: string[]; partial: boolean; full: string | null };
export type ReviewWithParts = VerseReview & { revisionParts?: RevisionParts };

const RANK: Record<Verdict, number> = { ok: 0, minor: 1, significant: 2 };

/** Reviewer ids (in site order) that reviewed this verse. */
export function reviewedBy(v: Verse, order: string[]): string[] {
  return order.filter((id) => v.reviews[id]);
}

/** One plain sentence on where the models landed, e.g. "All 3 models flagged this as significant." */
export function consensusLine(v: Verse, order: string[]): string {
  const ids = reviewedBy(v, order);
  const n = ids.length;
  if (!n) return 'Not reviewed yet.';
  const all = n === 1 ? 'The model' : n === 2 ? 'Both models' : `All ${n} models`;
  const flagged = v.summary.flaggedBy;
  if (flagged === 0) return `${all} found no change needed.`;
  if (flagged === n) {
    if (v.summary.unanimous) return `${all} flagged this as ${v.reviews[ids[0]].final}.`;
    return `${all} flagged this; ${v.summary.significantBy} of ${n} as significant.`;
  }
  const sig = v.summary.significantBy;
  const how = sig === 0 ? ' as minor' : sig === flagged ? ' as significant' : `, ${sig} as significant`;
  return `${flagged} of ${n} models flagged this${how}.`;
}

/**
 * The suggested revision to show first: the preferred reviewer's if it has one,
 * otherwise the one from the most severe flag (ties go to site order). A suggestion
 * from a model that ended up not flagging the verse is not put forward.
 */
export function leadRevision(v: Verse, order: string[], prefer?: string | null): { id: string; review: ReviewWithParts; others: number } | null {
  const withRev = reviewedBy(v, order).filter((id) => v.reviews[id].revision);
  const flagged = withRev.filter((id) => v.reviews[id].final !== 'ok');
  const id =
    prefer && withRev.includes(prefer)
      ? prefer
      : [...flagged].sort((a, b) => RANK[v.reviews[b].final] - RANK[v.reviews[a].final])[0];
  if (!id) return null;
  return { id, review: v.reviews[id] as ReviewWithParts, others: withRev.filter((x) => x !== id).length };
}

export const VERDICT_WORD: Record<Verdict, string> = { ok: 'no change needed', minor: 'minor', significant: 'significant' };
