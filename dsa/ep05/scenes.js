// Episode 5 (2D Arrays) — interview-ready format. Uses helpers from dsa.js.
const chotuNow = f => { const L = lineAt(f); return L && L.who == 'c' && f >= L.f0 && f <= L.f1; };
const typer = (f, c, d) => clamp((f - cue(c)) / d);
const ROWC = ['#5aa9e6', '#7fae5a', '#e9a23b', '#e5626a'];
function code(key, x, y, w, lines, p, o = {}) { const lh = o.lh || 56, h = 70 + lines.length * lh;
  return card(key, x, y, w, h, p, C.navy, T(28, 46, o.lang || 'Python', 26, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + lines.map((l, i) => { const t = o.typed ? o.typed(i) : 1, n = Math.floor(clamp(t) * l.length); return T(28, 100 + i * lh, l.slice(0, n), o.size || 34, {a: 'start', f: 'Mono', c: o.hi && o.hi(i) ? C.captionKeyword : o.col && o.col(i) || '#fff'}); }).join(''), {rot: o.rot || -1, c: PEN}); }
const chip = (x, y, txt, col, p, size = 46) => p <= 0 ? '' : POP(x, y, eb(p), `<rect x="${-txt.length * size * .3 - 30}" y="${-size * .95}" width="${txt.length * size * .6 + 60}" height="${size * 1.45}" rx="${size * .7}" fill="${col}" opacity=".2"/><rect x="${-txt.length * size * .3 - 30}" y="${-size * .95}" width="${txt.length * size * .6 + 60}" height="${size * 1.45}" rx="${size * .7}" fill="none" stroke="${col}" stroke-width="4"/>` + T(0, 0, txt, size, {f: 'Pop', w: 800, c: col}), -1);
const banner = (x, y, txt, col, p, w = 1120, size = 60) => p <= 0 ? '' : POP(x, y, p, `<rect x="${-w / 2}" y="-70" width="${w}" height="110" rx="20" fill="${col}"/>` + T(0, 6, txt, size, {f: 'Pop', w: 900, c: '#fff'}), -1.5);
// a grid of cells. vals: 2D array of strings. o: {cell, hl:{'r,c':col}, rowCol:bool, idx:bool, p, key, size, dim}
function grid(vals, x0, y0, o = {}) { const cw = o.cell || 110, ch = o.ch || cw, g = o.gap || 10, p = o.p === undefined ? 1 : o.p, key = o.key || 'g' + x0 + y0; let s = '';
  vals.forEach((row, r) => row.forEach((v, c) => { const q = clamp(p * 2 - (r * row.length + c) * .04); if (q <= 0) return; const x = x0 + c * (cw + g), y = y0 + r * (ch + g), hc = o.hl && o.hl[r + ',' + c];
    s += `<g opacity="${clamp(q * 3)}"><rect x="${x}" y="${y}" width="${cw}" height="${ch}" rx="12" fill="${hc || (o.rowCol ? ROWC[r % 4] : '#fffaf0')}" opacity="${o.rowCol && !hc ? .35 : 1}"/>` + ink(key + r + '_' + c, RC(x, y, cw, ch), 1, {w: 3.4}) + (v !== '' && v !== null ? T(x + cw / 2, y + ch * .68, String(v), o.size || cw * .45, {f: 'Pop', w: 800}) : '') + `</g>`; }));
  if (o.idx && p > 0) { vals.forEach((row, r) => { s += T(x0 - 24, y0 + r * (ch + g) + ch * .65, String(r), 38, {a: 'end', f: 'Mono', c: CHIL}); }); vals[0].forEach((_, c) => { s += T(x0 + c * (cw + g) + cw / 2, y0 - 16, String(c), 38, {f: 'Mono', c: BLUE}); }); }
  return s; }
const N9 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]], R9 = [[7, 4, 1], [8, 5, 2], [9, 6, 3]];
const arrow = (x1, y1, x2, y2, col, p, k) => p <= 0 ? '' : ink('ar' + k, PL([[x1, y1], [x2, y2]]), p, {c: col, w: 7}) + `<path d="M${x2},${y2} l-24,-14 l0,28Z" fill="${col}" opacity="${clamp(p * 2 - 1)}"/>`;
// ---------------- scenes ----------------
SC.g_cold = f => { let o = '';
  o += card('gq', 90, 130, 1340, 170, pop(f, 'q', 0, 14), '#fffaf0', T(40, 70, 'INTERVIEWER:', 40, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 136, 'Rotate this n × n grid by 90° clockwise.', 58, {a: 'start'}), {rot: -1});
  o += grid(N9, 200, 380, {cell: 120, p: pr(f, 'q', 30, 10), key: 'c1'});
  const r = pr(f, 'rot', 30); if (r > 0) { o += arrow(640, 560, 800, 560, BLUE, r, 'c') + T(720, 530, '90°', 44, {f: 'Pop', w: 900, c: BLUE, x: `opacity="${r}"`}); o += grid(R9, 845, 380, {cell: 120, key: 'c2', p: clamp(r * 1.6 - .4)}); }
  o += f < cue('promise') ? banner(760, 880, 'Now do it IN PLACE: no second grid.', CHIL, pop(f, 'twist', 0, 14)) : chip(760, 870, 'You will learn the 2-step trick', GREEN, pr(f, 'promise', 12), 50);
  return o; };
