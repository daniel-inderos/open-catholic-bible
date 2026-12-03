// Loads the JSON written by scripts/ingest.ts. Everything here runs at build time.
import type { BookData, Reviewer, SiteSummary } from './types.ts';

const summaryModules = import.meta.glob<{ default: SiteSummary }>('../generated/summary.json', { eager: true });
const bookModules = import.meta.glob<{ default: BookData }>('../generated/books/*.json', { eager: true });

const summaryModule = Object.values(summaryModules)[0];
if (!summaryModule) {
  throw new Error('src/generated/summary.json is missing: run `npm run ingest` (it runs automatically before dev/build).');
}

export const summary: SiteSummary = summaryModule.default;
export const reviewers: Reviewer[] = summary.reviewers;
const books: BookData[] = Object.values(bookModules).map((m) => m.default);
const order = new Map(summary.books.map((b, i) => [b.slug, i]));
books.sort((a, b) => (order.get(a.slug) ?? 0) - (order.get(b.slug) ?? 0));

export function getBooks(): BookData[] {
  return books;
}

export function getBook(slug: string): BookData {
  const b = books.find((x) => x.slug === slug);
  if (!b) throw new Error(`No generated data for book ${slug}`);
  return b;
}

export function reviewer(id: string): Reviewer {
  return reviewers.find((r) => r.id === id) ?? { id, label: id, slot: 9, books: [] };
}
