// Episode 2 scenes (Arrays): a train whose coaches are numbered 0..4. Uses helpers from dsa.js.
const chotuNow = f => { const L = lineAt(f); return L && L.who == 'c' && f >= L.f0 && f <= L.f1; };
const COACH = ['#e9a23b', '#5aa9e6', '#7fae5a', '#e5626a', '#b48ee0', '#f2b705'];
const NAMES = ['Chotu', 'Pinky', 'Raju', 'Mummy', 'Baba'];
// draws a train in local coords: engine at x 0..170, coach i at 190 + i*216 (width 200), body y -150..0 (0 = wheel line)
function train(key, n, f, o = {}) { const np = o.nums === undefined ? 1 : o.nums; let s = '';
  s += `<rect x="0" y="-130" width="170" height="130" rx="18" fill="#3a6ea5"/><rect x="104" y="-190" width="34" height="62" fill="#3a6ea5"/>` + ink(key + 'eng', RC(0, -130, 170, 130), 1, {w: 3.4}) + ink(key + 'chim', RC(104, -190, 34, 62), 1, {w: 3});
  s += `<rect x="22" y="-108" width="64" height="50" rx="8" fill="#fffaf0" stroke="${PEN}" stroke-width="3"/><circle cx="40" cy="0" r="22" fill="${PEN}"/><circle cx="128" cy="0" r="22" fill="${PEN}"/>`;
  for (let k = 0; k < 3; k++) { const t = ((f / 18 + k / 3) % 1); s += `<circle cx="${121 + t * 30}" cy="${-200 - t * 70}" r="${12 + t * 22}" fill="#cfc8bd" opacity="${.7 * (1 - t)}"/>`; }
  for (let i = 0; i < n; i++) { const x = 190 + i * 216, col = COACH[i % COACH.length], hi = o.hi === i, p = o.coachP ? o.coachP(i) : 1; if (p <= 0) continue;
    s += `<g opacity="${clamp(p * 3)}"><rect x="${x - 16}" y="-70" width="16" height="10" fill="${PEN}"/><rect x="${x}" y="-150" width="200" height="150" rx="14" fill="${col}" opacity="${hi ? 1 : .85}"/>` + ink(key + 'c' + i, RC(x, -150, 200, 150), 1, {w: hi ? 5 : 3.4, c: hi ? GREEN : PEN});
    s += `<rect x="${x + 16}" y="-128" width="74" height="54" rx="8" fill="#fffaf0" stroke="${PEN}" stroke-width="3"/><rect x="${x + 110}" y="-128" width="74" height="54" rx="8" fill="#fffaf0" stroke="${PEN}" stroke-width="3"/>`;
    if (o.names && o.names[i]) s += T(x + 100, -84, o.names[i], 34, {f: 'Pop', w: 800});
    const nq = typeof np == 'function' ? np(i) : np; if (nq > 0) s += POP(x + 100, -36, eb(nq), `<circle r="30" fill="#fffaf0" stroke="${PEN}" stroke-width="3.5"/>` + T(0, 17, String(i), 48, {f: 'Pop', w: 900}));
    s += `<circle cx="${x + 40}" cy="0" r="18" fill="${PEN}"/><circle cx="${x + 160}" cy="0" r="18" fill="${PEN}"/></g>`; }
  return s; }
