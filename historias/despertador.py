"""DISCIPLINE 2: el despertador. Cada mañana que se levanta, Distracción encoge. (acaba en lo más alto)"""
from motor import *
from extra import *
from luz import halo
from semilla import nube
from disciplina import rr, sobre, V
G = 1420; CAMA = G-172; L0, L1 = 430, 720
def cielo(c, x, y, w, h, d):
    g = cairo.LinearGradient(0,y,0,y+h)
    for s_, a, b, z in ((0,(.04,.05,.15),(.22,.30,.66),(.30,.62,.96)),(.55,(.07,.09,.23),(.86,.46,.58),(.55,.80,1.)),(1,(.12,.13,.30),(1.,.74,.42),(.82,.94,1.))): g.add_color_stop_rgb(s_,*(mix(a,b,min(1,d*2)) if d < .5 else mix(b,z,d*2-1)))
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def pieza(d=0., lluvia=0):
    """habitación; d: 0 noche, .5 amanecer, 1 mediodía"""
    def f(c, t):
        q = V(d,t); g = cairo.LinearGradient(0,-600,0,G); g.add_color_stop_rgb(0,*mix((.07,.07,.16),(.50,.56,.74),q)); g.add_color_stop_rgb(1,*mix((.15,.15,.31),(.84,.78,.76),q)); c.set_source(g); c.rectangle(-1500,-1500,4500,G+1500); c.fill()
        for i in range(-12,24): c.rectangle(i*130,-1500,5,G+1500); c.set_source_rgba(1,1,1,.025); c.fill()
        x, y, w, h = 620, 330, 380, 470; rr(c,x-26,y-26,w+52,h+52,12,mix((.33,.30,.46),(.96,.92,.88),q)); c.save(); c.rectangle(x,y,w,h); c.clip(); cielo(c,x,y,w,h,q); r = random.Random(4)
        for i in range(26): c.arc(x+r.random()*w,y+r.random()*h*.75,1.5+2.5*r.random(),0,7); c.set_source_rgba(1,1,1,max(0,1-q*3)*(.4+.6*r.random())); c.fill()
        if q < .3 and not lluvia: c.arc(x+275,y+105,42,0,7); c.set_source_rgba(.96,.95,.84,1-q*3.3); c.fill()
        if q > .7: c.arc(x+275,y+105,52,0,7); c.set_source_rgb(1,.95,.65); c.fill()
        for i in range(7): b = 90+r.random()*150; c.rectangle(x+i*56,y+h-b,58,b); c.set_source_rgb(*mix((.05,.05,.13),(.40,.44,.62),q)); c.fill()
        if lluvia:
            c.set_line_width(5); c.set_source_rgba(.7,.82,1,.75)
            for i in range(34): X = x+r.random()*w; Y = y+(r.random()*h+t*900)%h; c.move_to(X,Y); c.line_to(X-8,Y+46)
            c.stroke()
        c.restore(); c.rectangle(x+w/2-7,y,14,h); c.rectangle(x,y+h/2-7,w,14); c.set_source_rgb(*mix((.33,.30,.46),(.96,.92,.88),q)); c.fill(); rr(c,x-46,y+h+20,w+92,30,8,mix((.38,.35,.52),(1,.96,.92),q),11)
        if q > .3: c.save(); c.set_operator(cairo.OPERATOR_ADD); c.new_path(); c.move_to(x,y); c.line_to(x+w,y); c.line_to(x+w-260,G+500); c.line_to(x-560,G+500); c.close_path(); g = cairo.LinearGradient(0,y,0,G+400); g.add_color_stop_rgba(0,1,.82,.5,.26*q); g.add_color_stop_rgba(1,1,.8,.5,0); c.set_source(g); c.fill(); c.restore()
        g = cairo.LinearGradient(0,G-30,0,G+700); g.add_color_stop_rgb(0,*mix((.20,.14,.20),(.70,.47,.33),q)); g.add_color_stop_rgb(1,*mix((.06,.05,.09),(.34,.21,.16),q)); c.set_source(g); c.rectangle(-1500,G-30,4500,1800); c.fill(); c.rectangle(-1500,G-52,4500,24); c.set_source_rgb(*mix((.27,.25,.40),(.97,.93,.90),q)); c.fill()
        for i in range(5): c.rectangle(-1500,G+30+i*i*22+i*50,4500,5); c.set_source_rgba(0,0,0,.18); c.fill()
        c.save(); c.translate(470,G+75); c.scale(560,50); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(.35,.40,.85,.35); c.fill()
    return f
