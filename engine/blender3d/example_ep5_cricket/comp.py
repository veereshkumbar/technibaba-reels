"""post: bloom + vignette + light grain + word captions; reads shots, writes final.mp4 (video) ; usage comp.py [still t1,t2..]"""
import cv2,numpy as np,json,subprocess,sys,re,cairocffi as cr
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
CC={}
def surf(h):s=cr.ImageSurface(cr.FORMAT_ARGB32,W,h);return s,cr.Context(s)
def arr(s,h):return np.frombuffer(s.get_data(),np.uint8).reshape(h,W,4).copy()
def rr(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.1416);c.arc(x+r,y+r,r,3.1416,4.712);c.close_path()
def pill(two,pop):
    k=(two,pop)
    if k in CC:return CC[k]
    s,c=surf(230);it=[('LIVE APPS','0',(1,.35,.33))]+([('CLOSED TEST','1',(.43,1,.8))] if two else []);z=44 if not two else 38;h=84;y=30;ws=[]
    for t,_,_ in it:face(c,z);ws.append(c.text_extents(t)[4]+130)
    x=(W-sum(ws)-24*(len(it)-1))/2
    for i,((t,v,col),w) in enumerate(zip(it,ws)):
        g=1+.25*(pop if i else 0);c.save();c.translate(x+w/2,y+h/2);c.scale(g,g);c.translate(-w/2,-h/2);rr(c,0,0,w,h,h/2);c.set_source_rgba(.04,.04,.12,.86);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(*col);c.stroke()
        face(c,z);c.set_source_rgb(1,1,1);c.move_to(30,56);c.show_text(t);face(c,z+16,1);e=c.text_extents(v);c.set_source_rgb(*col);c.move_to(w-50-e[0]-e[2]/2,h/2-e[1]-e[3]/2);c.show_text(v);c.restore();x+=w+24
    CC[k]=arr(s,230);return CC[k]
def speedo(v):
    k=('s',v)
    if k in CC:return CC[k]
    s,c=surf(300);face(c,210,1);t=str(v);a=c.text_extents(t)[4];face(c,70,1);b=c.text_extents('KM/H')[4];x=(W-a-b-24)/2;c.set_line_join(1)
    for z,t_,x_ in((210,t,x),(70,'KM/H',x+a+24)):
        face(c,z,1);c.move_to(x_,215);c.text_path(t_);c.set_source_rgba(.03,.02,.10,.92);c.set_line_width(26 if z>99 else 18);c.stroke_preserve();c.set_source_rgb(*((1,.80,.12) if v>=100 or z<99 else (1,1,1)));c.fill()
    CC[k]=arr(s,300);return CC[k]
def clock(sec,done):
    k=('c',sec,done)
    if k in CC:return CC[k]
    s,c=surf(300);face(c,190,1);t=f'{sec//60}:{sec%60:02d}';a=c.text_extents(t)[4];rr(c,(W-a)/2-60,20,a+120,220,44);c.set_source_rgba(.05,.03,.08,.86);c.fill_preserve();c.set_source_rgb(1,.36,.32);c.set_line_width(6);c.stroke();c.set_source_rgb(*((1,.36,.32) if done else (1,1,1)));c.move_to((W-a)/2,198);c.show_text(t);CC[k]=arr(s,300);return CC[k]
def tag(t,col=(1,.80,.12)):
    k=('t',t)
    if k in CC:return CC[k]
    s,c=surf(80);face(c,40,1);a=c.text_extents(t)[4];rr(c,40,6,a+44,64,16);c.set_source_rgb(*col);c.fill();c.set_source_rgb(.05,.04,.12);c.move_to(62,52);c.show_text(t);CC[k]=arr(s,80);return CC[k]
def stat(n,pop):
    k=('st',n,pop)
    if k in CC:return CC[k]
    s,c=surf(420)
    for i,(v,l) in enumerate((('14','MISSIONS'),('5','CARS'),('5','MAPS'))[:n]):
        x=190+350*i;g=1+.25*(pop if i==n-1 else 0);c.save();c.translate(x,200);c.scale(g,g);rr(c,-160,-160,320,320,40);c.set_source_rgba(.07,.06,.20,.92);c.fill_preserve();c.set_source_rgb(1,.80,.12);c.set_line_width(5);c.stroke();face(c,170,1);e=c.text_extents(v);c.move_to(-e[0]-e[2]/2,50);c.show_text(v);face(c,42);c.set_source_rgb(1,1,1);e=c.text_extents(l);c.move_to(-e[4]/2,122);c.show_text(l);c.restore()
    CC[k]=arr(s,420);return CC[k]
