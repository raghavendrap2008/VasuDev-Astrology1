// Craft motions: magnetic buttons, velocity tilt, skeleton handoff, gliding indicators, button-to-progress,
// origin-aware menus and an expanding place search. Each one runs only where this page has the element it needs.
// Mouse-only effects stay off on touch screens; with "reduce motion" switched on, things change state without moving.
const CFG = {
  magnetic: '.btn--primary, .btn--wa-solid',
  tilt: '.pr-card, a.tile',
  skeleton: 'img[loading="lazy"]',
  glide: [
    { group: '.banner__dots', item: '.banner__dot', attr: '[aria-current="true"]', cls: 'cr-glide--dot' },
    { group: '.nav__links', item: '.nav__item > .nav__link', hover: true, cls: 'cr-glide--line', minWidth: 1024 },
  ],
  progress: 'form.form',
  doneText: { booking: 'Opening WhatsApp' },
  menus: '.nav__links > .nav__item',
  search: [{ mount: '.svc-menu--loc', items: 'a', group: '.svc-col', label: 'Find your city or state',
    none: 'No match. Master Sai reads for any place by phone or WhatsApp.' }],
};

const doc = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches || doc.dataset.motion === 'off';
const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $$ = (s, r = document) => (s ? [...r.querySelectorAll(s)] : []);
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

// the stylesheet sits beside this file, so no page needs another <link>
const css = document.createElement('link');
css.rel = 'stylesheet'; css.href = new URL('craft.css?v=2', import.meta.url).href;
document.head.append(css);

/* 1. Magnetic button: leans up to a few pixels toward the pointer and springs back when it leaves */
function spring(el, prop, fmt) {
  let x = 0, y = 0, vx = 0, vy = 0, tx = 0, ty = 0, raf = 0;
  const step = () => {
    vx = (vx + (tx - x) * 0.2) * 0.72; vy = (vy + (ty - y) * 0.2) * 0.72; x += vx; y += vy;
    el.style.setProperty(prop, fmt(x, y));
    if (Math.abs(tx - x) + Math.abs(ty - y) + Math.abs(vx) + Math.abs(vy) > 0.02) raf = requestAnimationFrame(step);
    else { raf = 0; if (!tx && !ty) el.style.removeProperty(prop); }
  };
  return (nx, ny) => { tx = nx; ty = ny; if (!raf) raf = requestAnimationFrame(step); };
}
if (fine && !reduce) for (const el of $$(CFG.magnetic)) {
  const to = spring(el, 'translate', (x, y) => `${x.toFixed(2)}px ${y.toFixed(2)}px`);
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    to(((e.clientX - r.left) / r.width - 0.5) * 12, ((e.clientY - r.top) / r.height - 0.5) * 8);
  });
  el.addEventListener('pointerleave', () => to(0, 0));
}

/* 2. Velocity tilt: a card leans with the speed the pointer crosses it, a few degrees at most, then settles */
if (fine && !reduce) for (const el of $$(CFG.tilt)) {
  let lx = 0, lt = 0, a = 0, target = 0, raf = 0;
  const step = () => {
    target *= 0.86; a += (target - a) * 0.18;
    el.style.rotate = `${a.toFixed(3)}deg`;
    if (Math.abs(a) > 0.01 || Math.abs(target) > 0.01) raf = requestAnimationFrame(step);
    else { raf = 0; el.style.removeProperty('rotate'); }
  };
  el.addEventListener('pointerenter', e => { lx = e.clientX; lt = e.timeStamp; });
  el.addEventListener('pointermove', e => {
    const dt = Math.max(8, e.timeStamp - lt), v = (e.clientX - lx) / dt; lx = e.clientX; lt = e.timeStamp;
    target = clamp(target * 0.5 + v * 2.4, -3, 3);
    if (!raf) raf = requestAnimationFrame(step);
  });
}

/* 3. Skeleton handoff: a soft shimmer holds the photo's place, then dissolves into it once it has loaded */
for (const img of $$(CFG.skeleton)) {
  if (img.complete && img.naturalWidth) continue;
  const frame = img.parentElement?.closest(':not(picture)'); if (!frame) continue;
  if (getComputedStyle(frame).position === 'static') frame.style.position = 'relative';
  const sk = document.createElement('span'); sk.className = 'cr-sk'; sk.setAttribute('aria-hidden', 'true');
  frame.append(sk);
  const done = () => { sk.classList.add('is-out'); setTimeout(() => sk.remove(), 700); };
  img.addEventListener('load', done, { once: true }); img.addEventListener('error', done, { once: true });
}

