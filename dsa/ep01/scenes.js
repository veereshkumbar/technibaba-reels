// Episode 1 scenes (Memory): school lockers -> addresses -> variable -> list. Uses helpers from dsa.js.
const LK = i => ({x: 120 + (i % 6) * 175, y: 150 + Math.floor(i / 6) * 215, w: 150, h: 190});
function locker(i, p, o = {}) { if (p <= 0) return ''; const l = LK(i), k = 'lk' + i, open = o.open || 0, num = o.num;
  let s = `<g transform="translate(${l.x + l.w / 2},${l.y + l.h / 2}) scale(${eb(p)}) translate(${-l.w / 2},${-l.h / 2})" opacity="${clamp(p * 3)}">`;
  s += `<rect x="6" y="8" width="${l.w}" height="${l.h}" rx="10" fill="#000" opacity=".12"/><rect width="${l.w}" height="${l.h}" rx="10" fill="${o.hi ? '#ffe9a8' : open ? '#c9c2d6' : '#8fb3d9'}"/>` + ink(k, RC(0, 0, l.w, l.h), 1, {w: 3.4});
  s += [0, 1, 2].map(j => `<path d="M30,${26 + j * 12} L${l.w - 30},${26 + j * 12}" stroke="${PEN}" stroke-width="3" stroke-linecap="round" opacity=".55"/>`).join('');
  s += `<circle cx="${l.w - 28}" cy="${l.h / 2 + 10}" r="8" fill="${PEN}"/>`;
  if (num !== undefined && num !== null) s += `<rect x="${l.w / 2 - 32}" y="${l.h - 78}" width="64" height="52" rx="8" fill="#fffaf0" stroke="${PEN}" stroke-width="3"/>` + T(l.w / 2, l.h - 38, String(num), 46, {f: 'Pop', w: 800});
  if (open) s += T(l.w / 2, 112, 'empty', 36, {c: CHIL}) + `<path d="M30,60 L${l.w - 30},150" stroke="${CHIL}" stroke-width="5" opacity=".35"/>`;
  if (o.lunch) s += `<g transform="translate(${l.w / 2},${l.h / 2 - 14})"><rect x="-38" y="-22" width="76" height="46" rx="8" fill="${TURM}" stroke="${PEN}" stroke-width="3.5"/><path d="M-24,-22 q24,-24 48,0" fill="none" stroke="${PEN}" stroke-width="3.5"/><path d="M-38,0 L38,0" stroke="${PEN}" stroke-width="3"/></g>`;
  return s + `</g>`; }
const chotuNow = (f, mood) => { const L = lineAt(f); return L && L.who == 'c' && f >= L.f0 && f <= L.f1; };
SC.m_hook = f => { let o = floorLine(clamp((f - S0) / 14), 900);
  const lp = pr(f, 'lockers', 30), op = cue('open'), eg = cue('eighteen');
  const n = f < op ? 0 : Math.min(18, Math.floor((f - op) / Math.max(1, (eg + 70 - op)) * 18 + 1));
  for (let i = 0; i < 18; i++) o += locker(i, clamp(lp * 2.2 - i * .06), {open: i < n - 1 ? 1 : 0, hi: i == n - 1 && n < 18});
  if (n > 0 && n < 18) { const l = LK(Math.min(17, n - 1)); o += POP(l.x + 80, l.y + 20, pop(f, 'open', 0, 4), T(0, 0, 'Not here!', 40, {c: CHIL}), 4); }
  o += counter(f, 1250, 130, 'TRIES', n, pop(f, 'open', 0, 10), CHIL);
  o += chotu(f, 1290, 900, f >= eg ? 'shock' : f >= op ? 'confused' : 'happy', 1.15) + bubble(1230, 640, 420, 'My lunch is in one of these!', pop(f, 'open', -30) * (n > 2 ? 0 : 1));
  if (f >= eg) o += POP(1560, 560, pop(f, 'eighteen', 4), T(0, 0, '18 lockers = 18 tries', 54, {c: CHIL}), -3);
  return o; };
