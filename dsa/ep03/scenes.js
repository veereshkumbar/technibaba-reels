// Episode 3 scenes (Insert and Delete): a row of numbered train seats; passengers shift. Uses helpers from dsa.js.
const chotuNow = f => { const L = lineAt(f); return L && L.who == 'c' && f >= L.f0 && f <= L.f1; };
const SX = i => 120 + i * 190, SY = 700;
const PCOL = {Chotu: '#e9a23b', Pinky: '#e5626a', Raju: '#7fae5a', Mummy: '#b5394c', Baba: '#5de0b0', Golu: '#5aa9e6', Dadi: '#b48ee0'};
function seats(n, hi, key = 's') { let s = `<rect x="80" y="${SY - 250}" width="${n * 190 + 60}" height="330" rx="26" fill="#e8dcc0" opacity=".6"/>` + ink(key + n + 'coach', RC(80, SY - 250, n * 190 + 60, 330), 1, {w: 3.4});
  for (let i = 0; i < n; i++) { const x = SX(i), h = hi === i;
    s += `<rect x="${x}" y="${SY - 160}" width="170" height="150" rx="18" fill="${h ? '#ffe9a8' : '#c99a62'}" opacity=".9"/><rect x="${x}" y="${SY - 210}" width="170" height="60" rx="14" fill="${h ? '#ffd23f' : '#a8774a'}" opacity=".9"/>` + ink(key + 'st' + i, RC(x, SY - 210, 170, 200), 1, {w: 3}) +
      `<circle cx="${x + 85}" cy="${SY + 46}" r="28" fill="#fffaf0" stroke="${PEN}" stroke-width="3.5"/>` + T(x + 85, SY + 63, String(i), 46, {f: 'Pop', w: 900}); }
  return s; }
function person(name, x, y, mood = 'happy', s = 1) { const c = PCOL[name] || '#999';
  let o = `<g transform="translate(${x},${y}) scale(${s})"><path d="M-38,0 L-34,-70 Q0,-92 34,-70 L38,0Z" fill="${c}" stroke="${PEN}" stroke-width="3.5" stroke-linejoin="round"/><circle cx="0" cy="-112" r="34" fill="${C.skin}" stroke="${PEN}" stroke-width="3.5"/>`;
  if (name == 'Dadi') o += `<path d="M-34,-118 Q0,-170 34,-118 Q20,-140 -34,-118Z" fill="#ddd" stroke="${PEN}" stroke-width="3"/><circle cx="-12" cy="-112" r="9" fill="none" stroke="${PEN}" stroke-width="3"/><circle cx="12" cy="-112" r="9" fill="none" stroke="${PEN}" stroke-width="3"/>`;
  else if (name == 'Baba') o += `<path d="M-30,-104 Q0,-40 30,-104 Q0,-86 -30,-104Z" fill="#1d1f4d"/><circle cx="0" cy="-152" r="12" fill="#1d1f4d"/>`;
  else if (name == 'Mummy' || name == 'Pinky') o += `<path d="M-36,-118 Q0,-162 36,-118 Q16,-136 -36,-118Z" fill="#2b1a14"/>`;
  else if (name == 'Chotu') o += `<path d="M-36,-118 A36,36 0 0 1 36,-118 Z" fill="${C.cap}" stroke="${PEN}" stroke-width="3"/>`;
  else o += `<path d="M-34,-122 Q0,-156 34,-122 Q0,-132 -34,-122Z" fill="#3a2a20"/>`;
  o += mood == 'shock' ? `<circle cx="-12" cy="-110" r="5" fill="${PEN}"/><circle cx="12" cy="-110" r="5" fill="${PEN}"/><ellipse cx="0" cy="-90" rx="7" ry="9" fill="#5a1a22"/>` : `<circle cx="-12" cy="-110" r="4" fill="${PEN}"/><circle cx="12" cy="-110" r="4" fill="${PEN}"/><path d="M-12,-96 Q0,-84 12,-96" fill="none" stroke="${PEN}" stroke-width="3.5" stroke-linecap="round"/>`;
  o += `<rect x="-52" y="-36" width="104" height="34" rx="8" fill="#fffaf0" opacity=".95"/>` + T(0, -10, name, 26, {f: 'Pop', w: 800});
  return o + `</g>`; }
