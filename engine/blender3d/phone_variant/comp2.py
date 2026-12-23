"""final for the phone version: bloom, headline"""
import comp,cv2,numpy as np,subprocess,sys,glob,cairocffi as cr
from comp import W,H
def head():
    s=cr.ImageSurface(cr.FORMAT_ARGB32,W,240);c=cr.Context(s);c.set_line_join(1)
    for y,ws in((80,[('AI ne ye reel',0)]),(182,[('CODE',1),('se banayi',0)])):
        zs=82;w=0
        for t,k in ws:comp.face(c,zs,k);w+=c.text_extents(t)[4]+24
        x=(W-w+24)/2
        for t,k in ws:
            comp.face(c,zs,k);c.move_to(x,y);c.text_path(t);c.set_source_rgba(.02,.02,.08,.85);c.set_line_width(14);c.stroke_preserve();c.set_source_rgb(*((1,.80,.12) if k else (1,1,1)));c.fill();x+=c.text_extents(t)[4]+24
    return np.frombuffer(s.get_data(),np.uint8).reshape(240,W,4).copy()
HD=head();IA=cv2.merge([255-HD[...,3]]*3);Y=165
comp.BL=.35
comp.P={'flash':[],'caps':[]}
def post(f,t,n):
    f=comp.post(f,99+t,n);f[Y:Y+240]=cv2.add(cv2.multiply(f[Y:Y+240],IA,scale=1/255),HD[...,:3]);return f
if __name__=='__main__':
    if len(sys.argv)>1:
        for p in sys.argv[1:]:cv2.imwrite('chk/'+p.split('/')[-1],post(cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_CUBIC),0,0))
    else:
        p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i mix3.wav -c:v libx264 -preset medium -crf 20 -maxrate 14M -bufsize 22M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart phone.mp4".split(),stdin=subprocess.PIPE);n=0
        for g in sorted(glob.glob('out/desk_*.mp4')):
            v=cv2.VideoCapture(g)
            while 1:
                ok,f=v.read()
                if not ok:break
                p.stdin.write(post(f,n/30,n).tobytes());n+=1
        p.stdin.close();print(p.wait(),n)
