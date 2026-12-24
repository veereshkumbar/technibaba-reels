import cairocffi as c,re
L=['rain = drops(6000)','hero.jump(to=matka)','matka.smash(pieces=46)','T = remap([(1.3,.5),(1.6,0)])','camera.orbit(matka, 360)','gali(length=44, bulbs=True)','render(animation=True)']
for i,t in enumerate(L):
    s=c.ImageSurface(c.FORMAT_RGB24,1000,76);x=c.Context(s);x.set_source_rgb(.030,.036,.10);x.paint();x.select_font_face('Liberation Mono',0,1);x.set_font_size(46);x.set_source_rgb(.38,.42,.62);x.move_to(10,54);x.show_text(str(i+1));px=80
    for w in re.findall(r"[A-Za-z_]\w*|[\d.]+|\s+|.",t):
        x.set_source_rgb(*((1,.78,.25) if re.match(r'[\d.]+$',w) else (.42,1,.82) if re.match(r'(drops|jump|smash|remap|orbit|gali|render)$',w) else (1,.55,.75) if w=='True' else (.93,.94,1)));x.move_to(px,54);x.show_text(w);px+=x.text_extents(w)[4]
    assert px<995,(t,px);s.write_to_png(f'code{i}.png')
