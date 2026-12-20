// Episode 4 (Strings) — new interview-ready format. Uses helpers from dsa.js.
const chotuNow = f => { const L = lineAt(f); return L && L.who == 'c' && f >= L.f0 && f <= L.f1; };
const BEAD = ['#e9a23b', '#5aa9e6', '#7fae5a', '#e5626a', '#b48ee0', '#f2b705', '#3fb6a8'];
// row of character boxes. o: {w, hl:{i:color}, idx:bool, neg:bool, codes:[..], p, key, size, dim:{i:true}}
function boxes(str, x0, y, o = {}) { const w = o.w || 120, p = o.p === undefined ? 1 : o.p, key = o.key || str + x0 + y; let s = '';
  str.split('').forEach((ch, i) => { const q = clamp(p * 2.2 - i * .12); if (q <= 0) return; const x = x0 + i * (w + 10), hc = o.hl && o.hl[i];
    s += `<g opacity="${clamp(q * 3) * (o.dim && o.dim[i] ? .35 : 1)}"><rect x="${x}" y="${y}" width="${w}" height="${w}" rx="14" fill="${hc || '#fffaf0'}"/>` + ink(key + 'b' + i, RC(x, y, w, w), 1, {w: 3.6}) +
      T(x + w / 2, y + w * .7, ch == ' ' ? '\u2423' : ch, o.size || w * .55, {f: 'Pop', w: 800}) +
      (o.idx ? T(x + w / 2, y + w + 40, String(i), 36, {f: 'Mono', c: BLUE}) : '') +
      (o.neg ? T(x + w / 2, y + w + 84, String(i - str.length), 34, {f: 'Mono', c: CHIL}) : '') +
      (o.codes ? POP(x + w / 2, y + w + 46, eb(clamp(o.codes)), T(0, 0, String(ch.charCodeAt(0)), 40, {f: 'Mono', c: GREEN})) : '') + `</g>`; });
  return s; }
