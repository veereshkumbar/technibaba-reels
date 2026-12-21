"""python3 voice_gen.py WORKDIR  -> WORKDIR/vo/lNN.mp3 + lNN.json (ElevenLabs with-timestamps). Key from env ELEVENLABS_API_KEY, never printed."""
import os,json,base64,urllib.request,sys
W=sys.argv[1];sys.path.insert(0,W);import script
KEY=os.environ['ELEVENLABS_API_KEY'];VID=getattr(script,'VOICE','pHG3exaXQt8bmTWbaVOs')
os.makedirs(f'{W}/vo',exist_ok=True);used=0
for i,(sc,hi,cap) in enumerate(script.LINES):
    mp3=f'{W}/vo/l{i:02d}.mp3';js=f'{W}/vo/l{i:02d}.json'
    if os.path.exists(js):continue
    body=json.dumps({'text':hi,'model_id':'eleven_flash_v2_5','language_code':'hi','voice_settings':{'stability':.45,'similarity_boost':.8,'style':.25,'use_speaker_boost':True}}).encode()
    rq=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps',body,{'xi-api-key':KEY,'Content-Type':'application/json'})
    r=json.loads(urllib.request.urlopen(rq,timeout=180).read())
    open(mp3,'wb').write(base64.b64decode(r['audio_base64']));json.dump(r['alignment'],open(js,'w'));used+=len(hi)
json.dump({'chars':used},open(f'{W}/usage.json','w'));print('ok chars',used)