const track = (k, x0, x1, y, p) => ink('trk' + k, PL([[x0, y + 24], [x1, y + 24]]), p, {w: 4}) + (p > .5 ? Array.from({length: Math.floor((x1 - x0) / 60)}, (_, i) => `<path d="M${x0 + 20 + i * 60},${y + 24} L${x0 + 10 + i * 60},${y + 42}" stroke="#8b7a66" stroke-width="4"/>`).join('') : '');
SC.a_hook = f => { let o = track('h', 60, 1460, 560, clamp((f - S0) / 16));
  const tp = eo(pr(f, 'train', 50)), tx = 80 + (1 - tp) * 1500, run = pr(f, 'run', 26);
  if (tp > 0) o += `<g transform="translate(${tx},560)">` + train('h', 5, f, {nums: i => pr(f, 'nums', 10, i * 12), hi: run > .9 ? 3 : null, names: run > .9 ? {3: 'Pinky'} : null}) + `</g>`;
  const cx = 250 + (80 + 190 + 3 * 216 + 100 - 250) * eo(run), cy = 880 - Math.sin(run * Math.PI) * 90;
  o += chotu(f, cx, cy, chotuNow(f) ? 'shock' : 'happy', 1);
  if (pop(f, 'pinky', 0) > 0 && run == 0) o += bubble(330, 640, 420, 'Pinky is in coach 3!', pop(f, 'pinky', 0));
  if (run > 0) o += counter(f, 1080, 640, 'STEPS', 1, pop(f, 'one', 0, 12), GREEN);
  return o; };
SC.a_play = f => { let o = track('p', 60, 1460, 470, 1);
  o += `<g transform="translate(80,470)">` + train('p', 5, f, {hi: pr(f, 'calc', 4) > 0 && pr(f, 'fixed', 0) == 0 ? 3 : null}) + `</g>`;
  const ct = cue('count'), cs = cue('same');
  if (f >= ct && f < cs) { const k = Math.min(3, 1 + Math.floor((f - ct) / 30)); for (let j = 0; j < k; j++) o += POP(80 + 190 + j * 216 + 100, 260, 1, T(0, 0, String(j + 1) + '...', 56, {c: CHIL}), j * 4 - 4); o += POP(700, 160, 1, T(0, 0, 'counting coach by coach... slow!', 48, {c: CHIL}), 2); }
  const sm = pr(f, 'same', 14); if (sm > 0 && pr(f, 'fixed', 0) == 0) { for (let j = 0; j < 5; j++) { const x = 80 + 190 + j * 216; o += ink('br' + j, PL([[x + 4, 560], [x + 4, 576], [x + 196, 576], [x + 196, 560]]), clamp(sm * 2 - j * .2), {c: BLUE, w: 5}); }
    o += POP(760, 640, eb(sm), T(0, 0, 'every coach: SAME size', 52, {c: BLUE}), -2); }
  const cl = pr(f, 'calc', 16); if (cl > 0 && pr(f, 'fixed', 0) == 0) o += ink('calcarr', PL([[270, 250], [80 + 190 + 3 * 216 + 20, 250]]), cl, {c: GREEN, w: 7}) + `<path d="M${80 + 190 + 3 * 216 + 20},250 l-22,-14 l0,28Z" fill="${GREEN}" opacity="${cl}"/>` + POP(720, 200, pop(f, 'calc', 10), T(0, 0, 'start + 3 coaches = coach 3', 54, {c: GREEN}), -2);
  const fx = pop(f, 'fixed', 0, 12); if (fx > 0 && pr(f, 'newtrain', 0) == 0) o += POP(760, 660, fx, `<rect x="-330" y="-56" width="660" height="92" rx="20" fill="#fffaf0"/>` + ink('fxbox', RC(-330, -56, 660, 92), 1, {c: CHIL, w: 4}) + T(0, 16, '5 coaches, FIXED', 60, {c: CHIL, f: 'Pop', w: 900}), 2);
  if (chotuNow(f) && f >= cue('cricket') - 30) o += chotu(f, 220, 900, 'happy', .95) + bubble(380, 700, 430, 'One more coach for my team?', 1);
  if (chotuNow(f) && f < cs) o += chotu(f, 220, 900, 'confused', .95);
  const nt = pr(f, 'newtrain', 40); if (nt > 0) { o += `<g transform="translate(${80 + (1 - eo(nt)) * 1400},860) scale(.72)">` + train('n', 6, f, {}) + `</g>` + POP(900, 680, pop(f, 'newtrain', 20), T(0, 0, 'New, longer train: everyone moves!', 56, {c: GREEN}), -2) + ink('mvarr', CV([[1200, 600], [1250, 680], [1200, 740]]), clamp(nt * 1.5 - .3), {c: GREEN, w: 6}); }
  return o; };
