"""Le tiraron papeles con insultos. Él los cosió y voló. (hermano de piedras.py; acaba en el punto más alto)"""
from motor import *
from extra import *
from piedras import bufanda, G
PAL = ('LOSER','WEAK','NOBODY','DUMB','FREAK','USELESS','WEIRD','STUPID','FAILURE','SLOW','CRAZY','POOR','GIVE UP','TOO LATE')
CREMA = ((.86,.80,.66),(.74,.66,.50),(.90,.86,.76),(.58,.66,.74),(.82,.62,.44),(.70,.56,.52)); R0, HC, HR = 900, 330, 210
LOOKS.update({'v%d'%i: {**LOOKS['heroe'],'shirt':hexc(q),'pants':mix((0,0,0),hexc(q),.75),'fino':.9} for i, q in enumerate(('#e9a13b','#4d9de0','#7fb069','#d96a8b','#a98be0','#f4f4f6'))})
TINTE = ((1,.72,.36),(.42,.70,1),(.62,.88,.50),(1,.56,.68),(.76,.62,1),(1,.92,.62))
def papel(c, x, y, txt='', i=0, r=0., ab=0., k=1., luz=1.):
    """ab: 0 = bola arrugada, 1 = hoja abierta; x,y = centro"""
    q = tuple(v*luz for v in CREMA[i%6]); c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); rr = random.Random(i+7); n = 14; W_, H_ = 105, 72
    c.new_path()
    for j in range(n):
        a = j*2*math.pi/n+.2; b = 46*(.84+.26*rr.random()); px, py = math.cos(a)*b, math.sin(a)*b; m = max(abs(math.cos(a))/W_,abs(math.sin(a))/H_); hx, hy = math.cos(a)/m, math.sin(a)/m; c.line_to(px+(hx-px)*ab,py+(hy-py)*ab)
    c.close_path(); c.set_line_join(1); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*q); c.fill(); c.set_line_width(2.5)
    for j in range(7): a, b = rr.random()*6.28, rr.random()*6.28; s_ = 34+34*ab; c.move_to(math.cos(a)*s_,math.sin(a)*s_*.8); c.line_to(math.cos(b)*s_*.4,math.sin(b)*s_*.4); c.set_source_rgba(0,0,0,.20); c.stroke()
    if txt and not MUDO: s_ = (21+25*ab)*min(1,5.2/len(txt)); E.rotulo(c,txt,0,s_*.38,s_,(.10,.09,.13))
    c.restore()
def pt(u, v):
    a = math.pi*v**.92; r = max(math.sin(a)**.86 if a < math.pi-1e-6 else 0, .17 if v > .8 else 0); r *= 1-.10*max(0,v-.6)/.4; return r*math.sin(u*math.pi/2), -math.cos(a)*(1 if v < .5 else 1+.24*(v-.5))
NF, NC, HF, HCO = 7, 7, 3, 4; hueco = lambda cx, cy, R, sy: (cx+R*sum(pt((HCO+q)/NC*2-1,(HF+p)/NF)[0] for q in (0,1) for p in (0,1))/4, cy+R*sy*sum(pt(0,(HF+p)/NF)[1] for p in (0,1))/2)
def vela(c, cx, cy, R, t, sy=1., hole=0, luz=1., tinte=None, fuego=0., seed=0, rot=0., nuevos=None, textos=True):
    """hole: 0 normal, 1 rota, 2 con el papel de ella"""
    c.save(); c.translate(cx,cy); c.rotate(rot); c.scale(R,R*sy); rr = random.Random(seed+3); aj = lambda u, v: (lambda p: (p[0]+(1-sy)*.05*math.sin(v*9+u*5+t*1.1),p[1]+(1-sy)*.16*math.sin(u*6.5+t*.8)))(pt(u,v))
    def malla(u0, u1, v0, v1):
        c.new_path(); [c.line_to(*aj(u0+(u1-u0)*k/3,v0)) for k in range(4)]; [c.line_to(*aj(u1,v0+(v1-v0)*k/3)) for k in range(1,4)]; [c.line_to(*aj(u1+(u0-u1)*k/3,v1)) for k in range(1,4)]; [c.line_to(*aj(u0,v1+(v0-v1)*k/3)) for k in range(1,3)]; c.close_path()
    c.set_line_join(1); malla(-1,1,0.0001,1); [0]; c.new_path(); [c.line_to(*aj(-1,k/40)) for k in range(41)]; [c.line_to(*aj(1,k/40)) for k in range(40,-1,-1)]; c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(26/R); c.stroke_preserve(); c.fill(); w = -1; vis = 0
    for j in range(NF):
        for i in range(NC):
            u0, u1, v0, v1 = i/NC*2-1, (i+1)/NC*2-1, j/NF, (j+1)/NF; q = CREMA[rr.randrange(6)]; z = rr.random(); w += 1; es = j == HF and i == HCO
            if tinte: q = mix(q,tinte,.62 if (i+j)%2 else .28)
            if es and hole == 1: malla(u0,u1,v0,v1); c.set_source_rgb(.03,.03,.06); c.fill(); continue
            um = (u0+u1)/2; s_ = (.55+.45*math.cos(um*math.pi/2))*(.92-.24*abs(v0+.07-.35))*luz*(.92+.10*z); f_ = fuego*(.02+.34*max(0,v1-.45)); q = tuple(min(1,a*s_+f_*b) for a, b in zip(q,(1,.62,.22)))
            if es and hole == 2: q = (1,1,.97)
            malla(u0,u1,v0,v1); c.set_source_rgb(*q); c.fill_preserve(); c.set_line_width(5/R); c.set_source_rgba(.20,.13,.12,.55); c.set_dash([16/R,11/R]); c.stroke(); c.set_dash([])
            if textos and not MUDO and 0 < i < NC-1 and 0 < j < NF-1 and ((i+j)%2 == 1 or es):
                p = [aj(a,b) for a in (u0,u1) for b in (v0,v1)]; mx, my = sum(a[0] for a in p)/4, sum(a[1] for a in p)/4; an = min(abs(p[2][0]-p[0][0]),abs(p[3][0]-p[1][0])); s = 'UGLY' if es else PAL[(vis*5+seed*3)%14]; vis += not es
                if es and hole != 2: continue
                c.save(); c.translate(mx,my); c.scale(1/R,1/(R*max(sy,.5))); c.rotate((z-.5)*.22); c.select_font_face('Inter ExtraBold',0,1); c.set_font_size(60); e = c.text_extents(s); k = min(1.15,an*R*.80/e.x_advance); E.rotulo(c,s,0,60*k*.38,60*k,(.09,.06,.10)); c.restore()
    c.restore()
