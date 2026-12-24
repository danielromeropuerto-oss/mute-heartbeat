"""Creía que subía solo. Detrás empujaban todos los que él había sido. (acaba en la cima)"""
from motor import *
from extra import *
from piedras import bufanda, G
from globo import cima, mar, puffs
M_ = .30; XT = 99999
LOOKS['yo'] = {**LOOKS['heroe'],'shirt':hexc('#ffd57a'),'pants':hexc('#ffd57a'),'shoe':hexc('#e8b04e'),'skin':hexc('#ffe9b8'),'hands':hexc('#ffe9b8')}
def loma(xt=None):
    return lambda x: G-M_*(min(x,xt) if xt is not None else x)+M_*400
def tierra(c, f, d, xt=None):
    a, b = -4200, 6500; c.new_path(); c.move_to(a,f(a)); xt is not None and c.line_to(xt,f(xt)); c.line_to(b,f(b)); c.line_to(b,7000); c.line_to(a,7000); c.close_path(); g = cairo.LinearGradient(0,-700,0,2600); g.add_color_stop_rgb(0,*mix((.40,.46,.62),(1,.86,.76),d)); g.add_color_stop_rgb(.55,*mix((.22,.26,.40),(.86,.56,.56),d)); g.add_color_stop_rgb(1,*mix((.07,.08,.15),(.42,.26,.40),d)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
    r = random.Random(4)
    for i in range(150): x = a+r.random()*(b-a); y = f(x)+40+r.random()*700; c.new_path(); c.move_to(x,y); c.line_to(x+40+r.random()*110,y-M_*(40+r.random()*80)); c.set_source_rgba(1,1,1,.07+.07*d); c.set_line_width(5); c.stroke()
def cielo(d, tor, xt=None, meta=True):
    V = lambda q, t: q(t) if callable(q) else q
    def f(c, t):
        D_, W_ = V(d,t), V(tor,t); g = cairo.LinearGradient(0,-2000,0,G+300)
        for s_, a, b in ((0,(.02,.03,.08),(.12,.22,.55)),(.55,(.07,.09,.20),(.62,.42,.60)),(1,(.20,.23,.36),(1,.66,.44))): g.add_color_stop_rgb(s_,*mix(a,b,D_))
        c.set_source(g); c.rectangle(-6000,-7000,14000,12000); c.fill(); r = random.Random(8)
        for j in range(3):
            c.new_path(); c.move_to(-5000,5000); [c.line_to(x,G-1000+j*330-.16*x+190*math.sin(x*.0021+j*2.1)+70*math.sin(x*.0061+j)) for x in range(-5000,7001,80)]; c.line_to(7000,5000); c.close_path(); c.set_source_rgb(*mix((.10-.015*j,.125-.02*j,.24-.035*j),(.70-.14*j,.46-.10*j,.56-.11*j),D_)); c.fill()
        if W_ > .02: puffs(c,-560,3,tuple(v*(1-.25*W_) for v in (.13,.15,.25)),230,True,30*W_,t); puffs(c,-760,7,(.08,.095,.17),250,True,-24,t)
        tierra(c,loma(xt),D_,xt)
    return f
def nieve(k, n=230):
    V = lambda q, t: q(t) if callable(q) else q
    def f(c, t):
        K = V(k,t)
        if K < .02: return
        c.save(); c.identity_matrix(); r = random.Random(6); c.set_line_cap(1); w, h = c.get_target().get_width(), c.get_target().get_height(); z = w/1080
        for i in range(int(n*K)): v = .6+r.random(); x = (r.random()*1500-t*900*v*(.35+K))%1500-200; y = (r.random()*2100+t*430*v)%2100-90; L_ = 10+34*K*v; c.move_to(x*z,y*z); c.line_to((x+L_)*z,(y-L_*.42)*z); c.set_line_width((3+3.4*r.random())*z); c.set_source_rgba(.92,.95,1,.25+.4*r.random()); c.stroke()
        c.restore()
    return f
def luz(c, x, y, R, a=1.):
    c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x,y,2,x,y,R); g.add_color_stop_rgba(0,1,.88,.55,.85*a); g.add_color_stop_rgba(.25,1,.65,.28,.34*a); g.add_color_stop_rgba(1,1,.45,.12,0); c.set_source(g); c.new_path(); c.arc(x,y,R,0,7); c.fill(); c.restore()
