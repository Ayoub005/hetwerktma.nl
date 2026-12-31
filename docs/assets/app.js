(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const D = JSON.parse($('#data').textContent), root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
  if (/kleur=rood/.test(location.search)) $$('a[href]').forEach(a => { const h = a.getAttribute('href'); if (/^\.\./.test(h)) { const [u, k] = h.split('#'); a.setAttribute('href', u + '?kleur=rood' + (k ? '#' + k : '')); } });

  /* ---- menu ---- */
  const burger = $('.burger'), mob = $('.mob');
  const menu = on => { burger.setAttribute('aria-expanded', on); mob.classList.toggle('on', on); mob.inert = !on; document.body.style.overflow = on ? 'hidden' : ''; };
  burger.onclick = () => menu(!mob.classList.contains('on'));
  addEventListener('keydown', e => { if (e.key === 'Escape') { if (mob.classList.contains('on')) { menu(false); burger.focus(); } $$('.dd[open]').forEach(d => d.open = false); } });
  addEventListener('click', e => $$('.dd[open]').forEach(d => d.contains(e.target) || (d.open = false)));

  /* ---- the living landscape: camera, time of day, truck ---- */
  const scenes = $$('.scene').map(el => {
    const long = el.classList.contains('long') && !calm;
    if (long) root.classList.add('live');
    return { el, long, p: null, stage: $('.stage', el), land: $('.land', el), mids: $$('.mid', el), far: $('.far', el), trucks: $$('.truck', el), wheels: $$('.wheel', el), sky: ['dawn', 'day', 'dusk', 'night'].map(k => $('.s-' + k, el)), sun: $('.sun', el), moon: $('.moon', el), tint: $('.tint', el), lights: $$('.lights', el), body: $('.truck:not(.lights)', el), panels: $$('.panel', el), dial: $$('.dial li', el), hint: $('.hint', el), d: el.dataset, now: -1 };
  });
  /* the times under the landscape: a click drives there */
  scenes.forEach(s => { if (!s.long) return; const go = n => scrollTo({ top: s.top + (s.el.offsetHeight - s.H) * n / 4, behavior: calm ? 'instant' : 'smooth' }); $$('.dial button', s.el).forEach((b, n) => b.onclick = () => go(n)); if (s.hint) s.hint.onclick = () => go(1); });
  const phone = matchMedia('(max-aspect-ratio:1/1) and (max-width:1000px)');
  const CAM = [760, 1800, 3230, 4700, 6170], hold = .3;
  function size() { scenes.forEach(s => { s.W = s.stage.clientWidth; s.H = s.stage.clientHeight; s.LH = s.land.clientHeight; s.k = s.LH / 900; }); $$('.road').forEach(r => r.style.setProperty('--w', r.clientWidth + 'px')); }
  function draw(s) {
    if (s.long && phone.matches) return;
    const y = scrollY - s.top, seg = s.long ? clamp(y / (s.el.offsetHeight - s.H)) : clamp(y / s.H);
    if (s.p === null) s.p = seg;
    s.p += (seg - s.p) * (calm ? 1 : .11); if (Math.abs(seg - s.p) < .00004) s.p = seg;
    let cam, t, at = 0;
    if (s.long) {
      const q = s.p * 4, i = Math.min(3, Math.floor(q)), f = ease(clamp((q - i - hold / 2) / (1 - hold)));
      cam = mix(CAM[i], CAM[i + 1], f); t = (i + f) / 4; at = Math.round(q);
      if (at !== s.now) {
        s.now = at;
        s.panels.forEach((e, n) => { e.classList.toggle('on', n === at); e.classList.toggle('out', n < at); e.inert = n !== at; });
        s.dial.forEach((e, n) => { e.classList.toggle('on', n === at); const b = $('button', e); if (b) n === at ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); }); s.hint.classList.toggle('off', at > 0);
      }
    } else { cam = mix(+s.d.from, +s.d.to, s.p); t = mix(+s.d.t0, +s.d.t1, s.p); if (s.el.classList.contains('long')) { cam = 760; t = 0; } }
    let roll = s.p, inn = 0; if (!s.long && phone.matches) { cam = +s.d.from; t = +s.d.t0; roll = 0; const n = performance.now(); s.t0 = s.t0 || n; const e = calm ? 1 : 1 - (1 - clamp((n - s.t0) / 2600)) ** 3; inn = (e - 1) * s.W * 1.1; s.go = e < 1; }
    const wide = s.W > s.H, rtl = wide && root.dir === 'rtl', side = v => rtl ? 1 - v : v, focus = wide ? side(s.long ? .68 : .74) : .5, view = s.W / s.k, x = cam - focus * view;
    s.mids.forEach(m => m.style.transform = `translate3d(${-(x + 600) * s.k}px,0,0)`);
    s.far.style.transform = `translate3d(${-(x * .3 + 600 + 200) * s.k}px,0,0)`;
    const tx = (wide ? side(s.long && s.H < 520 ? .74 : .4) : .5) * s.W - 215 * s.k + (s.long ? 0 : roll * s.W * .25 + inn);
    s.trucks.forEach(m => m.style.transform = `translate3d(${tx}px,0,0)`);
    const turn = (cam + (s.long ? 0 : roll * 900 + inn / (s.k || 1))) / 20 * 57.3; s.wheels.forEach(w => w.setAttribute('transform', `rotate(${turn % 360})`));
    /* sky: 0 dawn, .25 early morning, .5 day, .75 dusk, 1 night */
    const day = ease(clamp((t - .2) / .22)), dusk = ease(clamp((t - .56) / .17)), night = ease(clamp((t - .8) / .17));
    const lay = (e, o, under = 0) => { o = Math.round(o * 200) / 200; const v = o > 0 && under < 1; if (e.o !== o) e.style.opacity = e.o = o; if (e.v !== v) { e.v = v; e.style.visibility = v ? '' : 'hidden'; } };
    lay(s.sky[0], 1, day); lay(s.sky[1], day, dusk); lay(s.sky[2], dusk, night); lay(s.sky[3], night);
    const a = clamp((t + .02) / .84), sx = side(wide && !s.long ? .88 : mix(.52, .97, a)) * s.W, sy = s.H * (wide ? .74 - Math.sin(a * Math.PI) * .6 : .62 - Math.sin(a * Math.PI) * .2);
    s.sun.style.transform = `translate3d(${sx - 60}px,${sy}px,0)`; lay(s.sun, 1 - night);
    s.moon.style.transform = `translate3d(${s.W * (wide ? side(.86) - (rtl ? .05 : 0) : .8)}px,${mix(s.H * .6, s.H * (wide ? .13 : .39), night)}px,0)`; lay(s.moon, night);
    const dark = Math.max((1 - ease(clamp(t / .4))) * .36, dusk * .26, night * .56);
    lay(s.tint, dark); s.lights.forEach(l => lay(l, clamp((dark - .12) * 4.5))); const br = Math.round((1 - dark * .85) * 12) / 12; if (br !== s.br) { s.br = br; s.body.style.filter = br < 1 ? `brightness(${br})` : ''; }
  }

  /* drawings outside the screen are paused */
  if ('IntersectionObserver' in window) { const zz = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('zz', !e.isIntersecting)), { rootMargin: '120px' }); $$(':is(.land,.ground,.road,.tk) :is(.spin,.swing,.dig,.cradle,.fork,.beam,.blink,.bob,.fk,.dg,.bm),.mq,.hello span').forEach(e => zz.observe(e)); }

  /* ---- phone: truck seen from above, driving down the road ---- */
  const map = $('.map'), tk = $('.tk');
  const cx = y => 195 - 88 * Math.cos(Math.PI * (y - 1050) / 880), deg = 180 / Math.PI;
  function ride() {
    if (!map || !phone.matches) return;
    const m = map.getBoundingClientRect(); if (m.bottom < -200 || m.top > innerHeight) return;
    const s = m.height / 4060, y = ($('.hold').getBoundingClientRect().top - m.top) / s, x = cx(y), q = (a, b) => clamp((y - a) / (b - a));
    tk.style.transform = `translate3d(${m.width / 2 + (x - 195) * s}px,0,0)`;
    const slope = Math.atan((cx(y + 6) - cx(y - 6)) / 12), rear = Math.atan2(cx(y - 38) - cx(y - 160), 122);
    $('#cab').setAttribute('transform', `rotate(${-slope * deg})`);
    $('#trl').setAttribute('transform', `translate(${cx(y - 30) - x} 0) rotate(${-rear * deg} 0 -32)`);
    $('#hlb').style.opacity = Math.max(1 - q(300, 800), q(2300, 2700));
    if (calm) return;
    $('#jib').setAttribute('transform', `rotate(${mix(-105, 25, q(1500, 2450))})`);
    $('#boat').setAttribute('transform', `translate(0 ${mix(3120, 2380, q(2300, 3300))})`);
    const w = q(2700, 3130); $('#clean').setAttribute('height', w * 96); $('#bot').setAttribute('transform', `translate(0 ${3020 + w * 96})`);
  }

  /* ---- scroll-linked pieces ---- */
  $$('.say').forEach(p => p.innerHTML = p.textContent.split(' ').map(w => `<i>${w}</i>`).join(' '));
  const roads = $$('.route'), says = $$('.say');
  function linked() {
    const vh = innerHeight;
    roads.forEach(r => { const b = $('ol', r).getBoundingClientRect(), p = clamp((vh * .86 - b.top) / (b.height + vh * .38)); $('.road', r).style.setProperty('--p', p); $$('.wheel', r).forEach(w => w.setAttribute('transform', `rotate(${p * 2600})`)); $$('li', r).forEach((l, i) => l.classList.toggle('on', p > i * .235 + .05)); });
    says.forEach(s => { const b = s.getBoundingClientRect(), p = clamp((vh * .82 - b.top) / (b.height + vh * .22)), w = s.children; for (let i = 0; i < w.length; i++) w[i].classList.toggle('on', calm || i / w.length < p); });
  }
  let last = -1, idle = 0;
  const top = $('.top'), wa = $('.wa');
  function frame() {
    const y = scrollY; let busy = y !== last;
    scenes.forEach(s => { if (y < s.top + s.el.offsetHeight + 100) { const o = s.p; draw(s); if (o !== s.p || s.go) busy = true; } });
    if (y !== last) { ride(); linked(); wa.classList.toggle('off', (phone.matches && map ? y < map.offsetTop + map.offsetHeight - innerHeight * .4 : scenes.some(s => s.long && y < s.el.offsetHeight - s.H * .5))); last = y; }
    idle = busy ? 0 : idle + 1;
    if (idle < 30) requestAnimationFrame(frame); else running = false;
  }
  let running = false; const wake = () => { if (!running) { running = true; idle = 0; requestAnimationFrame(frame); } };
  function setup() { size(); scenes.forEach(s => s.top = s.el.getBoundingClientRect().top + scrollY); last = -1; wake(); }
  setup(); addEventListener('scroll', wake, { passive: true }); addEventListener('resize', setup); addEventListener('load', setup);

  /* ---- phone: on the opening film one swipe is exactly one step. The film is one screen high, so it never stops halfway ---- */
  const TOUCH = matchMedia('(hover:none) and (pointer:coarse)').matches && !calm;
  window.HWsteps = (el, count, show) => {
    if (!TOUCH || !el) return null; root.classList.add('step');
    const next = el.nextElementSibling, high = () => el.offsetHeight, jump = y => scrollTo({ top: y, behavior: 'instant' });
    let i = 0, below = scrollY >= high() - 3, glide = 0, x0 = 0, y0 = 0, t0 = 0, dx = 0, dy = 0, mode = 'free', late = false, down = false, lastY = scrollY, up = false, timer = 0, h0 = high();
    const set = n => { i = clamp(n, 0, count - 1); show(i); };
    /* the only thing that moves the page between the film and the section below; it can be turned round halfway */
    const to = b => {
      below = b; clearTimeout(timer); cancelAnimationFrame(glide); const from = scrollY, end = b ? high() : 0, d = end - from; if (Math.abs(d) < 1) { glide = 0; jump(end); return; }
      const ms = 260 + 340 * Math.min(1, Math.abs(d) / high()); let s = 0;
      const f = t => { s = s || t; const k = clamp((t - s) / ms); jump(k < 1 ? from + d * (1 - (1 - k) ** 3) : end); glide = k < 1 ? requestAnimationFrame(f) : 0; }; glide = requestAnimationFrame(f);
    };
    const swipe = d => { if (d > 0) { if (below) return; i === count - 1 || scrollY > 3 ? to(true) : set(i + 1); } else if (below || scrollY > 3) to(false); else set(i - 1); };
    const start = film => e => {
      if (e.touches.length > 1) { mode = 'free'; return; } const t = e.touches[0]; x0 = t.clientX; y0 = t.clientY; t0 = e.timeStamp; dx = dy = 0; late = !!glide;
      mode = film || glide ? 'mine' : Math.abs(scrollY - high()) < 5 ? 'edge' : 'free';
    };
    const move = e => {
      if (mode === 'free') return; if (e.touches.length > 1) { mode = 'free'; return; } const t = e.touches[0]; dx = t.clientX - x0; dy = t.clientY - y0;
      /* first section, resting at its top: pulling down goes back to the film, everything else is normal scrolling */
      if (mode === 'edge') { if (Math.abs(dx) < 4 && Math.abs(dy) < 4) return; if (dy > 0 && dy > Math.abs(dx)) mode = 'mine'; else { mode = 'free'; return; } }
      if (Math.abs(dx) + Math.abs(dy) > 6 && e.cancelable) e.preventDefault();
      if (mode === 'mine' && Math.abs(dy) > 22 && Math.abs(dy) > Math.abs(dx) * .8) { mode = 'done'; swipe(-dy); }
    };
    const end = e => { const c = e.changedTouches && e.changedTouches[0]; if (c && mode === 'mine') { dx = c.clientX - x0; dy = c.clientY - y0; } if (mode === 'mine' && e.type === 'touchend' && Math.abs(dy) > 12 && Math.abs(dy) > Math.abs(dx) && e.timeStamp - t0 < 500) { if (e.cancelable) e.preventDefault(); swipe(-dy); } mode = 'free'; };
    /* a finger that lands while the page still glides stops nothing and presses nothing */
    addEventListener('click', e => { if (late && e.isTrusted) { e.preventDefault(); e.stopPropagation(); } late = false; }, true);
    [el, next].forEach(n => { if (!n) return; n.addEventListener('touchstart', start(n === el), { passive: true }); n.addEventListener('touchmove', move, { passive: false }); n.addEventListener('touchend', end); n.addEventListener('touchcancel', end); });
    /* coming back up from further down the page: always land on the film or on the section, never between */
    const settle = () => { const y = scrollY, h = high(); if (down || glide) return; if (y >= h - 3) { below = true; return; } if (y <= 0) { below = false; return; } to(up ? y > h * .9 : y > h * .1); }, later = () => { clearTimeout(timer); timer = setTimeout(settle, 110); };
    addEventListener('touchstart', () => { down = true; clearTimeout(timer); }, { passive: true }); ['touchend', 'touchcancel'].forEach(k => addEventListener(k, e => { down = e.touches.length > 0; later(); }, { passive: true }));
    addEventListener('scroll', () => { if (scrollY !== lastY) up = scrollY < lastY; lastY = scrollY; if (!glide) later(); }, { passive: true });
    /* turning the phone keeps the same place */
    addEventListener('resize', () => { const h = high(); if (h === h0) return; const at = Math.abs(scrollY - h0) < 5 || glide; h0 = h; if (!below) { cancelAnimationFrame(glide); glide = 0; jump(0); } else if (at) { cancelAnimationFrame(glide); glide = 0; jump(h); } });
    if (next && next.id) $$(`a[href="#${next.id}"]`).forEach(a => a.addEventListener('click', e => { e.preventDefault(); to(true); }));
    return { set: n => { set(n); if (scrollY > 3) to(false); } };
  };

  /* ---- phone, drawn version: one swipe drives the truck to exactly the next sign ---- */
  const road = $('.ride');
  if (TOUCH && road) {
    root.classList.add('ridestep'); const next = road.nextElementSibling, signs = $$('.sign', road), jump = y => scrollTo({ top: y, behavior: 'instant' });
    const live = () => phone.matches && road.offsetHeight > 0, topY = e => Math.round(e.getBoundingClientRect().top + scrollY), stops = () => [0, ...signs.map(e => topY(e) - Math.round(innerHeight * .13)), topY(next)];
    let goal = null, glide = 0, x0 = 0, y0 = 0, t0 = 0, dx = 0, dy = 0, mode = 'free', down = false, up = false, lastY = scrollY, timer = 0;
    const halt = () => { cancelAnimationFrame(glide); glide = 0; };
    const to = y => { halt(); clearTimeout(timer); goal = y; const from = scrollY, d = y - from; if (Math.abs(d) < 1) return jump(y); const ms = clamp(380 + Math.abs(d) * .62, 420, 1150); let s = 0; const f = t => { s = s || t; const k = clamp((t - s) / ms); jump(k < 1 ? from + d * (k < .5 ? 2 * k * k : 1 - 2 * (1 - k) * (1 - k)) : y); glide = k < 1 ? requestAnimationFrame(f) : 0; }; glide = requestAnimationFrame(f); };
    const near = (l, y) => l.reduce((a, v, n) => Math.abs(v - y) < Math.abs(l[a] - y) ? n : a, 0);
    const swipe = d => { const l = stops(), y = scrollY, at = glide ? near(l, goal) : -1; let n; if (at >= 0) n = at + (d > 0 ? 1 : -1); else if (d > 0) n = l.findIndex(v => v > y + 4); else { n = l.length - 1; while (n > 0 && l[n] >= y - 4) n--; } if (n < 0) n = d > 0 ? l.length - 1 : 0; to(l[Math.min(n, l.length - 1)]); };
    const start = film => e => { mode = 'free'; if (e.touches.length > 1 || !live()) return; const t = e.touches[0]; x0 = t.clientX; y0 = t.clientY; t0 = e.timeStamp; dx = dy = 0; mode = film || glide ? 'mine' : Math.abs(scrollY - topY(next)) < 5 ? 'edge' : 'free'; };
    const move = e => { if (mode === 'free') return; if (e.touches.length > 1) { mode = 'free'; return; } const t = e.touches[0]; dx = t.clientX - x0; dy = t.clientY - y0; if (mode === 'edge') { if (Math.abs(dx) < 4 && Math.abs(dy) < 4) return; if (dy > 0 && dy > Math.abs(dx)) mode = 'mine'; else { mode = 'free'; return; } } if (Math.abs(dx) + Math.abs(dy) > 6 && e.cancelable) e.preventDefault(); if (mode === 'mine' && Math.abs(dy) > 22 && Math.abs(dy) > Math.abs(dx) * .8) { mode = 'done'; swipe(-dy); } };
    const end = e => { const c = e.changedTouches && e.changedTouches[0]; if (c && mode === 'mine') { dx = c.clientX - x0; dy = c.clientY - y0; } if (mode === 'mine' && e.type === 'touchend' && Math.abs(dy) > 12 && Math.abs(dy) > Math.abs(dx) && e.timeStamp - t0 < 500) { if (e.cancelable) e.preventDefault(); swipe(-dy); } mode = 'free'; };
    [road, next].forEach(n => { n.addEventListener('touchstart', start(n === road), { passive: true }); n.addEventListener('touchmove', move, { passive: false }); n.addEventListener('touchend', end); n.addEventListener('touchcancel', end); });
    /* arriving any other way (from below, back button): finish at the nearest sign in that direction */
    const settle = () => { if (down || glide || !live() || document.body.style.overflow === 'hidden') return; const l = stops(), y = scrollY, e = l[l.length - 1]; if (y >= e - 3 || l.some(v => Math.abs(v - y) < 3)) return; to(up ? l.filter(v => v <= y).pop() ?? 0 : l.find(v => v >= y)); }, later = () => { clearTimeout(timer); timer = setTimeout(settle, 120); };
    addEventListener('touchstart', () => { down = true; clearTimeout(timer); }, { passive: true }); ['touchend', 'touchcancel'].forEach(k => addEventListener(k, e => { down = e.touches.length > 0; later(); }, { passive: true }));
    addEventListener('scroll', () => { if (scrollY !== lastY) up = scrollY < lastY; lastY = scrollY; if (!glide) later(); }, { passive: true }); addEventListener('resize', () => { if (!glide) later(); });
    if (next.id) $$(`a[href="#${next.id}"]`).forEach(a => a.addEventListener('click', e => { if (!live()) return; e.preventDefault(); to(topY(next)); }));
  }

  /* ---- reveal and counters ---- */
  if (!calm && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.classList.add('in'); }), { rootMargin: '0px 0px -8% 0px' });
    $$('main section:not(.drive) :is(.big,.serv li,.lines li,.way li,.climb li,.pic,.vs>div,.deck,form>*),main .serv li').forEach(el => { el.classList.add('rv'); el.style.transitionDelay = (el.matches('li,.pic,form>*') ? [...el.parentNode.children].indexOf(el) % 4 * .07 : 0) + 's'; io.observe(el); });
    $$('.seal').forEach(e => io.observe(e));
    const co = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; co.unobserve(e.target); const n = +e.target.dataset.n, t0 = performance.now(), from = n > 1000 ? n - 60 : 0; (function f(t) { const q = clamp((t - t0) / 1500); e.target.textContent = Math.round(mix(from, n, 1 - (1 - q) ** 4)); if (q < 1) requestAnimationFrame(f); })(t0); }));
    $$('[data-n]').forEach(e => co.observe(e));
  } else $$('.seal').forEach(e => e.classList.add('in'));

  /* the last section has its own WhatsApp button, so the bubble steps aside */
  const jobs = $('.sw .deck') || $('.deck'); if (jobs && 'IntersectionObserver' in window) new IntersectionObserver(e => root.classList.toggle('atdeck', e[0].isIntersecting), { threshold: .35 }).observe(jobs);
  if ('IntersectionObserver' in window) { const lists = new Set(), lo = new IntersectionObserver(es => { es.forEach(e => lists[e.isIntersecting ? 'add' : 'delete'](e.target)); root.classList.toggle('atlist', lists.size > 0); }, { rootMargin: '-82% 0px 0px 0px' }); $$('.jobs ul').forEach(l => lo.observe(l)); }
  const fin = $('.end-cta .row'); if (fin && 'IntersectionObserver' in window) new IntersectionObserver(e => root.classList.toggle('atend', e[0].isIntersecting)).observe(fin);

  /* ---- match dialog + confetti ---- */
  const dlg = $('.match');
  function openMatch(name, party) { $('.mj', dlg).textContent = name; $('[name=job]', dlg).value = name; $('.ok', dlg).textContent = ''; dlg.showModal();  }
  $$('[data-close]').forEach(b => b.onclick = () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  $$('[data-job]').forEach(b => b.onclick = () => openMatch(b.dataset.job, true));

  /* ---- swipe deck ---- */
  const deck = $('.deck');
  if (deck) {
    let list = D.jobs, i = 0, hist = [];
    const art = k => $(`template[data-s=${k}]`).content.cloneNode(true);
    const make = j => { const c = document.createElement('article'); c.className = 'card'; c.innerHTML = `<b class="stamp y">${D.yes}</b><b class="stamp n">${D.no}</b><div class="im sk-${j.s}"></div><div class="tx"><small>${j.c}</small><h3>${j.n}</h3><p>${j.d}</p><div class="f"><span>${j.p}</span><span>${D.contract}</span><span>${D.hours}</span></div></div>`; if (j.i) $('.im', c).innerHTML = `<img src="${j.i[0]}" alt="" draggable="false" style="object-position:${j.i[1]}">`; else $('.im', c).append(art(j.s)); return c; };
    const cards = () => $$('.card:not(.gone)', deck);
    function fill() { $$('.card', deck).forEach(c => c.remove()); for (let k = Math.min(i + 2, list.length - 1); k >= i; k--) deck.append(make(list[k])); arm(); }
    function arm() { const cs = cards(), top = cs[cs.length - 1]; cs.forEach(c => { c.setAttribute('aria-hidden', c !== top); c.onpointerdown = null; }); if (top) top.onpointerdown = grab; }
    function go(dir, vy = 0) {
      const cs = cards(), c = cs[cs.length - 1]; if (!c) return;
      const j = list[i]; hist.push(i); i++; c.classList.add('gone'); c.classList.remove('drag');
      $(dir > 0 ? '.y' : '.n', c).style.opacity = 1;
      c.getBoundingClientRect(); c.style.transform = `translate(${dir * 720}px,${vy}px) rotate(${dir * 28}deg)`; c.style.opacity = 0; setTimeout(() => c.remove(), 450);
      if (i + 2 < list.length) deck.insertBefore(make(list[i + 2]), $('.card', deck)); arm();
      if (dir > 0) setTimeout(() => openMatch(j.n, true), 330);
    }
    function grab(e) {
      if (e.button) return; const c = e.currentTarget, x0 = e.clientX, y0 = e.clientY; let dx = 0, dy = 0, t0 = e.timeStamp;
      c.classList.add('drag'); c.setPointerCapture(e.pointerId);
      c.onpointermove = m => { dx = m.clientX - x0; dy = m.clientY - y0; c.style.transform = `translate(${dx}px,${dy * .4}px) rotate(${dx * .06}deg)`; $('.y', c).style.opacity = clamp(dx / 90); $('.n', c).style.opacity = clamp(-dx / 90); };
      const up = u => { c.onpointermove = c.onpointerup = c.onpointercancel = null; const fast = Math.abs(dx) / (u.timeStamp - t0 + 1) > .55 && Math.abs(dx) > 30; if (u.type === 'pointerup' && (Math.abs(dx) > 105 || fast)) go(Math.sign(dx), dy); else { c.classList.remove('drag'); c.style.transform = ''; $$('.stamp', c).forEach(s => s.style.opacity = 0); } };
      c.onpointerup = c.onpointercancel = up;
    }
    $('.act.yes').onclick = () => go(1); $('.act.no').onclick = () => go(-1);
    $('.act.back').onclick = () => { if (hist.length) { i = hist.pop(); fill(); const c = cards().pop(); c.animate([{ transform: 'translate(-500px,0) rotate(-20deg)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: calm ? 0 : 450, easing: 'cubic-bezier(.2,.8,.2,1)' }); } };
    $('[data-again]').onclick = () => { i = 0; hist = []; fill(); };
    $$('.chips button').forEach(b => b.onclick = () => { $$('.chips button').forEach(o => o.setAttribute('aria-pressed', o === b)); list = b.dataset.f ? D.jobs.filter(j => j.s === b.dataset.f) : D.jobs; i = 0; hist = []; fill(); });
    fill();
    /* a small nudge the first time the deck is seen */
    if (!calm) new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); const c = cards().pop(); setTimeout(() => c && c.isConnected && c.animate([{ transform: 'none' }, { transform: 'translateX(70px) rotate(5deg)' }, { transform: 'translateX(-50px) rotate(-4deg)' }, { transform: 'none' }], { duration: 1500, easing: 'ease-in-out' }), 800); } }, { threshold: .6 }).observe(deck);
  }

  /* ---- our own lists and calendar instead of the ones of the browser (without script the normal ones stay) ---- */
  const lang = root.lang, loc = { nl: 'nl-NL', en: 'en-GB', pt: 'pt-PT', ar: 'ar-u-nu-latn' }[lang] || 'nl-NL', SAY = { nl: ['Vorige maand', 'Volgende maand', 'Wissen', 'Kies een datum'], en: ['Previous month', 'Next month', 'Clear', 'Choose a date'], pt: ['Mês anterior', 'Mês seguinte', 'Limpar', 'Escolha uma data'], ar: ['الشهر السابق', 'الشهر التالي', 'مسح', 'اختر تاريخًا'] }[lang] || [];
  let shut = null, uid = 0;
  const popup = (btn, cls) => {
    if (shut) shut(); const host = btn.closest('label'), pop = document.createElement('div'), dark = getComputedStyle(btn).colorScheme === 'dark'; pop.className = 'pop ' + cls + (dark ? ' dk' : ''); (btn.closest('dialog') || document.body).append(pop); host.classList.add('open'); btn.setAttribute('aria-expanded', 'true');
    const place = () => { const r = btn.getBoundingClientRect(), dlg = btn.closest('dialog'), o = dlg ? dlg.getBoundingClientRect() : { left: -scrollX, top: -scrollY }, w = cls === 'cal' ? Math.min(Math.max(r.width, 300), 352, innerWidth - 24) : r.width, under = innerHeight - r.bottom - 14, over = r.top - ($('.top') ? $('.top').getBoundingClientRect().bottom : 0) - 14; pop.style.width = w + 'px'; pop.style.maxHeight = ''; const h = pop.scrollHeight + 4, up = h > under && over > under; if (cls !== 'cal') pop.style.maxHeight = Math.max(170, up ? over : under) + 'px'; const hh = Math.min(h, pop.offsetHeight); pop.classList.toggle('up', up); pop.style.left = clamp(root.dir === 'rtl' ? r.right - w : r.left, 12, innerWidth - w - 12) - o.left + 'px'; pop.style.top = (up ? r.top - hh - 8 : r.bottom + 8) - o.top + 'px'; };
    const out = e => { if (!pop.contains(e.target) && !host.contains(e.target)) shut(); }, away = () => shut();
    shut = back => { shut = null; pop.remove(); host.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.removeAttribute('aria-activedescendant'); removeEventListener('pointerdown', out, true); removeEventListener('resize', away); if (back === true) btn.focus({ preventScroll: true }); };
    addEventListener('pointerdown', out, true); addEventListener('resize', away); return { pop, place };
  };
  const dress = (x, role) => {
    const host = x.closest('label'), btn = document.createElement('button'), name = $('span', host); btn.type = 'button'; btn.className = 'pick'; btn.id = 'pk' + ++uid; name.id = name.id || 'pn' + uid; btn.innerHTML = `<b id="pv${uid}"></b>`; btn.setAttribute('aria-labelledby', `${name.id} pv${uid}`); btn.setAttribute('aria-haspopup', role); btn.setAttribute('aria-expanded', 'false'); if (x.required) btn.setAttribute('aria-required', 'true');
    x.before(btn); x.classList.add('nat'); x.tabIndex = -1; x.setAttribute('aria-hidden', 'true'); x.focus = o => btn.focus(o);
    const proto = Object.getPrototypeOf(x), d = Object.getOwnPropertyDescriptor(proto, 'value');
    const show = () => { const t = x.type === 'date' ? (x.value ? new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(x.value + 'T12:00')) : '') : (x.selectedOptions[0] ? x.selectedOptions[0].textContent : ''); $('b', btn).textContent = t; host.classList.toggle('has', !!t); };
    Object.defineProperty(x, 'value', { configurable: true, get() { return d.get.call(x); }, set(v) { d.set.call(x, v); show(); } });
    const set = v => { x.value = v; x.dispatchEvent(new Event('input', { bubbles: true })); x.dispatchEvent(new Event('change', { bubbles: true })); }; show(); return { btn, set, host };
  };
  $$('select').forEach(x => {
    const { btn, set } = dress(x, 'listbox'); let ul = null, at = 0, typed = '', tt = 0; btn.setAttribute('role', 'combobox'); const opts = [...x.options].filter(o => !o.hidden);
    const mark = n => { at = clamp(n, 0, opts.length - 1); [...ul.children].forEach((l, i) => l.classList.toggle('at', i === at)); const l = ul.children[at]; btn.setAttribute('aria-activedescendant', l.id); if (l.offsetTop < ul.scrollTop) ul.scrollTop = l.offsetTop - 6; else if (l.offsetTop + l.offsetHeight > ul.scrollTop + ul.clientHeight) ul.scrollTop = l.offsetTop + l.offsetHeight - ul.clientHeight + 6; };
    const choose = n => { shut(true); set(opts[n].value); };
    const open = () => { const p = popup(btn, 'list'); ul = p.pop; ul.id = btn.id + 'l'; ul.setAttribute('role', 'listbox'); ul.setAttribute('aria-labelledby', btn.getAttribute('aria-labelledby').split(' ')[0]); btn.setAttribute('aria-controls', ul.id); const sel = opts.findIndex(o => o.selected);
      opts.forEach((o, i) => { const l = document.createElement('div'); l.id = `${ul.id}${i}`; l.setAttribute('role', 'option'); l.setAttribute('aria-selected', i === sel); l.textContent = o.textContent; l.onpointermove = () => at !== i && mark(i); l.onclick = () => choose(i); ul.append(l); }); p.place(); mark(sel < 0 ? 0 : sel); };
    const on = () => btn.getAttribute('aria-expanded') === 'true';
    btn.onclick = e => { e.preventDefault(); on() ? shut() : open(); }; btn.onblur = () => setTimeout(() => { if (on() && document.activeElement !== btn) shut(); }, 120);
    btn.onkeydown = e => { const k = e.key; if (!on()) { if (['ArrowDown', 'ArrowUp', 'Enter', ' '].includes(k)) { e.preventDefault(); open(); } else if (k.length === 1 && /\S/.test(k)) open(); else return; if (k.length !== 1 || k === ' ') return; }
      if (k === 'ArrowDown') mark(at + 1); else if (k === 'ArrowUp') mark(at - 1); else if (k === 'Home') mark(0); else if (k === 'End') mark(opts.length - 1); else if (k === 'Enter' || k === ' ') choose(at); else if (k === 'Escape') shut(true); else if (k === 'Tab') { choose(at); return; } else if (k.length === 1) { clearTimeout(tt); tt = setTimeout(() => typed = '', 700); typed += k.toLowerCase(); const n = opts.findIndex(o => o.textContent.toLowerCase().startsWith(typed)); if (n >= 0) mark(n); } else return; e.preventDefault(); e.stopPropagation(); };
  });
  $$('input[type=date]').forEach(x => {
    const { btn, set, host } = dress(x, 'dialog'); host.classList.remove('up'); const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`, day = (y, m, d) => new Date(y, m, d, 12), today = day(...(t => [t.getFullYear(), t.getMonth(), t.getDate()])(new Date())), arrow = r => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${r ? 'M9 5l7 7-7 7' : 'M15 5l-7 7 7 7'}"/></svg>`;
    const open = () => {
      const p = popup(btn, 'cal'), pop = p.pop; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', SAY[3]); let cur = x.value ? new Date(x.value + 'T12:00') : today;
      const draw = focus => { const y = cur.getFullYear(), m = cur.getMonth(), first = day(y, m, 1), lead = (first.getDay() + 6) % 7, n = day(y, m + 1, 0).getDate(), rtl = root.dir === 'rtl', past = day(y, m, 0) < today;
        pop.innerHTML = `<div class="ch"><button type="button" class="nv" aria-label="${SAY[0]}" ${past ? 'disabled' : ''}>${arrow(rtl)}</button><b aria-live="polite">${new Intl.DateTimeFormat(loc, { month: 'long', year: 'numeric' }).format(first)}</b><button type="button" class="nv" aria-label="${SAY[1]}">${arrow(!rtl)}</button></div><div class="cg">${[0, 1, 2, 3, 4, 5, 6].map(i => `<i>${new Intl.DateTimeFormat(loc, { weekday: lang === 'ar' ? 'narrow' : 'short' }).format(day(2024, 0, 1 + i)).replace('.', '').slice(0, 3)}</i>`).join('')}${Array.from({ length: n }, (_, i) => { const d = day(y, m, i + 1), v = iso(d); return `<button type="button" data-d="${v}" ${i ? '' : `style="grid-column-start:${lead + 1}"`} tabindex="${i + 1 === cur.getDate() ? 0 : -1}" ${d < today ? 'disabled' : ''} class="${v === x.value ? 'on' : ''} ${v === iso(today) ? 'td' : ''}" aria-label="${new Intl.DateTimeFormat(loc, { dateStyle: 'full' }).format(d)}" ${v === x.value ? 'aria-current="date"' : ''}>${i + 1}</button>`; }).join('')}</div>${x.value ? `<button type="button" class="cx">${SAY[2]}</button>` : ''}`;
        const [a, b] = $$('.nv', pop), step = d => { const t = day(y, m + d, 1); cur = day(t.getFullYear(), t.getMonth(), Math.min(cur.getDate(), day(t.getFullYear(), t.getMonth() + 1, 0).getDate())); if (cur < today) cur = today; draw(false); $$('.nv', pop)[d > 0 ? 1 : 0].focus({ preventScroll: true }); }; a.onclick = () => step(-1); b.onclick = () => step(1); const c = $('.cx', pop); if (c) c.onclick = () => { shut(true); set(''); }; p.place(); if (focus) { const f = $(`[data-d="${iso(cur)}"]`, pop); if (f) f.focus({ preventScroll: true }); } };
      pop.onclick = e => { const b = e.target.closest('[data-d]'); if (b && !b.disabled) { shut(true); set(b.dataset.d); } };
      pop.onkeydown = e => { if (e.key === 'Escape') { e.preventDefault(); shut(true); return; } if (e.key === 'Tab') { const f = $$('button:not([disabled]):not([tabindex="-1"])', pop), i = f.indexOf(document.activeElement); e.preventDefault(); f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus(); return; } if (!e.target.dataset.d) return; const s = root.dir === 'rtl' ? -1 : 1, mv = { ArrowLeft: -s, ArrowRight: s, ArrowUp: -7, ArrowDown: 7, Home: -((cur.getDay() + 6) % 7), End: 6 - (cur.getDay() + 6) % 7 }[e.key]; let t; if (mv !== undefined) t = day(cur.getFullYear(), cur.getMonth(), cur.getDate() + mv); else if (e.key === 'PageUp') t = day(cur.getFullYear(), cur.getMonth() - 1, cur.getDate()); else if (e.key === 'PageDown') t = day(cur.getFullYear(), cur.getMonth() + 1, cur.getDate()); else return; e.preventDefault(); cur = t < today ? today : t; draw(true); };
      draw(true);
    };
    btn.onclick = e => { e.preventDefault(); btn.getAttribute('aria-expanded') === 'true' ? shut() : open(); }; btn.onkeydown = e => { if (e.key === 'ArrowDown') { e.preventDefault(); open(); } };
  });

  /* ---- job list filter ---- */
  const q = $('#q'), fs = $('#fs');
  if (q) { const run = () => { let n = 0; $$('.jobs li').forEach(l => { const ok = (!fs.value || l.dataset.s === fs.value) && q.value.toLowerCase().trim().split(/\s+/).every(w => l.dataset.q.includes(w)); l.hidden = !ok; n += ok; }); $('.count b').textContent = n; $('.none').hidden = n > 0; }; q.oninput = fs.onchange = run; }

  /* ---- how many people: type any number, or use the buttons (hold one to go faster) ---- */
  const num = $('.num .hm'), crew = $('.crew');
  if (num) {
    const one = `<svg viewBox="0 0 30 52"><circle cx="15" cy="8" r="7" fill="currentColor"/><path d="M4 26q0 -8 11 -8t11 8v12h-5v12H9V38H4z" fill="currentColor"/></svg>`; let last = 5;
    const clean = v => v.replace(/[٠-٩]/g, d => d.charCodeAt(0) - 1632).replace(/[۰-۹]/g, d => d.charCodeAt(0) - 1776).replace(/\D/g, '').replace(/^0+/, '').slice(0, 5);
    const run = () => { const v = clean(num.value); if (v !== num.value) num.value = v; if (v) last = +v; num.style.width = Math.max(1, v.length) + .15 + 'ch'; $('.num [data-d="-1"]').disabled = last <= 1; if (crew) { const n = Math.min(last, 50); while (crew.children.length > n) crew.lastChild.remove(); while (crew.children.length < n) crew.insertAdjacentHTML('beforeend', one); } };
    const step = d => { num.value = clamp1(last + d); num.dispatchEvent(new Event('input', { bubbles: true })); }, clamp1 = n => Math.min(99999, Math.max(1, n));
    num.addEventListener('input', run); num.addEventListener('change', () => { if (!num.value) { num.value = last; run(); } }); num.addEventListener('focus', () => num.select());
    num.addEventListener('keydown', e => { const d = { ArrowUp: 1, ArrowDown: -1 }[e.key]; if (d) { e.preventDefault(); step(d); } });
    $$('.num button').forEach(b => { const d = +b.dataset.d; let t = 0, held = false; const stop = () => { clearTimeout(t); t = 0; }; b.addEventListener('pointerdown', e => { if (e.button) return; held = false; let n = 0; const go = () => { held = true; step(d * (++n > 25 ? 10 : 1)); t = setTimeout(go, 85); }; t = setTimeout(go, 420); });
      ['pointerup', 'pointerleave', 'pointercancel'].forEach(k => b.addEventListener(k, stop)); b.addEventListener('contextmenu', e => e.preventDefault()); b.addEventListener('click', () => { if (!held) step(d); held = false; }); });
    run();
  }

  /* ---- forms: nothing is stored, the message opens in WhatsApp or the mail app ---- */
  $$('form[data-msg]').forEach(f => {
    f.noValidate = true; const need = $$('[required]', f), box = x => x.closest('.f,.check'), say = x => x.type === 'checkbox' ? D.tick : x.validity.typeMismatch ? D.badmail : D.need;
    const mark = (x, bad) => { const b = box(x), m = $('em', b); if (!b) return; b.classList.toggle('bad', bad); m.textContent = bad ? say(x) : ''; if (bad) { x.setAttribute('aria-invalid', 'true'); m.id = m.id || 'e' + Math.random().toString(36).slice(2, 8); x.setAttribute('aria-describedby', m.id); } else x.removeAttribute('aria-invalid'); const p = $('.pick', b); if (p) { p.toggleAttribute('aria-invalid', false); if (bad) { p.setAttribute('aria-invalid', 'true'); p.setAttribute('aria-describedby', m.id); } } };
    const fill = () => { const p = need.length ? need.filter(x => x.type === 'checkbox' ? x.checked : x.value.trim() && x.validity.valid).length / need.length : 0; f.style.setProperty('--fp', p); f.classList.toggle('full', p === 1); f.dispatchEvent(new CustomEvent('fill', { detail: p })); };
    f.addEventListener('input', e => { const x = e.target, b = box(x); if (b && b.classList.contains('bad') && x.checkValidity()) mark(x, false); if ('grow' in x.dataset) { x.style.height = 'auto'; x.style.height = x.scrollHeight + 2 + 'px'; } f.classList.remove('sent'); fill(); });
    f.addEventListener('change', fill); f.addEventListener('focusout', e => { const x = e.target; if (x.matches('input,textarea') && x.value && !x.checkValidity()) mark(x, true); }); fill();
    f.addEventListener('submit', e => {
      e.preventDefault(); const wrong = $$('input,select,textarea', f).filter(x => !x.checkValidity() || (x.required && x.type !== 'checkbox' && !x.value.trim())); $$('input:not([type=hidden],.hm),select,textarea', f).forEach(x => mark(x, wrong.includes(x)));
      if (wrong.length) { if (!calm) wrong.forEach(x => box(x).animate([0, -7, 6, -4, 2, 0].map(v => ({ translate: v + 'px' })), { duration: 420, easing: 'ease-out' })); wrong[0].focus(); return; }
      const lines = $$('[data-label]', f).filter(x => x.value).map(x => `${x.dataset.label}: ${x.type === 'date' ? x.value.split('-').reverse().join('-') : x.value}`), text = [f.dataset.msg, '', ...lines].join('\n'), enc = encodeURIComponent;
      if (e.submitter && e.submitter.value === 'mail') location.href = `mailto:${D.mail}?subject=${enc(f.dataset.msg)}&body=${enc(text)}`; else window.open(`https://wa.me/${D.wa}?text=${enc(text)}`, '_blank', 'noopener');
      $('.ok', f).textContent = $('.ok', f).dataset.ok; f.classList.add('sent'); f.dispatchEvent(new CustomEvent('done'));
    });
  });

  /* the round WhatsApp button steps aside while someone fills in a form */
  if ('IntersectionObserver' in window) { const seen = new Set(), io = new IntersectionObserver(es => { es.forEach(e => seen[e.isIntersecting ? 'add' : 'delete'](e.target)); root.classList.toggle('filling', seen.size > 0); }, { rootMargin: '-25% 0px -25% 0px' }); $$('.ask form').forEach(f => io.observe(f)); }

  /* ---- open or closed, in Dutch time ---- */
  const now = $('.now');
  if (now) { const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Amsterdam', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value])), h = +p.hour, o = p.weekday === 'Sun' ? false : p.weekday === 'Sat' ? h >= 9 && h < 13 : h >= 8 && h < 18; now.textContent = o ? D.open : D.closed; now.classList.toggle('open', o); }
})();
