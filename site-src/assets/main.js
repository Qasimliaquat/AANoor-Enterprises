/* AA Noor Enterprises — site behaviour */
{
// ===== Contact form setup =====
// Get a free access key at https://web3forms.com (enter the inbox that should receive
// estimate requests) and paste it here. Leave empty and the form shows a "call us" note.
const WEB3FORMS_KEY = '';

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const icon = n => `<svg class="i" aria-hidden="true"><use href="#i-${n}"/></svg>`;

// header shadow + mobile menu
const header = $('header.site');
const onScroll = () => header && header.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, { passive: true }); onScroll();
const burger = $('.burger');
if (burger) {
  const setOpen = o => { document.body.classList.toggle('open', o); burger.setAttribute('aria-expanded', o); burger.innerHTML = icon(o ? 'x' : 'menu'); };
  burger.addEventListener('click', () => setOpen(!document.body.classList.contains('open')));
  $$('.menu a').forEach(a => a.addEventListener('click', () => setOpen(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setOpen(false); });
  document.addEventListener('click', e => { if (document.body.classList.contains('open') && !e.target.closest('.menu,.burger')) setOpen(false); });
}

// photos: show a slot's photo only when the file exists
$$('img[data-photo]').forEach(img => {
  const ok = () => img.closest('.slide,.photo')?.classList.add('has-img');
  const bad = () => img.remove();
  if (img.complete) { img.naturalWidth ? ok() : bad(); } else { img.addEventListener('load', ok); img.addEventListener('error', bad); }
});

// hero slider
const hero = $('.hero');
if (hero) {
  const track = $('.slides', hero), slides = $$('.slide', hero), dots = $$('.dots button', hero);
  const DUR = 6500; let cur = 0, timer = null, paused = false;
  hero.style.setProperty('--dur', DUR + 'ms');
  const mark = i => {
    cur = i;
    slides.forEach((s, k) => { s.classList.toggle('on', k === i); s.setAttribute('aria-hidden', k !== i); s.inert = k !== i; });
    dots.forEach((d, k) => { d.setAttribute('aria-current', k === i); const sp = d.firstElementChild; if (k === i && sp) { sp.replaceWith(sp.cloneNode()); } });
  };
  const go = i => { i = (i + slides.length) % slides.length; track.scrollTo({ left: track.clientWidth * i, behavior: reduce ? 'auto' : 'smooth' }); mark(i); restart(); };
  const restart = () => { clearTimeout(timer); if (!paused && !reduce) timer = setTimeout(() => go(cur + 1), DUR); };
  dots.forEach((d, k) => d.addEventListener('click', () => go(k)));
  $('.prev', hero)?.addEventListener('click', () => go(cur - 1));
  $('.next', hero)?.addEventListener('click', () => go(cur + 1));
  hero.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(cur - 1); if (e.key === 'ArrowRight') go(cur + 1); });
  const pause = p => { paused = p; hero.classList.toggle('paused', p); p ? clearTimeout(timer) : restart(); };
  hero.addEventListener('mouseenter', () => pause(true));
  hero.addEventListener('mouseleave', () => pause(false));
  hero.addEventListener('focusin', () => pause(true));
  hero.addEventListener('focusout', () => pause(false));
  let st;
  track.addEventListener('scroll', () => { clearTimeout(st); st = setTimeout(() => { const i = Math.round(track.scrollLeft / track.clientWidth); if (i !== cur) { mark(i); restart(); } }, 120); }, { passive: true });
  addEventListener('resize', () => track.scrollTo({ left: track.clientWidth * cur }));
  mark(0); restart();
}

// reveal + counters + rating bars
const seen = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  const el = e.target; seen.unobserve(el);
  if (el.classList.contains('rv')) el.classList.add('in');
  if (el.classList.contains('bars')) el.classList.add('go');
  if (el.dataset.count) {
    const end = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length, t0 = performance.now(), d = reduce ? 0 : 1400;
    const tick = t => { const p = d ? Math.min(1, (t - t0) / d) : 1; el.textContent = (end * (1 - (1 - p) ** 3)).toFixed(dec) + (el.dataset.suffix || ''); if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }
}), { threshold: .15 });
$$('.rv,.bars,[data-count]').forEach(el => seen.observe(el));

// reviews carousel
$$('.carousel').forEach(c => {
  const t = $('.track', c), step = () => ($('.quote', t)?.offsetWidth || 300) + 18;
  $('.cprev', c)?.addEventListener('click', () => t.scrollBy({ left: -step(), behavior: 'smooth' }));
  $('.cnext', c)?.addEventListener('click', () => t.scrollBy({ left: step(), behavior: 'smooth' }));
});

