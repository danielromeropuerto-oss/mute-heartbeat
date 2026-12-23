"""Cada persona nace con una luz en el pecho. Ella le fue dando la suya."""
from motor import *
from motor import T
from extra import *
LOOKS.update(peque=L(shirt='#5d6f92', pants='#3a4258', hair='#2a2320'), mozo=L(shirt='#6d83ad', pants='#38415a', hair='#2a2320'), hombre=L(shirt='#dfe3ee', pants='#38415a', hair='#2a2320'),
  oscuro=L(shirt='#5a6070', pants='#3a3e4a', skin='#8d92a0', hands='#8d92a0', hair='#23252e'), oscuro2=L(shirt='#665c68', pants='#3a3e4a', skin='#8d92a0', hands='#8d92a0', hair='#23252e', style='mono'),
  nina=L(shirt='#8a6a9c', pants='#3a4258', hair='#3a2418', style='mono'))
def pecho(a, t): J = a.joints(t); return J['sh'][0]*.74+J['hip'][0]*.26+J['f']*8*J['k'], J['sh'][1]*.74+J['hip'][1]*.26
def llama(c, x, y, r, t, q=1.):
    if r < 1: return
    f = 1+.09*math.sin(t*11+x)+.06*math.sin(t*17); c.save(); c.translate(x,y); c.scale(r/30,r/30*f)
    for s_, col in ((1.3,(.9,.28,.05,.9*q)),(1.,(1,.62,.16,q)),(.6,(1,.93,.62,q))):
        w = 5*math.sin(t*7+x); c.new_path(); c.move_to(w,-46*s_); c.curve_to(10*s_,-22*s_,26*s_,-8*s_,22*s_,12*s_); c.curve_to(18*s_,30*s_,-18*s_,30*s_,-22*s_,12*s_); c.curve_to(-26*s_,-6*s_,-8*s_,-16*s_,w,-46*s_); c.close_path(); c.set_source_rgba(*col); c.fill()
    c.restore()
def halo(c, x, y, R, q):
    if q < .01 or R < 4: return
    c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x,y,2,x,y,R)
    for k, m in ((0,1),(.18,.55),(.5,.2),(1,0)): g.add_color_stop_rgba(k,1,.66,.28,q*m)
    c.set_source(g); c.arc(x,y,R,0,7); c.fill(); c.restore()
def enc(e, *P, osc=.66):
    """P: (actor, L(t)): enciende el pecho; el muñeco se ilumina según la luz que haya cerca"""
    F = [(a, f if callable(f) else (lambda t, f=f: f)) for a, f in P]
    def antes(c, t):
        o = osc(t) if callable(osc) else osc; c.rectangle(-3000,-3000,8000,8000); c.set_source_rgba(.005,.008,.03,o); c.fill(); X = [(a.joints(t)['x'], f(t)) for a, f in F]
        for a in e.actores: x = a.joints(t)['x']; a.tone = min(1.05, .30+(1-o)*.35+sum(.62*min(1.2,l)*math.exp(-((x-u)/420)**2) for u, l in X))
        S_ = 1/(1+.42*max(0,sum(l for _, l in X)-1.1))
        for a, f in F: x, y = pecho(a,t); halo(c, x, y, 330+330*f(t), .50*S_*min(1.2,f(t)))
    e.pinta(antes, -5)
    for a, f in F: e.pinta(lambda c, t, a=a, f=f: (halo(c,*pecho(a,t),190*a.scale*(.5+f(t)),.34*min(1.1,f(t))), llama(c,*pecho(a,t),34*a.scale*min(1.35,f(t)),t)), a.z+.5)
def da(e, a, b, t0, t1, r=24, z=6):
    """un trozo de luz pasa del pecho de a, por su mano, al pecho de b"""
    def f(c, t):
        if not t0 <= t <= t1+.05: return
        p, h, q = pecho(a,t), a.joints(t)['hf'], pecho(b,t); u, w = ramp(t,t0,t0+.4), ramp(t,t1-.4,t1); x = (p[0]*(1-u)+h[0]*u)*(1-w)+q[0]*w; y = (p[1]*(1-u)+(h[1]-20)*u)*(1-w)+q[1]*w
        halo(c,x,y,230,.55); llama(c,x,y,r,t)
    e.pinta(f, z).son(t0,'cristal',.45).son(t1,'cristal',.9)