SC.g_intro = f => { let o = '';
  const h = pop(f, 'hi', 0, 16);
  o += card('gic', 90, 140, 1340, 400, h, '#fffaf0', T(670, 90, 'TECHNIBABA DSA SERIES', 46, {f: 'Pop', w: 900, c: '#6b6480'}) + T(670, 220, 'Episode 5: 2D Arrays', 120, {c: BLUE}) + `<rect x="270" y="280" width="800" height="76" rx="38" fill="${C.mint}" opacity=".35"/>` + T(670, 332, 'For college students & freshers: placements / job switch', 36, {f: 'Pop', w: 800}), {rot: -1});
  const l = pr(f, 'last', 50); if (l > 0) { o += T(110, 630, 'Last episode: one row', 44, {a: 'start', c: '#6b6480', x: `opacity="${clamp(l * 3)}"`});
    'RACECAR'.split('').forEach((c, i) => { o += `<g opacity="${clamp(l * 3)}"><rect x="${110 + i * 74}" y="660" width="64" height="64" rx="10" fill="#fffaf0" stroke="${PEN}" stroke-width="3"/>` + T(142 + i * 74, 704, c, 34, {f: 'Pop', w: 800}) + `</g>`; });
    const g2 = clamp(l * 1.6 - .5); if (g2 > 0) { o += arrow(660, 690, 780, 690, GREEN, g2, 'il') + T(830, 630, 'Today: many rows', 44, {a: 'start', c: GREEN, x: `opacity="${g2}"`}) + grid([['', '', '', ''], ['', '', '', ''], ['', '', '', '']], 830, 660, {cell: 64, gap: 8, p: g2, rowCol: true, key: 'ig'}); } }
  return o; };
SC.g_agenda = f => { let o = '';
  o += card('gag', 90, 120, 1340, 780, clamp((f - S0) / 14), '#fffaf0', T(50, 80, 'TODAY YOU WILL LEARN', 50, {a: 'start', f: 'Pop', w: 900, c: CHIL}), {rot: -.5});
  [['a1', 'What a 2D array is: rows and columns'], ['a2', 'How it is really stored in memory'], ['a3', 'Visiting every cell, and what it costs'], ['a4', 'A Python trap that fools freshers'], ['a5', 'Solve: Rotate Image (brute force to in place)']].forEach(([c, t], i) => { const p = pop(f, c, 0, 12), y = 300 + i * 120;
    o += POP(170, y, p, `<circle r="40" fill="${[BLUE, GREEN, TURM, CHIL, '#8a5cc7'][i]}"/>` + T(0, 18, String(i + 1), 50, {f: 'Pop', w: 900, c: '#fff'}) + T(70, 18, t, 58, {a: 'start'}), 0); });
  return o; };
