// Committed provenance data that does not need git history at build time:
// reviews/manifest.json (scripts/build_manifest.py) and reviews/prompts/index.json (exported from T3 Code).
import manifestRaw from '../../../reviews/manifest.json';
import promptsRaw from '../../../reviews/prompts/index.json';

export interface ManifestCommit { hash: string; date: string; committer_date: string; subject: string }
export interface ManifestFile {
  path: string; category: string; first_commit: ManifestCommit | null; last_commit: ManifestCommit | null;
  sha256: string; bytes: number; uncommitted_changes: boolean;
}
export const manifest = manifestRaw as unknown as { what_it_shows: string; what_it_does_not_show: string; files: ManifestFile[] };

export interface PromptRun {
  file: string; title: string; model: string; provider: string; effort: string; created_at_utc: string;
  runtime_mode: string; role?: string;
}
export const promptRuns = (promptsRaw as unknown as PromptRun[]).map((p) => ({ ...p, slug: p.file.replace(/\.md$/, '') }));

/** "claude-opus-5-5" / "gpt-6.2-astra" / "grok-4.7" -> display label. */
export function modelLabel(id: string): string {
  const known: Record<string, string> = {
    'claude-opus-5-5': 'Claude Opus 5.5', 'gemini-4-neon': 'Gemini 4 Neon', 'gpt-6.2-astra': 'GPT 6.2 Astra', 'grok-4.7': 'Grok 4.7',
  };
  return known[id] ?? id;
}

/** What a run did, from its file name: "gemini-4-neon.tobit" -> "Tobit review". */
export function runPurpose(p: PromptRun): string {
  if (p.role === 'adjudicator') return 'Independent adjudication (Ruth + Tobit)';
  const part = p.file.split('.').slice(-2, -1)[0] ?? '';
  return part.split('-').map((x) => x.charAt(0).toUpperCase() + x.slice(1)).join(' + ') + ' review';
}

export const fmtDate = (iso: string) => {
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso : d.toISOString().replace('T', ' ').slice(0, 16) + ' UTC';
};
