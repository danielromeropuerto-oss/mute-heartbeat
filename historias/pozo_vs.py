"""EXCUSES vs EFFORT vs OBSESSION: 365 días saliendo de un pozo. El que sale, tira la cuerda a los demás."""
import motor
from vs import *
PAL = ('EXCUSES','EFFORT','OBSESSION'); XS = (196,540,884); S_ = .74; SUE = 1500; AN = 150
B0 = 258                                                                              # cadera sobre el suelo, de pie
def carril(c, i, cam, t, luz=0., oscuro=0.):
    """un pozo visto de frente: paredes de roca, agarres, y suelo si se ve. cam = altura de cámara (unidades)"""
    x = XS[i]; Y = lambda h: SUE-S_*(h-cam); top, bot = 520, 1920; c.save(); c.rectangle(x-172,top,344,bot-top); c.clip()
    g = cairo.LinearGradient(x-AN,0,x+AN,0); [g.add_color_stop_rgba(k,*q) for k, q in ((0,(.10,.065,.05,1)),(.25,(.055,.038,.032,1)),(.5,(.042,.030,.027,1)),(.75,(.055,.038,.032,1)),(1,(.10,.065,.05,1)))]; c.set_source(g); c.rectangle(x-AN,top,2*AN,bot-top); c.fill()
    h0 = int((cam-600)/95)-1
    for n in range(h0,h0+26):
        r = random.Random(n*31+i); y = Y(n*95+30); c.move_to(x-AN,y); c.curve_to(x-60,y+r.random()*26-13,x+50,y+r.random()*26-13,x+AN,y+r.random()*16-8); c.set_line_width(3); c.set_source_rgba(.6,.42,.32,.10); c.stroke()
        if n*95 > 150:
            s_ = -1 if n%2 else 1; hx, hy = x+s_*64*S_, Y(n*95-2); c.move_to(hx-26,hy+13); c.curve_to(hx-26,hy-9,hx+24,hy-11,hx+26,hy+13); c.close_path(); c.set_source_rgb(.30,.215,.17); c.fill(); c.move_to(hx-21,hy-1); c.curve_to(hx-8,hy-8,hx+10,hy-8,hx+20,hy-1); c.set_line_width(3); c.set_source_rgba(1,.75,.5,.35); c.stroke()
    for s_ in (-1,1):                                                                   # paredes dentadas
        c.new_path(); c.move_to(x+s_*200,top-20)
        for n in range(h0+26,h0-1,-1): r = random.Random(n*17+i*5+s_); c.line_to(x+s_*(AN-6-r.random()*22),Y(n*95)); c.line_to(x+s_*(AN+2-r.random()*8),Y(n*95-48))
        c.line_to(x+s_*200,bot+20); c.close_path(); c.set_source_rgb(.018,.013,.012); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(.36,.25,.19); c.stroke()
    ys = Y(0)
    if ys < bot: c.rectangle(x-200,ys,400,900); c.set_source_rgb(.03,.02,.016); c.fill(); c.rectangle(x-AN,ys,2*AN,6); c.set_source_rgb(.62,.40,.25); c.fill()
    if luz > 0:
        c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(0,top,0,top+1000); g.add_color_stop_rgba(0,1,.80,.50,.75*luz); g.add_color_stop_rgba(.35,1,.6,.3,.25*luz); g.add_color_stop_rgba(1,1,.5,.2,0); c.new_path(); c.move_to(x-120,top); c.line_to(x+120,top); c.line_to(x+170,bot); c.line_to(x-170,bot); c.close_path(); c.set_source(g); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    g = cairo.LinearGradient(0,top,0,top+190); g.add_color_stop_rgba(0,.03,.024,.022,1-min(1,luz*1.2)); g.add_color_stop_rgba(1,.03,.024,.022,0); c.set_source(g); c.rectangle(x-172,top,344,190); c.fill()
    g = cairo.LinearGradient(0,1560,0,1900); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.01,.008,.007,1); c.set_source(g); c.rectangle(x-172,1560,344,360); c.fill(); c.restore()