SC.m_numbers = f => { let o = floorLine(clamp((f - S0) / 14), 900), pa = cue('paint'), sv = pop(f, 'seven', 0, 10), jm = pr(f, 'jump', 22);
  for (let i = 0; i < 18; i++) { const np = f >= pa + i * 4; o += locker(i, 1, {num: np ? i : null, hi: i == 7 && sv > 0, lunch: i == 7 && jm > .85}); }
  o += chotu(f, 1290 - (1290 - 380) * 0 , 900, 'happy', 1.15);
  if (sv > 0 && f < cue('jump')) o += bubble(1250, 640, 400, 'Locker number seven!', sv);
  if (jm > 0) { const l = LK(7); o += ink('arc7', CV([[1260, 700], [900, 520], [l.x + 150, l.y + 210]]), jm, {c: GREEN, w: 8}) + counter(f, 1250, 130, 'STEPS', 1, pop(f, 'jump', 8), GREEN); }
  const ad = pop(f, 'addr', 0, 12); if (ad > 0) { const l = LK(7); o += POP(1230, 470, ad, `<rect x="-190" y="-62" width="380" height="64" rx="32" fill="${C.mint}" opacity=".6"/>` + ink('adtag', RC(-190, -62, 380, 64), 1, {c: GREEN}) + T(0, -16, 'ADDRESS = 7', 44, {f: 'Pop', w: 800}), -2); }
  return o; };
SC.m_naam = f => { let o = '';
  const mp = pop(f, 'mem', 0, 14), ap = pop(f, 'addr', 0, 12), vp = pop(f, 'val', 0, 12);
  if (mp > 0) { for (let i = 0; i < 18; i++) { const c = i % 6, r = Math.floor(i / 6); o += `<g opacity="${mp}"><rect x="${900 + c * 70}" y="${180 + r * 90}" width="56" height="72" rx="6" fill="#8fb3d9" stroke="${PEN}" stroke-width="3"/></g>`; }
    o += POP(1130, 130, mp, T(0, 0, 'MEMORY = millions of boxes', 46, {c: BLUE}), 2); }
  const bx = 130, by = 220; o += `<g transform="translate(${bx},${by})" opacity="${clamp(mp * 3)}"><rect x="6" y="8" width="360" height="430" rx="16" fill="#000" opacity=".12"/><rect width="360" height="430" rx="16" fill="#8fb3d9"/>` + ink('bigbox', RC(0, 0, 360, 430), 1, {w: 4}) + `<rect x="60" y="270" width="240" height="100" rx="14" fill="#fffaf0" stroke="${PEN}" stroke-width="4"/>` + T(180, 346, '1000', 74, {f: 'Pop', w: 800}) + `<g transform="translate(180,150)"><rect x="-70" y="-40" width="140" height="84" rx="14" fill="${TURM}" stroke="${PEN}" stroke-width="4"/><path d="M-44,-40 q44,-44 88,0" fill="none" stroke="${PEN}" stroke-width="4"/><path d="M-70,0 L70,0" stroke="${PEN}" stroke-width="3.5"/></g></g>`;
  if (ap > 0) o += POP(560, 640, ap, T(0, 0, 'ADDRESS', 62, {f: 'Pop', w: 900, c: GREEN, a: 'start'}) + T(0, 52, 'the number on the door', 42, {a: 'start', c: '#6b6480'}), 2) + ink('aar', CV([[540, 630], [440, 560], [330, 590]]), pr(f, 'addr', 12), {c: GREEN, w: 7});
  if (vp > 0) o += POP(560, 360, vp, T(0, 0, 'VALUE', 62, {f: 'Pop', w: 900, c: CHIL, a: 'start'}) + T(0, 52, 'what is inside the box', 42, {a: 'start', c: '#6b6480'}), -2) + ink('var', CV([[540, 350], [470, 300], [380, 330]]), pr(f, 'val', 12), {c: CHIL, w: 7});
  const t = pop(f, 'three', 0, 14); if (t > 0) o += POP(960, 800, t, T(-330, 0, 'Memory', 80, {c: BLUE}) + T(-120, 0, '+', 80, {c: '#6b6480'}) + T(60, 0, 'Address', 80, {c: GREEN}) + T(250, 0, '+', 80, {c: '#6b6480'}) + T(430, 0, 'Value', 80, {c: CHIL}), -1);
  return o; };
