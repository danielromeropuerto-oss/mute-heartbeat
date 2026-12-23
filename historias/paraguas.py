"""Un solo paraguas. Ella siempre lo cubría a él. (acaba en lo más alto)"""
from motor import *
from extra import *
from luz import halo
LOOKS.update(m1=L(shirt='#3f8f8a', pants='#3b3348', shoe='#5a3a30', hair='#3a2418', style='mono'), m2=L(shirt='#377a78', pants='#352f42', shoe='#4d332b', hair='#6b625f', style='mono'), m3=L(shirt='#4d9a94', pants='#3b3348', shoe='#5a3a30', hair='#c9cad0', style='mono'),
  h1=L(shirt='#e07a3f', pants='#2f4363', shoe='#e9e9ee', hair='#2a2320'), h2=L(shirt='#e07a3f', pants='#2f4363', shoe='#4a3a30', hair='#2a2320'),
  otra=L(shirt='#8a6fb0', pants='#3b3348', hair='#23202a', style='mono'), peq=L(shirt='#d9c25a', pants='#3a4258', hair='#23202a'))
G = 1420; AM = '#f7c331'; V = lambda q, t: q(t) if callable(q) else q
_r = random.Random(11); EDI = [(-2600+i*210+_r.random()*60, 420+_r.random()*640, 150+_r.random()*90, _r.random()) for i in range(38)]
def ciudad(dia=0.):
    """calle de noche con lluvia (0) .. sol después de la tormenta (1)"""
    def f(c, t):
        d = V(dia,t); c.save(); g = cairo.LinearGradient(0,-1100,0,G)
        for s_, a, b in ((0,(.05,.07,.15),(.10,.34,.78)),(.5,(.10,.13,.24),(.26,.56,.90)),(.8,(.17,.21,.34),(.62,.76,.86)),(1,(.22,.25,.38),(1.,.76,.50))): g.add_color_stop_rgb(s_,*mix(a,b,d))
        c.set_source(g); c.rectangle(-5000,-3500,12000,6500); c.fill()
        if d > .02:
            x0, _ = c.device_to_user(810,0); sy = 160; c.save(); c.set_operator(cairo.OPERATOR_ADD)
            for R, q in ((1300,.15),(420,.40)): g = cairo.RadialGradient(x0,sy,10,x0,sy,R); g.add_color_stop_rgba(0,1,.86,.5,q*d); g.add_color_stop_rgba(1,1,.6,.3,0); c.set_source(g); c.arc(x0,sy,R,0,7); c.fill()
            for i in range(14): a = i*.4488+t*.06; g = cairo.RadialGradient(x0,sy,90,x0,sy,2300); g.add_color_stop_rgba(0,1,.9,.6,.13*d); g.add_color_stop_rgba(1,1,.8,.5,0); c.new_path(); c.move_to(x0,sy); c.line_to(x0+2300*math.cos(a-.08),sy+2300*math.sin(a-.08)); c.line_to(x0+2300*math.cos(a+.08),sy+2300*math.sin(a+.08)); c.close_path(); c.set_source(g); c.fill()
            c.restore(); c.arc(x0,sy,105,0,7); c.set_source_rgba(1,.97,.80,d); c.fill()
            xm, _ = c.device_to_user(440,0)
            for i, q in enumerate(((.95,.30,.32),(1.,.60,.25),(1.,.88,.35),(.40,.80,.45),(.35,.62,.95),(.62,.42,.86))): c.new_path(); c.arc(xm,G+120,1290-i*44,math.pi,2*math.pi); c.set_line_width(45); c.set_source_rgba(*q,.72*ramp(d,.55,1.)); c.stroke()
        for x, h, w, q in EDI:                                                 # fondo lejano y cercano
            c.rectangle(x+70,G-h*.72-330,w*1.1,h+400); c.set_source_rgb(*mix((.13,.16,.28),(.66,.72,.84),d)); c.fill()
        for i, (x, h, w, q) in enumerate(EDI):
            c.rectangle(x,G-h,w,h); c.set_source_rgb(*mix((.085+.02*q,.10+.02*q,.19+.03*q),(.74-.16*q,.48+.06*q,.42+.12*q),d)); c.fill()
            for a in range(3):
                for b in range(int(h/92)):
                    on = (i*7+a*5+b*3)%5 < 2; c.rectangle(x+20+a*(w-40)/3,G-h+30+b*92,(w-40)/3-16,46); c.set_source_rgba(*(mix((1,.78,.42),(1,.95,.80),d) if on else mix((.05,.06,.12),(.40,.50,.66),d)),.85 if on else .7); c.fill()
        c.rectangle(-5000,G-8,12000,2600); g = cairo.LinearGradient(0,G,0,G+700); g.add_color_stop_rgb(0,*mix((.17,.19,.29),(.64,.52,.50),d)); g.add_color_stop_rgb(1,*mix((.06,.07,.12),(.44,.38,.42),d)); c.set_source(g); c.fill(); linea(c,(-5000,G-8),(7000,G-8),w=9,a=.95)
        for i in range(44): x = -2600+i*170; c.move_to(x,G-4); c.line_to(x-90,G+160); c.set_source_rgba(0,0,0,.22); c.set_line_width(5); c.stroke()
        c.rectangle(-5000,G+160,12000,26); c.set_source_rgba(0,0,0,.28); c.fill(); r = random.Random(4)
        for i in range(22):                                                    # charcos
            x, y, w = -2500+i*310+r.random()*90, G+40+r.random()*90+(230 if i%2 else 0), 90+r.random()*110; c.save(); c.translate(x,y); c.scale(1,.17); c.arc(0,0,w,0,7); c.restore(); c.set_source_rgba(*mix((.40,.50,.74),(.74,.90,1.),d),.42); c.fill()
        for i in range(8):                                                     # farolas
            x = -2300+i*860; c.set_line_cap(1)
            for w, q in ((26,LINE),(13,mix((.24,.27,.38),(.42,.40,.48),d))): c.set_line_width(w); c.set_source_rgb(*q); c.move_to(x,G-4); c.line_to(x,620); c.curve_to(x,540,x+70,530,x+110,545); c.stroke()
            c.arc(x+118,566,30,0,7); c.set_source_rgb(1,.88,.58); c.fill()
            if d < .7: halo(c,x+118,566,330,.42*(1-d))
        c.restore()
    return f
