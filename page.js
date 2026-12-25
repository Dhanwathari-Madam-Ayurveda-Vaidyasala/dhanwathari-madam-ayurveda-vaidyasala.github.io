// Small, dependency-free behaviour for all pages.
(() => {
  const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const EASE = 'cubic-bezier(.2,.8,.2,1)';
  const pulse = el => { el.classList.remove('pulse'); void el.offsetWidth; el.classList.add('pulse'); };

  // Phone menu: grows from its button
  const mb = $('#menuB'), menu = $('#menu');
  let menuT;
  const setMenu = open => {
    clearTimeout(menuT);
    mb.setAttribute('aria-expanded', open); mb.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (open) { menu.classList.add('out'); menu.hidden = false; void menu.offsetWidth; menu.classList.remove('out'); }
    else { menu.classList.add('out'); menuT = setTimeout(() => menu.hidden = true, calm.matches ? 0 : 200); }
  };
  const isOpen = () => mb.getAttribute('aria-expanded') === 'true';
  mb.addEventListener('click', () => setMenu(!isOpen()));
  menu.addEventListener('click', e => e.target.closest('a') && setMenu(false));
  addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) { setMenu(false); mb.focus(); } });
  addEventListener('pointerdown', e => { if (isOpen() && !e.target.closest('.menu,.menu-b')) setMenu(false); });

  // Consent: Google Maps loads only after a yes. Nothing else on the site needs consent.
  const KEY = 'dm-maps', box = $('#consent'), map = $('#map'), tog = $('#tog');
  const read = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  const save = v => { try { localStorage.setItem(KEY, v); } catch {} };
  const loadMap = () => {
    if (!map || map.querySelector('iframe')) return;
    const f = document.createElement('iframe');
    f.title = 'Map to Dhanwathari Madam Ayurveda Vaidyasala'; f.loading = 'lazy'; f.referrerPolicy = 'no-referrer'; f.src = map.dataset.src;
    map.append(f); [...map.children].forEach(c => { if (c !== f) c.hidden = true; });
    map.querySelectorAll('p,.btn,.link').forEach(c => c.style.display = 'none');
  };
  if (read() === 'yes') loadMap();
  if (!read()) box.hidden = false;
  box.addEventListener('click', e => {
    const v = e.target.dataset.consent; if (!v) return;
    save(v); if (v === 'yes') loadMap(); if (tog) tog.checked = v === 'yes';
    box.classList.add('out'); setTimeout(() => box.hidden = true, 240);
  });
  if (tog) {
    tog.checked = read() === 'yes';
    tog.addEventListener('change', () => { save(tog.checked ? 'yes' : 'no'); box.hidden = true; $('#togS').textContent = tog.checked ? 'Saved. The map will load.' : 'Saved. The map will not load.'; });
  }
  if (!map) return; // legal pages stop here

  $('#mapB').addEventListener('click', loadMap);

  // Photos: tone, then fade in
  $$('.pic img,.mask img,.lamp img').forEach(i => {
    if (i.complete && i.naturalWidth) return;
    i.classList.add('lazy'); const p = i.parentElement; if (p.className === 'pic') p.classList.add('wait');
    const ok = () => { p.classList.remove('wait'); i.classList.add('in'); };
    i.addEventListener('load', ok, { once: true }); i.addEventListener('error', ok, { once: true });
  });
  // Mask reveal, once
  if (!calm.matches) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.firstElementChild.classList.add('in'); io.unobserve(e.target); } }), { threshold: .2 });
    $$('.mask').forEach(m => { const i = document.createElement('div'); i.className = 'rev'; i.append(...m.childNodes); m.append(i); io.observe(m); });
  }

  // Oil video: plays only in view, never with reduced motion or data saver
  const v = $('#oil'), vb = $('#oilB'); let want = !calm.matches && !navigator.connection?.saveData;
  const shown = () => { vb.setAttribute('aria-pressed', !v.paused); vb.setAttribute('aria-label', v.paused ? 'Play video' : 'Pause video'); };
  vb.hidden = false; v.addEventListener('play', shown); v.addEventListener('pause', shown);
  const go = () => v.play().catch(() => {});
  vb.addEventListener('click', () => { want = v.paused; want ? go() : v.pause(); });
  new IntersectionObserver(([e]) => { if (e.isIntersecting && want) go(); else if (!e.isIntersecting) v.pause(); }).observe(v);

  // Main button leans towards a mouse (never on touch)
  const mg = $('#magnet');
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !calm.matches) {
    mg.addEventListener('pointermove', e => { const r = mg.getBoundingClientRect(); mg.style.transform = `translate(${(e.clientX - r.x - r.width / 2) * .12}px,${(e.clientY - r.y - r.height / 2) * .2}px)`; });
    mg.addEventListener('pointerleave', () => mg.style.transform = '');
  }

  // Visit planner
  const WA = 'https://wa.me/919446443088';
  const form = $('#plan'), boxes = [...form.elements.t], days = [...form.elements.d], adds = $$('.add'), dA = $('#dA');
  const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  const setAdd = (b, on) => { b.setAttribute('aria-pressed', on); };
  function sync() {
    const t = boxes.filter(b => b.checked).map(b => b.value), d = form.elements.d.value;
    let s = 'Hello, I would like to ';
    if (d) s += `ask about a ${d} day package` + (t.length ? ` with ${list(t)}.` : '.');
    else if (t.length) s += `ask about ${list(t)}.`;
    else s += 'book a visit.';
    s += ' Which dates are available?';
    if ($('#text').value !== s) { $('#msg').textContent = s; $('#text').value = s; $('#done').textContent = ''; }
    $('.days').style.setProperty('--n', days.findIndex(x => x.checked));
    adds.forEach(b => setAdd(b, t.includes(b.dataset.add)));
    const on = t.includes(dA.dataset.add); setAdd(dA, on); dA.lastElementChild.textContent = on ? 'Added to my visit' : 'Add to my visit';
  }
  const flip = b => { const x = boxes.find(i => i.value === b.dataset.add); x.checked = !x.checked; sync(); if (x.checked) pulse(b); };
  [...adds, dA].forEach(b => b.addEventListener('click', () => flip(b)));
  form.addEventListener('change', sync);
  const agree = $('#agree'), err = $('#err');
  const showErr = bad => { err.textContent = bad ? 'Please tick the box to agree before sending.' : ''; bad ? agree.setAttribute('aria-invalid', 'true') : agree.removeAttribute('aria-invalid'); };
  agree.addEventListener('change', () => agree.checked && showErr(false));
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!agree.checked) { showErr(true); agree.focus(); return; }
    window.open(WA + '?text=' + encodeURIComponent($('#text').value), '_blank', 'noopener');
    $('#done').textContent = 'WhatsApp is opening. Press Send there to reach us.'; pulse($('#send'));
  });
  sync();

  // Treatment detail: the card photo itself grows into the panel
  const dlg = $('#dlg'), sheet = $('.sheet'), pic = $('.dpic'), txt = $('.dt'), phone = matchMedia('(max-width:820px)');
  let card, busy = false;
  const from = () => { const a = card.querySelector('.pic').getBoundingClientRect(), b = pic.getBoundingClientRect(); return `translate(${a.x - b.x}px,${a.y - b.y}px) scale(${a.width / b.width},${a.height / b.height})`; };
  function grow(back) {
    if (calm.matches) return Promise.resolve();
    const o = { duration: back ? 220 : 320, easing: EASE, direction: back ? 'reverse' : 'normal', fill: 'both' };
    sheet.style.overflow = 'visible'; sheet.style.background = 'none';
    pic.style.transformOrigin = '0 0';
    const a = [pic.animate([{ transform: from() }, { transform: 'none' }], o),
      txt.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'none' }], o),
      $('#dX').animate([{ opacity: 0 }, { opacity: 1 }], o)];
    txt.style.background = 'var(--pale)';
    return Promise.all(a.map(x => x.finished)).then(() => { a.forEach(x => x.cancel()); sheet.style.overflow = sheet.style.background = txt.style.background = ''; });
  }
  async function open(c) {
    if (busy) return; busy = true; card = c;
    const i = c.querySelector('img');
    $('#dI').src = i.currentSrc || i.src; $('#dI').alt = i.alt;
    $('#dT .ml').textContent = c.querySelector('.ml').textContent; $('#dT .en').textContent = c.dataset.t;
    $('#dD').textContent = c.querySelector('.d').textContent; dA.dataset.add = c.dataset.t; sync(); dA.classList.remove('pulse');
    document.documentElement.classList.add('lock'); dlg.showModal(); $('#dX').focus({ preventScroll: true }); sheet.scrollTop = 0;
    const big = new Image(); big.onload = () => { if (card === c) $('#dI').src = big.src; }; big.src = i.getAttribute('src');
    await grow(false); busy = false;
  }
  async function close(slide) {
    if (busy || !dlg.open) return; busy = true; dlg.classList.add('bye');
    if (slide && !calm.matches) await sheet.animate([{ transform: sheet.style.transform || 'none' }, { transform: 'translateY(100%)' }], { duration: 200, easing: 'ease-out' }).finished;
    else await grow(true);
    dlg.close(); dlg.classList.remove('bye'); sheet.style.transform = ''; document.documentElement.classList.remove('lock');
    card.querySelector('.open').focus({ preventScroll: true }); busy = false;
  }
  $$('.card').forEach(c => c.querySelector('.open').addEventListener('click', () => open(c)));
  $('#dX').addEventListener('click', () => close());
  dlg.addEventListener('cancel', e => { e.preventDefault(); close(); });
  dlg.addEventListener('click', e => e.target === dlg && close());
  // Phone sheet: drag the handle down to close, rubber band when pulled up
  const grab = $('.grab'); let y0 = null, dy = 0;
  grab.addEventListener('pointerdown', e => { if (busy || !phone.matches) return; y0 = e.clientY; dy = 0; grab.setPointerCapture(e.pointerId); });
  grab.addEventListener('pointermove', e => { if (y0 === null) return; dy = e.clientY - y0; sheet.style.transform = `translateY(${dy > 0 ? dy : -Math.sqrt(-dy) * 1.5}px)`; });
  const end = () => {
    if (y0 === null) return; y0 = null;
    if (dy > 90) return close(true);
    const t = sheet.style.transform; sheet.style.transform = '';
    if (t && !calm.matches) sheet.animate([{ transform: t }, { transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.3,1.4,.5,1)' });
  };
  grab.addEventListener('pointerup', end); grab.addEventListener('pointercancel', end);

  // New Year greeting shows only until 15 January 2027
  if (new Date() < new Date('2027-01-16')) $('#greet').hidden = false;
})();
