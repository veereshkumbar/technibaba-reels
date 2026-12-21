import json,os,subprocess,shutil,sys,html as H
sys.path.insert(0,'.');import script
GAP=0.30;T0=0.15
LT=[];t=T0
def dur(p):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
for i,(sc,hi,cap) in enumerate(script.LINES):
    d=dur(f'vo/l{i:02d}.mp3');al=json.load(open(f'vo/l{i:02d}.json'));st=al['character_start_times_seconds'];n=len(st)
    chunks=cap.split('|');raw=[c.replace('*','') for c in chunks];tot=sum(len(r) for r in raw);acc=0;ch=[]
    for c,r in zip(chunks,raw):
        idx=min(n-1,int(acc/tot*n));ch.append(dict(t=t+(st[idx] if acc else 0),text=c));acc+=len(r)
    LT.append(dict(s=round(t,3),e=round(t+d,3),scene=sc,d=d,chunks=ch));t+=d+GAP
DUR=round(t-GAP+1.6,3)
caps=''
k=0
for L in LT:
    for j,c in enumerate(L['chunks']):
        end=(L['chunks'][j+1]['t'] if j+1<len(L['chunks']) else L['e']+.12);c['end']=end
        parts=c['text'].split('*');inner=''.join(f'<span class="{"kw" if q%2 else ""}">{H.escape(p)}</span>' for q,p in enumerate(parts) if p)
        caps+=f'<div class="cap clip" id="cap-{k}" data-start="{c["t"]:.3f}" data-duration="{max(.25,end-c["t"]):.3f}" data-track-index="4"><span class="t">{inner}</span></div>\n';k+=1
os.makedirs('hf/assets',exist_ok=True)
F='/tmp/fonts/node_modules/@fontsource'
for a,b in [('anton/files/anton-latin-400-normal.woff2','anton'),('poppins/files/poppins-latin-700-normal.woff2','pop700'),('poppins/files/poppins-latin-800-normal.woff2','pop800'),('poppins/files/poppins-latin-900-normal.woff2','pop900'),('caveat-brush/files/caveat-brush-latin-400-normal.woff2','brush')]:shutil.copy(f'{F}/{a}',f'hf/assets/{b}.woff2')
gsap=open('/tmp/fonts/node_modules/gsap/dist/gsap.min.js').read()
tpl=open('template.html').read()
out=tpl.replace('__GSAP__',gsap).replace('__CAPS__',caps).replace('__DUR__',str(DUR)).replace('__LT__',json.dumps([dict(s=l['s'],e=l['e'],scene=l['scene']) for l in LT]))
open('hf/index.html','w').write(out)
json.dump({"$schema":"https://hyperframes.heygen.com/schema/hyperframes.json","registry":"https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry","paths":{"blocks":"compositions","components":"compositions/components","assets":"assets"}},open('hf/hyperframes.json','w'),indent=1)
json.dump({"name":"paper_astra","private":True,"type":"module"},open('hf/package.json','w'))
json.dump(dict(LT=LT,DUR=DUR),open('timing.json','w'))
if not os.path.exists('hf/assets/mix.wav'):subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(DUR),'hf/assets/mix.wav'])
print('DUR',DUR,'lines',len(LT),'caps',k)
