import cairocffi as cr,numpy as np,cv2,subprocess,json,re
W,H=984,2088;VW,VH=984,1749;Y0=190
def base():
    s=cr.ImageSurface(cr.FORMAT_RGB24,W,H);c=cr.Context(s);c.set_source_rgb(0,0,0);c.paint();c.select_font_face('Poppins',0,1);c.set_source_rgb(1,1,1);c.set_font_size(42);c.move_to(80,88);c.show_text('11:30')
    c.new_path();c.set_line_width(4);c.rectangle(830,58,62,30);c.stroke();c.rectangle(836,64,44,18);c.fill()
    c.set_font_size(38);c.move_to(60,2022);c.show_text('@technibaba');c.set_line_width(3);x,y,w,h,r=700,1978,200,64,18
    import math
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path();c.stroke();c.set_font_size(32);c.move_to(746,2022);c.show_text('Follow')
    c.set_source_rgb(.03,.03,.04);x,y,w,h,r=362,38,260,72,36;c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,math.pi/2);c.arc(x+r,y+r,r,math.pi/2,1.5*math.pi);c.close_path();c.fill()
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
B=base();p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset fast -crf 25 -maxrate 5M -bufsize 8M -g 15 -bf 0 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 screen.mp4'.split(),stdin=subprocess.PIPE)
cap=cv2.VideoCapture('light.mp4');L=[]
while 1:
    ok,f=cap.read()
    if not ok:break
    B[Y0:Y0+VH]=cv2.resize(f,(VW,VH),interpolation=cv2.INTER_AREA);p.stdin.write(B.tobytes())
    m=(cv2.resize(f,(24,40),interpolation=cv2.INTER_AREA)[...,::-1].reshape(-1,3)/255.)**2.2;m=m.mean(0);k=float(m.max())+1e-4;L.append([*(float(q) for q in (m/k)*.85+.15),min(1.,k*1.4)])
    if len(L)==1:cv2.imwrite('scr0.png',B)
p.stdin.close();p.wait();json.dump(L,open('light.json','w'));print(len(L))
# code editor texture: our real scene code
CW,CH=1600,1010;s=cr.ImageSurface(cr.FORMAT_RGB24,CW,CH*4);c=cr.Context(s);c.set_source_rgb(.055,.05,.12);c.paint();c.set_source_rgb(.09,.08,.19);c.rectangle(0,0,300,CH*4);c.fill()
c.select_font_face('DejaVu Sans Mono',0,1);src=[l.rstrip() for l in open('lib3d.py')]+[l.rstrip() for l in open('shots.py')];ls=[l[:84] for l in src if l.strip() and 'WARN' not in l][20:20+int(CH*4/33)]
for i,l in enumerate(ls):
    y=36+i*33;c.set_font_size(21);c.set_source_rgb(.35,.33,.55);c.move_to(318,y);c.show_text(str(i+21));x=372
    for tk in re.findall(r"\s+|\w+|'[^']*'|[^\w\s]",l):
        col=(1,.42,.45) if tk in('def','for','in','if','else','return','import','from','lambda','while','with') else (1,.80,.35) if tk[0]=="'" else (.45,.9,.75) if tk.replace('.','').isdigit() else (.62,.78,1) if tk.isidentifier() and len(tk)>4 else (.92,.9,.98)
        c.set_source_rgb(*col);c.move_to(x,y);c.show_text(tk);x+=12.65*len(tk)
for i in range(int(CH*4/44)):c.set_source_rgb(.45,.43,.68);c.set_font_size(19);c.move_to(30,50+i*44);c.show_text(['shots.py','lib3d.py','chai.py','coin.py','phone.py','music.py','voice.py'][i%7])
s.write_to_png('code.png')
