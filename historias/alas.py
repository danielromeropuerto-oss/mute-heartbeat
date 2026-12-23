"""Se cae mil veces. Cada vez, un poco más lejos. (acaba en lo más alto)"""
from motor import *
from extra import *
import piedras
from luz import halo
from semilla import nube
_a = dict(shirt='#e5483f', pants='#2b3f5f', shoe='#e9e9ee', hair='#2a2320')
LOOKS.update(ala=L(**_a), ala_s=L(**_a, style='pinchos'), ala_v=L(**_a, extra=('cinta',)))
G = 1420; V = lambda q, t: q(t) if callable(q) else q
def valle(dia=.5, hC=420, XL=330, gris=0.):
    """un borde a la izquierda y un valle enorme; hC = altura del borde"""
    def f(c, t):
        d, s = V(dia,t), V(gris,t); c.save(); g = cairo.LinearGradient(0,-3300,0,G)
        for i, (s_, a, b) in enumerate(((0,(.03,.04,.13),(.14,.36,.80)),(.55,(.05,.07,.19),(.34,.62,.94)),(.85,(.13,.15,.30),(.98,.80,.62)),(1,(.24,.22,.36),(1.,.70,.46)))): g.add_color_stop_rgb(s_,*mix(mix(a,b,d),(.32,.35,.43),s*.7))
        c.set_source(g); c.rectangle(-4000,-9000,14000,12000); c.fill(); r = random.Random(5)
        for i in range(240): x, y = -1200+r.random()*5200, -3000+r.random()*3900; c.arc(x,y,1.5+r.random()*3,0,7); c.set_source_rgba(1,1,1,max(0,1-d*2)*(1-s)*(.3+.5*r.random())); c.fill()
        for j in range(4):
            r = random.Random(20+j); x = -3000; up = 0; c.move_to(-3000,G+20)
            while x < 9000: c.line_to(x,G-60-(3-j)*95-(r.random()*230+110 if up else 0)*(1.1-.22*j)); x += 190+r.random()*230; up ^= 1
            c.line_to(9000,G+20); c.close_path(); c.set_source_rgb(*mix(mix((.13-.02*j,.15-.02*j,.29-.04*j),(.66-.13*j,.62-.09*j,.76-.15*j),d),(.28-.04*j,.31-.04*j,.38-.05*j),s*.6)); c.fill()
        g = cairo.LinearGradient(0,G,0,G+700); g.add_color_stop_rgb(0,*mix((.17,.23,.24),(.50,.68,.34),d*(1-s*.5))); g.add_color_stop_rgb(1,.06,.10,.10); c.set_source(g); c.rectangle(-4000,G-8,14000,3000); c.fill(); linea(c,(-4000,G-8),(10000,G-8),w=9,a=.95); r = random.Random(7)
        for i in range(150): x, y = -900+r.random()*5200, G+20+r.random()*560; c.move_to(x,y); c.line_to(x+7,y-20); c.line_to(x+15,y); c.set_source_rgba(0,.06,.02,.25); c.fill()
        yb = G-hC; r = random.Random(3); c.new_path(); c.move_to(-4000,G+30); c.line_to(-4000,yb); c.line_to(XL,yb); y = yb; x = XL
        while y < G-60: y += 95+r.random()*60; x = XL-20-r.random()*46+(y-yb)*.03; c.line_to(x,min(y,G)); c.line_to(x+22,min(y+14,G))
        c.line_to(XL+20,G+30); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(XL-700,0,XL,0); g.add_color_stop_rgb(0,*mix((.16,.16,.24),(.50,.36,.32),d)); g.add_color_stop_rgb(1,*mix((.27,.26,.35),(.80,.58,.44),d)); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
        for i in range(int(hC/7)): x, y, w = XL-900+r.random()*900, yb+50+r.random()*hC, 30+r.random()*80; c.new_path(); c.move_to(x,y); c.line_to(x+w,y-w*.3); c.line_to(x+w*.8,y+w*.3); c.close_path(); c.set_source_rgba(0,0,.02,.16); c.fill()
        c.rectangle(-4000,yb,6000,26); c.set_source_rgb(*mix((.24,.33,.33),(.52,.72,.36),d)); c.fill(); c.restore(); c.restore()
    return f