SC.g_what = f => { let o = '';
  const hp = pr(f, 'hall', 30), X0 = 260, Y0 = 290, cw = 140, ch = 90, g = 14;
  o += `<g opacity="${clamp(hp * 3)}"><rect x="${X0}" y="150" width="${6 * cw + 5 * g}" height="44" rx="10" fill="#cfc8bd"/>` + T(X0 + (6 * cw + 5 * g) / 2, 182, 'SCREEN', 30, {f: 'Pop', w: 900, c: '#6b6480'}) + `</g>`;
  const tgt = f >= cue('hall') + 50 ? {'1,3': TURM} : {};
  o += grid([['', '', '', '', '', ''], ['', '', '', '', '', ''], ['', '', '', '', '', '']], X0, Y0, {cell: cw, ch, gap: g, p: hp, hl: tgt, idx: pr(f, 'rc', 0) > 0, key: 'hall', rowCol: f >= cue('rc')});
  if (f >= cue('hall') + 50 && f < cue('rc')) o += POP(1290, 340, pop(f, 'hall', 50), `<rect x="-130" y="-60" width="260" height="120" rx="14" fill="#fff7e0" stroke="${PEN}" stroke-width="3.5" stroke-dasharray="10 6"/>` + T(0, -8, 'TICKET', 32, {f: 'Pop', w: 900, c: CHIL}) + T(0, 40, 'Row 1, Seat 3', 42), 6);
  const rc = pr(f, 'rc', 20); if (rc > 0 && f < cue('def')) { o += T(X0 - 70, Y0 - 50, 'col \u2192', 34, {a: 'end', c: BLUE, f: 'Pop', w: 800, x: `opacity="${rc}"`}) + T(X0 - 70, Y0 + 3 * (ch + g) + 30, 'row \u2193', 34, {a: 'end', c: CHIL, f: 'Pop', w: 800, x: `opacity="${rc}"`}); }
  const d = pop(f, 'def', 0, 14); if (d > 0 && f < cue('idx')) o += banner(760, 720, '2D array = an ARRAY of ARRAYS', BLUE, d, 1000, 56);
  const ix = pop(f, 'idx', 0, 14); if (ix > 0 && f < cue('len')) o += chip(760, 710, 'grid[1][3]   row first, then column', GREEN, ix, 46);
  const ln = pop(f, 'len', 0, 14); if (ln > 0) o += chip(760, 690, 'rows = len(grid) = 3', CHIL, ln, 44) + chip(760, 800, 'cols = len(grid[0]) = 6', BLUE, pr(f, 'len', 10, 40), 44);
  return o; };
