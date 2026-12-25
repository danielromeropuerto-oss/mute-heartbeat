"""Todos arrastran una bola con cadena. Nunca estuvo cerrada. (acaba con todos libres)"""
from motor import *
from extra import *
from piedras import bufanda, G
from globo import puffs
from promesa import luz, pon
PAL = ('FEAR','WHAT IF?','TOO LATE','SHAME','DOUBT','NOT ENOUGH','FAIL','TOO OLD')
for i, q in enumerate(('#e9a13b','#4d9de0','#7fb069','#d96a8b','#a98be0')): LOOKS['c%d'%i] = {**LOOKS['heroe'],'shirt':hexc(q),'pants':mix((0,0,0),hexc(q),.75)}
LOOKS['viejo'] = {**LOOKS['gris_a'],'hair':hexc('#d9dbe2'),'skin':hexc('#b9bdc9'),'hands':hexc('#b9bdc9')}; LOOKS['viejo2'] = {**LOOKS['heroe'],'shirt':hexc('#e8c27a'),'pants':hexc('#a8834a')}
def bola(c, x, y, R, txt='', rot=0., luzb=1.):
    c.save(); c.translate(x,y-R); c.new_path(); c.arc(0,0,R,0,7); c.set_source_rgb(*LINE); c.set_line_width(11); c.stroke_preserve(); g = cairo.RadialGradient(-R*.4,-R*.45,R*.05,0,0,R*1.1); g.add_color_stop_rgb(0,*(v*luzb for v in (.42,.44,.54))); g.add_color_stop_rgb(.5,*(v*luzb for v in (.20,.21,.28))); g.add_color_stop_rgb(1,.07,.07,.11); c.set_source(g); c.fill()
    if txt and not MUDO: c.rotate(rot); c.select_font_face('Inter ExtraBold',0,1); c.set_font_size(60); e = c.text_extents(txt); k = min(1.4,R*1.62/e.x_advance); E.rotulo(c,txt,0,60*k*.36,60*k,(1,.95,.88))
    c.restore()
def eslabones(c, p, q, comba=0., w=9):
    n = max(3,int(math.dist(p,q)/27)); pts = [(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n+comba*math.sin(math.pi*i/n)) for i in range(n+1)]
    for i in range(n):
        (x0,y0), (x1,y1) = pts[i], pts[i+1]; a = math.atan2(y1-y0,x1-x0); c.save(); c.translate((x0+x1)/2,(y0+y1)/2); c.rotate(a)
        for W_, col in ((w+7,LINE),(w,(.60,.62,.70))):
            c.set_line_width(W_*(.9 if i%2 else .75)); c.set_source_rgb(*col); c.set_line_cap(1); c.new_path()
            if i%2: c.move_to(-15,0); c.line_to(15,0)
            else: c.save(); c.scale(1.5,1); c.arc(0,0,10.5,0,7); c.restore()
            c.stroke()
        c.restore()
def grillete(c, x, y, k=1., ab=0.):
    """ab 0 cerrado .. 1 abierto"""
    c.save(); c.translate(x,y); c.scale(k,k)
    for s_ in (-1,1):
        c.save(); c.translate(0,-16); c.rotate(-s_*ab*.75); c.translate(0,16)
        for W_, col in ((17,LINE),(9,(.70,.72,.80))): c.new_path(); c.save(); c.scale(1.35,1); c.arc(0,0,17,(-math.pi/2 if s_ > 0 else math.pi/2),(math.pi/2 if s_ > 0 else 1.5*math.pi)); c.restore(); c.set_line_width(W_); c.set_source_rgb(*col); c.set_line_cap(0); c.stroke()
        c.restore()
    c.restore()
