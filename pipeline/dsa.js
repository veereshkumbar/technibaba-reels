// DSA series renderer: pencil-sketch lesson canvas + Techni Baba in the bottom-right corner.
// Pure function of the frame number (seekable). Needs: TOKENS, FACE, RIG, makeBaba, rough (roughjs bundle), EP (episode data).
const FPS = EP.fps, W = 1920, H = 1080, C = TOKENS.color;
const PAPER = '#f7f0e0', PAPER2 = '#efe4cb', PEN = '#2b2540', TURM = '#f2b705', CHIL = '#d9381e', GREEN = '#2fae80', BLUE = '#3a6ea5', WOOD = '#c99a62', WOOD2 = '#a8774a', MAROON = '#b5394c';
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const eb = x => { x = clamp(x); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
let CUR = {}, S0 = 0;
const cue = n => CUR[n] !== undefined ? CUR[n] : 1e9;
const pr = (f, n, d = 12, off = 0) => clamp((f - cue(n) - off) / d);          // 0..1 progress after a cue
const pop = (f, n, off = 0, d = 12) => { const p = clamp((f - cue(n) - off) / d); return p <= 0 ? 0 : eb(p); };
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
// ---------- sketch primitives (rough.js paths, cached, drawn in by stroke-dashoffset) ----------
const GEN = rough.generator(), CACHE = {};
const seedOf = k => { let h = 7; for (const c of k) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h) % 9000 + 1; };
function paths(key, make, opt) { if (!CACHE[key]) { const d = make(GEN, Object.assign({seed: seedOf(key), roughness: 1.15, bowing: 1.1, strokeWidth: 3}, opt || {})); CACHE[key] = GEN.toPaths(d).map(x => x.d); } return CACHE[key]; }
function ink(key, make, p = 1, o = {}) { if (p <= 0) return ''; const ds = paths(key, make, o.r);
  return `<g fill="none" stroke="${o.c || PEN}" stroke-width="${o.w || 3.2}" stroke-linecap="round" stroke-linejoin="round">` + ds.map(d => `<path d="${d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="${(1 - clamp(p)).toFixed(4)}"/>`).join('') + `</g>`; }
const RC = (x, y, w, h) => (g, o) => g.rectangle(x, y, w, h, o), EL = (x, y, w, h) => (g, o) => g.ellipse(x, y, w, h, o), LN = (a, b, c, d) => (g, o) => g.line(a, b, c, d, o),
  PL = pts => (g, o) => g.linearPath(pts, o), CV = pts => (g, o) => g.curve(pts, o), PA = d => (g, o) => g.path(d, o);
const T = (x, y, s, size, o = {}) => `<text x="${x}" y="${y}" text-anchor="${o.a || 'middle'}" font-family="${o.f || 'Cav'}" font-weight="${o.w || 700}" font-size="${size}" fill="${o.c || PEN}" ${o.x || ''}>${esc(s)}</text>`;
const G = (x, y, sc, rot, op, inner) => op <= 0 ? '' : `<g transform="translate(${x},${y}) rotate(${rot || 0}) scale(${sc})" opacity="${op}">${inner}</g>`;
const POP = (x, y, p, inner, rot = 0) => p <= 0 ? '' : G(x, y, p, rot * (1 - Math.min(1, p)), clamp(p * 3), inner);
// plain filled card with a sketchy outline
function card(k, x, y, w, h, p, fill, inner, o = {}) { if (p <= 0) return ''; const sc = eb(clamp(p));
  return `<g transform="translate(${x + w / 2},${y + h / 2}) rotate(${(1 - clamp(p)) * (o.rot || -3)}) scale(${sc}) translate(${-w / 2},${-h / 2})" opacity="${clamp(p * 3)}"><rect x="7" y="9" width="${w}" height="${h}" rx="${o.rx || 22}" fill="#000" opacity=".13"/><rect width="${w}" height="${h}" rx="${o.rx || 22}" fill="${fill}"/>${ink(k, RC(0, 0, w, h), 1, {c: o.c || PEN, w: o.w || 3.4})}${inner || ''}</g>`; }
const wrap = (s, n) => { const w = String(s).split(' '), out = ['']; w.forEach(x => { if ((out[out.length - 1] + ' ' + x).trim().length > n) out.push(x); else out[out.length - 1] = (out[out.length - 1] + ' ' + x).trim(); }); return out; };
// ---------- illustrated parts ----------
const JARS = {salt: '#d9d9de', rice: '#f4ecd8', tea: '#7a4a2a', sugar: '#fff4dd', dal: '#e9a23b', jeera: '#a67c52', atta: '#e8d5a8', oil: '#e8c547', poha: '#f1e2a8', besan: '#efc96a', ajwain: '#8d9a5b', turmeric: TURM,
  rajma: '#a33b2e', chana: '#c9a063', moong: '#7fae5a', chilli: CHIL, ghee: '#f3e6a6', sarson: '#c7a41c'};
