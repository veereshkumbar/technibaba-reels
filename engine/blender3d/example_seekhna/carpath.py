from kit import *
VY,VZ,ZL=17.,6.2,-2.
AL=(VZ+math.sqrt(VZ*VZ+4*4.905*(1.3-ZL)))/9.81
YL=VY*AL;DEC=11.5
def carp(a):
    if a<0:
        y=VY*a;u=cl((y+6)/6);return V((0,y,1.3*u*u*(1.0)+.0)),math.atan2(2*1.3*u/6,1)
    if a<AL:return V((0,VY*a,1.3+VZ*a-4.905*a*a)),mix(.40,-.16,a/AL)
    b=a-AL;tb=VY/DEC;c=min(b,tb);return V((.0-1.2*eio(c/tb),YL+VY*c-DEC*c*c/2,ZL)),-.16*math.exp(-6*b)*math.cos(17*b)
def carM(a):
    p,pt=carp(a);b=a-AL;yaw=0 if b<0 else 1.9*eio(b/1.35);roll=TAU*eio(seg(a,.12,AL-.32))
    M=Matrix.Translation(p+V((0,0,.55)))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(pt,4,'X')@Matrix.Translation((0,0,.3))@Matrix.Rotation(roll,4,'Y')@Matrix.Translation((0,0,-.3));return M
def susp(a):
    b=a-AL;x=-.12 if a<0 else -.12+.30*eo(seg(a,0,.25))
    if b>0:x=.18*math.exp(-9*b)-.12*(1-math.exp(-9*b))-.42*math.exp(-5.5*b)*math.sin(19*b)
    return x