def cama(c, t):
    rr(c,-14,G-420,40,420,14,(.46,.29,.20)); rr(c,808,G-235,34,235,12,(.46,.29,.20)); rr(c,10,G-100,812,46,8,(.40,.25,.18)); rr(c,20,CAMA,796,82,20,(.90,.90,.97)); rr(c,34,CAMA-52,180,66,28,(1,1,1),12)
def manta(cub=0., alto=1.):
    """cub 0 hasta el pecho .. 1 tapa la cabeza; alto 1 con cuerpo, 0 vacía"""
    def f(c, t):
        k, a = V(cub,t), V(alto,t); x = 262-215*k+190*(1-a); y = CAMA-34-52*a-24*k; w = 5*math.sin(t*2.2)*a
        c.new_path(); c.move_to(x,G-70); c.curve_to(x-24,CAMA,x-10,y+10,x+56,y-w); c.curve_to(x+190,y-20*a-w,560,y+18,640,y+20); c.curve_to(700,y-16*a,770,y-30*a,806,y+26); c.curve_to(836,CAMA+20,822,G-120,828,G-66)
        for i in range(6): X = 828-(828-x)*(i+1)/6; c.curve_to(X+(828-x)/8,G-44,X+30,G-50,X,G-66)
        c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(16); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(0,y-20,0,G-60); g.add_color_stop_rgb(0,.45,.52,.95); g.add_color_stop_rgb(1,.27,.31,.70); c.set_source(g); c.fill()
        c.set_line_width(5); c.set_source_rgba(.1,.1,.35,.4)
        for i in range(4): X = x+130+i*(700-x)/4.2; c.move_to(X,y+40); c.curve_to(X+20,y+80,X-14,y+120,X+8,G-90); c.stroke()
        c.set_line_width(22); c.set_line_cap(1); c.set_source_rgb(.80,.84,1.); c.move_to(x+22,y+24); c.line_to(x+10,G-88); c.stroke()
    return f
def reloj(txt, suena=lambda t: 0, X=1090, on=lambda t: 1, dx=lambda t: 0):
    """mesita y despertador digital"""
    def f(c, t):
        rr(c,X-120,G-250,240,30,8,(.52,.33,.22)); rr(c,X-104,G-222,208,206,8,(.42,.26,.18)); rr(c,X-84,G-192,168,62,8,(.50,.32,.22),9); c.arc(X,G-160,9,0,7); c.set_source_rgb(.95,.8,.4); c.fill()
        s = suena(t); q = on(t); c.save(); c.translate(X+dx(t)+7*math.sin(t*75)*s,G-254-abs(12*math.sin(t*38))*s); c.rotate(.07*math.sin(t*62)*s)
        if q > .3: c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(0,-80,5,0,-80,330); g.add_color_stop_rgba(0,1,.15,.15,.30+.35*s); g.add_color_stop_rgba(1,1,.1,.1,0); c.set_source(g); c.arc(0,-80,330,0,7); c.fill(); c.restore()
        for z in (-1,1): c.save(); c.translate(z*70,-168); c.rotate(z*.4); c.scale(44,32); c.arc(0,0,1,math.pi,0); c.close_path(); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(1,.80,.28); c.fill()
        rr(c,-134,-160,268,160,30,(.90,.26,.30)); rr(c,-112,-138,224,112,14,(.08,.03,.05),6)
        if q > .3: E.rotulo(c,V(txt,t),0,-52,82,(1,.32,.28))
        else: c.set_line_width(7); c.set_source_rgba(1,1,1,.13); c.move_to(-90,-50); c.line_to(-30,-122); c.stroke()
        if s:
            c.set_line_width(12); c.set_line_cap(1); c.set_source_rgb(1,.85,.35)
            for i in range(5): a = -math.pi/2+(i-2)*.48; r_ = 205+16*math.sin(t*30); c.move_to(r_*math.cos(a),-80+r_*math.sin(a)); c.line_to((r_+46)*math.cos(a),-80+(r_+46)*math.sin(a)); c.stroke()
        c.restore()
    return f