// moves: [name, fromSeat, toSeat, cueName, offset]; returns x for a person at frame f
function seatX(f, name, start, moves) { let s = start; for (const [n, a, b, c, off] of moves) { if (n != name) continue; const u = eo(clamp((f - cue(c) - (off || 0)) / 16)); if (u > 0) s = a + (b - a) * u; } return SX(s) + 85; }
const hop = (f, name, moves) => { for (const [n, a, b, c, off] of moves) if (n == name) { const u = clamp((f - cue(c) - (off || 0)) / 16); if (u > 0 && u < 1) return Math.sin(u * Math.PI) * 50; } return 0; };
SC.i_hook = f => { let o = seats(6, pr(f, 'end', 0) > 0 && f < cue('dadi') ? 5 : pr(f, 'dadi', 0) > 0 ? 1 : null);
  const ppl = ['Chotu', 'Pinky', 'Raju', 'Mummy', 'Baba'];
  ppl.forEach((n, i) => { const p = clamp((f - S0 - 30 - i * 10) / 12); if (p > 0) o += G(0, 0, 1, 0, p, person(n, SX(i) + 85, SY - 30 + (1 - eb(p)) * 40, n == 'Chotu' && chotuNow(f) ? 'shock' : 'happy')); });
  const g = pr(f, 'golu', 26); if (g > 0) o += person('Golu', 1480 - (1480 - SX(5) - 85) * eo(g), SY - 30 - Math.sin(g * Math.PI) * 60);
  if (pop(f, 'end', 0) > 0) o += counter(f, 1040, 120, 'MOVES', 0, pop(f, 'end', 0, 12), GREEN);
  const d = pop(f, 'dadi', 0, 16); if (d > 0) { o += person('Dadi', 1380, 980, 'happy', 1.1 * d) + POP(560, 330, d, T(0, 0, 'Dadi: "I want seat 1!"', 60, {c: CHIL}), -2) + ink('dadarr', CV([[1300, 900], [700, 920], [SX(1) + 85, SY + 84]]), pr(f, 'dadi', 20, 8), {c: CHIL, w: 6}); }
  return o; };
const INS = [['Golu', 5, 6, 'm0'], ['Baba', 4, 5, 'm1'], ['Mummy', 3, 4, 'm2'], ['Raju', 2, 3, 'm3'], ['Pinky', 1, 2, 'm4']];
SC.i_insert = f => { let o = seats(7, pr(f, 'sit', 0) > 0 ? 1 : null), start = {Chotu: 0, Pinky: 1, Raju: 2, Mummy: 3, Baba: 4, Golu: 5};
  const lap = f >= cue('lap') - 6 && f < cue('back') + 10, lapU = clamp((f - cue('push')) / 14);
  Object.keys(start).forEach(n => { o += person(n, seatX(f, n, start[n], INS), SY - 30 - hop(f, n, INS) + (n == 'Pinky' && lap ? 0 : 0), n == 'Pinky' && lap ? 'shock' : 'happy'); });
  if (f >= cue('push') && f < cue('back') + 6) { const u = eo(lapU); o += person('Dadi', 1380 - (1380 - SX(1) - 85) * u, (SY - 70) - Math.sin(u * Math.PI) * 120, 'happy', 1); if (lap) o += POP(SX(1) + 85, SY - 260, pop(f, 'lap', 0), T(0, 0, 'OUCH!', 62, {c: CHIL, f: 'Pop', w: 900}), 8) + ink('lapx', PL([[SX(1) + 20, SY - 190], [SX(1) + 150, SY - 70]]), pr(f, 'lap', 10, 6), {c: CHIL, w: 8}); }
  else if (f >= cue('back') + 6) { const u = eo(clamp((f - cue('sit')) / 18)); o += person('Dadi', u > 0 ? 1380 - (1380 - SX(1) - 85) * u : 1380, u > 0 ? SY - 30 - Math.sin(u * Math.PI) * 80 : 980, 'happy', u > 0 ? 1 : 1.1); }
  if (pr(f, 'back', 0) > 0 && pr(f, 'sit', 0) == 0) o += POP(760, 200, pop(f, 'back', 0), T(0, 0, 'Start from the BACK  \u2192', 58, {c: BLUE}), -2);
  const mv = INS.filter(m => f >= cue(m[3]) + 8).length; if (f >= cue('m0')) o += counter(f, 1040, 110, 'MOVES', mv, pop(f, 'm0', 0, 12), CHIL);
  if (chotuNow(f) && f < cue('lap')) o += bubble(SX(0) + 85, SY - 250, 340, 'Just sit down, Dadi!', 1);
  return o; };
