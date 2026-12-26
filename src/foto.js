/* version A: photos wipe upwards with the scroll, the clock runs from 05:00 to 23:00 */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ease = t => t * t * (3 - 2 * t);
  const film = $('.film'), fr = $$('.fr'), T = [300, 330, 600, 1080, 1380], clk = $$('.clk b'), moving = $$('.shot,.ebg'), ph = $('.phi');
  let p = null, shown = -1, on = false, idle = 0, last = -1;
  function draw() {
    const y = scrollY; let busy = y !== last; last = y;
    root.classList.toggle('sc', y > (film && !calm ? film.offsetHeight - innerHeight * 1.05 : ph ? innerHeight * .7 : 10));
    if (film && !calm) {
      const goal = clamp(y / (film.offsetHeight - innerHeight)); if (p === null) p = goal; p += (goal - p) * .14; if (Math.abs(goal - p) < .0001) p = goal; else busy = true;
      if (y < film.offsetHeight + 200) {
        const q = p * 4, i = Math.min(3, Math.floor(q)), f = ease(clamp((q - i - .3) / .7)), at = f > .5 ? i + 1 : i;
        fr.forEach((e, n) => {
          const vis = n === i || (n === i + 1 && f > 0), st = e.style; e.classList.toggle('on', vis); e.inert = n !== at; if (!vis) return;
          if (n === i + 1) { st.setProperty('--c', (1 - f) * 100 + '%'); st.setProperty('--iy', (1 - f) * 34 + '%'); st.setProperty('--is', 1.12 - f * .06); st.setProperty('--ty', (1 - ease(clamp((f - .35) / .65))) * 150); st.setProperty('--to', clamp((f - .45) / .4)); }
          else { const hold = clamp((q - i) / .3); st.setProperty('--c', '0%'); st.setProperty('--iy', -f * 22 + '%'); st.setProperty('--is', 1.06 - (f ? 0 : hold * .0)); st.setProperty('--ty', -f * 190); st.setProperty('--to', 1 - clamp(f * 2.2)); }
        });
        const m = Math.round(T[i] + (T[i + 1] - T[i]) * f); if (m !== shown) { shown = m; clk[0].textContent = String(Math.floor(m / 60)).padStart(2, 0); clk[1].textContent = String(m % 60).padStart(2, 0); }
        $('.bar').style.setProperty('--fp', p);
      }
    }
    if (!calm) {
      if (ph && y < innerHeight) ph.style.transform = `translateY(${y * .16}px)`;
      moving.forEach(e => { const b = e.parentNode.getBoundingClientRect(); if (b.bottom < -100 || b.top > innerHeight + 100) return; const c = clamp((innerHeight - b.top) / (innerHeight + b.height)) - .5; e.style.setProperty('--py', c * -11 + '%'); if (e.dataset.sp) e.style.setProperty('--sy', c * e.dataset.sp * 2 + 'px'); });
    }
    idle = busy ? 0 : idle + 1; if (idle < 20) requestAnimationFrame(draw); else on = false;
  }
  const wake = () => { if (!on) { on = true; idle = 0; requestAnimationFrame(draw); } };
  addEventListener('scroll', wake, { passive: true }); addEventListener('resize', wake); addEventListener('load', wake); wake();
  if (!calm) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0, rootMargin: '0px 0px -12% 0px' }); $$('.shot').forEach(e => { const w = e.parentNode; io.observe(e); }); }
})();
