"""Reel: Claude se game kaise banate hain. comp.py | comp.py still t1,t2 | comp.py part a b out"""
import cv2,numpy as np,json,subprocess,sys,math,cairocffi as cr
P=json.load(open('plan.json'));FPS=30;W,H=1080,1920
Y=(1,.80,.12);WH=(1,1,1);RD=(1,.30,.28);GN=(.36,.95,.66);CY=(.26,.88,1);NV=(.06,.07,.16);OR=(1,.60,.08)
def face(c,z,b=1):c.select_font_face('Poppins Black' if b==1 else 'Poppins ExtraBold' if b==0 else 'Poppins');c.set_font_size(z)
sc=cr.Context(cr.ImageSurface(cr.FORMAT_ARGB32,8,8))
def tw(t,z,b=1):face(sc,z,b);return sc.text_extents(t)[4]
def surf(w,h):s=cr.ImageSurface(cr.FORMAT_ARGB32,w,h);c=cr.Context(s);c.set_line_join(1);c.set_line_cap(1);return s,c
def arr(s):w,h=s.get_width(),s.get_height();return np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).copy()
def rr(c,x,y,w,h,r):c.new_sub_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.1416);c.arc(x+r,y+r,r,3.1416,4.712);c.close_path()
def tx(c,t,x,y,z,col=WH,b=1,al='c',ol=0,oc=(.03,.03,.10,.92)):
    face(c,z,b);a=c.text_extents(t)[4];x0=x-a/2 if al=='c' else x-a if al=='r' else x;c.move_to(x0,y);c.text_path(t)
    if ol:c.set_source_rgba(*oc);c.set_line_width(ol);c.stroke_preserve()
    c.set_source_rgba(*(tuple(col)+(1,))[:4]);c.fill();return a
MEMO={}
def memo(fn):
    def g(*a):
        k=(fn.__name__,)+a
        if k not in MEMO:MEMO[k]=fn(*a)
        return MEMO[k]
    return g
cl=lambda u:min(1,max(0,u));sm=lambda u:(lambda u:u*u*(3-2*u))(cl(u));eo=lambda u:1-(1-cl(u))**3
def spring(t,f=2.6,d=6.):return 0 if t<=0 else 1-math.exp(-d*t)*math.cos(2*math.pi*f*t)
q=lambda v,n=12:round(v*n)/n
def over(f,b,x=0,y=0,a=1.):
    h,w=b.shape[:2];x,y=int(round(x)),int(round(y));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=.01:return
    b=b[y0-y:y1-y,x0-x:x1-x];r=f[y0:y1,x0:x1]
    if a<1:b=cv2.convertScaleAbs(b,alpha=a)
    f[y0:y1,x0:x1]=cv2.add(cv2.multiply(r,cv2.merge([255-b[...,3]]*3),scale=1/255),b[...,:3])
def scaled(b,g):
    if abs(g-1)<.004:return b
    return cv2.resize(b,None,fx=max(.02,g),fy=max(.02,g),interpolation=cv2.INTER_LINEAR if g>.6 else cv2.INTER_AREA)
def cover(f,b,cx,cy,g=1.,a=1.,rot=0):
    if g<=.03:return
    if rot:
        h,w=b.shape[:2];d=int(math.hypot(w,h)*g)+4;M=cv2.getRotationMatrix2D((w/2,h/2),rot,g);M[:,2]+=[d/2-w/2,d/2-h/2];b=cv2.warpAffine(b,M,(d,d),flags=cv2.INTER_LINEAR)
    else:b=scaled(b,g)
    over(f,b,cx-b.shape[1]/2,cy-b.shape[0]/2,a)
def rounded(img,r=44,edge=None):
    h,w=img.shape[:2];s,c=surf(w,h);rr(c,2,2,w-4,h-4,r);c.set_source_rgb(1,1,1);c.fill();m=arr(s)[...,3];o=cv2.merge([cv2.multiply(img[...,i],m,scale=1/255) for i in range(3)]+[m])
    if edge:
        s,c=surf(w,h);rr(c,5,5,w-10,h-10,r);c.set_source_rgba(*edge);c.set_line_width(8);c.stroke();e=arr(s);o=cv2.add(cv2.multiply(o,cv2.merge([255-e[...,3]]*4),scale=1/255),e)
    return o
