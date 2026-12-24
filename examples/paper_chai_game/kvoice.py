import sys,os,json,subprocess,soundfile as sf
W=sys.argv[1];sys.path.insert(0,W);import script
from kokoro_onnx import Kokoro;K=Kokoro('/tmp/tts/kx/kokoro-v1.0.onnx','/tmp/tts/kx/voices-v1.0.bin')
os.makedirs(f'{W}/vo',exist_ok=True)
for i,(sc,hi,cap) in enumerate(script.LINES):
    s,sr=K.create(hi,voice='hm_omega',speed=1.08,lang='hi');sf.write('/tmp/_k.wav',s,sr)
    mp3=f'{W}/vo/l{i:02d}.mp3'
    subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/_k.wav','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-b:a','192k',mp3],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3]))
    n=len(hi);json.dump({'characters':list(hi),'character_start_times_seconds':[d*k/n for k in range(n)]},open(f'{W}/vo/l{i:02d}.json','w'))
    print(i,round(d,2))
json.dump({'chars':0,'engine':'kokoro hm_omega'},open(f'{W}/usage.json','w'))