def card(kind,typed,sent,pop):
    k=('k',kind,typed,sent,pop)
    if k in CC:return CC[k]
    s,c=surf(560);g=1-.15*pop;c.translate(W/2,280);c.scale(g,g);c.translate(-W/2,-280)
    rr(c,70,40,W-140,470,48);c.set_source_rgba(.97,.97,.99,.97);c.fill();face(c,52,1);c.set_source_rgb(.10,.08,.24);c.move_to(120,130);c.show_text('COMMENT' if kind else 'DM');face(c,34);c.set_source_rgba(.10,.08,.24,.55);t='@technibaba';c.move_to(W-120-c.text_extents(t)[4],126);c.show_text(t)
    rr(c,110,180,W-220,150,36);c.set_source_rgb(.90,.90,.95);c.fill();face(c,52,1);c.set_source_rgb(.10,.08,.24);full='Rain match add karo' if kind else 'aapka@email.com';t=full[:typed];c.move_to(150,272);c.show_text(t);x=150+c.text_extents(t)[4]
    if not sent:c.rectangle(x+8,208,5,94);c.fill()
    w=300;rr(c,W-110-w,360,w,110,55);c.set_source_rgb(*((.10,.72,.48) if sent else (1,.80,.12)));c.fill();face(c,46,1);t='DONE' if sent else ('POST' if kind else 'SEND');a=c.text_extents(t)[4];c.set_source_rgb(*((1,1,1) if sent else (.10,.08,.24)));c.move_to(W-110-w/2-a/2,432);c.show_text(t)
    CC[k]=arr(s,560);return CC[k]
def bubble(who,lines,typed,col,pop,right):
    k=('b',who,typed,pop)
    if k in CC:return CC[k]
    s,c=surf(420);g=1-.2*pop;px=900 if right else 180;c.translate(px,200);c.scale(g,g);c.translate(-px,-200);x0=170 if right else 60;w=850
    face(c,36,1);c.set_source_rgb(*col);tw=c.text_extents(who)[4];c.move_to(x0+w-tw-20 if right else x0+20,46);c.show_text(who)
    rr(c,x0,66,w,96+78*len(lines),46);c.set_source_rgba(*((.12,.33,.85,.97) if right else (.09,.08,.17,.97)));c.fill_preserve();c.set_line_width(6);c.set_source_rgb(*col);c.stroke();n=typed
    for i,l in enumerate(lines):
        face(c,58,1);c.set_source_rgb(1,1,1);c.move_to(x0+46,158+78*i);c.show_text(l[:max(0,n)]);n-=len(l)
    CC[k]=arr(s,420);return CC[k]
def nope(pop):
    k=('n',pop)
    if k in CC:return CC[k]
    s,c=surf(420);c.translate(W/2,200);c.rotate(-.13);g=1+.9*pop;c.scale(g,g);face(c,230,1);t='NAHI';e=c.text_extents(t);rr(c,-e[4]/2-50,-140,e[4]+100,270,34);c.set_source_rgba(.06,.02,.05,.75);c.fill_preserve();c.set_line_width(16);c.set_source_rgb(1,.25,.25);c.stroke();c.move_to(-e[4]/2,80);c.show_text(t);CC[k]=arr(s,420);return CC[k]
def side(l,r):
    k=('sd',l,r)
    if k in CC:return CC[k]
    s,c=surf(110)
    for t,x,col in((l,270,(.26,.93,1.)),(r,810,(1,.80,.12))):
        face(c,50,1);a=c.text_extents(t)[4];rr(c,x-a/2-28,10,a+56,84,24);c.set_source_rgb(*col);c.fill();c.set_source_rgb(.05,.04,.12);c.move_to(x-a/2,70);c.show_text(t)
    CC[k]=arr(s,110);return CC[k]
def num(t,col):
    k=('nm',t,col)
    if k in CC:return CC[k]
    s,c=surf(330);z=220
    while 1:
        face(c,z,1);a=c.text_extents(t)[4]
        if a<960:break
        z-=6
    c.set_line_join(1);c.move_to((W-a)/2,220);c.text_path(t);c.set_source_rgba(.03,.02,.10,.92);c.set_line_width(28);c.stroke_preserve();c.set_source_rgb(*col);c.fill();face(c,44,1);l='SPECTATORS' if ',' in t else 'BODY POINTS';a=c.text_extents(l)[4];c.move_to((W-a)/2,292);c.text_path(l);c.set_source_rgba(.03,.02,.10,.92);c.set_line_width(14);c.stroke_preserve();c.set_source_rgb(1,1,1);c.fill();CC[k]=arr(s,330);return CC[k]
# ---- composed shots
CAP={}
def vid(n,k):
    c=CAP.get(n)
    if c is None or c[1]!=k:
        c=[cv2.VideoCapture(f'out/{n}.mp4'),k]
        if k:c[0].set(1,k)
    ok,f=c[0].read()
    if not ok:raise SystemExit(f'short {n} {k}')
    CAP[n]=[c[0],k+1];return f
