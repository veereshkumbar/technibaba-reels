# six original chai-app screens, 492x1048
import cairocffi as cr,math,os
W,H=492,1048;os.makedirs('ui',exist_ok=True)
def hx(h):h=h[1:];return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
import subprocess
os.makedirs(os.path.expanduser('~/.fonts'),exist_ok=True);subprocess.run('cp pop*.ttf ~/.fonts/; fc-cache -f',shell=True)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def box(c,x,y,w,h,r,f):rr(c,x,y,w,h,r);c.set_source_rgb(*hx(f));c.fill()
def tx(c,s,x,y,z,f,b='900',a='l'):
    c.select_font_face({'900':'Poppins Black','800':'Poppins ExtraBold','700':'Poppins'}[b],0,1 if b=='700' else 0);c.set_font_size(z);w=c.text_extents(s)[4];c.move_to(x-(w/2 if a=='c' else w if a=='r' else 0),y);c.set_source_rgb(*hx(f));c.show_text(s);c.new_path()
def glass(c,x,y,s,tea='#c4651d'):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-34,-50);c.line_to(34,-50);c.line_to(24,50);c.line_to(-24,50);c.close_path();c.set_source_rgba(1,1,1,.55);c.fill();c.move_to(-31,-32);c.line_to(31,-32);c.line_to(23,46);c.line_to(-23,46);c.close_path();c.set_source_rgb(*hx(tea));c.fill()
    c.set_line_width(3);c.set_source_rgba(1,1,1,.45)
    for k in(-14,0,14):c.move_to(k*1.2,-30);c.line_to(k*.9,44);c.stroke()
    c.restore()
def new(bg):
    s=cr.ImageSurface(cr.FORMAT_RGB24,W,H);c=cr.Context(s);c.set_source_rgb(*hx(bg));c.paint();return s,c
N,CR,Y,R,M='#14124a','#fff3dc','#ffc21f','#e5383b','#5de0b0'
def nav(c,f):box(c,186,22,120,30,15,'#0b0a1f');tx(c,'9:41',36,48,20,f,'700')
s,c=new(CR);nav(c,N);tx(c,'Garam',36,140,62,N);tx(c,'chai?',36,204,62,R);box(c,30,244,432,430,46,Y);glass(c,246,470,3.2);tx(c,'Cutting',36,744,40,N);tx(c,'10 rupaye',36,786,26,'#8a6b3f','700');box(c,30,850,432,110,55,R);tx(c,'ORDER KARO',246,920,40,CR,a='c');s.write_to_png('ui/ui0.png')
s,c=new('#ffffff');nav(c,N);tx(c,'Menu',36,132,54,N)
for i,(n,p,k,t) in enumerate((('Adrak','12',Y,'#c4651d'),('Elaichi','15',M,'#cf7a35'),('Masala','15','#ffb3a0','#a84d14'),('Kadak','10','#c9c2ff','#8b3b0d'))):
    y=170+i*200;box(c,30,y,432,180,36,k);glass(c,110,y+92,1.25,t);tx(c,n,186,y+84,38,N);tx(c,p+' rupaye',186,y+124,24,N,'700');box(c,388,y+62,56,56,28,N);tx(c,'+',416,y+104,40,CR,a='c')
s.write_to_png('ui/ui1.png')
s,c=new(N);nav(c,CR);tx(c,'Raste',36,140,60,CR);tx(c,'mein hai',36,202,60,Y);box(c,30,240,432,520,46,'#26237a');c.set_line_width(26);c.set_source_rgb(*hx('#3d39a8'))
for a in((60,300,440,420),(120,740,300,260),(60,600,440,560)):c.move_to(a[0],a[1]);c.line_to(a[2],a[3]);c.stroke()
c.set_line_width(12);c.set_source_rgb(*hx(M));c.move_to(140,680);c.curve_to(200,560,240,420,370,390);c.stroke();c.new_path();c.arc(140,680,22,0,7);c.set_source_rgb(*hx(Y));c.fill();c.arc(370,390,30,0,7);c.set_source_rgb(*hx(R));c.fill();box(c,30,800,432,170,40,CR);tx(c,'4 min',64,896,64,N);glass(c,390,886,1.1);s.write_to_png('ui/ui2.png')
s,c=new(R);nav(c,CR);c.new_path();c.arc(246,400,150,0,7);c.set_source_rgb(*hx(CR));c.fill();c.set_line_width(34);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*hx(R));c.move_to(176,404);c.line_to(228,456);c.line_to(320,350);c.stroke();tx(c,'Chai',246,660,72,CR,a='c');tx(c,'ready!',246,734,72,Y,a='c');box(c,60,850,372,100,50,CR);tx(c,'PEE LO',246,914,38,R,a='c');s.write_to_png('ui/ui3.png')
s,c=new('#ffffff');nav(c,N);tx(c,'Aaj ka',36,134,50,N);tx(c,'score',36,186,50,R);box(c,30,220,432,250,40,N);tx(c,'7',70,410,170,Y);tx(c,'chai',210,400,54,CR)
for i,h in enumerate((90,150,120,200,170,250,310)):box(c,36+i*62,900-h,46,h,16,(R if i==6 else M))
tx(c,'Bas karo bhai',246,980,34,N,a='c');s.write_to_png('ui/ui4.png')
s,c=new(M);nav(c,N);tx(c,'Kitni',36,140,62,N);tx(c,'meethi?',36,204,62,CR);glass(c,246,420,2.9)
for i,(n,k) in enumerate((('Kam',CR),('Normal',Y),('Full mithai',R))):box(c,30,640+i*116,432,98,49,k);tx(c,n,246,702+i*116,36,(CR if k==R else N),a='c')
s.write_to_png('ui/ui5.png')
