import sys,cv2,numpy as np
out=sys.argv[1];w=int(sys.argv[2]);S=[]
for a in sys.argv[3:]:
    n,ks=a.split(':');c=cv2.VideoCapture((n if '/' in n else 'clips/'+n)+'.mp4');N=int(c.get(7))
    for k in ks.split(','):
        c.set(1,min(int(k),N-1));ok,i=c.read()
        i=cv2.resize(i,(214,380) if i.shape[0]>i.shape[1] else (420,236),interpolation=cv2.INTER_AREA);cv2.putText(i,f'{n.split("/")[-1]} {k}/{N}',(4,14),0,.42,(0,0,255),1);S.append(i)
h=max(i.shape[0] for i in S);ww=max(i.shape[1] for i in S);W=np.zeros((h*((len(S)+w-1)//w),ww*w,3),np.uint8)
for k,i in enumerate(S):W[k//w*h:k//w*h+i.shape[0],k%w*ww:k%w*ww+i.shape[1]]=i
cv2.imwrite(out,W)
