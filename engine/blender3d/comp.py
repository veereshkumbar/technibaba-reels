"""post: bloom + vignette + light grain + word captions; reads shots, writes final.mp4 (video) ; usage comp.py [still t1,t2..]"""
import cv2,numpy as np,json,subprocess,sys,cairocffi as cr
P=json.load(open('plan.json'));FPS=30;W,H=1080,1920
def face(c,z,it=False):c.select_font_face('Poppins Black' if it else 'Poppins ExtraBold');c.set_font_size(z)
sc=cr.Context(cr.ImageSurface(cr.FORMAT_ARGB32,8,8));CACHE={}
def capimg(words,upto,pop):
    k=(tuple(map(tuple,words)),upto,pop)
    if k in CACHE:return CACHE[k]
    lines=[[]];ww=0;sp=20
    for i,(w,kw) in enumerate(words):
        face(sc,68,kw);a=sc.text_extents(w)[4]
        if ww+a>860 and lines[-1]:lines.append([]);ww=0
        lines[-1].append((i,w,kw,a));ww+=a+sp
    h=92*len(lines)+50;s=cr.ImageSurface(cr.FORMAT_ARGB32,W,h);c=cr.Context(s);c.set_line_join(1)
    for r,l in enumerate(lines):
        x=(W-sum(q[3] for q in l)-sp*(len(l)-1))/2;y=80+92*r
        for i,w,kw,a in l:
            if i<=upto:
                g=1+.16*pop if i==upto else 1;c.save();c.translate(x+a/2,y-24);c.scale(g,g);c.translate(-a/2,24);face(c,68,kw);c.move_to(0,0);c.text_path(w)
                c.set_source_rgba(.03,.02,.10,.92);c.set_line_width(15);c.stroke_preserve();c.set_source_rgb(*((1,.80,.12) if kw else (1,1,1)));c.fill();c.restore()
            x+=a+sp
    b=np.frombuffer(s.get_data(),np.uint8).reshape(h,W,4).copy();CACHE[k]=b;return b
yy,xx=np.mgrid[0:H,0:W];v=1-.20*np.clip(((xx/W-.5)**2*1.6+(yy/H-.5)**2*1.9),0,1);VG=cv2.merge([(v*255).astype(np.uint8)]*3)
rg=np.random.default_rng(1);GR=[cv2.merge([rg.integers(0,7,(H,W),dtype=np.uint8)]*3) for _ in range(5)]
BL=.7
BD=np.repeat((np.sin(np.linspace(0,np.pi,370))**.8)[:,None],W,1)
gx=(xx-W/2).astype(np.float32);gy=(yy-H/2).astype(np.float32)
def zoomblur(f,k):
    q=cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA);a=np.zeros(q.shape,np.float32);n=9
    for i in range(n):
        s=1+k*i/n;M=np.float32([[s,0,(1-s)*W/4],[0,s,(1-s)*H/4]]);a=cv2.accumulate(cv2.warpAffine(q,M,(W//2,H//2)),a)
    return cv2.resize(cv2.convertScaleAbs(a,alpha=1/n),(W,H),interpolation=cv2.INTER_LINEAR)
SRC=None
def post(f,t,n):
    for c in P.get('cuts',[]):
        u=(t-c)*30
        if -3.01<=u<2.99:k={-3:.05,-2:.13,-1:.26,0:.22,1:.10,2:.04}[int(round(u))];f=zoomblur(f,k)
    ca=sum(7*np.exp(-9*(t-h)) for h in P.get('ca',[]) if t>=h-1e-6)
    if ca>.6:
        b,g,r=cv2.split(f)
        def sc(c,s):return cv2.warpAffine(c,np.float32([[s,0,(1-s)*W/2],[0,s,(1-s)*H/2]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        f=cv2.merge([sc(b,1+ca/540),g,sc(r,1+ca/1080*.6)])
    fl=cv2.subtract(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(212,212,212));fl=cv2.blur(cv2.blur(fl,(151,2)),(61,1));fl=cv2.multiply(fl,(2.0,1.4,.95,0));f=cv2.add(f,cv2.resize(fl,(W,H),interpolation=cv2.INTER_LINEAR))
    q=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);m=cv2.subtract(q,(178,178,178));m=cv2.addWeighted(cv2.GaussianBlur(m,(0,0),6),BL*.42,cv2.GaussianBlur(m,(0,0),22),BL*.5,0)
    f=cv2.add(f,cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR));f=cv2.multiply(f,VG,scale=1/255);f=cv2.add(cv2.subtract(f,(3,3,3)),GR[n%5])
    for t0,k in P.get('flash',[]):
        a=k*max(0,1-(t-t0)/.13) if t>=t0-1e-6 else 0
        if a>0:f=cv2.addWeighted(f,1,np.full_like(f,255),a,0)
    if 25.55<=t<27.25:
        global SRC
        if SRC is None:
            q=cr.ImageSurface(cr.FORMAT_ARGB32,W,70);c=cr.Context(q);c.select_font_face('Poppins',0,1);c.set_font_size(32);x='Source: NPCI, November 2026 average';c.move_to(W/2-c.text_extents(x)[4]/2,46);c.set_source_rgba(1,1,1,.85);c.show_text(x);SRC=np.frombuffer(q.get_data(),np.uint8).reshape(70,W,4).copy()
        r=f[1500:1570];f[1500:1570]=cv2.add(cv2.multiply(r,cv2.merge([255-SRC[...,3]]*3),scale=1/255),SRC[...,:3])
    for c in P['caps']:
        if c['s']<=t<c['e']:
            u=max(i for i,z in enumerate(c['t']) if z<=t+1e-6) if t>=c['t'][0] else -1
            if u<0:continue
            pop=round(max(0,1-(t-c['t'][u])/.12)*4)/4;b=capimg(c['w'],u,pop);h=b.shape[0];y=c.get('y',1455);r=f[y:y+h];ia=cv2.merge([255-b[...,3]]*3);f[y:y+h]=cv2.add(cv2.multiply(r,ia,scale=1/255),b[...,:3])
    return f
if __name__=='__main__':
    st=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
    if not st:
        p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i mix.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart final.mp4".split(),stdin=subprocess.PIPE)
    n=0
    for s in P['shots']:
        cap=cv2.VideoCapture(f"out/{s['n']}.mp4")
        for k in range(s['f']):
            t=n/FPS
            if st is not None and not any(abs(t-x)<.5/FPS for x in st):cap.grab();n+=1;continue
            ok,f=cap.read()
            if not ok:raise SystemExit(f'short {s} {k}')
            f=post(f,t,n)
            if st is None:p.stdin.write(f.tobytes())
            else:cv2.imwrite(f'chk/{t:06.2f}.jpg',f)
            n+=1
    if not st:p.stdin.close();print(p.wait(),n)
