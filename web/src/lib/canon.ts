// The 73-book Catholic canon in the usual Catholic order.
// Static reference data: which books exist, not which have been reviewed
// (review status is computed from reviews/ at build time).

export interface CanonEntry {
  name: string;
  usfm: string;
  testament: 'OT' | 'NT';
  section: string;
  language: string;
  deuterocanonical?: boolean;
  /** Short note on what makes the book's source text tricky. */
  challenge?: string;
}

const H = 'Hebrew';
const G = 'Greek';

export const CANON: CanonEntry[] = [
  { name: 'Genesis', usfm: 'GEN', testament: 'OT', section: 'Pentateuch', language: H },
  { name: 'Exodus', usfm: 'EXO', testament: 'OT', section: 'Pentateuch', language: H },
  { name: 'Leviticus', usfm: 'LEV', testament: 'OT', section: 'Pentateuch', language: H },
  { name: 'Numbers', usfm: 'NUM', testament: 'OT', section: 'Pentateuch', language: H },
  { name: 'Deuteronomy', usfm: 'DEU', testament: 'OT', section: 'Pentateuch', language: H },
  { name: 'Joshua', usfm: 'JOS', testament: 'OT', section: 'Historical', language: H },
  { name: 'Judges', usfm: 'JDG', testament: 'OT', section: 'Historical', language: H },
  { name: 'Ruth', usfm: 'RUT', testament: 'OT', section: 'Historical', language: H },
  { name: '1 Samuel', usfm: '1SA', testament: 'OT', section: 'Historical', language: H },
  { name: '2 Samuel', usfm: '2SA', testament: 'OT', section: 'Historical', language: H },
  { name: '1 Kings', usfm: '1KI', testament: 'OT', section: 'Historical', language: H },
  { name: '2 Kings', usfm: '2KI', testament: 'OT', section: 'Historical', language: H },
  { name: '1 Chronicles', usfm: '1CH', testament: 'OT', section: 'Historical', language: H },
  { name: '2 Chronicles', usfm: '2CH', testament: 'OT', section: 'Historical', language: H },
  { name: 'Ezra', usfm: 'EZR', testament: 'OT', section: 'Historical', language: 'Hebrew & Aramaic' },
  { name: 'Nehemiah', usfm: 'NEH', testament: 'OT', section: 'Historical', language: H },
  { name: 'Tobit', usfm: 'TOB', testament: 'OT', section: 'Historical', language: G, deuterocanonical: true, challenge: 'Two Greek forms (short GI, long GII); WEB-C follows GI.' },
  { name: 'Judith', usfm: 'JDT', testament: 'OT', section: 'Historical', language: G, deuterocanonical: true, challenge: 'Greek only; Vulgate is a markedly different (shorter) text.' },
  { name: 'Esther', usfm: 'ESG', testament: 'OT', section: 'Historical', language: 'Hebrew + Greek additions', deuterocanonical: true, challenge: 'Hebrew book with six Greek additions (A–F) and two Greek forms; chapter/verse lettering varies by edition.' },
  { name: '1 Maccabees', usfm: '1MA', testament: 'OT', section: 'Historical', language: G, deuterocanonical: true, challenge: 'Hebrew original lost; Greek is the source.' },
  { name: '2 Maccabees', usfm: '2MA', testament: 'OT', section: 'Historical', language: G, deuterocanonical: true },
  { name: 'Job', usfm: 'JOB', testament: 'OT', section: 'Wisdom', language: H },
  { name: 'Psalms', usfm: 'PSA', testament: 'OT', section: 'Wisdom', language: H, challenge: 'Hebrew vs. Greek/Vulgate psalm numbering; titles counted as verses in Hebrew.' },
  { name: 'Proverbs', usfm: 'PRO', testament: 'OT', section: 'Wisdom', language: H },
  { name: 'Ecclesiastes', usfm: 'ECC', testament: 'OT', section: 'Wisdom', language: H },
  { name: 'Song of Songs', usfm: 'SNG', testament: 'OT', section: 'Wisdom', language: H },
  { name: 'Wisdom', usfm: 'WIS', testament: 'OT', section: 'Wisdom', language: G, deuterocanonical: true },
  { name: 'Sirach', usfm: 'SIR', testament: 'OT', section: 'Wisdom', language: 'Greek (+ Hebrew fragments)', deuterocanonical: true, challenge: 'Greek translation plus partial Hebrew manuscripts (Cairo Geniza, Masada, Qumran), a longer GII form and a prologue.' },
  { name: 'Isaiah', usfm: 'ISA', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Jeremiah', usfm: 'JER', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Lamentations', usfm: 'LAM', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Baruch', usfm: 'BAR', testament: 'OT', section: 'Prophets', language: G, deuterocanonical: true, challenge: 'Greek; chapter 6 is the Letter of Jeremiah (a separate book in some editions).' },
  { name: 'Ezekiel', usfm: 'EZK', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Daniel', usfm: 'DAN', testament: 'OT', section: 'Prophets', language: 'Hebrew, Aramaic + Greek additions', deuterocanonical: true, challenge: 'Hebrew/Aramaic with Greek additions (Prayer of Azariah, Susanna, Bel and the Dragon) in two Greek forms (Old Greek and Theodotion).' },
  { name: 'Hosea', usfm: 'HOS', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Joel', usfm: 'JOL', testament: 'OT', section: 'Prophets', language: H, challenge: 'English and Hebrew chapter divisions differ.' },
  { name: 'Amos', usfm: 'AMO', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Obadiah', usfm: 'OBA', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Jonah', usfm: 'JON', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Micah', usfm: 'MIC', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Nahum', usfm: 'NAM', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Habakkuk', usfm: 'HAB', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Zephaniah', usfm: 'ZEP', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Haggai', usfm: 'HAG', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Zechariah', usfm: 'ZEC', testament: 'OT', section: 'Prophets', language: H },
  { name: 'Malachi', usfm: 'MAL', testament: 'OT', section: 'Prophets', language: H, challenge: 'English and Hebrew chapter divisions differ.' },
  { name: 'Matthew', usfm: 'MAT', testament: 'NT', section: 'Gospels', language: G },
  { name: 'Mark', usfm: 'MRK', testament: 'NT', section: 'Gospels', language: G },
  { name: 'Luke', usfm: 'LUK', testament: 'NT', section: 'Gospels', language: G },
  { name: 'John', usfm: 'JHN', testament: 'NT', section: 'Gospels', language: G },
  { name: 'Acts', usfm: 'ACT', testament: 'NT', section: 'Acts', language: G },
  { name: 'Romans', usfm: 'ROM', testament: 'NT', section: 'Letters', language: G },
  { name: '1 Corinthians', usfm: '1CO', testament: 'NT', section: 'Letters', language: G },
  { name: '2 Corinthians', usfm: '2CO', testament: 'NT', section: 'Letters', language: G },
  { name: 'Galatians', usfm: 'GAL', testament: 'NT', section: 'Letters', language: G },
  { name: 'Ephesians', usfm: 'EPH', testament: 'NT', section: 'Letters', language: G },
  { name: 'Philippians', usfm: 'PHP', testament: 'NT', section: 'Letters', language: G },
  { name: 'Colossians', usfm: 'COL', testament: 'NT', section: 'Letters', language: G },
  { name: '1 Thessalonians', usfm: '1TH', testament: 'NT', section: 'Letters', language: G },
  { name: '2 Thessalonians', usfm: '2TH', testament: 'NT', section: 'Letters', language: G },
  { name: '1 Timothy', usfm: '1TI', testament: 'NT', section: 'Letters', language: G },
  { name: '2 Timothy', usfm: '2TI', testament: 'NT', section: 'Letters', language: G },
  { name: 'Titus', usfm: 'TIT', testament: 'NT', section: 'Letters', language: G },
  { name: 'Philemon', usfm: 'PHM', testament: 'NT', section: 'Letters', language: G },
  { name: 'Hebrews', usfm: 'HEB', testament: 'NT', section: 'Letters', language: G },
  { name: 'James', usfm: 'JAS', testament: 'NT', section: 'Letters', language: G },
  { name: '1 Peter', usfm: '1PE', testament: 'NT', section: 'Letters', language: G },
  { name: '2 Peter', usfm: '2PE', testament: 'NT', section: 'Letters', language: G },
  { name: '1 John', usfm: '1JN', testament: 'NT', section: 'Letters', language: G },
  { name: '2 John', usfm: '2JN', testament: 'NT', section: 'Letters', language: G },
  { name: '3 John', usfm: '3JN', testament: 'NT', section: 'Letters', language: G },
  { name: 'Jude', usfm: 'JUD', testament: 'NT', section: 'Letters', language: G },
  { name: 'Revelation', usfm: 'REV', testament: 'NT', section: 'Revelation', language: G },
];

/** USFM aliases used by the data files (Esther may appear as EST). */
export const USFM_ALIASES: Record<string, string> = { EST: 'ESG' };

export function slugifyBook(name: string): string {
  return name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
}