def zetas(si=lambda t: 1, x=130):
    def f(c, t):
        if MUDO or not si(t): return
        for i in range(3): u = (t*.5+i*.33)%1; E.rotulo(c,'Z',x+50+70*u,CAMA-130-190*u,44+44*u,(.85,.9,1),(1-u)*.9)
    return f
def crece(a, f):
    def g(c, t): a.scale = f(t)
    return g
def suelo_c(x): return G-172+172*clamp((x-L0)/(L1-L0-70))
LIE = dict(base='lieback'); APRI = dict(base='pull',lean=56,hip=.80,head=16,hf=(40,276),hb=(110,262),ff=(70,0),fb=(-60,0)); DE = dict(base='idle',lean=8,head=12,hf=(120,90),hb=(-110,150))
def hombre(e, x=L0, pose=LIE): h = e.actor('dc', x, scale=.90, z=2, pose=pose); h.yf = suelo_c; h.steps = lambda: []; return h
def zc(H, z, M=300): return G-H-M+960/z
TONO = [0]
def cerro(x): return G-1500*ease(clamp((x-6000)/3600))
def fuera(d):
    """ciudad dormida, colina y sol"""
    def f(c, t):
        q = V(d,t); c.save(); x0, y0 = c.device_to_user(0,0); x1, y1 = c.device_to_user(1080,1920); W_, H_ = x1-x0, y1-y0; cielo(c,x0-200,y0-200,W_+400,H_*.9+200,q*.5); r = random.Random(5)
        for i in range(90): c.arc(x0+(r.random()*W_*1.2-x0*.03)%(W_*1.1),y0+r.random()*H_*.55,1.5+3*r.random(),0,7); c.set_source_rgba(1,1,1,max(0,1-q*1.8)*(.3+.6*r.random())); c.fill()
        sx, sy = x0+W_*.62, G-1500*.62*clamp((x0-5000)/3500)+260-1250*ramp(q,.35,1.); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for R, k in ((1500,.30),(560,.26)): g = cairo.RadialGradient(sx,sy,10,sx,sy,R); g.add_color_stop_rgba(0,1,.76,.38,k*q); g.add_color_stop_rgba(.4,1,.52,.25,k*q*.35); g.add_color_stop_rgba(1,1,.4,.2,0); c.set_source(g); c.arc(sx,sy,R,0,7); c.fill()
        for i in range(16): a = i*.3927+t*.05; g = cairo.RadialGradient(sx,sy,80,sx,sy,2300); k = .13*ramp(q,.55,1.); g.add_color_stop_rgba(0,1,.85,.5,k); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(sx,sy); c.line_to(sx+2300*math.cos(a-.08),sy+2300*math.sin(a-.08)); c.line_to(sx+2300*math.cos(a+.08),sy+2300*math.sin(a+.08)); c.close_path(); c.set_source(g); c.fill()
        c.restore(); c.arc(sx,sy,190,0,7); c.set_source_rgba(1,.86,.42,ramp(q,.3,.45)); c.fill()
        for j, (pf, base, q0, q1) in enumerate(((.25,520,(.10,.11,.26),(.72,.42,.54)),(.5,330,(.06,.07,.17),(.46,.27,.44)))):    # edificios con parallax
            w = 210; off = x0*(1-pf); n0 = int((x0-off)/w)-2; yb = G+60 if j else G+20
            for n in range(n0,n0+int(W_/w)+5):
                r2 = random.Random(n*7+j); h = base+r2.random()*330; X = n*w+off; c.rectangle(X,yb-h,w-8,h+3000); c.set_source_rgb(*mix(q0,q1,q)); c.fill()
                for a in range(4):
                    for b in range(int(h/80)-1): c.rectangle(X+24+a*44,yb-h+34+b*80,24,38); lit = r2.random() < .04; c.set_source_rgba(*((1,.82,.4,.8) if lit else (0,0,.05,.28))); c.fill()
        c.new_path(); c.move_to(x0-300,y1+900); xs = range(int(x0)-300,int(x1)+340,40); [c.line_to(x,cerro(x)) for x in xs]; c.line_to(x1+400,y1+900); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(20); c.stroke_preserve(); ym = cerro((x0+x1)/2); g = cairo.LinearGradient(0,ym-300,0,ym+900); g.add_color_stop_rgb(0,*mix((.17,.26,.36),(.62,.66,.34),q)); g.add_color_stop_rgb(1,*mix((.05,.08,.14),(.24,.27,.20),q)); c.set_source(g); c.fill()
        c.new_path(); [c.line_to(x,cerro(x)+16) for x in xs]; c.set_line_width(20); c.set_source_rgb(*mix((.30,.46,.52),(1.,.86,.46),q)); c.stroke()
        for n in range(int(x0/620)-1,int(x1/620)+2):                                    # farolas
            X = n*620+200
            if X > 6400: continue
            c.set_line_cap(1)
            for w, k in ((30,LINE),(14,(.36,.38,.52))): c.set_line_width(w); c.set_source_rgb(*k); c.move_to(X,cerro(X)); c.line_to(X,cerro(X)-640); c.line_to(X+90,cerro(X)-670); c.stroke()
            halo(c,X+100,cerro(X)-650,300,.8*(1-q)); c.arc(X+100,cerro(X)-655,22,0,7); c.set_source_rgb(1,.9,.6); c.fill()
        c.restore()
    return f
