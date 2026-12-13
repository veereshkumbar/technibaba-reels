"""Build a DSA episode.  usage: python3 pipeline/dsa_build.py SPEC.json WORKDIR [--tts-only]
Kokoro voice per line -> timeline/word timings/cues -> lofi bed + SFX mix (engine/audio.py) -> HyperFrames project WORKDIR/hf (index.html + assets)."""
import sys, os, json, re, shutil, subprocess, hashlib
import numpy as np, soundfile as sf
SP, W = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(W, exist_ok=True)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); spec = json.load(open(SP)); FPS = 30; SR = 24000
CACHE = '/tmp/dsa_cache'; os.makedirs(CACHE, exist_ok=True)
from kokoro_onnx import Kokoro
k = Kokoro('/tmp/tts/kx/kokoro-v1.0.onnx', '/tmp/tts/kx/voices-v1.0.bin')
def tts(text, who):
    v, lang, speed, pitch, tempo = spec['voices'][who]
    key = hashlib.md5(f'{text}|{v}|{lang}|{speed}|{pitch}|{tempo}'.encode()).hexdigest(); out = f'{CACHE}/{key}.wav'
    if not os.path.exists(out):
        a, sr = k.create(text, voice=v, speed=speed, lang=lang); sf.write(f'{CACHE}/{key}_raw.wav', a, sr)
        af = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse'
        if pitch != 1.0 or tempo != 1.0: af = f'asetrate={int(sr*pitch)},aresample=48000,atempo={tempo/pitch*1.0:.4f},' + af
        else: af = 'aresample=48000,' + af
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CACHE}/{key}_raw.wav', '-af', af, '-ar', '48000', '-ac', '1', out], check=True)
    return out
def weights(words):
    ws = []
    for w in words:
        c = len(re.sub(r'[^A-Za-z0-9]', '', w)) + 1; p = 6 if re.search(r'[.?!]$', w) else 3 if re.search(r'[,;:]$', w) else 0
        ws.append((c, p))
    return ws
t = 0.5; lines = []; scenes = []; tl = []; sfx = []
for si, s in enumerate(spec['scenes']):
    t0 = t; sc = {'id': s['id'], 'chip': s['chip'], 'head': s['head'], 'cues': {}}; first = len(lines)
    for L in s['lines']:
        f = tts(L['tts'], L['who']); d = sf.info(f).duration
        words = L['tts'].split(); ws = weights(words); tot = sum(c + p for c, p in ws); x = t; wl = []
        for w, (c, p) in zip(words, ws):
            dd = d * (c + p) / tot; wl.append([w, int(round(x * FPS)), int(round((x + dd * c / (c + p)) * FPS))]); x += dd
        for name, ref in (L.get('cues') or {}).items():
            if isinstance(ref, int): idx = ref
            else:
                ref_c = re.sub(r'[^a-z0-9]', '', ref.lower()); idx = next((i for i, w in enumerate(words) if re.sub(r'[^a-z0-9]', '', w.lower()).startswith(ref_c)), None)
                if idx is None: raise SystemExit(f'cue {name}: word {ref!r} not found in {L["tts"]!r}')
            sc['cues'][name] = wl[idx][1]
        rec = dict(who=L['who'], f0=int(round(t * FPS)), f1=int(round((t + d) * FPS)), words=wl, pose=L.get('pose', 'explain'), expr=L.get('expr', 'explaining'), big=L.get('big', 0), cap=L.get('cap', ''),
                   react=L.get('react'), pose2=L.get('pose2'))
        lines.append(rec); tl.append({'file': f, 'start': t, 'dur': d}); t += d + 0.35 + L.get('gap_after', 0)
    for name, typ in s.get('sfx', []):
        if name in sc['cues']: sfx.append([sc['cues'][name] / FPS, typ])
    sc['f0'] = 0 if si == 0 else int(round((t0 - 0.3) * FPS)); sc['first'] = first; scenes.append(sc); t += 0.45
total = t + 1.2; nf = int(round(total * FPS))
for i, s in enumerate(scenes): s['f1'] = scenes[i + 1]['f0'] if i + 1 < len(scenes) else nf
EP = dict(fps=FPS, nf=nf, level=spec.get('level', 0), title=spec['title'], links=spec['links'], scenes=[{k: v for k, v in s.items() if k != 'cues'} for s in scenes], sceneCues={s['id']: s['cues'] for s in scenes}, lines=lines)
json.dump(EP, open(f'{W}/episode.json', 'w')); json.dump({'total': total, 'lines': tl}, open(f'{W}/timeline.json', 'w')); json.dump(sfx, open(f'{W}/sfx.json', 'w'))
print('total', round(total, 1), 's frames', nf, 'lines', len(lines), 'sfx', len(sfx))
if '--tts-only' in sys.argv: sys.exit()
subprocess.run(['python3', f'{root}/engine/lofi.py', f'{W}/lofi.wav', str(total + 2), '84', '3', 'warm'], check=True)
subprocess.run(['python3', f'{root}/engine/audio.py', W, '-', f'{W}/lofi.wav', '0.30'], check=True)
hf = f'{W}/hf'; os.makedirs(f'{hf}/assets', exist_ok=True); shutil.copy(f'{W}/mix_n.wav', f'{hf}/assets/mix.wav')
F = '/tmp/fonts/node_modules/@fontsource'
for n, p in {'pop600': 'poppins/files/poppins-latin-600-normal.woff2', 'pop800': 'poppins/files/poppins-latin-800-normal.woff2', 'pop900': 'poppins/files/poppins-latin-900-normal.woff2',
             'mono700': 'jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2', 'cav700': 'caveat/files/caveat-latin-700-normal.woff2'}.items(): shutil.copy(f'{F}/{p}', f'{hf}/assets/{n}.woff2')
T = json.load(open(f'{root}/brand/tokens.json')); C = T['color']
rd = lambda p: open(f'{root}/{p}').read()
tpl = open(f'{root}/pipeline/hf_dsa.html').read()
out = (tpl.replace('__GSAP__', open('/tmp/fonts/node_modules/gsap/dist/gsap.min.js').read()).replace('__ROUGH__', 'var __r=12345;' + open('/tmp/rj/node_modules/roughjs/bundled/rough.js').read().replace('Math.random()','((__r=(__r*16807)%2147483647)/2147483647)'))
       .replace('__TOKENS__', json.dumps(T)).replace('__EP__', json.dumps(EP)).replace('__RIGS__', rd('rigs/core.js') + '\n' + rd('rigs/face.js') + '\n' + rd('rigs/baba/rig.js'))
       .replace('__SCRIPT__', rd('pipeline/dsa.js') + ('\n' + open(os.path.dirname(os.path.abspath(SP)) + '/scenes.js').read() if os.path.exists(os.path.dirname(os.path.abspath(SP)) + '/scenes.js') else '')).replace('__DUR__', f'{total:.3f}').replace('__C_mint__', C['mint']))
open(f'{hf}/index.html', 'w').write(out)
json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry", "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, open(f'{hf}/hyperframes.json', 'w'), indent=1)
json.dump({"name": "dsa-ep", "private": True, "type": "module"}, open(f'{hf}/package.json', 'w'))
print('project', hf)
