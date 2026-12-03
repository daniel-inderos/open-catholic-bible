// Client-side reader: verse selection, the review side panel, and the
// original / suggested-revision toggle. All data comes from the JSON the page
// embeds at build time; nothing is fetched.
import { escapeHtml as esc, inlineMd } from '../lib/format.ts';
import type { GlobalIssue, Reviewer, Verse, VerseReview } from '../lib/types.ts';

type RevParts = { text: string; notes: string[]; partial: boolean; full: string | null };
type Review = VerseReview & { revisionParts?: RevParts };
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
  const panel = root.querySelector<HTMLElement>('.panel')!;
  const body = panel.querySelector<HTMLElement>('.panel-body')!;
  const empty = panel.querySelector<HTMLElement>('.panel-empty')!;
  const backdrop = root.querySelector<HTMLElement>('.panel-backdrop')!;
  const mobile = () => window.matchMedia('(max-width: 860px)').matches;
  let current: string | null = null;
  let lastTrigger: HTMLElement | null = null;

  // ---------- mode / layout toggles
  const revPick = root.querySelector<HTMLElement>('.rev-pick')!;
  const revSelect = root.querySelector<HTMLSelectElement>('select[data-reviewer]')!;
  const banner = root.querySelector<HTMLElement>('.rev-banner')!;

  function setRadio(group: string, value: string) {
    root!.querySelectorAll<HTMLButtonElement>(`[data-${group}]`).forEach((b) => {
      if (b.tagName !== 'BUTTON') return;
      b.setAttribute('aria-checked', String(b.dataset[group] === value));
    });
  }

  function applyMode(mode: string) {
    root!.dataset.mode = mode;
    setRadio('mode', mode);
    revPick.hidden = mode !== 'revised';
    banner.hidden = mode !== 'revised';
    const rid = revSelect.value;
    let shown = 0;
    let partial = 0;
    root!.querySelectorAll<HTMLElement>('.text .v').forEach((el) => {
      const v = byKey.get(el.dataset.key!)!;
      const vt = el.querySelector<HTMLElement>('.vt')!;
      const r = v.reviews[rid] as Review | undefined;
      const parts = r?.revisionParts;
      el.classList.remove('revised', 'partial-rev');
      vt.removeAttribute('title');
      vt.textContent = v.web.text;
      if (mode !== 'revised' || !parts) return;
      if (parts.full) {
        vt.textContent = parts.full;
        el.classList.add('revised');
        shown++;
      } else {
        el.classList.add('partial-rev');
        vt.title = `Partial suggestion (could not be placed in the verse): ${parts.text}`;
        partial++;
      }
    });
    const label = revById.get(rid)?.label ?? rid;
    const countEl = banner.querySelector('[data-rev-count]');
    if (countEl) {
      countEl.textContent = `${shown} verse${shown === 1 ? '' : 's'} in this chapter show ${label}’s suggestion${
        partial ? `; ${partial} more ha${partial === 1 ? 's' : 've'} a partial suggestion (dotted underline) shown in the panel` : ''
      }.`;
    }
    store.set('mode', mode);
  }

  root.querySelectorAll<HTMLButtonElement>('button[data-mode]').forEach((b) =>
    b.addEventListener('click', () => applyMode(b.dataset.mode!)),
  );
  revSelect.addEventListener('change', () => {
    store.set('rev-reviewer', revSelect.value);
    applyMode('revised');
  });
  root.querySelectorAll<HTMLButtonElement>('button[data-layout]').forEach((b) =>
    b.addEventListener('click', () => {
      root.dataset.layout = b.dataset.layout!;
      setRadio('layout', b.dataset.layout!);
      store.set('layout', b.dataset.layout!);
    }),
  );
  // arrow-key support for the radio groups
  root.querySelectorAll<HTMLElement>('[role="radiogroup"]').forEach((g) =>
    g.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const btns = [...g.querySelectorAll<HTMLButtonElement>('button:not(:disabled)')];
      const i = btns.indexOf(document.activeElement as HTMLButtonElement);
      if (i < 0) return;
      const n = btns[(i + (e.key === 'ArrowRight' ? 1 : btns.length - 1)) % btns.length];
      n.focus();
      n.click();
      e.preventDefault();
    }),
  );

  const savedRev = store.get('rev-reviewer');
  if (savedRev && revById.has(savedRev)) revSelect.value = savedRev;
  const savedLayout = store.get('layout');
  if (savedLayout === 'verses' || savedLayout === 'prose') {
    root.dataset.layout = savedLayout;
    setRadio('layout', savedLayout);
  }
  const hasRev = data.verses.some((v) => v.summary.hasRevision);
  applyMode(store.get('mode') === 'revised' && hasRev ? 'revised' : 'original');

  // ---------- panel rendering
  const chip = (id: string) => {
    const r = revById.get(id);
    return `<span class="chip slot-${r?.slot ?? 9}">${esc(r?.label ?? id)}</span>`;
  };
  const pill = (v: string) => `<span class="pill v-${esc(v)}">${esc(v)}</span>`;

  function consensus(v: Verse): string {
    const ids = data.reviewers.map((r) => r.id).filter((id) => v.reviews[id]);
    const n = ids.length;
    const finals = ids.map((id) => v.reviews[id].final);
    if (!n) return 'No review yet.';
    if (v.summary.flaggedBy === 0) return n === 1 ? 'The reviewer found no change needed.' : `All ${n} reviewers: no change needed.`;
    if (v.summary.unanimous) return `${n === 2 ? 'Both' : `All ${n}`} reviewers flagged this verse as <strong>${esc(finals[0])}</strong>.`;
    if (v.summary.flaggedBy === n) return `${n === 2 ? 'Both' : `All ${n}`} reviewers flagged this verse, but disagree on severity.`;
    return `<strong>Split:</strong> ${v.summary.flaggedBy} of ${n} reviewers flagged this verse.`;
  }

  function originalHtml(v: Verse): string {
    const o = v.original;
    let h = `<section class="p-sec"><h4>${esc(o.language)} <span class="p-sub">${esc(o.label)}</span></h4>`;
    if (o.text) h += `<p class="${o.language === 'Hebrew' ? 'he' : 'gr'}" lang="${o.language === 'Hebrew' ? 'he' : 'grc'}" dir="${o.dir}">${esc(o.text)}</p>`;
    else h += `<p class="muted">No ${esc(o.language)} text aligned to this verse.</p>`;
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
      h += `<details class="more"><summary>${esc(o.other.label)}${o.other.status !== 'present' ? ` — ${esc(o.other.status)}` : ''}</summary>`;
      if (o.other.text) h += `<p class="gr" lang="grc">${esc(o.other.text)}</p>`;
      if (o.other.note) h += `<p class="p-note">${esc(o.other.note)}</p>`;
      h += `</details>`;
    }
    return h + '</section>';
  }

  function reviewHtml(id: string, r: Review): string {
    const flagged = r.final !== 'ok';
    let h = `<article class="p-rev slot-${revById.get(id)?.slot ?? 9} ${flagged ? 'flagged' : ''}"><header>${chip(id)}${pill(r.final)}`;
    if (r.verdict !== r.final) h += `<span class="p-was">initially ${esc(r.verdict)}, changed after cross-check</span>`;
    if (r.confidence) h += `<span class="p-conf">${esc(r.confidence)} confidence</span>`;
    h += `</header>`;
    if (r.issues.length) h += `<div class="p-tags">${r.issues.map((i) => `<span class="tag">${esc(i)}</span>`).join('')}</div>`;
    if (r.literal) h += `<p class="p-field"><span class="p-k">Literally</span>${inlineMd(r.literal)}</p>`;
    if (r.revision) {
      const p = r.revisionParts;
      h += `<div class="p-revision"><span class="p-k">Suggested revision <em>· AI draft, not adopted</em></span><p>${inlineMd(p?.text ?? r.revision)}</p>`;
      if (p?.notes.length) h += `<ul class="p-fn">${p.notes.map((n) => `<li>${inlineMd(n)}</li>`).join('')}</ul>`;
      if (p?.partial) h += `<p class="p-note">${p.full ? 'Partial suggestion; spliced into the verse in “with suggested revisions” mode.' : 'Partial suggestion; it could not be placed automatically, so the reading view leaves this verse unchanged.'}</p>`;
      h += `</div>`;
    }
    if (r.rationale) h += `<p class="p-field ${flagged ? '' : 'p-quiet'}"><span class="p-k">${flagged ? 'Why' : 'Note'}</span>${inlineMd(r.rationale)}</p>`;
    if (r.crossCheck?.result) {
      const res = r.crossCheck.result;
      h += `<div class="p-xref xr-${esc(res)}"><span class="p-k">Cross-check${r.crossCheck.source ? ` · ${esc(shortSource(r.crossCheck.source))}` : ''}</span>`;
      h += `<p><strong>${esc(XREF_LABEL[res] ?? res)}.</strong> ${inlineMd(r.crossCheck.note ?? '')}`;
      if (r.crossCheck.url) h += ` <a href="${esc(r.crossCheck.url)}" rel="noopener" target="_blank">Source ↗</a>`;
      h += `</p></div>`;
    }
    if (r.recension && (r.recension.follows || r.recension.note)) {
      const rc = r.recension;
      h += `<p class="p-field p-quiet"><span class="p-k">Greek form</span>WEB-C follows <strong>${esc(rc.follows ?? '?')}</strong>${
        rc.gii_differs ? `; GII ${esc(GII_LABEL[rc.gii_differs] ?? rc.gii_differs)}` : ''
      }.${rc.note ? ` ${inlineMd(rc.note)}` : ''}</p>`;
    }
    if (r.globals.length) {
      const gs = r.globals.map((g) => {
        const gi = data.globals.find((x) => x.reviewer === id && x.id === g);
        return `<li><span class="muted">${esc(g)}</span> ${gi ? inlineMd(gi.title) : ''}</li>`;
      });
      h += `<div class="p-field p-quiet"><span class="p-k">Book-wide issues</span><ul class="p-globals">${gs.join('')}</ul></div>`;
    }
    return h + '</article>';
  }

  function shortSource(s: string) {
    if (/^NETS|New English Translation of the Septuagint/i.test(s)) return 'NETS';
    if (/NET Bible/i.test(s)) return 'NET Bible notes';
    return s;
  }

  function agreementHtml(v: Verse): string {
    const ids = data.reviewers.map((r) => r.id).filter((id) => v.reviews[id]);
    if (ids.length < 2) return '';
    let h = `<section class="p-sec"><h4>Agreement</h4><table class="p-agree"><thead><tr><th></th>${ids.map((id) => `<th>${chip(id)}</th>`).join('')}</tr></thead><tbody>`;
    h += `<tr><th>Verdict</th>${ids.map((id) => `<td>${pill(v.reviews[id].final)}</td>`).join('')}</tr>`;
    h += `<tr><th>Issues</th>${ids.map((id) => `<td>${v.reviews[id].issues.map(esc).join(', ') || '—'}</td>`).join('')}</tr>`;
    h += `<tr><th>Cross-check</th>${ids.map((id) => `<td>${esc(XREF_LABEL[v.reviews[id].crossCheck?.result ?? ''] ?? '—')}</td>`).join('')}</tr>`;
    if (ids.some((id) => v.reviews[id].recension?.follows)) {
      h += `<tr><th>Follows</th>${ids.map((id) => `<td>${esc(v.reviews[id].recension?.follows ?? '—')}</td>`).join('')}</tr>`;
    }
    h += `</tbody></table>`;
    if (v.summary.majority) h += `<p class="p-adj">Majority verdict: ${pill(v.summary.majority)}</p>`;
    for (const a of v.summary.adjudications) {
      h += `<p class="p-adj">Adjudicated by ${esc(a.by)} <span class="muted">(${esc(a.comparison.replace(/:.*$/, ''))})</span>: ${pill(a.verdict)}</p>`;
    }
    if (v.notes.length) {
      const multi = new Set(v.notes.map((n) => n.comparison)).size > 1;
      h += v.notes
        .map((n) => `<div class="p-cnote"><span class="p-k">${multi ? `${esc(n.comparison.replace(/:.*$/, ''))} · ` : ''}${esc(n.section)}${n.winner ? ` · ${esc(n.winner)}` : ''}</span><p>${inlineMd(n.text)}</p></div>`)
        .join('');
      h += `<p class="p-note">Comparison notes and adjudications are written by a model after all blind reviews were committed. That model is also one of the reviewers, so they are not independent, and they too await human review.</p>`;
    }
    return h + '</section>';
  }

  function disputeUrl(v: Verse) {
    const title = `[${v.ref}] `;
    const body = [
      `**Verse:** ${v.ref}`,
      `**WEB-C:** ${v.web.text}`,
      '',
      '**What should change, and why?** (cite the Hebrew/Greek or a scholarly source if you can)',
      '',
      '',
      '**Which reviewer verdict are you responding to?** (optional)',
      ...data.reviewers.filter((r) => v.reviews[r.id]).map((r) => `- ${r.label}: ${v.reviews[r.id].final}`),
    ].join('\n');
    return `${data.repo}/issues/new?labels=${encodeURIComponent('verse-dispute')}&title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`;
  }

  function render(v: Verse) {
    const ids = data.reviewers.map((r) => r.id).filter((id) => v.reviews[id]);
    const idx = data.verses.findIndex((x) => x.key === v.key);
    const prev = data.verses[idx - 1];
    const next = data.verses[idx + 1];
    let h = `<header class="p-head"><div><span class="eyebrow">Verse review</span><h2>${esc(v.ref)}</h2></div><div class="p-nav">`;
    h += `<button type="button" class="icon-btn" data-go="${prev?.key ?? ''}" ${prev ? '' : 'disabled'} aria-label="Previous verse">‹</button>`;
    h += `<button type="button" class="icon-btn" data-go="${next?.key ?? ''}" ${next ? '' : 'disabled'} aria-label="Next verse">›</button>`;
    h += `<button type="button" class="icon-btn" data-close aria-label="Close verse review">×</button></div></header>`;
    h += `<p class="p-consensus sev-${v.summary.maxFinal}">${consensus(v)}</p>`;
    h += `<section class="p-sec"><h4>WEB-C</h4><p class="p-web">${esc(v.web.text)}</p>`;
    if (v.web.footnotes.length) h += `<ul class="p-fn">${v.web.footnotes.map((f) => `<li>${esc(f.text)}</li>`).join('')}</ul>`;
    if (v.baseText) h += `<details class="more"><summary>${esc(v.baseText.label)}</summary><p class="p-web p-base">${esc(v.baseText.text)}</p></details>`;
    h += `</section>`;
    h += originalHtml(v);
    h += `<section class="p-sec"><h4>Reviewers <span class="p-sub">each worked blind</span></h4>${ids.map((id) => reviewHtml(id, v.reviews[id] as Review)).join('')}</section>`;
    h += agreementHtml(v);
    h += `<footer class="p-foot"><a href="${esc(disputeUrl(v))}" rel="noopener" target="_blank">Dispute or comment on this verse ↗</a>${
      data.repoPlaceholder ? '<span class="todo">TODO: repo URL</span>' : ''
    }</footer>`;
    body.innerHTML = h;
    body.hidden = false;
    empty.hidden = true;
  }

  function select(key: string, opts: { focusPanel?: boolean; scroll?: boolean; updateHash?: boolean } = {}) {
    const v = byKey.get(key);
    if (!v) return;
    current = key;
    root!.querySelectorAll('.text .v.selected').forEach((el) => el.classList.remove('selected'));
    const el = root!.querySelector<HTMLElement>(`.text .v[data-key="${key}"]`);
    el?.classList.add('selected');
    render(v);
    panel.scrollTop = 0;
    if (mobile()) {
      root!.classList.add('panel-open');
      backdrop.hidden = false;
    }
    if (opts.scroll && el) el.scrollIntoView({ block: 'start', behavior: mobile() ? 'auto' : 'smooth' });
    if (opts.updateHash !== false) history.replaceState(null, '', `#v${v.verse}`);
    if (opts.focusPanel) panel.focus({ preventScroll: true });
  }

  function close() {
    root!.classList.remove('panel-open');
    backdrop.hidden = true;
    root!.querySelectorAll('.text .v.selected').forEach((el) => el.classList.remove('selected'));
    current = null;
    body.hidden = true;
    empty.hidden = false;
    history.replaceState(null, '', location.pathname + location.search);
    lastTrigger?.focus();
  }

  root.querySelector('.text')!.addEventListener('click', (e) => {
    const target = e.target as HTMLElement;
    if (window.getSelection()?.toString()) return; // let people select text
    const v = target.closest<HTMLElement>('.v');
    if (!v) return;
    lastTrigger = v.querySelector<HTMLElement>('.vn');
    select(v.dataset.key!, { focusPanel: target.classList.contains('vn') && mobile() });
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