function jar(id, label, x, y, o = {}) { const p = o.p === undefined ? 1 : o.p; if (p <= 0) return ''; const col = JARS[label] || '#ddd', sc = o.s || 1, k = 'jar' + id, small = label.length > 6;
  let s = `<g transform="translate(${x},${y}) rotate(${o.rot || 0}) scale(${sc})">`;
  if (o.glow) s += `<ellipse cx="0" cy="-50" rx="78" ry="86" fill="${TURM}" opacity="${.45 * o.glow}"/>`;
  s += `<rect x="-35" y="-88" width="74" height="90" rx="12" fill="${col}" opacity=".7"/><rect x="-30" y="-104" width="64" height="20" rx="6" fill="${o.lid || WOOD2}" opacity=".85"/>`;
  s += ink(k + 'b', RC(-38, -90, 76, 92), p) + ink(k + 'l', RC(-32, -106, 64, 18), p);
  s += `<rect x="-31" y="-66" width="62" height="32" rx="4" fill="#fffaf0" opacity="${p}"/>` + (p > .6 ? T(0, -43, label, small ? 19 : 23, {w: 700}) : '');
  if (o.mark == 'x') s += `<path d="M-30,-86 L30,-6 M30,-86 L-30,-6" stroke="${CHIL}" stroke-width="7" stroke-linecap="round" opacity=".9"/>`;
  if (o.mark == 'ok') s += `<circle cx="30" cy="-84" r="22" fill="${GREEN}" stroke="${PEN}" stroke-width="3.5"/><path d="M19,-84 l8,9 l15,-18" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
  return s + `</g>`; }
// shelf unit (local coords = scene coords at scale 1): 3 shelves, each with its jars
const SHELVES = [{name: 'PULSES', y: 330, jars: ['dal', 'rajma', 'chana', 'moong']}, {name: 'SPICES', y: 500, jars: ['salt', 'turmeric', 'chilli', 'jeera']}, {name: 'OILS', y: 670, jars: ['oil', 'ghee', 'sarson']}];
const JX = i => 345 + i * 190;
function shelfUnit(f, p, o = {}) { if (p <= 0) return ''; let s = '';
  s += `<rect x="220" y="200" width="880" height="500" fill="${WOOD}" opacity=".16"/>` + ink('unit', RC(220, 200, 880, 512), p, {w: 3.6});
  SHELVES.forEach((sh, r) => { const pp = clamp(p * 1.4 - r * .15);
    s += `<rect x="220" y="${sh.y}" width="880" height="20" fill="${WOOD}" opacity=".8"/>` + ink('plank' + r, RC(220, sh.y, 880, 20), pp);
    sh.jars.forEach((j, i) => { if (o.skip && o.skip == j) return; s += jar('s' + r + i, j, JX(i), sh.y, {p: clamp(p * 1.6 - .4 - i * .08), glow: j == 'turmeric' ? (o.glow || 0) : 0}); }); });
  return s; }
function sign(k, x, y, label, p) { if (p <= 0) return ''; return POP(x, y, eb(p), `<rect x="-90" y="-34" width="180" height="68" rx="10" fill="${WOOD}" opacity=".9"/>` + ink(k, RC(-90, -34, 180, 68), 1) + `<path d="M-60,-34 L-60,-62 M60,-34 L60,-62" stroke="${PEN}" stroke-width="3"/>` + T(0, 12, label, 38, {f: 'Pop', w: 800, c: '#fff8e8'}), -3); }
function mummy(f, x, y, mood = 'happy', s = 1) { const bob = Math.sin(f / 9) * 2, ang = mood == 'angry';
  let o = `<g transform="translate(${x},${y + bob}) scale(${s})">`;
  o += `<path d="M-46,-150 L46,-150 L74,0 L-74,0Z" fill="${MAROON}" opacity=".85"/><path d="M-46,-150 L46,-150 L74,0 L-74,0Z" fill="none" stroke="${PEN}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-20,-150 L60,-30" stroke="#f3d27a" stroke-width="12" opacity=".8"/>`;
  o += `<circle cx="0" cy="-190" r="36" fill="${C.skin}" stroke="${PEN}" stroke-width="3.5"/><circle cx="-4" cy="-236" r="17" fill="#2b1a14" stroke="${PEN}" stroke-width="3"/><path d="M-36,-196 Q0,-250 36,-196 Q10,-214 -36,-196Z" fill="#2b1a14"/><circle cx="0" cy="-208" r="4" fill="${CHIL}"/>`;
  o += `<circle cx="-13" cy="-192" r="3.6" fill="${PEN}"/><circle cx="13" cy="-192" r="3.6" fill="${PEN}"/>`;
  o += ang ? `<path d="M-22,-204 L-6,-198 M22,-204 L6,-198" stroke="${PEN}" stroke-width="4" stroke-linecap="round"/><path d="M-12,-170 Q0,-178 12,-170" fill="none" stroke="${PEN}" stroke-width="3.5" stroke-linecap="round"/>` : `<path d="M-12,-174 Q0,-164 12,-174" fill="none" stroke="${PEN}" stroke-width="3.5" stroke-linecap="round"/>`;
  o += `<path d="M-46,-140 L-78,-96" stroke="${PEN}" stroke-width="9" stroke-linecap="round"/><path d="M46,-140 L${mood == 'ask' ? 86 : 74},${mood == 'ask' ? -110 : -90}" stroke="${PEN}" stroke-width="9" stroke-linecap="round"/>`;
  if (ang) for (let k = 0; k < 3; k++) o += `<path d="M${-34 + k * 34},-262 q6,-22 0,-34" fill="none" stroke="${CHIL}" stroke-width="5" stroke-linecap="round" opacity="${.5 + .5 * Math.sin(f / 4 + k)}"/>`;
  return o + `</g>`; }
function chotu(f, x, y, mood = 'happy', s = 1, jarLabel) { const bob = Math.sin(f / 7 + 1) * 3;
  let o = `<g transform="translate(${x},${y + bob}) scale(${s})">`;
  o += `<path d="M-14,-52 L-14,-4 M14,-52 L14,-4" stroke="${C.friendPants}" stroke-width="14" stroke-linecap="round"/><ellipse cx="-16" cy="0" rx="18" ry="8" fill="${PEN}"/><ellipse cx="16" cy="0" rx="18" ry="8" fill="${PEN}"/>`;
  o += `<path d="M-34,-132 L34,-132 L28,-48 L-28,-48Z" fill="${C.friendTop}" stroke="${PEN}" stroke-width="3.5" stroke-linejoin="round"/><path d="M-34,-120 L-60,-76 M34,-120 L${jarLabel ? 56 : 58},${jarLabel ? -150 : -74}" stroke="${PEN}" stroke-width="9" stroke-linecap="round"/>`;
  o += `<circle cx="0" cy="-166" r="34" fill="${C.skin}" stroke="${PEN}" stroke-width="3.5"/><path d="M-36,-170 A36,36 0 0 1 36,-170 Z" fill="${C.cap}" stroke="${PEN}" stroke-width="3.5"/><path d="M20,-172 L62,-166" stroke="${PEN}" stroke-width="8" stroke-linecap="round"/>`;
  o += mood == 'shock' ? `<circle cx="-12" cy="-162" r="6" fill="#fff" stroke="${PEN}" stroke-width="3"/><circle cx="12" cy="-162" r="6" fill="#fff" stroke="${PEN}" stroke-width="3"/><ellipse cx="0" cy="-142" rx="7" ry="10" fill="#5a1a22"/><path d="M40,-190 q8,12 0,22" fill="#7ec8ff" stroke="${PEN}" stroke-width="2"/>`
    : mood == 'confused' ? `<circle cx="-12" cy="-162" r="4" fill="${PEN}"/><circle cx="12" cy="-162" r="4" fill="${PEN}"/><path d="M-12,-142 q6,-8 12,0 q6,8 12,0" fill="none" stroke="${PEN}" stroke-width="3.5" stroke-linecap="round"/>`
    : `<circle cx="-12" cy="-162" r="4" fill="${PEN}"/><circle cx="12" cy="-162" r="4" fill="${PEN}"/><path d="M-14,-148 Q0,-132 14,-148" fill="#5a1a22" stroke="${PEN}" stroke-width="3" stroke-linejoin="round"/>`;
  o += `<text x="0" y="-190" font-family="Cav" font-weight="700" font-size="1" fill="none"> </text>`;
  o += `<rect x="-38" y="-118" width="76" height="26" rx="6" fill="#fffaf0" opacity=".9"/>` + T(0, -99, 'CHOTU', 20, {f: 'Pop', w: 800});
  return o + `</g>`; }
function bubble(x, y, w, text, p, tail = 'down', who = 'c') { if (p <= 0) return ''; const ls = wrap(text, Math.floor(w / 17)), h = 36 + ls.length * 44, tx = tail == 'down' ? 0 : 0;
  return POP(x, y, p, `<rect x="${-w / 2}" y="${-h}" width="${w}" height="${h}" rx="26" fill="#fff"/>` + ink('bub' + text, RC(-w / 2, -h, w, h), 1) + `<path d="M-14,0 L8,${22} L14,0Z" fill="#fff" stroke="${PEN}" stroke-width="3" stroke-linejoin="round" transform="translate(${who == 'm' ? -20 : 20},0)"/>` + ls.map((l, i) => T(0, -h + 56 + i * 44, l, 40)).join(''), -2); }
function counter(f, x, y, label, val, p, col = CHIL) { if (p <= 0) return ''; return card('cnt' + x + label, x, y, 440, 220, p, '#fffaf0', T(220, 56, label, 38, {f: 'Pop', w: 800, c: '#6b6480'}) + T(220, 176, String(val), 124, {c: col, w: 700}), {rot: 2}); }
const checkMark = (x, y, p, col = GREEN) => p <= 0 ? '' : POP(x, y, p, `<circle r="26" fill="${col}" stroke="${PEN}" stroke-width="3.5"/><path d="M-12,1 l9,10 l17,-21" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>`);
const floorLine = (p, y = 852) => ink('floor' + y, PL([[60, y], [420, y + 4], [900, y - 3], [1460, y + 2]]), p, {w: 3, c: '#8b7a66'});
// ---------- the scenes ----------
const HEAP = (() => { const out = [], rows = [[5, 800], [4, 712], [3, 624]], names = ['salt', 'rice', 'tea', 'sugar', 'dal', 'jeera', 'atta', 'oil', 'poha', 'besan', 'ajwain', 'turmeric']; let k = 0;
  rows.forEach(([n, y]) => { for (let i = 0; i < n; i++) { const r = ((k * 37) % 21 - 10), dx = ((k * 53) % 17 - 8); out.push({label: names[k], x: 560 + (i - (n - 1) / 2) * 112 + dx, y: y + ((k * 29) % 9 - 4), rot: r * 1.5}); k++; } }); return out; })();
const SC = {};
SC.hook = f => { let o = floorLine(clamp((f - S0) / 20));
  const shelfP = pr(f, 'shelf', 26), heapP = cue('heap') < 1e8 ? pr(f, 'heap', 8) : 0, glow = pr(f, 'five', 10) * (1 - heapP);
  if (shelfP > 0 && heapP < 1) o += `<g transform="translate(330,152) scale(.8)" opacity="${1 - heapP}">${shelfUnit(f, shelfP, {glow})}</g>`;
  if (heapP > 0) HEAP.forEach((j, i) => { const dp = clamp((f - cue('heap') - i * 2) / 16); o += jar('h' + i, j.label, j.x + 130, 870 - (1 - eb(dp)) * 560 - (870 - j.y) * 0.9 - 0, {rot: j.rot * eb(dp), p: dp > 0 ? 1 : 0, s: .9}); });
  const angry = pr(f, 'angry', 6) > 0;
  o += mummy(f, 200, 850, angry ? 'angry' : 'happy', 1.15) + bubble(250, 540, 360, 'Beta, bring me the turmeric!', pop(f, 'mummy', 0) * (angry ? 0 : 1), 'down', 'm');
  const five = pop(f, 'five', 0) * (heapP > 0 ? 0 : 1);
  o += chotu(f, 1290, 850, angry ? 'shock' : heapP > 0 ? 'confused' : 'happy', 1.15) + bubble(1240, 610, 380, 'Five seconds, Baba!', five) + bubble(1250, 610, 400, 'Ten minutes?! Mummy will shout!', pop(f, 'angry', -20) * (pr(f, 'dsa', 4) > 0 ? 0 : 1));
  const d = pr(f, 'dsa', 14); if (d > 0) o += POP(760, 330, eb(d), `<rect x="-400" y="-84" width="800" height="150" rx="30" fill="#fffaf0"/>` + ink('dsabox', RC(-400, -84, 800, 150), 1, {c: GREEN, w: 5}) + T(0, 0, 'Same kitchen. Same jars.', 62) + T(0, 52, 'Only the ARRANGEMENT changed!', 56, {c: CHIL}), -2);
  return o; };
SC.promise = f => { let o = '';
  const t = pop(f, 'title', 0, 16); o += POP(560, 420, t, T(0, 0, 'DSA', 330, {f: 'Pop', w: 900, c: PEN}) + ink('dsaul', PL([[-300, 40], [0, 56], [300, 36]]), clamp(t * 1.2), {c: TURM, w: 14}), -3);
  o += POP(560, 540, pop(f, 'title', 14, 14), T(0, 0, 'Data Structures & Algorithms', 66, {c: BLUE}));
  o += POP(560, 640, pop(f, 'grader', 0, 14), `<rect x="-380" y="-52" width="760" height="86" rx="43" fill="${C.mint}" opacity=".35"/>` + ink('grader', RC(-380, -52, 760, 86), 1, {c: GREEN}) + T(0, 14, 'So easy, a 5th grader can follow', 52));
  [['insta', 'Instagram', 250, '#d6249f'], ['google', 'Google', 560, BLUE], ['zomato', 'Zomato', 870, CHIL]].forEach(([c, n, x, col]) => { const p = pop(f, c, 0, 12);
    o += POP(x, 770, p, `<circle r="64" fill="${col}" opacity=".18"/>` + ink('app' + n, EL(0, 0, 130, 130), 1, {c: col}) + T(0, 14, n[0], 70, {c: col, f: 'Pop', w: 900}) + T(0, 112, n, 40) + T(0, 156, 'a big kitchen', 30, {c: '#6b6480'}), -4); });
  return o; };
SC.messy = f => { let o = floorLine(clamp((f - S0) / 14), 868);
  HEAP.forEach((j, i) => { const dp = clamp((f - cue('jars') - i * 3) / 16); if (dp <= 0 && cue('jars') < 1e8) return; const idx = checked(f), isT = j.label == 'turmeric', mk = i < idx && !(isT) ? 'x' : (isT && f >= cue('found') ? 'ok' : null);
    o += jar('m' + i, j.label, j.x, 880 - (1 - eb(dp)) * 560 - (880 - j.y) * 1 + (870 - 880) * 0, {rot: j.rot * eb(dp), p: 1, s: 1.12, mark: mk, glow: isT && f >= cue('found') ? clamp((f - cue('found')) / 10) : 0}); });
  const st = cue('start'), fd = cue('found'); if (f >= st && f < fd + 10) { const n = checked(f), j = HEAP[Math.min(11, Math.max(0, n < 12 ? n : 11))]; const hov = f < fd ? j : HEAP[11];
    o += `<g transform="translate(${hov.x + 38},${hov.y - 70})"><circle r="52" fill="none" stroke="${BLUE}" stroke-width="7"/><path d="M36,36 L78,80" stroke="${BLUE}" stroke-width="12" stroke-linecap="round"/></g>`; }
  o += counter(f, 1250, 150, 'STEPS', checked(f) >= 12 && f >= cue('found') ? 12 : Math.min(11, checked(f)) + (f >= st ? 1 : 0) * (checked(f) >= 12 ? 0 : 0) , pop(f, 'jars', 6, 14) || (f >= 0 ? 0 : 0), CHIL).replace(/$/, '');
  if (f >= cue('found')) o += POP(1530, 470, pop(f, 'found', 4), T(0, 0, 'Found it! Last jar!', 54, {c: GREEN}), 3);
  const h = pop(f, 'hundred', 0, 14); o += POP(1250, 470 + 0, 0, '');
  if (h > 0) o += card('hund', 1190, 410, 640, 230, h, '#fff7e0', T(320, 78, '100 jars', 78, {c: PEN}) + T(320, 148, '= up to 100 steps', 64, {c: CHIL}) + `<path d="M120,190 L120,160 M105,176 L120,160 L135,176" stroke="${CHIL}" stroke-width="6" fill="none" stroke-linecap="round"/>` + T(320, 206, 'More jars, more steps', 40, {c: '#6b6480'}), {rot: 2});
  return o; };
function checked(f) { const st = cue('start'), fd = cue('found'); if (f < st) return 0; if (f >= fd) return 12; return Math.min(11, Math.floor((f - st) / (fd - st) * 12)); }
SC.shelf = f => { let o = '';
  const sp = pr(f, 'spices', 1) * 0 + clamp((f - S0 - 4) / 26); o += shelfUnit(f, sp, {glow: pr(f, 'find', 10)});
  o += sign('sg0', 130, SHELVES[1].y - 60, 'SPICES', pr(f, 'spices', 10)) + sign('sg1', 130, SHELVES[0].y - 60, 'PULSES', pr(f, 'pulses', 10)) + sign('sg2', 130, SHELVES[2].y - 60, 'OILS', pr(f, 'oils', 10));
  const fp = pr(f, 'find', 14);
  if (fp > 0) { o += ink('rcirc', EL(JX(1), SHELVES[1].y - 52, 120, 130), fp, {c: CHIL, w: 5}) + ink('rarr', PL([[JX(1) + 150, SHELVES[1].y - 190], [JX(1) + 60, SHELVES[1].y - 118]]), pr(f, 'find', 10, 8), {c: CHIL, w: 5}) + POP(JX(1) + 250, SHELVES[1].y - 210, pop(f, 'find', 6), T(0, 0, 'turmeric!', 50, {c: CHIL}), 3);
    o += counter(f, 1230, 170, 'STEPS', 1, pop(f, 'find', 8, 12), GREEN); }
  const v = pop(f, 'versus', 4, 14); if (v > 0) o += card('vs', 1190, 430, 650, 150, v, '#fff7e0', T(170, 62, 'Heap', 54, {c: CHIL}) + T(170, 118, '12 steps', 52) + T(325, 92, 'vs', 40, {c: '#6b6480'}) + T(480, 62, 'Shelf', 54, {c: GREEN}) + T(480, 118, '1 step', 52), {rot: -2});
  return o; };
SC.play = f => { let o = floorLine(clamp((f - S0) / 14));
  const sp = clamp((f - S0) / 24); o += `<g transform="translate(280,170) scale(.86)">${shelfUnit(f, sp, {skip: 'chilli'})}</g>`;
  const spots = [[560, 330 * .86 + 170 - 4], [410, 670 * .86 + 170], [820, 852], [660, 500 * .86 + 170]], a = cue('anywhere'), t = f - a, seg = Math.floor(t / 34);
  let jx = 150, jy = 850 - 50, show = pop(f, 'chilli', 0, 10);
  if (f >= a) { const i = clamp(seg, 0, 3), from = i == 0 ? [150, 790] : spots[i - 1], to = spots[i], u = eo(clamp((t - i * 34) / 26)); jx = from[0] + (to[0] - from[0]) * u; jy = from[1] + (to[1] - from[1]) * u - Math.sin(u * Math.PI) * 120; }
  if (show > 0) o += jar('new', 'chilli', jx, jy, {rot: f >= a ? Math.sin(t / 5) * 10 : 0, s: .9}) + (f < a + 40 ? POP(jx + 70, jy - 120, show, T(0, 0, 'NEW!', 40, {c: CHIL}), 6) : '');
  if (f >= a + 60) for (let i = 0; i < 3; i++) o += POP(spots[i][0] + 30, spots[i][1] - 150 - i * 4, pop(f, 'anywhere', 40 + i * 14), T(0, 0, '?', 60, {c: CHIL}), i * 5 - 5);
  o += chotu(f, 170, 852, pr(f, 'meter', 4) > 0 ? 'shock' : f >= a ? 'confused' : 'happy', 1.1) + bubble(150, 590, 330, 'Anywhere there is space!', pop(f, 'anywhere', 0) * (pr(f, 'meter', 4) > 0 ? 0 : 1));
  const m = pr(f, 'meter', 24), mp = pop(f, 'meter', 0, 12);
  if (mp > 0) { const cx = 1520, cy = 400, ang = -90 + 160 * eo(m) + Math.sin(f / 3) * 3 * m;
    o += card('gm', 1190, 130, 650, 380, mp, '#fffaf0', T(325, 66, 'GALTI METER', 52, {f: 'Pop', w: 800, c: '#6b6480'}) + `<g transform="translate(330,300)"><path d="M-220,0 A220,220 0 0 1 -75,-207" fill="none" stroke="${GREEN}" stroke-width="40"/><path d="M-75,-207 A220,220 0 0 1 75,-207" fill="none" stroke="${TURM}" stroke-width="40"/><path d="M75,-207 A220,220 0 0 1 220,0" fill="none" stroke="${CHIL}" stroke-width="40"/><g transform="rotate(${ang})"><path d="M-10,0 L0,-190 L10,0Z" fill="${PEN}"/></g><circle r="18" fill="${PEN}"/></g>` + (m > .4 ? T(325, 360, 'BEEP! BEEP!', 40, {c: CHIL, x: `opacity="${.5 + .5 * Math.sin(f / 2)}"`}) : ''), {rot: 2}); }
  const l = pop(f, 'lost', 0, 14); if (l > 0) o += card('lostc', 1190, 540, 340, 70, 0, '#fff', '') + POP(790, 140, l, T(0, 0, 'Store it in a SMART way!', 62, {c: GREEN}), -2);
  return o; };
SC.naam = f => { let o = '';
  const d = pop(f, 'ds', 0, 14), s2 = pr(f, 'shelf2', 12);
  o += card('c1', 90, 150, 640, 410, d, '#fffaf0', T(320, 70, 'DATA STRUCTURE', 56, {f: 'Pop', w: 800, c: BLUE}) + T(320, 130, 'a smart way to arrange things', 42, {c: '#6b6480'}) + `<g transform="translate(320,330) scale(.5) translate(-660,-420)">${shelfUnit(f, clamp((f - cue('ds')) / 24), {})}</g>` + (s2 > 0 ? POP(500, 400, eb(s2), T(0, 0, '= the shelf', 52, {c: CHIL}), 4) : ''), {rot: -2});
  const a = pop(f, 'algo', 0, 14), mg = pr(f, 'maggi', 10);
  o += card('c2', 770, 150, 640, 410, a, '#fffaf0', T(320, 70, 'ALGORITHM', 56, {f: 'Pop', w: 800, c: CHIL}) + T(320, 130, 'steps to find, add or remove', 42, {c: '#6b6480'}) + (mg > 0 ? ['Maggi recipe:', '1. Boil water', '2. Add masala', '3. Cook 2 minutes'].map((t, i) => G(80, 210 + i * 62, 1, 0, clamp((f - cue('maggi') - i * 14) / 8), T(0, 0, t, i ? 50 : 44, {a: 'start', c: i ? PEN : '#6b6480'}) + (i ? `<path d="M${420 + 0},-12 l10,12 l22,-26" transform="translate(40,0)" fill="none" stroke="${GREEN}" stroke-width="7" stroke-linecap="round" opacity="${clamp((f - cue('maggi') - i * 14 - 10) / 6)}"/>` : ''))).join('') : ''), {rot: 2});
  const e = pop(f, 'plus', 0, 14); if (e > 0) { const dsa = pop(f, 'dsa', 0, 14);
    o += POP(750, 740, e, T(-300, 0, 'Shelf', 90, {c: BLUE}) + T(-130, 0, '+', 100, {c: '#6b6480'}) + T(60, 0, 'Steps', 90, {c: CHIL}) + (dsa > 0 ? T(240, 0, '=', 100, {c: '#6b6480'}) + POP(400, 0, dsa, T(0, 0, 'DSA', 150, {f: 'Pop', w: 900}) + ink('dsa2', PL([[-130, 30], [0, 42], [130, 28]]), 1, {c: TURM, w: 12}), 4) : ''), -2); }
  return o; };
SC.computer = f => { let o = '';
  const cp = pop(f, 'code', 0, 14), n = Math.floor(clamp((f - cue('code')) / 70) * 72);
  const L1 = 'spices = ["salt", "turmeric", "chilli"]', L2 = 'print(spices[1])   # turmeric', hl = pr(f, 'jump', 6);
  o += card('code', 90, 150, 1000, 270, cp, C.navy, T(30, 52, 'Python', 30, {a: 'start', f: 'Pop', w: 800, c: C.mint}) + T(30, 122, L1.slice(0, Math.min(L1.length, n)), 34, {a: 'start', f: 'Mono', c: '#fff'}) + T(30, 200, L2.slice(0, Math.max(0, n - L1.length - 4)), 34, {a: 'start', f: 'Mono', c: hl > 0 ? C.captionKeyword : '#fff'}), {rot: -2, c: PEN});
  const bp = pop(f, 'boxes', 0, 16);
  for (let i = 0; i < 6; i++) { const x = 100 + i * 200, y = 560, q = clamp(bp * 1.5 - i * .1), vals = ['salt', 'turmeric', 'chilli'], fp = i < 3 ? pr(f, 'fill' + i, 10) : 0, hit = i == 1 && hl > 0;
    if (q <= 0) continue; o += `<g opacity="${clamp(q * 3)}"><rect x="${x}" y="${y}" width="176" height="120" rx="14" fill="${hit ? C.mint : '#fffaf0'}" opacity="${hit ? .6 : 1}"/>` + ink('mb' + i, RC(x, y, 176, 120), q, {w: 4}) + T(x + 88, y + 156, String(i), 62, {c: BLUE}) + (fp > 0 ? POP(x + 88, y + 76, eb(fp), T(0, 0, vals[i], vals[i].length > 6 ? 38 : 46, {c: i == 1 ? '#a77f00' : PEN})) : '') + `</g>`; }
  const mp = pop(f, 'million', 0, 14); if (mp > 0) o += POP(1310, 640, mp, T(0, 0, '... a million boxes', 46, {c: CHIL, a: 'start'}), 2);
  // walking pointer vs jump
  const w0 = cue('walk'), j0 = cue('jump');
  if (f >= w0 && f < j0) { const k = Math.min(5, Math.floor((f - w0) / 12)); o += `<path d="M${188 + k * 200},505 l-24,-40 l48,0Z" fill="${BLUE}" stroke="${PEN}" stroke-width="3.5"/>` + POP(1330, 250, pop(f, 'walk', 30), T(0, 0, 'box by box... so slow!', 54, {c: CHIL}), 3); }
  if (f >= j0) { const u = eo((f - j0) / 18); o += ink('jarc', CV([[560, 480], [520, 480 - 90], [390, 470]]), u, {c: GREEN, w: 7}) + `<path d="M${388 + (1 - u) * 80},${468} l22,-26 l6,34Z" fill="${GREEN}" opacity="${u}"/>` + POP(1330, 230, pop(f, 'jump', 8), T(0, 0, 'Jump straight to box 1!', 56, {c: GREEN}), -3) + POP(1330, 310, pop(f, 'jump', 20), T(0, 0, '1 step', 70, {c: GREEN}), 2); }
  return o; };
SC.quiz = f => { let o = '';
  const q = pop(f, 'q', 0, 14); o += card('qq', 90, 140, 1330, 190, q, '#fffaf0', T(665, 80, 'A heap of 100 jars. In the worst case,', 60) + T(665, 150, 'how many jars to check for turmeric?', 60), {rot: -1});
  const opts = [['a', 'A', '1 jar'], ['b', 'B', '50 jars'], ['c', 'C', '100 jars']], ans = pr(f, 'answer', 10);
  opts.forEach(([c, L, t], i) => { const x = 90 + i * 450, p = pop(f, c, 0, 12), right = c == 'c';
    o += card('opt' + c, x, 380, 400, 230, p, ans > 0 ? (right ? '#c8f5e0' : '#f1e9dd') : '#fff', T(70, 110, L, 110, {f: 'Pop', w: 900, c: ans > 0 && right ? GREEN : BLUE}) + T(250, 130, t, 64), {rot: i ? 2 : -2}) + (ans > 0 && right ? checkMark(x + 360, 400, eb(ans)) : ''); });
  const cd = cue('go') < 1e8 ? cue('go') : cue('answer'), s = (f - cd) / FPS;
  if (f >= cd && f < cue('answer')) { const left = Math.max(0, 5 - s), n = Math.ceil(left), pu = 1 + .1 * Math.sin(left * Math.PI * 2);
    o += `<g transform="translate(1640,260) scale(${1})"><circle r="104" fill="#fffaf0" stroke="${PEN}" stroke-width="5"/><circle r="104" fill="none" stroke="${CHIL}" stroke-width="16" stroke-dasharray="${(left / 5) * 653} 653" transform="rotate(-90)" stroke-linecap="round"/>` + T(0, 38, String(n), 118 * pu, {c: CHIL, f: 'Pop', w: 900}) + `</g>`; }
  if (ans > 0) o += POP(755, 740, eb(ans), T(0, 0, 'Worst case: the turmeric is the LAST jar!', 62, {c: GREEN}), -2);
  return o; };
SC.recap = f => { let o = '';
  [['r1', '1', 'Arrangement decides how fast you find', BLUE], ['r2', '2', 'Smart arrangement = Data Structure', CHIL], ['r3', '3', 'Steps to use it = Algorithm', GREEN]].forEach(([c, n, t, col], i) => { const p = pop(f, c, 0, 12), y = 170 + i * 235;
    o += card('rc' + i, 90, y, 1340, 190, p, '#fffaf0', `<circle cx="100" cy="95" r="58" fill="${col}"/>` + T(100, 128, n, 92, {c: '#fff', f: 'Pop', w: 900}) + wrap(t, 24).map((l, k, a) => T(190, 95 + (k - (a.length - 1) / 2) * 76 + 24, l, 66, {a: 'start'})).join('') + checkMark(1260, 95, pop(f, c, 14, 10)), {rot: i % 2 ? 1.5 : -1.5}); });
  return o; };
SC.practice = f => { let o = '';
  const cp = pop(f, 'card', -10, 14); o += card('pc', 90, 140, 1340, 690, cp, '#fffaf0', T(60, 90, 'HOMEWORK', 62, {a: 'start', f: 'Pop', w: 900, c: CHIL}) + T(1280, 88, 'LeetCode, easiest first', 46, {a: 'end', c: '#6b6480'}) + ink('hwul', PL([[60, 112], [330, 120], [560, 110]]), 1, {c: TURM, w: 8}), {rot: -1});
  EP.links.forEach((L, i) => { const p = pop(f, 'p' + (i + 1), 0, 12), y = 260 + i * 170;
    o += card('lk' + i, 150, y, 1220, 140, p, '#fff', `<rect x="26" y="44" width="52" height="52" rx="8" fill="#fffaf0" stroke="${PEN}" stroke-width="4"/>` + T(160, 90, '#' + L.n, 52, {a: 'start', c: '#6b6480', f: 'Pop', w: 800}) + (L.title.length > 24 ? wrap(L.title, 22).slice(0, 2).map((l, k) => T(350, 62 + k * 46, l, 46, {a: 'start'})).join('') : T(350, 94, L.title, 66, {a: 'start'})) + `<rect x="1000" y="38" width="170" height="64" rx="32" fill="${GREEN}" opacity=".25"/>` + T(1085, 84, L.level, 44, {c: GREEN}), {rot: i % 2 ? 1 : -1}); });
  const a = pop(f, 'p3', 40, 14); if (a > 0) o += POP(560, 905, a, T(0, 0, 'Links are in the description, just below this video', 48, {c: CHIL}) + `<path d="M-420,-30 q-30,40 -4,70" fill="none" stroke="${CHIL}" stroke-width="6" stroke-linecap="round"/>`, -1);
  return o; };
SC.outro = f => { let o = '';
  const t = pop(f, 'tomorrow', 0, 14);
  o += card('tm', 90, 150, 1060, 480, t, '#fffaf0', T(530, 90, 'TOMORROW', 56, {f: 'Pop', w: 800, c: '#6b6480'}) + T(530, 190, 'Episode 1: Memory', 96, {c: BLUE}) + T(530, 260, "Inside the computer's kitchen", 56) +
    [0, 1, 2, 3, 4].map(i => `<rect x="${100 + i * 180}" y="320" width="150" height="100" rx="12" fill="${C.mint}" opacity=".25"/>` + ink('om' + i, RC(100 + i * 180, 320, 150, 100), clamp(t * 1.4 - i * .1), {w: 4}) + T(175 + i * 180, 392, '?', 76, {c: CHIL})).join('') + T(530, 460, 'What if the boxes had no numbers?', 52, {c: CHIL}), {rot: -1.5});
  const sb = pop(f, 'sub', 0, 12), click = clamp((f - cue('sub') - 16) / 6), pressed = click > 0 && click < 1 ? 0.94 : 1;
  if (sb > 0) o += POP(1500, 250, sb * pressed, `<rect x="-250" y="-70" width="500" height="140" rx="30" fill="${click >= 1 ? '#7a7a8c' : CHIL}" stroke="${PEN}" stroke-width="5"/><path d="M-170,-34 L-110,0 L-170,34Z" fill="#fff"/>` + T(60, 22, click >= 1 ? 'SUBSCRIBED' : 'SUBSCRIBE', click >= 1 ? 44 : 52, {f: 'Pop', w: 900, c: '#fff'}), 3);
  if (sb > 0) o += `<path d="M${1560 + (1 - eo(clamp((f - cue('sub') - 6) / 10))) * 120},${300 + (1 - eo(clamp((f - cue('sub') - 6) / 10))) * 90} l0,46 l12,-10 l10,22 l8,-4 l-10,-22 l16,0Z" fill="#fff" stroke="${PEN}" stroke-width="3.5" stroke-linejoin="round"/>`;
  const lv = pop(f, 'bye', 0, 14); if (lv > 0) o += POP(1500, 470, lv, T(0, 0, 'DSA LEVEL', 40, {f: 'Pop', w: 800, c: '#6b6480'}) + T(-30, 80, '0', 100, {c: CHIL}) + T(36, 74, '>', 70, {c: '#6b6480'}) + T(104, 80, '1', 100, {c: GREEN}), 2);
  o += POP(620, 760, pop(f, 'bye', 4, 14), T(0, 0, 'See you tomorrow!  Namaste', 76, {c: PEN}), -2);
  return o; };
// ---------- frame ----------
const BABA = makeBaba(); (function () { EP.lines.forEach(L => { const f0 = L.f0;
  if (L.who == 'b') { BABA.pose(L.pose, Math.max(0, f0 - 3), {big: !!L.big}); BABA.express(L.expr, Math.max(0, f0 - 2), {big: !!L.big});
    if (L.f1 - L.f0 > 150) { BABA.pose(L.pose2 || (L.pose == 'talk' ? 'explain' : 'talk'), L.f0 + Math.floor((L.f1 - L.f0) * .55)); }
    L.words.forEach(([w, a, b]) => { const vs = RIG.wordVisemes(w), n = vs.length, span = Math.max(1, b - a); for (let f = a; f < Math.max(a + 1, b - 1); f++) BABA.say(vs[Math.min(n - 1, Math.floor((f - a) / span * n))], f); }); }
  else { BABA.pose('idle', f0); BABA.express(L.react || 'happy', f0 + 6); } }); })();
const lineAt = f => { for (const L of EP.lines) if (f >= L.f0 - 4 && f <= L.f1 + 10) return L; return null; };
const sceneAt = f => { let s = EP.scenes[0]; for (const x of EP.scenes) if (f >= x.f0) s = x; return s; };
function capHtml(f) { let cur = null; EP.lines.forEach(L => { if (f >= L.f0 - 2 && f <= L.f1 + 14) cur = L; }); if (!cur || !cur.cap) return '';
  const raw = cur.cap.replace(/\*/g, ''), size = Math.min(58, 1280 / (raw.length * .6)), w = raw.length * size * .6 + 90, p = eb(clamp((f - cur.f0 + 2) / 8)), parts = cur.cap.split('*');
  const spans = parts.map((s, i) => s ? `<tspan fill="${i % 2 ? C.captionKeyword : '#fff'}">${esc(s)}</tspan>` : '').join('');
  return `<g transform="translate(740,1002) scale(${.6 + .4 * p})" opacity="${clamp(p * 2)}"><rect x="${-w / 2}" y="${-size * .98}" width="${w}" height="${size * 1.5}" rx="${size * .4}" fill="${C.captionPlate}" opacity=".93" stroke="${C.mint}" stroke-width="4"/><text text-anchor="middle" font-family="Pop" font-weight="800" font-size="${size}" y="0">${spans}</text></g>`; }
function topBar(f, s) { const sp = clamp((f - s.f0) / 14), cw = s.chip.length * 22 + 60;
  return `<g opacity="${eo(sp)}"><rect x="60" y="34" width="${cw}" height="58" rx="29" fill="${C.mint}" stroke="${PEN}" stroke-width="3.5"/>` + T(60 + cw / 2, 74, s.chip, 30, {f: 'Pop', w: 800}) + T(60 + cw + 28, 80, s.head, 64, {a: 'start'}) + `</g>` +
    `<g transform="translate(1880,64)"><rect x="-250" y="-30" width="250" height="60" rx="30" fill="#fffaf0" stroke="${PEN}" stroke-width="3.5"/>` + T(-125, 11, 'DSA LEVEL ' + EP.level, 28, {f: 'Pop', w: 800, c: BLUE}) + `</g>`; }
function babaWindow(f) { const L = lineAt(f), talking = L && L.who == 'b' && f >= L.f0 && f <= L.f1;
  const glowAmt = L && L.big && f >= L.f0 && f < L.f0 + 20 ? 1 : 0;
  let o = `<g><rect x="1506" y="630" width="372" height="404" rx="30" fill="#000" opacity=".12" transform="translate(8,10)"/><clipPath id="bw"><rect x="1500" y="624" width="372" height="404" rx="30"/></clipPath><rect x="1500" y="624" width="372" height="404" rx="30" fill="${C.navy}"/>`;
  o += `<g clip-path="url(#bw)"><circle cx="1686" cy="860" r="190" fill="${C.mint}" opacity=".16"/><circle cx="1686" cy="860" r="150" fill="${C.mint}" opacity=".12"/>` + BABA.draw(f, {x: 1686, y: 1012, s: .5, glow: glowAmt, ring: talking ? .6 : .25}) + `</g>`;
  o += `<rect x="1500" y="624" width="372" height="404" rx="30" fill="none" stroke="${C.mint}" stroke-width="6"/><rect x="1588" y="1002" width="196" height="40" rx="20" fill="${PEN}"/>` + T(1686, 1031, 'Techni Baba', 28, {f: 'Pop', w: 800, c: '#fff'}) + `</g>`; return o; }
function draw(f) { const s = sceneAt(f), sp = clamp((f - s.f0) / 10); CUR = EP.sceneCues[s.id]; S0 = s.f0;
  let o = `<defs>${FACE.DEFS}</defs><rect width="${W}" height="${H}" fill="${PAPER}"/>`;
  for (let y = 150; y < 1000; y += 60) o += `<path d="M40,${y} L1880,${y}" stroke="#d8c9a6" stroke-width="1.5" opacity=".35"/>`;
  o += `<g transform="translate(${(1 - eo(sp)) * 40},0)" opacity="${eo(sp)}">${SC[s.id](f)}</g>`;
  o += topBar(f, s) + babaWindow(f) + capHtml(f);
  return o; }
