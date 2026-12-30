import cv2,sys,numpy as np
a_=sys.argv[1:];sys.argv=['x'];import comp as C
out=[];T=[float(x) for x in a_[1].split(',')];n=0
for s in C.P['shots']:
    for t in T:
        k=round(t*30)-n
        if 0<=k<s['f']:q=cv2.resize(C.post(C.frame(s,k),t,n+k),(396,704),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{t:.2f}',(6,696),2,.6,(0,255,255),1);out.append(q)
    n+=s['f']
w=int(a_[2])
while len(out)%w:out.append(np.zeros_like(out[0]))
cv2.imwrite(a_[0],cv2.vconcat([cv2.hconcat(out[i:i+w]) for i in range(0,len(out),w)]))
