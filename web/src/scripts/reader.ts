// Client-side reader: verse selection, the review panel, and the reading
// options. All data comes from the JSON the page embeds at build time; nothing
// is fetched.
import { divineNameHtml, escapeHtml as esc, inlineMd } from '../lib/format.ts';
import { consensusLine, leadRevision, reviewedBy, VERDICT_WORD, type ReviewWithParts as Review } from '../lib/verse.ts';
import type { GlobalIssue, Reviewer, Verse } from '../lib/types.ts';

interface Payload {
  book: { slug: string; name: string; language: string; crossCheckSource: string | null; chapterCount: number };
  chapter: number;
  repo: string;
  repoPlaceholder: boolean;
  reviewers: Reviewer[];
  globals: GlobalIssue[];
  verses: Verse[];
}

const store = {
  get(k: string): string | null {
    try { return localStorage.getItem(`ocb-${k}`); } catch { return null; }
  },
  set(k: string, v: string) {
    try { localStorage.setItem(`ocb-${k}`, v); } catch { /* ignore */ }
  },
};

const XREF_LABEL: Record<string, string> = {
  supported: 'Supported',
  partially_supported: 'Partly supported',
  not_supported: 'Not supported',
  not_addressed: 'Not addressed',
};
const GII_LABEL: Record<string, string> = { same: 'same as GI', minor: 'differs slightly', substantial: 'differs substantially', absent: 'not extant' };

