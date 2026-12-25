"""real desk clip: slow motion, every screen replaced, then a push into the monitor. writes out/dA.mp4 out/dB.mp4 (1080x1920)"""
import cv2,numpy as np,subprocess,sys
SRC='desk.mp4';W,H=1080,1920
def grab(p):
    c=cv2.VideoCapture(p);F=[]
    while 1:
        o,f=c.read()
        if not o:return F
        F.append(f)
def seg(a,b,k,name):
    subprocess.run(f"ffmpeg -v error -y -i {SRC} -vf 'trim=start_frame={a}:end_frame={b},setpts={k}*(PTS-STARTPTS),minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1' -c:v libx264 -crf 12 /tmp/{name}.mp4",shell=True,check=True);return grab(f'/tmp/{name}.mp4')
game=grab('/tmp/game.mp4')
rg=np.random.default_rng(5)
def ide(w,h,seed):
    """our own made-up editor: coloured bars, no letters at all"""
    r=np.random.default_rng(seed);im=np.full((h,w,3),(48,30,22),np.uint8);cv2.rectangle(im,(0,0),(w,26),(70,46,34),-1);cv2.rectangle(im,(0,26),(int(w*.2),h),(58,38,28),-1)
    for i in range(int((h-60)/22)):
        y=48+i*22;cv2.rectangle(im,(18,y),(18+int(r.uniform(.05,.13)*w),y+7),(150,120,100),-1);x=int(w*.23)+int(r.integers(0,4))*22
        if r.random()<.13:continue
        for _ in range(int(r.integers(2,6))):
            l=int(r.uniform(.03,.13)*w);c=[(120,215,150),(235,190,110),(110,170,250),(225,220,215),(210,130,220)][r.integers(5)]
            if x+l<w-20:cv2.rectangle(im,(x,y),(x+l,y+7),c,-1)
            x+=l+10
    return im
I1,I2=ide(1280,800,1),ide(1280,800,2)
def track(F,ref,quads):
    """homography ref->frame for each quad from its own texture"""
    s=cv2.SIFT_create(5000);g=[cv2.cvtColor(f,6) for f in F];out={}
    for n,(q,sc) in quads.items():
        q=np.float32(q);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.clip(sc,[0,0],[W,H]))],255);k0,d0=s.detectAndCompute(g[ref],m);Hs=[None]*len(F);Hs[ref]=np.eye(3)
        for rng in(range(ref+1,len(F)),range(ref-1,-1,-1)):
            prev=np.eye(3)
            for i in rng:
                mm=np.zeros((H,W),np.uint8);p=cv2.perspectiveTransform(np.float32(sc)[None],prev)[0];cv2.fillPoly(mm,[np.int32(p)],255);mm=cv2.dilate(mm,np.ones((61,61),np.uint8));k,d=s.detectAndCompute(g[i],mm);ok=None
                if d is not None and len(k)>30:
                    mt=[a for a,b in cv2.BFMatcher().knnMatch(d0,d,k=2) if a.distance<.75*b.distance]
                    if len(mt)>14:
                        A=np.float32([k0[z.queryIdx].pt for z in mt]);B=np.float32([k[z.trainIdx].pt for z in mt]);M,inl=cv2.findHomography(A,B,cv2.RANSAC,4)
                        if M is not None and inl.sum()>12:ok=M
                if ok is None:print('lost',n,i);ok=prev
                Hs[i]=prev=ok
        C=np.array([cv2.perspectiveTransform(q[None],M)[0] for M in Hs]);K=np.array([.1,.2,.4,.2,.1]);P=np.pad(C,((2,2),(0,0),(0,0)),'edge');C=sum(P[j:j+len(C)]*K[j] for j in range(5));out[n]=C
    return out
def warpin(f,img,q,mask,Z):
    h,w=img.shape[:2];q=cv2.perspectiveTransform(np.float32(q)[None],Z)[0];M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
    o=cv2.warpPerspective(img,M,(W,H),flags=cv2.INTER_AREA if cv2.contourArea(q)<w*h else cv2.INTER_CUBIC);a=cv2.warpPerspective(np.full((h,w),255,np.uint8),M,(W,H));a=cv2.multiply(a,mask,scale=1/255);a=cv2.GaussianBlur(a,(0,0),1.0);a=cv2.merge([a]*3);return cv2.add(cv2.multiply(f,255-a,scale=1/255),cv2.multiply(o,a,scale=1/255))