import skel as K
BEF=cv2.imread('before.jpg')
sm=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def backing(f,dim=.42):q=cv2.resize(f,(135,240));q=cv2.GaussianBlur(q,(0,0),4);return cv2.convertScaleAbs(cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC),alpha=dim)
def zoom(f,z,cy=.5):
    M=np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H*cy]]);return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def split(a,b,x):
    x=int(min(W,max(0,x)));f=b.copy();f[:,:x]=a[:,:x]
    if 0<x<W:f[:,max(0,x-5):x+5]=(255,255,255)
    return f
MAIN={'CoverDrive':'COVER DRIVE','Pull':'PULL SHOT','Slog':'SLOG'}
def frame(s,k):
    n=s['n'];t=k/30;o=s['o']
    if n=='hook':
        i=o+k;g=vid('s_CoverDrive',i);f=split(K.draw('CoverDrive',(i-53)/60),g,540+250*np.sin(t*2.6));over(f,side('MAIN','MERA GAME'),1330);return f
    if n=='before':
        h=BEF[345:1175];z=1920/h.shape[0]*(1.0+.10*t);M=np.float32([[z,0,W/2-z*225],[0,z,H/2-z*h.shape[0]*.5]]);f=cv2.warpAffine(h,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);over(f,tag('22 DEC'),360);return f
    if n in('chat1','chat2'):
        f=backing(vid('w_Evening_bowl',(o+k)//2),.6);L1=['Asli cricketers ke','video se shots','seekh lo'];L2=['Commercial data','use nahi kar sakte']
        T1=int(max(0,t-.15)*26) if n=='chat1' else 99;over(f,bubble('MAIN',L1,T1,(.45,.72,1),round(max(0,1-t/.14)*3)/3 if n=='chat1' else 0,True),430)
        if n=='chat2':
            over(f,bubble('CLAUDE',L2,int(max(0,t-s['c'])*30) if t>s['c'] else 0,(1,.45,.32),round(max(0,1-t/.14)*3)/3,False),850)
            if t>.35:over(f,nope(round(max(0,1-(t-.35)/.12)*3)/3),1100) if t<s['c'] else 0
        return f
    if n.startswith('sk_'):
        st=n[3:];i=o+k*s['r'];f=K.draw(st,(i-53)/60);p=int(min(70,max(0,(t-.35)/.8*70)));f=zoom(f,1.12+.05*t,.62);over(f,num(str(p),(.26,.93,1.)),225);over(f,tag('28 DEC',(.26,.93,1.)),1330);return f
    if n.startswith('sw_'):
        st=n[3:];i=o+k;g=vid('s_'+st,i);u=sm((k-8)/13);return split(K.draw(st,(i-53)/60),g,W*(1-u)) if u<1 else g
    if n=='crowd1':f=vid('o_fans',o+k);over(f,num('11,998',(1,1,1)),225);over(f,tag('24 DEC'),1330);return f
    if n=='crowd2':
        a=vid('o_fans',min(104,s['p']+k));b=vid('w_Day_fans',o+k);u=sm(t/.45);f=split(b,a,W*u) if u<1 else b;over(f,num(f'{int(11998+7007*sm(t/.8)):,}',(1,.80,.12)),225);over(f,tag('28 DEC',(.43,1,.8)),1330);return f
    if n=='studio':
        g=vid('u_studio',o+k);f=backing(g[:,400:1000],.45);q=cv2.resize(g[:,200:1760],(W,748),interpolation=cv2.INTER_AREA);f[520:1268]=q;f[514:520]=(31,204,255);f[1268:1274]=(31,204,255);return f
    if n=='wide':
        g=vid('hud_new',o+k-225);f=backing(g[:,656:1264],.45);q=cv2.resize(g,(W,608),interpolation=cv2.INTER_AREA);f[560:1168]=q;f[554:560]=(31,204,255);f[1168:1174]=(31,204,255);return f
    if n=='p_face':
        i=o+k;q=i%12;return vid('p_face',i-q+max(3,q)) if 0 else vid('p_face',i)
    return vid(n,o+k)
LUT=np.clip(255*((np.arange(256)/255)**.95*1.04-.012),0,255).astype(np.uint8);LUTN=np.clip(255*((np.arange(256)/255)**.86*1.03-.010),0,255).astype(np.uint8)
def grade(f,sat=1.10,l=LUT):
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
    f=grade(f)
    BL=.35;FL=0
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
    over(f,pill(True,0),108)
    for a,b,kd,l,d,r,q in P['cards']:
        if a+.05<=t<b-1e-3:u=t-a;over(f,card(kd,int(min(l,max(0,(u-d)/r*l+1 if u>=d else 0))),u>=q,round(max(0,1-(u-.05)/.12)*3)/3),430)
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
        for k in range(s['f']):
            t=n/FPS
            if st is not None and not any(abs(t-x)<.5/FPS for x in st):n+=1;continue
            f=post(frame(s,k),t,n)
            if st is None:p.stdin.write(f.tobytes())
            else:cv2.imwrite(f'chk/{t:06.2f}.jpg',f)
            n+=1
    if not st:p.stdin.close();print(p.wait(),n)