def cesta(c, x, y, k=1., rot=0., sacos=(1,1), luz=1., t=0):
    w, h = 330*k, HC*k; c.save(); c.translate(x,y); c.rotate(rot); E.caja(c,-w,-h,2*w,h,'#%02x%02x%02x'%tuple(int(255*v*luz) for v in (.60,.40,.22)),30*k,9*k); c.set_line_width(6*k)
    for j in range(1,6):
        for i in range(12): xx = -w+14*k+i*(2*w-28*k)/12; c.set_source_rgba(*((1,.8,.5,.20) if (i+j)%2 else (0,0,0,.24))); c.rectangle(xx,-h+j*h/6.4,(2*w-28*k)/12-5*k,h/6.4-9*k); c.fill()
    E.caja(c,-w-22*k,-h-20*k,2*w+44*k,50*k,'#%02x%02x%02x'%tuple(int(255*v*luz) for v in (.78,.55,.32)),22*k,9*k)
    c.restore()
def saco(c, x, y, txt, k=1., r=0., cuerda=None):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); c.set_line_width(9); c.set_source_rgb(.75,.60,.40)
    if cuerda: c.move_to(0,0); c.line_to(0,-cuerda); c.stroke()
    c.new_path(); c.move_to(-26,0); c.curve_to(-130,50,-125,210,-80,226); c.line_to(80,226); c.curve_to(125,210,130,50,26,0); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(.36,.30,.34); c.fill(); c.set_source_rgb(.75,.60,.40); c.set_line_width(14); c.move_to(-34,4); c.line_to(34,4); c.stroke()
    if not MUDO: s_ = 58 if len(txt) < 5 else 48; E.rotulo(c,txt,0,146,s_,(1,.95,.88))
    c.restore()
def aero(c, x, y, k, t, sacos=(1,1), **q):
    """globo entero menos el frente de la cesta; x,y = base de la cesta"""
    R = R0*k; yb = y-(HC+HR)*k; cy = yb-R*1.12; f = q.get('fuego',0); c.set_line_width(8*k); c.set_source_rgb(.80,.64,.42)
    for a, b in ((-1,-.95),(-.45,-.5),(.45,.5),(1,.95)): c.move_to(x+a*318*k,y-HC*k); c.line_to(x+b*160*k,yb-30*k); c.stroke()
    vela(c,x,cy,R,t,**q)
    if f > 0:
        yy = y-(HC+HR-30)*k; h = (150+40*math.sin(t*23)+22*math.sin(t*37))*k*f; c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x,yy-h*.4,5,x,yy-h*.4,560*k); g.add_color_stop_rgba(0,1,.6,.22,.50*f); g.add_color_stop_rgba(1,1,.4,.1,0); c.set_source(g); c.arc(x,yy-h*.4,560*k,0,7); c.fill(); c.restore()
        for w, col, m in ((60,(1,.50,.12),1),(36,(1,.82,.32),.72),(17,(1,1,.88),.46)): c.new_path(); c.move_to(x-w*k,yy); c.curve_to(x-w*k*1.2,yy-h*m*.6,x-w*k*.2,yy-h*m*.8,x+8*k*math.sin(t*19),yy-h*m*1.35); c.curve_to(x+w*k*.2,yy-h*m*.8,x+w*k*1.2,yy-h*m*.6,x+w*k,yy); c.close_path(); c.set_source_rgb(*col); c.fill()
def frente(c, x, y, k, t, sacos=(1,1), luz=1.):
    cesta(c,x,y,k,luz=luz)
    for i, (s, n) in enumerate((('FEAR',-1),('ANGER',1))):
        if sacos[i]: saco(c,x+n*235*k,y-HC*k+150*k,s,k*1.05,.05*math.sin(t*1.6+i),150)
def puffs(c, y, seed, col, r0=170, arr=False, v=0., t=0, paso=150):
    """banda de nubes: y = borde; arr=True rellena hacia arriba (techo), si no hacia abajo (mar)"""
    r = random.Random(seed); c.set_source_rgb(*col); s = -1 if arr else 1; per = 60*paso
    for i in range(60): x = (i*paso+t*v)%per-per/2+300; R = r0*(.6+.8*r.random()); c.new_path(); c.arc(x,y+s*(r0*.55+r.random()*r0*.5),R,0,7); c.fill()
    c.rectangle(-5000,y+r0*.9 if s > 0 else y-r0*.9-4200,10000,4200); c.fill()
