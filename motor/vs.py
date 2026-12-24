"""Motor del formato 'X vs Y vs Z': monigotes blancos sobre negro, brillo rojo y contador."""
import math, random, numpy as np, cv2, cairo
from motor import WW, HH, CANAL, VIG, GRANO, GR0, FPS
from figuras import ease, ramp, clamp, ease_out_back
W2 = (.97,.97,.95); ROJO = (1.,.13,.10)
def lp(a, b, k): return a+(b-a)*k
def stair(p, q=.55): f = math.floor(p); return f+ease((p-f-q)/(1-q))
def ik(a, b, l1, l2, fuera):
    """codo/rodilla: elige la solución más hacia 'fuera' (dx,dy)"""
    dx, dy = b[0]-a[0], b[1]-a[1]; d = max(1e-3,math.hypot(dx,dy)); m = l1+l2-.5
    if d > m: b = (a[0]+dx*m/d,a[1]+dy*m/d); dx, dy = b[0]-a[0], b[1]-a[1]; d = m
    k = (l1*l1-l2*l2+d*d)/(2*d); h = math.sqrt(max(0,l1*l1-k*k)); px, py = a[0]+dx*k/d, a[1]+dy*k/d; s = [(px-dy*h/d*q,py+dx*h/d*q) for q in (1,-1)]
    return max(s,key=lambda p: p[0]*fuera[0]+p[1]*fuera[1]), b
# pose: puntos desde la cadera, y hacia arriba. T=torso 165, brazo 2x122, pierna 2x132
def P(hl, hr, fl, fr, lean=0., head=0., dy=0., kn=(1.,.25), rot=0., lado=0.): return dict(lado=lado,hl=hl,hr=hr,fl=fl,fr=fr,lean=lean,head=head,dy=dy,kx=kn[0],ky=kn[1],rot=rot)
def mezcla(a, b, k): return {q: tuple(lp(x,y,k) for x, y in zip(a[q],b[q])) if isinstance(a[q],tuple) else lp(a[q],b[q],k) for q in a}
def de_pie(t=0, head=0.): b = math.sin(t*2.1)*3; return P((-62,-28+b),(62,-28+b),(-38,-258),(38,-258),0,head,b*.4)
def sentado(t=0, head=.25): b = math.sin(t*1.7)*3; return P((-70,96+b),(70,96+b),(-52,-4),(52,-4),0,head,-250+b*.4,(.8,1.))
def escala(p):
    """trepa: p = medios agarres; las manos y los pies se clavan en la roca mientras el cuerpo sube 190 por ciclo"""
    f = lambda q: stair(q)-q                                                          # -.55 .. 0
    return P((-64,398+190*f(p)),(64,398+190*f(p+.5)),(-56,-132+190*f(p+.5)),(56,-132+190*f(p)),.07*math.sin(2*math.pi*p),.10*math.sin(2*math.pi*p),0)
def una_mano(t): q = math.sin(t*2.6); return P((-58+16*q,-46),(44,398),(-22+26*q,-250),(24+30*q,-246),-.10+.05*q,-.25,0)
def cae(t): return P((-120+20*math.sin(t*17),300),(120+20*math.cos(t*19),290),(-90,-190+30*math.sin(t*15)),(90,-190-30*math.sin(t*15)),.1,-.3,0)
def corre(p): a = 2*math.pi*p; return P((-90*math.cos(a)+20,60),(90*math.cos(a)+20,60),(95*math.cos(a),-248+55*max(0,-math.sin(a))),(-95*math.cos(a),-248+55*max(0,math.sin(a))),.16,.05,8*abs(math.sin(a)),(.7,.2))
def huesos(p, x, y, s):
    """x,y = cadera en pantalla -> segmentos"""
    c, n = math.cos(p['rot']), math.sin(p['rot']); w = lambda q: (x+s*(q[0]*c+q[1]*n),y-s*(p['dy']+q[1]*c-q[0]*n)); L = p['lean']; ne = (165*math.sin(L),165*math.cos(L)); h = (ne[0]+58*math.sin(L+p['head']),ne[1]+58*math.cos(L+p['head']))
    ld = p['lado'] > .5; el, hl = ik(ne,p['hl'],122,122,(-.35,-1) if ld else (-1,-.6)); er, hr = ik(ne,p['hr'],122,122,(-.35,-1) if ld else (1,-.6)); kl, fl = ik((0,0),p['fl'],132,132,(1 if ld else -p['kx'],p['ky'])); kr, fr = ik((0,0),p['fr'],132,132,(p['kx'],p['ky']))
    return dict(seg=[[w(q) for q in v] for v in ((ne,(0,0)),(ne,el,hl),(ne,er,hr),((0,0),kl,fl),((0,0),kr,fr))],head=w(h),hl=w(hl),hr=w(hr),fl=w(fl),fr=w(fr),s=s)