// troubleshooter
const ts = $('#troubleshooter');
if (ts && window.AANOOR_TS) {
  const data = window.AANOOR_TS, apBox = $('.ap', ts), symStep = $('.sym', ts), symBox = $('.symchips', ts), out = $('.out', ts);
  let ap = null;
  apBox.innerHTML = data.map((a, k) => `<button type="button" class="chip" aria-pressed="false" data-k="${k}">${icon(a.icon)}${a.name}</button>`).join('');
  apBox.addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    $$('.chip', apBox).forEach(x => x.setAttribute('aria-pressed', x === b));
    ap = data[b.dataset.k];
    symStep.hidden = false; out.innerHTML = '';
    symBox.innerHTML = ap.sym.map((s, k) => `<button type="button" class="chip" aria-pressed="false" data-k="${k}">${s.q}</button>`).join('');
  });
  symBox.addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b || !ap) return;
    $$('.chip', symBox).forEach(x => x.setAttribute('aria-pressed', x === b));
    const s = ap.sym[b.dataset.k];
    out.innerHTML = `<div class="answer" role="status"><h3>Likely causes</h3><ul>${s.c.map(c => `<li>${icon('wrench')}<span>${c}</span></li>`).join('')}</ul>` +
      `<p class="tip">${icon('sparkles')}<span><b>Safe check first:</b> ${s.t}</span></p>` +
      `<a class="btn solid" href="${ts.dataset.form}" data-prefill="${ap.name}: ${s.q}">${icon('calendar-check')}Book this repair</a></div>`;
  });
  out.addEventListener('click', e => {
    const a = e.target.closest('[data-prefill]'); if (!a) return;
    try { sessionStorage.setItem('aanoor-prefill', a.dataset.prefill); } catch (_) {}
    const f = $('form.est'); if (f) { e.preventDefault(); prefill(f, a.dataset.prefill); f.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }); }
  });
}
function prefill(f, text) {
  const ta = $('textarea[name=message]', f); if (ta && !ta.value) ta.value = text + '. ';
  const name = text.split(':')[0];
  $$('input[name=appliance]', f).forEach(r => { if (r.value === name) r.checked = true; });
}

// ZIP checker
const zipForm = $('#zipcheck');
if (zipForm && window.AANOOR_ZIPS) {
  const res = $('.zipres', zipForm);
  zipForm.addEventListener('submit', e => {
    e.preventDefault();
    const z = $('input', zipForm).value.trim().slice(0, 5);
    if (!/^\d{5}$/.test(z)) { res.className = 'zipres no'; res.textContent = 'Please enter a 5-digit ZIP code.'; return; }
    const hit = window.AANOOR_ZIPS[z];
    res.className = 'zipres ' + (hit ? 'ok' : 'no');
    res.innerHTML = '';
    if (hit) { const a = document.createElement('a'); a.href = hit[1]; a.textContent = hit[0]; res.append(`Yes, we cover ${z} (`, a, '). Book a visit below or call us.'); }
    else res.textContent = `${z} isn't on our usual list, but call (571) 466-8622 and we'll let you know if we can reach you.`;
  });
}

// estimate form
$$('form.est').forEach(f => {
  try { const p = sessionStorage.getItem('aanoor-prefill'); if (p) { prefill(f, p); sessionStorage.removeItem('aanoor-prefill'); } } catch (_) {}
  const msg = $('.fmsg', f), btn = $('button[type=submit]', f);
  f.addEventListener('submit', async e => {
    e.preventDefault();
    const need = [['name', 'your name'], ['phone', 'a phone number']].filter(([n]) => !f.elements[n].value.trim());
    if (need.length) { msg.className = 'fmsg bad'; msg.textContent = 'Please add ' + need.map(x => x[1]).join(' and ') + '.'; f.elements[need[0][0]].focus(); return; }
    if (f.elements.botcheck && f.elements.botcheck.checked) return;
    if (!WEB3FORMS_KEY) { msg.className = 'fmsg bad'; msg.textContent = 'Online requests are not switched on yet. Please call (571) 466-8622.'; return; }
    const data = Object.fromEntries(new FormData(f));
    data.access_key = WEB3FORMS_KEY;
    data.subject = `New estimate request: ${data.appliance || 'appliance'} — ${data.name}`;
    data.from_name = 'AA Noor website';
    btn.disabled = true; const label = btn.innerHTML; btn.textContent = 'Sending…';
    try {
      const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || j.success === false) throw new Error(j.message || 'send failed');
      f.reset(); msg.className = 'fmsg ok'; msg.textContent = 'Thanks! Your request was sent. We\u2019ll call you back during business hours.';
    } catch (err) {
      msg.className = 'fmsg bad'; msg.textContent = 'Sorry, that didn\u2019t go through. Please call (571) 466-8622.';
    } finally { btn.disabled = false; btn.innerHTML = label; }
  });
});

$$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
}