TI = dict(carton=((.80,.60,.38),(.62,.44,.26)), tela=((.95,.90,.78),(.80,.70,.52)), oro=((1.,.98,.90),(1.,.78,.36)))
def ala(a, W, tipo='carton', aleteo=0., abre=1., cerca=True):
    """alas a la espalda. abre 0 plegadas .. 1 abiertas; aleteo: ángulo(t)"""
    def f(c, t):
        J = a.joints(t); k, d = J['k'], J['f']; q, o, w = V(aleteo,t), V(abre,t), W*k; sh, hip = J['sh'], J['hip']; n = math.hypot(hip[0]-sh[0],hip[1]-sh[1]) or 1; T = ((hip[0]-sh[0])/n, (hip[1]-sh[1])/n); N = (T[1]*-d*-1, T[0]*-d) if 0 else (-T[1]*d, T[0]*d)
        if N[0]*d > .2 and abs(T[1]) > .5: N = (-N[0],-N[1])                  # siempre hacia la espalda
        if abs(T[1]) <= .5 and N[1] > 0: N = (-N[0],-N[1])                      # volando: hacia arriba
        ox, oy = sh[0]+(hip[0]-sh[0])*.12, sh[1]+(hip[1]-sh[1])*.12; g_ = q+(0 if cerca else .32); u = (math.sin(1.05-g_), ) ; e_ = math.cos(g_*1.15)*o+(1-o)*.34
        O = (N[0]*e_-T[0]*.30*o+T[0]*(1-o)*.55, N[1]*e_-T[1]*.30*o+T[1]*(1-o)*.55); B = (T[0]*(.55+.1*o)+N[0]*.0, T[1]*(.55+.1*o)); P = lambda x, y: (ox+(O[0]*x+B[0]*y)*w, oy+(O[1]*x+B[1]*y)*w)
        A, C = TI[tipo]; sh_ = 1. if cerca else .74; c.set_line_join(1); c.set_line_cap(1); m = 5
        c.new_path(); c.move_to(*P(0,0)); c.curve_to(*P(.30,-.22),*P(.62,-.20),*P(1.,.10)); xs = [1-i/m*.94 for i in range(m+1)]; ys = [.10]+[.46+.20*math.sin(i*.9) for i in range(1,m)]+[.52]
        for i in range(m): xm = (xs[i]+xs[i+1])/2; c.curve_to(*P(xm+.05,min(ys[i],ys[i+1])+.02),*P(xm-.02,ys[i+1]-.12),*P(xs[i+1],ys[i+1]))
        c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(17*max(k,.7)); c.stroke_preserve(); g = cairo.LinearGradient(*P(.4,-.2),*P(.4,.6)); g.add_color_stop_rgb(0,*(v*sh_ for v in A)); g.add_color_stop_rgb(1,*(v*sh_ for v in C)); c.set_source(g); c.fill()
        for i in range(1,m): c.move_to(*P(.12*(1-i/m)+.02,.0)); c.curve_to(*P(xs[i]*.5,-.04),*P(xs[i]*.9,.08),*P(xs[i],ys[i]-.03)); c.set_source_rgba(.28,.16,.08,.55); c.set_line_width(6*k); c.stroke()
        if tipo == 'carton': c.set_source_rgba(.95,.93,.85,.9); c.set_line_width(20*k); c.move_to(*P(.35,.05)); c.line_to(*P(.48,.20)); c.move_to(*P(.48,.05)); c.line_to(*P(.35,.20)); c.stroke()
    return f
def pon(e, a, W, tipo='carton', aleteo=0., abre=1.): e.pinta(ala(a,W,tipo,aleteo,abre,False),a.z-.05).pinta(ala(a,W,tipo,aleteo,abre,True),a.z+.05)
def vuela(a, P):
    """P(t) -> None (camina normal) o (x, y de los pies)"""
    J0 = a.joints; mv, x00, yf0, pi0 = a.moves, a.x0, a.yf, a.pisa; a.steps = lambda: []
    def jt(t):
        q = P(t)
        if q is None: a.moves, a.x0, a.yf, a.pisa = mv, x00, yf0, pi0; return J0(t)
        a.moves, a.x0, a.yf, a.pisa = [], q[0], (lambda x: q[1]), None; return J0(t)
    a.joints = jt; d0 = a.draw; a.draw = lambda c, t: d0(c,t); return a      # en el aire no hay sombra bajo los pies
