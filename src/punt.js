/* version C: every dot finds its place. Plain WebGL, no library; the graphics chip moves the dots. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
  const small = Math.min(screen.width, innerWidth) < 760, N = small ? 21000 : 38000, NLD = /*NL*/[];
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  /* ---- drawing kit: every piece has a weight (how many dots) and gives a random point on itself ---- */
  const add = (a, b, t = 1) => [a[0] + b[0] * t, a[1] + b[1] * t, a[2] + b[2] * t], len = a => Math.hypot(...a), sub = (a, b) => add(a, b, -1);
  const line = (a, b, c = 0, k = 1) => ({ w: len(sub(b, a)) * k, f: () => [...add(a, sub(b, a), rnd()), c] });
  const face = (o, u, v, c = 0, k = .5) => ({ w: len(u) * len(v) * k, f: () => [...add(add(o, u, rnd()), v, rnd()), c] });
  const ring = (o, r, u, v, c = 0, k = 1) => ({ w: 6.28 * r * k, f: () => { const a = rnd() * 6.2832; return [...add(add(o, u, r * Math.cos(a)), v, r * Math.sin(a)), c]; } });
  const box = (x0, y0, z0, x1, y1, z1, c = 0, e = 1, f = .35) => { const o = [x0, y0, z0], X = [x1 - x0, 0, 0], Y = [0, y1 - y0, 0], Z = [0, 0, z1 - z0], out = []; for (const [a, b, d] of [[X, Y, Z], [Y, Z, X], [Z, X, Y]]) for (const p of [o, add(o, b), add(o, d), add(add(o, b), d)]) out.push(line(p, add(p, a), c, e)); if (f) for (const [a, b, d] of [[X, Y, Z], [Y, Z, X], [Z, X, Y]]) for (const p of [o, add(o, d)]) out.push(face(p, a, b, c, f)); return out; };
  const X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1];
  const cloud = parts => { const l = parts.flat(3), cum = []; let t = 0; l.forEach(p => cum.push(t += p.w)); const o = new Float32Array(N * 4); for (let i = 0; i < N; i++) { const r = (i + rnd()) / N * t; let a = 0, b = l.length - 1; while (a < b) { const m = a + b >> 1; cum[m] < r ? a = m + 1 : b = m; } o.set(l[a].f(), i * 4); } /* shuffle, so neighbours travel apart */ for (let i = N - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); for (let k = 0; k < 4; k++) { const q = o[i * 4 + k]; o[i * 4 + k] = o[j * 4 + k]; o[j * 4 + k] = q; } } return o; };
  const ink = (w, h, draw, z, sc, k, c) => { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d', { willReadFrequently: true }); draw(g); const d = g.getImageData(0, 0, w, h).data, p = []; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4 + 3] > 128) p.push([x, y]); return { w: k, f: () => { const [x, y] = p[Math.floor(rnd() * p.length)] || [0, 0]; return [...z((x + rnd() - w / 2) * sc, (h / 2 - y + rnd()) * sc), typeof c === 'function' ? c(x, y) : c]; } }; };

  /* the Netherlands: longitude and latitude to the drawing */
  const NLP = ([a, b], z = 0) => [(a - 5.3) * .612 * .92, (b - 52.15) * .92, z], HQ = [4.76, 52.35], CITIES = [[4.48, 51.92], [5.12, 52.09], [5.48, 51.44], [6.57, 53.22], [5.69, 50.85], [6.89, 52.22], [6.09, 52.51], [3.61, 51.5], [5.8, 53.2]];
  const SEA = [[5.05, 52.93], [5.41, 53.07], [5.42, 52.95], [5.37, 52.86], [5.7, 52.84], [5.6, 52.75], [5.6, 52.66], [5.83, 52.6], [5.64, 52.6], [5.45, 52.5], [5.15, 52.38], [5.05, 52.35], [5.06, 52.42], [5.09, 52.5], [5.06, 52.63], [5.29, 52.7], [5.11, 52.77], [5.03, 52.92]];
  const inn = (r, x, y) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; };

  const shapes = {
    chaos: () => cloud([{ w: 1, f: () => { const a = rnd() * 6.28, b = Math.acos(rnd() * 2 - 1), r = 1.1 + rnd() * 1.9; return [r * Math.sin(b) * Math.cos(a) * 1.5, r * Math.cos(b), r * Math.sin(b) * Math.sin(a), rnd() < .06 ? 1 : 0]; } }]),
    map: () => {
      const P = ([a, b], z = 0) => [(a - 5.3) * .612 * .92, (b - 52.15) * .92, z], S = [[5.05, 52.93], [5.41, 53.07], [5.42, 52.95], [5.37, 52.86], [5.7, 52.84], [5.6, 52.75], [5.6, 52.66], [5.83, 52.6], [5.64, 52.6], [5.45, 52.5], [5.15, 52.38], [5.05, 52.35], [5.06, 52.42], [5.09, 52.5], [5.06, 52.63], [5.29, 52.7], [5.11, 52.77], [5.03, 52.92]];
      const inn = (r, x, y) => { let c = false; for (let i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; };
      const out = []; for (const r of [...NLD, S]) for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length]; out.push(line(P(a, .05), P(b, .05), 0, 1.25), line(P(a, -.07), P(b, -.07), 0, .3)); }
      const g = []; for (let y = 50.7; y < 53.6; y += .047) for (let x = 3.3; x < 7.3; x += .077) if (NLD.some(r => inn(r, x, y)) && !inn(S, x, y)) g.push(P([x, y])); out.push({ w: 7.5, f: () => [...g[Math.floor(rnd() * g.length)], 0] });
      const L = [4.76, 52.35], to = [[4.48, 51.92], [5.12, 52.09], [5.48, 51.44], [6.57, 53.22], [5.69, 50.85], [6.89, 52.22], [6.09, 52.51], [3.61, 51.5], [5.8, 53.2]];
      for (const c of to) { const a = P(L), b = P(c), d = len(sub(b, a)); out.push({ w: d * 1.5, f: () => { const t = rnd(), p = add(a, sub(b, a), t); p[2] += Math.sin(t * Math.PI) * d * .42; return [...p, 1]; } }, ring(P(c, .01), .022, X, Y, 1, 2.2)); }
      out.push(ring(P(L, .02), .035, X, Y, 1, 3), ring(P(L, .02), .075, X, Y, 1, 1.6), ring(P(L, .02), .125, X, Y, 1, 1)); return cloud(out);
    },
    /* the opening: hundreds of little people walk to their place and together they are the Netherlands */
    hero: () => {
      const L = HQ, to = CITIES, out = new Float32Array(N * 4), from = new Float32Array(N * 4); const parts = [[], [], [], []]; let bin = 3; const push = (p, w, q) => parts[bin].push([p, w, q || p]);
      for (const c of to) { const a = NLP(L), b = NLP(c), d = len(sub(b, a)), k = Math.round(d * (small ? 330 : 620)); for (let i = 0; i < k; i++) { const t = i / k, p = add(a, sub(b, a), t); p[2] = .1 + Math.sin(t * Math.PI) * d * .36; push(p, 2 + t * .99); } }
      bin = 1; const edge = [...NLD, SEA].map(r => r.map((a, i) => [NLP(a), NLP(r[(i + 1) % r.length])])).flat(), tot = edge.reduce((s, [a, b]) => s + len(sub(b, a)), 0); for (const [a, b] of edge) { const k = Math.max(1, Math.round(len(sub(b, a)) / tot * (small ? 2600 : 5200))); for (let i = 0; i < k; i++) push(add(a, sub(b, a), i / k), 0); }
      /* one person: solid round pieces for head, body and legs. The number tells the shader how big a piece is: 10 = white, 20 = red, plus ten times its width */
      const gx = small ? .078 : .064, gy = small ? .175 : .135, spots = []; for (let y = 1.3, row = 0; y > -1.35; y -= gy, row++) for (let x = -1.15; x < 1.15; x += gx) { const p = [x + (row % 2) * gx / 2 + (rnd() - .5) * gx * .35, y + (rnd() - .5) * gy * .3, 0], ll = [p[0] / (.612 * .92) + 5.3, p[1] / .92 + 52.15]; if (NLD.some(r => inn(r, ll[0], ll[1])) && !inn(SEA, ll[0], ll[1])) spots.push(p); }
      bin = 2; spots.sort((p, q) => q[1] - p[1]); const MAN = [[-.075, .05, .13], [.075, .05, .13], [-.075, .13, .13], [.075, .13, .13], [-.075, .21, .135], [.075, .21, .135], [-.075, .29, .14], [.075, .29, .14], [-.07, .38, .17], [.07, .38, .17], [-.085, .47, .19], [.085, .47, .19], [0, .44, .2], [0, .54, .22], [-.1, .56, .2], [.1, .56, .2], [-.115, .645, .2], [.115, .645, .2], [0, .65, .22]];
      for (const p of spots) { const h = (small ? .165 : .125) * (.9 + rnd() * .2), a = Math.atan2(p[1] - .18, p[0] + .3) + (rnd() - .5) * .9, d = .5 + rnd() * 1.1, hat = rnd() < .3, all = !hat && rnd() < .07, ox = Math.cos(a) * d, oy = Math.sin(a) * d, piece = (u, v, w, red) => push([p[0] + u * h, p[1], p[2] + v * h], (red ? 20 : 10) + w * h * 10, [p[0] + u * h + ox, p[1] + oy, p[2] + v * h]); MAN.forEach(([u, v, w]) => piece(u, v, w, all)); piece(0, .87, .235, all); if (hat) { piece(0, .925, .235, 1); for (const u of [-.13, -.065, 0, .065, .13]) piece(u, .87, .07, 1); } }
      /* the ground: small dots, so there are enough for the next pictures */
      bin = 0; let left = N - parts[1].length - parts[2].length - parts[3].length; const G = []; while (G.length < 1500) { const x = 3.3 + rnd() * 4, y = 50.7 + rnd() * 2.9; if (NLD.some(r => inn(r, x, y)) && !inn(SEA, x, y)) G.push(NLP([x, y])); } for (; left > 0; left--) { const g = G[Math.floor(rnd() * G.length)]; push([g[0] + (rnd() - .5) * .05, g[1] + (rnd() - .5) * .05, 0], 0); }
      parts.flat().slice(0, N).forEach(([p, w, q], n) => { out.set([...p, w], n * 4); from.set([...q, w], n * 4); });
      made.herofrom = from; return out;
    },
    herofrom: () => { get('hero'); return made.herofrom; },
    truck: () => {
      const wheel = (x, z) => [ring([x, -.42, z], .15, X, Y, 0, 3.4), ring([x, -.42, z], .135, X, Y, 0, 2), ring([x, -.42, z], .06, X, Y, 0, 2.4)], b = [box(-1.3, -.24, -.26, .52, .62, .26, 0, 1.7, .5), face([-1.3, -.24, .262], [1.82, 0, 0], [0, .1, 0], 1, 6), box(-1.3, -.32, -.24, .95, -.24, .24, 0, .6, .5)];
      /* cab with a sloping windscreen */ const c = [[.6, -.28], [1.12, -.28], [1.12, .06], [.98, .44], [.6, .44]]; for (let i = 0; i < 5; i++) { const p = c[i], q = c[(i + 1) % 5]; for (const z of [-.25, .25]) b.push(line([...p, z], [...q, z], 0, 2)); b.push(line([...p, -.25], [...p, .25], 0, 1.4), face([...p, -.25], [q[0] - p[0], q[1] - p[1], 0], [0, 0, .5], 0, i === 2 ? .2 : .9)); }
      for (const z of [-.251, .251]) b.push(line([.72, .1, z], [1.04, .1, z], 0, 1), line([.72, .1, z], [.72, .38, z], 0, 1), face([.6, -.28, z], [.5, 0, 0], [0, .34, 0], 0, 1.1));
      for (const z of [-.25, .25]) for (const x of [-1.08, -.74, -.4, .3, .92]) b.push(...wheel(x, z));
      b.push(ink(420, 60, g => { g.font = '900 54px Archivo,Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('HET WERKT MA', 210, 32, 410); }, (x, y) => [x - .39, y + .2, .275], .0039, 9, 1));
      b.push(ink(420, 60, g => { g.font = '900 54px Archivo,Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('HET WERKT MA', 210, 32, 410); }, (x, y) => [-x - .39, y + .2, -.275], .0039, .8, 1));
      for (const z of [-.2, .2]) b.push(ring([1.13, -.16, z], .035, Y, Z, 1, 5));
      for (let i = -5; i < 6; i++) b.push(line([i * .42 - .12, -.58, .55], [i * .42 + .12, -.58, .55], 0, 1.3)); b.push(line([-2.2, -.58, -.6], [2.2, -.58, -.6], 0, .8), line([-2.2, -.58, 1.05], [2.2, -.58, 1.05], 0, .8)); return cloud(b);
    },
    crane: () => {
      const b = [], beam = (a, q, u, v, n, c = 0) => { const d = sub(q, a); for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) b.push(line(add(add(a, u, i), v, j), add(add(q, u, i), v, j), c, 1.5)); for (let i = 0; i < n; i++) { const p = add(a, d, i / n), r = add(a, d, (i + 1) / n); b.push(line(p, add(r, u), c, .9), line(add(p, v), add(add(r, v), u), c, .9), line(add(p, u), add(add(r, v), u), c, .7)); } };
      beam([.44, -.95, -.06], [.44, .72, -.06], [.12, 0, 0], [0, 0, .12], 15, 1); beam([.56, .74, -.05], [-1.16, .74, -.05], [0, .1, 0], [0, 0, .1], 17, 1); beam([.56, .74, -.05], [1.06, .74, -.05], [0, .1, 0], [0, 0, .1], 5, 1);
      b.push(line([.5, .84, 0], [.5, 1.1, 0], 1, 2), line([.5, 1.1, 0], [-.85, .84, 0], 1, 1), line([.5, 1.1, 0], [1.02, .84, 0], 1, 1), box(.82, .52, -.09, 1.04, .74, .09, 0, 1.4, 6), box(.3, .6, .06, .44, .74, .2, 0, 1.6, 3));
      b.push(line([-.66, .74, 0], [-.66, .36, 0], 0, 1.6), line([-.66, .36, 0], [-.9, .24, 0], 0, 1.4), line([-.66, .36, 0], [-.42, .24, 0], 0, 1.4), box(-.94, .19, -.05, -.38, .24, .05, 0, 2, 2));
      for (let f = 0; f < 4; f++) { const y = -.95 + f * .34; b.push(box(-1.2, y, -.42, .16, y + .035, .42, 0, 1.1, .45)); if (f < 3) for (const x of [-1.16, -.72, -.3, .12]) for (const z of [-.38, .38]) b.push(line([x, y, z], [x, y + .34, z], 0, 2.2)); }
      for (let i = 0; i < 8; i++) for (const z of [-.38, .38]) b.push(line([-1.16 + i * .18, .07, z], [-1.16 + i * .18, .17, z], 0, 1.4));
      for (let r = 0; r < 4; r++) b.push(line([-.72, -.86 + r * .08, .39], [-.3, -.86 + r * .08, .39], 1, 1)); b.push(face([-1.7, -.97, -.8], [3.2, 0, 0], [0, 0, 1.6], 0, .16)); return cloud(b);
    },
    office: () => {
      const b = [box(-.62, -.98, -.36, .62, .98, .36, 0, 1.8, .1), box(.7, -.98, -.3, 1.24, .1, .3, 0, 1.3, .1)]; seed = 99;
      for (let r = 0; r < 11; r++) for (let c = 0; c < 7; c++) { const x = -.55 + c * .16, y = -.88 + r * .165, on = rnd() < .17; b.push(face([x, y, .362], [.115, 0, 0], [0, .11, 0], on ? 1 : 0, on ? 26 : 15)); if (c < 4) b.push(face([.622, y, -.3 + c * .155], [0, .11, 0], [0, 0, .11], on ? 1 : 0, 9)); }
      for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) b.push(face([.75 + c * .16, -.88 + r * .165, .302], [.11, 0, 0], [0, .1, 0], 0, 10));
      /* window cleaners' cradle */ b.push(line([-.3, 1.02, .5], [-.3, .2, .5], 1, 1.6), line([.3, 1.02, .5], [.3, .2, .5], 1, 1.6), box(-.36, .06, .42, .36, .2, .56, 1, 2.2, 1.6)); for (const [x, d] of [[-.17, 1], [.17, -1]]) b.push({ w: .34, f: () => { const a = rnd() * 6.2832, r = Math.sqrt(rnd()) * .036; return [x + r * Math.cos(a), .405 + r * Math.sin(a), .5, 0]; } }, { w: .3, f: () => { const a = rnd() * 3.1416, r = Math.sqrt(rnd()) * .044; return [x + r * Math.cos(a), .412 + r * Math.sin(a), .5, 1]; } }, face([x - .042, .2, .5], [.084, 0, 0], [0, .16, 0], 0, 60), line([x + d * .03, .34, .5], [x + d * .12, .47, .42], 0, 4), line([x + d * .07, .5, .4], [x + d * .17, .47, .4], 1, 6));
      b.push(line([-.3, 1.02, .5], [-.3, 1.02, .1], 1, 1.4), line([.3, 1.02, .5], [.3, 1.02, .1], 1, 1.4), face([-1.5, -1, -.8], [3, 0, 0], [0, 0, 1.7], 0, .14)); return cloud(b);
    },
    tower: () => {
      const b = [], cyl = (y0, y1, r0, r1, k, c = 0) => ({ w: (y1 - y0 || .05) * (r0 + r1) * 3.14 * k, f: () => { const t = rnd(), a = rnd() * 6.2832, r = mix(r0, r1, t); return [r * Math.cos(a), mix(y0, y1, t), r * Math.sin(a), c]; } });
      b.push(cyl(-.95, .4, .17, .13, 3), cyl(.4, .52, .13, .36, 3), cyl(.52, .78, .36, .42, 1), cyl(.78, .84, .45, .45, 5), cyl(.84, .93, .3, .24, 2.4)); for (const [y, r] of [[.52, .36], [.65, .39], [.78, .45], [.84, .45], [.93, .24], [-.95, .17]]) b.push(ring([0, y, 0], r, X, Z, 0, 2)); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832, c = Math.cos(a), s = Math.sin(a); b.push(line([.36 * c, .52, .36 * s], [.42 * c, .78, .42 * s], 0, 1.8)); }
      for (let y = -.8; y < .35; y += .23) b.push(ring([0, y, 0], .155, X, Z, 0, .9)); b.push(line([0, .93, 0], [0, 1.22, 0], 0, 2.4), ring([0, 1.22, 0], .03, X, Y, 1, 12));
      /* search light */ b.push({ w: 7, f: () => { const t = Math.sqrt(rnd()), a = rnd() * 6.2832, r = Math.sqrt(rnd()) * .3 * t; return [.42 + t * 1.15, .66 - t * .42 + r * Math.cos(a), .1 + r * Math.sin(a) + t * .3, 1]; } });
      b.push(box(-1.3, -.95, -.3, -.3, -.62, .3, 0, 1.3, .4)); for (let i = 0; i < 9; i++) b.push(face([-1.25 + i * .105, -.86, .302], [.07, 0, 0], [0, .14, 0], 0, 14)); for (let i = -8; i < 9; i++) b.push(line([i * .2, -.95, .85], [i * .2, -.74, .85], 0, .9)); b.push(line([-1.6, -.74, .85], [1.6, -.74, .85], 0, 1), line([-1.6, -.84, .85], [1.6, -.84, .85], 0, .7), face([-1.7, -.97, -.8], [3.4, 0, 0], [0, 0, 1.7], 0, .14)); return cloud(b);
    },
    mist: () => cloud([{ w: 1, f: () => { const a = rnd() * 6.2832, r = Math.pow(rnd(), .7) * 1.05; return [r * Math.cos(a) * 1.12, r * Math.sin(a) * .86, (rnd() - .5) * .7, rnd() < .07 ? 1 : 0]; } }]),
    check: () => cloud([ring([0, 0, .05], .92, X, Y, 0, 1.5), ring([0, 0, -.05], .92, X, Y, 0, .6), ring([0, 0, .05], .84, X, Y, 0, .7), ink(240, 240, g => { g.lineWidth = 30; g.lineJoin = g.lineCap = 'round'; g.beginPath(); g.moveTo(66, 124); g.lineTo(104, 162); g.lineTo(176, 82); g.stroke(); }, (x, y) => [x, y, .05], .0084, 11, 1)]),
    plane: () => { const P = [[1.08, .5, 0], [-1, .16, -.5], [-.62, .02, .62], [-.42, -.02, .06], [-.5, -.62, .1]], tri = (a, b, c, col, k) => ({ w: k, f: () => { let u = rnd(), v = rnd(); if (u + v > 1) { u = 1 - u; v = 1 - v; } return [...add(add(a, sub(b, a), u), sub(c, a), v), col]; } }), e = [[0, 1], [0, 2], [0, 3], [1, 3], [2, 3], [3, 4], [0, 4]], b = e.map(([i, j]) => line(P[i], P[j], 0, 2.6));
      b.push(tri(P[0], P[1], P[3], 0, 2.2), tri(P[0], P[2], P[3], 0, 2.6), tri(P[0], P[3], P[4], 1, 4.5)); b.push({ w: 2.6, f: () => { const t = Math.floor(rnd() * 15) / 15 + rnd() * .035; return [-.55 - t * .62, -.66 - Math.sin(t * 5.2) * .17, .1 + t * .1, 1]; } }); return cloud(b); },
    badge: () => { const b = [box(-.6, -.86, -.03, .6, .66, .03, 0, 1.6, .25), line([-.13, .55, .04], [.13, .55, .04], 0, 6), line([-.02, .56, .03], [-.42, 1.06, -.1], 1, 3), line([.02, .56, .03], [.42, 1.06, -.1], 1, 3)], half = (x, y, rx, ry, c, k) => ({ w: k, f: () => { const a = rnd() * 3.1416, r = Math.sqrt(rnd()); return [x + rx * r * Math.cos(a), y + ry * r * Math.sin(a), .05, c]; } });
      b.push({ w: 1.7, f: () => { const a = rnd() * 6.2832, r = Math.sqrt(rnd()) * .15; return [r * Math.cos(a), .2 + r * Math.sin(a), .05, 0]; } }, half(0, .235, .185, .16, 1, 1.8), line([-.24, .235, .05], [.24, .235, .05], 1, 3), half(0, -.24, .32, .28, 0, 3)); b.push(line([-.38, -.42, .05], [.38, -.42, .05], 0, 3), line([-.38, -.54, .05], [.14, -.54, .05], 0, 2.4), face([-.38, -.76, .05], [.76, 0, 0], [0, .09, 0], 1, 14)); return cloud(b); },
    team: () => { const b = [], man = (x, z, s, c, helm) => { const h = .3 * s, ball = (y, rx, ry, rz, k, col, top) => ({ w: k * s, f: () => { const u = top ? rnd() : rnd() * 2 - 1, a = rnd() * 6.2832, q = Math.sqrt(1 - u * u); return [x + rx * q * Math.cos(a), y + ry * u, z + rz * q * Math.sin(a), col]; } }); const y = -.62 + 1.02 * s; b.push(ball(y, .13 * s, .15 * s, .13 * s, 1.7, c), { w: 5.2 * s, f: () => { const u = Math.pow(rnd(), .8), a = rnd() * 6.2832, q = Math.sqrt(1 - Math.pow(u, 5)) * (.86 + u * .14); return [x + .31 * s * q * Math.cos(a), -.72 + .93 * s * u, z + .17 * s * q * Math.sin(a), c]; } }); if (helm) b.push(ball(y + .035, .155 * s, .15 * s, .16 * s, 1.9, 1, 1), ring([x, y + .035, z], .185 * s, X, Z, 1, 2.2)); };
      man(0, .3, 1, 0, 1); man(-.52, 0, .92, 0, 1); man(.52, 0, .92, 0, 0); man(-.98, -.3, .84, 0, 0); man(.98, -.3, .84, 0, 1); b.push(ring([0, -.73, 0], 1.25, X, [0, 0, .62], 0, .5)); return cloud(b); },
    /* the owner's logo: three people, the middle one red, and the name underneath */
    ma: () => {
      const b = [], pen = f => g => { g.scale(.25, .25); g.translate(-196, -650); g.lineCap = 'round'; f(g); }, ring2 = (g, x, y, r) => { g.beginPath(); g.arc(x, y, r, 0, 6.2832); g.stroke(); }, L = LG;
      const sides = pen(g => { g.lineWidth = 58; ring2(g, 1475, 1033, 130); ring2(g, 2363, 1033, 130); g.stroke(new Path2D(L.side)); g.globalCompositeOperation = 'destination-out'; g.lineWidth = 84; g.stroke(new Path2D('M1578 1422A342 342 0 0 1 2259 1422')); });
      const mid = pen(g => { g.lineWidth = 72; ring2(g, 1918, 925, 176); g.stroke(new Path2D('M1578 1422A342 342 0 0 1 2259 1422')); }), word = d => pen(g => g.fill(new Path2D(d), 'evenodd')), S = .00294;
      for (const z of [.07, -.07]) { const at = (x, y) => [x, y, z], q = z > 0 ? 1 : .3; b.push(ink(870, 380, sides, at, S, 1.5 * q, 0), ink(870, 380, mid, at, S, 1.3 * q, 1)); if (z > 0) b.push(ink(870, 380, word(L.het), at, S, 4.6, 0), ink(870, 380, word(L.ma), at, S, 2.1, 1)); }
      return cloud(b);
    }
  };
  /* turn (radians) and tilt per shape */
  const VIEW = { chaos: [0, 0, 1, 0, 0], map: [.16, .5, .88, .06, .03], hero: [.12, .84, 1, 0, 0], fly: [-1, 1.36, 3.4, -.2, -.75], truck: [-.5, -.2, .9, .12, .06], crane: [.34, -.14, .95, .12, -.04], office: [-.5, -.14, .95, -.14, .02], tower: [.26, -.12, 1, .04, -.08], ma: [-.2, -.06, 1.04, 0, 0], mist: [0, 0, 1, 0, 0], check: [-.2, -.06, .95, 0, 0], plane: [-.35, -.3, .95, 0, 0], badge: [-.38, -.1, 1, 0, 0], team: [-.22, -.14, .95, 0, .05] };

  const LG = /*LOGO*/{};
/*SCENES*/
  const VS = `attribute vec4 a,b,r;uniform vec4 u,v;uniform vec4 w;uniform vec4 m;uniform vec2 h;varying vec3 c;
float big(float w){return step(9.5,w);}float acc(float w){return w>9.5?step(19.5,w):min(w,1.);}
void main(){float d=r.w*.42,t=smoothstep(d,d+.58,u.x),s=sin(t*3.14159);
if(u.w>.5){d=length(b.xy-vec2(-.304,.184))*.2+fract(floor(b.y*400.)*.137)*.12;t=smoothstep(d,d+.46,u.x);s=0.;}
if(v.w>.5){t=u.x;s=0.;}vec3 p=mix(a.xyz,b.xyz,t);if(u.w>.5)p.z+=abs(sin(u.y*8.+b.y*90.))*.02*(1.-t);
p+=(r.xyz-.5)*s*vec3(1.5,1.2,1.5);float q=s*1.1*(r.x-.5);p.xz=mat2(cos(q),-sin(q),sin(q),cos(q))*p.xz;
p+=v.z*sin(u.y*vec3(1.1,.9,1.3)+r.xyz*40.);
float y=v.x,x=v.y;p.xz=mat2(cos(y),-sin(y),sin(y),cos(y))*p.xz;p.yz=mat2(cos(x),-sin(x),sin(x),cos(x))*p.yz;
float z=4.2/(4.2-p.z);vec2 g=w.xy+p.xy*w.z*z;vec2 k=g-m.xy;float l=length(k);g+=k/max(l,1.)*m.z*exp(-l*l/(m.w*m.w));
gl_Position=vec4(g/h,0.,1.);float A=acc(a.w),B=acc(b.w),cc=mix(A,B,t),k1=(a.w>1.5&&a.w<9.)?a.w-2.:(b.w>1.5&&b.w<9.)?b.w-2.:-1.,li=0.,al=1.;if(k1>=0.){li=smoothstep(.8,1.,fract(k1-u.y*.34));al=step(k1,u.z);li*=al;}
gl_PointSize=w.w*(.72+r.y*.62*(1.-u.w*.6))*z*z*(1.+cc*.22+li*1.5);float bg=mix(big(a.w),big(b.w),t);if(bg>0.){float dm=mod(a.w>9.5?a.w:b.w,10.)*.1;gl_PointSize=mix(gl_PointSize,dm*w.z*z*1.08,bg);}
c=vec3(cc,clamp(.62+p.z*.42+li,.2,1.)*al,bg);}`;
  const FS = `precision mediump float;varying vec3 c;uniform vec3 i,e;uniform float o;void main(){float d=length(gl_PointCoord-.5);float a=smoothstep(.5,mix(.32,.42,c.z),d);if(a<.02)discard;vec3 q=mix(i,e,c.x);gl_FragColor=vec4(mix(q,mix(vec3(.04,.063,.09),q,clamp(c.y*1.15,.16,1.)),c.z),a*(c.y<.01?0.:mix(mix(c.y,1.,c.x*.6),1.,c.z))*o);}`;
  const made = {}, get = k => made[k] || (made[k] = LIVE[k] ? pose(k, 0) : k.includes('~') ? pose(k.split('~')[0], +k.split('~')[1]) : shapes[k]());
  const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255), rood = root.classList.contains('rood'), red = hex(rood ? '#D90F28' : '#F06400'), red2 = hex(rood ? '#FF4A5C' : '#FF8A2B'), dark = hex('#0C1219'), light = hex('#F4F7FA');

  let heroTop = innerHeight * .55, tops = []; const head = $('.top');
  /* how much room a finished shape really takes (measured from its dots, over the whole slow turn) */
  const sizes = {}, extent = k => sizes[k] || (sizes[k] = (() => { const V = VIEW[k], xs = [], ys = [], cx = Math.cos(V[1]), sx = Math.sin(V[1]), G = LIVE[k]; for (const d of G ? [0, 1, 2, 3, 4, 5].map(i => get(i ? `${k}~${Math.floor(i * G.n / 6)}` : k)) : [get(k)]) for (const s of [-.16, 0, .16]) { const cy = Math.cos(V[0] + s), sy = Math.sin(V[0] + s); for (let i = 0; i < d.length; i += 28) { const x = d[i] * cy + d[i + 2] * sy, z = -d[i] * sy + d[i + 2] * cy, k2 = 4.2 / (4.2 - (-d[i + 1] * sx + z * cx)); xs.push(x * k2); ys.push((d[i + 1] * cx + z * sx) * k2); } } const at = (a, q) => a[Math.floor((a.length - 1) * q)]; xs.sort((a, b) => a - b); ys.sort((a, b) => a - b); const q = k === 'ma' ? .002 : G ? .004 : .03; return [at(xs, q), at(xs, 1 - q), at(ys, 0), at(ys, .999)]; })());
  const topOf = (e, end) => { let y = 0; for (; e && e !== end; e = e.offsetParent) y += e.offsetTop; return y; };
  /* where the shape stands: beside the text, or above it on upright screens */
  const place = (W, H, V, look) => { if (look && look.a !== undefined) { const p = place(W, H, V, look.a), q = place(W, H, V, look.b); return { sc: mix(p.sc, q.sc, look.t), ox: mix(p.ox, q.ox, look.t), oy: mix(p.oy, q.oy, look.t) }; }
    /* upright screens: exactly between the menu bar and the first line of text, however long that text is */
    if (look && look.k) { if (W >= H || !look.top) return place(W, H, V, look.d); const [x0, x1, y0, y1] = extent(look.k), T = head.offsetHeight + 4, room = Math.max(90, look.top - 16 - T), sc = Math.min(Math.min(W * .4, H * .23), room / (y1 - y0), W * .9 / (x1 - x0)); return { sc, ox: -(x0 + x1) / 2 * sc, oy: H / 2 - T - room / 2 - (y0 + y1) / 2 * sc }; }
    if (look === 'hero') { const up = W < H, r = root.dir === 'rtl' ? -1 : 1, room = Math.max(70, heroTop - 74), b = up ? Math.min(W * .4, room / 2.42) : Math.min(W * .29, H * .49); return { sc: b * V[2], ox: (up ? W * .02 * r : W * .225 * r) + V[3] * b, oy: (up ? H / 2 - 74 - room * .5 : H * .085) + V[4] * b }; }
    if (look === 'form') { const b = Math.min(W * .4, H * .43); return { sc: b * V[2], ox: V[3] * b, oy: V[4] * b }; } const up = W < H, rtl = root.dir === 'rtl' ? -1 : 1, low = H < 520, base = (up ? Math.min(W * .37, H * .2) : Math.min(W * .2, H * (low ? .35 : .38))) * (look && !up ? .86 : 1); return { sc: base * V[2], ox: (up ? 0 : W * .245 * rtl) + V[3] * base, oy: (up ? H * (look === 'page' ? .17 : .2) : look === 'page' ? -H * .05 : 0) + V[4] * base }; };
  /* a canvas that tried WebGL cannot switch, so it is replaced by a new one */
  const fresh2d = cv => { const n = cv.cloneNode(); cv.replaceWith(n); return n; };

  function stage(cv) {
    const gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: false, powerPreference: 'low-power' }); if (!gl) return null;
    const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }, pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return null; gl.useProgram(pr);
    const U = Object.fromEntries(['u', 'v', 'w', 'm', 'h', 'i', 'e', 'o'].map(k => [k, gl.getUniformLocation(pr, k)])), A = ['a', 'b', 'r'].map(k => gl.getAttribLocation(pr, k)), buf = {};
    const put = d => { const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW); return b; }, bind = (n, b) => { gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.enableVertexAttribArray(A[n]); gl.vertexAttribPointer(A[n], 4, gl.FLOAT, false, 0, 0); };
    bind(2, put(Float32Array.from({ length: N * 4 }, rnd))); gl.enable(gl.BLEND); gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA); let was = '', W = 0, H = 0, D = 1;
    return { cv, buffer: k => buf[k] || (buf[k] = put(get(k))), size() { W = cv.clientWidth; H = cv.clientHeight; D = Math.min(devicePixelRatio || 1, small ? 2 : 1.6); const w = Math.round(W * D), h = Math.round(H * D); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; gl.viewport(0, 0, w, h); } },
      draw(ka, kb, f, time, V, turn, night, mouse, look, x = {}) {
        const s = ka + kb; if (s !== was) { bind(0, this.buffer(ka)); bind(1, this.buffer(kb)); was = s; } const { sc, ox, oy } = place(W, H, V, look);
        gl.clear(gl.COLOR_BUFFER_BIT); gl.uniform4f(U.u, f, time, x.grow === undefined ? 1 : x.grow, x.walk || 0); gl.uniform4f(U.v, V[0] + turn, V[1], x.still ? .0012 : x.pose ? .003 : .0065, x.pose ? 1 : 0); gl.uniform4f(U.w, ox * D, oy * D, sc * D, clamp(sc / 120, 1.15, x.big ? mix(3.4, 7, x.big) : 3.4) * (x.fine || 1) * D); gl.uniform4f(U.m, (mouse[0] - W / 2) * D, (H / 2 - mouse[1]) * D, mouse[2] * D, 95 * D); gl.uniform2f(U.h, W * D / 2, H * D / 2);
        gl.uniform3fv(U.i, dark.map((v, n) => mix(v, light[n], night))); gl.uniform3fv(U.e, red.map((v, n) => mix(v, red2[n], night))); gl.uniform1f(U.o, 1); gl.drawArrays(gl.POINTS, 0, N); } };
  }

  /* devices without WebGL: the same film with fewer dots, drawn the simple way */
  function plain(cv) {
    const g = cv.getContext('2d'); if (!g) return null; const M = small ? 3800 : 6500, r = Float32Array.from({ length: M * 4 }, rnd), css = c => `rgb(${c.map(v => Math.round(v * 255))})`; let W = 0, H = 0, D = 1;
    return { cv, plain: true, buffer: get, size() { W = cv.clientWidth; H = cv.clientHeight; D = Math.min(devicePixelRatio || 1, 1.5); const w = Math.round(W * D), h = Math.round(H * D); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } },
      draw(ka, kb, f, time, V, turn, night, mouse, look, xx = {}) {
        const A = get(ka), B = get(kb), P = place(W, H, V, look), cy = Math.cos(V[0] + turn), sy = Math.sin(V[0] + turn), cx = Math.cos(V[1]), sx = Math.sin(V[1]), size = clamp(P.sc / 95, 1.3, 3.6);
        g.setTransform(D, 0, 0, D, 0, 0); g.clearRect(0, 0, W, H);
        for (const pass of [0, 1]) { g.fillStyle = css(pass ? red.map((v, n) => mix(v, red2[n], night)) : dark.map((v, n) => mix(v, light[n], night)));
          for (let i = 0; i < M; i++) { const o = i * 4, d = r[o + 3] * .42, t = xx.pose ? f : ease(clamp((f - d) / .58)); if (Math.min(1, t < .5 ? A[o + 3] : B[o + 3]) !== pass) continue; const s = xx.pose ? 0 : Math.sin(t * 3.14159); let x = mix(A[o], B[o], t) + (r[o] - .5) * s * 1.5, y = mix(A[o + 1], B[o + 1], t) + (r[o + 1] - .5) * s * 1.2, z = mix(A[o + 2], B[o + 2], t) + (r[o + 2] - .5) * s * 1.5;
            const x1 = x * cy + z * sy, z1 = -x * sy + z * cy, y1 = y * cx + z1 * sx, z2 = -y * sx + z1 * cx, k = 4.2 / (4.2 - z2), q = size * (.75 + r[o + 1] * .5) * k; g.globalAlpha = clamp(.62 + z2 * .42, .2, 1); g.fillRect(W / 2 + P.ox + x1 * P.sc * k - q / 2, H / 2 - P.oy - y1 * P.sc * k - q / 2, q, q); } } } };
  }

  /* ---- the canvases on this page ---- */
  const list = $$('.dots').map(cv => { const s = stage(cv) || plain(cv.isConnected ? fresh2d(cv) : cv); if (!s) return null; const film = cv.hasAttribute('data-film'); cv = s.cv; return { s, film, k: cv.dataset.shape, night: cv.hasAttribute('data-night') ? 1 : 0, box: cv.parentNode, form: cv.hasAttribute('data-form') ? $('form', cv.closest('section')) : null, to: 0, done: false, t0: 0, seen: false, p: null }; }).filter(Boolean); if (!list.length) return;
  root.classList.add('gl');
  list.forEach(l => { if (!l.form) return; const now = () => parseFloat(l.form.style.getPropertyValue('--fp')) || 0; l.to = now(); l.form.addEventListener('fill', e => { l.to = e.detail; l.done = false; go(); }); l.form.addEventListener('done', () => { l.done = true; go(); }); });
  const F = list.find(l => l.film), arts = $$('.pf article'), rail = $$('.pf .rail button'), HERO = F && !F.s.plain ? 'hero' : 'map', ORDER = [HERO, 'truck', 'crane', 'office', 'tower'], BG = ['#0A1017', '#F6EFE8', '#EDF1F4', '#E4DCD6', '#0C1219'].map(hex);
  let rest = 0, run = 0, now = -1, m = [0, 0, 0], goal = [0, 0, 0], last = 0; const inEl = $('.pf'); let lean = 0;
  if (matchMedia('(hover:hover)').matches && !calm) { addEventListener('pointermove', e => { goal = [e.clientX, e.clientY, 26]; clearTimeout(rest); rest = setTimeout(() => goal[2] = 0, 140); }, { passive: true }); document.addEventListener('pointerleave', () => goal[2] = 0); }
  const measure = () => { list.forEach(l => { l.s.size(); }); if (arts[0] && F) { tops = arts.map(a => topOf(a.firstElementChild, F.box)); heroTop = tops[0] || heroTop; } list.forEach(l => { const e = !l.film && !l.form && !l.night && $('.pht', l.box); l.top = e ? topOf(e.firstElementChild, l.box) : 0; }); if (F) F.run = inEl.offsetHeight - F.box.offsetHeight; go(); };
  const seen = [];
  const set = (e, k, a, b) => { const v = a + b; if (seen[k] !== v) { seen[k] = v; e.style.setProperty('--hb', a); e.style.setProperty('--hf', b); } };
  const paint = (a, b, past) => { set(F.box, 0, a, b); past ? set(head, 1, '#fff', '#0C1219') : set(head, 1, glass ? '#0A101700' : a, b); }; let glass = true;
  const M = { a: 0, b: 0, f: 1 }, pin = $('.pin'); let step = 0; const st = window.HWsteps && window.HWsteps(inEl, 5, n => { step = n; go(); });
  function tone(n, i, j, t, y) { const c = BG[i].map((v, k) => mix(v, BG[j][k], t)); paint(`rgb(${c.map(v => Math.round(v * 255))})`, n > .5 ? '#fff' : '#0C1219', y > F.run + F.box.offsetHeight * .9); }
  function frame(t) {
    const dt = clamp(t - last, 4, 50) / 1000; last = t; const T = calm ? 0 : t / 1000, y = scrollY; let any = false; for (let k = 0; k < 3; k++) m[k] += (goal[k] - m[k]) * (1 - Math.exp(-dt * 9));
    for (const l of list) {
      if (!l.on) continue; any = true; if (!l.t0) l.t0 = t; const intro = calm ? 1 : clamp((t - l.t0) / (l.film ? HERO === 'hero' ? 5200 : 2300 : 1900));
      const b = l.s.cv.getBoundingClientRect(), mouse = [m[0] - b.left, m[1] - b.top, m[2]], sway = Math.sin(T * .34) * .16 + (m[0] || goal[2] ? (m[0] / innerWidth - .5) * .22 * (lean += (1 - lean) * .02) : 0);
      if (l.form) {
        l.p = (l.p || 0) + (l.to - (l.p || 0)) * (calm ? 1 : 1 - Math.exp(-dt * 4)); l.d = clamp((l.d || 0) + (l.done ? 1 : -1) * dt / (calm ? .001 : 1.3)); const V = VIEW[l.k], C = VIEW.check;
        l.d > 0 ? l.s.draw(l.k, 'check', l.d, T, V.map((v, n) => mix(v, C[n], ease(l.d))), sway, 0, mouse, 'form') : l.s.draw('mist', l.k, .3 + l.p * .7, T, V, sway + (1 - l.p) * .5, 0, mouse, 'form');
      } else if (l.film && !calm) {
        const at = st ? step : Math.round(clamp(y / l.run) * 4 + (now < 0 ? 0 : clamp(now - clamp(y / l.run) * 4, -.5, .5) * .2)), fresh = intro < 1 && (at === 0 || HERO === 'hero') && M.a === 0 && M.b === 0, lit = clamp((intro - .7) / .3);
        if (now < 0) { M.a = M.b = at; M.f = 1; }
        const wait = HERO === 'hero' && at !== 0 && intro < 1 && !M.a && !M.b; if (wait) l.t0 -= dt * 9000;
        if (wait) M.f = 1; else if (M.f >= 1 && M.b !== at) { M.a = M.b; M.b = at; M.f = 0; } else if (M.f <= 0 && M.a !== at) { M.b = at; M.f = 0; }
        const back = at === M.a, hurry = at !== M.a && at !== M.b; if (M.a !== M.b) { M.f = clamp(M.f + (back ? -1 : 1) * dt / (hurry ? .42 : 1.15)); if (back && M.f <= 0) { M.b = M.a; M.f = 1; } }
        const same = M.a === M.b, f = same ? 1 : M.f, e = ease(f), A = VIEW[ORDER[M.a]], B = VIEW[ORDER[M.b]], V = A.map((v, n) => mix(v, B[n], e)), dk = ease(clamp((f - .15) / .6)), night = mix(M.a % 4 ? 0 : 1, M.b % 4 ? 0 : 1, dk), home = mix(M.a ? 0 : 1, M.b ? 0 : 1, e), spot = n => n ? { k: ORDER[n], top: tops[n], d: '' } : 'hero', look = same ? spot(M.a) : { a: spot(M.a), b: spot(M.b), t: e };
        if (fresh && HERO === 'hero') { const c = 1 - Math.pow(1 - clamp(intro / .86), 3), s = c * c * (3 - 2 * c), W = VIEW.fly.map((v, n) => n === 2 ? v * Math.pow(VIEW.hero[2] / v, s) : mix(v, VIEW.hero[n], n === 1 ? s : c)); l.s.draw('herofrom', 'hero', clamp(intro / .74), T, W, sway * c * .6, 1, mouse, 'hero', { walk: 1, grow: lit, still: 1, big: 1 - s, fine: .86 }); }
        else l.s.draw(fresh ? 'chaos' : ORDER[M.a], ORDER[M.b], fresh ? intro : f, T, V, sway * (1 - home * .4) + (fresh ? (1 - ease(intro)) * 1.4 : 0), night, mouse, look, { still: home > .99, fine: mix(1, .86, home) });
        glass = home > .6; if (seen.home !== home) { seen.home = home; F.box.style.setProperty('--home', home.toFixed(3)); } tone(night, M.a, M.b, dk, y); if (pin) { const on = home > .97 && intro > .8; pin.classList.toggle('on', on); if (on) { const P = place(l.s.cv.clientWidth, l.s.cv.clientHeight, V, 'hero'), a = NLP(HQ), q = V[0] + sway * .6, cy = Math.cos(q), sy = Math.sin(q), cx = Math.cos(V[1]), sx = Math.sin(V[1]), z0 = .2, x1 = a[0] * cy + z0 * sy, z1 = -a[0] * sy + z0 * cy, y1 = a[1] * cx + z1 * sx, k = 4.2 / (4.2 - (-a[1] * sx + z1 * cx)); pin.style.transform = `translate(${(l.s.cv.clientWidth / 2 + P.ox + x1 * P.sc * k).toFixed(1)}px,${(l.s.cv.clientHeight / 2 - P.oy - y1 * P.sc * k).toFixed(1)}px)`; } }

        if (at !== now) { F.box.toggleAttribute('data-dark', at % 4 === 0); F.box.classList.toggle('flip', now >= 0 && (at % 4 === 0) !== (now % 4 === 0)); now = at; arts.forEach((a, n) => { a.classList.toggle('on', n === at); a.classList.toggle('up', n < at); a.inert = n !== at; }); rail.forEach((r, n) => { r.classList.toggle('at', n === at); n === at ? r.setAttribute('aria-current', 'step') : r.removeAttribute('aria-current'); }); }
      } else { const k = l.film ? HERO : l.k, V = VIEW[k], G = LIVE[k];
        /* the scene comes alive once it is complete and its other poses are ready */
        if (G && intro >= 1 && !l.ready && !l.busy && !calm) { l.busy = true; let i = 1; const more = () => { if (i < G.n) { l.s.buffer(`${k}~${i++}`); (window.requestIdleCallback || setTimeout)(more); } else l.ready = true; }; more(); }
        if (G && l.ready) { l.v = clamp((l.v || 0) + dt * .9); l.q = ((l.q || 0) + dt * l.v / G.s) % 1; const q = l.q * G.n, i = Math.floor(q) % G.n, j = (i + 1) % G.n, nm = n => n ? `${k}~${n}` : k; l.s.draw(nm(i), nm(j), q - Math.floor(q), T, V, sway * .8, l.night, mouse, l.night ? 'end' : { k, top: l.top, d: 'page' }, { pose: 1 }); }
        else l.film && k === 'hero' ? l.s.draw(k, k, 1, 0, V, 0, 1, mouse, 'hero', { still: 1, fine: .86 }) : l.s.draw('chaos', k, intro, T, V, sway + (1 - ease(intro)) * 1.1, l.film ? 1 : l.night, mouse, l.film ? 'hero' : l.night ? 'end' : { k, top: l.top, d: 'page' }); }
    }
    if (F && !calm && !F.on) set(head, 1, '#fff', '#0C1219');
    if (any && !calm && !document.hidden) run = requestAnimationFrame(frame); else run = 0;
  }
  function go() { if (!run) { last = performance.now(); run = requestAnimationFrame(frame); } }
  const io = new IntersectionObserver(es => { es.forEach(e => { const l = list.find(l => l.s.cv === e.target); l.on = e.isIntersecting; }); go(); }, { rootMargin: '60px' }); list.forEach(l => io.observe(l.s.cv));
  addEventListener('scroll', go, { passive: true }); addEventListener('resize', measure); addEventListener('load', measure); if (document.fonts) document.fonts.ready.then(measure); document.addEventListener('visibilitychange', go); measure();
  rail.forEach((b, n) => b.onclick = () => st ? st.set(n) : scrollTo({ top: F.run * n / 4 }));
  /* prepare the next shapes in quiet moments, and redraw the lettering once the font is ready */
  if (F) { const q = [...ORDER]; const next = () => { const k = q.shift(); if (k) { F.s.buffer(k); (window.requestIdleCallback || setTimeout)(next); } }; (document.fonts ? document.fonts.load('900 54px Archivo') : Promise.resolve()).then(() => setTimeout(next, 300)); }
})();