const MBOX = (i, x, y, p, o = {}) => { if (p <= 0) return ''; const w = o.w || 176, h = 120;
  return `<g opacity="${clamp(p * 3)}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="${o.hi ? C.mint : '#fffaf0'}" opacity="${o.hi ? .7 : 1}"/>` + ink('mx' + (o.k || '') + i, RC(x, y, w, h), p, {w: 4}) + (o.addr !== undefined ? T(x + w / 2, y + h + 44, String(o.addr), 46, {c: BLUE, f: 'Pop', w: 800}) : '') + (o.val !== undefined ? POP(x + w / 2, y + 78, o.vp === undefined ? 1 : o.vp, T(0, 0, String(o.val), 54, {c: o.vc || PEN})) : '') + `</g>`; };
SC.m_computer = f => { let o = '';
  const cp = pop(f, 'code', 0, 14), n = Math.floor(clamp((f - cue('code')) / 30) * 10), CODE = 'age = 10';
  o += card('code1', 90, 150, 560, 170, cp, C.navy, T(28, 50, 'Python', 28, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + T(28, 128, CODE.slice(0, n), 56, {a: 'start', f: 'Mono', c: '#fff'}), {rot: -2, c: PEN});
  const bp = clamp((f - S0) / 20); for (let i = 0; i < 6; i++) { const x = 100 + i * 200, hi = i == 0 && pr(f, 'jump', 6) > 0; o += MBOX(i, x, 520, bp, {addr: 1000 + i, val: i == 0 && f >= cue('box') ? 10 : undefined, vp: eb(pr(f, 'box', 10)), hi, k: 'c'}); }
  const lb = pop(f, 'label', 0, 12); if (lb > 0) o += POP(188, 480, lb, `<rect x="-62" y="-30" width="124" height="52" rx="10" fill="${TURM}" stroke="${PEN}" stroke-width="3.5"/>` + T(0, 12, 'age', 38, {f: 'Mono'}), -6);
  const vv = pop(f, 'var', 0, 12) * (pr(f, 'jump', 0) > 0 ? 0 : 1); if (vv > 0) o += POP(560, 340, vv, T(0, 0, 'label = VARIABLE', 62, {c: CHIL, a: 'start'}), 2) + ink('varr', CV([[540, 360], [400, 420], [232, 460]]), pr(f, 'var', 14), {c: CHIL, w: 6});
  const bx = pop(f, 'box', 0, 12); if (bx > 0) o += POP(1100, 330, bx * (pr(f, 'label', 0) > 0 ? 0 : 1), T(0, 0, 'box 1000 holds 10', 52, {c: BLUE}), 2);
  const jm = pr(f, 'jump', 18); if (jm > 0) o += ink('jarc2', CV([[300, 270], [330, 380], [188, 510]]), jm, {c: GREEN, w: 8}) + POP(1150, 420, pop(f, 'jump', 8), T(0, 0, 'Straight to the box!', 60, {c: GREEN}), -2) + POP(1150, 500, pop(f, 'jump', 20), T(0, 0, '1 step', 70, {c: GREEN}), 2);
  return o; };
SC.m_list = f => { let o = '';
  const cp = pop(f, 'row', 0, 14), CODE = 'marks = [40, 55, 90]', n = Math.floor(clamp((f - cue('row')) / 60) * 22);
  o += card('code2', 90, 150, 860, 170, cp, C.navy, T(28, 50, 'Python', 28, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + T(28, 128, CODE.slice(0, n), 56, {a: 'start', f: 'Mono', c: '#fff'}), {rot: -2, c: PEN});
  const bp = pop(f, 'row', 0, 18), vals = [40, 55, 90], sk = pr(f, 'skip', 40), jm = pr(f, 'jump', 14);
  for (let i = 0; i < 3; i++) o += MBOX(i, 110 + i * 230, 520, clamp(bp * 1.5 - i * .2), {w: 200, addr: i, val: vals[i], vp: eb(pr(f, 'fill' + i, 10)), hi: i == 2 && jm > 0, k: 'l'});
  o += `<g opacity="${clamp(bp)}">` + T(60, 600, '', 10) + `</g>`;
  if (sk > 0 && jm == 0) { const k = Math.min(2, Math.floor(sk * 3)); for (let j = 0; j < k; j++) o += ink('skp' + j, CV([[210 + j * 230, 500], [310 + j * 230, 440], [440 + j * 230 - 20, 500]]), clamp(sk * 3 - j), {c: BLUE, w: 6}); o += POP(900, 700, pop(f, 'skip', 2), T(0, 0, k ? 'skip ' + k + (k > 1 ? ' boxes' : ' box') : 'skip nothing', 56, {c: BLUE}), 2); }
  if (jm > 0) o += ink('jmp3', CV([[210, 480], [450, 380], [560, 500]]), jm, {c: GREEN, w: 8}) + POP(1150, 400, pop(f, 'jump', 6), T(0, 0, 'marks[2] = 90', 66, {c: GREEN, f: 'Mono', a: 'middle'}), -2) + POP(1150, 490, pop(f, 'jump', 18), T(0, 0, '1 step!', 70, {c: GREEN}), 2);
  if (chotuNow(f)) o += chotu(f, 1290, 900, 'confused', 1.15) + bubble(1240, 640, 420, 'Why start from zero?', 1);
  return o; };
function quizGen(qa, qb, opts, ans, ansText) { return f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('mqq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, qa, 56) + T(665, 150, qb, 56), {rot: -1});
  const a = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = i == ans;
    o += card('mopt' + c, x, 380, 400, 230, p, a > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: a > 0 && right ? GREEN : BLUE}) + T(260, 130, t, 52), {rot: i ? 2 : -2}) + (a > 0 && right ? checkMark(x + 360, 400, eb(a)) : ''); });
  const cd = cue('go'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), nn = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260)"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(nn), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (a > 0) o += POP(755, 740, eb(a), T(0, 0, ansText, 62, {c: GREEN}), -2);
  return o; }; }