SC.g_memory = f => { let o = '', cols = 6;
  const vals = [[0, 1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16, 17]].map(r => r.map(() => ''));
  const hit = f >= cue('ex') ? {'1,3': TURM} : {};
  o += grid(vals, 140, 170, {cell: 80, ch: 64, gap: 8, rowCol: true, hl: hit, idx: true, key: 'mg', p: clamp((f - S0) / 20)});
  const ln = pr(f, 'line', 40);
  if (ln > 0) { o += T(140, 470, 'Memory: ONE long line (row-major)', 42, {a: 'start', c: '#6b6480', x: `opacity="${clamp(ln * 3)}"`});
    for (let k = 0; k < 18; k++) { const r = Math.floor(k / cols), q = clamp(ln * 2.5 - k * .1); if (q <= 0) continue; const x = 140 + k * 70, y = 500, h = f >= cue('ex') && k == 9;
      o += `<g opacity="${clamp(q * 3)}"><rect x="${x}" y="${y}" width="62" height="62" rx="8" fill="${h ? TURM : ROWC[r]}" opacity="${h ? 1 : .45}"/><rect x="${x}" y="${y}" width="62" height="62" rx="8" fill="none" stroke="${PEN}" stroke-width="3"/>` + T(x + 31, y + 92, String(k), 28, {f: 'Mono', c: '#6b6480'}) + `</g>`; }
    ['row 0', 'row 1', 'row 2'].forEach((t, r) => { o += T(140 + r * 420 + 205, 650, t, 34, {f: 'Pop', w: 800, c: ROWC[r], x: `opacity="${clamp(ln * 3 - r)}"`}); }); }
  const fm = pop(f, 'formula', 0, 14); if (fm > 0) o += banner(760, 790, 'position = r × cols + c', GREEN, fm, 900, 60);
  const ex = pop(f, 'ex', 0, 14); if (ex > 0) o += POP(1150, 290, ex, `<rect x="-200" y="-70" width="400" height="140" rx="20" fill="#fffaf0" stroke="${PEN}" stroke-width="3.5"/>` + T(0, -12, 'grid[1][3]', 44, {f: 'Mono'}) + T(0, 44, '1×6 + 3 = 9', 46, {f: 'Pop', w: 800, c: GREEN}), 2) + ink('mexa', CV([[1100, 370], [900, 440], [140 + 9 * 70 + 31, 495]]), pr(f, 'ex', 20, 6), {c: TURM, w: 6});
  return o; };
SC.g_ops = f => { let o = '';
  o += code('gop', 90, 130, 820, ['for r in range(len(grid)):', '    for c in range(len(grid[0])):', '        print(grid[r][c])'], pop(f, 'code', 0, 14), {typed: i => typer(f, 'code', 24 + i * 18)});
  const vals = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], w0 = cue('walk'), step = 9, k = f >= w0 ? Math.min(11, Math.floor((f - w0) / step)) : -1, hl = {};
  for (let i = 0; i <= k; i++) hl[Math.floor(i / 4) + ',' + (i % 4)] = i == k ? TURM : '#c8f5e0';
  o += grid(vals, 120, 470, {cell: 100, gap: 10, hl, idx: true, key: 'wk', p: clamp((f - S0) / 20)});
  if (k >= 0) o += T(120, 860, `r = ${Math.floor(k / 4)},  c = ${k % 4}`, 46, {a: 'start', f: 'Mono', c: CHIL});
  o += chip(1130, 560, 'visit all: O(r × c)', BLUE, pr(f, 'cost', 12), 42) + chip(1130, 670, 'n × n grid: O(n²)', BLUE, pr(f, 'cost', 12, 40), 42) + chip(1130, 780, 'search: O(r × c)', TURM, pr(f, 'search', 12), 42);
  return o; };