export function initReader() {
  const dataEl = document.getElementById('chapter-data');
  const root = document.querySelector<HTMLElement>('.reader');
  if (!dataEl || !root) return;
  const data: Payload = JSON.parse(dataEl.textContent || '{}');
  const byKey = new Map(data.verses.map((v) => [v.key, v]));
  const revById = new Map(data.reviewers.map((r) => [r.id, r]));
  const order = data.reviewers.map((r) => r.id);
  const label = (id: string) => revById.get(id)?.label ?? id;
  const panel = root.querySelector<HTMLElement>('.panel')!;
  const body = panel.querySelector<HTMLElement>('.panel-body')!;
  const backdrop = root.querySelector<HTMLElement>('.panel-backdrop')!;
  const mobile = () => window.matchMedia('(max-width: 1040px)').matches;
  let current: string | null = null;
  let lastTrigger: HTMLElement | null = null;

  // ---------- reading options
  const revPick = root.querySelector<HTMLElement>('.rev-pick')!;
  const revSelect = root.querySelector<HTMLSelectElement>('select[data-reviewer]')!;
  const banner = root.querySelector<HTMLElement>('.rev-banner')!;
  const revisedBtn = root.querySelector<HTMLButtonElement>('button[data-toggle="revised"]')!;
  const versesBtn = root.querySelector<HTMLButtonElement>('button[data-toggle="verses"]')!;

  function applyMode(mode: 'original' | 'revised') {
    root!.dataset.mode = mode;
    revisedBtn.setAttribute('aria-checked', String(mode === 'revised'));
    revPick.hidden = mode !== 'revised';
    banner.hidden = mode !== 'revised';
    const rid = revSelect.value;
    let shown = 0;
    let partial = 0;
    root!.querySelectorAll<HTMLElement>('.text .v').forEach((el) => {
      const v = byKey.get(el.dataset.key!)!;
      const vt = el.querySelector<HTMLElement>('.vt')!;
      const parts = (v.reviews[rid] as Review | undefined)?.revisionParts;
      el.classList.remove('revised', 'partial-rev');
      vt.removeAttribute('title');
      vt.innerHTML = divineNameHtml(v.web.text);
      if (mode !== 'revised' || !parts) return;
      if (parts.full) {
        vt.innerHTML = divineNameHtml(parts.full);
        el.classList.add('revised');
        shown++;
      } else {
        el.classList.add('partial-rev');
        vt.title = `Incomplete suggestion (could not be placed in the verse): ${parts.text ?? parts.notes.join('; ')}`;
        partial++;
      }
    });
    const countEl = banner.querySelector('[data-rev-count]');
    if (countEl) {
      countEl.textContent = `${shown} underlined verse${shown === 1 ? '' : 's'} in this chapter show${shown === 1 ? 's' : ''} ${label(rid)}’s suggestion${
        partial ? `; ${partial} more ha${partial === 1 ? 's' : 've'} a partial suggestion (dotted underline) shown in the review` : ''
      }. No person has reviewed or approved these.`;
    }
    store.set('mode', mode);
    if (current) render(byKey.get(current)!);
  }

  function applyLayout(layout: 'prose' | 'verses') {
    root!.dataset.layout = layout;
    versesBtn.setAttribute('aria-checked', String(layout === 'verses'));
    store.set('layout', layout);
  }

  revisedBtn.addEventListener('click', () => applyMode(root.dataset.mode === 'revised' ? 'original' : 'revised'));
  versesBtn.addEventListener('click', () => applyLayout(root.dataset.layout === 'verses' ? 'prose' : 'verses'));
  revSelect.addEventListener('change', () => {
    store.set('rev-reviewer', revSelect.value);
    applyMode('revised');
  });

  const savedRev = store.get('rev-reviewer');
  if (savedRev && revById.has(savedRev)) revSelect.value = savedRev;
  if (store.get('layout') === 'verses') applyLayout('verses');
  const hasRev = data.verses.some((v) => v.summary.hasRevision);
  applyMode(store.get('mode') === 'revised' && hasRev ? 'revised' : 'original');

  // ---------- panel rendering
  const verdict = (v: string) => `<span class="verdict v-${esc(v)}">${esc(VERDICT_WORD[v as keyof typeof VERDICT_WORD] ?? v)}</span>`;
  const short = (comparison: string) => esc(comparison.replace(/:.*$/, ''));

  /** The normalized suggestion (scripts/check_suggestions.py): one text, its notes listed apart, and labels. */
  function revisionHtml(r: Review): string {
    const n = r.suggestion;
    const p = r.revisionParts;
    const labels: string[] = [];
    if (n?.incomplete) labels.push(`<span class="p-label">Incomplete suggestion</span>`);
    if (n?.cross_recension) labels.push(`<span class="p-label">Crosses recensions: uses the long Greek text (GII)</span>`);
    let h = labels.length ? `<p class="p-labels">${labels.join(' ')}</p>` : '';
    const text = n ? n.text : p?.text ?? r.revision;
    h += text ? `<p class="p-text">${inlineMd(text)}</p>` : `<p class="p-note">No replacement text, only an instruction (below).</p>`;
    const notes = n?.notes ?? p?.notes ?? [];
    if (notes.length) h += `<p class="p-note">Alternatives and notes the reviewer put inside the suggestion, kept apart here:</p><ul class="p-fn">${notes.map((x) => `<li>${inlineMd(x)}</li>`).join('')}</ul>`;
    if (n?.incomplete && n.incomplete_reasons.length) {
      h += `<p class="p-note">Not a complete verse (${esc(n.incomplete_reasons.join('; '))}). ${p?.full ? 'The reading text places it in the verse where it fits.' : 'The reading text leaves this verse unchanged.'}</p>`;
    }
    if (n?.adjudicator && !n.adjudicator.valid) h += `<p class="p-note">The independent adjudicator marked this suggestion invalid: ${inlineMd(n.adjudicator.reason)}</p>`;
    return h;
  }

  function originalHtml(v: Verse): string {
    const o = v.original;
    const he = o.language === 'Hebrew';
    let h = `<section class="p-sec"><h3>${esc(o.language)}</h3><p class="p-note">${esc(o.label)}</p>`;
    if (o.text) h += `<p class="${he ? 'he' : 'gr'}" lang="${he ? 'he' : 'grc'}" dir="${o.dir}">${esc(o.text)}</p>`;
    else h += `<p class="p-note">No ${esc(o.language)} text aligned to this verse.</p>`;
    if (o.ketivQere?.length) {
      h += `<p class="p-note">Ketiv/qere: ${o.ketivQere
        .map((k) => `written <span class="he-inline" lang="he" dir="rtl">${esc(k.ketiv)}</span>, read <span class="he-inline" lang="he" dir="rtl">${esc(k.qere)}</span>`)
        .join('; ')}</p>`;
    }
    if (o.refs && o.refs.length && o.refs.join(',') !== v.key) h += `<p class="p-note">Greek verse ${esc(o.refs.join(', '))}</p>`;
    if (o.versificationNote) h += `<p class="p-note">${esc(o.versificationNote)}</p>`;
    if (o.apparatus?.length) {
      h += `<details class="more"><summary>Swete’s apparatus (Alexandrinus and other witnesses)</summary><ul class="p-app">${o.apparatus
        .map((a) => `<li><span class="muted">${esc(a.ref)}</span> <span class="gr" lang="grc">${esc(a.text)}</span></li>`)
        .join('')}</ul></details>`;
    }
    if (o.other) {
      h += `<details class="more"><summary>${esc(o.other.label)}${o.other.status !== 'present' ? ` (${esc(o.other.status)})` : ''}</summary>`;
      if (o.other.text) h += `<p class="gr" lang="grc">${esc(o.other.text)}</p>`;
      if (o.other.note) h += `<p class="p-note">${esc(o.other.note)}</p>`;
      h += `</details>`;
    }
    if (v.baseText) h += `<details class="more"><summary>${esc(v.baseText.label)}</summary><p class="p-field">${esc(v.baseText.text)}</p></details>`;
    return h + '</section>';
  }

  function shortSource(s: string) {
    if (/^NETS|New English Translation of the Septuagint/i.test(s)) return 'NETS';
    if (/NET Bible/i.test(s)) return 'NET Bible notes';
    return s;
  }

  function modelHtml(id: string, r: Review): string {
    const flagged = r.final !== 'ok';
    const meta: string[] = [];
    if (r.track && flagged) meta.push(`${esc(r.track)} track`);
    if (r.issues.length) meta.push(r.issues.map(esc).join(', '));
    if (r.confidence) meta.push(`${esc(r.confidence)} confidence`);
    if (r.verdict !== r.final) meta.push(`initially ${esc(r.verdict)}, changed after cross-check`);
    let h = `<section class="p-sec"><h3>${esc(label(id))} <span class="p-verdict">${verdict(r.final)}</span></h3>`;
    if (meta.length) h += `<p class="p-note">${meta.join(' · ')}</p>`;
    if (r.literal) h += `<p class="p-field"><b>Literally</b> ${inlineMd(r.literal)}</p>`;
    if (r.revision) h += `<div class="p-field"><b>Suggested revision</b>${revisionHtml(r)}</div>`;
    if (r.rationale) h += `<p class="p-field"><b>${flagged ? 'Why' : 'Note'}</b> ${inlineMd(r.rationale)}</p>`;
    if (r.crossCheck?.result) {
      const res = r.crossCheck.result;
      h += `<p class="p-field"><b>Cross-check${r.crossCheck.source ? ` (${esc(shortSource(r.crossCheck.source))})` : ''}</b> ${esc(XREF_LABEL[res] ?? res)}. ${inlineMd(r.crossCheck.note ?? '')}`;
      if (r.crossCheck.url) h += ` <a href="${esc(r.crossCheck.url)}" rel="noopener" target="_blank">Source ↗</a>`;
      h += `</p>`;
    }
    if (r.recension && (r.recension.follows || r.recension.note)) {
      const rc = r.recension;
      h += `<p class="p-field"><b>Greek form</b> WEB-C follows ${esc(rc.follows ?? '?')}${
        rc.gii_differs ? `; GII ${esc(GII_LABEL[rc.gii_differs] ?? rc.gii_differs)}` : ''
      }.${rc.note ? ` ${inlineMd(rc.note)}` : ''}</p>`;
    }
    if (r.globals.length) {
      const gs = r.globals.map((g) => {
        const gi = data.globals.find((x) => x.reviewer === id && x.id === g);
        return gi ? inlineMd(gi.title) : esc(g);
      });
      h += `<p class="p-field"><b>Book-wide issue${gs.length === 1 ? '' : 's'}</b> ${gs.join('; ')}</p>`;
    }
    return h + '</section>';
  }

  function independentHtml(v: Verse): string {
    const r = v.independent;
    if (!r) return '';
    let h = `<section class="p-lead"><h3>Independent adjudicator: Grok 4.7 (xAI)</h3>`;
    h += `<p class="p-field"><b>Verdict</b> ${verdict(r.verdict)}`;
    if (r.track) h += ` <span class="muted">· ${esc(r.track)} track</span>`;
    h += ` <span class="muted">· confidence ${esc(r.confidence)}</span></p>`;
    h += `<p class="p-field">${inlineMd(r.rationale)}</p>`;
    if (r.policySections.length) h += `<p class="p-field"><b>Policy</b> ${esc(r.policySections.join(', '))}</p>`;
    if (r.recommendedText) {
      h += `<p class="p-field"><b>Recommended text</b></p><p class="p-text">${esc(r.recommendedText)}</p>`;
    } else if (r.verdict !== 'ok') {
      h += `<p class="p-note">No replacement text. The English stays as printed until a person decides.</p>`;
    }
    if (r.note) h += `<p class="p-note">${inlineMd(r.note)}</p>`;
    if (r.needsHumanDecision) h += `<p class="p-note">Needs a human decision.</p>`;
    h += `<p class="p-note">Advisory. A human decides every change. This ruling was not written by one of the reviewers.</p>`;
    return h + '</section>';
  }

  function adjudicationHtml(v: Verse): string {
    if (!v.summary.majority && !v.summary.adjudications.length && !v.notes.length) return '';
    let h = `<section class="p-sec"><h3>Reviewer-model judgments (not independent)</h3>`;
    if (v.summary.majority) h += `<p class="p-field"><b>Majority verdict</b> ${verdict(v.summary.majority)}</p>`;
    for (const a of v.summary.adjudications) {
      h += `<p class="p-field"><b>${esc(a.by)}</b> ${verdict(a.verdict)} <span class="muted">(${short(a.comparison)})</span></p>`;
    }
    if (v.notes.length) {
      const multi = new Set(v.notes.map((n) => n.comparison)).size > 1;
      h += v.notes
        .map((n) => `<p class="p-field"><b>${multi ? `${short(n.comparison)} · ` : ''}${esc(n.section)}${n.winner ? ` · ${esc(n.winner)}` : ''}</b> ${inlineMd(n.text)}</p>`)
        .join('');
    }
    if (v.summary.adjudications.length || v.notes.length) {
      h += `<p class="p-note">These notes were written by a model that is also one of the reviewers. They are not an independent adjudication, and they await human review.</p>`;
    }
    return h + '</section>';
  }

  function disputeUrl(v: Verse) {
    const title = `[${v.ref}] `;
    const text = [
      `**Verse:** ${v.ref}`,
      `**WEB-C:** ${v.web.text}`,
      '',
      '**What should change, and why?** (cite the Hebrew/Greek or a scholarly source if you can)',
      '',
      '',
      '**Which reviewer verdict are you responding to?** (optional)',
      ...data.reviewers.filter((r) => v.reviews[r.id]).map((r) => `- ${r.label}: ${v.reviews[r.id].final}`),
    ].join('\n');
    return `${data.repo}/issues/new?labels=${encodeURIComponent('verse-dispute')}&title=${encodeURIComponent(title)}&body=${encodeURIComponent(text)}`;
  }

  function render(v: Verse) {
    const ids = reviewedBy(v, order);
    const idx = data.verses.findIndex((x) => x.key === v.key);
    const prev = data.verses[idx - 1];
    const next = data.verses[idx + 1];
    const lead = leadRevision(v, order, root!.dataset.mode === 'revised' ? revSelect.value : null);
    let h = `<header class="p-head"><h2>${esc(v.ref)}</h2><div class="p-nav">`;
    h += `<button type="button" class="icon-btn" data-go="${prev?.key ?? ''}" ${prev ? '' : 'disabled'} aria-label="Previous verse">‹</button>`;
    h += `<button type="button" class="icon-btn" data-go="${next?.key ?? ''}" ${next ? '' : 'disabled'} aria-label="Next verse">›</button>`;
    h += `<button type="button" class="icon-btn" data-close aria-label="Close verse review">×</button></div></header>`;
    h += `<p class="p-consensus${v.summary.maxFinal === 'significant' ? ' sig' : ''}">${esc(consensusLine(v, order))}</p>`;
    h += `<section class="p-lead"><h3>WEB-C</h3><p class="p-text">${esc(v.web.text)}</p>`;
    if (v.web.footnotes.length) h += `<ul class="p-fn">${v.web.footnotes.map((f) => `<li>${esc(f.text)}</li>`).join('')}</ul>`;
    h += `</section>`;
    h += independentHtml(v);
    if (lead) {
      h += `<section class="p-lead p-suggested"><h3>Suggested revision</h3>${revisionHtml(lead.review)}`;
      h += `<p class="p-note">An AI draft from ${esc(label(lead.id))}, not adopted.${
        lead.others ? ` ${lead.others} other model${lead.others === 1 ? '' : 's'} suggested wording too (see Details).` : ''
      }</p></section>`;
    }
    h += `<details class="p-details"${store.get('details') === 'open' ? ' open' : ''}><summary>Details</summary>`;
    h += originalHtml(v);
    h += ids.map((id) => modelHtml(id, v.reviews[id] as Review)).join('');
    h += adjudicationHtml(v);
    h += `</details>`;
    h += `<p class="p-foot"><a href="${esc(disputeUrl(v))}" rel="noopener" target="_blank">Dispute or comment on this verse ↗</a>${
      data.repoPlaceholder ? ' <span class="muted">(repository link pending)</span>' : ''
    }</p>`;
    body.innerHTML = h;
    body.querySelector<HTMLDetailsElement>('.p-details')?.addEventListener('toggle', (e) => {
      store.set('details', (e.currentTarget as HTMLDetailsElement).open ? 'open' : 'closed');
    });
  }

  function select(key: string, opts: { focusPanel?: boolean; scroll?: boolean; updateHash?: boolean } = {}) {
    const v = byKey.get(key);
    if (!v) return;
    const wasOpen = current !== null;
    current = key;
    root!.querySelectorAll('.text .v.selected').forEach((el) => el.classList.remove('selected'));
    const el = root!.querySelector<HTMLElement>(`.text .v[data-key="${key}"]`);
    el?.classList.add('selected');
    render(v);
    panel.hidden = false;
    panel.scrollTop = 0;
    root!.classList.add('panel-open');
    backdrop.hidden = !mobile();
    if (opts.scroll && el) el.scrollIntoView({ block: 'start', behavior: mobile() ? 'auto' : 'smooth' });
    else if (!wasOpen && el) el.scrollIntoView({ block: 'nearest' });
    if (opts.updateHash !== false) history.replaceState(null, '', `#v${v.verse}`);
    if (opts.focusPanel) panel.focus({ preventScroll: true });
  }

  function close() {
    root!.classList.remove('panel-open');
    panel.hidden = true;
    backdrop.hidden = true;
    root!.querySelectorAll('.text .v.selected').forEach((el) => el.classList.remove('selected'));
    current = null;
    history.replaceState(null, '', location.pathname + location.search);
    lastTrigger?.focus({ preventScroll: true });
  }

  root.querySelector('.text')!.addEventListener('click', (e) => {
    const target = e.target as HTMLElement;
    if (window.getSelection()?.toString()) return; // let people select text
    const v = target.closest<HTMLElement>('.v');
    if (!v) return;
    lastTrigger = v.querySelector<HTMLElement>('.vn');
    // move focus into the review when it was opened from the keyboard or covers the text
    const keyboard = (e as MouseEvent).detail === 0;
    select(v.dataset.key!, { focusPanel: target.classList.contains('vn') && (keyboard || mobile()) });
  });

  panel.addEventListener('click', (e) => {
    const t = (e.target as HTMLElement).closest<HTMLElement>('[data-go],[data-close]');
    if (!t) return;
    if (t.hasAttribute('data-close')) close();
    else if (t.dataset.go) select(t.dataset.go, { scroll: true });
  });
  backdrop.addEventListener('click', close);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && current) close();
    if (!current || (e.target as HTMLElement).closest('input,select,textarea')) return;
    if (e.key === 'j' || e.key === 'k') {
      const i = data.verses.findIndex((x) => x.key === current);
      const n = data.verses[i + (e.key === 'j' ? 1 : -1)];
      if (n) select(n.key, { scroll: true });
    }
  });

  // Deep link: #v5
  const fromHash = () => {
    const m = location.hash.match(/^#v(\d+)$/);
    if (m) select(`${data.chapter}:${m[1]}`, { scroll: true, updateHash: false });
  };
  fromHash();
  window.addEventListener('hashchange', fromHash);
}