const DEL = [['Mummy', 4, 3, 's1'], ['Baba', 5, 4, 's2'], ['Golu', 6, 5, 's3']];
SC.i_delete = f => { let o = seats(7, pr(f, 'gap', 0) > 0 && f < cue('s1') ? 3 : null), start = {Chotu: 0, Dadi: 1, Pinky: 2, Raju: 3, Mummy: 4, Baba: 5, Golu: 6};
  Object.keys(start).forEach(n => { if (n == 'Raju') { const u = eo(pr(f, 'off', 22)); if (u < 1) o += G(0, 0, 1, 0, 1 - u, person(n, SX(3) + 85, SY - 30 + u * 300, 'happy')); return; }
    o += person(n, seatX(f, n, start[n], DEL), SY - 30 - hop(f, n, DEL)); });
  if (pr(f, 'off', 0) > 0) o += POP(SX(3) + 85, SY + 150, pop(f, 'off', 8), T(0, 0, 'Bye Raju!', 44, {c: '#6b6480'}), 3);
  if (pr(f, 'gap', 0) > 0 && f < cue('s1')) o += POP(SX(3) + 85, SY - 270, pop(f, 'gap', 0), T(0, 0, 'GAP!', 70, {c: CHIL, f: 'Pop', w: 900}), -4);
  if (f >= cue('s1')) o += POP(760, 200, pop(f, 's1', 0), T(0, 0, '\u2190  Shift left', 58, {c: BLUE}), 2) + counter(f, 1040, 110, 'MOVES', DEL.filter(m => f >= cue(m[3]) + 8).length, pop(f, 's1', 0, 12), CHIL);
  return o; };
SC.i_naam = f => { let o = '';
  [['ins', 'INSERT', 'add a passenger', GREEN], ['del', 'DELETE', 'remove a passenger', CHIL], ['shift', 'SHIFT', 'everyone moves over', BLUE]].forEach(([c, t, s, col], i) => { const p = pop(f, c, 0, 14);
    o += card('nc' + i, 90 + i * 450, 150, 410, 260, p, '#fffaf0', T(205, 110, t, 72, {f: 'Pop', w: 900, c: col}) + T(205, 190, s, 44, {c: '#6b6480'}), {rot: i == 1 ? 2 : -2}); });
  const w = pr(f, 'worst', 30); if (pop(f, 'worst', -60) > 0) {
    o += card('endc', 90, 480, 620, 360, pop(f, 'worst', -60, 14), '#eafaf2', T(310, 70, 'At the END', 56, {c: GREEN, f: 'Pop', w: 900}) + T(310, 200, '1 step', 110, {c: GREEN}) + T(310, 290, 'nobody moves', 44, {c: '#6b6480'}), {rot: -1.5});
    o += card('frc', 790, 480, 640, 360, pop(f, 'worst', 0, 14), '#fdecea', T(320, 70, 'At the FRONT', 56, {c: CHIL, f: 'Pop', w: 900}) + T(320, 200, '100 people', 100, {c: CHIL}) + T(320, 290, '= 100 moves', 52, {c: CHIL}) + Array.from({length: 10}, (_, k) => `<circle cx="${70 + k * 56}" cy="330" r="16" fill="${CHIL}" opacity="${clamp(w * 10 - k)}"/>`).join(''), {rot: 1.5}); }
  return o; };
