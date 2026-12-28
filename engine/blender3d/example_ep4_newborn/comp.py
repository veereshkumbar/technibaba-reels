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
yl=np.arange(H)/H;TM=np.repeat(np.clip((yl-.72)/.16,0,1)[:,None],W,1)
CC={}
def pill(v,pop,tag):
    k=(v,pop,tag)
    if k in CC:return CC[k]
    s=cr.ImageSurface(cr.FORMAT_ARGB32,W,230);c=cr.Context(s);face(c,44);a=c.text_extents('LIVE APPS')[4];w=a+150;x=(W-w)/2;h=84;y=30
    c.new_sub_path();c.arc(x+w-h/2,y+h/2,h/2,-1.571,1.571);c.arc(x+h/2,y+h/2,h/2,1.571,4.712);c.close_path();c.set_source_rgba(.04,.04,.12,.86);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(*((.9,.25,.25) if v=='0' else (.43,1,.8)));c.stroke()
    c.set_source_rgb(1,1,1);c.move_to(x+34,y+57);c.show_text('LIVE APPS');g=1+.7*pop;c.save();c.translate(x+w-56,y+h/2);c.scale(g,g);face(c,60,1);e=c.text_extents(v);c.set_source_rgb(*((1,.35,.33) if v=='0' else (.43,1,.8)));c.move_to(-e[0]-e[2]/2,-e[1]-e[3]/2);c.show_text(v);c.restore()
    if tag:face(c,46,1);a=c.text_extents('SEPTEMBER')[4];c.move_to((W-a)/2,186);c.text_path('SEPTEMBER');c.set_source_rgba(.03,.02,.10,.9);c.set_line_width(12);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(1,.8,.12);c.fill()
    CC[k]=np.frombuffer(s.get_data(),np.uint8).reshape(230,W,4).copy();return CC[k]
def big54(u):
    v=int(round(1+53*min(1,max(0,(u-.35)/.95))));k=('b',v)
    if k in CC:return CC[k]
    s=cr.ImageSurface(cr.FORMAT_ARGB32,W,330);c=cr.Context(s);face(c,250,1);t=str(v);e=c.text_extents(t);c.move_to(W/2-e[0]-e[2]/2,250);c.text_path(t);c.set_line_join(1);c.set_source_rgba(.03,.02,.10,.95);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(1,.80,.12);c.fill();CC[k]=np.frombuffer(s.get_data(),np.uint8).reshape(330,W,4).copy();return CC[k]
LUT=np.clip(255*((np.arange(256)/255)**.80*1.05-.012),0,255).astype(np.uint8);LUTN=np.clip(255*((np.arange(256)/255)**.86*1.03-.010),0,255).astype(np.uint8)
def grade(f,sat=1.22,l=LUT):
    f=cv2.LUT(f,l.reshape(1,256));g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);return cv2.addWeighted(f,sat,g,1-sat,0)
