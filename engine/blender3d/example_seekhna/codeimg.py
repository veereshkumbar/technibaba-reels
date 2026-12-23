import cairocffi as c
L=['z = 19 - 7*cos(TAU*a/SP)','city(y0=-60, y1=330)','hero = Hero(root, pose)','beam(hand, anchor, on)','hazeall(HZ, 25, 330)','camera(pos, look, lens)','render(animation=True)']
import json
for i,t in enumerate(L):
    s=c.ImageSurface(c.FORMAT_RGB24,1000,76);x=c.Context(s);x.set_source_rgb(.035,.045,.13);x.paint();x.select_font_face('Liberation Mono',0,1);x.set_font_size(46);x.set_source_rgb(.38,.42,.62);x.move_to(10,54);x.show_text(str(i+1));px=80
    import re
    for w in re.findall(r"[A-Za-z_]\w*|\d+|\s+|.",t):
        x.set_source_rgb(*((1,.78,.25) if w.isdigit() else (.42,1,.82) if re.match(r'(cos|city|Hero|beam|hazeall|camera|render)$',w) else (1,.55,.75) if w=='True' else (.93,.94,1)));x.move_to(px,54);x.show_text(w);px+=x.text_extents(w)[4]
    s.write_to_png(f'code{i}.png')