SC.g_trap = f => { let o = '';
  const bad = f < cue('fix');
  o += code('gtr', 90, 130, 820, bad ? ['grid = [[0] * 3] * 3', 'grid[0][0] = 5', 'print(grid)'] : ['grid = [[0] * 3 for _ in range(3)]', 'grid[0][0] = 5', 'print(grid)'], clamp((f - S0) / 12), {typed: i => bad ? (i == 0 ? typer(f, 'code', 30) : i == 1 ? typer(f, 'set', 20) : typer(f, 'boom', 10)) : typer(f, 'fix', 30 + i * 12), col: i => !bad && i == 0 ? '#9ff0c8' : null});
  if (f >= cue('boom') && bad) o += POP(500, 430, pop(f, 'boom', 0), `<rect x="-400" y="-48" width="800" height="80" rx="14" fill="#3b0d12"/>` + T(0, 6, '[[5, 0, 0], [5, 0, 0], [5, 0, 0]]', 40, {f: 'Mono', c: '#ff8a8a'}), -1);
  if (!bad && f >= cue('fix') + 60) o += POP(560, 430, pop(f, 'fix', 60), `<rect x="-400" y="-48" width="800" height="80" rx="14" fill="#0d3b26"/>` + T(0, 6, '[[5, 0, 0], [0, 0, 0], [0, 0, 0]]', 40, {f: 'Mono', c: '#9ff0c8'}), -1);
  const wy = pr(f, 'why', 16); if (wy > 0 && bad) { ['grid[0]', 'grid[1]', 'grid[2]'].forEach((t, i) => { const y = 560 + i * 110; o += POP(220, y, eb(clamp(wy * 2 - i * .2)), `<rect x="-110" y="-38" width="220" height="70" rx="12" fill="${TURM}" stroke="${PEN}" stroke-width="3"/>` + T(0, 12, t, 38, {f: 'Mono'})) + arrow(340, y, 640, 670, CHIL, clamp(wy * 2 - .4 - i * .2), 'tw' + i); });
    o += grid([[5, 0, 0]], 670, 620, {cell: 100, p: clamp(wy * 2 - .5), key: 'one'}) + POP(830, 790, pop(f, 'why', 20), T(0, 0, 'ONE row, three labels', 46, {c: CHIL}), 2); }
  if (!bad) { const q = pr(f, 'fix', 30, 20); if (q > 0) [[5, 0, 0], [0, 0, 0], [0, 0, 0]].forEach((row, i) => { const y = 560 + i * 110; o += POP(220, y, eb(clamp(q * 2 - i * .2)), `<rect x="-110" y="-38" width="220" height="70" rx="12" fill="${TURM}" stroke="${PEN}" stroke-width="3"/>` + T(0, 12, `grid[${i}]`, 38, {f: 'Mono'})) + arrow(340, y, 500, y, GREEN, clamp(q * 2 - .3 - i * .2), 'tf' + i) + grid([row], 530, y - 50, {cell: 90, p: clamp(q * 2 - .4 - i * .2), key: 'fr' + i, hl: i == 0 ? {'0,0': '#c8f5e0'} : {}}); }); if (q > 0) o += chip(1130, 670, '3 separate rows', GREEN, q, 44); }
  if (chotuNow(f)) o += chotu(f, 1300, 900, f >= cue('set') ? 'happy' : 'happy', 1);
  return o; };
SC.g_problem = f => { let o = '';
  o += card('gps', 90, 130, 1340, 200, pop(f, 'stmt', 0, 14), '#fffaf0', T(40, 70, 'ROTATE IMAGE  (LeetCode 48)', 42, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 146, 'Rotate an n × n matrix by 90° clockwise.', 54, {a: 'start'}), {rot: -1});
  const e = pr(f, 'ex', 30), col = f >= cue('ex') + 120 ? {'0,0': '#c8f5e0', '1,0': '#c8f5e0', '2,0': '#c8f5e0'} : {}, top = f >= cue('ex') + 120 ? {'0,0': '#c8f5e0', '0,1': '#c8f5e0', '0,2': '#c8f5e0'} : {};
  o += grid(N9, 200, 420, {cell: 120, p: e, hl: col, key: 'pb'}) + arrow(650, 600, 840, 600, BLUE, clamp(e * 2 - 1), 'pa') + grid(R9, 880, 420, {cell: 120, p: clamp(e * 2 - 1), hl: top, key: 'pa2'});
  if (f >= cue('ex') + 120) o += POP(760, 870, pop(f, 'ex', 120), T(0, 0, 'Left column becomes the top row', 52, {c: GREEN}), -1);
  return o; };
