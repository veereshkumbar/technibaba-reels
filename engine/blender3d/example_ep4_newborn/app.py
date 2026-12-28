import cv2,numpy as np,cairocffi as cr
f=cv2.imread('st/p2_070.jpg');W,H=900,1840;h=f.shape[0];w=int(h*W/H);x=(f.shape[1]-w)//2-60;f=cv2.resize(f[:,x:x+w],(W,H),interpolation=cv2.INTER_CUBIC)
f=cv2.convertScaleAbs(f,alpha=1.25,beta=4)
b=cv2.GaussianBlur(f,(0,0),34);g=cv2.cvtColor(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);b=cv2.addWeighted(b,.18,g,.82,0);b=cv2.convertScaleAbs(b,alpha=.72,beta=52)
m=430;f[:,:m]=b[:,:m]
s=cr.ImageSurface(cr.FORMAT_ARGB32,W,H);c=cr.Context(s)
def rr(x,y,w,h,r,col):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.142);c.arc(x+r,y+r,r,3.142,4.713);c.close_path();c.set_source_rgba(*col);c.fill()
def tx(t,x,y,z,col=(1,1,1),face='Poppins ExtraBold'):
    c.select_font_face(face);c.set_font_size(z);e=c.text_extents(t);c.move_to(x-e[4]/2,y);c.set_source_rgb(*col);c.show_text(t)
D=(.05,.06,.14,.86)
rr(60,110,320,92,46,D);tx('BABY',220,175,54,(1,.83,.25));rr(520,110,320,92,46,D);tx('AAP',680,175,54)
c.rectangle(m-5,0,10,H);c.set_source_rgb(1,1,1);c.fill();c.arc(m,900,52,0,7);c.set_source_rgb(1,1,1);c.fill();c.set_source_rgb(.05,.06,.14)
for q in(-1,1):c.move_to(m+q*30,900);c.line_to(m+q*10,880);c.line_to(m+q*10,920);c.close_path();c.fill()
rr(60,1470,780,290,56,D);tx('UMAR: 0 MAHINA',450,1565,60);rr(130,1625,640,16,8,(1,1,1,.35));c.arc(150,1633,30,0,7);c.set_source_rgb(1,.83,.25);c.fill();tx('Simulation, medical tool nahi',450,1725,36,(.82,.86,.95),'Poppins SemiBold')
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).astype(np.float32);k=a[:,:,3:]/255;cv2.imwrite('app.png',(a[:,:,:3]+f*(1-k)).clip(0,255).astype(np.uint8))
cv2.imwrite('st/app_s.jpg',cv2.resize(cv2.imread('app.png'),(450,920)))