def card3(f,b,cx,cy,g=1.,rx=0,ry=0,rz=0,a=1.,sh=.55,glint=None):
    """a flat picture turned in space, with a soft shadow"""
    if g<=.03 or a<=.01:return
    h,w=b.shape[:2];D=1900.;rx,ry,rz=[math.radians(v) for v in(rx,ry,rz)]
    pts=[]
    for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
        x*=g;y*=g;x,y=x*math.cos(rz)-y*math.sin(rz),x*math.sin(rz)+y*math.cos(rz);z=-x*math.sin(ry);x=x*math.cos(ry);z+=y*math.sin(rx);y=y*math.cos(rx);k=D/(D+z);pts.append((cx+x*k,cy+y*k))
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(pts))
    if glint is not None and -.3<glint<1.3:
        b=b.copy();xx=np.arange(w)[None,:]/w+np.arange(h)[:,None]/h*.35;gl=np.clip(1-np.abs(xx-glint*1.35)/.09,0,1)*70;gl=cv2.multiply(gl.astype(np.uint8),b[...,3],scale=1/255);b[...,:3]=cv2.add(b[...,:3],cv2.merge([gl]*3))
    o=cv2.warpPerspective(b,M,(W,H),flags=cv2.INTER_LINEAR)
    if sh:
        m=cv2.resize(o[...,3],(W//8,H//8),interpolation=cv2.INTER_AREA);m=cv2.GaussianBlur(np.roll(m,4,0),(0,0),5);m=cv2.resize(m,(W,H));f[:]=cv2.multiply(f,cv2.merge([255-cv2.convertScaleAbs(m,alpha=sh*a)]*3),scale=1/255)
    over(f,o,0,0,a)
# ---------- footage
CAP={}
def raw(n,k):
    c=CAP.get(n);k=int(k)
    if c is None:v=cv2.VideoCapture(f'clips/{n}.mp4');c=CAP[n]=[v,-1,None,int(v.get(7))]
    k=min(c[3]-1,max(0,k))
    if k==c[1]:return c[2].copy()
    if k<c[1] or k>c[1]+12:c[0].set(1,k);c[1]=k-1
    while c[1]<k:ok,i=c[0].read();c[1]+=1
    if ok:c[2]=i
    return c[2].copy()
v1l=np.clip(255*(np.arange(256)/255)**1.35*.90,0,255).astype(np.uint8)
def vid(n,k,blend=False):
    if blend and k%1>.08:f=cv2.addWeighted(raw(n,int(k)),1-k%1,raw(n,int(k)+1),k%1,0)
    else:f=raw(n,k)
    if n.startswith('v1_'):f=cv2.LUT(f,v1l.reshape(1,256))
    return f
def zoom(f,z,cx=.5,cy=.5,rot=0,dx=0,dy=0):
    M=cv2.getRotationMatrix2D((W*cx,H*cy),rot,z);M[:,2]+=[dx,dy];return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def backing(f,dim=.42):
    if f.shape[1]>f.shape[0]:x=f.shape[1]//2;w=int(f.shape[0]*9/32);f=f[:,x-w:x+w]
    b=cv2.GaussianBlur(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA),(0,0),5);return cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC),alpha=dim)