def dosel(c, x, y, R, a=0., col=AM):
    """tela del paraguas; x,y = centro del borde inferior"""
    c.save(); c.translate(x,y); c.rotate(a); q = hexc(col); H = R*.62; c.set_line_join(1); c.set_line_cap(1)
    def forma():
        c.new_path(); c.move_to(-R,0); c.curve_to(-R*.92,-H*1.25,R*.92,-H*1.25,R,0)
        for i in range(5): x1 = R-(i+1)*2*R/5; c.curve_to(x1+R*.30,-R*.13,x1+R*.10,-R*.13,x1,0)
        c.close_path()
    c.move_to(0,-H*.95); c.line_to(0,-H*1.12-14); c.set_line_width(20); c.set_source_rgb(*LINE); c.stroke(); forma(); c.set_source_rgb(*LINE); c.set_line_width(19); c.stroke_preserve(); g = cairo.LinearGradient(-R,-H,R,0); g.add_color_stop_rgb(0,*mix(q,(1,1,1),.25)); g.add_color_stop_rgb(1,*mix(q,(.70,.30,.05),.30)); c.set_source(g); c.fill()
    c.set_line_width(6); c.set_source_rgba(.45,.22,.02,.55)
    for i in range(1,5): x1 = R-i*2*R/5; c.move_to(0,-H*.94); c.curve_to(x1*.6,-H*.9,x1,-H*.5,x1,0); c.stroke()
    c.restore()
