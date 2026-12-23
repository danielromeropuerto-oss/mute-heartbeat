"""Le tiraron piedras. Él construyó una escalera. (acaba en el punto más alto, sin epílogo)"""
from motor import *
from extra import *
LOOKS.update(heroe=L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#dcdce4', skin='#fbfaf7', style='nada', fino=.86),
  nina_b=L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#dcdce4', skin='#fbfaf7', hair='#3a2418', style='mono', fino=.86),
  gris_a=L(shirt='#5c6272', pants='#474c59', shoe='#343842', skin='#8d93a1', hands='#8d93a1', style='nada', fino=.92),
  gris_b=L(shirt='#665f6e', pants='#474c59', shoe='#343842', skin='#8d93a1', hands='#8d93a1', style='pinchos', hair='#23252e', fino=.92))
G, PX, PY, N = 1420, 84, 62, 27; XM = 1000; X_0 = XM-N*PX; YM = G-N*PY       # escalera, muro
PAL = ('WEAK','DUMB','UGLY','LOSER','FREAK','NOBODY','USELESS','STUPID','FAILURE','SLOW','WEIRD','CRAZY','POOR','GIVE UP')
def pel(n=99, x0=X_0): return lambda x: G-min(n, max(0, math.floor((x-x0)/PX)+1))*PY
def ram(n=99, x0=X_0): return lambda x: G-min(n, max(0, (x-x0)/PX+.5))*PY
def piedra(c, x, y, txt='', i=0, r=0., w=PX+2, h=PY, luz=1.):
    """x, y = centro de la base"""
    q = tuple(v*luz*(.86+.05*((i*7)%5)) for v in (.50,.52,.58)); c.save(); c.translate(x, y-h/2); c.rotate(r); a, b = w/2, h/2; k = 9+(i*5)%6
    c.new_path(); c.move_to(-a+k,-b); c.line_to(a-k*.7,-b); c.line_to(a,-b+k); c.line_to(a,b-k*.6); c.line_to(a-k,b); c.line_to(-a+k*.6,b); c.line_to(-a,b-k); c.line_to(-a,-b+k*.8); c.close_path()
    c.set_source_rgb(*LINE); c.set_line_width(9); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*q); c.fill(); c.rectangle(-a+k,-b+1,w-2*k,7); c.set_source_rgba(1,1,1,.22*luz); c.fill(); c.rectangle(-a+4,b-11,w-8,9); c.set_source_rgba(0,0,0,.2); c.fill()
    if txt and not MUDO:
        c.select_font_face('Inter ExtraBold',0,1); s_ = min(26*w/86, 26*w/86*4.3/max(4.3,len(txt)*.93)); E.rotulo(c, txt, 0, s_*.42, s_, (.09,.09,.13))
    c.restore()
def escalera(nf, x0=X_0, luz=.9):
    def f(c, t):
        n = nf(t) if callable(nf) else nf; m = int(n)
        for i in range(m+1):
            if i == m:
                u = n-m
                if u < .02: break
            else: u = 1
            x = x0+(i+.5)*PX; y = G-i*PY
            if i:
                c.rectangle(x-PX/2-1,y,PX+2,i*PY); s_ = .20*luz; c.set_source_rgb(s_*.95,s_,s_*1.15); c.fill(); c.set_source_rgba(.02,.02,.04,.7); c.set_line_width(4)
                for j in range(i): c.move_to(x-PX/2,y+j*PY); c.line_to(x+PX/2,y+j*PY)
                c.move_to(x-PX/2,y); c.line_to(x-PX/2,G); c.stroke()
            piedra(c, x, y-(1-u)*160, PAL[i%len(PAL)], i, (1-u)*.6, luz=luz*(1.12 if u < 1 else 1))
    return f