def poly(q,g=0):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.round(q))],255);return cv2.dilate(m,np.ones((g,g),np.uint8)) if g else m
def grade(f):
    f=cv2.convertScaleAbs(f,alpha=1.12,beta=2);b,g,r=cv2.split(f);return cv2.merge([cv2.convertScaleAbs(b,alpha=1.04),g,cv2.convertScaleAbs(r,alpha=1.03)])
def occl(f):
    """what stands in front of a screen: hands, hair, chair are warm or neutral; the screens are blue"""
    q=cv2.GaussianBlur(f,(0,0),3).astype(np.int16);m=((q[...,0]-q[...,2])<4).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((13,13),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>9000:k[l==i]=255
    return cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((3,3),np.uint8))
def run(F,ref,quads,name,use,g0,zoom=0,still=None):
    T=track(F,ref,quads);wr=None if still else subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p out/{name}.mp4'.split(),stdin=subprocess.PIPE)
    for j,i in enumerate(use):
        if still and j not in still:continue
        f=F[i];oc=occl(f);z=max(0,(j-(len(use)-zoom))/max(1,zoom-1)) if zoom else 0;Z=np.eye(3)
        s=1+.10*j/len(use)
        c=np.float32([W/2,H/2]);Z=np.array([[s,0,c[0]*(1-s)],[0,s,c[1]*(1-s)],[0,0,1]])
        if z>0:
            q=T['mon'][i];ct=q.mean(0);k=np.exp(np.log(4.9)*z**1.7);b=cv2.perspectiveTransform(np.float32(ct)[None,None],Z)[0,0];cc=b+(c-b)*min(1,z**1.2*1.1);Z=np.array([[s*k,0,cc[0]-ct[0]*s*k],[0,s*k,cc[1]-ct[1]*s*k],[0,0,1]])
        o=cv2.warpPerspective(f,Z,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o=grade(o)
        for n,img in(('mon',cv2.convertScaleAbs(game[min(len(game)-1,g0+j)],alpha=.94)),('lap',I1),('left',I2)):
            if n not in T:continue
            m=255-oc if n!='left' else np.full((H,W),255,np.uint8)
            if n=='mon':
                for w_ in('lapo','lefto'):
                    if w_ in T:m=cv2.subtract(m,poly(T[w_][i]))
            m=cv2.warpPerspective(m,Z,(W,H));o=warpin(o,img,T[n][i],m,Z)
        if z>.35 and wr:o=cv2.addWeighted(o,1,cv2.blur(o,(1,1+int(24*z))),0,0)
        if wr:wr.stdin.write(o.tobytes())
        else:cv2.imwrite(f'chk/{name}_{j:03d}.jpg',o)
    if wr:wr.stdin.close();wr.wait()
    print(name,len(use))
if __name__=='__main__':
    st=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
    A=seg(0,12,4.4,'sA');B=seg(117,146,2.1,'sB');print(len(A),len(B))
    ma=[(304,414),(1168,348),(1173,820),(350,903)];la=[(603,882),(975,833),(1019,1050),(643,1114)];lo=[(595,858),(972,814),(1028,1078),(640,1140)];lf=[(4,984),(457,858),(566,1232),(122,1366)]
    run(A,18,{'mon':(ma,ma),'lap':(la,la),'lapo':(lo,la),'left':(lf,lf),'lefto':(lf,lf)},'dA',range(40),0,0,st)
    r=round((128-117)*2.1);mb=[(94,452),(969,441),(951,976),(139,931)];lb=[(343,934),(767,962),(740,1216),(311,1174)];lbo=[(346,912),(772,942),(744,1232),(308,1184)]
    run(B,r,{'mon':(mb,mb),'lap':(lb,lb),'lapo':(lbo,lb)},'dB',range(2,len(B)-2),46,16,st)
