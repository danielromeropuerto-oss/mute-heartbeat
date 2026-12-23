"""Riega una semilla cada día. Nadie ve nada. Tú sí: las raíces. (acaba en lo más alto)"""
from motor import *
from extra import *
import piedras                                                                    # LOOKS gris_a / gris_b
from luz import halo
from cima import nieve
_s = dict(shirt='#f2b632', pants='#2f4a6b', shoe='#e9e9ee', hair='#4a2f1d')
LOOKS.update(sem=L(**_s), sem_s=L(**_s, style='pinchos'))
G, SX = 1420, 540
V = lambda q, t: q(t) if callable(q) else q
def _raices():
    r = random.Random(17); out = []
    def rama(x, y, a, d, w, niv):
        n = {0:9,1:8,2:6,3:4}[niv]; pts = [(x,y,d)]
        for i in range(n):
            a += (r.random()-.5)*.55; a += (math.pi/2-a)*.05; l = 62+r.random()*38; x += math.cos(a)*l; y = max(G+70, y+math.sin(a)*l); d += l; pts.append((x,y,d))
            if niv < 3 and i > 0 and r.random() < .62: rama(x,y,a+r.choice((-1,1))*(.5+r.random()*.6),d,w*.62*(1-.5*i/n),niv+1)
        out.append((pts,w))
    for a in (.12,.55,1.05,1.57,2.1,2.6,3.02): rama(SX,G+105,a,0,24 if 1 < a < 2.2 else 18,0)
    return out, max(p[-1][2] for p, w in out)
RA, RM = _raices()
def raices(q, brillo=.6):
    """q: 0 semilla .. 1 raíces enormes"""
    def f(c, t):
        k, b = V(q,t), V(brillo,t); c.set_line_cap(1); c.set_line_join(1); L_ = k*RM
        for capa in range(3):
            for pts, w in RA:
                if pts[0][2] >= L_: continue
                c.new_path(); c.move_to(*pts[0][:2])
                for (x0,y0,d0), (x1,y1,d1) in zip(pts,pts[1:]):
                    u = min(1,(L_-d0)/(d1-d0))
                    if u <= 0: break
                    c.line_to(x0+(x1-x0)*u,y0+(y1-y0)*u)
                g = w*(.35+.65*min(1,k*1.3))
                if capa == 0: c.set_source_rgba(1,.72,.25,.20*b); c.set_line_width(g*2.6+16)
                elif capa == 1: c.set_source_rgb(*LINE); c.set_line_width(g+9)
                else: c.set_source_rgb(*mix((.72,.52,.30),(1,.86,.48),b)); c.set_line_width(g)
                c.stroke()
        halo(c,SX,G+100,150+120*b,.35+.5*b*(.8+.2*math.sin(t*4)))
        c.save(); c.translate(SX,G+100); c.scale(1,1.3); c.arc(0,0,25,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1,.80,.34); c.fill()
    return f
