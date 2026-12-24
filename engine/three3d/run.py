import sys,time,base64,subprocess
from playwright.sync_api import sync_playwright
fr=[int(x) for x in sys.argv[1].split(',')] if ',' in sys.argv[1] else range(int(sys.argv[1]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' else 0);g.goto('file:///home/claude/t3/i.html')
    for _ in range(60):
        if g.evaluate('window.err||window.ready'):break
        time.sleep(.5)
    print(g.evaluate('window.err||window.gpu'),flush=True);t=time.time()
    ff=None if ',' in sys.argv[1] else subprocess.Popen('ffmpeg -y -v error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p t.tmp.mp4'.split(),stdin=subprocess.PIPE)
    for f in fr:
        d=base64.b64decode(g.evaluate("f=>{frame(f);return document.querySelector('canvas').toDataURL('image/jpeg',.94)}",f).split(',')[1])
        if ff:ff.stdin.write(d)
        else:open(f'f{f:03d}.jpg','wb').write(d)
        if f%15==0:print(f,round(time.time()-t,1),flush=True)
    if ff:ff.stdin.close();ff.wait()
    print('DONE',round(time.time()-t,1));b.close()
