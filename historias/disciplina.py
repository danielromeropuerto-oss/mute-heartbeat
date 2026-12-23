"""Disciplina sube la escalera. Distracción le pone cosas para frenarle. (acaba en lo más alto)"""
from motor import *
from extra import *
from luz import halo
from semilla import nube
LOOKS.update(dc=L(shirt='#2f86f6', pants='#1f2b47', shoe='#f1f1f5', hair='#2a2320'), di=L(shirt='#a13be0', pants='#33184d', shoe='#ff5fa8', skin='#e6d3f7', hands='#e6d3f7', hair='#ff4fa0', style='pinchos'),
  chica=L(coat='#e63a5f', shirt='#e63a5f', pants='#f0d9c8', shoe='#e63a5f', hair='#5c2b1a', extra=('liso',)), am1=L(shirt='#ff9a3c', pants='#3a3358', hair='#22202a', style='pinchos'), am2=L(shirt='#3cc98a', pants='#3a3358', hair='#6b3a1f', style='mono'))
G, PX, PY = 1420, 128, 82; NT = 64; XT = NT*PX; YT = G-NT*PY
V = lambda q, t: q(t) if callable(q) else q
esc = lambda x: G-min(NT,max(0,math.floor(x/PX)+1))*PY
ram = lambda x: G-min(NT,max(0,x/PX+.5))*PY
def E_(n): return (n+.5)*PX                                                        # x del centro del escalón n
def mundo(luz=.1, meta=.6):
    """escalera infinita; luz 0 noche .. 1 amanecer; meta = brillo de la cima"""
    def f(c, t):
        d, k = V(luz,t), V(meta,t); c.save(); x0, y0 = c.device_to_user(0,0); x1, y1 = c.device_to_user(1080,1920); W_, H_ = x1-x0, y1-y0
        g = cairo.LinearGradient(0,y0,0,y1)
        for s_, a, b in ((0,(.045,.05,.14),(.16,.24,.62)),(.45,(.08,.08,.21),(.66,.36,.62)),(.75,(.13,.11,.27),(1.,.56,.40)),(1,(.17,.13,.30),(1.,.80,.50))): g.add_color_stop_rgb(s_,*mix(a,b,d))
        c.set_source(g); c.rectangle(x0-400,y0-400,W_+800,H_+800); c.fill(); r = random.Random(5)
        for i in range(120): x, y = x0+((r.random()*W_*1.2-x0*.06) % (W_*1.2))-.1*W_, y0+((r.random()*H_-y0*.06) % H_); c.arc(x,y,1.5+r.random()*3,0,7); c.set_source_rgba(1,1,1,max(0,1-d*1.7)*(.3+.5*r.random())); c.fill()
        c.save(); c.set_operator(cairo.OPERATOR_ADD); lx, ly = min(XT+420,x1+60), max(YT-330,y0-40) if XT+420 > x1 else YT-330        # la luz de la cima, siempre arriba a la derecha
        for R, q in ((1500,.40),(560,.5)): g = cairo.RadialGradient(lx,ly,10,lx,ly,R); g.add_color_stop_rgba(0,1,.80,.42,q*k); g.add_color_stop_rgba(.4,1,.6,.25,q*k*.33); g.add_color_stop_rgba(1,1,.5,.2,0); c.set_source(g); c.arc(lx,ly,R,0,7); c.fill()
        for i in range(16): a = i*.3927+t*.05; g = cairo.RadialGradient(lx,ly,70,lx,ly,2500); g.add_color_stop_rgba(0,1,.85,.5,.17*k); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(lx,ly); c.line_to(lx+2500*math.cos(a-.08),ly+2500*math.sin(a-.08)); c.line_to(lx+2500*math.cos(a+.08),ly+2500*math.sin(a+.08)); c.close_path(); c.set_source(g); c.fill()
        c.restore()
        if d > .55 and XT-2500 < x1: c.arc(XT+420,YT-330,170,0,7); c.set_source_rgba(1,.96,.78,ramp(d,.55,.8)); c.fill()
        n0, n1 = int(x0/PX)-2, int(x1/PX)+2; lim = lambda n: G-max(0,min(NT,n+1))*PY; xe = lambda n: n*PX; fin = min(n1,NT+9)
        c.new_path(); c.move_to(xe(n0),y1+300)
        for n in range(n0,fin+1): c.line_to(xe(n),lim(n)); c.line_to(xe(n+1),lim(n))
        c.line_to(xe(fin+1),y1+300); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(0,0,PX*5,PY*5*1.56); q0, q1 = mix((.20,.19,.36),(.62,.40,.48),d), mix((.10,.09,.21),(.36,.22,.36),d); yc = lim((n0+n1)//2); g = cairo.LinearGradient(0,yc-300,260,yc+1500); g.add_color_stop_rgb(0,*q0); g.add_color_stop_rgb(1,*q1); c.set_source(g); c.fill()
        for n in range(max(0,n0),fin+1):
            y = lim(n); c.rectangle(xe(n)+5,y+4,PX-6 if n < NT else PX,20); c.set_source_rgb(*mix((.42,.42,.68),(1.,.78,.58),d)); c.fill()
            if n < NT: c.rectangle(xe(n)+6,y+24,13,PY-20); c.set_source_rgba(1,1,1,.07); c.fill(); c.move_to(xe(n),y+PY); c.line_to(xe(n),y1+300); c.set_source_rgba(0,0,.04,.20); c.set_line_width(5); c.stroke()
            if n%2 == 0 and n < NT and not MUDO: E.rotulo(c,str(n+1),xe(n)+PX/2,y+64,27,mix((.62,.62,.90),(1,.94,.84),d),.75)
        c.restore()
    return f
def sobre(a, si=lambda t: 1, txt='', col='#2f86f6', dy=165):
    """cartelito con el nombre encima de la cabeza"""
    def f(c, t):
        k = V(si,t)
        if k <= .02 or MUDO: return
        J = a.joints(t); x, y = J['head'][0], J['head'][1]-dy*max(.6,a.scale); c.save(); c.translate(x,y); c.scale(k,k); c.select_font_face('Inter ExtraBold',0,1); c.set_font_size(48); w = c.text_extents(txt).width/2+30; c.new_path(); c.arc(w-26,-14,40,-math.pi/2,math.pi/2); c.arc(-w+26,-14,40,math.pi/2,1.5*math.pi); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(*hexc(col)); c.fill(); E.rotulo(c,txt,0,3,48); c.restore()
    return f
def rr(c, x, y, w, h, r, q, lw=14): c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(lw); c.stroke_preserve(); c.set_source_rgb(*q); c.fill()
# --- las distracciones: todas dibujadas con el centro de la base en 0,0 ---
def o_movil(c, t):
    halo(c,0,-150,260,.45); rr(c,-78,-300,156,300,24,(.09,.09,.13)); rr(c,-64,-280,128,254,12,(.30,.52,1.),2)
    for i in range(4): rr(c,-50+(i%2)*56,-190+(i//2)*62,44,44,11,((1,.35,.45),(1,.80,.25),(.35,.88,.55),(.85,.45,1))[i],1)
    b = abs(math.sin(t*7)); rr(c,-52,-262,104,46,12,(1,1,1),1); c.arc(62,-292,27+5*b,0,7); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1,.2,.28); c.fill(); E.rotulo(c,'99',62,-281,29) if not MUDO else None
    corazon(c,-30,-237,13,(1,.25,.4)); c.rectangle(-6,-246,44,7); c.set_source_rgb(.6,.6,.7); c.fill(); c.rectangle(-6,-233,30,7); c.fill()
def o_cama(c, t):
    rr(c,-190,-150,26,150,8,(.55,.36,.22)); rr(c,170,-90,24,90,8,(.55,.36,.22)); rr(c,-172,-78,350,48,12,(.92,.92,.97)); rr(c,-60,-112,238,72,24,(.45,.52,.92)); rr(c,-160,-116,96,46,20,(1,1,1))
    if not MUDO:
        for i in range(3): u = (t*.7+i*.33)%1; E.rotulo(c,'Z',-90+70*u+i*8,-150-130*u,34+36*u,(.85,.9,1),1-u)
def o_comida(c, t):
    for y, h, q, w in ((-62,62,(.88,.60,.28),240),(-86,26,(.42,.78,.32),262),(-118,36,(.46,.26,.16),244),(-138,22,(1.,.80,.25),256)): rr(c,-w/2,y,w,h,min(h/2-1,20),q,11)
    c.new_path(); c.move_to(-122,-136); c.curve_to(-116,-250,116,-250,122,-136); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(.93,.65,.30); c.fill()
    for i in range(7): c.arc(-70+i*23,-180-22*math.sin(i*.52),5,0,7); c.set_source_rgb(1,.95,.78); c.fill()
def o_mando(c, t):
    rr(c,-150,-300,300,190,18,(.10,.10,.15)); q = .5+.5*math.sin(t*9); rr(c,-134,-284,268,158,8,(.15+.2*q,.75-.2*q,.55+.3*q),2); c.rectangle(-60,-205,34,34); c.set_source_rgb(1,.85,.3); c.fill(); c.arc(50,-190-30*abs(math.sin(t*5)),22,0,7); c.set_source_rgb(1,.3,.45); c.fill(); rr(c,-18,-112,36,40,4,(.2,.2,.26)); rr(c,-108,-74,216,74,34,(.93,.93,.97)); c.arc(-60,-37,17,0,7); c.set_source_rgb(.25,.25,.32); c.fill()
    for i, qq in enumerate(((1,.3,.4),(.3,.7,1))): c.arc(48+i*32,-44+i*14,12,0,7); c.set_source_rgb(*qq); c.fill()
OBJ = (o_movil,o_cama,o_comida,o_mando)
def pon(o, x, y, s=1., rot=0.):
    def f(c, t):
        k = V(s,t)
        if k <= .01: return
        c.save(); c.translate(V(x,t),V(y,t)); c.rotate(V(rot,t)); c.scale(k,k); o(c,t); c.restore()
    return f
def nace(t0): return lambda t: (lambda u: 0 if u <= 0 else 1+.35*math.sin(u*14)*math.exp(-u*7) if u > .12 else u/.12)(t-t0)
def anda(a): a.yf, a.pisa = ram, esc; a.steps = lambda: []; return a
def quieto(a): a.yf = lambda x: esc(x); a.pisa = esc; a.steps = lambda: []; return a
def cadena(P, holg=lambda t: 60, si=lambda t: 1):
    """cuerda entre P(t)=(x0,y0,x1,y1)"""
    def f(c, t):
        if not si(t): return
        x0, y0, x1, y1 = P(t); h = V(holg,t); c.set_line_cap(1)
        for w, q in ((25,LINE),(14,(.80,.45,.95)),(5,(.95,.75,1.))): c.set_line_width(w); c.set_source_rgb(*q); c.move_to(x0,y0); c.curve_to(x0+(x1-x0)*.3,y0+(y1-y0)*.3+h,x0+(x1-x0)*.7,y0+(y1-y0)*.7+h,x1,y1); c.stroke()
    return f
def cy(x, z, H=900, M=280): return ram(x)-H-M+960/z
def video():
    D = 33.65
    v = Video('14_disciplina', dict(titulo='Discipline vs Distraction. Only one reaches the top 🪜', descripcion='Distraction only grows when you feed it.\n\n#shorts #discipline #motivation #animation #stickman', etiquetas=['discipline','motivation','focus','distraction','mindset','self improvement','stickman animation'], comentario='What is YOUR biggest distraction? 👇'),
        dict(seed=121, tono=45, bpm=110, plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False); SEN = dict(base='idle',lean=-6,head=4,hf=(130,60),hb=(-120,140))
    # 1. los dos
    e = v.escena('dos', 5.0, 'negro', **K); e.pinta(mundo(.05,.8),-9); h = anda(e.actor('dc', -150, scale=.90, z=3)).move(-.3,1.5,E_(1)).pose(1.6,dict(base='proud',head=-18),.35).move(3.9,5.0,E_(3)); h.pose(3.8,'idle',.2)
    q = quieto(e.actor('di', E_(6), face=-1, scale=1.05, z=2, pose=SEN)); q.pose(2.6,dict(base='wave',hf=(140,-190)),.25)
    e.pinta(sobre(h,lambda t: ramp(t,.35,.6)*(1-ramp(t,3.6,3.8)),'DISCIPLINE'),7).pinta(sobre(q,lambda t: ramp(t,2.0,2.25),'DISTRACTION','#a13be0'),7).son(.4,'pum',.7).son(2.0,'pum',.7)
    e.cam0(120,cy(120,1.0),1.0).cam(1.4,440,cy(E_(6),.82,1000,330),.82,.9).cam(3.6,560,cy(E_(6),.86,1000,330),.86,1.2)
    # 2. el móvil: cae en la trampa
    e = v.escena('movil', 5.2, 'negro', entra='barrido', **K); e.pinta(mundo(.05,.7),-9); xs = E_(8); h = anda(e.actor('dc', E_(4), scale=.90, z=3)).move(-.4,.7,E_(6)).pose(.8,dict(base='idle',head=14),.3); q = quieto(e.actor('di', E_(10), face=-1, scale=1.05, z=1.5, pose=dict(base='give',hf=(200,150),lean=12))).pose(.9,SEN,.4).pose(2.6,'laugh',.3).shake(2.6,4.0,6)
    e.pinta(pon(o_movil,lambda t, h=h, xs=xs: xs+(h.joints(2.5)['hf'][0]+14-xs)*ramp(t,1.5,1.9) if t < 3.95 else h.joints(3.95)['hf'][0]+14-900*(t-3.95),lambda t, h=h, xs=xs: esc(xs)+(h.joints(2.5)['hf'][1]+80-esc(xs))*ramp(t,1.5,1.9) if t < 3.95 else h.joints(2.5)['hf'][1]+80-500*(t-3.95)+1500*(t-3.95)**2,lambda t: nace(.45)(t)*(1-.38*ramp(t,1.5,1.9)),lambda t: 0 if t < 3.95 else -(t-3.95)*8),4)
    h.pose(1.4,dict(base='reach',hf=(200,90)),.25).pose(1.85,dict(base='idle',lean=12,head=30,hf=(150,60),hb=(140,90)),.3).pose(3.6,dict(base='idle',head=0,hf=(150,60)),.2).pose(3.88,dict(base='yell',hf=(-160,-120),lean=-10,head=-6),.12).pose(4.3,'proud',.3)
    e.di(.8,1.9,'JUST 5 MINUTES.',q).letrero(2.15,3.55,'3 HOURS LATER',y=300,size=104).di(4.05,5.15,'NO MORE.',h).son(.5,'cristal',.7).son(1.0,'cristal',.4).son(1.3,'cristal',.4).son(3.9,'whoosh',.9)
    e.cam0(E_(7.9),cy(E_(10),.84,1000),.84).cam(1.95,E_(6.6),cy(E_(6),1.18),1.18,.9).cam(3.7,E_(6.6),cy(E_(6),1.0),1.0,.5)
    # 3. rápidas: cama, hamburguesa, videojuego
    for i, (ob, txt, n) in enumerate(((o_cama,'SLEEP IN.',14),(o_comida,'EAT.',20),(o_mando,'ONE MORE GAME.',26))):
        e = v.escena('cosa%d'%i, 1.6, 'negro', entra='flash', **K); e.pinta(mundo(.06+.03*i,.75),-9); x = E_(n)
        h = anda(e.actor('dc', x-2.6*PX, scale=.90, z=3)).move(-.3,.5,x-1.75*PX,'run').move(.5,1.05,x+1.9*PX,None).move(1.05,1.7,x+3.5*PX,'run').pose(.45,dict(base='idle',lean=18,ff=(180,150),fb=(-190,110),hf=(150,-120),hb=(-140,-20)),.12).pose(1.0,'idle',.12); y0 = h.yf; h.yf = lambda z_, x=x: ram(z_)-330*max(0,1-((z_-x-.05*PX)/(1.85*PX))**2); h.pisa = None if 0 else (lambda z_, x=x: esc(z_) if abs(z_-x) > 1.95*PX else h_y(z_,x)); 
        q = quieto(e.actor('di', x+4.6*PX, face=-1, scale=1.0-.05*i, z=1.5, pose=dict(base='give',hf=(210,120),lean=14))).pose(.95,dict(base='cover',head=-6),.2)
        e.pinta(pon(ob,x,esc(x),nace(.06)),2).di(.05,1.05,txt,q).son(.1,'pum',.6).son(.55,'whoosh',.7).cam0(x+90,cy(x+4.6*PX,.76,960),.76).cam(0,x+170,cy(x+4.6*PX,.79,960),.79,1.6)
    # 4. ella... con hilos
    e = v.escena('ella', 5.2, 'negro', entra='barrido', **K); e.pinta(mundo(.14,.7),-9); x = E_(33); h = anda(e.actor('dc', x-5*PX, scale=.90, z=3)).move(-.4,.7,x-2.2*PX).pose(.8,dict(base='idle',head=-2),.3).pose(3.0,dict(base='idle',head=-24),.3).pose(3.7,dict(base='proud',head=-4),.3).move(4.3,5.3,x+.2*PX)
    g = quieto(e.actor('chica', x, face=-1, scale=.84, z=2, pose=dict(base='wave',hf=(130,-150),hb=(-60,200)))).pose(1.6,dict(base='give',hf=(180,100)),.4); g.pose(4.0,dict(base='sad',lean=24,head=40,hf=(60,290),hb=(20,290)),.3); q = quieto(e.actor('di', x+3.3*PX, face=-1, scale=1.0, z=1.2, pose=dict(base='idle',hf=(200,-190),hb=(120,-200),lean=10)))
    def hilos(c, t, g=g, q=q):
        k = ramp(t,2.6,3.0)
        if k <= 0: return
        A, B = g.joints(t), q.joints(t); hx, hy = B['hf'][0]-30, B['hf'][1]; c.set_line_cap(1)
        for w, cc in ((22,LINE),(11,(.78,.55,.34))): c.set_line_width(w); c.set_source_rgba(*cc,k); c.move_to(hx-90,hy+16); c.line_to(hx+60,hy-16); c.stroke()
        for j, p in enumerate(('head','hf','hb')): c.set_line_width(5); c.set_source_rgba(1,.75,1,.9*k); c.move_to(hx-80+j*62,hy+12-j*12); c.line_to(A[p][0],A[p][1]-(70*A['k'] if p == 'head' else 0)+(260*ramp(t,3.95,4.0) if 0 else 0)); c.stroke()
    def amor(c, t, h=h):
        for i in range(6):
            u = (t*.55+i*.167)%1; k = ramp(t,.8,1.2)*(1-ramp(t,2.6,3.0)); J = h.joints(t)
            if k > 0: r_ = (13+12*u)*k; corazon(c,J['head'][0]+80*math.sin(i*2.2+t),J['head'][1]-90-190*u,r_+5,LINE); corazon(c,J['head'][0]+80*math.sin(i*2.2+t),J['head'][1]-90-190*u,r_,(1,.30,.46))
    def melena(c, t, g=g):
        J = g.joints(t); k, d = J['k'], J['f']; x_, y_ = J['head']; c.set_line_cap(1); c.set_line_join(1)
        for w, cc in ((74,LINE),(58,(.36,.17,.10))): c.set_line_width(w*k); c.set_source_rgb(*cc); c.move_to(x_-46*k*d,y_-34*k); c.curve_to(x_-96*k*d,y_+20*k,x_-70*k*d,y_+90*k,x_-104*k*d,y_+190*k+8*math.sin(t*3)); c.stroke()
    e.pinta(melena,1.95).pinta(hilos,4).pinta(amor,6).di(1.2,2.55,'STAY WITH ME.',g).di(3.45,4.9,'NICE TRY.',h).son(1.,'latido',.8).son(2.7,'cristal',.9).son(3.95,'golpe',.4)
    e.cam0(x-190,cy(x,1.32,800),1.32).cam(2.4,x+90,cy(x+3.3*PX,.82,1040),.82,.7).cam(4.2,x,cy(x+1*PX,.9,1000),.9,.9)
    # 5. la cuerda: todo a la vez
    e = v.escena('cuerda', 24.8-v.dur, 'negro', entra='flash', **K); e.pinta(mundo(.08,.55),-9); x = E_(40); TT = e.dur; h = anda(e.actor('dc', x, scale=.90, z=3, pose=dict(base='carry',lean=34,head=6,hf=(120,150),hb=(-90,200)))).move(-.2,TT,x+1.5*PX); q = quieto(e.actor('di', x-4.9*PX, scale=1.32, z=2, pose=dict(base='pull',lean=-26,hip=.92,hf=(210,40),hb=(170,60),ff=(130,0),fb=(-40,0)))).shake(0,9,8)
    e.pinta(cadena(lambda t,h=h,q=q: (*q.joints(t)['hf'],h.joints(t)['hip'][0],h.joints(t)['hip'][1]-60),14),4)
    for j, ob in enumerate(OBJ): e.pinta(pon(ob,(lambda t,h=h,q=q,j=j: q.joints(t)['hf'][0]+(h.joints(t)['hip'][0]-q.joints(t)['hf'][0])*(.13+.22*j)),(lambda t,h=h,q=q,j=j: q.joints(t)['hf'][1]+(h.joints(t)['hip'][1]-60-q.joints(t)['hf'][1])*(.13+.22*j)+125),.50,(lambda t,j=j: .12*math.sin(t*5+j))),5)
    e.di(.25,TT-.1,'COME BACK!',q,size=66).son(.0,'golpe',.7).cam0(x-2.0*PX,cy(x-PX,.72,1120),.72).cam(0,x-1.8*PX,cy(x-PX,.76,1120),.76,TT)
    # 6. abajo
    e = v.escena('cae', 5.0, 'negro', entra='negro', **K); e.pinta(mundo(.0,.22),-9); e.lluvia = 0; x = E_(38); h = anda(e.actor('dc', x+2.4*PX, scale=.90, z=3, pose=dict(base='hit'))).move(0,.7,x,None).pose(.35,'fall',.3).pose(1.2,dict(base='kneel',lean=30,head=34),.4).pose(3.4,dict(base='kneel',lean=14,head=-22),.5).tears(1.4,3.4); q = quieto(e.actor('di', x-3.1*PX, scale=1.42, z=2, pose=SEN)).pose(1.0,dict(base='give',lean=22,head=14,hf=(170,160)),.4)
    P6 = lambda t, h=h, q=q: (*q.joints(t)['hb'],h.joints(t)['hip'][0],h.joints(t)['hip'][1]-60)
    e.pinta(cadena(P6,130),1.9).di(1.1,3.1,"YOU'RE TIRED.\nSTAY WITH ME.",q).son(.45,'golpe',.9).tiembla(.45,20,.3).son(1.5,'latido',1.).son(2.5,'latido',1.).son(3.5,'latido',1.).cam0(x-.6*PX,cy(x-3*PX,.80,1400),.80).cam(.9,x-1.3*PX,cy(x-3*PX,.84,1420,260),.84,1.2).cam(3.2,x+190,cy(x,1.35,700,330),1.35,1.1)
    # 7. la cuerda se tensa... y rompe en el golpe
    e = v.escena('tensa', D-v.dur, 'negro', **K); T = e.dur; e.pinta(mundo(lambda t: .02*t,lambda t: .25+.16*t),-9); h = anda(e.actor('dc', x, scale=.90, z=3, pose=dict(base='kneel',lean=14,head=-22))).pose(.4,dict(base='idle',lean=6,head=0,hf=(60,240)),.6).pose(1.9,dict(base='pull',lean=40,hip=.93,head=-20,hf=(130,170),hb=(-120,170),ff=(140,0),fb=(-130,0)),.4).move(1.9,T,x+.75*PX,None).shake(2.0,9,7)
    q = quieto(e.actor('di', x-3.1*PX, scale=1.36, z=2, pose=dict(base='give',lean=16,hf=(170,160)))).pose(1.9,dict(base='pull',lean=-30,hip=.9,hf=(210,40),hb=(170,60),ff=(150,0),fb=(-30,0)),.35).shake(2.,9,8)
    e.pinta(cadena(lambda t, h=h, q=q: (*q.joints(t)['hf'],h.joints(t)['hip'][0],h.joints(t)['hip'][1]-60),lambda t: 130*(1-ramp(t,1.6,2.1))+7*math.sin(t*60)*ramp(t,2.,3.)),4)
    e.di(.55,1.85,'NOT TODAY.',h,size=66).son(.3,'latido',1.1).son(1.2,'latido',1.1).son(2.1,'crujido',.6).son(2.8,'crujido',.8).son(T-1.5,'subida:1.4',1.).cam0(x+190,cy(x,1.3,860,330),1.3).cam(1.75,x-1.5*PX,cy(x-3*PX,.82,1250),.82,.5).cam(2.5,x-1.4*PX,cy(x-3*PX,.88,1230,200),.88,1.3)
    # 8. libre: sube y nada le frena
    e = v.escena('libre', 5.2, 'negro', entra='flash', **K); e.pinta(mundo(lambda t: .08+.05*t,lambda t: .75+.05*t),-9); VX = 520; h = anda(e.actor('dc', x+.75*PX, scale=.90, z=3)).move(0,5.2,x+.75*PX+VX*5.2,'run'); hx = lambda t: x+.75*PX+VX*t
    q = quieto(e.actor('di', x-3.1*PX, scale=1.36, z=2, pose=dict(base='hit',lean=-34,hf=(200,-140),hb=(-150,-160)))).pose(.4,dict(base='sit',lean=-20,hip=.2),.3)
    def trozos(c, t):
        r = random.Random(2)
        for i in range(16): vx, vy = (r.random()-.6)*900, 300+r.random()*700; X, Y = x-60+vx*t, ram(x)-430-vy*t+1100*t*t; c.save(); c.translate(X,Y); c.rotate(t*9+i); c.set_line_cap(1); [(c.set_line_width(w), c.set_source_rgb(*k), c.move_to(-26,0), c.line_to(26,0), c.stroke()) for w, k in ((24,LINE),(13,(.80,.45,.95)))]; c.restore()
    e.pinta(trozos,6)
    for i in range(8):                                                             # se los tira y los revienta
        th = .75+i*.56; ob = OBJ[i%4]
        def lanza(c, t, th=th, ob=ob, i=i):
            u = t-th
            if -.55 < u < 0: k = 1+u/.55; X = hx(th)+130+(1-k)*620; Y = ram(hx(th)+60)-330-(1-k)*520-120*math.sin(math.pi*k); pon(ob,X,Y+90,.62,(1-k)*5)(c,t)
            elif 0 <= u < .8:
                r = random.Random(i); X, Y = hx(th)+130, ram(hx(th)+60)-380; q_ = ((.30,.52,1.),(.45,.52,.92),(.93,.65,.30),(.2,.8,.6))[i%4]
                for m in range(13): a = r.random()*6.28; vv = 300+r.random()*700; s_ = (14+r.random()*22)*(1-u/.8); c.save(); c.translate(X+math.cos(a)*vv*u,Y+math.sin(a)*vv*u+700*u*u); c.rotate(u*9+m); c.rectangle(-s_,-s_,2*s_,2*s_); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*(q_ if m%3 else (1,1,1))); c.fill(); c.restore()
        e.pinta(lanza,5).son(th,'golpe',.42)
    e.son(0,'golpe',1.4).son(.05,'crujido',1.).tiembla(0,40,.6).cam0(x-40,cy(x,.88,1150),.88)
    for i in range(20): p = i*.27; e.cam(p,hx(p+.3)+110,cy(hx(p+.3)+110,.84,1060),.84,.3)
    # 9. ya no crece
    e = v.escena('chico', 4.9, 'negro', **K); e.pinta(mundo(.38,.85),-9); x9 = E_(57); h = anda(e.actor('dc', x9-2.2*PX, scale=.90, z=3)).move(-.3,.6,x9).turn(.95,-1).pose(1.0,dict(base='idle',head=26),.3).pose(2.6,dict(base='proud',head=22),.3); q = quieto(e.actor('di', x9-5.2*PX, scale=.34, z=4)).move(-.2,1.1,x9-2.0*PX,'run').pose(1.15,dict(base='open',head=-36),.25); q.yf, q.pisa = ram, esc
    q.pose(3.2,dict(base='cover',head=10),.3); s0 = q.joints
    e.di(1.0,2.45,"WHY AM I\nSO SMALL?",q,size=50).di(2.65,4.8,'I STOPPED\nFEEDING YOU.',h,size=62).son(1.0,'cristal',.6).son(2.6,'latido',.9).cam0(x9-60,cy(x9,.95),.95).cam(.9,x9-1.2*PX,cy(x9,1.12),1.12,.9).cam(2.6,x9-.9*PX,cy(x9,1.22,900,270),1.22,1.)
    # 10. últimos escalones
    e = v.escena('ultimos', 47.45-v.dur, 'negro', entra='barrido', **K); T = e.dur; x10 = E_(57.5); xf = E_(64.2); hx2 = lambda t: x10+(xf-x10)*min(1,max(0,t/T)); e.pinta(mundo(lambda t: .42+.05*t,lambda t: .9),-9); h = anda(e.actor('dc', x10, scale=.90, z=3)).move(0,T,xf,'run'); L10 = lambda c, t: [nube(c,x10-500+i*420-t*60,ram(x10+i*300)+360+90*(i%2),1.1,.92,(1.,.84,.80)) for i in range(7)]
    e.pinta(L10,6).son(.0,'whoosh',.7).cam0(x10+90,cy(x10,.86,1000),.86)
    for i in range(int(T/.27)): p = i*.27; e.cam(p,hx2(p+.3)+90,cy(hx2(p+.3)+60,.86,1000),.86,.3)
    # 11. la cima: aquí acaba
    e = v.escena('cima', 56.4-v.dur, 'negro', **K); F_ = 3.45; XF = XT+2.6*PX; e.pinta(mundo(lambda t: .55+.40*ramp(t,.2,8.),lambda t: .75+.25*ramp(t,F_,8.5)),-9)
    h = anda(e.actor('dc', E_(64.2), scale=.98, z=3)).move(-.2,1.3,XF).pose(1.4,dict(base='idle',head=-12,lean=8),.3).pose(2.0,dict(base='open',head=-20,lean=-6),.6).pose(F_,'cheer',.25)
    def mar(c, t):
        for j in range(4):
            r = random.Random(60+j); q_ = mix((1.,.60,.52),(1,.95,.88),j/3)
            for i in range(22): nube(c,XT-2300+i*290+r.random()*110-t*(10+8*j),YT+620+j*150+r.random()*60,1.2+r.random()*.5,1,q_)
            c.rectangle(XT-5000,YT+700+j*150,11000,3000); c.set_source_rgb(*q_); c.fill()
    def bandera(c, t):
        k = ramp(t,F_-.05,F_+.35)
        if k <= 0: return
        X = XT+4.6*PX; Y = YT; H_ = 640*k; c.set_line_cap(1)
        for w, q_ in ((30,LINE),(15,(.95,.90,.80))): c.set_line_width(w); c.set_source_rgb(*q_); c.move_to(X,Y); c.line_to(X,Y-H_); c.stroke()
        P = [(X+i*36,Y-H_+(6+i*3.2)*math.sin(t*6.5-i*.75)*k) for i in range(11)]; c.new_path(); [c.line_to(*p) for p in P]; [c.line_to(p[0],p[1]+210*k) for p in reversed(P)]; c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(16); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*hexc('#2f86f6')); c.fill()
    def confeti(c, t):
        r = random.Random(3); CC = ((1.,.80,.30),(.30,.62,1.),(1.,.42,.50),(1.,.97,.88))
        for i in range(150):
            u = t-(F_+r.random()*4.2); a = -math.pi*(.12+.76*r.random()); vv, z = 500+r.random()*900, 9+r.random()*12; s_ = -1 if i%2 else 1; r2 = r.random()
            if u > 0: X, Y = XF+60+s_*r2*560+math.cos(a)*vv*.45*u, YT-120+math.sin(a)*vv*u*.95+430*u*u; c.save(); c.translate(X,Y); c.rotate(u*4+i); c.scale(1,.3+.7*abs(math.sin(u*6+i))); c.rectangle(-z,-z*.6,2*z,1.2*z); c.restore(); c.set_source_rgb(*CC[i%4]); c.fill()
    e.pinta(mar,-8.5).pinta(lambda c,t: mundo_solo(c,t,e),-8).pinta(bandera,2).pinta(confeti,8)
    e.letrero(F_+.8,20,'DISCIPLINE\nWINS.',y=1500,size=126).son(F_,'golpe',1.4).son(F_+.05,'cristal',1.1).son(F_+.1,'publico',1.1).tiembla(F_,26,.5)
    e.cam0(XT+90,cy(XT,.90,1000),.90).cam(0,XF+60,cy(XT,1.0,1000,330),1.0,1.8).cam(F_-.2,XF+90,YT-290,.86,.5).cam(F_+.4,XF+60,YT-230,.70,4.7)
    return v
def h_y(z_, x): return ram(z_)-330*max(0,1-((z_-x-.05*PX)/(1.85*PX))**2)
def mundo_solo(c, t, e):
    """solo la piedra de la cima, por delante de las nubes"""
    d = .55+.40*ramp(t,.2,8.); c.save(); x0, _ = c.device_to_user(0,0); n0 = int(x0/PX)-3; c.new_path(); lim = lambda n: G-max(0,min(NT,n+1))*PY; c.move_to(n0*PX,YT+4000)
    for n in range(n0,NT+8): c.line_to(n*PX,lim(n)); c.line_to((n+1)*PX,lim(n))
    X = (NT+8)*PX; c.line_to(X+20,YT+90); c.line_to(X-30,YT+260); c.line_to(X+30,YT+700); c.line_to(X+60,YT+4000); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(XT,YT,XT+200,YT+1500); g.add_color_stop_rgb(0,*mix((.20,.19,.36),(.62,.40,.48),d)); g.add_color_stop_rgb(1,*mix((.10,.09,.21),(.36,.22,.36),d)); c.set_source(g); c.fill()
    for n in range(n0,NT+8):
        c.rectangle(n*PX+5,lim(n)+4,PX-6 if n < NT else PX,20); c.set_source_rgb(*mix((.42,.42,.68),(1.,.78,.58),d)); c.fill()
        if n < NT and n%2 == 0 and not MUDO: E.rotulo(c,str(n+1),n*PX+PX/2,lim(n)+64,27,(1,.94,.84),.75)
        if n < NT: c.move_to(n*PX,lim(n)+PY); c.line_to(n*PX,YT+4000); c.set_source_rgba(0,0,.04,.20); c.set_line_width(5); c.stroke()
    c.restore()