def carro(c, x, f, k=1., t=0, a=1., rod=0., bola=True, txt='MY DREAM', cuna=0.):
    """x = centro; f = suelo; a = fuerza de la luz"""
    y = f(x); an = math.atan2(f(x+90*k)-f(x-90*k),180*k); c.save(); c.translate(x,y); c.rotate(an); c.scale(k,k)
    if bola: luz(c,0,-215,520*(.9+.1*math.sin(t*3)),a); c.new_path(); c.arc(0,-205,62,0,7); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*mix((.72,.60,.42),(1,.93,.66),min(1,a))); c.fill(); c.new_path(); c.arc(-18,-224,17,0,7); c.set_source_rgba(1,1,1,.75); c.fill()
    E.caja(c,-160,-178,320,122,'#8a5a34',16,10)
    for j in (1,2): c.move_to(-152,-178+j*41); c.line_to(152,-178+j*41); c.set_source_rgba(0,0,0,.28); c.set_line_width(5); c.stroke()
    E.caja(c,-172,-190,344,30,'#b07a48',12,9)
    if txt and not MUDO: c.save(); c.rotate(-an*.0); E.rotulo(c,txt,0,-94,46,(1,.95,.84)); c.restore()
    for q in (-92,92):
        c.save(); c.translate(q,-46); c.rotate(rod/46/k); c.new_path(); c.arc(0,0,46,0,7); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(.36,.24,.17); c.fill(); c.set_line_width(8); c.set_source_rgb(.74,.52,.32); [(c.move_to(-38*math.cos(b),-38*math.sin(b)),c.line_to(38*math.cos(b),38*math.sin(b)),c.stroke()) for b in (0,1.05,2.1)]; c.restore()
    c.restore()