SC.g_brute = f => { let o = '';
  const n = cue('new'), m = cue('map');
  o += grid(N9, 120, 160, {cell: 100, p: clamp((f - S0) / 20), key: 'b1', hl: f >= m ? {'0,0': TURM} : {}});
  const ng = pr(f, 'new', 20), fl = clamp((f - m - 40) / 30), filled = fl >= 1;
  o += grid([['', '', filled ? 1 : ''], ['', '', ''], ['', '', '']], 600, 160, {cell: 100, p: ng, key: 'b2', hl: filled ? {'0,2': TURM} : {}}) + T(760, 140, 'new grid', 36, {c: '#6b6480', x: `opacity="${ng}"`});
  if (fl > 0 && fl < 1) { const x = 170 + (600 + 220 + 50 - 170) * eo(fl), y = 210 - Math.sin(fl * Math.PI) * 90; o += `<circle cx="${x}" cy="${y}" r="40" fill="${TURM}" stroke="${PEN}" stroke-width="3"/>` + T(x, y + 16, '1', 46, {f: 'Pop', w: 800}); }
  o += chip(1250, 300, '(r, c) → (c, n-1-r)', BLUE, pr(f, 'map', 12), 40);
  const cp = pop(f, 'code', 0, 14); if (cp > 0) o += code('bco', 90, 530, 900, ['res = [[0] * n for _ in range(n)]', 'for r in range(n):', '    for c in range(n):', '        res[c][n - 1 - r] = m[r][c]'], cp, {typed: i => typer(f, 'code', 16 + i * 12), size: 32, lh: 50});
  o += chip(1230, 600, 'Time O(n²)', GREEN, pr(f, 'cost', 10), 42) + chip(1230, 700, 'Space O(n²)', CHIL, pr(f, 'cost', 10, 30), 42);
  o += banner(760, 900, 'Interviewer: "Can you do it in place?"', PEN, pop(f, 'ask', 0, 14), 1000, 48);
  return o; };
// animated transpose + reverse: position of each value over time
function rotPos(f) { const pos = {}; N9.forEach((row, r) => row.forEach((v, c) => { pos[v] = [r, c]; }));
  const swap = (a, b, cn) => { const u = eo(clamp((f - cue(cn)) / 18)); if (u <= 0) return; const pa = pos[a], pb = pos[b]; pos[a] = [pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u, Math.sin(u * Math.PI)]; pos[b] = [pb[0] + (pa[0] - pb[0]) * u, pb[1] + (pa[1] - pb[1]) * u, Math.sin(u * Math.PI)]; };
  swap(2, 4, 'sw1'); swap(3, 7, 'sw2'); swap(6, 8, 'sw3');
  for (let r = 0; r < 3; r++) { const u = eo(clamp((f - cue('rev') - 40 - r * 50) / 20)); if (u <= 0) continue; Object.keys(pos).forEach(v => { const p = pos[v]; if (Math.round(p[0]) == r) p[1] = p[1] + (2 - 2 * p[1]) * u; }); }
  return pos; }
