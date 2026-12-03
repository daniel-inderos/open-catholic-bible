// Small formatting helpers shared by pages and the client-side reader.

export function escapeHtml(s: string): string {
  return s.replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);
}

/**
 * Minimal, safe inline Markdown for adjudication notes: **bold**, *italic*, `code`.
 * Input is escaped first, so no HTML from the data can get through.
 */
export function inlineMd(s: string | null | undefined): string {
  if (!s) return '';
  let h = escapeHtml(s);
  h = h.replace(/`([^`]+)`/g, '<code>$1</code>');
  h = h.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  h = h.replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?=[^*\w]|$)/g, '$1<em>$2</em>');
  return h;
}

export const pct = (x: number | null | undefined, digits = 0) =>
  x == null ? '—' : `${(x * 100).toFixed(digits)}%`;

export const fix = (x: number | null | undefined, digits = 2) => (x == null ? '—' : x.toFixed(digits));

export function kappaWord(k: number | null | undefined): string {
  if (k == null) return '';
  if (k >= 0.8) return 'almost perfect';
  if (k >= 0.6) return 'substantial';
  if (k >= 0.4) return 'moderate';
  if (k >= 0.2) return 'fair';
  return 'slight';
}