def alto(dia=0., p=.5):
    """mundo entero: suelo, muro a la derecha y luz detrás del muro. dia y p: número o f(t)"""
    V = lambda q, t: q(t) if callable(q) else q
    def f(c, t):
        d, k = V(dia,t), V(p,t); k *= 1-.55*min(1,d*1.3); c.save(); g = cairo.LinearGradient(0,-2300,0,G)
        for s_, a, b in ((0,(.02,.03,.09),(.10,.16,.44)),(.38,(.05,.08,.19),(.36,.24,.50)),(.60,(.09,.11,.23),(.80,.34,.34)),(.80,(.12,.14,.27),(.93,.50,.25)),(1,(.19,.20,.31),(.95,.62,.34))): g.add_color_stop_rgb(s_,*mix(a,b,d))
        c.set_source(g); c.rectangle(-4000,-3200,8000,6000); c.fill(); r = random.Random(5)
        for i in range(260):
            x, y = -2900+r.random()*5600, -2300+r.random()*3000; z = 1.4+r.random()*3
            c.arc(x,y,z,0,7); c.set_source_rgba(1,1,1,(1-d)*(.25+.5*r.random())); c.fill()
        c.set_operator(cairo.OPERATOR_ADD); sx, sy = 1480, YM-60-260*d
        for R, q in ((2600,.36),(900,.46)): g = cairo.RadialGradient(sx,sy,20,sx,sy,R); g.add_color_stop_rgba(0,1,.74,.36,q*k); g.add_color_stop_rgba(.4,1,.55,.22,q*k*.36); g.add_color_stop_rgba(1,1,.4,.15,0); c.set_source(g); c.arc(sx,sy,R,0,7); c.fill()
        for i in range(14):                                                    # rayos
            a = i*.4488+t*.05; w = .07+.03*math.sin(i*2.3); g = cairo.RadialGradient(sx,sy,100,sx,sy,2300); g.add_color_stop_rgba(0,1,.8,.45,.20*k); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(sx,sy); c.line_to(sx+2300*math.cos(a-w),sy+2300*math.sin(a-w)); c.line_to(sx+2300*math.cos(a+w),sy+2300*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
        if d > .05: c.arc(sx,sy,150,0,7); c.set_source_rgba(1,.96,.8,ramp(d,.05,.5)); c.fill()
        for j in range(3):
            c.move_to(-4000,G+40)
            for x in range(-4000,1100,60): c.line_to(x, G-330+j*110+60*math.sin(x*.0031+j*2)+24*math.sin(x*.009+j))
            c.line_to(1100,G+40); c.close_path(); c.set_source_rgb(*mix((.10-.02*j,.12-.022*j,.22-.04*j),(.62-.14*j,.42-.10*j,.40-.09*j),d)); c.fill()
        g = cairo.LinearGradient(0,G-20,0,G+700); g.add_color_stop_rgb(0,*mix((.17,.18,.25),(.55,.38,.28),d)); g.add_color_stop_rgb(1,.03,.03,.05); c.set_source(g); c.rectangle(-4000,G-8,8000,2600); c.fill(); linea(c,(-4000,G-8),(4000,G-8),w=8,a=.9)
        for i in range(120): x = -2600+r.random()*3600; c.save(); c.translate(x,G+30+r.random()*420); c.scale(1,.35); c.arc(0,0,6+r.random()*22,0,7); c.restore(); c.set_source_rgba(0,0,0,.22); c.fill()
        c.rectangle(XM,YM,1000,G-YM+900); c.set_source_rgb(*mix((.10,.11,.16),(.42,.28,.24),d)); c.fill()                # muro
        for j in range(int((G-YM)/92)+8):
            for i in range(6): x = XM+i*180-(j%2)*90; y = YM+j*92; w = 180; x1 = max(XM,x); c.rectangle(x1+4,y+4,x+w-x1-8,84); q = .02*((i*3+j*7)%4); c.set_source_rgb(*mix((.15+q,.165+q,.23+q),(.60+q,.42+q,.34+q),d)); c.fill()
        c.rectangle(XM-16,YM-26,1100,34); c.set_source_rgb(*LINE); c.fill(); c.rectangle(XM-10,YM-20,1100,22); c.set_source_rgb(*mix((.34,.32,.36),(1,.80,.55),max(d,.45*k))); c.fill(); c.restore()
    return f
def bufanda(a, col='#e0322d', si=lambda t: 1):
    def f(c, t):
        if not si(t): return
        J = a.joints(t); k, d = J['k'], J['f']; x, y = J['neck']; c.set_line_cap(1); c.set_line_join(1); v = 1.6
        for w, q in ((40,LINE),(28,hexc(col))):
            c.set_line_width(w*k); c.set_source_rgb(*q); c.move_to(x+26*k*d,y+2*k); c.line_to(x-26*k*d,y+6*k); c.stroke()
            c.set_line_width((w-6)*k); c.move_to(x-22*k*d,y+6*k)
            for i in range(1,9): c.line_to(x-(22+i*21)*k*d, y+(8+i*6+(4+i*3.2)*math.sin(t*6.5-i*.75))*k)
            c.stroke()
    return f
def tiro(e, a, b, t0, txt, i=0, d=.42, cae=None, w=104, h=70, g=1., gana=True):
    """a lanza una piedra a b (actor o punto); cae: x donde queda en el suelo"""
    def dst(t): return b if isinstance(b,tuple) else (b.joints(t)['sh'][0]*.6+b.joints(t)['hip'][0]*.4, b.joints(t)['sh'][1]*.6+b.joints(t)['hip'][1]*.4)
    def f(c, t):
        if t < t0: return
        p = a.joints(t0)['hf'] if hasattr(a,'joints') else a; u = (t-t0)/d
        if u < 1: q = dst(t); piedra(c, p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u-math.sin(math.pi*u)*150+h/2, txt, i, u*6, w, h)
        elif cae is not None:
            q = dst(t0+d); v = min(1,(t-t0-d)/.34); piedra(c, q[0]+(cae-q[0])*v, q[1]+h/2+(G+14-q[1]-h/2)*v*v, txt, i, (1-v)*2+((i*37)%7-3)*.035, w, h)
    if hasattr(a,'pose') and gana: a.pose(t0-.22,dict(base='fist',lean=-14,hf=(-60,-200)),.16).pose(t0-.02,dict(base='yell',lean=26,hf=(260,30)),.1).pose(t0+.4,'idle',.3)
    e.pinta(f, 6).son(t0-.02,'whoosh',.45*g)
    if not isinstance(b,tuple) or cae is not None: e.son(t0+d,'golpe',.55*g).tiembla(t0+d,10,.2)
def video():
    D = 33.65
    v = Video('09_piedras', dict(titulo='They threw stones at him. Look what he built 🪨', descripcion='Every stone is a step.\n\n#shorts #motivation #mindset #bullying #animation #stickman', etiquetas=['motivation','bullying','mindset','never give up','animation','stickman'], comentario='What word did they throw at you? 👇'),
        dict(seed=71, tono=43, bpm=110, plan=[(0,'tension'),(10.6,'base'),(24.4,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False)
    # 1. las piedras
    e = v.escena('piedras', 5.2, 'negro', **K); e.pinta(alto(.16,.75),-9)
    n = e.actor('heroe', 330, scale=.66, z=3, pose=dict(base='point',hf=(210,-170),head=-26)); e.pinta(bufanda(n),2.9)
    g1 = e.actor('gris_b', 800, face=-1, z=2); g2 = e.actor('gris_a', 940, face=-1, scale=.95, z=1); g3 = e.actor('gris_a', -60, scale=.95, z=1)
    n.pose(1.6,'idle',.3).pose(2.72,dict(base='hit',lean=-14,head=-18),.1).pose(3.12,dict(base='cover',lean=22),.15).pose(3.75,'fall',.2).pose(4.3,'kneelcry',.4).shake(3.0,5,6).tears(4.2)
    for a, t0, w, x, i in ((g1,2.3,'WEAK',250,0),(g2,2.7,'DUMB',430,1),(g3,3.05,'UGLY',170,2),(g1,3.35,'LOSER',520,3)): tiro(e,a,n,t0,w,i,cae=x)
    g2.pose(3.8,'laugh',.3).shake(3.8,9,7)
    e.di(.2,1.5,"WHAT'S\nUP THERE?",n).di(1.55,2.5,'NOT FOR YOU.',g1).son(4.0,'multitud_risa',.9).cam0(560,900,1.0).cam(.3,600,800,.92,1.2).cam(1.9,430,960,1.2,.8).cam(3.9,330,1130,1.7,1.1)
    # 2. la primera
    e = v.escena('primera', 5.4, 'negro', entra='negro', **K); e.pinta(alto(0,.6),-9); x1 = X_0+PX*.5
    for x, w, i in ((x1-420,'DUMB',1),(x1-250,'LOSER',3),(x1+330,'UGLY',2)): e.pinta(lambda c,t,x=x,w=w,i=i: piedra(c,x,G+20,w,i,.06*(i-2),104,70),.5)
    n = e.actor('heroe', x1-190, scale=.66, z=3, pose=dict(base='kneel',hf=(150,210))).pose(.7,dict(base='fist',lean=-14,hf=(-50,-215),head=0),.35).shake(1.0,2.1,6).pose(2.4,dict(base='hold',head=30),.6).pose(3.3,dict(base='pull',hf=(170,235)),.4).pose(3.9,dict(base='idle',head=8),.3).move(4.1,4.55,x1-4).pose(4.6,dict(base='proud',head=-24),.4)
    e.pinta(bufanda(n),2.9); n.pisa = lambda x: G-PY if x > x1-52 else G; n.yf = lambda x: G-PY*ramp(x,x1-90,x1-20)
    def pri(c, t, n=n):
        J = n.joints(t); k = ramp(t,3.3,3.65); x, y = J['hf'][0]+8, J['hf'][1]+20; piedra(c, x+(x1-x)*k, y+(G-y)*k, 'WEAK', 0, (1-k)*.3*math.sin(t*3), 104-18*k, 68-6*k)
    e.pinta(pri,4).di(2.35,3.3,'WAIT...',n).di(4.65,5.38,'ONE STEP.',n).son(3.65,'golpe',.7).son(1.1,'latido',1.).son(1.8,'latido',1.).cam0(x1-190,1110,1.55).cam(2.2,x1-120,1080,1.35,1.5).cam(4.3,x1+60,960,1.05,1.)
    # 3. gracias
    e = v.escena('gracias', 4.4, 'negro', entra='barrido', **K); e.pinta(alto(.3,.7),-9).pinta(escalera(4),0)
    xh = X_0+3.5*PX; n = e.actor('heroe', xh, scale=.7, z=3, pose=dict(base='open',head=-4)); n.yf, n.pisa = pel(4), pel(4); e.pinta(bufanda(n),2.9)
    g1 = e.actor('gris_b', xh+560, face=-1, z=2); g2 = e.actor('gris_a', xh+700, face=-1, scale=.95, z=1)
    ho = dict(base='hold',lean=-4,head=4,hf=(120,110),hb=(105,115))
    n.pose(.75,ho,.12).pose(1.25,dict(base='open',head=-6),.25).pose(1.95,ho,.12).pose(2.4,dict(base='open',head=-10),.3)
    def pilla(t0, t1, w, i, dx):
        def f(c, t, n=n):
            if t0 <= t: J = n.joints(min(t,t1)); k = ramp(t,t1,t1+.25); x, y = J['hf'][0]+6, J['hf'][1]+18; piedra(c, x+(X_0+dx-x)*k, y+(G+12-y)*k*k, w, i, k*.1, 104, 70)
        e.pinta(f,4)
    for t0, w, i in ((.4,'FREAK',4),(1.6,'STUPID',7)): tiro(e,g1 if i == 4 else g2,n,t0,w,i,d=.4,g=.7)
    pilla(.8,1.25,'FREAK',4,-110); pilla(2.0,2.4,'STUPID',7,-215)
    g1.pose(2.7,dict(base='open',head=10),.3); g2.pose(2.8,'cover',.3)
    e.di(1.15,2.0,'THANK YOU.',n).di(2.45,3.4,'ANY MORE?',n).di(3.4,4.35,'...WHAT?',g1).cam0(xh+250,900,1.05).cam(2.3,xh+240,880,1.15,1.6)
    # 4. los años
    for i, (ed, n_, sc, z) in enumerate((('AGE 10',7,.74,.86),('AGE 14',12,.84,.74),('AGE 18',17,.92,.64),('AGE 25',22,.98,.56))):
        e = v.escena('anos%d'%i, 1.2, 'negro', entra='flash', **K); xh = X_0+(n_-.5)*PX; e.pinta(alto(.05+.1*(i%2),.7+.1*i),-9).pinta(escalera(lambda t,n_=n_: n_+ramp(t,.3,.75)),0)
        h = e.actor('heroe', xh-10, scale=sc, z=3, pose=dict(base='reach',lean=26,head=6,hf=(200,170),hb=(170,180))).pose(.75,dict(base='proud',head=-16),.25); h.yf, h.pisa = pel(n_), pel(n_); e.pinta(bufanda(h),2.9)
        for j in range(4): a = e.actor(('gris_a','gris_b')[j%2], xh+380+j*150, y=G, face=-1, z=1, tone=.9); tiro(e,a,(xh+PX*(.2+j*.4),G-(n_-2-j)*PY),.15+.2*j,PAL[(i*4+j)%13],j,d=.4,g=.3)
        e.letrero(-1,2,ed,y=1560,size=100).cam0(xh+150,G-n_*PY*.62-250,z).cam(0,xh+150,G-n_*PY*.62-270,z*1.07,1.2).son(.7,'golpe',.5+.12*i)
    # 5. el amigo
    e = v.escena('amigo', 4.6, 'negro', entra='negro', **K); e.pinta(alto(0,.9),-9); xh = X_0+21.5*PX; xa = X_0+15.5*PX; TC = 3.1
    h = e.actor('heroe', xh, scale=.98, z=3, pose='proud').turn(1.0,-1).pose(1.1,dict(base='idle',head=8),.3); h.yf, h.pisa = pel(22), pel(22); e.pinta(bufanda(h),2.9)
    am = e.actor('heroe', xa, scale=.98, z=2, pose=dict(base='idle',head=-14)); am.yf, am.pisa = pel(22), pel(22); e.pinta(bufanda(am,'#3b82d6'),1.9)
    tiro(e,am,h,2.65,'GIVE UP',13,d=.4,w=150,h=100); h.pose(3.05,dict(base='hit',lean=-34,head=-40,hf=(150,-90),hb=(-150,-60)),.12)
    def cae_h(x, h=h): return pel(22)(x)
    _y = {}
    def derrumbe(c, t):
        if t < TC: escalera(22)(c,t); return
        u = t-TC; r = random.Random(8)
        for i in range(22):
            for j in range(0,i+1,2):
                d0 = (21-i)*.018+r.random()*.12; w = max(0,u-d0); vx, vy = (r.random()-.5)*520, -160-r.random()*420; x = X_0+(i+.5)*PX+vx*w; y = min(G+10+r.random()*60, G-j*PY+vy*w+1500*w*w); piedra(c,x,y,PAL[(i+j)%14] if j == i or j == i-1 else '',i+j,(r.random()-.5)*7*min(w,.9),luz=.85)
    e.pinta(derrumbe,0); ya = lambda x: pel(22)(x)
    def suelta(a, base):                                                         # cae con las piedras
        J0 = a.joints
        def jt(t):
            if t > TC+.1: w = t-TC-.1; a.yf = lambda x: min(G, base+1250*w*w)
            else: a.yf = lambda x: base
            a.pisa = None if t > TC+.1 else pel(22); return J0(t)
        a.joints = jt
    suelta(h, G-22*PY); suelta(am, G-16*PY)
    e.di(.3,1.45,'GIVE UP.',am).di(1.5,2.65,'YOU TOO?',h).son(TC,'golpe',1.5).son(TC+.35,'golpe',1.2).son(TC+.7,'golpe',1.).son(TC+.2,'crujido',1.).tiembla(TC,60,1.4)
    e.cam0(xh-190,-240,.86).cam(1.3,xh-120,-280,1.1,.8).cam(3.05,xh-260,300,.62,.8)
    # 6. ¿sirve con la mía?
    e = v.escena('nina', 5.2, 'negro', entra='negro', **K); e.pinta(alto(0,.34),-9); e.lluvia = .8
    def ruina(c, t):
        r = random.Random(4)
        for i in range(46): x = -330+r.random()*760; y = G+6-max(0,(190-abs(x-40)))*r.random()*1.1; piedra(c,x,y,PAL[i%14],i,(r.random()-.5)*.8,luz=.8)
        for i in range(12): piedra(c,-420+i*96+r.random()*30,G+60+r.random()*120,PAL[(i*5)%14],i,(r.random()-.5)*.4,104,70,.72)
    e.pinta(ruina,0); h = e.actor('heroe', 330, scale=.98, z=3, pose='kneelcry').tears(0,3).pose(2.5,dict(base='kneel',head=14,hf=(80,210),hb=(60,210)),.5); e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b', 1180, scale=.58, face=-1, z=3, pose=dict(base='hold',head=16)).move(.7,2.2,700).pose(2.9,dict(base='hold',head=-22,hf=(215,60),hb=(200,66)),.4).tears(1.2)
    def suya(a, w='UGLY'):
        def f(c, t): J = a.joints(t); piedra(c,(J['hf'][0]+J['hb'][0])/2,J['hf'][1]+18,w,2,.05*math.sin(t*2),104,70,1.15)
        return f
    e.pinta(suya(n),4).di(2.95,5.1,'DOES IT WORK\nWITH MINE?',n).cam0(330,1120,1.5).cam(.8,520,1060,1.2,1.3).cam(2.8,560,1110,1.55,1.); [e.son(q,'latido',1.) for q in (.5,1.5,2.6,3.6)]
    # 7. sí
    e = v.escena('si', D-v.dur, 'negro', **K); e.pinta(alto(lambda t: .05*t,lambda t: .34+.12*t),-9); e.lluvia = .4; e.pinta(ruina,0)
    h = e.actor('heroe', 330, scale=.98, z=3, pose=dict(base='kneel',head=14,hf=(80,210),hb=(60,210))).pose(.25,dict(base='kneel',lean=16,head=12,hf=(225,120),hb=(200,130)),.45).pose(1.0,dict(base='kneel',lean=6,head=24,hf=(140,110),hb=(120,118)),.4).pose(2.1,dict(base='kneel',lean=34,head=10,hf=(225,235),hb=(205,240)),.45).pose(3.0,dict(base='proud',head=-20),.5); e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b', 700, scale=.58, face=-1, z=3, pose=dict(base='hold',head=-22,hf=(215,60),hb=(200,66))).pose(1.0,dict(base='idle',head=-18),.4).turn(3.0,1).pose(3.1,dict(base='proud',head=-24),.4)
    def pasa(c, t, h=h, n=n):
        a, b = n.joints(min(t,.8)), h.joints(t); k = ramp(t,.55,.9); x = a['hf'][0]*(1-k)+(b['hf'][0]+12)*k; y = (a['hf'][1]*(1-k)+b['hf'][1]*k)+18; q = ramp(t,2.4,2.7); piedra(c,x+(585-x)*q,y+(G+8-y)*q,'UGLY',2,0,104,70,1.15)
    e.pinta(pasa,4).di(1.3,2.3,'YES.',h,size=80).son(2.7,'golpe',.9).son(1.2,'latido',1.2).son(2.2,'latido',1.2).son(D-28.9-1.6 if 0 else 2.4,'subida:1.6',.9).cam0(560,1110,1.55).cam(.9,480,1050,1.75,.7).cam(2.2,540,1130,1.7,.6).cam(3.0,520,930,1.12,.8)
    # 8. la escalera nace bajo sus pies
    e = v.escena('sube', 5.35, 'negro', entra='flash', **K); e.pinta(alto(lambda t: .12+.05*t,lambda t: .8+.06*t),-9); V0, xa = 372, X_0-20; px = lambda t: xa+V0*t
    e.pinta(escalera(lambda t: min(24,max(0,(px(t)-X_0)/PX+2.4))),0)
    h = e.actor('heroe', xa, scale=.98, z=3).move(0,5.35,px(5.35),'run'); h.yf, h.pisa = ram(24), pel(24); e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b', xa-190, scale=.58, z=4).move(0,5.35,px(5.35)-175,'run'); n.yf, n.pisa = ram(24), pel(24)
    for a in (h,n): a.steps = lambda: []
    for i in range(3,25):
        tq = (X_0+(i-1.4)*PX-xa)/V0
        if tq > .3: e.pinta(lambda c,t,i=i,tq=tq: piedra(c, X_0+(i+.5)*PX+(1-(t-tq+.55)/.55)*(330+(i%3)*160), G-i*PY-150+(1-(t-tq+.55)/.55)*(i*PY+60)-260*math.sin(math.pi*clamp((t-tq+.55)/.55)), PAL[i%14], i, (tq-t)*7, 100, 68, 1.1) if tq-.55 < t < tq else None,5).son(tq,'pum',.6)
    for j in range(9): a = e.actor(('gris_a','gris_b')[j%2], X_0+520+j*190, face=-1, z=-1, tone=.8, pose=dict(base='yell',hf=(150,-190))); [a.pose(q+j*.13,dict(base='fist',lean=-12,hf=(-60,-200)),.15).pose(q+.2+j*.13,dict(base='yell',lean=20,hf=(230,-120)),.12) for q in (0,.9,1.8,2.7,3.6)]
    e.cam0(xa+200,1000,.95)
    for i in range(1,11): q = i*.5; e.cam(q-.5,px(q)+190,ram(24)(px(q))-330,.95-.017*i,.62)
    # 9. él es el último escalón
    e = v.escena('hueco', 4.6, 'negro', **K); e.pinta(alto(.42,.95),-9).pinta(escalera(24),0); xh = X_0+23.4*PX
    h = e.actor('heroe', xh, scale=.98, z=3, pose=dict(base='idle',head=-26)).pose(1.0,dict(base='fours',lean=70,hip=.52),.6); h.yf = lambda x: G-24*PY; e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b', xh-250, scale=.58, z=4, pose=dict(base='idle',head=-26)); y0 = G-21*PY; yl = G-24*PY-250
    def ruta(x): return y0+(yl-y0)*ramp(x,xh-190,xh-30)+(YM-20-yl)*ramp(x,xh+110,xh+330)
    n.yf = ruta; n.pisa = None; n.move(1.9,2.7,xh+40).pose(2.75,dict(base='idle',head=-10),.2).move(3.1,4.0,XM+190).pose(4.1,dict(base='cheer'),.3)
    for i in (0,1,2): e.pinta(lambda c,t,i=i: (c.set_source_rgba(1,.9,.7,.55*(.6+.4*math.sin(t*6))*(1-ramp(t,.8,1.2))), c.set_line_width(5), c.set_dash([14,10]), c.rectangle(X_0+(24+i)*PX+4,G-(25+i)*PY,PX-8,PY-6), c.stroke(), c.set_dash([])),1)
    e.di(.9,2.3,'STEP ON ME.',h).son(1.3,'latido',1.).son(2.7,'pum',.6).cam0(xh+60,-560,1.0).cam(.8,xh+90,-420,1.22,.9).cam(3.0,xh+210,-560,1.05,.9)
    # 10. su mano
    e = v.escena('mano', 4.2, 'negro', **K); e.pinta(alto(.5,lambda t: .95+.03*t),-9).pinta(escalera(24),0)
    n = e.actor('nina_b', XM+190, y=YM-20, scale=.58, z=4, pose='cheer').turn(.5,-1).move(.55,1.0,XM+70).pose(1.05,dict(base='kneel',lean=46,head=0,hf=(150,235),hb=(60,235)),.4).pose(2.7,dict(base='pull',lean=6,hf=(150,190)),.6).move(2.7,3.6,XM+260,None)
    h = e.actor('heroe', xh, scale=.98, z=3, pose=dict(base='fours',lean=70,hip=.52)).pose(.6,dict(base='idle',head=-22),.5).pose(1.5,dict(base='fist',hf=(150,-215),head=-24,lean=6),.4).move(2.6,3.7,XM+90,None).pose(2.7,dict(base='clawup',hf=(140,-150)),.35).pose(3.6,dict(base='idle',head=-6),.4); h.yf = lambda x: G-24*PY+(YM-20-G+24*PY)*ramp(x,xh+15,XM+20); e.pinta(bufanda(h),2.9)
    e.di(1.1,2.3,'YOUR TURN.',n).son(1.95,'cristal',1.).son(2.7,'golpe',.7).cam0(xh+210,-560,1.05).cam(1.0,xh+190,-560,1.45,.9).cam(2.8,XM+120,-640,1.1,1.)
    # 11. arriba: aquí acaba
    e = v.escena('cima', 56.4-v.dur, 'negro', entra='flash', **K); F_ = 3.6; e.pinta(alto(lambda t: .52+.33*ramp(t,.3,8.4),lambda t: .95+.55*ramp(t,.5,8.4)),-9).pinta(escalera(27,luz=1.35),0)
    h = e.actor('heroe', XM+130, y=YM-20, scale=.98, z=3, pose=dict(base='idle',head=-6)).pose(1.0,dict(base='give',lean=24,hf=(170,190),head=16),.4).pose(2.0,dict(base='proud',head=-14),.5).pose(F_,'cheer',.35)
    n = e.actor('nina_b', XM+330, y=YM-20, scale=.58, z=4, face=-1, pose=dict(base='idle',head=-14)).turn(2.1,1).pose(2.1,dict(base='proud',head=-18),.4).pose(F_+.12,'cheer',.3)
    e.pinta(bufanda(h,si=lambda t: t < 1.5),2.9).pinta(bufanda(n,si=lambda t: t >= 1.5),3.9)                         # le pone su bufanda
    LOOKS.update({'c%d'%i: {**LOOKS['heroe'],'shirt':hexc(q),'pants':mix((0,0,0),hexc(q),.75),'fino':.9} for i, q in enumerate(('#e9a13b','#4d9de0','#7fb069','#d96a8b','#a98be0','#f4f4f6'))})
    for i in range(15):                                                                                             # los demás sueltan la piedra y suben
        x0 = X_0+(24.6-i*1.75)*PX; q = .7+i*.2; a = e.actor(('gris_a','gris_b')[i%2], x0-260, scale=.72+.1*(i%3), z=2-i*.01, pose=dict(base='idle',head=-10)).change(q,'c%d'%(i%6)).move(-.4+.1*(i%4),F_+.2+(i%3)*.12,x0).pose(F_+.35+(i%4)*.1,('cheer','fist')[i%2],.3); a.yf, a.pisa = ram(27), pel(27); a.steps = lambda: []; e.son(q,'cristal',.18)
    am = [bufanda(e.actores[2],'#3b82d6')]; e.pinta(am[0],1.95)
    def chispas(c, t):
        r = random.Random(3); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(190):
            q = F_-.1+r.random()*4.6; u = t-q; x0, y0, vx, vy, z = -500+r.random()*2300, YM+300+r.random()*300, (r.random()-.5)*160, 420+r.random()*560, 4+r.random()*7
            if u > 0: x, y = x0+vx*u, y0-vy*u+95*u*u; b = min(1,u*4)*max(0,1-u/4.5); g = cairo.RadialGradient(x,y,0,x,y,z*4); g.add_color_stop_rgba(0,1,.95,.75,b); g.add_color_stop_rgba(.3,1,.7,.3,.5*b); g.add_color_stop_rgba(1,1,.5,.1,0); c.set_source(g); c.arc(x,y,z*4,0,7); c.fill()
        c.restore()
    e.pinta(chispas,8).son(1.5,'cristal',1.).son(F_,'golpe',1.2).son(F_+.1,'publico',1.2).tiembla(F_,22,.5)
    e.cam0(XM+200,YM-330,1.25).cam(1.9,XM+60,YM-250,.8,2.0).cam(F_+.1,XM-330,YM-60,.60,3.4)
    return v