def polvo(x, t0, n=22):
    def f(c, t):
        u = t-t0; r = random.Random(int(x))
        if 0 < u < .9:
            for i in range(n): vx = (r.random()-.5)*700; q = u/.9; c.arc(x+vx*u*(1-.4*q),G-r.random()*130*q*2,(14+r.random()*30)*(1-q*.5),0,7); c.set_source_rgba(.92,.86,.76,.75*(1-q)); c.fill()
    return f
def bandera(x, txt, a=1.):
    def f(c, t):
        c.set_line_cap(1)
        for w, q in ((17,LINE),(7,(.80,.62,.40))): c.set_line_width(w); c.set_source_rgb(*q); c.move_to(x,G-2); c.line_to(x,G-190); c.stroke()
        c.new_path(); c.move_to(x,G-192); c.line_to(x+118,G-160+5*math.sin(t*5+x)); c.line_to(x,G-112); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(1,.80,.26); c.fill()
        if not MUDO: E.rotulo(c,txt,x+40,G-140,34,(.16,.10,.06))
    return f
VUE = dict(base='idle',lean=74,head=-46,hip=1.,hf=(284,-30),hb=(-60,190),ff=(-345,345),fb=(-400,285))
CAI = dict(base='idle',lean=58,head=10,hip=.9,hf=(190,-120),hb=(120,-190),ff=(-120,130),fb=(-190,40))
TUM = dict(base='fours',lean=84,hip=.32,head=20)
def video():
    D = 33.65
    v = Video('13_alas', dict(titulo='He fell 1,000 times. Watch the last one 🪽', descripcion='Every fall took him a little farther.\n\n#shorts #motivation #nevergiveup #animation #stickman', etiquetas=['motivation','never give up','failure','mindset','animated story','stickman animation'], comentario='How many times have you fallen? 👇'),
        dict(seed=111, tono=45, bpm=110, plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False)
    def gente(e, x, s=.72, pz='idle', z=1.5): return e.actor('gris_b',x,scale=s,face=-1,z=z,pose=pz), e.actor('gris_a',x+150,scale=s*.97,face=-1,z=z-.1,pose=pz)
    def salto(e, look, s, hC, x1, t0, T, W, tipo, XL=330, gir=0):
        """corre, salta desde el borde y se estrella en x1"""
        a = e.actor(look, XL-330, y=G-hC, scale=s, z=3).move(t0-.55,t0,XL-20,'run').pose(t0-.02,dict(CAI,lean=30,hf=(170,-200),hb=(-150,-160)),.12).pose(t0+T*.55,CAI,T*.4).pose(t0+T,TUM,.08)
        def P(t):
            u = (t-t0)/T
            if u < 0: return None
            if u >= 1: w = min(1,(t-t0-T)/.4); return (x1+70*s*w, G-44*math.sin(math.pi*w))
            return (XL-20+(x1-XL+20)*u, G-hC-(130+hC*.12)*4*u*(1-u)*(1-.3*u)+hC*u*u)
        vuela(a,P); pon(e,a,W,tipo,lambda t: .75*math.sin((t-t0)*24) if t0 < t < t0+T else .2,lambda t: 1 if t < t0+T else .75); e.pinta(polvo(x1+30,t0+T),5).son(t0+T,'golpe',.8).tiembla(t0+T,16,.25).son(t0,'whoosh',.5); return a
    # 1. "I know"
    e = v.escena('borde', 4.9, 'negro', **K); e.pinta(valle(.85),-9); n = e.actor('ala', 200, y=G-420, scale=.62, z=3, pose=dict(base='proud',head=-16)).pose(2.9,dict(base='proud',head=14),.3); pon(e,n,430,'carton',lambda t: .25*math.sin(t*3),lambda t: .35+.65*ramp(t,.2,.9))
    a, b = gente(e,800); a.pose(.0,dict(base='idle',head=-22),.1).pose(1.3,dict(base='point',hf=(-140,-150) if 0 else (250,-120),head=-18),.3); b.pose(0,dict(base='idle',head=-22),.1)
    e.di(1.4,2.8,"YOU'LL FALL.",a).di(3.0,4.75,'I KNOW.',n).son(.4,'whoosh',.6).cam0(300,760,1.35).cam(.8,540,920,.95,.9).cam(2.8,420,800,1.15,1.)
    # 2. caída 1
    e = v.escena('una', 5.1, 'negro', **K); e.pinta(valle(.85),-9); a, b = gente(e,900); salto(e,'ala',.62,420,470,.75,.62,430,'carton')
    a.pose(1.7,'laugh',.25).shake(1.7,5,7); b.pose(1.6,'laugh',.25).shake(1.6,5,7); e.letrero(1.55,9,'FALL 1',y=250,size=120).son(1.8,'multitud_risa',.9).cam0(480,930,.95).cam(1.2,560,1110,1.1,.6)
    n = e.actores[-1]; n.pose(3.1,dict(base='kneel',head=0),.4).pose(3.8,dict(base='idle',head=6),.4); e.di(3.6,5.0,'AGAIN.',n)
    # 3. un poco más lejos cada vez
    FL = [(470,'1')]
    for i, (n_, x1, d, s, sc) in enumerate(((2,560,.85,0,.62),(10,680,.35,.8,.64),(50,820,.12,0,.67),(100,980,.8,0,.70))):
        e = v.escena('caida%d'%i, 1.25, 'negro', entra='flash', **K); e.pinta(valle(d,420,330,s),-9)
        for x, q in FL: e.pinta(bandera(x,q),-.5)
        salto(e,'ala',sc,420,x1,.12,.62+.06*i,430+10*i,'carton'); FL.append((x1,str(n_)))
        if s: e.lluvia = 1.
        e.letrero(-1,9,'FALL %d'%n_,y=250,size=120).cam0(560,960,.90).cam(0,600,980,.95,1.25)
    # 4. mira: más lejos
    e = v.escena('lejos', 5.0, 'negro', entra='barrido', **K); e.pinta(valle(.55,420,330,.1),-9)
    for x, q in FL: e.pinta(bandera(x,q),-.5)
    n = e.actor('ala', 1080, face=-1, scale=.74, z=3, pose=dict(base='kneel',head=10)).pose(1.9,dict(base='point',hf=(270,20),head=-4),.4); pon(e,n,470,'carton',.2,.35); a = e.actor('gris_b', 700, scale=.80, z=2, pose=dict(base='open',head=6)).turn(2.4,-1).pose(2.5,dict(base='idle',head=20),.4)
    e.di(.3,1.8,'YOU FELL\n100 TIMES.',a).di(2.1,4.8,'FARTHER\nEACH TIME.',n).son(2.3,'cristal',.7).cam0(840,1060,1.15).cam(1.9,800,1050,1.0,1.0)
    # 5. crece; alas mejores, bordes más altos
    for i, (n_, d, s, x1, sc, h) in enumerate(((300,.12,0,1050,.84,640),(600,.4,.9,1250,.92,780),(999,.75,0,1500,.96,920))):
        e = v.escena('mas%d'%i, 1.6, 'negro', entra='flash', **K); e.pinta(valle(d,h,330,s),-9); salto(e,'ala_s',sc,h,x1,.12,.95+.08*i,(480,520,560)[i],'tela')
        if s: e.lluvia = 1.
        e.letrero(-1,9,'FALL %d'%n_,y=1580,size=130).cam0(520,900-h*.42,.70).cam(.1,(330+x1)/2+130,1000-h*.24,.67-.03*i,1.1)
    # 6. el borde más alto
    H = 2600; YB = G-H; e = v.escena('alto', 4.9, 'negro', entra='negro', **K); e.pinta(valle(.10,H),-9)
    n = e.actor('ala_v', 210, y=YB, scale=.96, z=3, pose=dict(base='idle',head=26)).pose(3.0,dict(base='proud',head=2),.4); n.yf = lambda x: YB; pon(e,n,560,'tela',lambda t: .1*math.sin(t*2),.4); a = e.actor('gris_b', -190, y=YB, scale=.96, z=2, pose=dict(base='open')); a.yf = lambda x: YB
    e.di(.75,2.1,"YOU'LL FALL.",a).di(2.3,4.7,'I KNOW HOW\nTO FALL.',n).son(.4,'latido',1.).son(1.4,'latido',1.).son(2.4,'latido',1.).son(3.4,'latido',1.).cam0(330,YB+300,.62).cam(.05,90,YB-170,.98,.75).cam(2.1,190,YB-405,1.2,1.)
    # 7. salta... y cae
    e = v.escena('salta', D-v.dur, 'negro', **K); T = e.dur; e.pinta(valle(lambda t: .10+.05*t,H),-9); t0 = 1.0; n = e.actor('ala_v', -330, scale=.96, z=3); n.yf = lambda x: YB; n.move(0,t0,310,'run').pose(t0-.02,dict(CAI,lean=20,hf=(170,-200),hb=(-150,-160)),.2).pose(t0+.9,dict(CAI,lean=70,head=0,hf=(-90,170),hb=(-120,150),ff=(-330,400),fb=(-390,350)),.8)
    YA = G-260
    def P7(t):
        u = t-t0
        if u < 0: return None
        q = u/(T-t0); return (310+430*u, YB-170*math.sin(math.pi*min(1,q*2.2))*(q < .4545)+(YA-YB)*max(0,(q-.22)/.78)**2)
    vuela(n,P7); pon(e,n,560,'tela',lambda t: .8*math.sin(t*20)*(t0 < t < t0+1.1),lambda t: .4+.5*ramp(t,t0,t0+.2)-.75*ramp(t,t0+1.1,t0+1.5)); e.son(t0,'whoosh',.8).son(.3,'latido',1.).son(1.5,'latido',1.1).son(2.3,'latido',1.2).son(3.0,'latido',1.2).son(T-1.5,'subida:1.4',1.)
    e.cam0(60,YB-330,.95)
    for i in range(14):
        q = t0-.3+i*.24; p = P7(min(T,q+.30)) or (310,YB); e.cam(q,p[0]+60,p[1]-330,.92,.30)
    # 8. abre las alas
    e = v.escena('abre', 5.2, 'negro', entra='flash', **K); e.pinta(valle(lambda t: .3+.6*ramp(t,0,3.),H,-900),-9); n = e.actor('ala_v', 0, scale=.96, z=3, pose=VUE).pose(1.2,dict(VUE,lean=56,head=-30),.6).pose(3.3,dict(VUE,lean=66,head=-40),.8)
    def P8(t): return (250+720*t, G-60-190*max(0,1-t/.45)**2-90*0-1500*max(0,(t-.9)/4.3)**1.9)
    vuela(n,P8); AL = lambda t: .55*math.sin(t*5.2)+.05; pon(e,n,700,'oro',AL,lambda t: .15+.85*ramp(t,0,.16)); a, b = gente(e,1500,.96); a.pose(.9,dict(base='cover',head=-10),.2).pose(2.1,dict(base='open',head=-36),.3).turn(2.0,1); b.pose(.9,dict(base='cover',head=-10),.2).pose(2.1,dict(base='idle',head=-36),.3).turn(2.1,1)
    def rast(c, t):
        r = random.Random(4)
        for i in range(70):
            tb = r.random()*2.0; u = t-tb
            if 0 < u < .9: x, y = P8(tb); c.arc(x-60-r.random()*160*u,G-10-r.random()*150*u,(10+r.random()*30)*(1-u*.7),0,7); c.set_source_rgba(1,.97,.88,.6*(1-u/.9)); c.fill()
    e.pinta(rast,5).son(0,'golpe',1.4).son(.05,'whoosh',1.).son(.1,'publico',.7).tiembla(0,36,.6); p = P8(0); e.cam0(p[0]+90,p[1]-250,.95)
    for i in range(20): q = i*.27; p = P8(q+.3); e.cam(q,p[0]+150,p[1]-230,.86-.007*i,.3)
    # 9. ¿cómo?
    e = v.escena('como', 4.6, 'negro', **K); e.pinta(valle(.95,H),-9); a = e.actor('gris_b', 120, y=YB, scale=.96, z=2, pose=dict(base='open',head=-20)); a.yf = lambda x: YB; b = e.actor('gris_a', -70, y=YB, scale=.93, z=1.9, pose=dict(base='idle',head=-20)); b.yf = lambda x: YB
    n = e.actor('ala_v', 0, scale=.96, z=3, face=1, pose=VUE); P9 = lambda t: (500+40*t, YB+420-560*ramp(t,0,1.6)-34*math.sin(t*2.6)); vuela(n,P9); pon(e,n,700,'oro',AL,1.)
    e.di(.5,1.75,'HOW?!',a,size=78).di(1.95,4.4,'I FELL\n1,000 TIMES.',n,size=66).cam0(420,YB-280,.84).cam(1.8,640,YB-400,.86,1.2)
    # 10. nubes
    e = v.escena('nubes', 4.0, 'negro', entra='barrido', **K); e.pinta(valle(.95,100,-2500),-9); n = e.actor('ala_v', 0, scale=.96, z=3, pose=dict(VUE,lean=52,head=-26)); P10 = lambda t: (900*t, -1500-620*t); vuela(n,P10); pon(e,n,700,'oro',lambda t: .6*math.sin(t*7),1.)
    def nubes(cap):
        def f(c, t):
            r = random.Random(50+cap)
            for i in range(15): nube(c,-300+i*330+r.random()*140,-1500-i*215+(r.random()-.5)*1300,.9+r.random()*.8+.4*cap,.96 if not cap else .84,mix((1,.92,.84),(1,1,1),r.random()))
        return f
    e.pinta(nubes(0),-2).pinta(nubes(1),8).son(0,'whoosh',.8).son(1.7,'whoosh',.8).son(3.,'whoosh',.8); e.cam0(150,-1500-200,.80)
    for i in range(15): q = i*.27; p = P10(q+.3); e.cam(q,p[0]+110,p[1]-200,.80,.3)
    # 11. el sol: aquí acaba
    e = v.escena('cielo', 56.4-v.dur, 'negro', entra='flash', **K); F_ = 3.4; CX, CY = 540, 620
    def cielo(c, t):
        k = ramp(t,.3,8.4); g = cairo.LinearGradient(0,-1300,0,2300)
        for s_, a, b in ((0,(.10,.16,.46),(.12,.20,.58)),(.38,(.42,.30,.62),(.56,.32,.66)),(.58,(.94,.46,.42),(1.,.48,.40)),(.76,(1.,.68,.38),(1.,.74,.36)),(1,(1.,.84,.6),(1.,.88,.6))): g.add_color_stop_rgb(s_,*mix(a,b,k))
        c.set_source(g); c.rectangle(-5000,-4000,12000,9000); c.fill(); R0 = 250+230*ramp(t,F_-.3,8.8); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(18): a = i*.349+t*.06; w = .07+.02*math.sin(i*2.); g = cairo.RadialGradient(CX,CY,R0*.8,CX,CY,2600); g.add_color_stop_rgba(0,1,.85,.5,.12+.12*k); g.add_color_stop_rgba(1,1,.7,.4,0); c.new_path(); c.move_to(CX,CY); c.line_to(CX+2600*math.cos(a-w),CY+2600*math.sin(a-w)); c.line_to(CX+2600*math.cos(a+w),CY+2600*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
        c.restore(); halo(c,CX,CY,R0*1.9,.55); g = cairo.RadialGradient(CX,CY-R0*.3,R0*.1,CX,CY,R0); g.add_color_stop_rgb(0,1,.95,.66); g.add_color_stop_rgb(1,1,.76,.30); c.arc(CX,CY,R0,0,7); c.set_source(g); c.fill()
        for j in range(4):
            r = random.Random(60+j)
            for i in range(20): nube(c,-2300+i*300+r.random()*120-t*(30+26*j),1330+j*160+r.random()*60,1.2+r.random()*.5,1,mix((1.,.60,.50),(1,.95,.88),j/3))
            c.rectangle(-5000,1420+j*160,12000,3000); c.set_source_rgb(*mix((1.,.60,.50),(1,.95,.88),j/3)); c.fill()
    n = e.actor('ala_v', 0, scale=.96, z=5, pose=dict(VUE,lean=58,head=-30)).pose(.9,VUE,.6).pose(F_-.1,dict(base='idle',lean=8,head=-24,hip=1.,hf=(150,-230),hb=(-130,-240),ff=(20,-20),fb=(-60,40)),.45)
    def P11(t): k = ramp(t,0,1.5); a, b = -500+1000*k, 1150-60*k+30*math.sin(t*2.2); q = ramp(t,F_-.5,F_+.3); return (a+(CX-a)*q, b+(1010+24*math.sin(t*2)-b)*q)
    vuela(n,P11); GA = lambda t: AL(t)*(1-ramp(t,F_-.3,F_))+(.16*math.sin((t-F_)*3.2)-.05)*ramp(t,F_-.3,F_)
    WW = lambda t: 1
    pon(e,n,720,'oro',GA,lambda t: 1.) if 0 else None
    def frente(c, t):
        """de frente al sol: las dos alas abiertas a los lados"""
        q = ramp(t,F_-.22,F_+.16); J = n.joints(t)
        if q < .02: return
        x, y = J['sh']; W = 640*q*(1+.22*ramp(t,F_,8.9)); fl = .13*math.sin((t-F_)*3.2); halo(c,x,y,W*1.1,.35*q)
        for s_ in (-1,1):
            for cap, (l, A, B) in enumerate(((1.,(1.,.70,.24),(1.,.86,.50)),(.74,(1.,.86,.50),(1.,.95,.76)),(.48,(1.,.94,.74),(1,1,.94)))):
                for i in range(9):
                    an = -1.02+i*.205+fl*(1-i*.06); L_ = W*l*(1-.045*i); c.save(); c.translate(x+s_*12,y+20); c.scale(s_,1); c.rotate(an); c.new_path(); c.move_to(0,-10); c.curve_to(L_*.4,-L_*.10,L_*.92,-L_*.10,L_,0); c.curve_to(L_*.92,L_*.09,L_*.4,L_*.09,0,10); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(10); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(0,0,L_,0); g.add_color_stop_rgb(0,*B); g.add_color_stop_rgb(1,*A); c.set_source(g); c.fill(); c.restore()
    e.pinta(ala(n,720,'oro',GA,lambda t: 1.,False),4.9) if 0 else None
    for cerca in (False,True):
        w = ala(n,720,'oro',GA,1.,cerca); e.pinta(lambda c,t,w=w: w(c,t) if t < F_+.03 else None, 5.05 if cerca else 4.95)
    e.pinta(frente,4.9).pinta(cielo,-9)
    def plumas(c, t):
        r = random.Random(3)
        for i in range(110):
            u = t-(F_+r.random()*4.4); a = r.random()*6.28; vv, z = 240+r.random()*640, 16+r.random()*22
            if u > 0: x, y = CX+math.cos(a)*vv*u+36*math.sin(u*3+i), 700+math.sin(a)*vv*u*.8+60*u*u; c.save(); c.translate(x,y); c.rotate(u*2+i); c.scale(1,.28); c.arc(0,0,z*min(1,u*4),0,7); c.restore(); c.set_source_rgb(*mix((1.,.97,.86),(1.,.80,.36),r.random())); c.fill()
            else: r.random()
    e.pinta(plumas,8).son(0,'whoosh',.8).son(F_,'golpe',1.4).son(F_+.05,'cristal',1.1).son(F_+.1,'publico',1.1).tiembla(F_,26,.5).letrero(F_+.8,20,'FALL.\nTHEN FLY.',y=1500,size=120)
    e.cam0(100,900,.85).cam(.1,520,820,.95,1.6).cam(F_-.3,540,800,.92,.5).cam(F_+.4,540,860,.72,4.8)
    return v
