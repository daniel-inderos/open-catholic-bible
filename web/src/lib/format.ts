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

export function cmpKey(a: string, b: string): number {
  const [ac, av] = a.split(':').map((x) => parseInt(x, 10));
  const [bc, bv] = b.split(':').map((x) => parseInt(x, 10));
  return ac - bc || av - bv;
}

/** Collapse a sorted list of "c:v" keys into ranges: 4:1, 4:3-4:4 -> "4:1, 4:3–4". */
export function refList(keys: string[]): string {
  const sorted = [...keys].sort(cmpKey);
  const out: string[] = [];
  let i = 0;
  while (i < sorted.length) {
    const [c, v] = sorted[i].split(':').map(Number);
    let j = i;
    while (j + 1 < sorted.length) {
      const [c2, v2] = sorted[j + 1].split(':').map(Number);
      const [, vj] = sorted[j].split(':').map(Number);
      if (c2 === c && v2 === vj + 1) j++;
      else break;
    }
    const [, vEnd] = sorted[j].split(':').map(Number);
    out.push(j > i ? `${c}:${v}–${vEnd}` : `${c}:${v}`);
    i = j + 1;
  }
  return out.join(', ');
}

export function kappaWord(k: number | null | undefined): string {
  if (k == null) return '';
  if (k >= 0.8) return 'almost perfect';
  if (k >= 0.6) return 'substantial';
  if (k >= 0.4) return 'moderate';
  if (k >= 0.2) return 'fair';
  return 'slight';
}