def paraguas(a, par, ang=0., si=lambda t: 1, col=AM):
    """par(t) -> (x,y,R) borde inferior de la tela; el palo va hasta la mano de a"""
    def f(c, t):
        if not si(t): return
        x, y, R = par(t); q = V(ang,t); c.set_line_cap(1)
        if a is not None:
            hx, hy = a.joints(t)['hf']
        else: hx, hy = x-math.sin(q)*R*1.25, y+math.cos(q)*R*1.25
        for w, cc in ((21,LINE),(10,hexc('#8a5a34'))): c.set_line_width(w); c.set_source_rgb(*cc); c.move_to(x+math.sin(q)*R*.5,y-math.cos(q)*R*.5); c.line_to(hx,hy); c.line_to(hx+(hx-x)*.10,hy+34); c.stroke()
        dosel(c,x,y,R,q,col)
    return f
def agua(q=1., pars=(), v=2300, sesgo=-.10):
    """lluvia que NO entra debajo de los paraguas"""
    def f(c, t):
        k = V(q,t); r = random.Random(21); c.set_line_cap(1); x0, y0 = c.device_to_user(-120,-60); x1, y1 = c.device_to_user(1200,1980); W_, H_ = x1-x0, min(y1,G+330)-y0; P = [p(t) for p in pars]
        for i in range(int(230*k)):
            z = .7+.5*r.random(); a, b = r.random(), r.random(); y = y0+((b*H_+v*z*t) % H_); x = x0+((a*W_*1.0-x0*1.) % W_)+(y-y0)*sesgo; L_ = 62*z
            if any(abs(x-px) < pr*.98 and y > py-pr*.55 for px, py, pr in P): continue
            c.move_to(x,y); c.line_to(x-sesgo*L_*-1,y-L_) if 0 else c.line_to(x-sesgo*L_,y-L_); c.set_source_rgba(.72,.84,1,.30+.35*r.random()); c.set_line_width(3+2*z); c.stroke()
        for i in range(int(26*k)):
            a = r.random(); u = (t*2.3+r.random()) % 1; x = x0+a*W_; y = G+10+r.random()*150
            if any(abs(x-px) < pr*.95 for px, py, pr in P): continue
            c.save(); c.translate(x,y); c.scale(1,.28); c.arc(0,0,8+34*u,0,7); c.restore(); c.set_source_rgba(.8,.9,1,.45*(1-u)); c.set_line_width(4); c.stroke()
        for px, py, pr in P:                                                   # salpica en la tela
            for i in range(int(16*k)):
                u = (t*3.1+r.random()) % 1; b = -1+2*r.random(); x = px+b*pr*.92; y = py-pr*.60*(1-b*b)**.6-8; s_ = 1 if r.random() > .5 else -1; c.arc(x+s_*26*u,y-34*u+46*u*u,5*(1-u)+1.5,0,7); c.set_source_rgba(.85,.94,1,.9*(1-u)); c.fill()
    return f
def chorrea(a, q=1.):
    """está empapada: gotas que le caen de la cara, codos y manos"""
    def f(c, t):
        k = V(q,t)
        if k <= 0: return
        J = a.joints(t); r = random.Random(2)
        for i in range(int(15*k)):
            p = J[('head','elf','hf','sh','hip')[i%5]]; u = (t*(1.1+.5*r.random())+r.random()) % 1; x = p[0]+(r.random()-.5)*88*J['k']; y = p[1]+20*J['k']+430*u*u*J['k']; z = 7.5*J['k']+2
            if y > G: continue
            c.new_path(); c.move_to(x,y-z*2.4); c.curve_to(x+z*.5,y-z,x+z,y-z*.5,x+z,y); c.arc(x,y,z,0,math.pi); c.curve_to(x-z,y-z*.5,x-z*.5,y-z,x,y-z*2.4); c.set_source_rgba(.58,.82,1,.95*(1-u*.4)); c.fill()
    return f