SC.g_optimal = f => { let o = '';
  const X0 = 180, Y0 = 300, cw = 140, g = 14, pos = rotPos(f), done = f >= cue('done');
  o += grid([['', '', ''], ['', '', ''], ['', '', '']], X0, Y0, {cell: cw, gap: g, key: 'ob', p: 1, hl: done ? {'0,0': '#c8f5e0', '0,1': '#c8f5e0', '0,2': '#c8f5e0', '1,0': '#c8f5e0', '1,1': '#c8f5e0', '1,2': '#c8f5e0', '2,0': '#c8f5e0', '2,1': '#c8f5e0', '2,2': '#c8f5e0'} : {}});
  const tr = pr(f, 'tr', 20); if (tr > 0 && f < cue('rev')) o += `<path d="M${X0 - 20},${Y0 - 20} L${X0 + 3 * (cw + g) + 6},${Y0 + 3 * (cw + g) + 6}" stroke="${BLUE}" stroke-width="5" stroke-dasharray="14 10" opacity="${.45 * tr}"/>` + T(X0 + 3 * (cw + g) + 30, Y0 + 3 * (cw + g) + 30, 'diagonal', 36, {a: 'start', c: BLUE, x: `opacity="${tr}"`});
  Object.keys(pos).forEach(v => { const [r, c, lift] = pos[v], x = X0 + c * (cw + g) + cw / 2, y = Y0 + r * (cw + g) + cw * .68 - (lift || 0) * 40, diag = v == 1 || v == 5 || v == 9;
    o += T(x, y, String(v), 76, {f: 'Pop', w: 800, c: diag && f >= cue('tr') && f < cue('rev') ? BLUE : PEN}); });
  const id = pop(f, 'idea', 0, 14); if (id > 0) o += card('oid', 760, 170, 670, 300, id, '#fffaf0', T(40, 80, 'ROTATE 90° =', 44, {a: 'start', f: 'Pop', w: 900, c: '#6b6480'}) + `<circle cx="70" cy="160" r="36" fill="${BLUE}"/>` + T(70, 176, '1', 46, {f: 'Pop', w: 900, c: '#fff'}) + T(130, 176, 'Transpose', 60, {a: 'start', c: f >= cue('tr') && f < cue('rev') ? BLUE : PEN}) + `<circle cx="70" cy="250" r="36" fill="${GREEN}"/>` + T(70, 266, '2', 46, {f: 'Pop', w: 900, c: '#fff'}) + T(130, 266, 'Reverse each row', 60, {a: 'start', c: f >= cue('rev') ? GREEN : PEN}), {rot: 1});
  const sw = ['sw1', 'sw2', 'sw3'].filter(c => f >= cue(c)).length, lbl = ['swap 2 ↔ 4', 'swap 3 ↔ 7', 'swap 6 ↔ 8'];
  if (sw > 0 && f < cue('rev')) o += chip(1095, 600, lbl[sw - 1], BLUE, 1, 48);
  if (f >= cue('rev') && !done) o += chip(1095, 600, 'reverse each row', GREEN, pr(f, 'rev', 10), 48);
  if (done) o += chip(1095, 600, 'Rotated, in place!', GREEN, pr(f, 'done', 10), 50) + chip(1095, 720, 'no second grid', GREEN, pr(f, 'done', 10, 20), 40);
  return o; };
SC.g_code = f => { let o = '';
  const L = ['def rotate(matrix):', '    n = len(matrix)', '    for i in range(n):', '        for j in range(i + 1, n):', '            matrix[i][j], matrix[j][i] = \\', '                matrix[j][i], matrix[i][j]', '    for row in matrix:', '        row.reverse()'], c0 = cue('code'), c1 = cue('cx');
  o += code('gco', 90, 120, 1000, L, clamp((f - S0) / 12), {typed: i => clamp((f - c0 - i * (c1 - c0) / 9) / 20), size: 32, lh: 52, hi: i => i == 3 && f >= cue('edge') && f < cue('ccw')});
  o += chip(1280, 210, 'Time O(n²)', GREEN, pr(f, 'cx', 10), 40) + chip(1280, 310, 'Space O(1)', GREEN, pr(f, 'cx', 10, 30), 40);
  const e = pop(f, 'edge', 0, 14); if (e > 0 && f < cue('ccw')) o += card('gedg', 90, 680, 1340, 200, e, '#fdecea', T(40, 70, 'COMMON BUG', 40, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 128, 'for j in range(n):    # wrong', 40, {a: 'start', f: 'Mono'}) + T(40, 182, 'every pair swaps twice, so nothing changes', 48, {a: 'start'}), {rot: -1});
  const cc = pop(f, 'ccw', 0, 14); if (cc > 0) o += card('gccw', 90, 680, 1340, 200, cc, '#fff7e0', T(40, 70, 'BONUS: ANTI-CLOCKWISE', 40, {a: 'start', f: 'Pop', w: 900, c: BLUE}) + T(40, 146, 'Transpose, then reverse each COLUMN', 52, {a: 'start'}), {rot: 1});
  return o; };
SC.g_tip = f => { let o = '';
  [['t1', '1', 'Draw a small 3 × 3 grid and write the indexes', BLUE], ['t2', '2', 'Find the pattern on paper before you code', GREEN], ['t3', '3', 'Check loop limits and corners out loud', CHIL]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 160 + i * 240;
    o += card('gtp' + i, 90, y, 1340, 200, p, '#fffaf0', `<circle cx="100" cy="100" r="60" fill="${col}"/>` + T(100, 132, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 32).map((l, k, a) => T(200, 100 + (k - (a.length - 1) / 2) * 70 + 22, l, 58, {a: 'start'})).join(''), {rot: i % 2 ? 1 : -1}); });
  return o; };