SC.a_naam = f => { let o = track('n', 60, 1460, 470, 1);
  const ap = pop(f, 'array', 0, 14);
  o += `<g transform="translate(80,470)">` + train('a', 5, f, {hi: pr(f, 'element', 0) > 0 && pr(f, 'index', 0) == 0 ? 2 : null}) + `</g>`;
  if (ap > 0) o += POP(760, 200, ap, `<rect x="-300" y="-80" width="600" height="130" rx="26" fill="#fffaf0"/>` + ink('arrc', RC(-300, -80, 600, 130), 1, {c: BLUE, w: 5}) + T(0, 26, 'ARRAY', 110, {f: 'Pop', w: 900, c: BLUE}), -2);
  const ex = 80 + 190 + 2 * 216 + 100;
  const el = pop(f, 'element', 0, 12); if (el > 0) o += POP(ex - 360, 640, el, T(0, 0, 'ELEMENT', 54, {f: 'Pop', w: 900, c: GREEN}) + T(0, 46, 'one coach', 40, {c: '#6b6480'}), -2) + ink('elar', CV([[ex - 260, 610], [ex - 150, 540], [ex - 60, 470]]), pr(f, 'element', 12), {c: GREEN, w: 6});
  const ix = pop(f, 'index', 0, 12); if (ix > 0) o += POP(ex + 330, 650, ix, T(0, 0, 'INDEX', 54, {f: 'Pop', w: 900, c: CHIL}) + T(0, 46, 'the coach number', 40, {c: '#6b6480'}), 2) + ink('ixar', CV([[ex + 240, 620], [ex + 120, 560], [ex + 20, 470]]), pr(f, 'index', 12), {c: CHIL, w: 6});
  const sz = pop(f, 'size', 0, 12); if (sz > 0) o += ink('szbr', PL([[270, 790], [270, 812], [1350, 812], [1350, 790]]), pr(f, 'size', 14), {c: BLUE, w: 6}) + POP(810, 870, sz, T(0, 0, 'SIZE = 5', 62, {f: 'Pop', w: 900, c: BLUE}), -1);
  return o; };