def traza(c, H, col, a=1., g=15, extra=0, mus=0.):
    s = H['s']; c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*col,a); c.push_group(); c.set_source_rgb(*col); c.set_line_width(g*s+extra)
    for i, v in enumerate(H['seg']):
        c.set_line_width(g*s*(1+mus*(1.7 if i == 0 else .75 if i < 3 else .85))+extra); c.move_to(*v[0]); [c.line_to(*q) for q in v[1:]]; c.stroke()
    c.arc(*H['head'],38*s+extra/2,0,7); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(a)
Q = 4
class Lienzo:
    """un fotograma: c = capa nítida, r = capa roja que se desenfoca y se suma"""
    def __init__(s):
        s.surf = cairo.ImageSurface(cairo.FORMAT_RGB24,WW,HH); s.c = cairo.Context(s.surf); s.rs = cairo.ImageSurface(cairo.FORMAT_RGB24,WW//Q,HH//Q); s.r = cairo.Context(s.rs); s.r.scale(1/Q,1/Q)
    def buf(s, k): k.flush(); return np.ndarray((k.get_height(),k.get_stride()//4,4),np.uint8,k.get_data())[:,:k.get_width()]
    def brillo(s):
        a = s.buf(s.rs)[...,:3].astype(np.float32); g = cv2.GaussianBlur(a,(0,0),4)*1.0+cv2.GaussianBlur(a,(0,0),11)*1.15+cv2.GaussianBlur(a,(0,0),30)*.9; im = s.buf(s.surf); im[...,:3] = cv2.add(im[...,:3],np.clip(cv2.resize(g,(WW,HH)),0,255).astype(np.uint8)); s.surf.mark_dirty(); s.r.set_source_rgb(0,0,0); s.r.paint()
def txt(c, s, x, y, size, col=W2, a=1., fam='Anton', ancho=None, borde=0):
    c.select_font_face(fam,0,1 if fam != 'Anton' else 0); c.set_font_size(size); e = c.text_extents(s)
    if ancho and e.x_advance > ancho: size *= ancho/e.x_advance; c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x-e.width/2-e.x_bearing,y); c.text_path(s)
    if borde: c.set_line_join(1); c.set_source_rgba(0,0,0,a); c.set_line_width(borde); c.stroke_preserve()
    c.set_source_rgba(*col,a); c.fill(); return e.width
def fondo(c, t, luz=1.):
    g = cairo.LinearGradient(0,0,0,HH)
    for k, q in ((0,(.022,.018,.018)),(.45,(.052,.038,.032)),(.8,(.075,.048,.032)),(1,(.02,.014,.012))): g.add_color_stop_rgb(k,*q)
    c.set_source(g); c.paint(); c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for x in (190,540,890): g = cairo.RadialGradient(x,1700,10,x,1700,760); k = luz*(.30+.02*math.sin(t*1.3+x)); g.add_color_stop_rgba(0,1,.50,.18,k); g.add_color_stop_rgba(.35,.9,.40,.13,k*.34); g.add_color_stop_rgba(1,.6,.25,.1,0); c.set_source(g); c.rectangle(0,900,WW,1020); c.fill()
    c.restore()
def polvo(c, t, a=1.):
    r = random.Random(9)
    for i in range(46): x = (r.random()*WW+t*(r.random()-.5)*26)%WW; y = (r.random()*HH-t*(6+r.random()*16))%HH; c.arc(x,y,1.3+2.2*r.random(),0,7); c.set_source_rgba(1,.8,.6,a*(.10+.22*r.random())*(.6+.4*math.sin(t+i))); c.fill()
def hud(c, dia, pal, num, uds, vivo, a=1., pulso=0.):
    txt(c,dia,540,232,150,W2,a)
    for i, x in enumerate((196,540,884)):
        txt(c,pal[i],x,322,62,ROJO if i == 2 else W2,a,ancho=310); k = vivo[i]; s = num[i]; txt(c,s,x,432,104+(8*pulso if i == 2 else 0),W2 if k > .5 else (.42,.41,.40),a,ancho=310); txt(c,uds,x,474,32,(.42,.41,.40),a)
def tarjeta(c, n, t, d):
    c.set_source_rgb(0,0,0); c.paint(); a = min(ramp(t,.05,.35),1-ramp(t,d-.3,d)); k = 1+.05*t/d; c.save(); c.translate(540,900); c.scale(k,k); txt(c,str(n),0,0,300,W2,a); txt(c,'DAYS LATER',0,140,120,W2,a); c.restore()
class VideoVS:
    """escenas = [(nombre, dur, dibuja(L,t))]; compatible con crear.py y con_cancion.py"""
    def __init__(s, slug, meta, musica): s.slug, s.meta, s.musica, s.esc, s.sfx = slug, meta, musica, [], []
    def escena(s, n, d, f): t0 = s.dur; s.esc.append((n,t0,d,f)); return t0
    def son(s, t, n, g=1.): s.sfx.append((t,n,g))
    def eventos(s): return sorted(s.sfx)
    @property
    def dur(s): return sum(e[2] for e in s.esc)
    def frame(s, T):
        T = min(T,s.dur-1e-4); n, t0, d, f = [e for e in s.esc if T >= e[1]-1e-6][-1]; L = Lienzo(); f(L,T-t0); L.brillo(); im = L.buf(L.surf)
        b = cv2.resize(im[...,:3],(WW//6,HH//6),interpolation=cv2.INTER_AREA).astype(np.float32); hi = np.clip(b-150,0,255)*.55; hi = cv2.GaussianBlur(hi,(0,0),6)+cv2.GaussianBlur(hi,(0,0),18)*.5; im[...,:3] = cv2.add(im[...,:3],np.clip(cv2.resize(hi,(WW,HH)),0,255).astype(np.uint8)); im[...,:3] = cv2.multiply(im[...,:3],VIG,scale=1/255.)
        L.surf.mark_dirty(); post = getattr(L,'encima',None)
        if post: post(L.c)
        txt(L.c,CANAL,540,1560,25,(1,1,1),.26,'DejaVu Sans Mono'); L.surf.flush(); im[...,:3] = cv2.subtract(cv2.add(im[...,:3],GRANO[int(T*FPS)%4]),GR0); return im

# ---- vista de lado y filas (tres carriles horizontales)
SUELOS = (800,1180,1560); FX, FY = 60, -285
def L_(*a, **k): return P(*a,lado=1.,**k)
def quieto(t=0, head=0., lean=.02): b = 3*math.sin(t*2.1); return L_((18,-52+b),(-14,-52+b),(-20,-258),(24,-258),lean,head,b*.3)
def anda(ph, A=78, lift=46, lean=.07, h=250):
    a = 2*math.pi*ph; f = lambda q: (A*math.cos(q),-h+lift*max(0,-math.sin(q))); return L_((-70*math.cos(a)+15,-38),(70*math.cos(a)+15,-38),f(a),f(a+math.pi),lean,0,4*abs(math.sin(a)))
def corre_l(ph): p = anda(ph,125,95,.24,238); a = 2*math.pi*ph; p.update(hl=(-95*math.cos(a)+45,55+30*math.cos(a)),hr=(95*math.cos(a)+45,55-30*math.cos(a))); return p
def empuja(t, k=1.): q = math.sin(t); return L_((282+6*q,142),(276+6*q,96),(-150,-205),(-34,-238),.50+.09*q*k,-.12,-4*q)
def sienta_l(t=0, head=.2, lean=-.12): b = 3*math.sin(t*1.7); return L_((95,70+b),(88,60+b),(150,-4),(128,-4),lean,head,0,kn=(1.,1.))
def rodillas(t=0, head=.45, lean=.22): b = 3*math.sin(t*1.7); return L_((74,20+b),(60,14+b),(-128,-112),(112,-126),lean,head,b*.4,kn=(1.,.6))
def en_suelo(p, x, suelo, s, g=15): return huesos(p,x,suelo-g*s*.5+s*(p['dy']+min(p['fl'][1],p['fr'][1],-8)),s)
def izq(H, x):
    """espejo horizontal alrededor de x"""
    f = lambda q: (2*x-q[0],q[1]); return {k: ([[f(q) for q in v] for v in w] if k == 'seg' else w if k == 's' else f(w)) for k, w in H.items()}
def pinta(L, H, a=1., glow=0., g=15, mus=0.):
    if glow > 0: k = min(1,glow); traza(L.r,H,tuple(q*k for q in ROJO),1.,g,8+13*glow,mus)
    traza(L.c,H,tuple(q*a for q in W2),1.,g,0,mus)
def texto_l(c, s, x, y, size, col=W2, a=1., der=False):
    c.select_font_face('Anton',0,0); c.set_font_size(size); e = c.text_extents(s); c.move_to(x-(e.x_advance if der else 0),y); c.set_source_rgba(*col,a); c.show_text(s)
def hud_filas(c, dia, pal, num, uds, vivo, a=1., pulso=0.):
    txt(c,dia,540,232,150,W2,a)
    for i, y in enumerate(SUELOS): v_ = vivo[i] > .5; texto_l(c,pal[i],FX,y+FY,60,ROJO if i == 2 else W2,a); texto_l(c,num[i],1020,y+FY+12,92+(8*pulso if i == 2 else 0),W2 if v_ else (.42,.41,.40),a,True); num[i] and texto_l(c,uds,1020,y+FY+50,28,(.42,.41,.40),a,True)
def focos(c, t, ys, k=1.):
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for y in ys:
        for x in (220,540,860): g = cairo.RadialGradient(x,0,5,x,0,330); q = k*(.30+.02*math.sin(t*1.4+x+y)); g.add_color_stop_rgba(0,1,.52,.20,q); g.add_color_stop_rgba(.4,.9,.38,.12,q*.33); g.add_color_stop_rgba(1,.6,.25,.1,0); c.save(); c.translate(0,y+8); c.scale(1,.62); c.set_source(g); c.rectangle(x-330,-330,660,660); c.fill(); c.restore()
    c.restore()
def pregunta(c, k, y=250):
    if k <= 0: return
    q = ease_out_back(k/.35); c.save(); c.translate(540,y); c.scale(max(.01,q),max(.01,q)); txt(c,'WHICH ONE',0,0,178,W2,1,borde=14); c.select_font_face('Anton',0,0); c.set_font_size(178); a1, a2 = c.text_extents('ARE ').x_advance, c.text_extents('YOU?').x_advance; x0 = -(a1+a2)/2; c.set_line_width(14)
    for s_, x, col in (('ARE',x0,W2),('YOU?',x0+a1,ROJO)): c.move_to(x,205); c.text_path(s_); c.set_source_rgb(0,0,0); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    c.restore()
def gancho(c, t, a, b, fin=1.55):
    q = min(ease_out_back((t+.25)/.35),1)*(1-ramp(t,fin-.1,fin+.1))
    if q > .01: c.save(); c.translate(540,190); c.scale(q,q); txt(c,a,0,0,165,W2,1,ancho=980); txt(c,b,0,172,165,ROJO,1,ancho=980); c.restore()
def frase(c, s, x, y, a, col=(.86,.85,.82), size=56, ancho=900):
    for j, l in enumerate(s.split('\n')): txt(c,l,x,y+j*size*1.15,size,col,a,'Inter ExtraBold',ancho,12)
def fr(t, a, b): return min(ramp(t,a,a+.25),1-ramp(t,b-.25,b))
def negro(c, a):
    if a > 0: c.set_source_rgba(0,0,0,a); c.paint()
def destello(c, t):
    if t < .3: c.set_source_rgba(1,.9,.85,(1-t/.3)**2); c.paint()
def carta(v, n, d):
    def f(L, t): L.encima = lambda c: tarjeta(c,n,t,d)
    t0 = v.escena('+%d'%n,d,f); v.son(t0+.05,'golpe',.5); v.son(max(0,t0-.2),'whoosh',.6); return t0
def musica(seed, D=33.65): return dict(seed=seed,tono=45,bpm=110,plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True)
num = lambda v: '{:,}'.format(int(v))
def polvareda(c, x, y, u, k=1.):
    if not 0 < u < 1: return
    r = random.Random(3)
    for _ in range(int(14*k)): a = math.pi*r.random(); d = (60+150*r.random())*k*(.45+.55*ease(u)); c.arc(x+math.cos(a)*d*1.3,y-math.sin(a)*d*.4,(12+20*r.random())*k*(1-u*.5),0,7); c.set_source_rgba(.75,.55,.42,.26*(1-u)*min(1,u*6)); c.fill()
def cielo(c, am, sx, sy, SU, R=150):
    """amanecer del final: am 0..1"""
    g = cairo.LinearGradient(0,0,0,SU); g.add_color_stop_rgb(0,.03+.05*am,.025+.02*am,.045+.03*am); g.add_color_stop_rgb(.55,.12+.14*am,.055+.05*am,.06); g.add_color_stop_rgb(1,.42+.42*am,.17+.20*am,.07+.03*am); c.set_source(g); c.rectangle(-900,-900,2900,SU+900); c.fill(); c.save(); c.rectangle(-900,-900,2900,SU+900); c.clip(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(sx,sy,20,sx,sy,1000); g.add_color_stop_rgba(0,1,.62,.26,.35+.25*am); g.add_color_stop_rgba(.4,1,.4,.15,.10+.10*am); g.add_color_stop_rgba(1,1,.3,.1,0); c.set_source(g); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.arc(sx,sy,R,0,7); c.set_source_rgb(1,.72,.36); c.fill(); c.restore()
