import cairocffi as cr,math
def S(w,h,bg):
    s=cr.ImageSurface(cr.FORMAT_ARGB32,w,h);c=cr.Context(s);c.set_source_rgb(*bg);c.paint();return s,c
def rr(c,x,y,w,h,r):c.new_sub_path();[c.arc(px,py,r,a,a+math.pi/2) for px,py,a in((x+w-r,y+r,-math.pi/2),(x+w-r,y+h-r,0),(x+r,y+h-r,math.pi/2),(x+r,y+r,math.pi))];c.close_path()
def T(c,s,x,y,z,col=(1,1,1),f='Poppins ExtraBold',al='l'):
    c.select_font_face(f);c.set_font_size(z);w=c.text_extents(s)[4];c.set_source_rgb(*col);c.move_to(x-(w/2 if al=='c' else 0),y);c.show_text(s)
# phone, locked, one mail
s,c=S(600,1200,(.05,.06,.16));g=cr.LinearGradient(0,0,0,1200);g.add_color_stop_rgb(0,.16,.12,.42);g.add_color_stop_rgb(1,.02,.03,.10);c.set_source(g);c.paint()
T(c,'11:47',300,270,150,al='c');T(c,'PM',300,340,48,(.8,.8,1),al='c')
c.set_source_rgb(1,.97,.9);rr(c,30,440,540,330,44);c.fill();c.set_source_rgb(.9,.22,.23);rr(c,64,480,110,84,18);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(9);c.move_to(76,494);c.line_to(119,530);c.line_to(162,494);c.stroke()
T(c,'NEW EMAIL',196,540,52,(.1,.08,.2));T(c,'Developer account',64,640,46,(.1,.08,.2));T(c,'TERMINATED',64,722,64,(.86,.12,.15),'Poppins Black');s.write_to_png('p_mail.png')
# phone on the terrace
s,c=S(600,1200,(.04,.05,.12));T(c,'APPEAL',300,300,110,al='c');c.set_source_rgb(1,.76,.12);rr(c,60,400,480,170,60);c.fill();T(c,'PENDING',300,515,90,(.1,.06,.02),'Poppins Black','c');T(c,'0 replies',300,720,72,(.6,.65,.85),al='c');s.write_to_png('p_wait.png')
# two app icons, our own drawings
def icon(fn,a,b,draw):
    s,c=S(512,512,a);g=cr.LinearGradient(0,0,512,512);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint();draw(c);s.write_to_png(fn)
def eye(c):
    c.set_source_rgb(1,1,1);c.move_to(60,256);c.curve_to(160,110,352,110,452,256);c.curve_to(352,402,160,402,60,256);c.fill();c.set_source_rgb(.16,.35,.8);c.arc(256,256,92,0,7);c.fill();c.set_source_rgb(.03,.04,.12);c.arc(256,256,48,0,7);c.fill();c.set_source_rgb(1,1,1);c.arc(286,226,20,0,7);c.fill()
def tubes(c):
    P=[(.95,.25,.3),(1,.78,.15),(.2,.75,.55),(.3,.5,1)]
    for i,x in enumerate((90,212,334)):
        c.set_source_rgba(1,1,1,.35);rr(c,x,90,90,340,44);c.fill()
        for k in range(4 if i<2 else 2):c.set_source_rgb(*P[(i*2+k*(i+1))%4]);c.arc(x+45,385-k*76,36,0,7);c.fill()
icon('i_eye.png',(1,.55,.62),(.85,.25,.6),eye);icon('i_sort.png',(.28,.18,.62),(.12,.08,.36),tubes)
# homework page
s,c=S(800,1040,(.985,.97,.92));c.set_line_width(3);c.set_source_rgb(.62,.75,.92)
for y in range(170,1040,72):c.move_to(0,y);c.line_to(800,y);c.stroke()
c.set_source_rgb(.95,.5,.5);c.move_to(110,0);c.line_to(110,1040);c.stroke();T(c,'HOMEWORK',140,140,84,(.12,.16,.5));T(c,'2 + 2 = 5',150,390,140,(.12,.16,.5));T(c,'3 x 3 = 6',150,600,140,(.12,.16,.5));s.write_to_png('p_hw.png')
# board
s,c=S(1600,800,(.10,.27,.20));T(c,'AAJ KA KAAM:',90,170,96,(.93,.95,.9));T(c,'GALTI THEEK KARO',90,340,140,(1,.86,.35));T(c,'1.  Copy lo',90,520,86,(.93,.95,.9));T(c,'2.  Theek karo',90,640,86,(.93,.95,.9));T(c,'3.  Phir jama karo',90,755,86,(.93,.95,.9));s.write_to_png('p_board.png')