def campo(dia=.5, gris=0.):
    """un campo seco partido por la mitad: arriba lo que todos ven, abajo lo que nadie ve"""
    def f(c, t):
        d, s = V(dia,t), V(gris,t); c.save(); g = cairo.LinearGradient(0,-7600,0,G)
        for s_, a, b in ((0,(.03,.05,.16),(.10,.22,.56)),(.45,(.04,.06,.18),(.98,.56,.36)),(.60,(.04,.07,.19),(.30,.52,.86)),(.84,(.07,.10,.24),(.42,.66,.90)),(1,(.18,.21,.36),(1.,.84,.62))): q = mix(a,b,d); g.add_color_stop_rgb(s_,*mix(q,(.30,.33,.40),s*.75))
        c.set_source(g); c.rectangle(-4000,-9000,9000,12000); c.fill(); r = random.Random(5)
        for i in range(420): x, y = -1200+r.random()*3500, -7500+r.random()*8600; c.arc(x,y,1.5+r.random()*3,0,7); c.set_source_rgba(1,1,1,max(0,1-d*2)*(1-s)*(.3+.5*r.random())); c.fill()
        if d > .3: c.arc(860,560,92,0,7); c.set_source_rgba(1,.95,.74,(d-.3)*1.4*(1-s)); c.fill()
        for j in range(3):
            c.move_to(-3000,G+10)
            for x in range(-3000,4100,60): c.line_to(x,G-250+j*82+52*math.sin(x*.0032+j*2.1)+20*math.sin(x*.009+j))
            c.line_to(4100,G+10); c.close_path(); c.set_source_rgb(*mix(mix((.12-.02*j,.15-.02*j,.27-.04*j),(.80-.11*j,.58-.09*j,.40-.08*j),d),(.25-.04*j,.27-.04*j,.33-.05*j),s*.7)); c.fill()
        g = cairo.LinearGradient(0,G,0,G+1500)
        for s_, q in ((0,(.36,.23,.15)),(.25,(.25,.155,.115)),(1,(.09,.06,.075))): g.add_color_stop_rgb(s_,*(v*(.72+.28*d) for v in q))
        c.set_source(g); c.rectangle(-4000,G-6,9000,4000); c.fill()
        c.rectangle(-4000,G-8,9000,34); c.set_source_rgb(*mix((.33,.27,.26),(.80,.60,.38),d*(1-s*.6))); c.fill(); linea(c,(-4000,G-8),(5000,G-8),w=9,a=.95)
        for i in range(170):
            x, y, w = -1300+r.random()*3700, G+80+r.random()*1300, 8+r.random()*30; c.save(); c.translate(x,y); c.scale(1,.62); c.arc(0,0,w,0,7); c.restore(); c.set_source_rgba(*((0,0,0,.20) if i%2 else (1,.85,.7,.07))); c.fill()
        c.set_line_cap(1); c.set_line_width(5); c.set_source_rgba(0,0,0,.35)
        for i in range(34): x = -1300+i*112+r.random()*50; c.move_to(x,G+2); c.line_to(x+r.random()*26-13,G+22); c.line_to(x+r.random()*40-20,G+44); c.stroke()
        c.restore()
    return f
def regadera(a, giro=0., agua=None, si=lambda t: 1, suelo=None):
    """regadera roja en la mano; agua: lista de (t0,t1) echando"""
    ag = agua or []
    def f(c, t):
        if not si(t): return
        J = a.joints(t); k, d = J['k'], J['f']; x, y = J['hf']; g = V(giro,t)
        if suelo: x, y, g = suelo[0], suelo[1], suelo[2]
        c.save(); c.translate(x,y); c.scale(d*k,k); c.rotate(g); c.set_line_join(1); c.set_line_cap(1)
        for w, q in ((30,LINE),(15,hexc('#b3231f'))): c.set_line_width(w); c.set_source_rgb(*q); c.move_to(48,96); c.line_to(142,34); c.stroke(); c.arc(0,34,44,math.pi*1.02,math.pi*1.98); c.stroke()
        c.new_path(); c.move_to(-56,36); c.line_to(56,36); c.line_to(66,140); c.line_to(-66,140); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgb(*hexc('#e0322d')); c.fill(); c.rectangle(-52,44,17,90); c.set_source_rgba(1,1,1,.3); c.fill()
        c.new_path(); c.move_to(130,16); c.line_to(164,46); c.line_to(150,58); c.line_to(120,28); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hexc('#e0322d')); c.fill()
        px, py = c.user_to_device(156,40); c.restore(); px, py = c.device_to_user(px,py)
        for t0, t1 in ag:
            for i in range(26):
                tb = t0+i*.041
                while tb < t1:
                    u = t-tb
                    if 0 < u < .55:
                        gx, gy = px+(SX-px)*u/.42+((i*37)%11-5)*3.2*k, py+40*u+1500*u*u*(.55+.45*k)
                        if gy < G: c.set_line_width(7*k+2); c.set_source_rgba(.55,.82,1,.95); c.move_to(gx,gy); c.line_to(gx-3,gy-22*k); c.stroke()
                    tb += 26*.041
    return f