def mundo(h=0., d=0., techo=-150., p=.5):
    """suelo que se aleja (h), noche->alba (d), techo de nubes con luz detrás"""
    V = lambda q, t: q(t) if callable(q) else q
    def f(c, t):
        H, D_, T_, P_ = V(h,t), V(d,t), V(techo,t), V(p,t); g = cairo.LinearGradient(0,-1800,0,G)
        for s_, a, b in ((0,(.03,.04,.10),(.16,.20,.46)),(.5,(.06,.08,.19),(.42,.28,.50)),(1,(.17,.18,.31),(.88,.48,.36))): g.add_color_stop_rgb(s_,*mix(a,b,D_))
        c.set_source(g); c.rectangle(-5000,-6000,10000,9000); c.fill(); r = random.Random(5)
        for j in range(3):
            c.new_path(); c.move_to(-5000,G+H*(.5+.2*j)+3000); [c.line_to(x,G+H*(.35+.2*j)-430+j*130+80*math.sin(x*.0026+j*2)+26*math.sin(x*.008+j)) for x in range(-5000,5001,70)]; c.line_to(5000,G+H*(.5+.2*j)+3000); c.close_path(); c.set_source_rgb(*mix((.105-.02*j,.125-.022*j,.235-.04*j),(.55-.12*j,.34-.08*j,.40-.09*j),D_)); c.fill()
        if G+H < 5000: g = cairo.LinearGradient(0,G+H-20,0,G+H+700); g.add_color_stop_rgb(0,*mix((.17,.18,.25),(.50,.34,.28),D_)); g.add_color_stop_rgb(1,.03,.03,.05); c.set_source(g); c.rectangle(-5000,G+H-8,10000,3600); c.fill(); linea(c,(-5000,G+H-8),(5000,G+H-8),w=8,a=.9); [(c.save(),c.translate(-2600+r.random()*5200,G+H+30+r.random()*420),c.scale(1,.35),c.new_path(),c.arc(0,0,6+r.random()*22,0,7),c.restore(),c.set_source_rgba(0,0,0,.22),c.fill()) for _ in range(120)]
        if T_ > -5000:                                                          # techo: nubes oscuras con rendijas de luz
            puffs(c,T_-40,3,mix((.20,.19,.32),(.66,.42,.46),D_),230,True,14,t); c.save(); c.set_operator(cairo.OPERATOR_ADD); sx = 560
            for R, q in ((1900,.50),(700,.75)): g = cairo.RadialGradient(sx,T_-130,10,sx,T_-130,R); g.add_color_stop_rgba(0,1,.78,.42,q*P_); g.add_color_stop_rgba(.4,1,.55,.22,q*P_*.35); g.add_color_stop_rgba(1,1,.4,.15,0); c.set_source(g); c.arc(sx,T_-130,R,0,7); c.fill()
            for i in range(7): a = math.pi*(.2+.1*i)+.03*math.sin(t*.5+i); w = .035+.02*math.sin(i*2.3+t*.4); g = cairo.RadialGradient(sx,T_-130,80,sx,T_-130,2400); g.add_color_stop_rgba(0,1,.82,.5,.26*P_); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(sx,T_-130); c.line_to(sx+2400*math.cos(a-w),T_-130+2400*math.sin(a-w)); c.line_to(sx+2400*math.cos(a+w),T_-130+2400*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
            c.restore(); puffs(c,T_-190,8,mix((.13,.13,.24),(.50,.32,.42),D_),240,True,-22,t); puffs(c,T_-420,5,mix((.09,.09,.18),(.38,.25,.38),D_),260,True,10,t)
    return f
def cima(d, sy=lambda t: 700, mar=1500):
    """por encima de las nubes"""
    def f(c, t):
        D_ = d(t); Y = sy(t); g = cairo.LinearGradient(0,-2600,0,mar)
        for s_, a, b in ((0,(.05,.07,.22),(.13,.26,.62)),(.45,(.26,.20,.46),(.52,.46,.80)),(.78,(.80,.38,.40),(1,.66,.50)),(1,(1,.62,.36),(1,.86,.56))): g.add_color_stop_rgb(s_,*mix(a,b,D_))
        c.set_source(g); c.rectangle(-6000,-7000,12000,10000); c.fill(); r = random.Random(2)
        for i in range(200): c.new_path(); c.arc(-3500+r.random()*7600,-3400+r.random()*3300,2+r.random()*4,0,7); c.set_source_rgba(1,1,1,(1-D_)*(.3+.5*r.random())); c.fill()
        c.save(); c.set_operator(cairo.OPERATOR_ADD); X = 1250
        for R, q in ((3200,.34),(1200,.34)): g = cairo.RadialGradient(X,Y,20,X,Y,R); g.add_color_stop_rgba(0,1,.80,.45,q); g.add_color_stop_rgba(.4,1,.55,.25,q*.35); g.add_color_stop_rgba(1,1,.4,.15,0); c.set_source(g); c.new_path(); c.arc(X,Y,R,0,7); c.fill()
        for i in range(16): a = i*.3927+t*.05; w = .06+.03*math.sin(i*2.3); g = cairo.RadialGradient(X,Y,200,X,Y,3400); g.add_color_stop_rgba(0,1,.85,.5,.20); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(X,Y); c.line_to(X+3400*math.cos(a-w),Y+3400*math.sin(a-w)); c.line_to(X+3400*math.cos(a+w),Y+3400*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
        c.restore(); c.new_path(); c.arc(X,Y,300,0,7); c.set_source_rgb(1,.96,.80); c.fill(); puffs(c,mar-330,21,mix((.86,.50,.50),(1,.76,.56),D_),200,False,10,t); puffs(c,mar-120,22,mix((.84,.48,.52),(1,.76,.60),D_),220,False,-16,t)
    return f
def mar(d, y=1500):
    CAP = ((90,240,24,(.80,.46,.54),(.98,.74,.66)),(400,260,-30,(.70,.38,.52),(.93,.62,.62)),(780,300,20,(.56,.30,.48),(.82,.50,.60)),(1200,330,-18,(.42,.23,.42),(.66,.40,.58)),(1700,360,14,(.30,.17,.35),(.50,.32,.54)))
    return lambda c, t: [puffs(c,y+dy,23+i,mix(a,b,d(t)),R,False,v,t) for i, (dy,R,v,a,b) in enumerate(CAP)]
def flota_y(a, Y):
    J0 = a.joints
    def j(t): y = Y(t); a.yf = lambda x: y; return J0(t)
    a.joints = j; a.pisa = None; a.steps = lambda: []; return a
def tira(e, a, b, t0, txt, i=0, d=.42, cae=None, k=1., g=1., gana=True):
    def dst(t): return b if isinstance(b,tuple) else (b.joints(t)['sh'][0]*.6+b.joints(t)['hip'][0]*.4,b.joints(t)['sh'][1]*.6+b.joints(t)['hip'][1]*.4)
    def f(c, t):
        if t < t0: return
        p = a.joints(t0)['hf'] if hasattr(a,'joints') else a; u = (t-t0)/d
        if u < 1: q = dst(t); papel(c,p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u-math.sin(math.pi*u)*150,txt,i,u*7,0,k)
        elif cae is not None: q = dst(t0+d); v = min(1,(t-t0-d)/.42); papel(c,q[0]+(cae-q[0])*v,q[1]+(G-22-q[1])*v*v,txt,i,(1-v)*3+((i*37)%7-3)*.06,0,k)
    if hasattr(a,'pose') and gana: a.pose(t0-.22,dict(base='fist',lean=-14,hf=(-60,-200)),.16).pose(t0-.02,dict(base='yell',lean=26,hf=(260,30)),.1).pose(t0+.4,'idle',.3)
    e.pinta(f,6).son(t0-.02,'whoosh',.4*g)
    if not isinstance(b,tuple) or cae is not None: e.son(t0+d,'pum',.4*g).tiembla(t0+d,7,.18)
def video():
    D = 33.65; K = dict(foco=False)
    v = Video('20_globo',dict(titulo="They threw words at him. He made them fly 🎈",descripcion='Every insult is a piece of your balloon.\n\n#shorts #motivation #mindset #bullying #animation #stickman',etiquetas=['motivation','bullying','mindset','never give up','animation','stickman','haters'],comentario='What did they call you? Turn it into fuel 👇'),
        dict(seed=181,tono=43,bpm=110,plan=[(0,'tension'),(10.6,'base'),(24.4,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True))
    # 1. ¿qué hay ahí arriba?
    e = v.escena('papeles',5.2,'negro',**K); e.pinta(mundo(0,.10,120,1.),-9)
    n = e.actor('heroe',330,scale=.66,z=3,pose=dict(base='point',hf=(150,-230),head=-32)); e.pinta(bufanda(n),2.9)
    g1 = e.actor('gris_b',800,face=-1,z=2); g2 = e.actor('gris_a',940,face=-1,scale=.95,z=1)
    n.pose(1.6,'idle',.3).pose(2.72,dict(base='hit',lean=-14,head=-18),.1).pose(3.12,dict(base='cover',lean=22),.15).pose(3.75,'fall',.2).pose(4.3,'kneelcry',.4).shake(3.0,5,6).tears(4.2)
    for a, t0, w, x, i in ((g1,2.3,'LOSER',240,0),(g2,2.7,'WEAK',450,1),(g1,3.05,'NOBODY',130,2),(g2,3.4,'DUMB',560,3)): tira(e,a,n,t0,w,i,cae=x,k=1.25)
    g2.pose(3.85,'laugh',.3).shake(3.85,9,7)
    e.di(.2,1.5,"WHAT'S\nUP THERE?",n).di(1.55,2.5,'NOT FOR YOU.',g1).son(4.0,'multitud_risa',.9).cam0(520,640,.86).cam(.4,540,800,.95,1.2).cam(1.9,430,960,1.2,.8).cam(3.9,330,1130,1.7,1.1)
    # 2. vuela
    e = v.escena('vuela',5.4,'negro',entra='negro',**K); e.pinta(mundo(0,0,60,.75),-9)
    for x, w, i in ((150,'WEAK',1),(760,'NOBODY',2),(890,'DUMB',3)): e.pinta(lambda c,t,x=x,w=w,i=i: papel(c,x,G-20,w,i,.3*(i-2),0,1.25),.5)
    n = e.actor('heroe',420,scale=.66,z=3,pose=dict(base='kneel',hf=(150,200))).pose(.6,dict(base='kneel',lean=4,head=16,hf=(150,60),hb=(130,70)),.5).pose(2.5,dict(base='reach',head=-20,hf=(170,-120),hb=(120,-60)),.4).pose(3.6,dict(base='proud',head=-34),.5); e.pinta(bufanda(n),2.9)
    def hoja(c, t, n=n):
        J = n.joints(min(t,2.35)); x, y = (J['hf'][0]+J['hb'][0])/2+20, (J['hf'][1]+J['hb'][1])/2; o = ramp(t,1.0,1.7); u = max(0,t-2.3); papel(c,x+90*math.sin(u*2.1)*min(1,u)+40*u,y-70*o*.5-210*u-60*u*u,'LOSER',0,.10*math.sin(t*2.4)+.16*math.sin(u*3.1)*min(1,u),o,1.15,1.05)
    e.pinta(hoja,4).di(2.5,3.4,'WAIT...',n).di(3.75,5.3,'IT FLIES.',n).son(1.1,'pop',.4).son(2.35,'whoosh',.5).son(3.6,'cristal',.6).cam0(470,1130,1.6).cam(2.4,520,960,1.12,1.3).cam(3.7,540,800,.92,1.4)
    # 3. gracias
    e = v.escena('gracias',4.4,'negro',entra='barrido',**K); e.pinta(mundo(0,.3,40,.8),-9)
    n = e.actor('heroe',330,scale=.7,z=3,pose=dict(base='open',head=-4)); e.pinta(bufanda(n),2.9); g1 = e.actor('gris_b',890,face=-1,z=2); g2 = e.actor('gris_a',1030,face=-1,scale=.95,z=1)
    e.pinta(lambda c,t: vela(c,60,G-215,330,t,.62,luz=.9,textos=False),1)
    ho = dict(base='hold',lean=-4,head=4,hf=(120,110),hb=(105,115)); n.pose(.75,ho,.12).pose(1.25,dict(base='open',head=-6),.25).pose(1.95,ho,.12).pose(2.4,dict(base='open',head=-10),.3)
    def pilla(t0, t1, w, i):
        def f(c, t, n=n):
            if t0 <= t < t1+.45: J = n.joints(min(t,t1)); k = ramp(t,t1,t1+.4); x, y = J['hf'][0]+6, J['hf'][1]; papel(c,x+(130-x)*k,y+(G-330-y)*k-120*math.sin(math.pi*k),w,i,k*2,k,1.2-.35*k)
        e.pinta(f,4)
    tira(e,g1,n,.4,'FREAK',4,d=.4,g=.7,k=1.2); tira(e,g2,n,1.6,'STUPID',5,d=.4,g=.7,k=1.2); pilla(.8,1.25,'FREAK',4); pilla(2.0,2.4,'STUPID',5); g1.pose(2.7,dict(base='open',head=10),.3); g2.pose(2.8,'cover',.3)
    e.di(1.15,2.0,'THANK YOU.',n).di(2.45,3.4,'ANY MORE?',n).di(3.4,4.35,'...WHAT?',g1).cam0(560,910,.95).cam(2.3,570,930,1.05,1.6)
    # 4. los años: el globo crece
    XB = 1150
    for i, (ed, k0, sc, z, cy) in enumerate((('AGE 10',.34,.72,.92,930),('AGE 14',.55,.82,.72,760),('AGE 18',.78,.92,.56,520),('AGE 25',1.,.98,.47,330))):
        e = v.escena('anos%d'%i,1.2,'negro',entra='flash',**K); xb = 330+660*k0; e.pinta(mundo(0,.08+.12*(i%2),-300-520*i,.7+.1*i),-9); kk = lambda t, k0=k0: k0*(.86+.14*ramp(t,.35,.75))
        e.pinta(lambda c,t,kk=kk,xb=xb: aero(c,xb,G,kk(t),t,seed=0,hole=0,fuego=.25),0).pinta(lambda c,t,kk=kk,xb=xb,i=i: frente(c,xb,G,kk(t),t,(i > 1,i > 2)),.5)
        h = e.actor('heroe',xb-330*k0-190,scale=sc,z=3,pose=dict(base='reach',lean=20,head=-10,hf=(190,-60),hb=(170,-20))).pose(.75,dict(base='proud',head=-24),.25); e.pinta(bufanda(h),2.9)
        for j in range(4): a = e.actor(('gris_a','gris_b')[j%2],xb+420*k0+330+j*170,face=-1,z=1,tone=.9); tira(e,a,(xb+R0*k0*(.55-.25*j),G-(HC+HR+R0*(.9+.2*j))*k0),.12+.2*j,PAL[(i*4+j)%14],j,d=.42,g=.3,k=1.5)
        e.letrero(-1,2,ed,y=1560,size=100).cam0(xb-60,cy,z*.96).cam(0,xb-60,cy-15,z*1.02,1.2).son(.7,'golpe',.5+.12*i)
    # 5. el amigo
    e = v.escena('amigo',4.6,'negro',entra='negro',**K); e.pinta(mundo(0,.02,-1500,.95),-9); TC = 3.0; S0 = .40; cy1 = G-(HC+HR)-R0*1.12; cyf = G-R0*S0*.98; des = lambda t: ease(clamp((t-TC-.15)/1.35))
    def cuerpo(c, t):
        k = des(t); sy = 1+(S0-1)*k+.05*math.sin(t*17)*math.sin(math.pi*k); vela(c,XB+30*math.sin(t*11)*math.sin(math.pi*k)-120*k,cy1+(cyf-cy1)*k,R0,t,sy,hole=1 if t > TC else 0,rot=.10*math.sin(math.pi*k),fuego=.3*(1-k)); 
        if k < .5: c.set_line_width(8); c.set_source_rgba(.80,.64,.42,1-2*k); [(c.move_to(XB+a*318,G-HC),c.line_to(XB+b*160,cy1+R0*1.1+(cyf-cy1)*k),c.stroke()) for a, b in ((-1,-.95),(1,.95))]
    e.pinta(cuerpo,0).pinta(lambda c,t: frente(c,XB,G,1,t),-.5 if 0 else .4)
    h = e.actor('heroe',640,scale=.98,z=3,pose='proud').turn(1.0,-1).pose(1.1,dict(base='idle',head=8),.3).turn(TC+.1,1).pose(TC+.15,dict(base='cover',lean=-10,head=-30),.2).pose(3.9,'kneelcry',.5); e.pinta(bufanda(h),2.9)
    am = e.actor('heroe',40,scale=.98,z=2,pose=dict(base='idle',head=-4)); e.pinta(bufanda(am,'#3b82d6'),1.9); hx, hy = hueco(XB,cy1,R0,1); tira(e,am,(hx,hy),TC-.42,'GIVE UP',12,d=.42,k=2.2)
    def jir(c, t):
        u = t-TC; r = random.Random(3)
        if 0 < u < 1.5: [papel(c,hx+(r.random()-.5)*900*u,hy-(200+r.random()*500)*u+900*u*u,'',i,r.random()*6+u*5,1,.55) for i in range(14)]
    e.pinta(jir,5).di(.3,1.45,"YOU'LL FALL.",am).di(1.5,2.6,'YOU TOO?',h).son(TC,'crujido',1.3).son(TC+.05,'golpe',1.1).son(TC+.2,'whoosh',1.2).son(TC+1.4,'pum',1.1).tiembla(TC,40,.5).tiembla(TC+1.35,34,.5)
    e.cam0(430,560,.72).cam(1.3,360,700,.92,.8).cam(2.55,700,330,.50,.55).cam(3.7,720,640,.62,.9)
    # 6. ¿sirve el mío?
    HX, HY = 640, G-R0*S0*.98; hx0, hy0 = hueco(0,0,R0,S0); CX, CY = HX-hx0, HY
    e = v.escena('nina',5.2,'negro',entra='negro',**K); e.pinta(mundo(0,0,-520,.30),-9); e.lluvia = .8; e.pinta(lambda c,t: vela(c,CX,CY,R0,t,S0,hole=1,luz=.62),0)
    h = e.actor('heroe',250,scale=.98,z=3,pose='kneelcry').tears(0,3).pose(2.5,dict(base='kneel',head=14,hf=(80,210),hb=(60,210)),.5); e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b',1300,scale=.58,face=-1,z=3,pose=dict(base='hold',head=16)).move(.7,2.2,890).pose(2.9,dict(base='hold',head=-22,hf=(190,30),hb=(176,36)),.4).tears(1.2)
    def suyo(a): return lambda c, t: (lambda J: papel(c,(J['hf'][0]+J['hb'][0])/2,J['hf'][1]+10,'UGLY',2,.05*math.sin(t*2),ramp(t,2.6,3.1),1.02,1.12))(a.joints(t))
    e.pinta(suyo(n),4).di(3.0,5.1,'DO YOU NEED\nONE MORE?',n).cam0(300,1090,1.4).cam(.8,540,1010,1.08,1.3).cam(2.8,560,1060,1.3,1.); [e.son(q,'latido',1.) for q in (.5,1.5,2.6,3.6)]
    # 7. encaja
    e = v.escena('encaja',D-v.dur,'negro',**K); e.pinta(mundo(0,lambda t: .04*t,-520,lambda t: .30+.12*t),-9); e.lluvia = .35; TE = 1.75; sub = lambda t: S0+.62*ease(clamp((t-2.7)/1.9)); e.pinta(lambda c,t: vela(c,CX,G-R0*sub(t)*.98,R0,t,sub(t),hole=2 if t >= TE else 1,luz=.62+.36*ramp(t,TE,TE+.5),fuego=.45*ramp(t,2.6,3.6)),0)
    h = e.actor('heroe',250,scale=.98,z=3,pose=dict(base='kneel',head=14,hf=(80,210),hb=(60,210))).pose(.2,dict(base='kneel',lean=16,head=8,hf=(270,60),hb=(240,70)),.4).pose(1.1,dict(base='kneel',lean=26,head=0,hf=(260,30),hb=(230,50)),.4).pose(2.2,dict(base='kneel',lean=0,head=-10,hf=(120,150)),.4).pose(3.0,dict(base='proud',head=-26),.5); e.pinta(bufanda(h),2.9)
    n = e.actor('nina_b',890,scale=.58,face=-1,z=3,pose=dict(base='hold',head=-22,hf=(190,30),hb=(176,36))).pose(.9,dict(base='idle',head=-16),.4).pose(3.1,dict(base='proud',head=-34),.4)
    def pasa(c, t, h=h, n=n):
        if t >= TE: return
        a, b = n.joints(min(t,.6)), h.joints(t); k = ramp(t,.45,.8); x0, y0 = (a['hf'][0]+a['hb'][0])/2, a['hf'][1]+10; x, y = x0+(b['hf'][0]+30-x0)*k, y0+(b['hf'][1]-10-y0)*k; q = ramp(t,1.3,TE); papel(c,x+(HX-x)*q,y+(HY-y)*q,'UGLY',2,0,1,1.02,1.12)
    def brilla(c, t):
        u = t-TE
        if 0 < u < 1.2: c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(HX,HY,10,HX,HY,200+500*u); b = (1-u/1.2)*.8; g.add_color_stop_rgba(0,1,.9,.6,b); g.add_color_stop_rgba(1,1,.6,.2,0); c.set_source(g); c.arc(HX,HY,200+500*u,0,7); c.fill(); c.restore()
    e.pinta(pasa,4).pinta(brilla,4.2).di(1.95,3.1,'IT FITS.',h,size=80).son(TE,'golpe',.8).son(TE+.02,'cristal',1.).son(1.0,'latido',1.2).son(2.3,'latido',1.2).son(3.2,'latido',1.2).son(D-v.dur+4.2,'subida:1.4' if 0 else 'latido',.01).son(2.5,'subida:1.6',.9).cam0(560,1060,1.3).cam(.9,560,1050,1.5,.7).cam(2.6,470,820,.82,1.5)
    # 8. despega: lo que le tiran lo hace más grande
    X = 540; e = v.escena('sube',5.5,'negro',entra='flash',**K); H = lambda t: 60*t+150*t*t; osc = lambda t: 26*math.sin(t*1.5)
    e.pinta(mundo(H,lambda t: .14+.03*t,lambda t: -2700+H(t)*.42,lambda t: .8+.05*t),-9); Kg = lambda t: .84+.030*min(5,max(0,t-.2)); e.pinta(lambda c,t: aero(c,X+osc(t),G,Kg(t),t,hole=2,fuego=.75+.25*math.sin(t*5)),0)
    def dentro(e, sc=1., Y=lambda t: G-60, X_=X, look='heroe'):
        h = flota_y(e.actor(look,X_-110*sc,scale=.98*.62*sc,z=3),Y); return h
    h = dentro(e); h.pose(0,dict(base='clawup',head=-24),.2); e.pinta(bufanda(h),2.9); n = flota_y(e.actor('nina_b',X+130,scale=.45,z=3.2,pose=dict(base='cheer')),lambda t: G-100); e.pinta(lambda c,t: frente(c,X+osc(t)*.0+osc(t),G,Kg(t),t),5)
    for a in (h,n):
        J1 = a.joints; x_ = a.x if isinstance(getattr(a,'x',None),(int,float)) else None
    for j in range(10):
        a = e.actor(('gris_a','gris_b')[j%2],(-520+j*150 if j < 5 else 960+(j-5)*150),face=1 if j < 5 else -1,z=-1,tone=.85); flota_y(a,lambda t: G+H(t)); [a.pose(q+j*.07,dict(base='fist',lean=-12,hf=(-60,-200)),.12).pose(q+.2+j*.07,dict(base='yell',lean=14,hf=(150,-240)),.1) for q in (0,.8,1.6)]
    for i in range(13):
        tq = .35+i*.30; sx = -350 if i%2 else 1400; px_, py_ = X+(-1 if i%2 else 1)*(560-60*(i%4)), G-(HC+HR)-R0*(.5+.12*(i%7))
        def vu(c, t, i=i, tq=tq, sx=sx, px_=px_, py_=py_):
            u = (t-tq+.5)/.5
            if 0 < u < 1: y0 = G+H(tq-.5)-500; papel(c,sx+(px_-sx)*u,y0+(py_-y0)*u,PAL[i%14],i,u*6,u,1.7)
        e.pinta(vu,6).son(tq,'pum',.5)
    e.cam0(X,900,.62).cam(.1,X,360,.46,1.6).cam(2.2,X,300,.50,3.)
    # 9. pesa demasiado
    e = v.escena('peso',4.7,'negro',entra='negro',**K); T1, T2 = 2.35, 2.95; V9 = lambda t: 90*math.sin(min(t,2)*.9) if t < T1 else 0; H9 = lambda t: -170*min(t,T1)+0 if t < T1 else -400+520*(t-T1)**2.2
    def nub(c, t):
        g = cairo.LinearGradient(0,-1600,0,2400); q = ramp(t,3.2,4.7); g.add_color_stop_rgb(0,*mix((.16,.16,.30),(1,.78,.50),q)); g.add_color_stop_rgb(1,*mix((.06,.06,.13),(.55,.32,.40),q)); c.set_source(g); c.rectangle(-5000,-6000,10000,12000); c.fill()
        for j in range(9): y = (-2400+j*640+H9(t)*(1+.05*j))%5760-2700; puffs_l(c,y,40+j,mix((.12+.012*j,.12+.012*j,.23+.014*j),(.90,.58+.02*j,.50),q),t)
    def puffs_l(c, y, seed, col, t):
        r = random.Random(seed); g = cairo.LinearGradient(0,y-230,0,y+330); g.add_color_stop_rgb(0,*tuple(min(1,a*1.5) for a in col)); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.new_path()
        for i in range(26): c.new_sub_path(); c.arc(-2200+i*200+r.random()*120+t*(r.random()-.5)*50,y+r.random()*130,150+r.random()*130,0,2*math.pi)
        c.fill()
    e.pinta(nub,-9); Yb = lambda t: G+(70*t if t < T1 else 70*T1-(70*T1+0)*ease(clamp((t-T1)/1.2)))+8*math.sin(t*2)
    e.pinta(lambda c,t: aero(c,X,Yb(t),1,t,hole=2,fuego=.35+.20*math.sin(t*9)+.6*ramp(t,T2,T2+.5),luz=.8),0)
    h = dentro(e,Y=lambda t: Yb(t)-60); e.pinta(bufanda(h),2.9); n = flota_y(e.actor('nina_b',X+130,scale=.45,z=3.2,face=-1,pose=dict(base='idle',head=6)),lambda t: Yb(t)-100)
    h.pose(0,dict(base='clawup',head=-20),.2).pose(.9,dict(base='idle',head=20),.4).pose(T1-.4,dict(base='pull',lean=10,head=24,hf=(110,170)),.35).pose(T2-.2,dict(base='pull',lean=16,head=20,hf=(230,150)),.2).pose(T2+.4,dict(base='cheer',head=-26),.3); n.pose(T2+.4,'cheer',.3)
    def sac(c, t):
        cesta(c,X,Yb(t),1,luz=.85)
        for i, (s, m, tc) in enumerate((('FEAR',-1,T1),('ANGER',1,T2))): u = max(0,t-tc); saco(c,X+m*235,Yb(min(t,tc) if u else t)-HC+150+120*u+1700*u*u,s,1.05,.05*math.sin(t*1.6+i)+m*.5*u,None if u else 150)
    e.pinta(sac,5).di(.35,1.3,"WE'RE\nTOO HEAVY.",h).di(1.35,2.5,'LET IT GO.',n).son(T1,'crujido',.8).son(T2,'crujido',.8).son(T1+.05,'whoosh',.7).son(T2+.05,'whoosh',.9).son(T2+.1,'golpe',.7).son(3.3,'subida:1.3',.8).cam0(X,700,.70).cam(.9,X,1190,1.05,.9).cam(T2+.2,X,520,.52,1.1)
    # 10. arriba
    d5 = 4.1; e = v.escena('arriba',d5,'negro',entra='flash',**K); dd = lambda t: .10+.05*t; e.pinta(cima(dd,lambda t: 760-20*t),-9); Y10 = lambda t: G-120+2100*(1-ease(clamp((t+.35)/2.1)))+12*math.sin(t*1.3)
    e.pinta(lambda c,t: aero(c,X,Y10(t),1,t,hole=2,fuego=.6),0); h = dentro(e,Y=lambda t: Y10(t)-60); e.pinta(bufanda(h),2.9); n = flota_y(e.actor('nina_b',X+130,scale=.45,z=3.2,pose=dict(base='idle',head=-8)),lambda t: Y10(t)-100).turn(2.0,-1); h.pose(0,dict(base='proud',head=-8),.1).turn(0,1)
    e.pinta(lambda c,t: cesta(c,X,Y10(t),1),5).pinta(mar(dd),7).di(1.7,2.9,"SO WHAT'S\nUP HERE?",n).di(2.95,4.05,'US.',h,size=84).son(.1,'cristal',1.).son(.25,'whoosh',.9).cam0(X,560,.46).cam(1.2,X,930,.98,1.1)
    # 11. suben todos: aquí acaba
    e = v.escena('todos',56.4-v.dur,'negro',**K); F_ = 3.7; d11 = lambda t: .30+.62*ramp(t,.3,8.2); Y11 = lambda t: G-120-330*ease(t/6)+12*math.sin(t*1.3)
    e.pinta(cima(d11,lambda t: 680-160*ease(t/8)),-9).pinta(mar(d11,1560),7); e.pinta(lambda c,t: aero(c,X,Y11(t),1,t,hole=2,fuego=.6),0); h = dentro(e,Y=lambda t: Y11(t)-60); n = flota_y(e.actor('nina_b',X+130,scale=.45,z=3.2,pose=dict(base='idle',head=-8)),lambda t: Y11(t)-100)
    h.pose(0,dict(base='proud',head=-8),.1).pose(.7,dict(base='idle',head=16),.4).pose(F_,'cheer',.35); n.pose(.8,dict(base='idle',head=14),.3).pose(F_+.1,'cheer',.3); e.pinta(bufanda(h),2.9).pinta(lambda c,t: cesta(c,X,Y11(t),1),5)
    otros = [(-620,.62,.9,300),(1740,.66,1.5,150),(-1180,.50,2.1,-250),(2260,.52,2.4,-420),(-250,.40,2.9,-900),(1370,.42,3.1,-1000),(-820,.36,3.5,-1150),(1950,.34,3.8,-1300),(-1500,.40,4.0,-900),(2620,.40,4.2,-1050),(420,.26,4.4,-1750),(900,.24,4.7,-1900),(-420,.24,5.0,-1850),(1560,.24,5.2,-2000)]
    for i, (x, k, t0, yy) in enumerate(otros):
        Yo = lambda t, k=k, t0=t0, yy=yy, i=i: 2050+R0*k*2.9+(yy+R0*k*.9-2050-R0*k*2.9+500)*ease(clamp((t-t0+.6)/4.6))+10*math.sin(t*1.2+i)
        z = -3-i*.1; e.pinta(lambda c,t,x=x,k=k,Yo=Yo,i=i: Yo(t)-R0*k*3 < 2300 and aero(c,x,Yo(t),k,t,seed=i,tinte=TINTE[i%6],fuego=.5,textos=k > .3),z)
        a = flota_y(e.actor('heroe' if i == 0 else 'v%d'%(i%6),x-40*k,scale=.62*k*.98,z=z+.03,face=1 if x < X else -1,pose=dict(base='idle',head=-6)),lambda t,Yo=Yo,k=k: Yo(t)-60*k); a.pose(max(F_+.1,t0+1.6)+(i%3)*.12,('cheer','fist')[i%2],.3)
        if i == 0: e.pinta(bufanda(a,'#3b82d6'),z+.02)
        e.pinta(lambda c,t,x=x,k=k,Yo=Yo: Yo(t)-HC*k*1.3 < 1900 and cesta(c,x,Yo(t),k),z+.05); e.son(t0+.5,'cristal',.25)
    def chispas(c, t):
        r = random.Random(3); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(170):
            q = F_-.1+r.random()*4.4; u = t-q; x0, y0, vx, vy, z = -1500+r.random()*4100, 900+r.random()*700, (r.random()-.5)*220, 520+r.random()*700, 7+r.random()*10
            if u > 0: x, y = x0+vx*u, y0-vy*u+95*u*u; b = min(1,u*4)*max(0,1-u/4.5); g = cairo.RadialGradient(x,y,0,x,y,z*4); g.add_color_stop_rgba(0,1,.95,.75,b); g.add_color_stop_rgba(.3,1,.7,.3,.5*b); g.add_color_stop_rgba(1,1,.5,.1,0); c.set_source(g); c.new_path(); c.arc(x,y,z*4,0,7); c.fill()
        c.restore()
    e.pinta(chispas,8).di(1.2,2.7,'LOOK!',n).son(F_,'golpe',1.2).son(F_+.1,'publico',1.2).tiembla(F_,20,.5).cam0(X,930,.98).cam(.9,X+20,560,.44,2.4).cam(F_+.1,X+20,180,.335,3.8)
    return v