def pie(a, t): J = a.joints(t); return min(J['ftf'],J['ftb'])
def lastre(e, a, R, txt, dist=230, z=None, suelta=1e9, f=lambda x: G, sc=1.):
    """bola atada al tobillo; a partir de 'suelta' se queda quieta y abierta"""
    z = a.z-.05 if z is None else z
    def dib(c, t):
        tt = min(t,suelta); J = a.joints(tt); px, py = pie(a,tt); fx = J['hip'][0]; sg = 1 if dist > 0 else -1; bx = fx-dist; by = f(bx); bola(c,bx,by,R,txt,-.10*math.sin(bx*.02))
        if t < suelta: eslabones(c,(bx+sg*R*.8,by-R*.55),(px,py-26*sc),26,9*sc); grillete(c,px,py-26*sc,sc*.95)
        else: u = min(1,(t-suelta)/.35); eslabones(c,(bx+sg*R*.8,by-R*.55),(px-sg*30*u,by-14),12*(1-u),9*sc); grillete(c,px-sg*8*u,by-14-10*(1-u),sc*.95,ease(u))
    e.pinta(dib,z)
def llano(d, sol=0., colina=None):
    V = lambda q, t: q(t) if callable(q) else q
    def f(c, t):
        D_, S_ = V(d,t), V(sol,t); g = cairo.LinearGradient(0,-1300,0,G)
        for s_, a, b in ((0,(.04,.05,.11),(.16,.32,.66)),(.55,(.10,.11,.19),(.62,.52,.74)),(1,(.24,.24,.32),(1,.72,.46))): g.add_color_stop_rgb(s_,*mix(a,b,D_))
        c.set_source(g); c.rectangle(-6000,-6000,14000,9000); c.fill()
        if S_ > .01: c.save(); c.set_operator(cairo.OPERATOR_ADD); X, Y = 2820, 400; [(lambda g: (g.add_color_stop_rgba(0,1,.80,.45,q*S_),g.add_color_stop_rgba(.4,1,.55,.25,q*S_*.35),g.add_color_stop_rgba(1,1,.4,.15,0),c.set_source(g),c.new_path(),c.arc(X,Y,R,0,7),c.fill()))(cairo.RadialGradient(X,Y,10,X,Y,R)) for R, q in ((2300,.34),(700,.34))]; c.restore(); c.new_path(); c.arc(X,Y,170,0,7); c.set_source_rgb(*mix((.5,.4,.4),(1,.93,.72),min(1,S_*1.4))); c.fill()
        puffs(c,-420,3,mix((.12,.13,.21),(.80,.62,.72),D_),230,True,16,t); puffs(c,-640,6,mix((.08,.09,.15),(.60,.50,.72),D_),250,True,-14,t)
        for j in range(2): c.new_path(); c.move_to(-5000,3000); [c.line_to(x,G-300+j*150+90*math.sin(x*.0019+j*2.4)+30*math.sin(x*.006+j)) for x in range(-5000,7001,80)]; c.line_to(7000,3000); c.close_path(); c.set_source_rgb(*mix((.15-.03*j,.155-.03*j,.24-.04*j),(.56-.10*j,.44-.06*j,.52-.10*j),D_)); c.fill()
        h = colina or (lambda x: G); c.new_path(); c.move_to(-5000,h(-5000)); [c.line_to(x,h(x)) for x in range(-5000,7001,40)]; c.line_to(7000,5000); c.line_to(-5000,5000); c.close_path(); g = cairo.LinearGradient(0,G-700,0,G+1500); g.add_color_stop_rgb(0,*mix((.20,.21,.29),(.62,.60,.34),D_)); g.add_color_stop_rgb(.6,*mix((.17,.175,.25),(.42,.46,.26),D_)); g.add_color_stop_rgb(1,.05,.05,.08); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke()
        r = random.Random(4)
        for i in range(170): x = -4500+r.random()*10500; y = h(x)+30+r.random()*420; c.save(); c.translate(x,y); c.scale(1,.35); c.new_path(); c.arc(0,0,6+r.random()*20,0,7); c.restore(); c.set_source_rgba(0,0,0,.20); c.fill()
    return f