SC.a_computer = f => { let o = '';
  const cp = pop(f, 'code', 0, 14), L1 = 'train = ["Chotu", "Pinky", "Raju", "Mummy", "Baba"]', L2 = 'print(train[3])   # Mummy', L3 = 'print(len(train)) # 5', n = Math.floor(clamp((f - cue('code')) / 80) * 52);
  const l2 = Math.floor(clamp((f - cue('jump')) / 30) * L2.length), l3 = Math.floor(clamp((f - cue('len')) / 24) * L3.length);
  o += card('acode', 90, 140, 1330, 250, cp, C.navy, T(28, 48, 'Python', 28, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + T(28, 110, L1.slice(0, n), 38, {a: 'start', f: 'Mono', c: '#fff'}) + T(28, 166, L2.slice(0, l2), 38, {a: 'start', f: 'Mono', c: pr(f, 'formula', 4) > 0 ? C.captionKeyword : '#fff'}) + T(28, 222, L3.slice(0, l3), 38, {a: 'start', f: 'Mono', c: '#fff'}), {rot: -1, c: PEN});
  const bp = clamp((f - S0) / 20), hit = pr(f, 'formula', 6) > 0;
  for (let i = 0; i < 5; i++) { const x = 110 + i * 236, y = 520, fp = pr(f, 'fill', 10, i * 8), h = i == 3 && hit;
    o += `<g opacity="${clamp(bp * 3)}"><rect x="${x}" y="${y}" width="210" height="120" rx="14" fill="${h ? C.mint : '#fffaf0'}" opacity="${h ? .8 : 1}"/>` + ink('ab' + i, RC(x, y, 210, 120), bp, {w: 4}) + (fp > 0 ? POP(x + 105, y + 78, eb(fp), T(0, 0, NAMES[i], 50, {c: COACH[i] == '#f2b705' ? '#a77f00' : PEN})) : '') +
      T(x + 105, y + 166, 'box ' + (2000 + i), 40, {c: BLUE, f: 'Pop', w: 800}) + T(x + 105, y + 214, '[' + i + ']', 44, {f: 'Mono', c: CHIL}) + `</g>`; }
  const st = pop(f, 'start', 0, 12); if (st > 0 && !hit) o += POP(215, 460, st, T(0, 0, 'start: 2000', 46, {c: BLUE}), -3);
  const fm = pop(f, 'formula', 0, 14); if (fm > 0) o += POP(760, 830, fm, `<rect x="-470" y="-62" width="940" height="100" rx="24" fill="#fffaf0"/>` + ink('fmb', RC(-470, -62, 940, 100), 1, {c: GREEN, w: 5}) + T(0, 12, '2000 + 3 = box 2003 = Mummy', 62, {c: GREEN, f: 'Pop', w: 800}), -1) + ink('fmar', CV([[300, 470], [600, 410], [818, 510]]), pr(f, 'formula', 16), {c: GREEN, w: 7});
  return o; };
function quizGen(qa, qb, opts, ans, ansText) { return f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('aqq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, qa, 56) + T(665, 150, qb, 56), {rot: -1});
  const a = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = i == ans;
    o += card('aopt' + c, x, 380, 400, 230, p, a > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: a > 0 && right ? GREEN : BLUE}) + T(260, 140, t, 100, {f: 'Pop', w: 900}), {rot: i ? 2 : -2}) + (a > 0 && right ? checkMark(x + 360, 400, eb(a)) : ''); });
  const cd = cue('go'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), nn = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260)"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(nn), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (a > 0) { o += POP(755, 700, eb(a), T(0, 0, ansText, 60, {c: GREEN}), -2) + `<g transform="translate(300,900) scale(.5)">` + train('q', 5, f, {}) + `</g>`; }
  return o; }; }
SC.a_quiz = quizGen('Our train has 5 coaches.', 'What is the index of the LAST coach?', [['a', 'A', '5'], ['b', 'B', '4'], ['c', 'C', '0']], 1, 'Start from 0: 0, 1, 2, 3, 4. Last index = 4!');
SC.a_recap = f => { let o = '';
  [['r1', '1', 'Array = elements side by side', BLUE], ['r2', '2', 'Every element has an index from 0', CHIL], ['r3', '3', 'Index = jump there in 1 step', GREEN]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 170 + i * 235;
    o += card('arc' + i, 90, y, 1340, 190, p, '#fffaf0', `<circle cx="100" cy="95" r="58" fill="${col}"/>` + T(100, 128, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 24).map((l, k, a) => T(190, 95 + (k - (a.length - 1) / 2) * 76 + 24, l, 66, {a: 'start'})).join('') + checkMark(1260, 95, pop(f, c, 14, 10)), {rot: i % 2 ? 1.5 : -1.5}); });
  return o; };
SC.a_outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14);
  o += card('atm', 90, 150, 1060, 500, t, '#fffaf0', T(530, 90, 'TOMORROW', 56, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 180, 'Episode 3: Insert and Delete', 80, {c: BLUE}) + T(530, 250, 'A new passenger wants the middle seat', 52) +
    `<g transform="translate(40,440) scale(.56)">` + train('o', 5, f, {nums: 1}) + `</g>` + POP(600, 300, 1, T(0, 0, 'Who moves?', 60, {c: CHIL}), 3), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  const lv = pop(f, 'bye', 0, 14); if (lv > 0) o += POP(1500, 470, lv, T(0, 0, 'DSA LEVEL', 40, {f: 'Pop', w: 800, c: '#6b6480'}) + T(-30, 80, '2', 100, {c: CHIL}) + T(36, 74, '>', 70, {c: '#6b6480'}) + T(104, 80, '3', 100, {c: GREEN}), 2);
  o += POP(620, 790, pop(f, 'bye', 4, 14), T(0, 0, 'See you tomorrow!  Namaste', 76, {c: PEN}), -2);
  return o; };