def cab(a, dy=300, dx=0, R=250): return lambda t: (a.joints(t)['head'][0]+dx, a.joints(t)['head'][1]-dy*a.scale, R)
def ojo(z, H=900, M=250): return G-H-M+960/z
def video():
    D = 33.65; ES = 'ARE YOU WET, MOM?'
    v = Video('12_paraguas', dict(titulo='"Are you wet, Mom?" She always said no ☔', descripcion='She was soaked. Every single time.\n\n#shorts #mom #motivation #animation #stickman', etiquetas=['mom','mother','family','emotional story','animated story','stickman animation'], comentario='Tag the one who covered you. 👇'),
        dict(seed=101, tono=44, bpm=110, plan=[(0,'triste'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False); LL = dict(base='idle',lean=4,head=8,hf=(150,-70)); luz = lambda e: e
    # 1. el paraguas
    e = v.escena('uno', 5.0, 'negro', **K); e.pinta(ciudad(),-9)
    n = e.actor('h1', 520, scale=.58, z=3).move(-.5,2.2,760); m = e.actor('m1', 300, scale=.94, z=2, pose=LL).move(-.5,2.2,540).pose(3.2,dict(LL,head=20),.4); p = cab(n,200,-10,225)
    n.turn(2.4,-1).pose(2.4,dict(base='idle',head=-24),.3); e.pinta(paraguas(m,p,.05),4).pinta(chorrea(m),5).pinta(agua(1.,[p]),6)
    e.di(1.9,3.4,'ARE YOU WET,\nMOM?',pos=(800,425)).di(3.5,4.9,'NO.',m,size=76).cam0(560,900,1.0).cam(.5,650,ojo(1.12),1.12,1.6).cam(3.2,590,ojo(1.32),1.32,1.)
    # 2. bailando
    e = v.escena('dos', 5.0, 'negro', entra='barrido', **K); e.pinta(ciudad(),-9)
    n = e.actor('h1', 740, scale=.60, face=-1, z=3, pose=dict(base='idle',head=-22)); m = e.actor('m1', 470, scale=.94, z=2, pose=dict(LL,hb=(110,60),lean=8)).shake(0,3.0,9); p = cab(n,200,0,235)
    m.pose(3.0,dict(base='idle',hf=(150,-70),hb=(-150,-160),lean=-8,head=-10),.25).pose(3.5,dict(base='idle',hf=(150,-60),hb=(-120,-190),lean=8,head=6,ff=(90,40)),.25).pose(4.0,dict(base='idle',hf=(150,-70),hb=(-150,-150),lean=-8,head=-10),.25).pose(4.5,dict(base='idle',hf=(150,-60),hb=(-120,-190),lean=8,head=6,ff=(90,40)),.25)
    e.pinta(paraguas(m,p,lambda t: .10*math.sin(t*7)),4).pinta(chorrea(m),5).pinta(agua(1.5,[p],2900,-.22),6)
    e.di(.5,2.6,"YOU'RE\nSHAKING.",pos=(800,390)).di(2.9,4.85,"I'M DANCING.",m).cam0(600,ojo(1.0),1.0).cam(.3,610,ojo(1.15),1.15,2.2).cam(2.8,570,ojo(1.28),1.28,1.)
    # 3. los años: siempre sobre él
    for i, (ed, hs, ml) in enumerate((('AGE 6',.58,'m1'),('AGE 10',.70,'m1'),('AGE 14',.84,'m2'),('AGE 18',.97,'m2'))):
        e = v.escena('anos%d'%i, 1.25, 'negro', entra='flash', **K); e.pinta(ciudad(),-9); n = e.actor('h1' if i < 3 else 'h2', 640, scale=hs, z=3).move(-1,1.3,760); m = e.actor(ml, 400, scale=.94-.02*i, z=2, pose=dict(LL,lean=6+5*i,head=8+4*i,hf=(165,-70-45*i))).move(-1,1.3,520); p = cab(n,205,0,215+22*i)
        e.pinta(paraguas(m,p,.05),4).pinta(chorrea(m),5).pinta(agua(1.2,[p]),6).letrero(-1,9,ed,y=1560,size=120).cam0(620,ojo(1.02,1050),1.02).cam(0,650,ojo(1.08,1050),1.08,1.25).son(.05,'pum',.6)
    # 4. llévatelo
    e = v.escena('toma', 5.0, 'negro', entra='barrido', **K); e.pinta(ciudad(),-9)
    n = e.actor('h2', 790, scale=.98, face=-1, z=3).pose(1.0,dict(base='idle',hf=(150,-70)),.4).turn(3.6,1).move(3.7,5.0,1290); m = e.actor('m2', 440, scale=.90, z=2, pose=dict(LL,hf=(190,-20))).pose(1.6,dict(base='idle',head=-6),.4).pose(3.7,dict(base='wave'),.3)
    def p4(t, n=n, m=m): k = ramp(t,.9,1.5); a = n.joints(t); b = m.joints(t); return (b['head'][0]+(a['head'][0]-b['head'][0])*(.55+.45*k), a['head'][1]-205, 265)
    e.pinta(paraguas(m,p4,.05,lambda t: t < 1.2),4).pinta(paraguas(n,p4,.05,lambda t: t >= 1.2),4).pinta(chorrea(m,lambda t: ramp(t,1.6,2.4)),5).pinta(agua(1.2,[p4]),6)
    e.di(.1,1.4,'TAKE IT.',pos=(430,560)).di(1.5,2.5,'AND YOU?',n,pos=None).di(2.55,3.9,"IT'S JUST RAIN.",m).cam0(620,ojo(1.0,1080),1.0).cam(3.6,560,ojo(1.12,960),1.12,1.3)
    # 5. años después ve a otra madre
    e = v.escena('otra', 4.8, 'negro', entra='negro', **K); e.pinta(ciudad(),-9)
    n = e.actor('h2', 150, scale=.98, z=3, pose=dict(base='idle',hf=(130,-80))).move(-.4,1.4,330).pose(1.7,dict(base='idle',hf=(130,-80),head=14),.4); p = cab(n,205,10,265)
    c1 = e.actor('peq', 960, scale=.55, z=2).move(-.4,4.8,1040); o = e.actor('otra', 780, scale=.88, z=1.9, pose=LL).move(-.4,4.8,860); p2 = cab(c1,200,0,205)
    e.pinta(paraguas(n,p,.05),4).pinta(paraguas(o,p2,.05,col='#c65b7c'),3).pinta(chorrea(o),5).pinta(agua(1.2,[p,p2]),6).letrero(-1,1.5,'YEARS LATER',y=1560,size=96)
    e.di(2.9,4.7,"SHE'S SOAKED...",n).son(2.6,'latido',1.1).son(3.6,'latido',1.1).cam0(560,ojo(.95,1080),.95).cam(1.5,820,ojo(1.25,900,150),1.25,1.0).cam(2.8,440,ojo(1.3,1080,60),1.3,.6)
    # 6. lo entiende
    e = v.escena('entiende', 4.9, 'negro', **K); e.pinta(ciudad(),-9); n = e.actor('h2', 540, scale=.98, z=3, pose=dict(base='idle',hf=(130,-80),head=14)).pose(3.3,dict(base='idle',hf=(130,-60),head=30),.5).tears(3.0); p = cab(n,205,10,265)
    e.pinta(paraguas(n,p,.05),4).pinta(agua(.9,[p]),6)
    e.recuerdo(.2,3.2,v.esc[0],4.2,(300,420),255,205,.46,(560,800)).recuerdo(1.1,3.2,v.esc[1],3.6,(785,420),255,205,.46,(570,800))
    e.di(3.3,4.8,'SO WAS SHE.',n).son(.4,'latido',1.1).son(1.3,'latido',1.1).son(2.2,'latido',1.1).cam0(540,820,1.0).cam(3.0,550,ojo(1.25,1080,60),1.25,.8)
    # 7. sola en la lluvia
    MX = 620; e = v.escena('sola', D-v.dur, 'negro', entra='negro', **K); T = e.dur; e.pinta(ciudad(),-9)
    def banco(c, t):
        for w, q in ((34,LINE),(20,(.50,.34,.24))): c.set_line_width(w); c.set_line_cap(1); c.set_source_rgb(*q); c.move_to(MX-210,G-205); c.line_to(MX+150,G-205); c.move_to(MX-170,G-200); c.line_to(MX-170,G-8); c.move_to(MX+110,G-200); c.line_to(MX+110,G-8); c.stroke()
    e.pinta(banco,.5); m = e.actor('m3', MX-40, scale=.88, z=2, pose=dict(base='sitcry',lean=24)).shake(0,3.4,6).pose(2.95,dict(base='sit',head=4),.4); q7 = lambda t: (MX+900-930*ramp(t,2.5,3.3), 640, 330)
    e.pinta(chorrea(m),5).pinta(agua(1.5,[q7],2700),6).pinta(paraguas(None,q7,0),7).son(.6,'latido',1.).son(1.6,'latido',1.).son(T-1.5,'subida:1.4',1.).cam0(620,900,.85).cam(.1,610,1000,1.25,2.6)
    # 8. ¿estás mojada?
    e = v.escena('si', 5.2, 'negro', entra='flash', **K); e.pinta(ciudad(.0),-9).pinta(banco,.5)
    m = e.actor('m3', MX-40, scale=.88, z=2, pose=dict(base='sit',head=-22)).pose(2.5,dict(base='sit',head=10),.4).tears(2.6); n = e.actor('h2', 960, scale=.98, face=-1, z=3, pose=dict(base='idle',lean=8,head=20,hf=(170,-90))); p = lambda t: (MX-10, 560, 330)
    e.pinta(paraguas(n,p,-.06),4).pinta(chorrea(n,lambda t: ramp(t,.4,1.2)),5).pinta(agua(1.4,[p]),6).di(.55,2.3,ES,pos=(800,330)).di(2.75,5.0,'...YES.',m,size=84).son(0,'golpe',1.).son(2.7,'cristal',.8).cam0(720,930,1.0).cam(.2,740,890,1.08,1.6).cam(2.5,640,960,1.42,1.)
    # 9. y tú, hijo?
    e = v.escena('yo', 4.8, 'negro', **K); e.pinta(ciudad(lambda t: .06*t/4.8),-9)
    m = e.actor('m3', 480, scale=.88, z=2, pose=dict(base='idle',head=-14)); n = e.actor('h2', 800, scale=.98, face=-1, z=3, pose=dict(base='idle',lean=5,head=12,hf=(165,-110))).pose(2.5,dict(base='idle',lean=-3,head=2,hf=(165,-110),hb=(-120,120)),.3); p = cab(m,215,-20,285)
    e.pinta(paraguas(n,p,-.05),4).pinta(chorrea(n,1.3),5).pinta(agua(1.4,[p]),6).di(.4,2.3,'ARE YOU WET,\nSON?',pos=(330,400)).di(2.6,4.7,'NO.',n,size=84).cam0(640,ojo(1.0,1080),1.0).cam(.2,640,ojo(1.08,1080,120),1.08,1.8).cam(2.4,700,ojo(1.25,1000,150),1.25,.9)
    # 10. caminan; empieza a parar
    e = v.escena('juntos', 3.8, 'negro', entra='barrido', **K); e.pinta(ciudad(lambda t: .06+.22*ramp(t,0,3.8)),-9)
    n = e.actor('h2', 300, scale=.98, z=2, pose=dict(base='idle',hf=(150,-150),hb=(60,180))).move(-.2,3.9,760); m = e.actor('m3', 500, scale=.88, z=3, pose=dict(base='idle',head=-4)).move(-.2,3.9,960); p = cab(m,240,-60,340)
    e.pinta(paraguas(n,p,.03),4).pinta(agua(lambda t: 1.2*(1-ramp(t,.8,3.6)),[p]),6); e.cam0(440,ojo(.98,1080),.98).cam(0,820,ojo(1.04,1080),1.04,3.8).son(3.0,'cristal',.7)
    # 11. sale el sol: aquí acaba
    e = v.escena('sol', 56.4-v.dur, 'negro', **K); F_ = 3.55; dd = lambda t: .28+.22*ramp(t,0,F_-.5)+.5*ramp(t,F_-.3,F_+1.6); e.pinta(ciudad(dd),-9)
    n = e.actor('h2', 380, scale=.98, z=2, pose=dict(base='idle',hf=(150,-150),head=-8)).pose(1.0,dict(base='idle',hf=(110,60),head=6),.4).pose(F_-.4,dict(base='idle',hf=(100,150),lean=10),.3).pose(F_,'cheer',.25)
    m = e.actor('m3', 560, scale=.88, z=3, pose=dict(base='idle',head=-18)).move(1.1,1.9,760).pose(1.9,dict(base='open',head=-20),.4)
    for i in range(11): q = F_-.1+i*.45; m.pose(q,dict(base='cheer',lean=(-11,11)[i%2],hf=((120,-250),(170,-150))[i%2],hb=((-160,-150),(-100,-255))[i%2],ff=((50,0),(110,70))[i%2],fb=((-90,60),(-46,0))[i%2],head=(-16,4)[i%2]),.34)
    J1 = cab(m,240,-60,340)
    def p11(t):
        if t < F_: k = ramp(t,.9,1.6); x, y, R = J1(min(t,.9)); return (x+(300-x)*k, y+(560-y)*k-0*k, R*(1-.15*k))
        u = t-F_; return (300+48*u, 560-350*(1-math.exp(-u*1.3))-12*u, 289)
    e.pinta(paraguas(n,p11,lambda t: -.05-.35*ramp(t,.9,1.6),lambda t: t < F_),4).pinta(paraguas(None,p11,lambda t: -.4+.5*(t-F_)*.55+.12*math.sin(t*3),lambda t: t >= F_),5)
    def chispa(c, t):
        r = random.Random(8); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(150):
            u = t-F_-r.random()*4.6; x, y, z = -250+r.random()*1700, 200+r.random()*1300, 4+r.random()*8
            if 0 < u < 1.6: b = math.sin(math.pi*u/1.6); y -= 130*u; g = cairo.RadialGradient(x,y,0,x,y,z*4); g.add_color_stop_rgba(0,1,.97,.8,b); g.add_color_stop_rgba(.3,1,.85,.45,.5*b); g.add_color_stop_rgba(1,1,.7,.2,0); c.set_source(g); c.arc(x,y,z*4,0,7); c.fill()
        c.restore()
    e.pinta(chispa,8).pinta(agua(lambda t: .15*(1-ramp(t,0,1.))),6)
    e.di(1.95,3.3,'NOW...',m).di(F_+.25,F_+2.6,"I'M DANCING.",m,size=66).letrero(F_+2.8,20,'COVER THE ONE\nWHO COVERED YOU.',y=1540,size=88).son(F_,'golpe',1.2).son(F_,'cristal',1.1).son(F_+.1,'publico',.7).tiembla(F_,14,.4)
    e.cam0(480,ojo(1.0,1080),1.0).cam(.8,600,ojo(1.1,960),1.1,1.2).cam(F_-.1,620,ojo(1.0,980),1.0,.6).cam(F_+.8,560,ojo(.80,1130,330),.80,4.2)
    return v