def muneco(L, i, p, h, cam, a=1., glow=0., x=None, s=S_, y=None):
    X = XS[i] if x is None else x; H = huesos(p,X,SUE-s*(h-cam) if y is None else y,s)
    if glow > 0: traza(L.r,H,(ROJO[0]*min(1,glow),ROJO[1]*min(1,glow),ROJO[2]*min(1,glow)),1.,15,10+16*glow)
    col = (W2[0]*a,W2[1]*a,W2[2]*a); traza(L.c,H,col,1.); return H
def frase(c, s, x, y, a, col=(.86,.85,.82), size=56): 
    for j, l in enumerate(s.split('\n')): txt(c,l,x,y+j*size*1.15,size,col,a,'Inter ExtraBold',330,12)
def fr(t, a, b): return min(ramp(t,a,a+.25),1-ramp(t,b-.25,b))
def foco(c, t, k=1.):
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for x in XS: g = cairo.RadialGradient(x,1640,10,x,1640,620); q = k*(.26+.02*math.sin(t*1.4+x)); g.add_color_stop_rgba(0,1,.50,.18,q); g.add_color_stop_rgba(.4,.9,.38,.12,q*.35); g.add_color_stop_rgba(1,.6,.25,.1,0); c.set_source(g); c.rectangle(0,1000,WW,920); c.fill()
    c.restore()
def polvareda(c, x, y, u):
    if not 0 < u < 1: return
    r = random.Random(3)
    for k in range(12): a = math.pi*r.random(); d = (60+130*r.random())*ease(u); c.arc(x+math.cos(a)*d*1.2,y-math.sin(a)*d*.35,(12+20*r.random())*(1-u*.5),0,7); c.set_source_rgba(.75,.55,.42,.35*(1-u)); c.fill()
