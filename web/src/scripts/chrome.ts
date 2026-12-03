// Site chrome: theme toggle, mobile menu, chart tooltips.

function currentTheme(): 'light' | 'dark' {
  const set = document.documentElement.getAttribute('data-theme');
  if (set === 'light' || set === 'dark') return set;
  return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

function syncThemeIcon() {
  const dark = currentTheme() === 'dark';
  document.querySelectorAll<HTMLElement>('.theme-btn .i-sun').forEach((el) => (el.style.display = dark ? '' : 'none'));
  document.querySelectorAll<HTMLElement>('.theme-btn .i-moon').forEach((el) => (el.style.display = dark ? 'none' : ''));
  document.querySelectorAll<HTMLElement>('.theme-btn').forEach((el) =>
    el.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode'),
  );
}

export function initChrome() {
  syncThemeIcon();
  document.querySelectorAll<HTMLButtonElement>('.theme-btn').forEach((btn) =>
    btn.addEventListener('click', () => {
      const next = currentTheme() === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('ocb-theme', next); } catch { /* storage unavailable */ }
      syncThemeIcon();
    }),
  );
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', syncThemeIcon);

  const menu = document.querySelector<HTMLButtonElement>('.menu-btn');
  const nav = document.getElementById('site-nav');
  menu?.addEventListener('click', () => {
    const open = nav?.classList.toggle('open') ?? false;
    menu.setAttribute('aria-expanded', String(open));
  });

  // Chart tooltips: any element with data-tip shows it on hover/focus.
  const tip = document.querySelector<HTMLElement>('.viz-tip');
  if (!tip) return;
  const show = (el: Element, x: number, y: number) => {
    tip.textContent = el.getAttribute('data-tip') ?? '';
    tip.classList.add('on');
    const w = tip.offsetWidth, h = tip.offsetHeight;
    const left = Math.min(window.innerWidth - w - 8, Math.max(8, x + 12));
    const top = y - h - 12 < 8 ? y + 16 : y - h - 12;
    tip.style.left = `${left}px`;
    tip.style.top = `${top}px`;
  };
  const hide = () => tip.classList.remove('on');
  document.addEventListener('pointermove', (e) => {
    const el = (e.target as Element | null)?.closest?.('[data-tip]');
    if (el) show(el, e.clientX, e.clientY);
    else hide();
  });
  document.addEventListener('focusin', (e) => {
    const el = (e.target as Element | null)?.closest?.('[data-tip]');
    if (el) {
      const r = el.getBoundingClientRect();
      show(el, r.left + r.width / 2, r.top);
    }
  });
  document.addEventListener('focusout', hide);
  document.addEventListener('scroll', hide, { passive: true });
}
