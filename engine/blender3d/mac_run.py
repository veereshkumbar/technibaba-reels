"""Runs INSIDE Blender on the Mac via the Blender MCP (execute_blender_code). Non-blocking headless renders.
W='/Users/veer/Video_Editing/technibaba_3d/<YYYYMMDD-slug>'; exec(open(W+'/mac_run.py').read()); result=stills({'s1':'0,20,60'})"""
import bpy,os,subprocess,json,urllib.request,time
BIN=bpy.app.binary_path
def _go(lines,tag):
    p=f'{W}/run_{tag}.sh';open(p,'w').write(f'cd "{W}"\nmkdir -p st out frames vo\n'+'\n'.join(lines)+'\n')
    subprocess.Popen(['/bin/bash',p],start_new_session=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);return {'started':tag}
def _cmd(a,log):return f'caffeinate -i "{BIN}" -b --factory-startup --python "{W}/shots.py" -- {a} > {log} 2>&1'
def stills(jobs,pct=50):return _go(['rm -f st/*.jpg stills.zip']+[_cmd(f'{k} still {v} {pct}',f'st/{k}.log') for k,v in jobs.items()]+['zip -q -j stills.zip st/*.jpg'],'stills')
def full(shots):return _go([f'rm -f out/{k}.done' for k in shots]+[_cmd(f'{k} full',f'out/{k}.log') for k in shots],'full_'+shots[0])
def status():
    r={}
    for f in sorted(os.listdir(W+'/out')):
        if f.endswith('.log'):r[f[:-4]]='DONE' if os.path.exists(f'{W}/out/{f[:-4]}.done') else open(f'{W}/out/{f}').read()[-60:]
    return r
VB='http://127.0.0.1:17493';ENERGY='0e544e19-ff82-4bee-b273-60b7679873e6'
def voice(lines,seed=11,profile=ENERGY):
    """lines: {'l0':'devanagari text'}; returns ids; about 30-60 s a line, slower while rendering"""
    o={}
    for i,(k,t) in enumerate(lines.items()):
        q=urllib.request.Request(VB+'/generate',json.dumps({'profile_id':profile,'text':t,'language':'hi','engine':'chatterbox','seed':seed+i,'normalize':True}).encode(),{'Content-Type':'application/json'});o[k]=json.loads(urllib.request.urlopen(q,timeout=20).read())['id']
    os.makedirs(W+'/vo',exist_ok=True);json.dump(o,open(W+'/vo/ids.json','w'));return o
def voice_collect():
    s={}
    for k,g in json.load(open(W+'/vo/ids.json')).items():
        h=json.loads(urllib.request.urlopen(f'{VB}/history/{g}',timeout=8).read());s[k]=(h['status'],h.get('duration'))
        if h['status']=='completed':open(f'{W}/vo/{k}.wav','wb').write(urllib.request.urlopen(f'{VB}/audio/{g}',timeout=20).read())
    if all(v[0]=='completed' for v in s.values()):subprocess.run(f'cd "{W}" && rm -f vo.zip && zip -q -j vo.zip vo/*.wav',shell=True)
    return s