def shake(f,t,amp,seed=0):
    if t<0 or amp*math.exp(-9*t)<.6:return f
    e=amp*math.exp(-9*t);return cv2.warpAffine(f,np.float32([[1,0,e*math.sin(t*95+seed)],[0,1,e*math.cos(t*83+seed)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
# ---------- graphics
@memo
def sticker(big):
    z=1.0;w,h=(900,330) if big else (820,212);s,c=surf(w+40,h+40);c.translate(20,14)
    for i in range(6):rr(c,-i*2,6+i*2,w+i*4,h,46);c.set_source_rgba(0,0,0,.05);c.fill()
    rr(c,0,0,w,h,44);c.set_source_rgba(1,1,1,.985);c.fill()
    c.save();c.arc(72,70,34,0,6.3);c.clip();g=cr.LinearGradient(30,30,110,110);g.add_color_stop_rgb(0,.45,.55,.95);g.add_color_stop_rgb(1,.2,.85,.8);c.set_source(g);c.paint();c.restore()
    c.set_source_rgb(1,1,1);c.arc(72,60,12,0,6.3);c.fill();c.arc(72,98,23,3.1416,6.283);c.fill()
    for x,l in((124,150),(284,60)):rr(c,x,38,l,20,10);c.set_source_rgb(.80,.81,.86);c.fill()
    tx(c,'ka comment',362,56,27,(.50,.51,.60),0,'l')
    if big:tx(c,'Bhai Claude se game',124,142+10,61,NV,1,'l');tx(c,'kaise',124,228+10,61,(.93,.22,.36),1,'l');tx(c,'banate hain?',124+tw('kaise ',61),238,61,NV,1,'l');tx(c,'Asli comment, 29 Dec',124,296,28,(.50,.51,.60),0,'l')
    else:tx(c,'Bhai Claude se game',124,118,48,NV,1,'l');tx(c,'kaise banate hain?',124,176,48,NV,1,'l')
    return arr(s)
@memo
def title(t,z,col,ol=26):
    w=int(tw(t,z))+90;h=int(z*1.45)+40;s,c=surf(w,h);tx(c,t,w/2,z*1.08+10,z,col,1,'c',ol);return arr(s)
@memo
def chip(t,bg,fg,z=44):
    w=int(tw(t,z))+64;h=int(z*1.75);s,c=surf(w,h);rr(c,2,2,w-4,h-4,h/2-2);c.set_source_rgba(*(tuple(bg)+(1,))[:4]);c.fill();tx(c,t,w/2,h/2+z*.36,z,fg);return arr(s)
@memo
def pill_med():
    s,c=surf(460,220);c.translate(230,110)
    rr(c,-190,-80,380,160,80);c.set_source_rgba(0,0,0,.35);c.fill();c.translate(0,-8);rr(c,-190,-80,380,160,80);c.clip();c.rectangle(-190,-80,190,160);c.set_source_rgb(1,.62,.05);c.fill();c.rectangle(0,-80,190,160);c.set_source_rgb(.97,.97,.98);c.fill()
    c.rectangle(-6,-80,12,160);c.set_source_rgba(0,0,0,.10);c.fill();rr(c,-150,-60,300,30,15);c.set_source_rgba(1,1,1,.55);c.fill();c.rectangle(-190,40,380,40);c.set_source_rgba(0,0,0,.12);c.fill();c.reset_clip();return arr(s)
def arrow(f,x0,y0,x1,y1,u,col=WH):
    if u<=0:return
    s,c=surf(W,H);cxm,cym=(x0+x1)/2+(y1-y0)*.22,(y0+y1)/2-(x1-x0)*.22;n=24;pts=[((1-v)**2*x0+2*v*(1-v)*cxm+v*v*x1,(1-v)**2*y0+2*v*(1-v)*cym+v*v*y1) for v in np.linspace(0,cl(u),n)]
    for lw,cc in((22,(.03,.03,.1,.9)),(11,tuple(col)+(1,))):
        c.set_source_rgba(*cc);c.set_line_width(lw);c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.stroke()
        if u>=.95:
            a=math.atan2(pts[-1][1]-pts[-3][1],pts[-1][0]-pts[-3][0])
            for d in(2.5,-2.5):c.move_to(*pts[-1]);c.line_to(pts[-1][0]+44*math.cos(a+d),pts[-1][1]+44*math.sin(a+d));c.stroke()
    over(f,arr(s))
def ring(f,cx,cy,rx,ry,t):
    s,c=surf(W,H);a0=t*7
    for lw,cc in((26,(.03,.03,.1,.85)),(13,RD+(1,))):
        for o in(0,math.pi):
            c.save();c.translate(cx,cy);c.scale(1,ry/rx);c.new_path();c.arc(0,0,rx,a0+o,a0+o+2.3);c.restore();c.set_source_rgba(*cc);c.set_line_width(lw);c.stroke();a=a0+o+2.3;x,y=cx+rx*math.cos(a),cy+ry*math.sin(a);d=math.atan2(ry*math.cos(a),-rx*math.sin(a))
            for g in(2.55,-2.55):c.move_to(x,y);c.line_to(x+42*math.cos(d+g),y+42*math.sin(d+g));c.stroke()
    over(f,arr(s))
@memo
def stamp(t,col,z=130):
    w=int(tw(t,z))+110;h=int(z*1.75);s,c=surf(w,h);rr(c,10,10,w-20,h-20,30);c.set_source_rgba(.05,.02,.05,.80);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(14);c.stroke();tx(c,t,w/2,h/2+z*.36,z,col);return arr(s)
@memo
def promptbox(n,sent):
    s,c=surf(940,330);rr(c,10,10,920,300,54);c.set_source_rgba(.11,.11,.15,.97);c.fill_preserve();c.set_source_rgba(1,1,1,.16);c.set_line_width(4);c.stroke()
    t='cricket game bana do'[:n];tx(c,t if n else ' ',62,122,62,WH,0,'l');x=62+tw(t,62,0)
    if not sent:c.rectangle(x+8,72,5,64);c.set_source_rgb(1,.62,.35);c.fill()
    c.arc(862,240,40,0,6.3);c.set_source_rgb(.88,.48,.32);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(9);c.move_to(862,260);c.line_to(862,222);c.move_to(845,238);c.line_to(862,221);c.line_to(879,238);c.stroke();tx(c,'1 prompt',62,255,36,(.62,.62,.70),0,'l');return arr(s)
@memo
def vnum(n,pop):
    s,c=surf(W,330);g=1+.16*pop;c.translate(W/2,170);c.scale(g,g);a=tw(str(n),230);b=tw('/66',90);x=-(a+b+14)/2;tx(c,str(n),x,112,220,Y,1,'l',28);tx(c,'/66',x+a+14,112,90,WH,1,'l',20);tx(c,'VERSION',0,-72,48,WH,1,'c',14);return arr(s)
def ticks(f,v,y=1400):
    s,c=surf(W,60);w=900/66
    for i in range(66):on=i<v;rr(c,90+i*w,8 if on else 16,w-4,44 if on else 28,4);c.set_source_rgba(*((Y+(1,)) if on else (1,1,1,.28)));c.fill()
    over(f,arr(s),0,y)
@memo
def stepcard(i):
    T=[('IDEA','CHHOTA'),('RULES','PEHLE'),('KHUD','KHELO'),('EK CHEEZ','EK BAAR')][i];col=(CY,Y,(1,.45,.42),GN)[i];s,c=surf(440,520);g=cr.LinearGradient(0,0,440,520);g.add_color_stop_rgb(0,.15,.17,.36);g.add_color_stop_rgb(1,.06,.07,.18);rr(c,8,8,424,504,48);c.set_source(g);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(8);c.stroke();tx(c,str(i+1),220,250,240,col);tx(c,T[0],220,365,62 if len(T[0])<7 else 56,WH);tx(c,T[1],220,440,62,WH);return arr(s)
@memo
def header(i,t):
    col=(CY,Y,(1,.45,.42),GN)[i];z=62;w=int(tw(t,z))+200;s,c=surf(w,140);rr(c,6,10,w-12,116,58);c.set_source_rgba(.05,.06,.15,.94);c.fill_preserve();c.set_source_rgb(*col);c.set_line_width(6);c.stroke();c.arc(68,68,44,0,6.3);c.fill();tx(c,str(i+1),68,91,64,NV);tx(c,t,140,91,z,WH,1,'l');return arr(s)
def head(f,i,t,k):
    g=spring(k/30+.03,2.4,8);b=header(i,t);cover(f,b,W/2,318,.6+.4*g)
@memo
def bookmark(u):
    s,c=surf(300,330);c.translate(150,165)
    c.move_to(-75,-120);c.line_to(75,-120);c.line_to(75,120);c.line_to(0,55);c.line_to(-75,120);c.close_path();c.set_source_rgba(.03,.03,.1,.85);c.set_line_width(34);c.stroke_preserve();c.set_source_rgb(1,1,1);c.set_line_width(16);c.stroke_preserve();c.save();c.clip();c.rectangle(-90,130-260*u,180,280);c.set_source_rgb(*Y);c.fill();c.restore();return arr(s)
@memo
def line2(t,mark,u):
    z=66;w=int(tw(t,z))+190;s,c=surf(w,130);rr(c,4,8,w-8,112,36);c.set_source_rgba(.05,.06,.15,.92);c.fill();col=RD if mark=='x' else GN;c.arc(66,64,34,0,6.3);c.set_source_rgb(*col);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(10)
    if mark=='x':c.move_to(53,51);c.line_to(79,77);c.move_to(79,51);c.line_to(53,77)
    else:c.move_to(50,65);c.line_to(62,78);c.line_to(83,51)
    c.stroke();tx(c,t,122,88,z,WH if mark!='x' else (.75,.76,.82),1,'l')
    if mark=='x' and u>0:c.set_source_rgb(*RD);c.set_line_width(10);c.move_to(116,66);c.line_to(116+(tw(t,z)+12)*u,66);c.stroke()
    return arr(s)
@memo
def balls(n):
    s,c=surf(760,130)
    for i in range(6):
        x=70+i*124;c.arc(x,65,46,0,6.3);c.set_source_rgba(*((.86,.13,.15,1) if i<n else (1,1,1,.22)));c.fill()
        if i<n:
            c.set_source_rgba(1,1,1,.9);c.set_line_width(4)
            for d in(-9,9):c.arc(x+d*6.2,65,56,(3.1416-.62 if d>0 else -.62),(3.1416+.62 if d>0 else .62));c.stroke()
    return arr(s)
@memo
def ticket(t,sub):
    s,c=surf(800,200);rr(c,8,14,784,170,30);c.set_source_rgba(0,0,0,.35);c.fill();rr(c,6,6,784,170,30);c.set_source_rgb(.99,.98,.95);c.fill();rr(c,6,6,26,170,13);c.set_source_rgb(*RD);c.fill();c.save();c.translate(106,90);c.scale(1.05,1.05);c.set_source_rgb(*RD);c.set_line_width(8)
    for a in(-38,0,38):
        for d in(-1,1):c.move_to(0,a*.35);c.line_to(d*46,a*.9);c.stroke()
    c.scale(.8,1);c.arc(0,0,33,0,6.3);c.fill();c.restore();tx(c,t,184,88,min(50,int(50*570/tw(t,50))),NV,1,'l');tx(c,sub,184,142,34,(.45,.46,.55),0,'l');return arr(s)
@memo
def commentcard(n,sent):
    s,c=surf(960,360);rr(c,10,18,940,330,54);c.set_source_rgba(0,0,0,.3);c.fill();rr(c,10,8,940,330,54);c.set_source_rgba(.98,.98,.99,1);c.fill();tx(c,'COMMENT',62,86,46,NV,1,'l');tx(c,'@technibaba',898,82,34,(.5,.51,.6),0,'r')
    rr(c,54,122,620,170,40);c.set_source_rgb(.90,.91,.95);c.fill();t='GAME'[:n];tx(c,t or ' ',94,250,118,NV,1,'l')
    if not sent:c.rectangle(102+tw(t,118),154,7,106);c.set_source_rgb(.93,.22,.36);c.fill()
    rr(c,704,122,196,170,40);c.set_source_rgb(*(GN if sent else Y));c.fill();c.set_source_rgb(*((1,1,1) if sent else NV));c.set_line_width(17)
    if sent:c.move_to(764,208);c.line_to(792,238);c.line_to(842,178)
    else:c.move_to(802,246);c.line_to(802,170);c.move_to(768,203);c.line_to(802,169);c.line_to(836,203)
    c.stroke();return arr(s)
@memo
def dmcard():
    s,c=surf(820,300);rr(c,10,10,800,280,50);g=cr.LinearGradient(0,0,820,300);g.add_color_stop_rgb(0,.36,.30,.95);g.add_color_stop_rgb(1,.75,.25,.85);c.set_source(g);c.fill();rr(c,50,55,150,190,22);c.set_source_rgb(1,1,1);c.fill()
    for i in range(5):rr(c,74,86+i*28,(100,76,100,58,84)[i],12,6);c.set_source_rgb(*((.75,.25,.85) if i==0 else (.80,.81,.88)));c.fill()
    tx(c,'STARTER PROMPT',236,135,58,WH,1,'l');tx(c,'aapke DM mein',236,205,46,(1,1,1,.9),0,'l');return arr(s)
@memo
def bub(year,i):
    s,c=surf(900,190);rr(c,250,40,630,120,44);c.set_source_rgb(*((.10,.52,.36) if i<3 else (.88,.24,.30)));c.fill();tx(c,'Is saal game banaunga',565,117,50,WH,0);tx(c,year,220,120,58,Y if i==3 else WH,1,'r',14);return arr(s)
@memo
def followbtn(on,g):
    w=620;s,c=surf(w+40,190);c.translate((w+40)/2,95);c.scale(g,g);rr(c,-w/2,-72,w,144,44);c.set_source_rgb(*((.20,.22,.32) if on else (.10,.45,1)));c.fill();tx(c,'FOLLOWING' if on else 'FOLLOW',0,28,80,WH);return arr(s)
def cracks():
    r=np.random.default_rng(11);s,c=surf(W,H);x0,y0=560,900;rings=[]
    for i in range(17):
        a=i/17*6.283+r.uniform(-.12,.12);p=[(x0,y0)];d=0
        while d<1500:d+=r.uniform(90,210);a+=r.uniform(-.11,.11);p.append((x0+d*math.cos(a),y0+d*math.sin(a)))
        rings.append(p)
        for lw,cc in((9,(1,1,1,.28)),(3.5,(1,1,1,.95))):c.set_line_width(lw);c.set_source_rgba(*cc);c.move_to(*p[0]);[c.line_to(*z) for z in p[1:]];c.stroke()
    for j in(1,2,3):
        for i in range(17):
            if r.random()<.72:a,b=rings[i][j],rings[(i+1)%17][j];c.set_line_width(3);c.set_source_rgba(1,1,1,.8);c.move_to(*a);c.line_to(*b);c.stroke()
    return arr(s)
CR=None
@memo
def live(two):
    s,c=surf(W,120);it=[('LIVE APPS','0',RD),('CLOSED TEST','1',GN)];z=36;ws=[tw(t,z,0)+116 for t,_,_ in it];x=(W-sum(ws)-22)/2
    for (t,v,col),w in zip(it,ws):
        rr(c,x,16,w,76,38);c.set_source_rgba(.04,.04,.12,.86);c.fill_preserve();c.set_line_width(4);c.set_source_rgb(*col);c.stroke();tx(c,t,x+28,67,z,WH,0,'l');tx(c,v,x+w-42,73,52,col);x+=w+22
    return arr(s)
# ---------- shots.  s['m'] = moments in seconds from the shot's start
EV=[('v1_side_Swing',1,40),('v2_side_Drive',6,18),('v3_side_CoverDrive',16,18),('v4_side_CoverDrive',22,18),('v5_side_CoverDrive',37,18),('o_Bat_CoverDrive',59,18),('s_CoverDrive',66,53)]
def frame(s,k):
    n=s['n'];t=k/30;m=s['m'];D=s['f']/30
    if n=='cap1':
        f=vid('v1_hero_Loft',4+k*.42,True);f=zoom(f,1.02+.16*eo(t/D),.5,.56);cover(f,sticker(False),W/2,350,.9+.1*spring(t+.25),rot=1.2*math.sin(t*2));return f
    if n=='cap2':
        f=vid('v1_front_Loft',36+min(k*.8,12),True);z=1.0+.10*eo(t/.18)+.03*t;f=zoom(f,z,.5,.55,dy=150);f=shake(f,t,22)
        g=spring(t-.02,2.2,6);cover(f,title('CAPSULE',190,OR,36),W/2,350,.5+.5*g)
        if t>.35:u=spring(t-.35,2.0,5);cover(f,pill_med(),830,1290-(1-u)*500,.62,rot=-28+60*(1-u))
        if t>m[0]:arrow(f,250,840,440,960,(t-m[0])/.2);cover(f,chip('haath? nahi hain',(1,1,1),NV,48),250,785,spring(t-m[0],2.4,8))
        return f
    if n=='now':
        k0=30+k*1.15;f=vid('h_LoftOff',k0,True);h=(53-30)/1.15/30;f=zoom(f,1.30-.24*eo(t/.45)+.04*t,.5,.52);f=shake(f,t-h,26);g=spring(t-.05,2.4,7)
        cover(f,title('7 DIN BAAD',150,Y,32),W/2,400,.4+.6*g);return f
    if n=='roar':f=vid('r_six',92+k);f=zoom(f,1.04+.10*t,.5,.5);cover(f,title('SIX',300,Y,40),W/2,430,.3+.7*spring(t,2.6,6),rot=-4);return f
    if n=='ask1':
        f=backing(vid('v5_play0',300+k),.55);u=eo(t/.35);b=sticker(True);card3(f,b,W/2,830+30*math.sin(t*1.6),1.02*(.55+.45*u)+.05*t,rx=10*(1-u)+4*math.sin(t*1.3),ry=-34*(1-u)+7*math.sin(t*1.1+.6),glint=(t-.5)/.8);return f
    if n=='prompt':
        f=backing(vid('v2_play0',200+k),.50);nb=m[0];ty=int(max(0,t-.18)/max(.3,m[1]-.18)*20)+1;sent=t>m[1];b=promptbox(min(20,ty) if t>.12 else 0,sent);u=eo(t/.3)
        if t<nb:card3(f,b,W/2,860,.9+.1*u,rx=14*(1-u)+3,ry=16*(1-u)-4*math.sin(t*2),glint=(t-m[1])/.5 if sent else None)
        else:
            d=t-nb;card3(f,b,W/2,860+min(900,1300*max(0,d-.42)**2*3),1,rx=3,ry=-6,rz=-3-26*eo((d-.40)/.8) if d>.4 else -3);cover(f,stamp('NAHI BANTA',RD,132),W/2,900 if d<9 else 0,1+.9*max(0,1-d/.13),rot=8);f=shake(f,d,30)
        return f
    if n=='evo':
        u=t/D*(len(EV)+.9);i=min(len(EV)-1,int(u));p=-17+(t/D)*52;a=u-i
        def im(j):c,_,h=EV[j];return vid(c,h+p,True)
        f=im(i)
        if a>.72 and i<len(EV)-1:
            b=im(i+1);x=int(W*sm((a-.72)/.28));f[:,:x]=b[:,:x]
            if 0<x<W:
                x0=max(0,x-26);gl=np.linspace(0,1,x+10-x0)[None,:,None]**2*230 if x+10<=W else None
                if gl is not None:f[:,x0:x+10]=np.clip(f[:,x0:x+10]+gl,0,255).astype(np.uint8)
        f=zoom(f,1.12+.10*t/D,.5,.60);j=i+1 if a>.86 and i<len(EV)-1 else i;v=EV[j][1]
        if j<len(EV)-1:v=int(v+(EV[j+1][1]-v)*sm(max(0,a if j==i else 0)*.9))
        ticks(f,v,1392);cover(f,vnum(v,q(max(0,1-(a if a<.86 else 0)/.25),3)),W/2,392);return f
    if n=='line':
        p=-17+k*1.05;f=backing(vid('w_Evening_bowl',k),.6);h0=17/1.05/30
        for i,(c,v,h) in enumerate(EV):
            L=i==6;g=vid(c,h+p,True)[560:1660,150:950] if not L else vid(c,h+p,True)[640:1560,20:1060];sz=(300,412) if not L else (560,495);cx,cy=((W/2+(i%3-1)*320),(610,1032)[i//3]) if not L else (W/2,1505);g=cv2.resize(g,sz,interpolation=cv2.INTER_AREA);g=rounded(g,30,(Y if L else WH)+(1,));u=eo((t-.035*i)/.24)
            card3(f,g,cx,cy+(1-u)*700,.7+.3*u,rx=-30*(1-u),ry=(1-(i%3))*10 if not L else 0,sh=.4);cover(f,chip('v'+str(v),Y if L else (.05,.06,.15,.95),NV if L else WH,38),cx,cy-sz[1]/2+30 if not L else cy-sz[1]/2+20,spring(t-.2-.03*i,2.4,8))
        cover(f,title('EK HI SHOT',112,WH,28),W/2,318,.5+.5*spring(t-.05));return shake(f,t-h0,14)
    if n=='bug':
        fr=min(52,k*1.05);f=vid('v3_front_Dismissed',fr);fz=m[0]
        if t<fz:f=zoom(f,1.10+.05*t,.5,.55)
        else:
            d=t-fz;u=eo(d/.22);f=zoom(f,1.12+.50*u+.05*d,.52,.52,rot=-3*u);g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=cv2.addWeighted(f,.72,g,.28,0);f=shake(f,d,26);ring(f,575,990,235,74,d+.2)
            if d>.25:cover(f,chip('CHHAATI IDHAR',WH,NV,46),300,640,spring(d-.25,2.4,8),rot=4)
            if d>.55:cover(f,chip('PAIR UDHAR',RD,WH,46),800,1330,spring(d-.55,2.4,8),rot=-4)
        cover(f,chip('ASLI BUG',RD,WH,50),W/2,300,spring(t+.05,2.4,8));return f
    if n=='steps':
        f=backing(vid('w_Night_bowl',k),.75)
        for i in range(4):
            u=eo((t-.06*i)/.32);x=(300,780)[i%2];y=(610,1150)[i//2];card3(f,stepcard(i),W/2+(x-W/2)*u,880+(y-880)*u,.55+.40*u,rx=12*(1-u),ry=(-50 if i%2 else 50)*(1-u)+(6 if i%2 else -6)*math.sin(t*2),rz=(1-u)*40*(1 if i%2 else -1),glint=(t-.6-.08*i)/.6,sh=.4)
        if t>m[0]:d=t-m[0];cover(f,bookmark(q(sm(d/.4))),W/2,880,.3+.8*spring(d,2.2,6))
        return f
    if n=='s1':
        a=1062+k;b=vid('c_tall',a);f=backing(b,.5);u=eo(t/.35);c=rounded(cv2.resize(b[250:1750],(720,1000),interpolation=cv2.INTER_AREA),46,(.26,.88,1,1));card3(f,c,W/2,910,.80+.20*u,rx=8*(1-u),ry=26*(1-u)+5*math.sin(t*1.4),sh=.5)
        if t>m[0]:cover(f,line2('Poora match','x',q(sm((t-m[0]-.25)/.3))),W/2,560,spring(t-m[0],2.4,8))
        if t>m[1]:cover(f,line2('Sirf aakhri over','v',0),W/2,710,spring(t-m[1],2.4,8));cover(f,balls(min(6,1+int((t-m[1]-.1)/.11)) if t>m[1]+.1 else 0),W/2,1365,1)
        head(f,0,'IDEA CHHOTA',k);return f
    if n=='s2':
        sw=m[2];a=vid('v1_play0',70+k*.72)
        if t>sw:b=vid('v3_play0',139+(t-sw)*30);u=sm((t-sw)/.35);y=int(H*u);f=a.copy();f[:y]=b[:y];(f.__setitem__(slice(max(0,y-6),y+6),(255,255,255)) if 0<y<H else None)
        else:f=a
        f=zoom(f,1.0+.05*t/D,.5,.6);R=['6 gend','17 run chahiye','Out matlab khatam']
        if t<sw+.1:
            for i,r in enumerate(R):
                d=t-m[0]-i*(m[1]-m[0])/3
                if d>0:cover(f,line2(r,'v',0),W/2,600+i*140,spring(d,2.4,8))
        head(f,1,'RULES PEHLE' if t<sw else 'GRAPHICS BAAD MEIN',k if t<sw else (t-sw)*30);return f
    if n=='s3':
        f=vid('v2_play0',150+k);f=zoom(f,1.04+.05*t/D,.5,.5);f=cv2.convertScaleAbs(f,alpha=.62)
        TK=[('Haath bat se chipke','theek kiya: 24 Dec'),('Kamar ulti ghoomi','theek kiya: 23 Dec'),('Ball haath se door','catch theek: 23 Dec'),('Toss mein purana batter','theek kiya: 29 Dec')]
        for i,(a,b) in enumerate(TK):
            d=t-m[0]-i*m[1]
            if d>0:u=eo(d/.2);cover(f,ticket(a,b),W/2+(1-u)*900*(1 if i%2 else -1),570+i*205,1,rot=(2.2 if i%2 else -2.2)*(1+3*(1-u)))
        head(f,2,'KHUD KHELO',k);return f
    if n=='s4':
        A=[('o_fans','w_Day_fans',20,30,'CROWD'),('w_Day_roar','w_Night_roar',10,10,'RAAT'),('v5_side_CoverDrive','s_CoverDrive',6,41,'BATSMAN')];d=D/3;i=min(2,int(t/d));tt=t-i*d;x,y,o,p,l=A[i];r=2 if i==2 else 1;a=vid(x,o+tt*30*r*.8);b=vid(y,p+tt*30*r*.8);u=sm((tt-.18)/.36);c=int(W*u);f=a;f[:,:c]=b[:,:c]
        if 0<c<W:f[:,max(0,c-6):c+6]=255
        f=zoom(f,1.05+.05*tt,.5,.55)
        for j in range(3):
            on=j<i or(j==i and tt>.5);cover(f,line2(A[j][4],'v',0) if on else chip(A[j][4],(.05,.06,.15,.85),(.7,.72,.8),52),(190,515,865)[j],1390,(.55+.15*spring(tt-.5,2.4,8) if on and j==i else .7),1 if j<=i else .6)
        head(f,3,'EK BAAR MEIN EK CHEEZ',k);return f
    if n=='ask':
        f=cv2.convertScaleAbs(vid('w_Night_wave',10+k*.5),alpha=.72);u=eo(t/.32);ty=m[0];post=m[1];nn=int(cl((t-ty)/max(.2,post-ty-.12))*4+.01);sent=t>post
        card3(f,commentcard(nn,sent),W/2,880,1.0*(.6+.4*u)*(1-.05*max(0,1-abs(t-post)/.09)),rx=16*(1-u),ry=-28*(1-u)+4*math.sin(t*1.5),glint=(t-post)/.5 if sent else None)
        if t<ty:cover(f,title('STARTER PROMPT',104,Y,28),W/2,520,.5+.5*spring(t-.05))
        else:cover(f,title('LIKHO: GAME',126,Y,30),W/2,520,.5+.5*spring(t-ty))
        if sent:d=t-post;v=spring(d-.1,2.,6);card3(f,dmcard(),W/2,1240+(1-v)*500,.95,rx=-10*(1-v),ry=5*math.sin(t*2),glint=(d-.45)/.6)
        return f
    if n=='share':
        f=backing(vid('w_Evening_bowl',k),.62);s_,c=surf(960,170);rr(c,10,10,940,150,46);c.set_source_rgba(.06,.09,.12,.95);c.fill();c.arc(92,85,46,0,6.3);c.set_source_rgb(*OR);c.fill();tx(c,'W',92,106,60,WH);tx(c,'Wo Dost',166,80,50,WH,1,'l');tx(c,'last seen: har New Year',166,130,34,(.65,.7,.75),0,'l');over(f,arr(s_),60,360)
        for i,y in enumerate(('2023','2024','2025','2026')):
            d=t-m[0]-i*m[1]
            if d>0:v=spring(d,2.6,8);cover(f,bub(y,i),W/2+(1-v)*200,630+i*165,.6+.4*v)
        if t>m[2]:cover(f,stamp('USKO BHEJO',Y,104),W/2,1335,1+.8*max(0,1-(t-m[2])/.13),rot=5)
        return f
    if n=='follow':
        global CR
        f=vid('r_bowled',20+k*.8,True);f=zoom(f,1.05+.06*t/D,.5,.5);ck=m[1]
        if t<ck:cover(f,title('AGLA EPISODE',112,WH,28),W/2,430,.5+.5*spring(t-m[0]+.0)) if t>m[0] else None
        if t>=ck:
            if CR is None:CR=cracks()
            d=t-ck;f=zoom(f,1.04,.5,.5,rot=.8);over(f,CR);f=shake(f,d,40);cover(f,title('TESTERS',150,RD,32),W/2,390,.5+.5*spring(d));cover(f,title('vs MERA GAME',112,WH,28),W/2,530,.5+.5*spring(d-.06))
        tp=m[2];g=1-.08*max(0,1-abs(t-tp)/.1);cover(f,followbtn(t>tp,1.),W/2,1290,g*(.5+.5*spring(t+.02,2.2,7)));return f
    raise SystemExit('no shot '+n)
# ---------- finish
LUT=np.clip(255*((np.arange(256)/255)**.95*1.04-.012),0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W];v=1-.20*np.clip(((xx/W-.5)**2*1.6+(yy/H-.5)**2*1.9),0,1);VG=cv2.merge([(v*255).astype(np.uint8)]*3)
rg=np.random.default_rng(1);GR=[cv2.merge([rg.integers(0,7,(H,W),dtype=np.uint8)]*3) for _ in range(5)]
def zoomblur(f,k):
    a=np.zeros((H//2,W//2,3),np.float32);qq=cv2.resize(f,(W//2,H//2),interpolation=cv2.INTER_AREA)
    for i in range(9):s=1+k*i/9;a=cv2.accumulate(cv2.warpAffine(qq,np.float32([[s,0,(1-s)*W/4],[0,s,(1-s)*H/4]]),(W//2,H//2)),a)
    return cv2.resize(cv2.convertScaleAbs(a,alpha=1/9),(W,H))
@memo
def capimg(words,upto,pop):
    lines=[[]];ww=0;sp=19;z=66
    for i,(w,kw) in enumerate(words):
        a=tw(w,z,1 if kw else 0)
        if ww+a>880 and lines[-1]:lines.append([]);ww=0
        lines[-1].append((i,w,kw,a));ww+=a+sp
    s,c=surf(W,90*len(lines)+50)
    for r,l in enumerate(lines):
        x=(W-sum(p[3] for p in l)-sp*(len(l)-1))/2
        for i,w,kw,a in l:
            if i<=upto:g=1+.16*pop if i==upto else 1;c.save();c.translate(x+a/2,56+90*r);c.scale(g,g);tx(c,w,0,24,z,Y if kw else WH,1 if kw else 0,'c',15);c.restore()
            x+=a+sp
    return arr(s)
def post(f,t,n,n_=''):
    f=cv2.LUT(f,LUT.reshape(1,256));g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);f=cv2.addWeighted(f,1.08,g,-.08,0)
    for c in P['cuts']:
        u=round((t-c)*30)
        if -3<=u<=2:f=zoomblur(f,{-3:.05,-2:.13,-1:.26,0:.22,1:.10,2:.04}[u])
    ca=sum(7*math.exp(-9*(t-h)) for h in P['ca'] if t>=h-1e-6)
    if ca>.6:
        b,gg,r=cv2.split(f);S=lambda c,s:cv2.warpAffine(c,np.float32([[s,0,(1-s)*W/2],[0,s,(1-s)*H/2]]),(W,H),borderMode=cv2.BORDER_REPLICATE);f=cv2.merge([S(b,1+ca/540),gg,S(r,1+ca/1800)])
    qq=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);m=cv2.subtract(qq,(185,185,185,0));m=cv2.addWeighted(cv2.GaussianBlur(m,(0,0),6),.14,cv2.GaussianBlur(m,(0,0),22),.17,0);f=cv2.add(f,cv2.resize(m,(W,H)));f=cv2.multiply(f,VG,scale=1/255);f=cv2.add(cv2.subtract(f,(3,3,3,0)),GR[n%5])
    for t0,k in P['flash']:
        a=k*max(0,1-(t-t0)/.13) if t>=t0-1e-6 else 0
        if a>0:f=cv2.addWeighted(f,1,np.full_like(f,255),a,0)
    over(f,live(1),0,108) if n_ not in('s2','s3') else None
    for a,b,w in P['small']:
        if a<=t<b:over(f,smalltx(w),0,1668)
    for c in P['caps']:
        if c['t'][0]-1e-6<=t<c['e']-1e-3:
            u=max(i for i,z in enumerate(c['t']) if z<=t+1e-6);b=capimg(tuple(map(tuple,c['w'])),u,round(max(0,1-(t-c['t'][u])/.12)*4)/4);over(f,b,0,1480)
    return f
@memo
def smalltx(w):a=tw(w,34,2);s,c=surf(W,64);rr(c,(W-a)/2-28,4,a+56,56,28);c.set_source_rgba(.03,.03,.10,.72);c.fill();tx(c,w,W/2,44,34,(1,1,1,.95),2);return arr(s)
def run(a,b,out):
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset veryfast -crf 12 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}".split(),stdin=subprocess.PIPE);n=0
    for s in P['shots']:
        for k in range(s['f']):
            if a<=n<b:p.stdin.write(post(frame(s,k),n/30,n,s['n']).tobytes())
            n+=1
    p.stdin.close();print(out,p.wait())
if __name__=='__main__':
    N=sum(s['f'] for s in P['shots'])
    if sys.argv[1:2]==['still']:
        T=sorted({min(N-1,round(float(x)*30)) for x in sys.argv[2].split(',')});n=0;I=[]
        for s in P['shots']:
            for k in range(s['f']):
                if n in T:
                    f=post(frame(s,k),n/30,n,s['n']);cv2.imwrite(f'chk/{n/30:06.2f}.jpg',f);g=cv2.resize(f,(360,640),interpolation=cv2.INTER_AREA);cv2.putText(g,f'{n/30:.2f} {s["n"]}',(6,630),0,.6,(0,0,255),2);I.append(g)
                n+=1
        c=int(sys.argv[3]) if len(sys.argv)>3 else 6
        while len(I)%c:I.append(np.zeros_like(I[0]))
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]))
    else:run(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
