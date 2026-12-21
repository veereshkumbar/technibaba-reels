import os,json,base64,urllib.request,sys,hashlib
sys.path.insert(0,'.');import script
KEY=os.environ['ELEVENLABS_API_KEY'];VID='pHG3exaXQt8bmTWbaVOs'
os.makedirs('vo',exist_ok=True);used=0;out=[]
for i,(sc,hi,cap) in enumerate(script.LINES):
    mp3=f'vo/l{i:02d}.mp3';js=f'vo/l{i:02d}.json'
    if not os.path.exists(js):
        body=json.dumps({'text':hi,'model_id':'eleven_flash_v2_5','language_code':'hi','voice_settings':{'stability':.45,'similarity_boost':.8,'style':.25,'use_speaker_boost':True}}).encode()
        rq=urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps',body,{'xi-api-key':KEY,'Content-Type':'application/json'})
        r=json.loads(urllib.request.urlopen(rq,timeout=180).read())
        open(mp3,'wb').write(base64.b64decode(r['audio_base64']));json.dump(r['alignment'],open(js,'w'));used+=len(hi)
json.dump({'chars':used},open('usage.json','w'));print('ok chars',used)