SC.i_computer = f => { let o = '';
  const L = ['seats = ["Chotu", "Pinky", "Raju", "Mummy", "Baba"]', 'seats.append("Golu")      # end: 1 step', 'seats.insert(1, "Dadi")   # shifts 5', 'seats.remove("Raju")      # shifts 3'], cs = ['code', 'app', 'ins', 'rem'];
  const cp = pop(f, 'code', 0, 14);
  o += card('icode', 90, 140, 1330, 330, cp, C.navy, T(28, 48, 'Python', 28, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + L.map((l, i) => { const n = Math.floor(clamp((f - cue(cs[i])) / (i ? 30 : 60)) * l.length); return T(28, 110 + i * 62, l.slice(0, n), 36, {a: 'start', f: 'Mono', c: i && f >= cue(cs[i]) && (i == 3 || f < cue(cs[i + 1] || 'hidden')) ? C.captionKeyword : '#fff'}); }).join(''), {rot: -1, c: PEN});
  const names = f < cue('app') ? ['Chotu', 'Pinky', 'Raju', 'Mummy', 'Baba'] : f < cue('ins') ? ['Chotu', 'Pinky', 'Raju', 'Mummy', 'Baba', 'Golu'] : f < cue('rem') + 50 ? ['Chotu', 'Dadi', 'Pinky', 'Raju', 'Mummy', 'Baba', 'Golu'] : ['Chotu', 'Dadi', 'Pinky', 'Mummy', 'Baba', 'Golu'];
  const bp = clamp((f - S0) / 20);
  names.forEach((n, i) => { const x = 100 + i * 192, y = 560, fresh = (n == 'Golu' && f < cue('ins')) || (n == 'Dadi' && f < cue('rem') + 50);
    o += `<g opacity="${bp}"><rect x="${x}" y="${y}" width="176" height="110" rx="14" fill="${fresh && f >= cue('app') ? C.mint : '#fffaf0'}" opacity="${fresh ? .8 : 1}"/>` + ink('ib' + i, RC(x, y, 176, 110), 1, {w: 4}) + T(x + 88, y + 70, n, n.length > 5 ? 38 : 44) + T(x + 88, y + 156, '[' + i + ']', 40, {f: 'Mono', c: CHIL}) + `</g>`; });
  const h = pop(f, 'hidden', 0, 14); if (h > 0) o += POP(760, 850, h, `<rect x="-470" y="-60" width="940" height="96" rx="24" fill="#fffaf0"/>` + ink('hdn', RC(-470, -60, 940, 96), 1, {c: CHIL, w: 5}) + T(0, 14, 'One line for you, shifting for the computer', 50, {c: CHIL}), -1);
  return o; };
function quizGen(qa, qb, opts, ans, ansText) { return f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('iqq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, qa, 54) + T(665, 150, qb, 54), {rot: -1});
  const a = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = i == ans;
    o += card('iopt' + c, x, 380, 400, 230, p, a > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: a > 0 && right ? GREEN : BLUE}) + T(260, 140, t, 92, {f: 'Pop', w: 900}), {rot: i ? 2 : -2}) + (a > 0 && right ? checkMark(x + 360, 400, eb(a)) : ''); });
  const cd = cue('go'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), nn = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260)"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(nn), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (a > 0) o += POP(755, 720, eb(a), T(0, 0, ansText, 60, {c: GREEN}), -2);
  return o; }; }
SC.i_quiz = quizGen('100 passengers in a row. A new one wants seat 0.', 'How many people must move?', [['a', 'A', '0'], ['b', 'B', '1'], ['c', 'C', '100']], 2, 'All 100 shift right. The front is the slowest!');
SC.i_recap = f => { let o = '';
  [['r1', '1', 'At the end: just 1 step', GREEN], ['r2', '2', 'In the middle: everyone after shifts', BLUE], ['r3', '3', 'At the front: everyone shifts', CHIL]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 170 + i * 235;
    o += card('irc' + i, 90, y, 1340, 190, p, '#fffaf0', `<circle cx="100" cy="95" r="58" fill="${col}"/>` + T(100, 128, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 26).map((l, k, a) => T(190, 95 + (k - (a.length - 1) / 2) * 76 + 24, l, 66, {a: 'start'})).join('') + checkMark(1260, 95, pop(f, c, 14, 10)), {rot: i % 2 ? 1.5 : -1.5}); });
  return o; };
SC.i_outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14), word = 'TECHNIBABA';
  o += card('itm', 90, 150, 1060, 500, t, '#fffaf0', T(530, 90, 'TOMORROW', 56, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 180, 'Episode 4: Strings', 90, {c: BLUE}) + T(530, 250, 'Letters like beads on a necklace', 52) +
    ink('thread', CV([[70, 380], [300, 420], [530, 400], [760, 420], [990, 380]]), clamp(t * 1.2), {c: '#8b7a66', w: 4}) + word.split('').map((ch, i) => { const x = 110 + i * 94, y = 400 + Math.sin(i / 1.6) * 14; return `<circle cx="${x}" cy="${y}" r="38" fill="${COLS[i % COLS.length]}" stroke="${PEN}" stroke-width="3.5" opacity="${clamp(t * 3 - i * .15)}"/>` + T(x, y + 16, ch, 46, {f: 'Pop', w: 900, c: '#fff', x: `opacity="${clamp(t * 3 - i * .15)}"`}); }).join(''), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  const lv = pop(f, 'bye', 0, 14); if (lv > 0) o += POP(1500, 470, lv, T(0, 0, 'DSA LEVEL', 40, {f: 'Pop', w: 800, c: '#6b6480'}) + T(-30, 80, '3', 100, {c: CHIL}) + T(36, 74, '>', 70, {c: '#6b6480'}) + T(104, 80, '4', 100, {c: GREEN}), 2);
  o += POP(620, 790, pop(f, 'bye', 4, 14), T(0, 0, 'See you tomorrow!  Namaste', 76, {c: PEN}), -2);
  return o; };
const COLS = ['#e9a23b', '#5aa9e6', '#7fae5a', '#e5626a', '#b48ee0'];