def corredor(e, x, **k): a = e.actor('dc', x, scale=.90, z=3, **k); a.yf = cerro; a.pisa = cerro; a.steps = lambda: []; return a
def video():
    D = 33.65
    v = Video('15_despertador', dict(titulo='Discipline vs Distraction: 5:00 AM ⏰', descripcion='He turned off the alarm. It did not matter.\n\nWin the morning.\n\n#shorts #discipline #motivation #animation #stickman', etiquetas=['discipline','5am','wake up early','morning motivation','motivation','self improvement','stickman animation'], comentario='What time do YOU wake up? 👇'),
        dict(seed=131, tono=45, bpm=110, plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False)
    # 1. las 5:00. ella pesa más que él
    e = v.escena('dia1', 5.0, 'negro', **K); e.pinta(pieza(0),-9).pinta(reloj('5:00',lambda t: 1 if t < 3.3 else 0),.5).pinta(cama,1).pinta(manta(lambda t: ramp(t,3.2,3.6)),3).pinta(zetas(lambda t: t > 3.7),6)
    h = hombre(e).pose(.7,dict(base='lieback',lean=-62,hf=(262,120)),.35).pose(1.7,LIE,.3); q = e.actor('di', 10, scale=1.55, z=0, pose=APRI).shake(1.4,1.9,4); q.steps = lambda: []
    e.di(1.55,3.3,'5 MORE MINUTES.',q,size=66).son(.0,'vibra',1.).son(1.,'vibra',.8).son(2.,'vibra',.6).son(1.6,'pum',.7).son(3.3,'pum',.6)
    e.cam0(1090,G-330,1.9).cam(.65,540,zc(1120,.78,330),.78,.7).cam(3.0,500,zc(1110,.82,330),.82,1.8)
    # 2. mediodía: otra vez tarde
    e = v.escena('tarde', 5.0, 'negro', **K); hr = lambda t: '%d:%02d'%(divmod(300+int(435*ramp(t,.1,1.15)),60)); e.pinta(pieza(lambda t: ramp(t,.1,1.15)*.72),-9).pinta(reloj(hr),.5).pinta(cama,1).pinta(manta(lambda t: 1-ramp(t,1.5,1.7),lambda t: 1-.9*ramp(t,1.75,2.1)),3)
    h = hombre(e).pose(1.5,dict(base='lieback',lean=-20,head=-6),.2).move(1.75,2.2,L1-20,None).pose(1.8,dict(base='sit'),.4).pose(2.5,dict(base='sitcry',lean=20),.4); q = e.actor('di', 60, scale=1.55, z=0, pose=dict(base='idle',hf=(60,250))).pose(2.2,'laugh',.3).shake(2.2,5,5)
    e.di(1.85,3.05,'NOT AGAIN...',h).di(3.2,4.9,'TOMORROW.',q,size=66).son(.05,'rebobina',.7).son(1.5,'pum',.7).cam0(1090,G-330,1.9).cam(1.2,460,zc(1430,.68,330),.68,.45).cam(2.9,410,zc(1450,.70,330),.70,.6)
    # 3. día 2: casi
    e = v.escena('dia2', 3.2, 'negro', entra='flash', **K); e.pinta(pieza(0),-9).pinta(reloj('5:00',lambda t: 1),.5).pinta(cama,1).pinta(manta(lambda t: ramp(t,2.5,2.8),lambda t: 1-.9*ramp(t,.4,.7)+.9*ramp(t,2.1,2.4)),3)
    h = hombre(e).move(.35,.8,L1-20,None).pose(.35,'sit',.4).move(1.88,2.16,L0,None).pose(2.03,LIE,.22); q = e.actor('di', 10, scale=1.50, z=0, pose=dict(base='idle',lean=10,hf=(120,150))).pose(1.4,dict(base='pull',lean=62,hip=.80,hf=(230,150),hb=(200,180)),.35).pose(2.1,APRI,.3)
    e.letrero(.1,3.1,'DAY 2',y=1400,size=130).di(1.5,2.75,"IT'S COLD.",q,size=66).son(0,'vibra',.8).son(1.1,'vibra',.6).son(2.0,'whoosh',.8).son(2.3,'pum',.8).cam0(520,zc(1290,.76,330),.76).cam(.2,520,zc(1290,.79,330),.79,2.8)
    # 4. día 3: un pie en el suelo
    e = v.escena('dia3', 3.6, 'negro', entra='flash', **K); PG = 1.95; e.pinta(pieza(.03),-9).pinta(reloj('5:00',lambda t, PG=PG: 1 if t < PG else 0),.5).pinta(cama,1).pinta(manta(0,lambda t: 1-ramp(t,.3,.6)),3)
    h = hombre(e).move(.3,.6,L1-20,None).pose(.25,'sit',.3).pose(.95,'idle',.35).move(1.1,1.75,890).pose(1.75,dict(base='reach',lean=26,hf=(210,150)),.2).pose(2.2,dict(base='proud'),.3); q = e.actor('di', 10, scale=1.45, z=0, pose=dict(base='give',hf=(230,120))).pose(2.05,dict(base='cover',head=-10),.25)
    e.pinta(crece(q,lambda t: 1.45-.30*ramp(t,2.1,2.4)),-20).letrero(.1,3.5,'DAY 3',y=1400,size=130).di(.4,1.6,'STAY.',q,size=66).di(2.15,3.5,'NO.',h,size=80).son(0,'vibra',.8).son(1.,'vibra',.6).son(PG,'golpe',.6).son(2.15,'cristal',.5).tiembla(PG,16,.25).cam0(500,zc(1370,.74,330),.74).cam(1.6,540,zc(1330,.76,330),.76,.9)
    # 5-7. cada mañana ella es más pequeña
    for i, (dia, txt, s_, dd, ll, dur) in enumerate(((10,"IT'S RAINING.",1.08,.04,1,2.7),(20,'JUST TODAY?',.78,.07,0,2.6),(29,'PLEASE?',.46,.10,0,None))):
        dur = dur or 24.8-v.dur; e = v.escena('dia%d'%dia, dur, 'negro', entra='flash', **K); e.pinta(pieza(dd,ll),-9).pinta(reloj('5:00',lambda t: 1 if t < .75 else 0),.5).pinta(cama,1).pinta(manta(0,lambda t: 1-ramp(t,.05,.3)),3)
        h = hombre(e,L1-20,'sit').pose(.12,'idle',.25).move(.2,.72,880).pose(.62,dict(base='reach',lean=24,hf=(210,150)),.15).pose(.95,'idle',.15).move(1.05,dur+.2,1850,'run'); xq = 330 if i < 2 else 560
        q = e.actor('di', 120 if i < 2 else xq, scale=s_, z=0 if i < 2 else 4, pose=dict(base='give',hf=(230,60))).pose(1.3,dict(base='reach',lean=26),.3); e.letrero(.05,dur-.05,'DAY %d'%dia,y=1400,size=130).di(.3,1.75,txt,q,size=60).son(0,'vibra',.7).son(.72,'golpe',.45).son(1.1,'whoosh',.7)
        z = (.80,.84,.90)[i]; e.cam0(570,zc(1080,z,330),z).cam(.1,640,zc(1080,z+.03,330),z+.03,dur)
    # 8. la trampa: sin alarma
    e = v.escena('trampa', 5.0, 'negro', entra='negro', **K); AP = 2.75; e.pinta(pieza(0),-9).pinta(reloj(lambda t: '11:%02d'%(58+int(t*.4)),on=lambda t: 1 if t < AP or AP+.12 < t < AP+.22 else 0),.5).pinta(cama,1).pinta(manta(),3).pinta(zetas(),6)
    h = hombre(e); q = e.actor('di', 1560, face=-1, scale=1.15, z=4, pose=dict(base='idle',lean=14,head=6)).move(.5,2.0,1350).pose(2.1,dict(base='reach',lean=34,hip=.92,hf=(150,250),hb=(60,200)),.45).pose(3.2,dict(base='laugh'),.35).shake(3.2,5,4)
    e.letrero(.3,2.0,'DAY 30',y=1400,size=130).di(3.15,4.8,'NO ALARM\nTOMORROW.',q,size=64).son(.6,'latido',.8).son(AP,'crujido',1.).son(AP+.05,'pum',.7).son(3.9,'latido',.9).cam0(480,zc(930,.92,330),.92).cam(.8,1110,zc(1090,.92,350),.92,1.3).cam(3.1,1200,zc(1130,.90,350),.90,.5)
    # 9. silencio... ¿se despierta?
    e = v.escena('silencio', D-v.dur, 'negro', entra='negro', **K); T = e.dur; e.pinta(pieza(lambda t: .10*ramp(t,1.,4.)),-9).pinta(reloj('',on=lambda t: 0),.5).pinta(cama,1).pinta(manta(lambda t: .12*math.sin(t*1.6)),3).pinta(zetas(lambda t: t < 1.7),6)
    h = hombre(e).pose(2.55,dict(base='lieback',head=16),.2).pose(3.05,dict(base='lieback',lean=-66,head=8,hf=(200,170)),.3); q = e.actor('di', -10, scale=1.5, z=0, pose=APRI)
    e.di(.4,1.75,'SLEEP.',q,size=66).son(.9,'latido',1.).son(1.7,'latido',1.1).son(2.5,'latido',1.2).son(T-1.4,'subida:1.3',1.).cam0(560,zc(1090,.78,330),.78).cam(.3,470,zc(1090,.82,330),.82,1.3).cam(1.9,190,CAMA-120,1.7,1.5)
    # 10. en pie, solo
    e = v.escena('arriba', 5.2, 'negro', entra='flash', **K); e.pinta(pieza(lambda t: .12+.10*ramp(t,0,5)),-9).pinta(reloj('',on=lambda t: 0),.5).pinta(cama,1)
    def vuela(c, t): c.save(); c.translate(560+520*t,CAMA-300-1500*t+700*t*t); c.rotate(-1.4*t-.3); c.scale(.8,.8); c.translate(-540,-CAMA); manta(0,.9)(c,t*5); c.restore()
    h = hombre(e,L1+60,dict(base='cheer')).pose(.9,dict(base='proud',head=-6),.3).turn(1.0,-1).pose(2.5,dict(base='fist',hf=(60,60),head=0),.3); q = e.actor('di', 60, scale=1.45, z=0, pose=dict(base='hit',lean=-30)).pose(.9,dict(base='open',lean=6,head=0),.3).pose(3.1,dict(base='cover',head=-14),.3)
    e.pinta(crece(q,lambda t: 1.45-.35*ramp(t,.0,.3)-.76*ramp(t,3.0,4.0)),-20).pinta(vuela,.8).di(1.0,2.4,'HOW?!\nNO ALARM!',q,size=62).di(2.55,5.0,'I AM\nTHE ALARM.',h,size=84).son(0,'golpe',1.4).son(.05,'cristal',.9).son(2.55,'golpe',.7).son(3.1,'whoosh',.6).tiembla(0,40,.6).tiembla(2.55,16,.3)
    e.cam0(620,zc(860,.95,350),.95).cam(.75,440,zc(1230,.78,350),.78,.5).cam(2.5,600,zc(930,.98,430),.98,.5).cam(3.1,430,zc(900,.86,430),.86,.8)
    # 11. corre mientras la ciudad duerme
    e = v.escena('corre', 5.6, 'negro', entra='barrido', **K); VX = 640; X0_ = 700; hx = lambda t: X0_+VX*t; e.pinta(fuera(lambda t: .06+.045*t),-9); h = corredor(e,X0_).move(0,6,hx(6),'run')
    q = e.actor('di', X0_-430, scale=.34, z=4).move(0,2.6,hx(2.6)-470,'run').pose(2.7,dict(base='fall'),.3); q.yf = q.pisa = cerro; q.steps = lambda: []
    e.di(.6,1.7,'WAIT!',q,size=52).di(2.55,3.7,'5 MORE...\nMINUTES...',q,size=48)
    e.cam0(X0_-60,zc(720,.92,380),.92)
    for i in range(22): p = i*.26; s_ = ramp(p,2.4,3.0)*(1-ramp(p,3.1,3.7)); e.cam(p,hx(p+.3)-60-250*s_+80*ramp(p,3.6,4.4),zc(720,.92-.1*s_,380),.92-.1*s_,.3)
    # 12. la colina
    e = v.escena('colina', 47.45-v.dur, 'negro', entra='barrido', **K); T = e.dur; xa, xb = 6500, 9350; hy = lambda t: xa+(xb-xa)*min(1,t/T); e.pinta(fuera(lambda t: .30+.05*t),-9); h = corredor(e,xa).move(0,T,xb,'run'); e.cam0(xa+70,cerro(xa)-720-380+960/.84,.84)
    for i in range(int(T/.26)): p = i*.26; e.cam(p,hy(p+.3)+70,cerro(hy(p+.3))-720-380+960/.84,.84,.3)
    # 13. el sol sale para él: aquí acaba
    e = v.escena('cima', 56.4-v.dur, 'negro', **K); F_ = 3.45; XF = 9900; Y = cerro(XF); e.pinta(fuera(lambda t: .46+.54*ramp(t,.2,6.5)),-9); h = corredor(e,9350); h.move(-.2,1.2,XF).pose(1.3,dict(base='idle',head=-8,lean=10),.3).pose(2.1,dict(base='open',head=-20,lean=-6),.6).pose(F_,'cheer',.25)
    def pajaros(c, t):
        c.set_line_cap(1); c.set_line_width(9); c.set_source_rgba(.25,.12,.25,ramp(t,F_,F_+.4))
        for i in range(9): u = t-F_; X = XF-650+i*70+u*(170+20*(i%3)); Y_ = Y-1000-(i*53%240)-u*70; a = 20*math.sin(t*9+i); c.move_to(X-36,Y_-a); c.curve_to(X-16,Y_-14,X-6,Y_-4,X,Y_); c.curve_to(X+6,Y_-4,X+16,Y_-14,X+36,Y_-a); c.stroke()
    def brillo(c, t):
        r = random.Random(3)
        for i in range(120):
            u = t-(F_+r.random()*4.4); a = -math.pi*(.1+.8*r.random()); vv, z = 420+r.random()*800, 6+r.random()*11; rx = r.random()
            if u > 0: c.arc(XF+(rx-.5)*900+math.cos(a)*vv*.4*u,Y-60+math.sin(a)*vv*u*.8+250*u*u,z*(.6+.4*math.sin(u*9+i)),0,7); c.set_source_rgba(1,.88,.5,max(0,1-u/3)); c.fill()
    e.pinta(pajaros,-1).pinta(brillo,8).letrero(F_+.8,20,'WIN THE\nMORNING.',y=1500,size=130).son(F_,'golpe',1.4).son(F_+.05,'cristal',1.1).son(F_+.1,'publico',1.).tiembla(F_,26,.5)
    e.cam0(9420,Y-1100+960/.84,.84).cam(0,XF+20,Y-1130+960/.95,.95,1.7).cam(F_-.2,XF+20,Y-560,.80,.5).cam(F_+.4,XF+20,Y-560,.66,4.7)
    return v