def hoja(c, x, y, L_, a, col=(.36,.72,.26), k=1.):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(k,k); c.new_path(); c.move_to(0,0); c.curve_to(L_*.25,-L_*.30,L_*.8,-L_*.26,L_,0); c.curve_to(L_*.8,L_*.20,L_*.25,L_*.20,0,0); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(13); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*col); c.fill_preserve(); c.save(); c.clip(); c.rectangle(0,0,L_,L_); c.set_source_rgba(0,.1,0,.18); c.fill(); c.restore(); c.new_path(); c.move_to(0,0); c.line_to(L_*.9,0); c.set_source_rgba(.12,.32,.08,.7); c.set_line_width(6); c.stroke(); c.restore()
def eje(y): return SX+34*math.sin((G-y)*.0031)*min(1,(G-y)/500)
def tallo(H):
    """tallo gigante; H(t) = altura. La hoja de arriba es donde va él"""
    def f(c, t):
        h = max(0,V(H,t))
        if h < 3: return
        _, ya = c.device_to_user(0,-200); _, yb = c.device_to_user(0,2150); top = G-h; y0, y1 = max(top,ya), min(G+10,yb)
        w = lambda y: (20+min(74,h*.045))*(.42+.58*min(1,(y-top)/900))
        if y1 > y0:
            ys = [y0+(y1-y0)*i/60 for i in range(61)]; c.new_path(); [c.line_to(eje(y)-w(y),y) for y in ys]; [c.line_to(eje(y)+w(y),y) for y in reversed(ys)]; c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(SX-90,0,SX+110,0); g.add_color_stop_rgb(0,.52,.84,.34); g.add_color_stop_rgb(1,.17,.46,.20); c.set_source(g); c.fill()
            c.set_line_width(7); c.set_source_rgba(.08,.28,.10,.45)
            for m in range(-1,2): c.new_path(); [c.line_to(eje(y)+w(y)*.75*math.sin(y*.006+m*2.1),y) for y in ys]; c.stroke()
        for i in range(1,40):
            y = G-i*230; k = ramp(h-(G-y),120,520)
            if y > top+150 and ya-300 < y < yb+300 and k > .03: s_ = 1 if i%2 else -1; hoja(c,eje(y)+s_*w(y)*.8,y,250+((i*53)%90),(-.35 if s_ > 0 else math.pi+.35)+.05*math.sin(t*3+i),(.30+.05*(i%3),.66+.05*(i%2),.26),k)
        k = min(1,h/200); hoja(c,eje(top),top+6,360,-.10+.02*math.sin(t*4),(.44,.80,.30),k); hoja(c,eje(top),top+6,400,math.pi+.03,(.44,.80,.30),k)
    return f
def nube(c, x, y, s, a=1., q=(1,1,1)):
    for dx, dy, r_ in ((-150,10,80),(-60,-40,110),(50,-55,125),(150,-5,90),(0,30,120)): c.arc(x+dx*s,y+dy*s,r_*s,0,7); c.set_source_rgba(*q,a); c.fill()