SC.m_quiz = quizGen('A list has 100 boxes. You know the number', 'of the box you want. How many steps?', [['a', 'A', '1 step'], ['b', 'B', '50 steps'], ['c', 'C', '100 steps']], 0, 'Know the address? Just jump: 1 step!');
SC.m_recap = f => { let o = '';
  [['r1', '1', 'Memory = a row of numbered boxes', BLUE], ['r2', '2', 'The box number is its address', CHIL], ['r3', '3', 'Know the address = reach in 1 step', GREEN]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 170 + i * 235;
    o += card('mrc' + i, 90, y, 1340, 190, p, '#fffaf0', `<circle cx="100" cy="95" r="58" fill="${col}"/>` + T(100, 128, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 24).map((l, k, a) => T(190, 95 + (k - (a.length - 1) / 2) * 76 + 24, l, 66, {a: 'start'})).join('') + checkMark(1260, 95, pop(f, c, 14, 10)), {rot: i % 2 ? 1.5 : -1.5}); });
  return o; };
SC.m_outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14);
  o += card('mtm', 90, 150, 1060, 480, t, '#fffaf0', T(530, 90, 'TOMORROW', 56, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 190, 'Episode 2: Array', 96, {c: BLUE}) + T(530, 260, 'A row of boxes, and one box too few', 56) +
    [0, 1, 2, 3].map(i => `<rect x="${100 + i * 180}" y="320" width="150" height="100" rx="12" fill="${C.mint}" opacity=".25"/>` + ink('om' + i, RC(100 + i * 180, 320, 150, 100), clamp(t * 1.4 - i * .1), {w: 4}) + T(175 + i * 180, 392, String(i), 60, {c: BLUE})).join('') + `<rect x="820" y="320" width="150" height="100" rx="12" fill="#fff" stroke="${CHIL}" stroke-width="4" stroke-dasharray="10 8"/>` + T(895, 394, '?', 70, {c: CHIL}) + T(530, 468, 'What if the next box is taken?', 52, {c: CHIL}), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  const lv = pop(f, 'bye', 0, 14); if (lv > 0) o += POP(1500, 470, lv, T(0, 0, 'DSA LEVEL', 40, {f: 'Pop', w: 800, c: '#6b6480'}) + T(-30, 80, '1', 100, {c: CHIL}) + T(36, 74, '>', 70, {c: '#6b6480'}) + T(104, 80, '2', 100, {c: GREEN}), 2);
  o += POP(620, 760, pop(f, 'bye', 4, 14), T(0, 0, 'See you tomorrow!  Namaste', 76, {c: PEN}), -2);
  return o; };
