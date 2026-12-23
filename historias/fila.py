"""Todos siguen la fila. Uno pregunta por qué."""
from motor import *
from motor import T
from extra import *
LOOKS.update(masa=L(shirt='#666c7a', pants='#666c7a', shoe='#4d525e', skin='#8d93a1', hands='#8d93a1', style='nada', fino=.9),
  libre=L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#d9d9e0', skin='#fbfaf7', style='nada', fino=.86),
  libre_rojo=L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#e0322d', skin='#fbfaf7', style='nada', fino=.86, extra=('suela',)),
  viejo_masa=L(shirt='#666c7a', pants='#666c7a', shoe='#4d525e', skin='#a5aab6', hands='#a5aab6', style='nada', hair='#e8e8ee', extra=('barba',), fino=.9),
  viejo_rojo=L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#e0322d', skin='#fbfaf7', style='nada', hair='#b9bac4', extra=('barba','suela'), fino=.86))
GACHA = dict(base='sad', head=20, lean=7)
def video():
    D = 33.65
    v = Video('06_fila', dict(titulo='Everyone followed the line. He asked "why?" 👟', descripcion='Someone in the line is waiting for you to go first.\n\n#shorts #motivation #mindset #animation #stickman', etiquetas=['motivation','mindset','be different','animation','stickman','success'], comentario='Are you still in the line? 👇'),
        dict(seed=41, tono=43, bpm=110, plan=[(0,'base'),(10.2,'triste'),(16.8,'base'),(25.,'silencio'),(D,'drop'),(51.,'final')], mudo=[(D-.4,D)], ahogo=[(2.3,3.9),(10.3,13.2),(25.2,29.6)]))
    FR = dict(luz=(540,380), color=(.8,.87,1), brillo=.16, oscuro=.7)
    def fila(e, xs, dur, vel=190, y=1420, sc=.92, z=1, tone=1., t0=-1.):
        r = []
        for x in xs:
            a = e.actor('masa', x+vel*t0, y=y, scale=sc, z=z, tone=tone, pose=GACHA); a.ph = 0; a.steps = lambda: []; a.move(t0, dur, x+vel*dur); r.append(a)
        return r
    def marcha(e, dur, g=.55, t0=.1):
        t = t0
        while t < dur: e.son(t, 'pum', g*.5); e.son(t, 'paso', g); t += .5
    # 1. la fila
    e = v.escena('fila', 5.7, 'avenida', **FR); marcha(e, 2.3)
    fila(e, [-900+170*i for i in range(12)], 2.4, y=1372, sc=.78, z=-1, tone=.55)
    N = [i for i in range(-6, 6) if i]; F = fila(e, [520+190*i-190*2.3 for i in N], 2.3+.0, z=1)
    for i, a in zip(N, F):
        q = 2.95+abs(i)*.09; a.pose(q, dict(base='idle', head=4), .2)
        if i > 0: a.turn(q, -1)
    h = e.actor('libre', 520-190*3., pose=GACHA, scale=.92, z=2); h.ph = 0; h.steps = lambda: []; h.move(-1, 2., 520).pose(1.95, dict(base='idle', head=-12), .25).pose(2.5, dict(base='open', head=-8, hf=(170,150), hb=(-120,200)), .3)
    e.di(.25,1.75,'STAY IN LINE.',pos=(830,470)).di(2.35,3.6,'WHY?',h,size=92).di(3.85,5.6,'BECAUSE\nEVERYONE DOES.',F[N.index(1)])
    e.cam0(540,900,1.0).cam(1.6,520,900,1.42,.7).cam(3.7,620,900,1.22,.6).son(2.3,'golpe',.7).son(2.95,'crujido',.5)
    # 2. sale
    e = v.escena('sale', 4.6, 'avenida', entra='barrido', **FR); marcha(e, 4.6, .45)
    fila(e, [-1300+190*i for i in range(12)], 4.6, y=1385, sc=.84, z=-1, tone=.75)
    h = e.actor('libre', 700, y=1450, pose='proud', face=-1, z=3).pose(.2,'fist',.3).pose(1.5,'proud',.3).move(1.6,4.6,110)
    b = [e.actor('masa', x, y=1430, scale=.95, face=-1, pose='idle', z=2, tone=.95) for x in (890,1060)]; b[0].pose(1.9,'point',.25).pose(3.1,'laugh',.3).shake(3.1,9,7); b[1].pose(2.1,'laugh',.3).shake(2.1,9,7)
    e.di(.3,1.7,"THEN I'M OUT.",h).di(2.1,3.7,"YOU'LL FAIL.",b[0]).cam0(640,950,1.3).cam(1.6,560,960,1.02,1.2).cam(3.3,300,950,1.3,1.2).son(2.3,'multitud_risa',1.)
    # 3. el viejo
    e = v.escena('viejo', 6.6, 'avenida', entra='negro', luz=(540,420), color=(1,.86,.62), brillo=.26, oscuro=.88); e.haz = .22; marcha(e, 6.6, .22)
    fila(e, [-1700+190*i for i in range(16)], 6.6, y=1372, sc=.78, z=-1, tone=.4)
    p = e.actor('viejo_masa', 735, face=-1, scale=.96, pose=dict(base='hold', lean=14, head=22), z=2).pose(3.7,dict(base='give', hf=(225,120), hb=(200,130)),.5).pose(4.6,dict(base='sad', head=32),.6).turn(5.3,1).move(5.35,6.9,1130)
    h = e.actor('libre', 330, z=3, pose=dict(base='idle', head=12)).pose(3.9,dict(base='reach', lean=10, hf=(200,120), hb=(180,128)),.45).pose(4.6,dict(base='hold', head=26),.4).change(5.65,'libre_rojo').pose(5.6,dict(base='proud', head=2),.4)
    def zz(c, t, p=p, h=h):
        if t > 5.65: return
        a, b = p.joints(min(t,4.25)), h.joints(max(t,4.25)); k = ramp(t,4.15,4.35); x = a['hf'][0]*(1-k)+b['hf'][0]*k; y = a['hf'][1]*(1-k)+b['hf'][1]*k-16
        if t > 5.3: q = ramp(t,5.3,5.65); y += (1400-y)*q; x += (h.x0+20-x)*q
        g = cairo.RadialGradient(x,y,5,x,y,190); g.add_color_stop_rgba(0,1,.5,.35,.42); g.add_color_stop_rgba(1,1,.4,.2,0); c.set_source(g); c.arc(x,y,190,0,7); c.fill()
        zapatilla(c,x-12,y-8,.95,-1 if t < 4.25 else 1); zapatilla(c,x+12,y+4,.95,-1 if t < 4.25 else 1)
    e.pinta(zz, 4).di(.5,2.5,'I WANTED TO\nLEAVE TOO.',p).di(2.8,4.7,'I NEVER DARED.',p).son(4.25,'cristal',.8).son(5.65,'cristal',1.).son(2.8,'latido',.9).son(3.7,'latido',.9)
    e.cam0(560,960,1.12).cam(2.6,590,930,1.5,.9).cam(4.9,340,1330,2.4,.6).cam(6.05,360,1000,1.3,.5)
    # 4. escaleras
    e = v.escena('escalera', 4.4, 'escalera', luz=(700,300), color=(.75,.85,1), brillo=.2, oscuro=.6, entra='barrido'); e.lluvia = 1.; e.haz = 0
    g_ = e.actor('masa', 560, scale=.74, face=-1, pose='idle', z=1).pose(1.7,'laugh',.3).shake(1.7,9,7); g_.yf, g_.pisa = E.rampa, E.peldano
    h = e.actor('libre_rojo', -200, scale=.74, z=2).move(0,1.4,240,'run').pose(1.35,'fours',.25).pose(2.6,'kneel',.35).pose(2.95,'idle',.2).move(3.,4.4,820,'run'); h.yf, h.pisa = E.rampa, E.peldano
    e.di(1.75,3.05,'TOLD YOU.',g_).cam0(0,1040,1.2).cam(0,300,930,1.25,1.4).cam(1.5,400,690,1.22,.5).cam(2.9,600,730,1.1,1.4).son(1.45,'golpe',.9).tiembla(1.45,24,.4).son(1.8,'multitud_risa',.7).son(2.7,'latido',1.)
    # 5. mil días
    for i, (tx, sc) in enumerate((('DAY 1',.84),('DAY 100',.93),('DAY 1,000',1.02))):
        e = v.escena('dia%d'%i, 1.35, 'calle', luz=(540,430), color=((1,.8,.5),(.75,.85,1),(1,.8,.5))[i], oscuro=.66, brillo=.2, entra='flash', scroll=lambda t, i=i: (560+330*i)*t+i*300); e.lluvia = float(i == 1)
        for x in range(-100, 1700, 190): a = e.actor('masa', x, y=1372, scale=.74, face=-1, pose=GACHA, tone=.5, z=0); a.ph = 0; a.steps = lambda: []; a.move(-1, 1.35, x-520-260*i)
        j = e.actor('libre_rojo', 500, y=1450, scale=sc, z=2).run(-1,99,700+200*i).sweat(0)
        e.letrero(-1,2,tx,y=330,size=96).cam0(540,960,1.05).cam(0,540,950,1.14,1.35).son(0,'golpe',.55+.15*i); [e.son(.05+.26*q,'paso',.5) for q in range(5)]
    # 6. la duda
    dd = D-v.dur; e = v.escena('duda', dd, 'avenida', entra='negro', luz=(400,400), color=(.75,.85,1), brillo=.2, oscuro=.93, radio=980); marcha(e, 2.9, .3)
    h = e.actor('libre_rojo', 270, y=1450, pose='kneel', z=3).pose(2.6,dict(base='sad'),.7).move(3.1,3.9,420).pose(4.1,dict(base='sad',head=40),.4).pose(6.5,dict(base='guard',head=-6),.3)
    hueco = 720; r_ = fila(e, [hueco+185*i-190*2.9 for i in range(-9, 6) if i], 2.9, y=1385, sc=.88, z=-1, tone=.8)
    def silueta(c, t):
        k = ramp(t,2.7,3.3)*(1-ramp(t,6.4,6.8))
        if k:
            c.set_source_rgba(.85,.9,1,.65*k); c.set_line_width(6); c.set_dash([18,14]); c.arc(hueco+14,692,72,0,7); c.stroke(); c.move_to(hueco-36,780); c.line_to(hueco+44,780); c.line_to(hueco+48,1060); c.line_to(hueco+40,1370); c.line_to(hueco-40,1370); c.line_to(hueco-44,1060); c.close_path(); c.stroke(); c.set_dash([])
    viejo = v.esc[2]
    e.pinta(silueta, 0).di(.7,1.95,'COME BACK.',pos=(330,560)).di(1.75,3.0,'BE NORMAL.',pos=(760,480)).di(3.1,4.4,"YOUR PLACE\nIS HERE.",r_[9])
    e.recuerdo(4.6,6.9,viejo,2.9,(350,330),290,195,.56,(700,930),cola=h).di(4.9,6.8,'I NEVER DARED.',pos=(660,640))
    e.cam0(360,1060,1.45).cam(2.6,520,960,1.12,1.).cam(4.3,470,850,1.3,.7).cam(6.6,440,950,1.55,.8); [e.son(q,'latido',1.2) for q in (3.3,4.2,5.0,5.8,6.4,6.9)]; e.son(dd-1.6,'subida:1.5',1.)
    # 7. la verdad, desde arriba
    e = v.escena('circulo', 4.4, 'negro', foco=False, entra='flash'); CX, CY, R0 = 540, 900, 390
    def arriba(c, t):
        g = cairo.RadialGradient(CX,CY,60,CX,CY,1150); g.add_color_stop_rgb(0,.30,.33,.40); g.add_color_stop_rgb(1,.07,.08,.11); c.set_source(g); c.rectangle(-900,-700,2900,3300); c.fill()
        r = random.Random(6)
        for i in range(260): c.arc(-600+r.random()*2300,-400+r.random()*2700,2+r.random()*7,0,7); c.set_source_rgba(0,0,0,.18); c.fill()
        c.arc(CX,CY,R0,0,7); c.set_source_rgba(.03,.035,.05,.75); c.set_line_width(128); c.stroke(); c.arc(CX,CY,R0,0,7); c.set_source_rgba(.55,.6,.7,.16); c.set_line_width(96); c.stroke()
        for i in range(17):                                              # huellas rojas: se sale por la tangente
            u = i/16; x, y = CX+R0*.80+u*150, CY+R0*.62+u*430; c.save(); c.translate(x+(i%2)*20-10,y); c.rotate(-.33); c.scale(8,14); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.92,.2,.17,.35+.6*u); c.fill()
        n = 30
        for i in range(n+1):
            if i < n: a = i*6.2832/n+t*.30; x, y, q, w = CX+R0*math.cos(a), CY+R0*math.sin(a), hexc('#8d93a1'), a+math.pi/2
            else: x, y, q, w = CX+R0*.80+172, CY+R0*.62+480, (1,1,1), -2.2
            k = math.sin(t*6.3); c.save(); c.translate(x+16,y+20); c.scale(42,30); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(0,0,0,.4); c.fill()
            c.save(); c.translate(x,y); c.rotate(w); s_ = hexc('#e0322d') if i == n else mix((0,0,0),q,.55); kk = k if i < n else .3
            for d in (-1,1): c.save(); c.translate(14*d*kk+6,13*d); c.scale(17,9); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*s_); c.fill()
            c.save(); c.scale(16,36); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(*mix((0,0,0),q,.8)); c.fill()
            c.arc(3,0,21,0,7); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*q); c.fill(); c.restore()
    e.pinta(arriba,0).di(1.5,4.2,'THEY WERE WALKING\nIN CIRCLES.',pos=(540,985),size=52).cam0(860,1420,2.7).cam(.25,575,990,1.0,1.7).son(0,'golpe',1.2).son(1.5,'golpe',.7)
    # 8. la carrera
    e = v.escena('meta', 4.15, 'estadio', luz=(540,300), color=(.75,.87,1), oscuro=.5, entra='flash', scroll=lambda t: 1150*min(t,2.6)+(1035*(1-math.exp(-(t-2.6)/.9)) if t > 2.6 else 0), brillo=.3)
    for x, y, a_, b_, q in ((560,1385,.1,1.7,.9),(760,1395,.3,2.1,.92),(930,1405,.6,2.5,.95)): e.actor('masa', x, y=y, scale=q, z=0, tone=.95).run(-1,99,1000).move(a_,b_,-420,None)
    e.actor('libre_rojo', 330, y=1450, z=2).run(-1,3.,1150).move(.2,2.3,560,None).pose(2.9,'cheer',.3)
    def cinta(c, t):
        x = 560+(2.6-t)*1150
        if -200 < x < 1700 and t < 2.56: caja(c,x+60,560,18,860,'#e8e8ee',5); c.set_source_rgb(.95,.2,.17); c.rectangle(x+54,800,30,34); c.fill()
        if t >= 2.5:
            q = t-2.5; c.set_source_rgb(.95,.2,.17); c.set_line_width(26); c.set_line_join(1); c.move_to(640-q*300, 790+q*q*200)
            for i in range(24): c.line_to(610-i*24-q*330, 800+math.sin(i*.5+t*12)*30*min(1,i/4)+q*q*330)
            c.stroke()
    def conf(t1):
        def f(c, t):
            if t < t1: return
            r = random.Random(3); q = t-t1
            for i in range(170):
                x = r.random()*1900-420; vy = 300+r.random()*420; y = -160-r.random()*900+vy*q*1.7+(900 if t1 < 0 else 0); c.save(); c.translate(x+math.sin(t*3+i)*30, y); c.rotate(t*4+i); c.scale(1, math.sin(t*7+i) or .01); c.rectangle(-15,-10,30,20); c.restore(); c.set_source_rgb(*hexc(r.choice(['#e0322d','#ffd166','#f4f4f4']))); c.fill()
        return f
    e.pinta(cinta, 1.5).pinta(conf(2.6), 6).cam0(440,1000,1.35).cam(.15,560,960,1.05,1.7).cam(2.8,560,860,1.22,1.6).son(0,'golpe',1.1).son(.1,'publico',.6).son(2.55,'golpe',1).son(2.6,'publico',1.2).tiembla(2.55,24,.5)
    # 9. vuelve a por el viejo
    e = v.escena('vuelve', 8.8, 'avenida', entra='negro', luz=(540,420), color=(1,.86,.62), brillo=.28, oscuro=.8); e.haz = .24; marcha(e, 8.8, .2)
    fila(e, [-2100+190*i for i in range(18)], 8.8, y=1372, sc=.78, z=-1, tone=.45)
    V_ = dict(base='idle', lean=13, head=20)
    p = e.actor('viejo_masa', 330, scale=.96, pose=V_, z=2).move(-1,1.1,690).turn(1.3,-1).pose(1.4,dict(base='idle',lean=9,head=2),.4).pose(4.4,dict(base='sad',lean=16,head=36),.4).change(7.1,'viejo_rojo').pose(7.15,dict(base='idle',lean=2,head=-8),.8)
    h = e.actor('libre_rojo', -220, z=3).move(0,1.6,300).pose(2.7,dict(base='kneel',head=0,hf=(140,200),hb=(120,200)),.5).change(3.0,'libre').pose(3.2,dict(base='kneel',head=-16,hf=(185,150),hb=(165,158)),.4).pose(6.5,dict(base='kneel',lean=28,hf=(200,200),hb=(180,205)),.5).pose(7.5,dict(base='kneel',head=-22,hf=(110,200),hb=(90,200)),.4)
    def zz2(c, t, h=h):
        if not 3.0 <= t < 7.1: return
        J = h.joints(t); x, y = J['hf'][0]+14, J['hf'][1]-16; zapatilla(c,x-14,y-8,.95,1); zapatilla(c,x+12,y+4,.95,1)
    def luz9(c, t):
        k = ramp(t,7.0,7.4)
        if k: g = cairo.RadialGradient(690,1000,20,690,1000,560); g.add_color_stop_rgba(0,1,.85,.6,.5*k); g.add_color_stop_rgba(1,1,.8,.5,0); c.set_operator(cairo.OPERATOR_ADD); c.set_source(g); c.arc(690,1000,560,0,7); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    e.pinta(zz2, 4).pinta(luz9, 0).di(1.4,2.8,'YOU DID IT.',p).di(3.2,4.5,'YOUR TURN.',h).di(4.6,5.95,"IT'S TOO LATE.",p).di(6.05,7.6,'IT NEVER IS.',h)
    e.son(7.1,'cristal',1.1).son(7.1,'golpe',.6).cam0(500,960,1.1).cam(2.6,510,1030,1.35,.9).cam(4.4,620,930,1.5,.6).cam(6.3,560,1220,1.6,.8).cam(7.5,580,960,1.25,.9)
    # 10. la fila se rompe
    e = v.escena('rompe', 5.4, 'avenida', entra='barrido', luz=(540,380), color=(1,.88,.66), brillo=.42, oscuro=.5); e.haz = .3
    N = list(range(-2, 6)); xs = [120+165*i for i in N]
    p = e.actor('viejo_rojo', 300, y=1470, scale=.98, face=-1, z=5, pose='idle').pose(.1,'cheer',.25).pose(.9,'idle',.2).move(1.,2.6,-700,'run')
    for i, x in zip(N, xs):
        q = 1.0+((i*5)%8)*.24; a = e.actor('masa', x, scale=.9, z=1, pose=GACHA).change(q,'libre').pose(q,dict(base='idle',head=-14),.2).pose(q+.2,'cheer',.25).pose(q+.75,'idle',.15); f = -1 if i % 2 else 1; a.steps = lambda: []; a.turn(q+.8,f).move(q+.85,q+2.3,x+f*1500,'run'); e.son(q,'gota',.35)
    k_ = e.actor('masa', 540, y=1450, scale=.62, z=4, pose=GACHA).pose(3.9,dict(base='idle',head=-16),.3).change(4.25,'libre')
    e.di(4.0,5.35,'WHY?',k_,size=92).cam0(480,960,1.05).cam(.2,540,960,.98,1.2).cam(3.3,540,1130,1.75,1.1).son(1.0,'publico',.7)
    return v