def cuerda(c, p, q, fl=0.):
    for w, col in ((15,LINE),(7,(.90,.74,.48))): c.new_path(); c.move_to(*p); c.curve_to(p[0]+(q[0]-p[0])*.33,p[1]+(q[1]-p[1])*.33+fl,p[0]+(q[0]-p[0])*.66,p[1]+(q[1]-p[1])*.66+fl,*q); c.set_line_cap(1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
TIRA = dict(base='pull',lean=30,head=-10,hf=(70,60),hb=(40,80))
def enlaza(e, h, f, k, dist, z=0, a=1., soltar=1e9, xc=None):
    """carro atado al que tira"""
    X = xc or (lambda t: h.joints(t)['hip'][0]-dist)
    def dib(c, t):
        x = X(t); A = a(t) if callable(a) else a; carro(c,x,f,k,t,A,x)
        if t < soltar: J = h.joints(t); xe = x+172*k; pe = (xe,f(xe)-120*k); cuerda(c,pe,J['sh'],10); cuerda(c,J['sh'],J['hf'],0)
    e.pinta(dib,z); return X
def pon(a, f): a.yf = f; a.pisa = f; return a
def empujon(lean=30): return dict(base='reach',lean=lean,head=-6,hf=(170,20),hb=(150,40))
def halo(e, a, k=1., z=1.9): e.pinta(lambda c,t: (lambda J: luz(c,J['sh'][0],J['sh'][1]+60,230*k,.34))(a.joints(t)),z)
def video():
    D = 33.65; K = dict(foco=False); f = loma()
    v = Video('23_promesa',dict(titulo='He thought he was alone. Look behind him 🥹',descripcion="Every version of you that didn't quit is still pushing.\n\n#shorts #motivation #nevergiveup #animation #stickman",etiquetas=['motivation','never give up','inner child','dream','emotional animation','stickman','inspirational story'],comentario='What would your 8-year-old self say to you today? 👇'),
        dict(seed=231,tono=43,bpm=110,plan=[(0,'tension'),(10.6,'base'),(24.4,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True))
    nada = lambda *a: None
    def yo(e, x, sc=.95, look='heroe', z=3, col=None, **k): a = pon(e.actor(look,x,scale=sc,z=z,**k),f); e.pinta(bufanda(a,col) if col else bufanda(a),z-.1); return a
    # 1. gancho: ya se le escapa
    e = v.escena('tormenta',5.2,'negro',**K); e.pinta(cielo(.06,1),-9).pinta(nieve(1.),8)
    h = yo(e,640,pose=TIRA).move(0,.9,560,None).move(1.5,5.2,900,None).shake(0,1.1,7); enlaza(e,h,f,1.,380,a=.9)
    g1 = pon(e.actor('gris_b',1180,face=-1,z=4,scale=.98),f).move(0,2.6,930,None).pose(.5,dict(base='open',head=8),.3)
    g1.pose(3.0,dict(base='point',hf=(-60,40)),.3) if 0 else None; g1.move(3.4,5.2,150,None)
    e.di(.15,1.55,'TURN BACK!',g1).di(1.7,3.2,'NOBODY MAKES\nIT ALONE.',g1).di(3.6,5.1,'I PROMISED.',h).son(.1,'golpe',.8).son(.15,'crujido',.9).tiembla(.1,16,.5).cam0(620,900,.86).cam(1.4,720,830,.98,1.6).cam(3.5,760,860,1.05,1.4)
    # 2. la promesa
    e = v.escena('promesa',5.4,'negro',entra='flash',**K); e.pinta(cielo(.80,0),-9)
    n = yo(e,560,.55,pose=dict(base='idle',head=-26)); e.pinta(lambda c,t: carro(c,300,f,.62,t,.7,0),0); n.pose(1.9,dict(base='point',hf=(150,-200),head=-30),.35).pose(3.4,dict(base='fist',head=-24),.3)
    e.letrero(.1,1.6,'AGE 8',y=1560,size=100).di(1.7,3.3,"I'LL TAKE YOU\nTO THE TOP.",n).di(3.5,5.3,'I PROMISE.',n).son(.05,'cristal',.7).son(3.5,'latido',1.).cam0(620,900,.72).cam(1.0,500,1130,1.35,1.8)
    # 3. los años
    for i, (ed, sc, kc, d, w, x) in enumerate((('AGE 8',.55,.62,.72,0,300),('AGE 15',.72,.76,.48,.25,700),('AGE 22',.86,.88,.26,.6,1100),('AGE 30',.95,1.,.10,.9,1500))):
        e = v.escena('anos%d'%i,1.2,'negro',entra='flash',**K); e.pinta(cielo(d,w),-9).pinta(nieve(w),8); h = yo(e,x,sc,pose=TIRA).move(-.2,1.3,x+190+20*i,None); enlaza(e,h,f,kc,120+270*kc,a=.8); e.letrero(-1,2,ed,y=1560,size=100).son(.1,'paso',.6).son(.5,'paso',.6).son(.9,'paso',.6).cam0(x-40,f(x)-260*sc,1.25-.32*sc).cam(0,x+130,f(x)-330*sc,1.25-.32*sc,1.2)
    # 4. los demás se bajan
    e = v.escena('bajan',4.5,'negro',entra='negro',**K); e.pinta(cielo(.08,.8),-9).pinta(nieve(.7),8); h = yo(e,760,pose=TIRA).move(0,1.0,800,None).pose(1.1,dict(base='idle',head=6),.3).turn(1.2,-1); enlaza(e,h,f,1.,380,a=.8)
    a = pon(e.actor('gris_a',1010,face=-1,z=4),f); b = pon(e.actor('gris_b',1160,face=-1,z=3.8,scale=.96),f); a.move(1.9,4.5,-150,None); b.move(2.1,4.5,40,None)
    h.turn(2.9,1).pose(3.0,dict(base='idle',head=20),.4); e.di(.4,1.75,"WE'RE DONE.",a).di(2.3,3.6,'WAIT...',h).cam0(860,760,.82).cam(1.6,760,800,.95,2.4).son(2.0,'paso',.5).son(2.4,'paso',.5).son(2.8,'paso',.5)
    # 5. solo
    e = v.escena('solo',24.8-v.dur,'negro',entra='negro',**K); T = 24.8-v.dur if 0 else e.dur; e.pinta(cielo(0,1),-9).pinta(nieve(1.),8); h = yo(e,500,pose=TIRA).move(0,2.4,760,None).pose(2.5,dict(base='kneel',lean=24,head=24,hf=(110,150)),.4).pose(3.5,TIRA,.4).move(3.7,T+.6,860,None).shake(3.6,T,5); enlaza(e,h,f,1.,380,a=lambda t: .8-.35*ramp(t,1,T))
    e.di(2.7,4.0,"I'M ALONE.",h).son(2.5,'pum',.7).cam0(560,900,1.0).cam(.3,700,760,.72,3.4); [e.son(q,'paso',.5) for q in (.3,.8,1.3,1.8,3.9,4.4)]
    # 6. se le escapa
    T6 = 4.7; e = v.escena('escapa',T6,'negro',**K); e.pinta(cielo(0,1),-9).pinta(nieve(1.),8); h = yo(e,860,pose=TIRA); XC = lambda t: 480 if t < .55 else 480-150*(t-.55)-330*(t-.55)**2
    h.shake(0,.6,9).pose(.5,dict(base='fall',lean=-20),.18).pose(1.15,dict(base='kneel',lean=20,head=-14,hf=(-230,30),hb=(-200,60)),.35).turn(1.0,-1).pose(1.35,dict(base='kneel',lean=22,head=-14,hf=(250,10)),.3).pose(3.0,'kneelcry',.5).tears(3.1)
    def rota(c, t):
        x = XC(t); carro(c,x,f,1.,t,.45,x); xe = x+172; J = h.joints(t); p = (xe,f(xe)-120)
        if t < .55: cuerda(c,p,J['sh'],10); cuerda(c,J['sh'],J['hf'])
        else: cuerda(c,p,(xe+170,f(xe+170)-14),50)
    e.pinta(rota,0).di(1.3,2.5,'NO!!',h,size=84).di(3.3,4.6,"I'M SORRY,\nKID.",h).son(.5,'crujido',1.2).son(.55,'golpe',1.).son(.8,'whoosh',.9).tiembla(.5,30,.4).cam0(700,860,.95).cam(.6,560,960,.62,1.2).cam(2.7,820,1000,1.35,1.2)
    # 7. ...se ha parado
    T7 = D-v.dur; XP = -640; e = v.escena('para',T7,'negro',entra='negro',**K); e.pinta(cielo(0,.8),-9).pinta(nieve(lambda t: 1-.75*ramp(t,.4,1.6)),8); h = yo(e,-60,pose='kneelcry').turn(0,-1).pose(1.4,dict(base='kneel',head=-10,lean=4),.3)
    XQ = lambda t: XP-190*(1-ease(clamp(t/.8))) if 0 else XP+230*(1-ease(clamp(t/.8))); e.pinta(lambda c,t: (carro(c,XQ(t),f,1.,t,.45+.25*ramp(t,2.4,T7),XQ(t)),cuerda(c,(XQ(t)+172,f(XQ(t)+172)-120),(XQ(t)+340,f(XQ(t)+340)-14),50)),0)
    som = {**LOOKS['heroe'],**{q: (.05,.06,.12) for q in ('shirt','pants','shoe','skin','hands')}}; LOOKS['sombra'] = som
    for x, sc in ((-215,.55),(-365,.72),(-540,.86)): pon(e.actor('sombra',XP+x-20,scale=sc,z=1,pose=empujon()),f)
    e.di(1.5,2.5,'IT STOPPED?',h).di(3.0,T7+.1,"WE'VE GOT IT.",(XP-300,f(XP-300)-420) if 0 else e.actores[-3]).son(.75,'golpe',.9).cam0(-20,1280,1.15).cam(.9,-60,1300,1.25,.9).cam(2.2,XP-110,f(XP)-200,.92,1.2); [e.son(q,'latido',1.1) for q in (1.1,2.0,2.9,3.6)]
    # 8. el golpe: son todos los que fue
    e = v.escena('todos',5.2,'negro',entra='flash',**K); e.pinta(cielo(lambda t: .12+.05*t,.5),-9).pinta(nieve(.25),8); VX = 215; MV = 2.6
    h = yo(e,XP+420,pose=dict(base='kneel',head=-10)).turn(0,-1).pose(.9,dict(base='open',head=-4),.4).turn(MV-.45,1).pose(MV-.4,TIRA,.35).move(MV,5.2,XP+420+VX*2.6,None); XR = lambda t, h=h: h.joints(t)['hip'][0]-420
    e.pinta(lambda c,t,h=h,XR=XR: (carro(c,XR(t),f,1.,t,1.1,XR(t)),(lambda J: (cuerda(c,(XR(t)+172,f(XR(t)+172)-120),J['sh'],10),cuerda(c,J['sh'],J['hf'])))(h.joints(t)) if t > MV-.2 else None),2)
    S3 = [(-235,.55),(-385,.72),(-560,.86)]; ys = []
    for x, sc in S3: a = yo(e,XP+x,sc,'yo',z=3.2,pose=empujon()).move(MV,5.2,XP+x+VX*2.6,None); halo(e,a,sc+.2,1.5); ys.append(a)
    e.di(.3,1.35,'WHO ARE YOU?',h).di(1.4,2.75,"WE'RE YOU.",ys[0]).di(3.1,5.1,'WE NEVER LEFT.',ys[2]).son(0,'golpe',1.3).son(.05,'cristal',1.).cam0(XP-90,f(XP)-250,.86).cam(.1,XP-50,f(XP)-290,.74,1.0).cam(MV,XP+570,f(XP+570)-290,.70,2.4); [e.son(MV+.3*q,'paso',.6) for q in range(9)]
    # 9. todos los días que no se rindió
    e = v.escena('empujan',4.6,'negro',entra='barrido',**K); e.pinta(cielo(lambda t: .35+.07*t,.1),-9); V9 = 330; h = yo(e,400,pose=TIRA).move(-.2,4.8,400+V9*5,'run'); XR9 = lambda t, h=h: h.joints(t)['hip'][0]-420; e.pinta(lambda c,t,h=h: (carro(c,XR9(t),f,1.,t,1.2,XR9(t)),(lambda J: (cuerda(c,(XR9(t)+172,f(XR9(t)+172)-120),J['sh'],10),cuerda(c,J['sh'],J['hf'])))(h.joints(t))),2)
    for j in range(16): sc = (.55,.72,.86,.62,.80,.92)[j%6]; x = -20-235-(j//2)*118-(j%2)*50; a = yo(e,x+400-380,sc,'yo',z=3.2-(j%2)*1.6,pose=empujon(26)).move(-.2,4.8,x+20+V9*5,'run'); j < 5 and halo(e,a,sc+.1,.9)
    e.letrero(.5,4.2,'EVERY DAY YOU\nDID NOT QUIT' if 0 else "EVERY DAY YOU DIDN'T QUIT",y=430,size=74).son(.05,'whoosh',.8).son(.6,'publico',.5).cam0(150,f(150)-330,.60).cam(0,150+V9*4.6,f(150+V9*4.6)-330,.52,4.6); [e.son(.15*q+.1,'paso',.45) for q in range(29)]
    # 10. la cima
    xt = 900; ft = loma(xt); e = v.escena('cima',56.4-v.dur,'negro',entra='flash',**K); dd = lambda t: .40+.60*ramp(t,3.8,8.5); TP = 4.3; 
    def fondo(c, t):
        q = dd(t); g = cairo.LinearGradient(0,-1100,0,1500)
        for s_, a, b in ((0,(.04,.06,.18),(.10,.24,.62)),(.55,(.22,.17,.40),(.52,.42,.74)),(.85,(.55,.28,.40),(.98,.60,.46)),(1,(.72,.38,.36),(1,.76,.48))): g.add_color_stop_rgb(s_,*mix(a,b,q))
        c.set_source(g); c.rectangle(-6000,-7000,14000,12000); c.fill(); rr = random.Random(2)
        for i in range(170): c.new_path(); c.arc(-1400+rr.random()*5000,-1500+rr.random()*2100,2+rr.random()*4,0,7); c.set_source_rgba(1,1,1,(1-q)*(.35+.5*rr.random())); c.fill()
        puffs(c,1180,21,mix((.52,.29,.42),(.98,.66,.54),q),210,False,12,t); puffs(c,1400,22,mix((.40,.23,.40),(.88,.52,.54),q),230,False,-18,t); tierra(c,ft,.25+.45*q,xt)
    e.pinta(fondo,-9); XF = 1180; h = pon(e.actor('heroe',930,scale=.95,z=3,pose='idle'),ft).move(-.2,1.3,XF,None); e.pinta(bufanda(h),2.9); XR = lambda t: min(h.joints(t)['hip'][0]-420,XF-420) if 0 else h.joints(t)['hip'][0]-300
    k0 = pon(e.actor('yo',10,scale=.55,z=3.4,pose='idle'),ft).move(-.2,1.8,830,None); e.pinta(bufanda(k0),3.3); halo(e,k0,.7,1.2)
    h.pose(1.6,dict(base='idle',head=8),.3).turn(1.9,-1).pose(2.2,dict(base='kneel',head=8,lean=6,hf=(120,40)),.45); k0.pose(1.9,dict(base='idle',head=-14),.3).pose(TP+.1,'cheer',.3); h.pose(TP-.3,dict(base='reach',head=-30,hf=(150,-190),hb=(120,-170)),.3).pose(TP+.9,'cheer',.35)
    XC2 = 1420
    def sueno(c, t):
        carro(c,XC2,ft,.9,t,1.1,0,t < TP)
        if t >= TP: u = t-TP; y = ft(XC2)-185-240*u-150*u*u; y = max(y,-420); luz(c,XC2-(XC2-XF)*ramp(t,TP,TP+1.6),y,620+420*ramp(t,TP,TP+1.5),.62); c.new_path(); c.arc(XC2-(XC2-XF)*ramp(t,TP,TP+1.6),y,60+75*ramp(t,TP,TP+1.5),0,7); c.set_source_rgb(1,.96,.78); c.fill()
    e.pinta(sueno,1)
    for j, (x, sc) in enumerate(((760,.72),(610,.86),(1640,.80),(1790,.62),(470,.60),(330,.90),(1930,.90),(190,.70),(2070,.72),(50,.84))): a = pon(e.actor('yo',x-(260 if x < 1000 else -260),scale=sc,z=2.2-.1*(j%3),face=1 if x < 1200 else -1,pose=dict(base='idle',head=-6)),ft).move(.3+.1*j,2.4+.12*j,x,'run'); e.pinta(bufanda(a),2.1-.1*(j%3)); a.pose(TP+.25+.09*j,('cheer','fist')[j%2],.3); j < 6 and halo(e,a,sc,1.)
    def chispas(c, t):
        r = random.Random(3); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(150):
            q = TP+r.random()*7.5; u = t-q; x0, y0 = -200+r.random()*2800, 700+r.random()*600
            if u > 0: x, y = x0+(r.random()-.5)*160*u, y0-(300+r.random()*400)*u; b = min(1,u*4)*max(0,1-u/3.6); z = 7+r.random()*8; g = cairo.RadialGradient(x,y,0,x,y,z*4); g.add_color_stop_rgba(0,1,.95,.75,b); g.add_color_stop_rgba(.3,1,.7,.3,.5*b); g.add_color_stop_rgba(1,1,.5,.1,0); c.set_source(g); c.new_path(); c.arc(x,y,z*4,0,7); c.fill()
        c.restore()
    e.pinta(chispas,8).di(2.35,4.1,'YOU KEPT YOUR\nPROMISE.',k0).son(1.7,'latido',1.1).son(TP,'golpe',1.2).son(TP+.05,'cristal',1.).son(TP+.3,'publico',1.2).son(TP,'whoosh',.8).tiembla(TP,16,.5).cam0(700,760,.80).cam(.6,1010,1010,1.18,1.8).cam(TP,1130,560,.62,3.4)
    return v