def paso(*P):
    """nivel de luz por tramos: (t, valor)"""
    def f(t):
        v = P[0][1]
        for t0, x in P[1:]: v += (x-v)*ramp(t,t0,t0+.35)
        return v
    return f
def video():
    D = 33.65; TENGO = 'I HAVE PLENTY.'
    v = Video('08_luz', dict(titulo='She gave him her light until she had none 🕯️', descripcion='Someone gave you theirs. Go back and share it.\n\n#shorts #mom #motivation #family #animation #stickman', etiquetas=['mom','mother','family','motivation','emotional','animation','stickman'], comentario='Who gave you your light? 👇'),
        dict(seed=63, tono=45, bpm=110, plan=[(0,'triste'),(9.8,'base'),(28.5,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.45,D)], continua=True))
    K = dict(foco=False)
    # 1. miedo a la oscuridad
    e = v.escena('miedo', 5.6, 'cuarto', **K)
    n = e.actor('peque', 330, scale=.66, z=2, pose=dict(base='cover',hip=.62,lean=24,ff=(130,0),fb=(60,0))).shake(0,3.6,5).tears(.1,3.4).pose(3.9,dict(base='idle',head=-14),.5)
    m = e.actor('madre', 1150, face=-1, z=1).move(-.6,1.6,700).pose(1.9,dict(base='hold',hf=(60,70),hb=(-10,270),head=20),.4).pose(2.7,dict(base='pull',hip=.9,lean=36,head=4,hf=(190,190)),.6).pose(4.4,dict(base='idle',head=14),.5)
    enc(e,(m,paso((0,1.25),(2.2,1.0))),(n,paso((0,0),(3.55,.55))),osc=.74); da(e,m,n,2.1,3.7)
    e.di(.25,1.75,"IT'S SO DARK.",n).di(2.2,3.9,'TAKE SOME\nOF MINE.',m).cam0(360,1130,1.75).cam(.9,520,980,1.14,1.1).cam(3.1,430,1030,1.4,1.1)
    # 2. se la apagan
    e = v.escena('apagan', 4.2, 'patio', entra='barrido', **K)
    n = e.actor('peque', 470, scale=.72, z=2, pose='proud').pose(1.9,dict(base='hit',lean=-10,head=-10),.2).pose(2.5,'sad',.5).tears(2.9)
    b1 = e.actor('oscuro', 830, face=-1, z=1).pose(.7,'point',.25).pose(1.5,dict(base='yell',lean=30,head=10,hf=(60,240)),.2).pose(2.5,'laugh',.3).shake(2.5,9,7); b2 = e.actor('oscuro2', 90, z=1, scale=.95).pose(2.3,'laugh',.3).shake(2.3,9,7); b3 = e.actor('oscuro', 1010, face=-1, z=0, scale=.93).pose(2.4,'laugh',.3).shake(2.4,9,7)
    enc(e,(n,lambda t: .8*(1-ramp(t,1.75,2.05))+(.12*math.sin(t*40) if 1.6<t<1.9 else 0)),osc=.55)
    def soplo(c, t):
        if 1.55 < t < 2.15:
            c.set_line_cap(1); x0, y0 = b1.joints(t)['head']; x1, y1 = pecho(n,t)
            for i in range(7): u = ((t-1.55)*3+i*.14)%1; w = (i-3)*13; x = x0-70+(x1-x0+70)*u; y = y0+30+(y1-y0-30)*u+w; c.move_to(x,y); c.line_to(x-60,y+14); c.set_source_rgba(.85,.92,1,.5*(1-u)); c.set_line_width(7); c.stroke()
        if t > 1.9: humo(c,*pecho(n,t),t,.5,2,.4*max(0,1-(t-1.9)/2))
    e.pinta(soplo,7).di(.45,1.6,'TURN IT OFF.',b1).son(1.55,'whoosh',1.).son(2.3,'multitud_risa',.9).son(3.1,'gota').cam0(540,980,1.08).cam(1.3,520,960,1.22,.6).cam(2.6,470,1060,1.6,1.3)
    # 3. otra vez
    e = v.escena('otra', 5.4, 'hogar', entra='negro', **K)
    n = e.actor('peque', 60, scale=.72, z=2, pose='sad').move(0,.9,360).pose(3.1,dict(base='idle',head=-14),.4); m = e.actor('madre', 730, face=-1, z=1).pose(.9,dict(base='kneel',head=6,hf=(60,70),hb=(100,190)),.5).pose(2.0,dict(base='kneel',head=0,lean=20,hf=(230,60)),.5).pose(3.6,dict(base='kneel',head=-4,hf=(120,190)),.4)
    enc(e,(m,paso((0,1.0),(1.5,.75))),(n,paso((0,0),(2.65,.75))),osc=.72); da(e,m,n,1.4,2.8)
    e.di(2.9,4.1,'AND YOU, MOM?',n).di(4.1,5.35,TENGO,m).cam0(500,980,1.15).cam(1.2,540,1080,1.5,1.2).cam(3.9,590,1060,1.6,.8)
    # 4. los años
    for i, (ed, sc, lk, ma, l0, l1, h1) in enumerate((('AGE 10',.78,'peque','madre',.72,.56,.8),('AGE 14',.9,'mozo','madre2',.52,.36,.95),('AGE 18',1.,'hombre','madre3',.32,.16,1.2))):
        e = v.escena('edad%d'%i, 1.5, 'hogar', entra='flash', **K); n = e.actor(lk, 330, scale=sc, z=2); m = e.actor(ma, 760, face=-1, z=1, pose=dict(base='give',hf=(230,60-30*i),lean=14+4*i,head=8+5*i))
        enc(e,(m,paso((0,l0),(.2,l1))),(n,paso((0,h1-.2),(.75,h1))),osc=.70-.03*i); da(e,m,n,.02,.85)
        e.letrero(-1,2,ed,y=1500,size=92).di(.25,1.45,TENGO,m,size=54-3*i).cam0(540,940,1.1+.04*i).cam(0,540,940,1.17+.04*i,1.5).son(0,'golpe',.5+.15*i)
    # 5. se va
    e = v.escena('marcha', 4.2, 'calle', entra='barrido', **K)
    m = e.actor('madre3', 270, z=1, pose=dict(base='wave',lean=8,head=6)).pose(.5,dict(base='wave',lean=8,hf=(190,-160)),.25).pose(.9,dict(base='wave',lean=8),.25).pose(1.3,dict(base='wave',lean=8,hf=(190,-160)),.25).pose(2.4,'sad',.8)
    h = e.actor('hombre', 560, z=2, pose=dict(base='idle',hb=(-10,284))).turn(.05,-1).turn(1.6,1).move(1.7,4.2,1330)
    def maleta(c, t, h=h): x, y = h.joints(t)['hb']; caja(c,x-52,y+8,104,78,'#7a4a30',7,8); c.rectangle(x-52,y+40,104,8); c.set_source_rgba(1,.9,.7,.4); c.fill()
    enc(e,(m,lambda t: .15+.03*math.sin(t*9)),(h,1.2),osc=.62); e.pinta(maleta,1.8).di(.25,1.7,'GO SHINE.',m).cam0(480,960,1.1).cam(1.7,640,950,1.1,1.).cam(2.8,300,1000,1.75,1.2).son(3.2,'latido',.9)
    # 6. la pregunta
    e = v.escena('pregunta', 4.6, 'oficina', entra='barrido', **K)
    for x, q in ((60,'oscuro'),(930,'oscuro2'),(1060,'oscuro')): e.actor(q, x, face=1 if x < 500 else -1, z=0, scale=.95, pose='idle').pose(.2,'cheer' if x != 930 else 'fist',.3).pose(2.0,'idle',.3)
    h = e.actor('hombre', 420, z=2, pose='proud').pose(.2,'open',.3).pose(1.9,dict(base='idle',head=26),.4).pose(3.3,dict(base='sad',hf=(60,70),head=34),.5); k = e.actor('nina', 730, scale=.62, face=-1, z=3, pose=dict(base='idle',head=-22)).pose(1.5,dict(base='point',hf=(230,-90),head=-24),.3)
    enc(e,(h,lambda t: 1.3-.25*ramp(t,3.2,3.6)),osc=.55); e.di(1.6,3.6,'WHO GAVE YOU\nYOUR LIGHT?',k).cam0(520,940,1.05).cam(1.5,570,1010,1.35,.9).cam(3.1,430,900,1.9,1.2).son(0,'publico',.35).son(3.3,'latido',1.2).son(4.1,'latido',1.2)
    # 7. corre a casa
    e = v.escena('corre', 1.75, 'calle', entra='negro', scroll=lambda t: 1150*t, **K); e.lluvia = 1.; h = e.actor('hombre', 480, z=2).run(-1,99,1150); enc(e,(h,1.),osc=.6); e.cam0(540,950,1.15).cam(0,540,930,1.3,1.7)
    dd = D-v.dur; e = v.escena('tarde', dd, 'hogar', entra='negro', **K)
    e.pinta(lambda c,t: silla(c,770,1420,-1),0); m = e.actor('madre3', 765, face=-1, z=1, pose=dict(base='sitsad',head=34,lean=3,hf=(120,150),hb=(100,152))); h = e.actor('hombre', -260, z=2).move(.1,.9,250,'run').pose(1.0,dict(base='idle',head=4),.3).pose(2.0,'kneel',.4).move(1.9,2.4,315,None).pose(2.75,dict(base='kneel',head=10,hf=(50,60)),.3)
    ap = lambda t: .13*(1-ramp(t,1.55,1.85))*(.7+.3*math.sin(t*23)); enc(e,(m,ap),(h,lambda t: .95*ramp(t,0,.4)),osc=.82); e.pinta(lambda c,t,m=m: humo(c,*pecho(m,t),t,.5,2,.4*max(0,1-(t-1.7)/1.6)) if t > 1.7 else None,7)
    e.di(1.0,1.9,'MOM?',h,size=76).son(0,'puerta',.7).son(1.7,'whoosh',.3).son(2.2,'latido',1.2).cam0(480,960,1.15).cam(1.1,690,1010,1.7,.6).cam(2.1,560,1060,1.45,.6); prev = h
    # 8. se la devuelve (golpe)
    e = v.escena('devuelve', 5.2, 'hogar', entra='flash', **K); e.pinta(lambda c,t: silla(c,770,1420,-1),0)
    m = e.actor('madre3', 765, face=-1, z=1, pose=dict(base='sitsad',head=34,lean=3,hf=(120,150),hb=(100,152))).pose(1.3,dict(base='sit',head=-10,lean=-4,hf=(110,170)),.6).pose(3.0,dict(base='sit',head=4,hf=(200,60)),.6)
    h = e.actor('hombre', 315, z=2, pose=dict(base='kneel',head=10,hf=(50,60))).pose(.15,dict(base='kneel',lean=24,head=-4,hf=(225,20)),.4).pose(3.0,dict(base='kneel',head=-10,hf=(215,40)),.5).tears(1.6)
    enc(e,(m,paso((0,0),(1.0,.7),(1.5,1.0))),(h,paso((0,1.2),(.3,.5),(1.6,1.05))),osc=lambda t: .82-.42*ramp(t,1.05,2.0)); da(e,h,m,.05,1.15,40)
    def onda(c, t, m=m):
        for i in range(3):
            u = (t-1.1-i*.22)/1.3
            if 0 < u < 1: c.arc(*pecho(m,t),60+1200*u,0,7); c.set_source_rgba(1,.8,.45,.5*(1-u)); c.set_line_width(26*(1-u)+3); c.stroke()
    e.pinta(onda,7).di(.2,1.7,'TAKE ALL\nOF MINE.',h).di(3.0,4.9,"YOU'LL HAVE\nNONE LEFT.",m).son(0,'golpe',1.2).son(1.12,'golpe',1.2).tiembla(1.12,26,.6).cam0(560,1060,1.5).cam(1.1,560,980,1.08,.7).cam(2.8,590,1010,1.35,1.2)
    # 9. la frase vuelve
    e = v.escena('abrazo', 5.8, 'hogar', **K); e.pinta(lambda c,t: silla(c,770,1420,-1),0)
    m = e.actor('madre3', 765, face=-1, z=1, pose=dict(base='sit',head=4,hf=(200,60))).pose(2.0,'sitcry',.5).tears(2.0).pose(3.1,'sithug',.5)
    h = e.actor('hombre', 315, z=2, pose=dict(base='kneel',head=-10,hf=(215,40))).tears(0,2.9).move(2.8,3.2,440,None).pose(2.9,dict(base='kneelhug',lean=14,hip=.56,ff=(70,0)),.5)
    enc(e,(m,lambda t: 1.0+.1*ramp(t,3.2,4)),(h,1.05),osc=lambda t: .4-.12*ramp(t,3.,4.5)); e.di(.3,2.3,TENGO,h).son(.3,'latido',1.).son(3.2,'golpe',.6).cam0(590,1010,1.35).cam(.2,470,1010,1.6,.8).cam(2.7,600,1010,1.6,.9).cam(4.0,560,940,1.02,1.8)
    # 10. la luz se reparte: el vídeo acaba aquí, en lo más alto
    e = v.escena('reparten', v_fin(v), 'calle', entra='barrido', **K); P_ = []; F_ = 7.0
    m = e.actor('madre3', -60, z=3).move(-.4,5.6,455).pose(6.2,dict(base='idle',head=-10),.5).pose(F_+.9,dict(base='cheer',head=-20),.5); h = e.actor('hombre', 90, z=2).move(-.4,5.6,655).turn(5.9,-1).pose(6.0,dict(base='idle',head=6),.4).turn(F_+.3,1).pose(F_+.5,dict(base='cheer',head=-20),.4)
    for i, x in enumerate((-330,-190,40,180,330,480,700,860,990,1120,1260,1400)):
        q = max(.3,(x+330)/250); a = e.actor(('oscuro','oscuro2')[i%2], x, y=1385, scale=.84, face=-1 if x > 540 else 1, z=0, pose=dict(base='sad',head=26)).pose(q,dict(base='idle',head=-8),.25).pose(F_+.4+(i%4)*.15,('cheer','fist')[i%2],.3); P_.append((a,paso((0,0),(q,.5),(F_,.8)))); e.son(q,'cristal',.3)
    for i in range(13):
        x = -250+i*130; q = 4.6+abs(x-540)/420; a = e.actor(('oscuro2','oscuro')[i%2], x, y=1335, scale=.70, face=-1 if x > 540 else 1, z=-1, pose=dict(base='sad',head=26)).pose(q,dict(base='idle',head=-10),.25).pose(F_+.7+(i%5)*.12,('fist','cheer')[i%2],.3); P_.append((a,paso((0,0),(q,.4),(F_,.6))))
    enc(e,(m,paso((0,1.2),(F_,1.5))),(h,paso((0,1.25),(F_,1.5))),*P_,osc=lambda t: .66-.30*ramp(t,.3,5.5)-.26*ramp(t,F_,F_+1.6))
    def ciudad(c, t):                                                          # amanece de luz: resplandor y ventanas
        k = ramp(t,F_,F_+2.2)
        if k <= 0: return
        c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(0,1360,0,200); g.add_color_stop_rgba(0,1,.55,.2,.30*k); g.add_color_stop_rgba(.5,.9,.4,.2,.14*k); g.add_color_stop_rgba(1,.3,.15,.3,0); c.set_source(g); c.rectangle(-600,-200,2400,1560); c.fill()
        r = random.Random(9)
        for i in range(120):
            x, y, q = -200+r.random()*1500, 560+r.random()*640, F_+r.random()*2.4; w = ramp(t,q,q+.25)
            if w: c.rectangle(x,y,18,26); c.set_source_rgba(1,.72,.34,.55*w); c.fill()
        c.restore()
    def brasas(c, t):                                                          # la luz sube y se vuelve estrellas
        r = random.Random(21); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(150):
            q = F_-.2+r.random()*3.2; x0, y1, vel, f, z = -150+r.random()*1380, -40+r.random()*760, 260+r.random()*300, r.random()*6, 4+r.random()*7; u = t-q
            if u < 0: continue
            y = max(y1, 1080-vel*u); x = x0+34*math.sin(u*1.6+f); b = min(1,u*3)*(.7+.3*math.sin(t*5+f)); g = cairo.RadialGradient(x,y,0,x,y,z*4.5); g.add_color_stop_rgba(0,1,.86,.55,.9*b); g.add_color_stop_rgba(.25,1,.6,.22,.5*b); g.add_color_stop_rgba(1,1,.45,.1,0); c.set_source(g); c.arc(x,y,z*4.5,0,7); c.fill()
        c.restore()
    e.pinta(ciudad,-4).pinta(brasas,8).son(F_,'golpe',.9).son(F_+.1,'publico',1.1).son(F_+4.2,'publico',.8).tiembla(F_,14,.4)
    e.cam0(200,1000,1.3).cam(.4,555,930,1.05,4.6).cam(5.6,555,960,1.38,1.2).cam(F_,555,885,1.01,2.6)
    return v
def v_fin(v): return 56.4-v.dur