ARR = dict(base='idle',lean=16,head=18); COL = lambda x: G if x < 900 else G-.42*(x-900) if x < 2300 else G-588
def pajaro(c, x, y, t, k=1.):
    a = .6*math.sin(t*11); c.save(); c.translate(x,y); c.scale(k,k); c.set_line_cap(1); c.set_line_join(1)
    for W_, col in ((17,LINE),(9,(1,1,1))): c.new_path(); c.move_to(-62,-30*a*1.8); c.curve_to(-34,-34*a-16,-14,-8,0,0); c.curve_to(14,-8,34,-34*a-16,62,-30*a*1.8); c.set_line_width(W_); c.set_source_rgb(*col); c.stroke()
    c.restore()
def video():
    D = 33.65; K = dict(foco=False)
    v = Video('25_cadena',dict(titulo='The chain was never locked ⛓️',descripcion="Everyone was dragging it. Nobody ever checked.\n\n#shorts #motivation #mindset #fear #animation #stickman",etiquetas=['motivation','mindset','fear','break the chains','never give up','stickman animation','inspirational story'],comentario="What's written on YOUR ball? 👇"),
        dict(seed=251,tono=43,bpm=110,plan=[(0,'tension'),(10.6,'base'),(24.4,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True))
    def fila(e, xs, v_, t1, z=1, sc=.95, f=None):
        for j, x in enumerate(xs): a = e.actor(('gris_a','gris_b')[j%2],x,scale=sc,z=z-.1*(j%2),tone=.9,pose=ARR); a.move(-.3,t1,x+v_*(t1+.3),'walk'); lastre(e,a,72,PAL[j%8],215)
    # 1. la fila
    e = v.escena('fila',5.2,'negro',**K); e.pinta(llano(.26),-9); V1 = 95; fila(e,(-560,-130,300,1180,1610),V1,5.4)
    h = e.actor('heroe',745,scale=.60,z=3,pose=ARR).move(-.3,5.4,745+V1*5.7,'walk'); e.pinta(bufanda(h),2.9); lastre(e,h,52,'FEAR',165,sc=.7)
    e.di(.15,1.75,'WHY DO WE\nCARRY THESE?',h).di(1.9,3.3,'EVERYBODY DOES.',e.actores[2]).di(3.45,5.0,'KEEP WALKING.',e.actores[2]).cam0(760,960,.86).cam(.2,960,1000,1.0,2.6).cam(2.9,1010,920,.84,2.0); [e.son(.25+q*.5,'paso',.6) for q in range(10)]; [e.son(.4+q*1.0,'crujido',.35) for q in range(5)]
    # 2. el pájaro
    e = v.escena('pajaro',5.4,'negro',entra='negro',**K); e.pinta(llano(.16,.5),-9); h = e.actor('heroe',420,scale=.62,z=3,pose=dict(base='idle',head=-16)); e.pinta(bufanda(h),2.9); lastre(e,h,54,'FEAR',170,sc=.72)
    e.pinta(lambda c,t: pajaro(c,300+330*t,900-90*t+30*math.sin(t*3),t,1.1),4); h.move(1.5,2.55,800,'run').pose(2.6,'fall',.18).pose(3.4,dict(base='kneel',head=-22),.4).pose(4.3,dict(base='kneel',head=22,lean=12),.4)
    e.di(.3,1.5,'I WANT\nTO SEE THAT.',h).di(3.6,5.2,'...TOO HEAVY.',h).son(1.5,'paso',.5).son(1.8,'paso',.5).son(2.1,'paso',.5).son(2.6,'golpe',.9).son(2.62,'crujido',.8).tiembla(2.6,18,.35).cam0(520,980,1.0).cam(1.4,860,960,.86,1.4).cam(3.2,820,1130,1.3,1.3)
    # 3. los años: la bola crece
    for i, (ed, sc, R, z, tx) in enumerate((('AGE 10',.62,58,1.12,'FEAR'),('AGE 18',.86,92,.92,'DOUBT'),('AGE 30',.97,140,.78,'WHAT IF?'),('AGE 45',.97,205,.68,'TOO LATE'))):
        e = v.escena('anos%d'%i,1.2,'negro',entra='flash',**K); e.pinta(llano(.12-.03*i),-9); sp = 150-28*i; h = e.actor('heroe',640,scale=sc,z=3,pose=dict(base='idle',lean=12+7*i,head=6+6*i)).move(-.3,1.5,640+sp*1.8,'walk'); e.pinta(bufanda(h),2.9); lastre(e,h,R,tx,150+R*1.25,sc=.72+.1*i); e.letrero(-1,2,ed,y=1560,size=100).son(.05,'crujido',.4+.15*i).son(.6,'pum',.5).cam0(600,1060,z).cam(0,660,1050,z*1.03,1.2)
    # 4. el viejo
    d4 = 4.7; e = v.escena('viejo',d4,'negro',entra='negro',**K); e.pinta(llano(.16),-9); h = e.actor('heroe',360,scale=.97,z=3,pose=ARR).move(-.3,1.6,500,'walk').pose(1.6,dict(base='idle',head=10),.4); e.pinta(bufanda(h),2.9); lastre(e,h,150,'TOO LATE',350)
    a = e.actor('viejo',1010,scale=.90,z=2.5,face=1,pose=dict(base='idle',lean=26,head=24)).turn(1.7,-1).pose(1.8,dict(base='idle',lean=18,head=8),.4); lastre(e,a,170,'TOO OLD',-330)
    e.di(1.9,3.2,'I WANTED\nTO FLY ONCE.',a).di(3.3,4.6,'WHAT\nSTOPPED YOU?',h).cam0(560,980,.74).cam(1.4,770,980,.86,1.8)
    d5 = 24.8-v.dur; e = v.escena('cae',d5,'negro',**K); e.pinta(llano(.13),-9); h = e.actor('heroe',500,scale=.97,z=3,pose=dict(base='idle',head=10)); e.pinta(bufanda(h),2.9); lastre(e,h,150,'TOO LATE',350); a = e.actor('viejo',1010,scale=.90,z=2.5,face=-1,pose=dict(base='idle',lean=18,head=8)); lastre(e,a,170,'TOO OLD',-330)
    a.pose(.2,dict(base='point',hf=(-40,250),head=26,lean=12),.35).pose(1.9,'fall',.3).pose(2.6,'fall',.2); h.pose(2.2,dict(base='reach',lean=20),.25).move(2.3,2.9,600,'run').pose(3.0,dict(base='kneel',lean=16,head=14,hf=(170,170)),.35)
    e.di(.4,1.7,'THIS.',a,size=84).di(3.1,d5-.1,'HOLD ON!',h).son(1.95,'golpe',1.).son(2.0,'crujido',.7).tiembla(1.95,22,.4).cam0(760,980,.90).cam(.4,1010,1180,1.15,1.0).cam(1.8,820,1090,.95,1.0)
    # 5. tira... y se abre
    LK = 4.5; GX, GY = 1010, G-60; e = v.escena('abre',LK,'negro',**K); e.pinta(llano(.03),-9); h = e.actor('heroe',760,scale=.97,z=3,pose=dict(base='kneel',lean=26,head=20,hf=(230,220),hb=(210,225))).shake(.4,1.7,6); e.pinta(bufanda(h),2.9)
    AB = 1.85; h.pose(AB,dict(base='kneel',lean=-10,head=6,hf=(150,130),hb=(130,140)),.2).pose(3.0,dict(base='kneel',lean=10,head=24,hf=(120,170)),.5)
    def cepo(c, t):
        bola(c,1330,G,170,'TOO OLD'); c.set_line_cap(1)
        for W_, col in ((66,LINE),(48,(.36,.38,.44))): c.move_to(GX+10,G-230); c.line_to(GX+10,G-40); c.set_line_width(W_); c.set_source_rgb(*col); c.stroke()
        for W_, col in ((66,LINE),(48,(.16,.17,.22))): c.move_to(GX+4,G-30); c.line_to(GX-62,G-30); c.set_line_width(W_); c.set_source_rgb(*col); c.stroke()
        o = ease((t-AB)/.35); y = GY-20+44*o*0; eslabones(c,(1190,G-90),(GX+62+20*o,y+20*o),34*(1-o)+8,13); grillete(c,GX+12+16*o,y+18*o,2.0,o*1.1)
        if 0 < t-AB < .5: luz(c,GX+12,y,260*(1+(t-AB)*2),1-(t-AB)/.5)
    e.pinta(cepo,3.5).di(2.15,3.0,'IT... OPENED?',h).di(3.1,4.4,'IT WAS NEVER\nLOCKED.',h).son(.5,'crujido',.8).son(1.2,'crujido',.9).son(AB,'golpe',.9).son(AB+.03,'cristal',.8).son(2.6,'latido',1.1).son(3.6,'latido',1.1).cam0(900,1200,1.25).cam(.5,970,1240,1.55,1.3).cam(2.1,880,1120,1.12,.9)
    # 6. mira la suya
    d6 = D-v.dur; e = v.escena('suya',d6,'negro',entra='negro',**K); e.pinta(llano(lambda t: .03+.02*t),-9); h = e.actor('heroe',640,scale=.97,z=3,pose=dict(base='idle',head=30,lean=8)); e.pinta(bufanda(h),2.9); lastre(e,h,150,'TOO LATE',350); h.pose(1.3,dict(base='kneel',head=28,lean=16,hf=(60,240),hb=(40,245)),.45).pose(3.2,dict(base='kneel',head=-4,lean=-2,hf=(60,220)),.4)
    e.di(.3,1.3,'THEN MINE...',h).di(2.0,3.1,'ALL THESE\nYEARS.',h).cam0(560,1010,.95).cam(1.2,600,1230,1.5,1.4).son(d6-1.45,'subida:1.3',.8); [e.son(q,'latido',1.1) for q in (.9,1.8,2.7,3.5)]
    # 7. libre
    e = v.escena('libre',5.0,'negro',entra='flash',**K); e.pinta(llano(lambda t: .15+.06*t,lambda t: .5+.1*t),-9); h = e.actor('heroe',300,scale=.97,z=3,pose=dict(base='kneel',lean=-6,head=-20)); lastre(e,h,150,'TOO LATE',350,suelta=.02); h.pose(.15,dict(base='open',head=-24),.25).move(.75,5.2,300+650*4.45,'run'); e.pinta(bufanda(h),2.9)
    for j in range(7): a = e.actor(('gris_a','gris_b')[j%2],900+j*330,scale=.95,z=1,tone=.9,face=1,pose=ARR); lastre(e,a,72,PAL[(j+1)%8],215); a.turn(1.15+j*.42,-1).turn(1.7+j*.42,1).pose(1.2+j*.42,dict(base='open',head=-6),.25)
    e.di(1.5,2.7,'COME BACK!',e.actores[2]).di(3.0,4.4,"YOU CAN'T DO THAT!",e.actores[6]).son(0,'golpe',1.3).son(.05,'cristal',1.).son(.8,'whoosh',.9); [e.son(.85+.2*q,'paso',.55) for q in range(21)]; e.cam0(420,960,1.05).cam(.6,300+650*4.3,900,.74,4.6)
    # 8. vuelve a por el viejo y lo sube
    e = v.escena('sube',5.2,'negro',entra='barrido',**K); e.pinta(llano(lambda t: .42+.05*t,1.,COL),-9); h = pon(e.actor('heroe',500,scale=.97,z=3,pose=dict(base='pull',lean=24,head=-8,hf=(-30,90),hb=(-50,90))),COL).move(-.2,3.9,2430,None); e.pinta(bufanda(h),2.9)
    a = pon(e.actor('viejo',330,scale=.90,z=2.6,pose=dict(base='reach',lean=20,head=-8,hf=(170,40))),COL).move(-.2,4.0,2235,None).pose(4.1,dict(base='open',head=-14),.4); a.change(4.1,'viejo2'); h.pose(4.0,dict(base='idle',head=-10),.3)
    e.di(.5,1.9,'I CAN BARELY\nWALK.',a).di(2.1,3.5,"THEN WE'LL\nWALK SLOW.",h).cam0(560,1000,.80).cam(.1,2330,G-588-330,.86,4.0); [e.son(.3+q*.36,'paso',.5) for q in range(11)]; e.son(4.1,'cristal',.8)
    # 9. arriba
    e = v.escena('arriba',4.2,'negro',**K); e.pinta(llano(.78,1.1,COL),-9); GT = G-588; h = pon(e.actor('heroe',2430,scale=.97,z=3,pose=dict(base='idle',head=-10)),COL); a = pon(e.actor('viejo2',2235,scale=.90,z=2.6,pose=dict(base='open',head=-14)),COL); e.pinta(bufanda(h),2.9); e.pinta(lambda c,t: [pajaro(c,2000+260*t+j*130,GT-930-60*t+j*70+20*math.sin(t*3+j),t+j,.9) for j in range(3)],1)
    a.pose(1.6,dict(base='kneelcry',head=-6),.4) if 0 else a.tears(1.0,2.2); h.turn(2.2,-1).pose(2.4,dict(base='idle',head=16),.3)
    e.di(.3,1.9,"SO THIS IS\nWHAT'S UP HERE.",a).di(2.7,4.1,'THEY STILL\nDON\'T KNOW.',h).cam0(2330,GT-330,.88).cam(.1,2330,GT-300,1.05,1.8).son(1.0,'latido',1.)
    # 10. ¡no está cerrada!
    e = v.escena('todos',56.4-v.dur,'negro',entra='flash',**K); T0 = 1.5; e.pinta(llano(lambda t: .55+.40*ramp(t,1.5,6.5),1.1,COL),-9); h = pon(e.actor('heroe',2330,scale=.97,z=3,face=-1,pose=dict(base='yell',lean=16,hf=(200,-120))),COL); e.pinta(bufanda(h),2.9); a = pon(e.actor('viejo2',2490,scale=.90,z=2.6,face=-1,pose=dict(base='idle')),COL); FI = 5.2; h.pose(1.5,dict(base='open',head=6),.3).pose(FI,'cheer',.3); a.pose(FI+.15,'cheer',.3)
    dest = (2170,2020,1880,1740,1590,1440,1290,1130,2640,2790,970,800)
    for j in range(12):
        x = 780-j*175; ts = T0+.12*j; a = pon(e.actor(('gris_a','gris_b')[j%2],x,scale=.92,z=2-.15*(j%3),face=1,pose=ARR),COL); lastre(e,a,72,PAL[j%8],205,z=1.2,suelta=ts); a.pose(ts-.35,dict(base='idle',head=32,lean=14),.25).pose(ts+.1,'open',.25).change(ts+.15,'c%d'%(j%5)); d_ = dest[j]; a.move(ts+.5,ts+.5+abs(d_-x)/900,d_,'run'); a.pose(max(FI+.1,ts+.55+abs(d_-x)/900),('cheer','fist')[j%2],.3); e.son(ts,'pum',.45)
    def chispas(c, t):
        r = random.Random(3); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(150):
            q = FI+r.random()*4.; u = t-q; x0, y0 = 300+r.random()*3000, 600+r.random()*700
            if u > 0: x, y = x0+(r.random()-.5)*160*u, y0-(300+r.random()*400)*u; b = min(1,u*4)*max(0,1-u/3.6); z = 8+r.random()*9; g = cairo.RadialGradient(x,y,0,x,y,z*4); g.add_color_stop_rgba(0,1,.95,.75,b); g.add_color_stop_rgba(.3,1,.7,.3,.5*b); g.add_color_stop_rgba(1,1,.5,.1,0); c.set_source(g); c.new_path(); c.arc(x,y,z*4,0,7); c.fill()
        c.restore()
    e.pinta(chispas,8).pinta(lambda c,t: [pajaro(c,1200+200*t+j*170,-180-50*t+(j%3)*80,t+j,1.1) for j in range(6)],1).di(.1,1.5,"IT'S NOT LOCKED!",h,size=70).son(FI,'golpe',1.2).son(FI+.1,'publico',1.3).tiembla(FI,18,.5).cam0(2280,GT-300,.95).cam(1.1,560,1060,.62,.9).cam(2.7,1680,720,.50,2.4).cam(FI,1900,600,.43,3.5); [e.son(2.2+.17*q,'paso',.4) for q in range(18)]
    return v