def video():
    D = 33.65
    v = Video('11_semilla', dict(titulo='He watered it every day. Nothing grew. Until... 🌱', descripcion='You can not see it yet. It is growing.\n\n#shorts #motivation #nevergiveup #animation #stickman', etiquetas=['motivation','never give up','discipline','consistency','animated story','stickman animation'], comentario='What day are you on? 👇'),
        dict(seed=91, tono=45, bpm=110, plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False); RG = dict(base='give',lean=12,head=12,hf=(165,60))
    KX, AX = 370, 262
    # 1. la semilla
    e = v.escena('planta', 4.9, 'negro', **K); e.pinta(campo(.85),-9)
    n = e.actor('sem', KX, scale=.62, z=3, pose=dict(base='kneel',lean=30,head=16,hf=(170,190))).pose(1.6,dict(base='proud',head=4),.4)
    def cae(c, t, n=n):
        k = ramp(t,.6,1.15)
        if k < 1: J = n.joints(t); x, y = J['hf']; x += (SX-x)*k; y += (G+100-y)*k; halo(c,x,y,110,.7); c.save(); c.translate(x,y); c.scale(1,1.3); c.arc(0,0,20,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(1,.80,.34); c.fill()
        else: raices(0,.5)(c,t)
    e.pinta(cae,4); a = e.actor('gris_b', 1180, scale=.70, face=-1, z=2).move(.5,1.5,850); b = e.actor('gris_a', 1330, scale=.68, face=-1, z=1.9).move(.5,1.6,985)
    e.di(1.6,2.9,"WHAT'S THAT?",a).di(3.05,4.75,'MY DREAM.',n).son(1.15,'cristal',.7).cam0(520,1330,1.35).cam(.9,560,1310,1.0,1.1).cam(3.0,520,1290,1.12,1.)
    # 2. día 1
    e = v.escena('dia1', 5.1, 'negro', entra='barrido', **K); e.pinta(campo(.8),-9).pinta(raices(lambda t: .07*ramp(t,3.3,4.7),lambda t: .4+.5*ramp(t,3.2,4.6)),1)
    n = e.actor('sem', KX, scale=.62, z=3, pose=RG); e.pinta(regadera(n,lambda t: .62*ramp(t,.1,.4)-.62*ramp(t,1.3,1.6),[(.35,1.35)]),4); n.pose(1.5,dict(base='idle',head=20,hf=(90,190)),.35)
    a = e.actor('gris_b', 850, scale=.70, face=-1, z=2).pose(1.7,dict(base='point',hf=(-150,120),head=20),.3).pose(2.5,'laugh',.3).shake(2.5,5,7); b = e.actor('gris_a', 985, scale=.68, face=-1, z=1.9).pose(2.4,'laugh',.3).shake(2.4,5,7)
    e.letrero(-1,1.5,'DAY 1',y=250,size=120).di(1.65,3.0,'NOTHING.',a).son(2.5,'multitud_risa',.9).son(3.5,'cristal',.8).cam0(560,1330,1.0).cam(3.1,560,1440,1.18,1.2)
    # 3. los días pasan: arriba nada, abajo todo
    for i, (ed, q0, q1, d, s) in enumerate((('DAY 10',.07,.13,.8,0),('DAY 50',.13,.21,.35,.9),('DAY 100',.21,.30,.12,.3),('DAY 200',.30,.38,.85,0))):
        e = v.escena('dias%d'%i, 1.25, 'negro', entra='flash', **K); e.pinta(campo(d,s),-9).pinta(raices(lambda t,q0=q0,q1=q1: q0+(q1-q0)*ramp(t,.2,1.1),.55),1)
        n = e.actor('sem', KX, scale=.62+.03*i, z=3, pose=RG); e.pinta(regadera(n,.62,[(-.6,1.2)]),4)
        if i == 1: e.lluvia = 1.
        if i == 2: e.pinta(nieve(1.),9)
        e.letrero(-1,9,ed,y=250,size=120).cam0(540,1420,1.04-.03*i).cam(0,540,1440,1.09-.03*i,1.25).son(.05,'pum',.6)
    # 4. not today
    e = v.escena('rapido', 5.0, 'negro', entra='barrido', **K); e.pinta(campo(.6,.2),-9).pinta(raices(.42,.45),1)
    n = e.actor('sem', KX-6, scale=.74, z=3, pose=dict(base='idle',hf=(90,190),head=6)); e.pinta(regadera(n,lambda t: .62*ramp(t,3.7,4.0),[(3.95,5.1)]),4); n.pose(3.3,RG,.35)
    a = e.actor('gris_b', 860, scale=.80, face=-1, z=2, pose=dict(base='laugh')).shake(0,1.2,7).pose(1.2,dict(base='point',hf=(-170,60)),.3); b = e.actor('gris_a', 1000, scale=.78, face=-1, z=1.9, pose='laugh').shake(0,5,6)
    e.letrero(-1,1.1,'DAY 365',y=250,size=120).di(1.2,2.45,'GIVE UP.',a).di(2.55,4.0,'NOT TODAY.',n).son(.1,'multitud_risa',.8).cam0(560,1340,1.0).cam(2.4,500,1330,1.14,.8)
    # 5. crece él, crecen ellas
    for i, (ed, q0, q1, d, s, sc) in enumerate((('DAY 1,000',.46,.56,.15,0,.84),('DAY 2,000',.56,.68,.4,.8,.92),('DAY 3,000',.68,.80,.75,0,.96))):
        e = v.escena('mas%d'%i, 1.6, 'negro', entra='flash', **K); e.pinta(campo(d,s),-9).pinta(raices(lambda t,q0=q0,q1=q1: q0+(q1-q0)*ramp(t,.2,1.4),.6),1)
        n = e.actor('sem_s', KX-(22,70,95)[i], scale=sc, z=3, pose=RG); e.pinta(regadera(n,.62,[(-.6,1.6)]),4)
        if i == 1: e.lluvia = 1.
        e.letrero(-1,9,ed,y=230,size=120).cam0(540,1270,.88-.03*i).cam(0,540,1290,.92-.03*i,1.6).son(.05,'pum',.7)
    # 6. casi se rinde
    e = v.escena('casi', 24.9+5.0-v.dur, 'negro', entra='negro', **K); T6 = e.dur; e.pinta(campo(.05,.3),-9).pinta(raices(lambda t: .84+.04*ramp(t,2.6,4.6),lambda t: .15+.75*ramp(t,2.7,4.4)),1); e.lluvia = 1.
    n = e.actor('sem_s', AX, scale=.96, z=3, pose=dict(base='kneel',lean=24,head=30)).pose(.9,'kneelcry',.5).tears(.9); e.pinta(regadera(n,suelo=(SX+230,G-60,1.45)),2)
    e.di(.6,2.7,'MAYBE THEY\nWERE RIGHT.',n).son(.4,'latido',1.).son(1.5,'latido',1.).son(2.8,'cristal',.8).cam0(420,1110,1.2).cam(2.5,540,1700,.84,2.0)
    # 7. un día más
    e = v.escena('una', D-v.dur, 'negro', entra='negro', **K); e.pinta(campo(.05,.2),-9).pinta(raices(.9,lambda t: .3+.5*ramp(t,2.6,3.6)),1)
    n = e.actor('sem_s', AX, scale=.96, z=3, pose=dict(base='kneel',head=10,hf=(120,190))).pose(.35,dict(base='idle',head=8,hf=(100,190)),.45).pose(1.7,RG,.45); e.pinta(regadera(n,lambda t: .85*ramp(t,1.75,2.2)),4); T = e.dur
    def gota1(c, t):
        u = t-2.55
        if u < 0: return
        y0 = G-470; k = min(1,u/(T-2.55)); r_ = 15*min(1,u*3); y = y0+(G-10-y0)*max(0,(k-.3)/.7)**2; x = SX+18*(1-k)
        halo(c,x,y,120,.6); c.new_path(); c.move_to(x,y-r_*2.3); c.curve_to(x+r_*.4,y-r_,x+r_,y-r_*.5,x+r_,y); c.arc(x,y,r_,0,math.pi); c.curve_to(x-r_,y-r_*.5,x-r_*.4,y-r_,x,y-r_*2.3); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(.60,.87,1); c.fill()
    e.pinta(gota1,5).di(.55,2.2,'ONE MORE DAY.',n).son(.3,'latido',1.1).son(1.3,'latido',1.1).son(2.3,'latido',1.1).son(T-1.5,'subida:1.4',1.).cam0(420,1080,1.15).cam(1.9,500,1190,1.6,1.0).cam(2.9,540,1300,2.0,.85)
    # --- arriba ---
    def sube(a, H, dx=0):
        J0 = a.joints
        def jt(t): y = G-max(0,V(H,t)); a.yf = lambda x: y; a.pisa = None; return J0(t)
        a.joints = jt; return a
    # 8. brota
    e = v.escena('brota', 5.2, 'negro', entra='flash', **K); H8 = lambda t: 300*ramp(t,0,.35)+260*ramp(t,.5,1.6)+2700*max(0,(t-1.3)/3.9)**1.7
    e.pinta(campo(lambda t: .1+.75*ramp(t,0,2.2)),-9).pinta(raices(1.,1.),1).pinta(tallo(H8),2)
    n = sube(e.actor('sem_s', AX, scale=.96, z=3, pose=dict(base='cover',lean=10)),H8).pose(.6,dict(base='idle',head=24),.35).pose(1.7,dict(base='open',head=-14),.4).pose(3.0,'cheer',.4)
    a = e.actor('gris_b', 930, scale=.98, face=-1, z=1.5, pose='hit').pose(.7,dict(base='cover',head=-26),.3); b = e.actor('gris_a', 1090, scale=.95, face=-1, z=1.4, pose='hit').pose(.8,dict(base='open',head=-30),.3)
    def tierra_(c, t):
        r = random.Random(6)
        for i in range(60):
            w = t-r.random()*.3; vx, vy, z = (r.random()-.5)*1100, 600+r.random()*1100, 8+r.random()*26; x, y = SX+vx*w, G-vy*w+1300*w*w
            if w > 0 and y < G+20: c.arc(x,y,z,0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(x,y,z*.72,0,7); c.set_source_rgb(.48,.32,.20); c.fill()
    e.pinta(tierra_,6).son(0,'golpe',1.5).son(.1,'crujido',1.).son(1.4,'whoosh',.9).tiembla(0,46,1.1).cam0(560,1240,.92)
    e.cam(.2,560,1080,.80,.9)
    for i in range(12): q = 1.2+i*.34; e.cam(q,520,G-H8(q+.34)-330,.80+.010*i,.36)
    # 9. ¿cómo?
    e = v.escena('como', 4.6, 'negro', **K); H9 = lambda t: 820+60*t; e.pinta(campo(.9),-9).pinta(raices(1.,.9),1).pinta(tallo(H9),2)
    n = sube(e.actor('sem_s', AX, scale=.96, z=3, pose=dict(base='proud',head=18)),H9).pose(1.9,dict(base='open',head=14),.35)
    a = e.actor('gris_b', 900, scale=.98, face=-1, z=2.5, pose=dict(base='open',head=-34)); b = e.actor('gris_a', 1070, scale=.95, face=-1, z=1.4, pose=dict(base='idle',head=-34))
    e.di(.35,1.75,'HOW?!',a,size=78).di(1.95,4.4,'EVERY DAY.',n,size=70).cam0(600,740,.72).cam(1.7,520,330,.86,.8).cam(2.7,460,60,1.02,1.7)
    # 10. nubes
    e = v.escena('nubes', 4.0, 'negro', entra='barrido', **K); H10 = lambda t: 2300+780*t+110*t*t; e.pinta(campo(.95),-9).pinta(tallo(H10),2)
    n = sube(e.actor('sem_s', AX, scale=.96, z=3, pose=dict(base='open',head=-22)),H10).pose(1.2,'cheer',.4)
    def nubes(cap):
        def f(c, t):
            r = random.Random(30+cap)
            for i in range(26): nube(c,-300+r.random()*1700,G-2500-i*170,.8+r.random()*.8+.5*cap,.95 if not cap else .80,mix((1,.93,.88),(1,1,1),r.random())) if (i+cap)%(2 if not cap else 4) == 0 else (r.random(),r.random(),r.random())
        return f
    e.pinta(nubes(0),-2).pinta(nubes(1),8).son(0,'whoosh',.8).son(1.6,'whoosh',.8).son(3.0,'whoosh',.8).cam0(520,G-H10(0)-330,.92)
    for i in range(12): q = i*.34; e.cam(q,520,G-H10(q+.34)-330,.92-.012*i,.36)
    # 11. la flor: aquí acaba
    e = v.escena('flor', 56.4-v.dur, 'negro', entra='flash', **K); HT = 6500; TY = G-HT; H11 = lambda t: HT-420+420*ramp(t,0,1.3); F_ = 3.7
    def cielo(c, t):
        k = ramp(t,.8,8.); g = cairo.LinearGradient(0,TY-2100,0,TY+1500)
        for s_, a, b in ((0,(.10,.14,.42),(.16,.24,.62)),(.42,(.40,.30,.62),(.62,.36,.66)),(.62,(.92,.46,.44),(1.,.50,.42)),(.80,(1.,.68,.40),(1.,.72,.38)),(1,(1.,.84,.60),(1.,.86,.58))): g.add_color_stop_rgb(s_,*mix(a,b,k))
        c.set_source(g); c.rectangle(-4000,TY-4000,9000,8000); c.fill(); c.save(); c.set_operator(cairo.OPERATOR_ADD); cx, cy = SX, TY-470; o = ramp(t,F_-.2,F_+1.)
        for i in range(18): a = i*.349+t*.06; w = .07+.02*math.sin(i*2.); g = cairo.RadialGradient(cx,cy,100,cx,cy,2500); g.add_color_stop_rgba(0,1,.85,.5,.10+.16*o); g.add_color_stop_rgba(1,1,.7,.4,0); c.new_path(); c.move_to(cx,cy); c.line_to(cx+2500*math.cos(a-w),cy+2500*math.sin(a-w)); c.line_to(cx+2500*math.cos(a+w),cy+2500*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
        c.restore()
        for j in range(4):
            r = random.Random(60+j)
            for i in range(15): nube(c,-1700+i*300+r.random()*120+t*(6+4*j),TY+520+j*150+r.random()*60,1.2+r.random()*.5,1,mix((1.,.62,.52),(1,.95,.88),j/3))
            c.rectangle(-4000,TY+600+j*150,9000,3000); c.set_source_rgb(*mix((1.,.62,.52),(1,.95,.88),j/3)); c.fill()
    def flor(c, t):
        o = ramp(t,1.0,1.6)*.16+.60*ramp(t,F_-.25,F_+.5)+.24*ramp(t,F_+.4,8.6); y = G-H11(t)-470*min(1,o*1.5)-30; x = SX; R = 860*o
        if o <= 0: return
        for w, q in ((58,LINE),(38,(.36,.70,.28))): c.set_line_width(w); c.set_source_rgb(*q); c.set_line_cap(1); c.move_to(SX,G-H11(t)+20); c.line_to(x,y); c.stroke()
        halo(c,x,y,R*1.35,.45*ramp(t,F_-.2,F_+.6))
        for cap, (m, l, q0, q1) in enumerate(((12,1.,(1.,.62,.20),(1.,.86,.46)),(12,.78,(.96,.36,.34),(1.,.60,.42)),(10,.56,(.70,.12,.34),(.93,.34,.48)))):
            for i in range(m):
                a = i*2*math.pi/m+cap*.26+.03*math.sin(t*2+i); L_ = R*l; c.save(); c.translate(x,y); c.rotate(a); c.new_path(); c.move_to(0,0); c.curve_to(L_*.35,-L_*.30,L_*.95,-L_*.26,L_,0); c.curve_to(L_*.95,L_*.26,L_*.35,L_*.30,0,0); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(11); c.set_line_join(1); c.stroke_preserve(); g = cairo.LinearGradient(0,0,L_+1,0); g.add_color_stop_rgb(0,*q0); g.add_color_stop_rgb(1,*q1); c.set_source(g); c.fill(); c.restore()
        c.arc(x,y,R*.27,0,7); c.set_source_rgb(*LINE); c.set_line_width(11); c.stroke_preserve(); g = cairo.RadialGradient(x,y,0,x,y,R*.27+1); g.add_color_stop_rgb(0,.56,.14,.36); g.add_color_stop_rgb(1,.36,.07,.24); c.set_source(g); c.fill()
    n = sube(e.actor('sem_s', AX, scale=.96, z=5, pose=dict(base='open',head=-10)),H11).pose(1.3,dict(base='idle',head=20),.4).move(2.9,3.5,SX).pose(F_-.02,'cheer',.3); n.steps = lambda: []
    def petalos(c, t):
        r = random.Random(3)
        for i in range(130):
            u = t-(F_+r.random()*4.4); a = r.random()*6.28; vv, z, h_ = 260+r.random()*620, 13+r.random()*20, r.random()
            if u > 0: x, y = SX+math.cos(a)*vv*u*1.0+40*math.sin(u*3+i), TY-470+math.sin(a)*vv*u*.9+70*u*u; c.save(); c.translate(x,y); c.rotate(u*3+i); c.scale(1,.35+.3*abs(math.sin(u*4+i))); c.arc(0,0,z*min(1,u*4),0,7); c.restore(); c.set_source_rgb(*mix((1.,.42,.50),(1.,.84,.45),h_)); c.fill()
    e.pinta(cielo,-9).pinta(flor,2).pinta(tallo(H11),3).pinta(petalos,8)
    e.di(1.35,3.35,'IT WAS GROWING\nALL ALONG.',n).letrero(F_+.9,20,"DON'T QUIT.",y=1560,size=130).son(0,'whoosh',.8).son(F_,'golpe',1.4).son(F_+.05,'cristal',1.1).son(F_+.1,'publico',1.1).tiembla(F_,26,.5)
    e.cam0(470,TY-60,1.0).cam(.2,400,TY-430,1.12,1.4).cam(F_-.25,SX,TY-380,.84,.6).cam(F_+.4,SX,TY-330,.70,4.4)
    return v