/* 4. Glide: one indicator travels between items, stretching across the gap on the way (a pill, or a line) */
function glide(group, items, { attr, hover, cls }) {
  const pill = document.createElement('span'); pill.className = 'cr-glide ' + (cls || ''); pill.setAttribute('aria-hidden', 'true');
  group.classList.add('cr-glided'); group.append(pill);
  let cur = null, t;
  // measured from the pill's own positioned ancestor, so the group never needs position: relative
  const box = el => { const g = (pill.offsetParent || group).getBoundingClientRect(), r = el.getBoundingClientRect(); return [r.left - g.left + group.scrollLeft, r.width, r.top - g.top, r.height]; };
  const place = (el, now) => {
    if (!el) { pill.classList.remove('is-on'); cur = null; return; }
    const [x, w, y, h] = box(el);
    pill.style.setProperty('--y', y + 'px'); pill.style.setProperty('--h', h + 'px');
    if (cur && cur !== el && !reduce && !now) {
      const [cx, cw] = box(cur), l = Math.min(cx, x), r = Math.max(cx + cw, x + w);
      pill.style.setProperty('--x', l + 'px'); pill.style.setProperty('--w', (r - l) + 'px');
      clearTimeout(t); t = setTimeout(() => { pill.style.setProperty('--x', x + 'px'); pill.style.setProperty('--w', w + 'px'); }, 130);
    } else { pill.style.setProperty('--x', x + 'px'); pill.style.setProperty('--w', w + 'px'); }
    if (!pill.classList.contains('is-on')) { pill.classList.add('is-on', 'no-move'); requestAnimationFrame(() => requestAnimationFrame(() => pill.classList.remove('no-move'))); }
    cur = el;
  };
  const active = () => items.find(i => i.matches(attr || '[aria-current="page"]'));
  if (hover) {
    items.forEach(i => { i.addEventListener('pointerenter', () => place(i)); i.addEventListener('focus', () => place(i)); });
    group.addEventListener('pointerleave', () => place(active()));
    group.addEventListener('focusout', e => { if (!group.contains(e.relatedTarget)) place(active()); });
    place(active(), true);
  } else {
    new MutationObserver(() => place(active())).observe(group, { subtree: true, attributes: true, attributeFilter: [attr.match(/\[([\w-]+)/)[1]] });
    place(active(), true);
  }
  addEventListener('resize', () => cur && place(cur, true));
}
for (const g of CFG.glide || []) for (const group of $$(g.group)) {
  if (g.minWidth && innerWidth < g.minWidth) continue;
  const items = $$(g.item, group); if (items.length > 1) glide(group, items, g);
}

/* 5. Button to progress: once the form is valid, the button fills like a bar, then shows a tick */
const tick = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
for (const form of $$(CFG.progress)) {
  const btn = form.querySelector('[type="submit"]'); if (!btn) continue;
  btn.classList.add('cr-prog');
  const fill = document.createElement('span'); fill.className = 'cr-prog__fill'; fill.setAttribute('aria-hidden', 'true');
  const ok = document.createElement('span'); ok.className = 'cr-prog__ok'; ok.setAttribute('aria-hidden', 'true');
  ok.innerHTML = tick; ok.append(document.createElement('span'));
  btn.append(fill, ok);
  let reset;
  const finish = text => {
    btn.style.setProperty('--cr-c', getComputedStyle(btn).color);
    ok.lastChild.textContent = text; btn.classList.remove('is-wait'); btn.classList.add('is-fill');
    clearTimeout(reset);
    setTimeout(() => btn.classList.add('is-done'), reduce ? 0 : 520);
    reset = setTimeout(() => btn.classList.remove('is-fill', 'is-done'), 2800);
  };
  const doneText = (CFG.doneText || {})[form.id] || 'Sent';
  // a form sent by fetch: the bar creeps while the answer is awaited, then fills (sent) or empties (failed)
  new MutationObserver(() => {
    if (btn.getAttribute('aria-busy') === 'true') { btn.style.setProperty('--cr-c', getComputedStyle(btn).color); btn.classList.add('is-wait'); return; }
    const sent = form.querySelector('[data-sent]');
    if (sent && !sent.hidden) finish(doneText); else btn.classList.remove('is-wait');
  }).observe(btn, { attributes: true, attributeFilter: ['aria-busy'] });
  // a form handed to WhatsApp or another app: the bar fills at once
  form.addEventListener('submit', () => setTimeout(() => {
    if (form.querySelector('[aria-invalid="true"]') || btn.getAttribute('aria-busy') === 'true' || form.dataset.endpoint) return;
    finish(doneText);
  }));
}

/* 6. Origin-aware menus: each panel opens out from the word that was pointed at */
for (const item of $$(CFG.menus)) {
  const menu = item.querySelector('.nav__menu'), link = item.querySelector(':scope > .nav__link');
  if (!menu || !link) continue;
  const aim = () => {
    const m = menu.getBoundingClientRect(), l = link.getBoundingClientRect();
    menu.style.setProperty('--cr-ox', Math.round(l.left + l.width / 2 - m.left) + 'px');
  };
  item.addEventListener('pointerenter', aim); item.addEventListener('focusin', aim); aim();
}

/* 7. Search expand: a round search button opens into a field that narrows a long list of places as you type */
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
for (const s of CFG.search || []) {
  if (s.when && !document.querySelector(s.when)) continue;
  for (const mount of $$(s.mount)) {
    const scope = s.scope ? mount.closest(s.scope) || document.querySelector(s.scope) : mount;
    const items = $$(s.items, scope); if (items.length < 8) continue;
    const id = 'cr-s' + Math.random().toString(36).slice(2, 7);
    const box = document.createElement('div'); box.className = 'cr-search';
    box.innerHTML = `<div class="cr-search__field"><button type="button" class="cr-search__btn" aria-expanded="false" aria-controls="${id}" aria-label="${s.label}">
      <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12.6 12.6 17 17" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
      <input id="${id}" class="cr-search__in" type="search" placeholder="${s.label}" aria-label="${s.label}" autocomplete="off" tabindex="-1"></div>
      <p class="cr-search__none" role="status"></p>`;
    s.after ? mount.after(box) : mount.prepend(box);
    const btn = box.querySelector('button'), input = box.querySelector('input'), none = box.querySelector('p');
    const units = items.map(a => ({ a, unit: (s.unit && a.closest(s.unit)) || a, text: norm(a.textContent) }));
    const groups = [...new Set(units.map(u => s.group && u.a.closest(s.group)).filter(Boolean))];
    const filter = () => {
      const q = norm(input.value); let shown = 0;
      for (const u of units) { const hit = !q || u.text.includes(q); u.unit.hidden = !hit; u.unit.classList.toggle('cr-hit', !!q && hit); shown += hit; }
      for (const g of groups) g.hidden = !!q && !units.some(u => !u.unit.hidden && g.contains(u.unit));
      none.textContent = !q ? '' : shown ? `${shown} ${shown === 1 ? 'place' : 'places'}` : s.none;
      none.classList.toggle('is-empty', !!q && !shown);
    };
    const open = on => {
      box.classList.toggle('is-open', on); btn.setAttribute('aria-expanded', on); input.tabIndex = on ? 0 : -1;
      if (on) input.focus({ preventScroll: true }); // at once, inside the tap: iPhone only opens the keyboard then
      else { input.value = ''; filter(); }
    };
    btn.addEventListener('click', e => { e.stopPropagation(); open(!box.classList.contains('is-open')); if (!box.classList.contains('is-open')) btn.focus(); });
    input.addEventListener('input', filter);
    input.addEventListener('keydown', e => {
      if (e.key === 'Escape') { e.stopPropagation(); open(false); btn.focus(); }
      if (e.key === 'Enter') { const first = units.find(u => !u.unit.hidden && input.value.trim()); if (first) { e.preventDefault(); location.href = first.a.href; } }
    });
  }
}

/* WhatsApp straight to the chat: no "Continue to chat" page in between.
   Android opens the app (the usual link if WhatsApp is not installed), iPhone follows the wa.me link,
   which iOS hands to the app, and a computer opens the chat in WhatsApp Web with the message typed in. */
const ua = navigator.userAgent;
const isAndroid = /Android/i.test(ua), isIOS = /iPhone|iPad|iPod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
const waTarget = href => {
  let u; try { u = new URL(href, location.href); } catch { return null; }
  if (!/^(wa\.me|api\.whatsapp\.com|(www\.)?whatsapp\.com)$/.test(u.hostname)) return null;
  const phone = (u.hostname === 'wa.me' ? u.pathname.slice(1) : u.searchParams.get('phone') || '').replace(/\D/g, '');
  if (!phone) return null;
  const text = u.searchParams.get('text') || '';
  const q = 'phone=' + phone + (text ? '&text=' + encodeURIComponent(text) : '');
  if (isAndroid) return { href: `intent://send?${q}#Intent;scheme=whatsapp;package=com.whatsapp;S.browser_fallback_url=${encodeURIComponent(u.href)};end`, here: true };
  if (isIOS) return { href: u.href, here: true };
  return { href: 'https://web.whatsapp.com/send?' + q, here: false };
};
window.openWhatsApp = href => {
  const t = waTarget(href) || { href, here: false };
  if (t.here) location.href = t.href; else window.open(t.href, '_blank', 'noopener');
};
document.addEventListener('click', e => {
  const a = e.target.closest?.('a[href]');
  if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  const t = waTarget(a.href); if (!t) return;
  if (isIOS && !a.target) return; // a plain tap on a wa.me link already opens the app on iPhone
  e.preventDefault();
  if (t.here) location.href = t.href; else window.open(t.href, '_blank', 'noopener');
});