def eye(f,b,d,c):
    """b blur in pixels, d colour 0-1, c contrast 0-1"""
    if b>.6:
        k=8 if b>20 else 4 if b>8 else 2;q=cv2.GaussianBlur(cv2.resize(f,(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),b/k);f=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
    g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=cv2.addWeighted(f,d,g,1-d,0);return cv2.convertScaleAbs(f,alpha=c,beta=(1-c)*150)
def inter(t,K):
    if t<=K[0][0]:return K[0][1:]
    for a,b in zip(K,K[1:]):
        if t<b[0]:u=(t-a[0])/(b[0]-a[0]);u=u*u*(3-2*u);return [x+(y-x)*u for x,y in zip(a[1:],b[1:])]
    return K[-1][1:]
TT={}
def title(w,size,col,pop):
    k=(w,size,col,pop)
    if k in TT:return TT[k]
    s=cr.ImageSurface(cr.FORMAT_ARGB32,W,340);c=cr.Context(s);face(c,size,1);c.set_line_join(1);e=c.text_extents(w)[4];g=1+.10*pop;c.translate(W/2,235);c.scale(g,g);c.move_to(-e/2,0);c.text_path(w);c.set_source_rgba(.04,.03,.12,.95);c.set_line_width(26);c.stroke_preserve();c.set_source_rgb(*col);c.fill();TT[k]=np.frombuffer(s.get_data(),np.uint8).reshape(340,W,4).copy();return TT[k]
def over(f,b,y):r=f[y:y+b.shape[0]];f[y:y+b.shape[0]]=cv2.add(cv2.multiply(r,cv2.merge([255-b[...,3]]*3),scale=1/255),b[...,:3])
def small(w):
    if w in TT:return TT[w]
    s=cr.ImageSurface(cr.FORMAT_ARGB32,W,60);c=cr.Context(s);c.select_font_face('Poppins');c.set_font_size(36);e=c.text_extents(w)[4];c.move_to((W-e)/2,40);c.text_path(w);c.set_source_rgba(0,0,0,.55);c.set_line_width(5);c.stroke_preserve();c.set_source_rgba(1,1,1,.92);c.fill();TT[w]=np.frombuffer(s.get_data(),np.uint8).reshape(60,W,4).copy();return TT[w]
def post(f,t,n):
    f=grade(f,1.12,LUTN) if P['night'][0]<=t<P['night'][1] else grade(f)
    for a,b,K in P['eye']:
        if a-1e-3<=t<b-1e-3:f=eye(f,*inter(t,K))
    BL=.25 if any(a<=t<b for a,b in P['soft']) else .7;FL=0 if BL<.5 else 1
    for c in P.get('cuts',[]):
        u=(t-c)*30
        if -3.01<=u<2.99:k={-3:.05,-2:.13,-1:.26,0:.22,1:.10,2:.04}[int(round(u))];f=zoomblur(f,k)
    ca=sum(7*np.exp(-9*(t-h)) for h in P.get('ca',[]) if t>=h-1e-6)
    if ca>.6:
        b,g,r=cv2.split(f)
        def sc(c,s):return cv2.warpAffine(c,np.float32([[s,0,(1-s)*W/2],[0,s,(1-s)*H/2]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        f=cv2.merge([sc(b,1+ca/540),g,sc(r,1+ca/1080*.6)])
    if 'tilt' in P:
        a,b,e=P['tilt'];k=min(1,max(0,(t-a)/(b-a)))*min(1,max(0,(e-t)/.2))
        if k>.02:
            q=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA),(0,0),4.5),(W,H),interpolation=cv2.INTER_LINEAR);ma_=cv2.merge([(TM*k*255).astype(np.uint8)]*3);f=cv2.add(cv2.multiply(f,255-ma_,scale=1/255),cv2.multiply(q,ma_,scale=1/255))
    fl=cv2.subtract(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(212,212,212));fl=cv2.blur(cv2.blur(fl,(151,2)),(61,1));fl=cv2.multiply(fl,(2.0*FL,1.4*FL,.95*FL,0));f=cv2.add(f,cv2.resize(fl,(W,H),interpolation=cv2.INTER_LINEAR))
    q=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);m=cv2.subtract(q,(178,178,178));m=cv2.addWeighted(cv2.GaussianBlur(m,(0,0),6),BL*.42,cv2.GaussianBlur(m,(0,0),22),BL*.5,0)
    f=cv2.add(f,cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR));f=cv2.multiply(f,VG,scale=1/255);f=cv2.add(cv2.subtract(f,(3,3,3)),GR[n%5])
    for t0,k in P.get('flash',[]):
        a=k*max(0,1-(t-t0)/.13) if t>=t0-1e-6 else 0
        if a>0:f=cv2.addWeighted(f,1,np.full_like(f,255),a,0)
    for a,b,w,z,col,y in P['titles']:
        if a-1e-3<=t<b-1e-3:over(f,title(w,z,tuple(col),round(max(0,1-(t-a)/.13)*4)/4),y)
    for a,b,w in P['small']:
        if a<=t<b:over(f,small(w),1690)
    a,v=[z for z in P['count'] if z[0]<=t+1e-6][-1];b=pill(v,round(max(0,1-(t-a)/.2)*6)/6 if a>0 else 0,P['tag'][0]<=t<P['tag'][1]);r=f[108:338];f[108:338]=cv2.add(cv2.multiply(r,cv2.merge([255-b[...,3]]*3),scale=1/255),b[...,:3])
    for c in P['caps']:
        if c['s']<=t<c['e']-1e-3:
            u=max(i for i,z in enumerate(c['t']) if z<=t+1e-6) if t>=c['t'][0] else -1
            if u<0:continue
            pop=round(max(0,1-(t-c['t'][u])/.12)*4)/4;b=capimg(c['w'],u,pop);h=b.shape[0];y=c.get('y',1455);r=f[y:y+h];ia=cv2.merge([255-b[...,3]]*3);f[y:y+h]=cv2.add(cv2.multiply(r,ia,scale=1/255),b[...,:3])
    return f
if __name__=='__main__':
    st=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
    if not st:
        p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i mixV.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart final.mp4".split(),stdin=subprocess.PIPE)
    n=0
    for s in P['shots']:
        cap=cv2.VideoCapture(f"out/{s['n']}.mp4")
        for _ in range(s.get('o',0)):cap.grab()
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