function quizGen(qa, qb, opts, ans, ansText) { return f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('gqq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, qa, 50) + T(665, 150, qb, 52, {f: 'Mono'}), {rot: -1});
  const a = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = i == ans;
    o += card('gopt' + c, x, 380, 400, 230, p, a > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: a > 0 && right ? GREEN : BLUE}) + T(260, 140, t, 96, {f: 'Pop', w: 900}), {rot: i ? 2 : -2}) + (a > 0 && right ? checkMark(x + 360, 400, eb(a)) : ''); });
  const cd = cue('go'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), nn = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260)"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(nn), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (a > 0) o += POP(755, 720, eb(a), T(0, 0, ansText, 60, {c: GREEN, f: 'Mono'}), -2);
  return o; }; }
SC.g_quiz = quizGen('3 rows × 4 columns, row-major order.', 'position of grid[1][2] = ?', [['a', 'A', '5'], ['b', 'B', '6'], ['c', 'C', '7']], 1, '1 × 4 + 2 = 6');
SC.g_recap = f => { let o = '';
  [['r1', 'Array of arrays. Access with grid[row][col]', BLUE], ['r2', 'Row-major memory: position = r × cols + c', CHIL], ['r3', 'Python: build rows with a list comprehension', TURM], ['r4', 'Rotate 90° = transpose + reverse rows, O(1) space', GREEN]].forEach(([c, t, col], i) => { const p = pop(f, c, 0, 12), y = 140 + i * 190;
    o += card('grc' + i, 90, y, 1340, 160, p, '#fffaf0', `<circle cx="90" cy="80" r="50" fill="${col}"/>` + T(90, 108, String(i + 1), 76, {c: '#fff', f: 'Pop', w: 900}) + T(170, 100, t, Math.min(56, 2700 / t.length), {a: 'start'}) + checkMark(1270, 80, pop(f, c, 14, 10)), {rot: i % 2 ? 1 : -1}); });
  return o; };
SC.g_outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14);
  o += card('got', 90, 150, 1060, 520, t, '#fffaf0', T(530, 84, 'NEXT EPISODE', 52, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 176, 'Episode 6: Linked Lists', 88, {c: BLUE}) + T(530, 240, 'A treasure hunt: each chit points to the next', 44) +
    [0, 1, 2, 3].map(i => { const x = 90 + i * 240, q = clamp(t * 3 - i * .3); return `<g opacity="${q}"><rect x="${x}" y="300" width="170" height="120" rx="12" fill="#fff7e0" stroke="${PEN}" stroke-width="3.5" transform="rotate(${i % 2 ? 3 : -3} ${x + 85} 360)"/>` + T(x + 85, 352, ['START', 'clue 2', 'clue 3', 'PRIZE'][i], 36, {f: 'Pop', w: 800, c: i == 3 ? CHIL : PEN}) + T(x + 85, 396, i < 3 ? 'next: →' : '', 30, {c: '#6b6480'}) + (i < 3 ? `<path d="M${x + 175},360 L${x + 232},360" stroke="${GREEN}" stroke-width="6"/><path d="M${x + 236},360 l-16,-10 l0,20Z" fill="${GREEN}"/>` : '') + `</g>`; }).join('') + T(530, 480, 'No shifting needed!', 46, {c: GREEN}), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  if (sb > 0) o += POP(1500, 420, pop(f, 'sub', 20), T(0, 0, 'Share with friends', 44, {c: '#6b6480'}) + T(0, 50, 'preparing for placements', 40, {c: '#6b6480'}), 2);
  o += POP(620, 800, pop(f, 'bye', 4, 14), T(0, 0, 'See you in the next one!  Namaste', 70, {c: PEN}), -2);
  return o; };
