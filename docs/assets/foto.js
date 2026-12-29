/* version A: photos slide up over each other with the scroll, the clock runs from 05:00 to 23:00.
   Only transform and opacity change while scrolling, so the graphics chip does the work and nothing has to be measured or painted again. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
  const film = $('.film'), ph = $('.phi'), grow = $('.grow'), clk = $$('.clk b'), bar = $('.bar i'), rail = $$('.rail button'), T = [300, 330, 600, 1080, 1380];
  const fr = $$('.fr').map(e => ({ e, fi: $('.fi', e), ft: $('.ft', e), kids: [...$('.ft', e).children], on: null }));
  const g = grow && { box: $('.gbox', grow), im: $('.gim', grow), sh: $('.gsh', grow), kids: [...$('.gtx', grow).children] };
  const drift = $$('.shot,.ebg').map(e => ({ e, img: e.matches('.ebg') ? e : $('img', e), sp: +e.dataset.sp || 0 }));

  /* headings: words in their own window */
  if (!calm) $$('main .big, .pht .huge').forEach(h => {
    let n = 0; const cut = el => [...el.childNodes].forEach(c => { if (c.nodeType === 1) return cut(c); if (c.nodeType !== 3 || !c.data.trim()) return; const f = document.createDocumentFragment(); c.data.split(/(\s+)/).forEach(w => { if (!w.trim()) return f.append(w && ' '); const o = document.createElement('span'), i = document.createElement('i'); o.className = 'w'; i.textContent = w; i.style.setProperty('--n', n++); o.append(i); f.append(o); }); c.replaceWith(f); });
    cut(h); if (h.matches('.huge')) requestAnimationFrame(() => requestAnimationFrame(() => h.classList.add('go')));
  });

  /* sizes are measured once, not while scrolling */
  let H = innerHeight, F = 1, S = 1, G = null, phone = false;
  function measure() {
    H = innerHeight; phone = innerWidth < 901; const y = scrollY, at = e => { let t = 0; for (; e; e = e.offsetParent) t += e.offsetTop; return t; };
    if (film) { S = $('.fst').offsetHeight; F = film.offsetHeight - S; }
    if (g) G = { top: at(grow), run: grow.offsetHeight - $('.gst', grow).offsetHeight, h: $('.gst', grow).offsetHeight };
    drift.forEach(d => { d.top = at(d.e.parentNode); d.h = d.e.parentNode.offsetHeight; }); last = -1; wake();
  }
  let stage = 0, from = 0, t1 = -1e4; const st = window.HWsteps && window.HWsteps(film, 5, n => { from = p === null ? 0 : p; stage = n; t1 = performance.now(); wake(); });
  let p = null, shown = -1, now = -1, on = false, idle = 0, last = -1, t0 = 0, sc = null, still = 0;
  const put = (e, y, s) => { e.style.transform = `translate3d(0,${y.toFixed(2)}px,0)` + (s ? ` scale(${s.toFixed(4)})` : ''); };
  function draw(t) {
    const y = scrollY, dt = clamp(t - t0, 4, 50); t0 = t; let busy = y !== last;
    const solid = y > (film && !calm ? film.offsetTop + F + S * .9 : ph ? H * .7 : 10); if (solid !== sc) root.classList.toggle('sc', sc = solid);
    if (film && !calm && y < F + S + 200) {
      if (st) { const k = clamp((t - t1) / 1000), g = stage / 4; p = from + (g - from) * (k < .5 ? 2 * k * k : 1 - 2 * (1 - k) * (1 - k)); if (k < 1) busy = true; } else { if (busy) still = t; const rest = t - still > 130, goal = rest ? Math.round(clamp(y / F) * 4) / 4 : clamp(y / F); if (p === null) p = goal; p += (goal - p) * (1 - Math.exp(-dt / (rest ? 190 : phone ? 70 : 110))); p = clamp(p); if (Math.abs(goal - p) < .0002) p = goal; else busy = true; }
      const q = p * 4, i = Math.min(3, Math.floor(q)), f = st ? q - i : ease(clamp((q - i - .28) / .72)), at = f > .5 ? i + 1 : i;
      fr.forEach((o, n) => {
        const vis = n === i || (n === i + 1 && f > 0); if (vis !== o.on) { o.on = vis; o.e.classList.toggle('on', vis); } if (o.e.inert !== (n !== at)) o.e.inert = n !== at; if (!vis) return;
        if (n === i + 1) { const c = (1 - f) * S; put(o.e, c); put(o.fi, -c * .66, 1.12 - f * .08); put(o.ft, -c); const a = clamp((f - .4) / .42); o.kids.forEach((k, m) => { put(k, (1 - ease(clamp((f - .32 - m * .05) / (.68 - m * .05)))) * (120 + m * 60)); k.style.opacity = a; }); }
        else { put(o.e, 0); put(o.fi, -f * S * .24, 1.04 + f * .05); put(o.ft, 0); const a = 1 - clamp(f * 2.3); o.kids.forEach((k, m) => { put(k, -f * (150 + (o.kids.length - m) * 50)); k.style.opacity = a; }); }
      });
      const m = Math.round(T[i] + (T[i + 1] - T[i]) * f); if (m !== shown) { shown = m; clk[0].textContent = String(Math.floor(m / 60)).padStart(2, 0); clk[1].textContent = String(m % 60).padStart(2, 0); }
      bar.style.transform = `scaleY(${p.toFixed(4)})`; if (at !== now) { now = at; rail.forEach((b, n) => { b.classList.toggle('at', n === at); n === at ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); }); }
    }
    if (!calm) {
      if (ph && y < H * 1.2) put(ph, y * .16);
      if (G && y > G.top - H * 1.1 && y < G.top + G.run + H) {
        const k = ease(clamp((y - G.top + G.h * .55) / (G.h * .55 + G.run * .5))), s = mix(phone ? .78 : .56, 1, k), a = clamp((k - .72) / .28);
        g.box.style.transform = `scale(${s.toFixed(4)})`; g.im.style.transform = `scale(${mix(1.35, 1.02, k).toFixed(4)})`; g.sh.style.opacity = a; g.kids.forEach((e, n) => { put(e, (1 - a) * (50 + n * 34)); e.style.opacity = clamp(a * 1.4 - n * .14); });
      }
      drift.forEach(d => { const v = y + H - d.top; if (v < -100 || v > H + d.h + 100) return; const c = clamp(v / (H + d.h)) - .5; d.img.style.translate = `0 ${(c * -11).toFixed(2)}%`; if (d.sp && !phone) put(d.e, c * d.sp * 2); });
    }
    last = y; idle = busy ? 0 : idle + 1; if (idle < 12) requestAnimationFrame(draw); else on = false;
  }
  function wake() { if (!on) { on = true; idle = 0; t0 = performance.now(); requestAnimationFrame(draw); } }
  measure(); addEventListener('scroll', wake, { passive: true }); addEventListener('resize', measure); addEventListener('load', measure);
  if ('ResizeObserver' in window) new ResizeObserver(measure).observe(document.body);

  rail.forEach((b, n) => b.onclick = () => st ? st.set(n) : scrollTo({ top: F * n / 4 }));
  if (!calm) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { $$('.shot', e.target).concat(e.target.matches('.shot') ? e.target : []).forEach(s => s.classList.add('in')); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' }); $$('.shot').forEach(e => io.observe(e.parentNode)); }

  /* all film photos are ready before you reach them */
  addEventListener('load', () => (window.requestIdleCallback || setTimeout)(() => $$('.film img, .grow img').forEach(i => { i.loading = 'eager'; i.decode && i.decode().catch(() => {}); })));
  /* the photo you press becomes the top of the next page */
  addEventListener('click', e => { const a = e.target.closest && e.target.closest('a.pic,.fr a'); if (!a || calm) return; const im = a.matches('.pic') ? $('img', a) : $('.fi', a.closest('.fr')); if (ph) ph.style.viewTransitionName = 'none'; if (im) im.style.viewTransitionName = 'photo'; });
  addEventListener('pageshow', e => { if (e.persisted) $$('.pic img,.fi').forEach(i => i.style.viewTransitionName = ''); if (e.persisted && ph) ph.style.viewTransitionName = ''; });
})();