num = lambda v: '{:,}'.format(int(v))
def video():
    D = 33.65
    v = VideoVS('16_pozo_vs',dict(titulo='Excuses vs Effort vs Obsession: 365 Days Climbing Out 🕳️',descripcion='Same hole. Same walls. Three different people.\n\nWhich one are you?\n\n#shorts #motivation #discipline #obsession #stickman',etiquetas=['excuses vs effort vs obsession','motivation','discipline','obsession','mindset','365 days','never give up','stickman animation'],comentario='Which one are you? Be honest 👇'),
        dict(seed=141,tono=45,bpm=110,plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True))
    v.son(.15,'pum',.7)
    # ---- DAY 1
    CI = 1.05; TC = 6.1; TX = 1.9
    def hx(t):                                                                          # altura del de las excusas
        q = max(0,min(t,TC)-TX); h = B0+185*q/1.15 if t > TX else B0
        return h
    HTOP = hx(TC); TF = math.sqrt(2*(HTOP-B0)/2600)
    he = lambda t: B0+190*max(0,t-TX-.25)/1.35; ho = lambda t: B0+190*max(0,t-TX+.35)/.98; UM = 190.
    def trepa(h, t, t0): return mezcla(de_pie(t),escala((h-B0)/UM),ramp(t,t0,t0+.35))
    cam = lambda h, z: max(0,h-z)
    sua = lambda h, z: (lambda d: 0 if d < -120 else (d+120)**2/480 if d < 120 else d)(h-z)
    def dia1(L, t):
        c = L.c; fondo(c,t); a, b, o = hx(t), he(t), ho(t); cb, co = sua(b,620), sua(o,900)
        for i, k in enumerate((0,cb,co)): carril(c,i,k,t)
        foco(c,t)
        if t < TC: p = trepa(a,t,TX); p = mezcla(p,una_mano(t*3),ramp(t,TC-.55,TC-.3)); h = a
        elif t < TC+TF: u = t-TC; h = HTOP-1300*u*u; p = mezcla(una_mano(t),cae(t),ramp(u,0,.15))
        else: u = t-TC-TF; h = B0; p = mezcla(P((-110,60),(110,60),(-90,-90),(90,-90),.1,.4,-150),sentado(t),ramp(u,.12,.75))
        dim = 1-.42*ramp(t,TC+TF+.8,TC+TF+2.2); muneco(L,0,p,h,0,dim); polvareda(c,XS[0],SUE,(t-TC-TF)/.9)
        muneco(L,1,trepa(b,t,TX+.25),b,cb); muneco(L,2,trepa(o,t,TX-.35),o,co,1.,.30*ramp(t,.3,1.4)+.12*ramp(t,3,9)); polvo(c,t)
        def enc(c):
            k = ramp(t,1.55,1.85); m = lambda h: '%.1f'%((h-B0)*.0058)
            if k < 1: q = min(ease_out_back((t+.25)/.35),1)*(1-ramp(t,1.45,1.65)); c.save(); c.translate(540,300); c.scale(max(.01,q),max(.01,q)); txt(c,'WHO GETS',0,0,190,W2,1); txt(c,'OUT?',0,190,190,ROJO,1); c.restore()
            hud(c,'DAY 1',PAL,(m(min(a,HTOP)),m(b),m(o)),'METERS',(1-ramp(t,TC,TC+.3),1,1),k); frase(c,'Too hard.',XS[0],1090,fr(t,TC+TF+.9,10.6))
            f = ramp(t,10.55,10.95)
            if f: c.set_source_rgba(0,0,0,f); c.paint()
        L.encima = enc
    v.escena('dia1',11.,dia1)
    for k in range(9): v.son(TX+k*.52,'paso',.5)
    v.son(TC-.5,'crujido',.9); v.son(TC,'whoosh',.8); v.son(TC+TF,'golpe',.55)
    def carta(n, d):
        def f(L, t): L.encima = lambda c: tarjeta(c,n,t,d)
        t0 = v.escena('+%d'%n,d,f); v.son(t0+.05,'golpe',.5); v.son(max(0,t0-.2),'whoosh',.6)
    carta(30,1.5)
    # ---- DAY 30 / DAY 100 / DAY 365: los pozos se mueven, ellos no paran
    def etapa(dia, dur, ve, vo, n1, n2, fx, glow, dich, luz=lambda t: 0, extra=None):
        base = 30000
        def f(L, t):
            c = L.c; fondo(c,t); b, o = base+ve(t), base+vo(t); carril(c,0,0,t); carril(c,1,b-430,t); carril(c,2,o-700,t,luz(t)); foco(c,t); muneco(L,0,sentado(t,.42),B0,0,.50)
            pe, po = fx(t,b,o); muneco(L,1,pe,b,b-430); muneco(L,2,po,o,o-700,1.,glow(t)); extra and extra(L,t); polvo(c,t)
            def enc(c):
                hud(c,dia,PAL,('3.9',num(n1(t)),num(n2(t))),'METERS',(0,1,1),1.,max(0,1-(t*2.2%1)*3)*.6 if dia == 'DAY 365' else 0)
                for s, i, y, a, z, q in dich: frase(c,s,XS[i],y,fr(t,a,z),ROJO if q else (.86,.85,.82))
                k = max(1-ramp(t,0,.3) if dia != 'DAY 365' else 0,ramp(t,dur-.35,dur) if dia != 'DAY 365' else 0)
                if k: c.set_source_rgba(0,0,0,k); c.paint()
                if dia == 'DAY 365' and t < .3: c.set_source_rgba(1,.9,.85,(1-t/.3)**2); c.paint()
            L.encima = enc
        return v.escena(dia,dur,f)
    ambos = lambda t, b, o: (escala(b/UM),escala(o/UM))
    ve, vo = lambda t: 95*t, lambda t: 215*t
    t0 = etapa('DAY 30',10.8,ve,vo,lambda t: 96+t*.55,lambda t: 268+t*1.9,ambos,lambda t: .52+.05*math.sin(t*3),[("It's not\nmy fault.",0,1035,1.2,5.2,0)])
    for k in range(20): v.son(t0+.3+k*.44,'paso',.42)
    carta(100,1.5)
    # DAY 100: resbala. silencio.
    d3 = 32.1-v.dur; RE = 2.6; TS = 1.9
    def vo3(t):
        if t < RE: return 95*t
        u = t-RE; k = 95*RE
        if u < .42: return k-330*(u/.42)**2
        if u < 5.0: return k-330+10*math.sin(u*2.6)*math.exp(-u*.5)*(1 if u > .42 else 0)*min(1,(u-.42)*4)
        return k-330+130*(u-5.0)
    ve3 = lambda t: 60*min(t,TS)
    def fx3(t, b, o):
        pe = mezcla(escala(b/UM),mezcla(una_mano(t*.5),P((-46,330),(46,398),(-40,-215),(40,-240),0,.45,0),.8),ramp(t,TS,TS+.6)); u = t-RE; p = escala(o/UM)
        if u > -.1: p = mezcla(p,cae(t*.6),ramp(u,-.1,.12)*(1-ramp(u,.30,.44))) if u < .44 else mezcla(una_mano(t),escala(o/UM),ramp(u,4.4,5.0))
        if u > .30 and u < .44: p = mezcla(p,una_mano(t),ramp(u,.30,.44))
        return pe, p
    gl3 = lambda t: .62 if t < RE else max(.05,.62-1.6*(t-RE)) + (.55*ramp(t,RE+4.1,RE+5.2)) + .10*max(0,math.sin((t-RE)*math.pi*1.0))**6*(1 if t < RE+4.4 else 0)
    def restos(L, t):
        u = t-RE; r = random.Random(4)
        if 0 < u < 1.3:
            for k in range(12): L.c.arc(XS[2]+(r.random()-.5)*190,760+r.random()*160+900*u*u*(.7+.6*r.random()),4+8*r.random(),0,7); L.c.set_source_rgba(.55,.40,.30,1-u/1.3); L.c.fill()
    t0 = etapa('DAY 100',d3,ve3,vo3,lambda t: 310+min(t,TS)*.4,lambda t: 1204+(vo3(t)*.0145),fx3,gl3,[('One more.',2,620,RE+3.2,RE+5.6,1)],extra=restos)
    v.son(t0+RE-.05,'crujido',1.1); v.son(t0+RE,'whoosh',.8); v.son(t0+RE+.42,'pum',.9)
    for k in range(4): v.son(t0+RE+1.0+k,'latido',1.1)
    def c365(L, t): L.encima = lambda c: tarjeta(c,365,t,1.55)
    t0 = v.escena('+365',D-v.dur,c365); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    # DAY 365: el golpe
    d4 = 9.6; vo4 = lambda t: 330*t+9*t*t; NF = lambda t: 9871+(10000-9871)*min(1,t/9.45)**1.0
    t0 = etapa('DAY 365',d4,lambda t: 88*t,vo4,lambda t: 980+t*.6,NF,ambos,lambda t: 1.0+.12*math.sin(t*6),[("I'M NOT\nDONE.",2,1450,.8,4.4,1)],luz=lambda t: .10+.9*ramp(t,2.,9.5))
    v.son(t0,'golpe',1.4); v.son(t0+.05,'crujido',.8); [v.son(t0+.3+k*.27,'paso',.5) for k in range(33)]; v.son(t0+d4-1.2,'subida:1.2',.7)
    # ---- arriba: sale... y tira la cuerda
    d5 = 56.4-v.dur; SU = 900; XP = (196,540,884); s5 = .50; FD = 1700; AH = 118; PIL = 368; YE = 1215
    def arriba(L, t):
        c = L.c; z = lp(1.55,1.,ease(t/2.6)); cx, cy_ = lp(884,540,ease(t/2.6)), lp(860,960,ease(t/2.6)); z += .05*ramp(t,8.,13.2); am = ramp(t,.2,13.)
        c.save(); c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy_); L.r.save(); L.r.translate(540,960); L.r.scale(z,z); L.r.translate(-cx,-cy_)
        g = cairo.LinearGradient(0,0,0,SU); g.add_color_stop_rgb(0,.03,.025,.045); g.add_color_stop_rgb(.55,.12+.10*am,.055+.03*am,.06); g.add_color_stop_rgb(1,.42+.35*am,.17+.16*am,.07); c.set_source(g); c.rectangle(-900,-900,2900,SU+900); c.fill()
        c.save(); c.set_operator(cairo.OPERATOR_ADD); sy = SU+130-330*am; g = cairo.RadialGradient(540,sy,20,540,sy,900); g.add_color_stop_rgba(0,1,.62,.26,.55); g.add_color_stop_rgba(.4,1,.4,.15,.18); g.add_color_stop_rgba(1,1,.3,.1,0); c.set_source(g); c.rectangle(-900,-900,2900,SU+900); c.fill(); c.restore(); c.save(); c.rectangle(-900,-900,2900,SU+900); c.clip(); c.arc(540,sy,150,0,7); c.set_source_rgb(1,.72,.36); c.fill(); c.restore()
        c.rectangle(-900,SU,2900,2400); c.set_source_rgb(.026,.019,.017); c.fill()
        for i, x in enumerate(XP):
            fo = FD if i == 0 else 2400; g = cairo.LinearGradient(0,SU,0,1800); g.add_color_stop_rgb(0,.24,.145,.09); g.add_color_stop_rgb(.4,.085,.056,.043); g.add_color_stop_rgb(1,.05,.035,.03); c.set_source(g); c.new_path(); c.move_to(x-AH,SU); r = random.Random(i+3)
            for k in range(1,22): c.line_to(x-AH+r.random()*13,min(fo,SU+k*50))
            for k in range(21,0,-1): c.line_to(x+AH-r.random()*13,min(fo,SU+k*50))
            c.line_to(x+AH,SU); c.close_path(); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(.38,.25,.18); c.stroke()
            for k in range(16): hx_, hy = x+(-32 if k%2 else 32), SU+50+k*47; c.save(); c.translate(hx_,hy); c.scale(1,.42); c.arc(0,0,14,0,7); c.restore(); c.set_source_rgb(.30,.205,.155); hy < fo-40 and c.fill(); c.new_path()
        a_ = -900
        for x in XP+(2000,): c.rectangle(a_,SU-5,x-AH-a_ if x < 2000 else 900,10); c.set_source_rgb(1,.62,.34); c.fill(); a_ = x+AH
        # el de la obsesión: asoma, sale, salta al otro lado, se arrodilla y lanza
        T1, T2, T3, T4 = 1.35, 2.7, 3.55, 4.6; suelo_ = SU-B0*s5-5
        if t < T1: k = t/T1; y = lp(SU+230,SU+75,ease(k)); x = 884; p = escala(k*1.6); p = mezcla(p,P((-104,150),(104,150),(-50,-190),(50,-150),0,-.1,0),ramp(k,.55,.95))
        elif t < T2: k = (t-T1)/(T2-T1); x = lp(884,722,ease((k-.25)/.75)); y = lp(SU+75,suelo_,ease(k/.7)); p = mezcla(P((-104,150-150*ease(k/.6)),(104,150-150*ease(k/.6)),(-50,-190),(70,-60),.1,-.1,0),de_pie(t,-.1),ramp(k,.4,.95))
        elif t < T3: k = (t-T2)/(T3-T2); x = lp(722,PIL,k); y = suelo_-210*4*k*(1-k)*.55; p = mezcla(corre(k*1.5+.1),de_pie(t),ramp(k,.8,1.)); p['kx'] = -1.; p['lean'] = -.16
        else: x, y = PIL, suelo_; p = mezcla(de_pie(t),P((-118,150),(118,150),(-46,-250),(46,-250),0,.12,0),ramp(t,T4-.75,T4-.3)); p = mezcla(p,P((-120,20),(120,20),(-54,-235),(54,-235),0,.30,-16),ramp(t,T4,T4+.3))
        H = huesos(p,x,y,s5)
        # cuerdas
        for i, fin, t9 in ((0,FD-150,1.25),(1,YE+70,.75)):
            u = clamp((t-T4)/t9)
            if u <= 0: continue
            hx_, hy = H['hl'] if i == 0 else H['hr']; bx = XP[i]+(AH-26 if i == 0 else -AH+26); ex = lp(bx,XP[i],.72); ye = lp(SU-40,fin,u*u); sw = 9*math.sin(t*2.2+i)*(.4+.6*u); pts = lambda: (c.move_to(hx_,hy),c.curve_to(hx_+(bx-hx_)*.6,hy-20,bx,SU-46,bx+(ex-bx)*.3,SU+10),c.curve_to(ex,SU+90,ex+sw,(SU+ye)/2,ex+sw,ye))
            c.set_line_cap(1); [(pts(),c.set_line_width(w),c.set_source_rgb(*q),c.stroke()) for w, q in ((15,(.02,.015,.012)),(8,(.96,.78,.50)))]; c.arc(ex+sw,ye,10,0,7); c.set_source_rgb(.96,.78,.50); c.fill()
        # el del esfuerzo agarra y sube
        tg = T4+1.2; tu = tg+.3; TB = 1.75; TO = 1.15; u1 = clamp((t-tu)/TB); u2 = clamp((t-tu-TB)/TO); ye_ = lp(YE,SU+75,u1); q = escala(u1*2.4); xe = lp(540,520,ramp(t,tg-.3,tg))
        pe = mezcla(P((-46,330),(46,398),(-40,-215),(40,-240),0,-.30,0),P((-10,340),(8,398),(-40,-215),(40,-240),0,-.3,0),ramp(t,tg-.35,tg)); pe = mezcla(pe,{**q,'hl':(-12,q['hl'][1]),'hr':(8,q['hr'][1])},ramp(t,tg+.1,tg+.5))
        bor = P((-104,150),(104,150),(-50,-190),(50,-150),0,-.1,0); pe = mezcla(pe,bor,ramp(u1,.75,1.))
        if u2 > 0: xe = lp(520,716,ease((u2-.2)/.8)); ye_ = lp(SU+75,suelo_,ease(u2/.7)); pe = mezcla(P((-104,150-150*ease(u2/.6)),(104,150-150*ease(u2/.6)),(-50,-190),(70,-60),.1,-.1,0),P((-92,392),(92,392),(-46,-250),(46,-250),0,-.12,3*math.sin(t*5)),ramp(u2,.5,1.))
        traza(c,huesos(pe,xe,ye_,s5),W2,1.)
        # el de las excusas mira la cuerda... y al final la coge
        tm = T4+1.7; tc = 10.1; ps = mezcla(sentado(t,.40),sentado(t,-.35),ramp(t,tm,tm+.6)); ps = mezcla(ps,{**de_pie(t,-.3),'hr':(30,330)},ramp(t,tc-1.5,tc-.7)); q0 = escala(max(0,t-tc-.4)*.62); ps = mezcla(ps,{**q0,'hl':(-6,q0['hl'][1]),'hr':(12,q0['hr'][1])},ramp(t,tc-.1,tc+.4)); q = .5+.5*ramp(t,tm,tc); traza(c,huesos(ps,lp(XP[0]-18,XP[0]+22,ramp(t,tc-1.3,tc-.3)),FD-B0*s5-62*max(0,t-tc-.4),s5),(W2[0]*q,W2[1]*q,W2[2]*q),1.)
        traza(L.r,H,ROJO,1.,15,20); traza(c,H,W2,1.); c.restore(); L.r.restore(); polvo(c,t)
        def enc(c):
            hud(c,'DAY 365',PAL,('3.9','986','10,000'),'METERS',(0,1,1),1-ramp(t,1.6,2.1)); frase(c,'GRAB IT.',PIL,555,fr(t,T4+.25,T4+3.1),ROJO,60)
            k = t-8.3
            if k > 0: q = ease_out_back(k/.35); c.save(); c.translate(540,250); c.scale(q,q); txt(c,'WHICH ONE',0,0,178,W2,1,borde=14); w1 = 'ARE '; c.select_font_face('Anton',0,0); c.set_font_size(178); a1, a2 = c.text_extents(w1).x_advance, c.text_extents('YOU?').x_advance; x0 = -(a1+a2)/2; c.move_to(x0,205); c.text_path('ARE'); c.set_line_width(14); c.set_source_rgb(0,0,0); c.stroke_preserve(); c.set_source_rgb(*W2); c.fill(); c.move_to(x0+a1,205); c.text_path('YOU?'); c.set_source_rgb(0,0,0); c.stroke_preserve(); c.set_source_rgb(*ROJO); c.fill(); c.restore()
        L.encima = enc
    t0 = v.escena('arriba',d5,arriba); v.son(t0+.05,'cristal',1.); v.son(t0+1.3,'pum',.8); v.son(t0+2.75,'whoosh',.6); v.son(t0+3.5,'pum',.8); v.son(t0+4.6,'whoosh',1.); v.son(t0+5.8,'golpe',.5); v.son(t0+10.1,'golpe',.7); v.son(t0+10.2,'publico',.8); v.son(t0+8.3,'golpe',1.); v.son(t0+8.35,'cristal',.9)
    return v