const bx = (x0, i, w = 120) => x0 + i * (w + 10) + w / 2;
function ptr(x, y, label, col) { return `<g transform="translate(${x},${y})"><path d="M-22,-40 L22,-40 L0,0Z" fill="${col}" stroke="${PEN}" stroke-width="3"/>` + T(0, -52, label, 38, {f: 'Pop', w: 900, c: col}) + `</g>`; }
// code card: lines typed with per-line progress fn
function code(key, x, y, w, lines, p, o = {}) { const h = 70 + lines.length * (o.lh || 56);
  return card(key, x, y, w, h, p, C.navy, T(28, 46, o.lang || 'Python', 26, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + lines.map((l, i) => { const t = o.typed ? o.typed(i) : 1, n = Math.floor(clamp(t) * l.length); return T(28, 100 + i * (o.lh || 56), l.slice(0, n), o.size || 34, {a: 'start', f: 'Mono', c: o.hi && o.hi(i) ? C.captionKeyword : o.col && o.col(i) || '#fff'}); }).join(''), {rot: o.rot || -1, c: PEN}); }
const chip = (x, y, txt, col, p, size = 46) => p <= 0 ? '' : POP(x, y, eb(p), `<rect x="${-txt.length * size * .3 - 30}" y="${-size * .95}" width="${txt.length * size * .6 + 60}" height="${size * 1.45}" rx="${size * .7}" fill="${col}" opacity=".2"/>` + `<rect x="${-txt.length * size * .3 - 30}" y="${-size * .95}" width="${txt.length * size * .6 + 60}" height="${size * 1.45}" rx="${size * .7}" fill="none" stroke="${col}" stroke-width="4"/>` + T(0, 0, txt, size, {f: 'Pop', w: 800, c: col}), -1);
const typer = (f, c, d) => clamp((f - cue(c)) / d);
// ---------------- scenes ----------------
SC.s_cold = f => { let o = '';
  o += card('cq', 90, 130, 1340, 170, pop(f, 'q', 0, 14), '#fffaf0', T(40, 70, 'INTERVIEWER:', 40, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 136, 'Check if a string is a palindrome.', 58, {a: 'start'}), {rot: -1});
  o += boxes('racecar', 260, 360, {w: 120, p: pr(f, 'q', 30, 10)});
  const b = pr(f, 'brute', 12); if (b > 0) o += code('cb', 260, 560, 620, ['return s == s[::-1]'], b, {typed: () => typer(f, 'brute', 26)}) + (pr(f, 'promise', 0) > 0 ? '' : chip(1080, 640, 'works!', GREEN, pr(f, 'brute', 10, 30)));
  const tw = pop(f, 'twist', 0, 14); if (tw > 0) o += POP(760, 830, tw, `<rect x="-560" y="-70" width="1120" height="110" rx="20" fill="${CHIL}"/>` + T(0, 6, 'Now do it WITHOUT extra memory.', 64, {f: 'Pop', w: 900, c: '#fff'}), -2);
  const pm = pop(f, 'promise', 0, 14); if (pm > 0) o += POP(1080, 640, pm, `<rect x="-200" y="-50" width="400" height="80" rx="40" fill="${C.mint}"/>` + T(0, 6, 'You will crack it', 40, {f: 'Pop', w: 900}), 3);
  return o; };
SC.s_intro = f => { let o = '';
  const h = pop(f, 'hi', 0, 16);
  o += card('ic', 90, 140, 1340, 400, h, '#fffaf0', T(670, 90, 'TECHNIBABA DSA SERIES', 46, {f: 'Pop', w: 900, c: '#6b6480'}) + T(670, 220, 'Episode 4: Strings', 120, {c: BLUE}) + `<rect x="270" y="280" width="800" height="76" rx="38" fill="${C.mint}" opacity=".35"/>` + T(670, 332, 'For college students & freshers: placements / job switch', 36, {f: 'Pop', w: 800}), {rot: -1});
  const l = pr(f, 'last', 40); if (l > 0) { o += T(110, 640, 'Last episode:', 46, {a: 'start', c: '#6b6480', x: `opacity="${clamp(l * 3)}"`});
    const sh = eo(clamp(l * 1.4 - .3)); ['A', 'B', 'C', 'D'].forEach((c, i) => { const x = 120 + (i >= 1 ? i + sh : i) * 140; o += `<g opacity="${clamp(l * 3)}"><rect x="${x}" y="680" width="120" height="120" rx="14" fill="#fffaf0" stroke="${PEN}" stroke-width="3.5"/>` + T(x + 60, 762, c, 60, {f: 'Pop', w: 800}) + `</g>`; });
    if (sh > .9) o += `<rect x="260" y="680" width="120" height="120" rx="14" fill="${C.mint}" stroke="${PEN}" stroke-width="3.5"/>` + T(320, 762, 'X', 60, {f: 'Pop', w: 800});
    o += POP(1030, 740, pop(f, 'last', 30), T(0, 0, 'insert in middle = everyone shifts', 46, {c: CHIL}), 2); }
  return o; };
SC.s_agenda = f => { let o = '';
  o += card('ag', 90, 120, 1340, 780, clamp((f - S0) / 14), '#fffaf0', T(50, 80, 'TODAY YOU WILL LEARN', 50, {a: 'start', f: 'Pop', w: 900, c: CHIL}), {rot: -.5});
  [['a1', 'What a string really is'], ['a2', 'How it is stored in memory'], ['a3', 'Operations and their cost (Big-O)'], ['a4', 'The #1 string mistake freshers make'], ['a5', 'Solve: Valid Palindrome (brute force to optimal)']].forEach(([c, t], i) => { const p = pop(f, c, 0, 12), y = 300 + i * 120;
    o += POP(170, y, p, `<circle r="40" fill="${[BLUE, GREEN, TURM, CHIL, '#8a5cc7'][i]}"/>` + T(0, 18, String(i + 1), 50, {f: 'Pop', w: 900, c: '#fff'}) + T(70, 18, t, 58, {a: 'start'}), 0); });
  return o; };
SC.s_what = f => { let o = '', W = 'TECHNI';
  const bp = pr(f, 'beads', 30), toBox = pr(f, 'idx', 20);
  if (toBox < 1) { o += `<g opacity="${1 - toBox}">` + ink('thr', CV([[140, 300], [400, 350], [760, 330], [1120, 350], [1380, 300]]), bp, {c: '#8b7a66', w: 5});
    W.split('').forEach((c, i) => { const x = 260 + i * 200, y = 340 + Math.sin(i / 1.4) * 10, q = clamp(bp * 2 - i * .15); o += `<g opacity="${clamp(q * 3)}"><circle cx="${x}" cy="${y}" r="70" fill="${BEAD[i]}" stroke="${PEN}" stroke-width="4"/>` + T(x, y + 26, c, 76, {f: 'Pop', w: 900, c: '#fff'}) + `</g>`; }); o += `</g>`; }
  const d = pop(f, 'def', 0, 14); if (d > 0 && toBox == 0) o += card('defc', 160, 520, 1200, 300, d, '#fffaf0', T(600, 90, 'String = a SEQUENCE of CHARACTERS', 58, {f: 'Pop', w: 900, c: BLUE}) + [['A', 'letter'], ['7', 'digit'], [' ', 'space'], ['#', 'symbol']].map(([c, n], i) => `<rect x="${120 + i * 260}" y="140" width="110" height="110" rx="14" fill="#fff" stroke="${PEN}" stroke-width="3.5"/>` + T(175 + i * 260, 215, c == ' ' ? '\u2423' : c, 62, {f: 'Pop', w: 800}) + T(250 + i * 260, 205, n, 36, {a: 'start', c: '#6b6480'})).join(''), {rot: -1});
  if (toBox > 0) { const X0 = 280; o += `<g opacity="${toBox}">` + boxes(W, X0, 280, {w: 140, idx: true, neg: pr(f, 'neg', 0) > 0, hl: {0: f < cue('neg') ? '#c8f5e0' : null, 5: f >= cue('neg') - 30 ? (f >= cue('neg') ? '#fdd' : '#c8f5e0') : null}}) + `</g>`;
    o += T(160, 375, 's =', 54, {a: 'start', f: 'Mono', x: `opacity="${toBox}"`});
    if (f < cue('neg')) o += POP(560, 640, pop(f, 'idx', 20), T(0, 0, 's[0] = "T"', 60, {f: 'Mono', c: GREEN}), -2) + POP(1080, 640, pop(f, 'idx', 60), T(0, 0, 's[5] = "I"', 60, {f: 'Mono', c: GREEN}), 2);
    else if (f < cue('len')) o += POP(760, 700, pop(f, 'neg', 10), T(0, 0, 's[-1] = "I"  (last character)', 58, {f: 'Mono', c: CHIL}), -1);
    const ln = pr(f, 'len', 14); if (ln > 0) o += ink('lnbr', PL([[280, 270], [280, 240], [280 + 6 * 150 - 10, 240], [280 + 6 * 150 - 10, 270]]), ln, {c: BLUE, w: 6}) + POP(735, 190, pop(f, 'len', 8), T(0, 0, 'len(s) = 6', 60, {f: 'Mono', c: BLUE}), -1); }
  return o; };
SC.s_memory = f => { let o = '', W = 'TECHNI';
  o += boxes(W, 140, 220, {w: 140, p: pr(f, 'boxes', 26), codes: pr(f, 'nums', 30)});
  for (let i = 0; i < 6; i++) o += T(210 + i * 150, 205, 'box ' + (5000 + i), 28, {f: 'Pop', w: 800, c: '#6b6480', x: `opacity="${pr(f, 'boxes', 20)}"`});
  const n = pop(f, 'nums', 0, 14); if (n > 0) o += card('asc', 140, 560, 760, 290, n, '#fffaf0', T(380, 64, 'Character codes (ASCII / Unicode)', 40, {f: 'Pop', w: 800, c: '#6b6480'}) + [['A', 65], ['B', 66], ['a', 97], ['b', 98]].map(([c, v], i) => T(110 + i * 180, 170, `'${c}'`, 58, {f: 'Mono'}) + T(110 + i * 180, 240, String(v), 54, {f: 'Mono', c: GREEN})).join(''), {rot: -1});
  const c = pop(f, 'cmp', 0, 14); if (c > 0) o += card('cmpc', 960, 600, 470, 210, c, '#eafaf2', T(235, 90, "'A' < 'B'", 64, {f: 'Mono', c: PEN}) + T(235, 165, 'because 65 < 66', 44, {c: GREEN}), {rot: 2});
  return o; };
SC.s_ops = f => { let o = '';
  o += card('opt', 90, 130, 1340, 790, clamp((f - S0) / 14), '#fffaf0', T(60, 76, 'OPERATION', 40, {a: 'start', f: 'Pop', w: 900, c: '#6b6480'}) + T(700, 76, 'STEPS', 40, {a: 'start', f: 'Pop', w: 900, c: '#6b6480'}) + T(1080, 76, 'BIG-O', 40, {a: 'start', f: 'Pop', w: 900, c: '#6b6480'}) + `<path d="M40,104 L1300,104" stroke="${PEN}" stroke-width="3"/>`, {rot: -.4});
  [['acc', 's[i]', 'jump to box i', 'O(1)', GREEN], ['srch', '"x" in s', 'check every box', 'O(n)', TURM], ['cmp', 'a == b', 'char by char', 'O(n)', TURM], ['slice', 's[1:4]', 'copies k chars', 'O(k)', TURM], ['join', 'a + b', 'builds a NEW string', 'O(n + m)', CHIL]].forEach(([c, op, st, bo, col], i) => {
    const p = pop(f, c, 0, 12), y = 330 + i * 120; o += POP(150, y, p, T(0, 0, op, 52, {a: 'start', f: 'Mono'}) + T(500, 0, st, 50, {a: 'start'}) + `<rect x="${880}" y="-52" width="${bo.length * 32 + 50}" height="72" rx="36" fill="${col}" opacity=".25"/>` + T(905, 0, bo, 50, {a: 'start', f: 'Mono', c: PEN}), 0); });
  return o; };
SC.s_immut = f => { let o = '';
  o += code('imc', 90, 130, 900, ['s = "ROHAN"', 's[0] = "M"', 'new = "M" + s[1:]'], clamp((f - S0) / 14), {typed: i => i == 0 ? 1 : i == 1 ? typer(f, 'try', 30) : typer(f, 'fix', 30), col: i => i == 1 && f >= cue('err') ? '#ff8a8a' : i == 2 ? '#9ff0c8' : null});
  o += boxes('ROHAN', 1020, 160, {w: 76, key: 'rohan'});
  const e = pop(f, 'err', 0, 12); if (e > 0 && f < cue('fix') + 20) o += POP(760, 520, e, `<rect x="-640" y="-60" width="1280" height="100" rx="16" fill="#3b0d12"/>` + T(0, 8, "TypeError: 'str' object does not support item assignment", 38, {f: 'Mono', c: '#ff8a8a'}), -1);
  const g = pr(f, 'glue', 16); if (g > 0) for (let i = 0; i < 5; i++) o += POP(1058 + i * 86, 150, eb(clamp(g * 2 - i * .15)), `<rect x="-14" y="-12" width="28" height="22" rx="4" fill="${TURM}" stroke="${PEN}" stroke-width="2.5"/><path d="M-8,-12 v-8 a8,8 0 0 1 16,0 v8" fill="none" stroke="${PEN}" stroke-width="3"/>`);
  if (g > 0) o += POP(1220, 290, pop(f, 'glue', 6), T(0, 0, 'immutable = locked', 44, {c: CHIL}), 2);
  const x = pr(f, 'fix', 30); if (x > 0) { o += T(90, 720, 'new =', 52, {a: 'start', f: 'Mono', x: `opacity="${clamp(x * 3)}"`}) + boxes('MOHAN', 280, 650, {w: 120, p: x, hl: {0: '#c8f5e0'}, key: 'mohan'}) + chip(1100, 720, 'NEW string', GREEN, pr(f, 'fix', 10, 30)); }
  if (chotuNow(f)) o += chotu(f, 1300, 900, f >= cue('err') ? 'shock' : 'happy', 1);
  return o; };
SC.s_mistake = f => { let o = '';
  o += code('mk1', 90, 130, 640, ['result = ""', 'for ch in chars:', '    result += ch'], pop(f, 'loop', 0, 14), {typed: i => typer(f, 'loop', 20 + i * 14), hi: i => i == 2});
  const st = pr(f, 'stairs', 90), n = Math.min(6, Math.floor(st * 6) + (st > 0 ? 1 : 0));
  for (let r = 0; r < n; r++) { const y = 480 + r * 62; o += T(100, y + 42, 'copy ' + (r + 1), 32, {a: 'start', c: '#6b6480'}); for (let k = 0; k <= r; k++) o += `<rect x="${250 + k * 62}" y="${y}" width="54" height="54" rx="8" fill="${r == n - 1 ? '#ffe9a8' : '#fffaf0'}" stroke="${PEN}" stroke-width="3"/>`; }
  const c = pop(f, 'copy', 0, 12); if (c > 0 && f < cue('n2')) o += POP(1100, 240, c, T(0, 0, 'every += copies it ALL', 52, {c: CHIL}), 2);
  const q = pop(f, 'n2', 0, 14); if (q > 0) o += card('n2c', 720, 470, 700, 280, q, '#fdecea', T(350, 80, '1 + 2 + 3 + ... + n', 54, {f: 'Mono'}) + T(350, 170, '\u2248 n\u00b2 / 2  =  O(n\u00b2)', 64, {f: 'Pop', w: 900, c: CHIL}) + T(350, 240, '1 lakh chars = ~5 billion copies', 40, {c: '#6b6480'}), {rot: 1.5});
  const fx = pop(f, 'fix', 0, 14); if (fx > 0) o += code('mk2', 780, 130, 650, ['parts = []', 'for ch in chars:', '    parts.append(ch)', 'result = "".join(parts)'], fx, {typed: i => typer(f, 'fix', 20 + i * 14), rot: 1.5, col: i => i == 3 ? '#9ff0c8' : null}) + chip(1100, 880, 'O(n)  \u2714', GREEN, pr(f, 'fix', 10, 50));
  return o; };
SC.s_problem = f => { let o = '';
  o += card('pst', 90, 130, 1340, 200, pop(f, 'stmt', 0, 14), '#fffaf0', T(40, 70, 'VALID PALINDROME', 42, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 146, 'Return True if s reads the same forwards and backwards.', 50, {a: 'start'}), {rot: -1});
  const y = pr(f, 'yes', 20); if (y > 0) { o += boxes('level', 140, 400, {w: 96, p: y, key: 'lv'}) + chip(780, 455, 'True', GREEN, pr(f, 'yes', 10, 20)); o += boxes('racecar', 140, 540, {w: 96, p: pr(f, 'yes', 20, 40), key: 'rc'}) + chip(1000, 595, 'True', GREEN, pr(f, 'yes', 10, 60)); }
  const n = pr(f, 'no', 20); if (n > 0) { o += boxes('rocket', 140, 700, {w: 96, p: n, key: 'rk'}) + POP(930, 750, pop(f, 'no', 10), T(0, 0, '\u2192 tekcor', 50, {f: 'Mono', c: '#6b6480'})) + chip(1240, 755, 'False', CHIL, pr(f, 'no', 10, 30)); }
  return o; };
SC.s_brute = f => { let o = '';
  o += T(90, 270, 's', 50, {a: 'start', f: 'Mono'}) + boxes('racecar', 160, 200, {w: 100, key: 'b1'});
  const r = pr(f, 'rev', 30); if (r > 0) o += T(90, 420, 'rev', 40, {a: 'start', f: 'Mono', x: `opacity="${r}"`}) + boxes('racecar', 160, 350, {w: 100, p: r, key: 'b2', hl: {0: '#e3f0fb', 1: '#e3f0fb', 2: '#e3f0fb', 3: '#e3f0fb', 4: '#e3f0fb', 5: '#e3f0fb', 6: '#e3f0fb'}}) + chip(1150, 400, 'a NEW copy', BLUE, pr(f, 'rev', 10, 30), 40);
  const c = pop(f, 'code', 0, 14); if (c > 0) o += code('bc', 90, 540, 760, ['def is_palindrome(s):', '    return s == s[::-1]'], c, {typed: i => typer(f, 'code', 20 + i * 20)});
  o += chip(1120, 600, 'Time  O(n)', GREEN, pr(f, 'cost', 10), 44) + chip(1120, 700, 'Space O(n)', CHIL, pr(f, 'cost', 10, 30), 44);
  const a = pop(f, 'ask', 0, 14); if (a > 0) o += POP(760, 880, a, `<rect x="-600" y="-58" width="1200" height="96" rx="20" fill="${PEN}"/>` + T(0, 6, 'Interviewer: "Can you do it without the extra copy?"', 44, {f: 'Pop', w: 800, c: '#fff'}), -1);
  return o; };
SC.s_optimal = f => { let o = '';
  const rocket = f >= cue('r1') - 10, W = rocket ? 'rocket' : 'racecar', X0 = 200, w = 140;
  const st = rocket ? (f >= cue('bad') ? 'bad' : 0) : f >= cue('meet') ? 3 : f >= cue('s3') ? 2 : f >= cue('s2') ? 1 : f >= cue('s1') ? 0 : -1;
  const hl = {}; if (!rocket && st >= 0) for (let k = 0; k <= Math.min(st, 2); k++) { hl[k] = '#c8f5e0'; hl[6 - k] = '#c8f5e0'; } if (!rocket && st == 3) hl[3] = '#ffe9a8'; if (rocket && st == 'bad') { hl[0] = '#fdd'; hl[5] = '#fdd'; }
  o += boxes(W, X0, 330, {w, idx: true, hl, key: W + 'op'});
  const L = rocket ? 0 : Math.max(0, Math.min(3, st == -1 ? 0 : st + (f >= cue(['s1', 's2', 's3', 'meet'][Math.max(0, st)]) + 14 ? 1 : 0))), R = rocket ? 5 : 6 - L;
  if (pr(f, 'ptr', 0) > 0) { o += POP(bx(X0, L, w), 316, pop(f, 'ptr', 0), ptr(0, 0, 'L', BLUE)) + POP(bx(X0, R, w), 316, pop(f, 'ptr', 10), ptr(0, 0, 'R', CHIL)); }
  if (!rocket && st >= 0 && st < 3) o += POP(760, 660, 1, T(0, 0, `s[${st}] = "${W[st]}"  ==  s[${6 - st}] = "${W[6 - st]}"   \u2714`, 54, {f: 'Mono', c: GREEN}));
  if (!rocket && st == 3) o += chip(760, 680, 'Pointers met: TRUE', GREEN, pr(f, 'meet', 10), 56);
  if (rocket && st == 'bad') o += POP(760, 640, pop(f, 'bad', 0), T(0, 0, '"r"  !=  "t"   \u2718', 64, {f: 'Mono', c: CHIL}), -2) + chip(760, 770, 'Stop. Return FALSE', CHIL, pr(f, 'bad', 10, 16), 52);
  const m = pop(f, 'o1', 0, 14); if (m > 0) o += card('o1c', 90, 140, 1340, 140, m, '#eafaf2', T(670, 90, 'Extra memory: just 2 numbers (L, R)  =  O(1) space', 50, {f: 'Pop', w: 800, c: GREEN}), {rot: -1});
  return o; };
SC.s_code = f => { let o = '';
  const LINES = ['def is_palindrome(s):', '    left, right = 0, len(s) - 1', '    while left < right:', '        if s[left] != s[right]:', '            return False', '        left += 1', '        right -= 1', '    return True'];
  const c0 = cue('code'), c1 = cue('cx');
  o += code('oc', 90, 120, 960, LINES, clamp((f - S0) / 12), {typed: i => clamp((f - c0 - i * (c1 - c0) / 9) / 24), size: 34, lh: 54});
  o += chip(1250, 200, 'Time O(n)', GREEN, pr(f, 'cx', 10), 42) + chip(1250, 300, 'Space O(1)', GREEN, pr(f, 'cx', 10, 30), 42);
  const e = pop(f, 'edge', 0, 14); if (e > 0 && f < cue('lc')) o += card('edg', 90, 660, 1340, 200, e, '#fffaf0', T(40, 70, 'EDGE CASES', 40, {a: 'start', f: 'Pop', w: 900, c: BLUE}) + T(40, 150, 's = ""   \u2192 True        s = "a"   \u2192 True', 48, {a: 'start', f: 'Mono'}), {rot: -1});
  const l = pop(f, 'lc', 0, 14); if (l > 0) o += card('lcc', 90, 660, 1340, 230, l, '#fff7e0', T(40, 66, 'LEETCODE 125 TWIST', 40, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(40, 136, '"A man, a plan, a canal: Panama"  \u2192 True', 44, {a: 'start', f: 'Mono'}) + T(40, 200, 'Skip spaces & symbols, ignore capitals', 46, {a: 'start'}), {rot: 1});
  return o; };
SC.s_tip = f => { let o = '';
  [['t1', '1', 'Say the brute force first, with its time and space', BLUE], ['t2', '2', 'Improve it, and explain WHY it is better', GREEN], ['t3', '3', 'Dry run your code out loud on a small example', CHIL]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 160 + i * 240;
    o += card('tp' + i, 90, y, 1340, 200, p, '#fffaf0', `<circle cx="100" cy="100" r="60" fill="${col}"/>` + T(100, 132, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 30).map((l, k, a) => T(200, 100 + (k - (a.length - 1) / 2) * 70 + 22, l, 58, {a: 'start'})).join(''), {rot: i % 2 ? 1 : -1}); });
  return o; };
function quizGen(qa, qb, opts, ans, ansText) { return f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('sqq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, qa, 52, {f: 'Mono'}) + T(665, 150, qb, 52), {rot: -1});
  const a = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = i == ans;
    o += card('sopt' + c, x, 380, 400, 230, p, a > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: a > 0 && right ? GREEN : BLUE}) + T(260, 140, t, t.length > 7 ? 40 : 52, {f: 'Pop', w: 800}), {rot: i ? 2 : -2}) + (a > 0 && right ? checkMark(x + 360, 400, eb(a)) : ''); });
  const cd = cue('go'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), nn = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260)"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(nn), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (a > 0) o += POP(755, 720, eb(a), T(0, 0, ansText, 56, {c: GREEN}), -2);
  return o; }; }
SC.s_quiz = quizGen('s = "hello";  s[0] = "j"', 'What happens?', [['a', 'A', '"jello"'], ['b', 'B', 'Error'], ['c', 'C', 'No change']], 1, 'Immutable! Build a new one: "j" + s[1:]');
SC.s_recap = f => { let o = '';
  [['r1', 'Sequence of characters, index from 0, stored like an array', BLUE], ['r2', 'Immutable: every change makes a NEW string', CHIL], ['r3', 'Never += in a loop (O(n\u00b2)). Use "".join()', TURM], ['r4', 'Palindrome: two pointers, O(n) time, O(1) space', GREEN]].forEach(([c, t, col], i) => { const p = pop(f, c, 0, 12), y = 140 + i * 190;
    o += card('src' + i, 90, y, 1340, 160, p, '#fffaf0', `<circle cx="90" cy="80" r="50" fill="${col}"/>` + T(90, 108, String(i + 1), 76, {c: '#fff', f: 'Pop', w: 900}) + T(170, 100, t, Math.min(56, 2700 / t.length), {a: 'start'}) + checkMark(1270, 80, pop(f, c, 14, 10)), {rot: i % 2 ? 1 : -1}); });
  return o; };
SC.s_outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14);
  o += card('sot', 90, 150, 1060, 520, t, '#fffaf0', T(530, 84, 'NEXT EPISODE', 52, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 176, 'Episode 5: 2D Arrays', 88, {c: BLUE}) + T(530, 240, 'Cinema hall seats: row and seat number', 46) +
    Array.from({length: 18}, (_, k) => { const r = Math.floor(k / 6), c = k % 6, hi = r == 1 && c == 3; return `<rect x="${250 + c * 96}" y="${280 + r * 62}" width="80" height="50" rx="10" fill="${hi ? TURM : '#c99a62'}" stroke="${PEN}" stroke-width="3" opacity="${clamp(t * 3 - k * .08)}"/>`; }).join('') + T(530, 510, 'seat[1][3]', 44, {f: 'Mono', c: CHIL}), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  if (sb > 0) o += POP(1500, 420, pop(f, 'sub', 20), T(0, 0, 'Share with friends', 44, {c: '#6b6480'}) + T(0, 50, 'preparing for placements', 40, {c: '#6b6480'}), 2);
  o += POP(620, 800, pop(f, 'bye', 4, 14), T(0, 0, 'See you in the next one!  Namaste', 70, {c: PEN}), -2);
  return o; };
