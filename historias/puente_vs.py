"""DREAMER vs PLANNER vs BUILDER: 365 días haciendo un puente. Al otro lado, alguien espera. Al final cruzan todos."""
import motor
from vs import *
PAL = ('DREAMER','PLANNER','BUILDER'); XI, XF_, N = 300, 850, 18; PW = (XF_-XI)/N; SP = .46
def tabla(c, x, y, w, rot=0., a=1., k=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.rectangle(-w/2+2,0,w-4,15*k); c.set_source_rgba(.80*a,.54*a,.32*a,1); c.fill(); c.rectangle(-w/2+2,0,w-4,4*k); c.set_source_rgba(1.*a,.76*a,.50*a,1); c.fill(); c.restore()
def fila(c, i, t, n=0., luz=.5, caen=None):
    """dos bordes de barranco, tablas puestas y farol al otro lado"""
    y = SUELOS[i]
    for x0, x1, q in ((-10,XI,1),(XF_,1090,-1)):
        r = random.Random(i*3+q); c.new_path(); c.move_to(x0,y); c.line_to(x1,y); X = x1 if q > 0 else x0
        if q > 0: [c.line_to(X-r.random()*16-k*4,y+k*19) for k in range(1,6)]; c.line_to(x0,y+95)
        else: c.line_to(x1,y+95); [c.line_to(X+r.random()*16+k*4,y+k*19) for k in range(5,0,-1)]
        c.close_path(); g = cairo.LinearGradient(0,y,0,y+95); g.add_color_stop_rgb(0,.20,.135,.10); g.add_color_stop_rgb(1,.022,.017,.015); c.set_source(g); c.fill(); c.rectangle(x0,y,x1-x0,5); c.set_source_rgb(.72,.47,.29); c.fill()
    for k in range(int(math.ceil(n))): f = ease_out_back(min(1,n-k)); tabla(c,XI+PW*(k+.5),y-30*(1-f),PW)
    if n > 0: c.set_line_width(3); c.set_source_rgba(.95,.72,.45,.35); c.move_to(XI-20,y-4); c.line_to(XI+PW*n,y-4); c.stroke()
    fx = 1010; c.save(); c.set_operator(cairo.OPERATOR_ADD); q = luz*(1+.10*math.sin(t*7+i)*math.sin(t*3)); g = cairo.RadialGradient(fx,y-120,4,fx,y-120,210); g.add_color_stop_rgba(0,1,.72,.36,.75*q); g.add_color_stop_rgba(.3,1,.5,.2,.25*q); g.add_color_stop_rgba(1,1,.4,.1,0); c.set_source(g); c.arc(fx,y-120,210,0,7); c.fill(); c.restore()
    c.set_line_cap(1); c.set_line_width(6); c.set_source_rgb(.42,.30,.22); c.move_to(fx,y); c.line_to(fx,y-128); c.stroke(); c.arc(fx,y-122,11,0,7); c.set_source_rgb(1,.86,.56); c.fill()
def espera(L, i, t, pose=None, x=930, a=.92): H = en_suelo(pose or quieto(t+i,0),x,SUELOS[i],.27,17); pinta(L,izq(H,x),a,0,17)
def martilla(ph):
    """de rodillas; el brazo sube y golpea. ph 0..1, golpe en .8"""
    u = ph%1; k = ease(u/.55) if u < .55 else 1-ease((u-.55)/.25) if u < .8 else 0; return L_((165,-70),(140-120*k,-60+330*k),(-128,-112),(112,-126),.36-.18*k,.10,0,kn=(1.,.6))
def martillo(c, H, ang): x, y = H['hr']; c.save(); c.translate(x,y); c.rotate(ang); c.set_line_cap(1); c.set_line_width(7); c.set_source_rgb(.85,.60,.36); c.move_to(0,10); c.line_to(0,-34); c.stroke(); c.rectangle(-15,-46,30,16); c.set_source_rgb(.85,.85,.88); c.fill(); c.restore()
def plano(c, H, t): x, y = H['hl']; c.save(); c.translate(x+6,y-6); c.rotate(.10+.03*math.sin(t*2)); c.rectangle(-22,-40,62,80); c.set_source_rgb(.36,.50,.72); c.fill(); c.set_line_width(3); c.set_source_rgba(1,1,1,.8); c.move_to(-14,8); c.curve_to(0,-20,20,-20,34,8); c.move_to(-14,18); c.line_to(34,18); c.stroke(); c.restore()
def video():
    D = 33.65; v = VideoVS('18_puente_vs',dict(titulo='Dreamer vs Planner vs Builder: 365 Days Building a Bridge 🌉',descripcion='One plank at a time. Then he crossed. Then everyone did.\n\nWhich one are you?\n\n#shorts #motivation #discipline #mindset #stickman',etiquetas=['dreamer vs planner vs builder','motivation','discipline','consistency','mindset','365 days','never give up','stickman animation'],comentario='Dreamer, planner or builder? Be honest 👇'),musica(161)); v.son(.15,'pum',.7)
    sent = lambda t, h=-.05: L_((-70,-6),(-84,-2),(112+10*math.sin(t*2.2),-118),(92-12*math.sin(t*2.2+1),-128),-.16,h,0,kn=(1.,.5))
    def sonador(L, t, a, h=-.05): H = huesos(sent(t,h),XI-22,SUELOS[0]-6,SP); pinta(L,H,a); return H
    def planea(L, t, x=215, n=0): p = quieto(t,.35+.05*math.sin(t*1.3)); p.update(hl=(128,70+3*math.sin(t*2)),hr=(40+22*math.sin(t*1.1),150+20*math.sin(t*1.1))); H = en_suelo(p,x,SUELOS[1],SP); pinta(L,H); plano(L.c,H,t); return H
    def obra(L, t, n, w, g, gl, mus=0., i=2): x = XI+PW*n-52; ph = t*w; p = martilla(ph); H = en_suelo(p,x,SUELOS[i],SP,g); martillo(L.c,H,.2+1.0*(1-clamp(p['hr'][1]/270))); pinta(L,H,1.,gl,g,mus)
    W1 = .78
    def dia1(L, t):
        c = L.c; fondo(c,t,.4); focos(c,t,SUELOS,.7); q = max(0,t-1.9)*W1; hechas = lambda q: math.floor(q+.2)+min(1,((q+.2)%1)/.18)-1 if q+.2 >= 1 else 0; hit = max(0,hechas(q)); nb = 0 if hit < 3 else 1 if hit < 6 else 2; nb = nb-1+min(1,(hit-3*nb+1)) if nb and hit-3*nb < 0 else nb; np_ = 0
        fila(c,0,t); fila(c,1,t,np_); fila(c,2,t,nb); [espera(L,i,t) for i in range(3)]; a = ramp(t,3.2,4.6)
        def llega(i, x1, t1, fin): k = min(1,t/t1); return mezcla(anda(k*(x1+100+70*i)/(4*78*SP)),fin,ramp(t,t1-.2,t1+.25)), lp(-100-70*i,x1,k)
        if t < 1.7: p, x = llega(0,XI-40,1.4,quieto(t)); pinta(L,en_suelo(p,x,SUELOS[0],SP))
        else: k = ramp(t,1.9,2.6); p = mezcla(quieto(t),sent(t),k); H = en_suelo(p,XI-40,SUELOS[0],SP); B = huesos(sent(t),XI-22,SUELOS[0]-6,SP); H = H if k < 1 else B; pinta(L,H,1-.42*a)
        if t < 1.9: p, x = llega(1,215,1.6,quieto(t)); pinta(L,en_suelo(p,x,SUELOS[1],SP))
        else: planea(L,t)
        if t < 1.8: p, x = llega(2,XI-52,1.3,quieto(t)); p = mezcla(p,martilla(0),ramp(t,1.35,1.8)); pinta(L,en_suelo(p,x,SUELOS[2],SP,13),1.,.34*ramp(t,.3,1.4),13)
        else: obra(L,t-1.9,nb,W1,13,.34)
        polvo(c,t)
        def enc(c): gancho(c,t,'WHO GETS','ACROSS?'); hud_filas(c,'DAY 1',PAL,('0%','0%',num(hit*100/54+.02)+'%'),'BUILT',(t < 2.4,1,1),ramp(t,1.55,1.85)); frase(c,'One day...',470,SUELOS[0]-150,fr(t,3.2,7.2)); negro(c,ramp(t,10.55,10.95))
        L.encima = enc
    v.escena('dia1',11.,dia1); [v.son(1.9+(k+.8)/W1,'pala',.42) for k in range(7)]; carta(v,30,1.5)
    def etapa(dia, dur, np_, f3, n3, dich, ult=False, extra=None):
        def f(L, t):
            c = L.c; fondo(c,t,.4); focos(c,t,SUELOS,.7); fila(c,0,t); fila(c,1,t,np_[0]); [espera(L,i,t) for i in range(2)]; sonador(L,t,.55,-.05 if not ult else lp(-.05,.25,ramp(t,1.5,2.2))); planea(L,t); f3(L,t); extra and extra(L,t); polvo(c,t)
            def enc(c):
                hud_filas(c,dia,PAL,('0%',num(np_[1]*100/18)+'%',n3(t)),'BUILT',(0,1,1),1.)
                for s, x, y, a, z, q, sz in dich: frase(c,s,x,y,fr(t,a,z),ROJO if q else (.86,.85,.82),sz)
                if not ult: negro(c,max(1-ramp(t,0,.3),ramp(t,dur-.35,dur)))
                else: destello(c,t)
            L.encima = enc
        return v.escena(dia,dur,f)
    W2_ = 1.25; paso_n = lambda t, w, b, tot: b+min(tot,math.floor(t*w+.2)+min(1,((t*w+.2)%1)/.18)-1 if t*w+.2 >= 1 else 0)
    def f30(L, t): n = 5+max(0,t*.28); fila(L.c,2,t,n); espera(L,2,t); obra(L,t,n,W2_,14,.55)
    t0 = etapa('DAY 30',10.8,(2,2),f30,lambda t: num((5+max(0,t*.28))*100/18)+'%',[('Almost ready\nto start.',570,SUELOS[1]-165,1.2,5.4,0,52)]); [v.son(t0+(k+.8)/W2_,'pala',.40) for k in range(13)]; carta(v,100,1.5)
    # DAY 100: el puente se cae
    d3 = 32.1-v.dur; TS = 2.0; NB = 13
    gl3 = lambda t: max(.06,.72-1.3*max(0,t-TS))+.62*ramp(t,5.6,6.8)
    def f100(L, t):
        c = L.c; u = t-TS; y = SUELOS[2]
        if u < 0: fila(c,2,t,NB+.0); espera(L,2,t); obra(L,t,NB+(.0),1.25,15,gl3(t))
        else:
            r = random.Random(6); fila(c,2,t,0,lp(.5,.28,ramp(u,.5,2)))
            for k in range(NB):
                w = u-(NB-1-k)*.045-.12; X = XI+PW*(k+.5)
                if w < 0: tabla(c,X,y+2*math.sin(t*60+k),PW)
                elif w < 1.4: tabla(c,X+(r.random()-.5)*160*w,y+900*w*w,PW,w*(4*r.random()-2)*2,max(0,1-w/1.1))
            espera(L,2,t,quieto(t,.45)); k1 = min(1,u/.62); x = lp(XI+PW*NB-52,XI-70,k1)
            if u < .62: p = corre_l(-u*3.1); H = en_suelo(p,x,y,SP,15); H = izq(H,x); Y = -34*math.sin(math.pi*k1); H = {q: ([[(a,b+Y) for a, b in s_] for s_ in w_] if q == 'seg' else w_ if q == 's' else (w_[0],w_[1]+Y)) for q, w_ in H.items()}
            else:
                p = mezcla(quieto(t,.1),rodillas(t,.55),ramp(u,.75,1.35))
                if t > 5.7: p = mezcla(rodillas(t,.55),martilla((t-6.2)*1.25 if t > 6.2 else 0),ramp(t,5.7,6.2))
                H = en_suelo(p,lp(XI-70,XI-52,ramp(t,5.7,6.2)),y,SP,15)
            pinta(L,H,1.,gl3(t),15); t > 5.9 and martillo(c,H,.6)
            if t > 6.75: tabla(c,XI+PW/2,y-30*(1-ease_out_back((t-6.75)/.15)),PW)
    n3 = lambda t: '72%' if t < TS+.1 else num(72.3*(1-ramp(t,TS+.1,TS+.95)))+'%' if t < 6.75 else '5%'
    t0 = etapa('DAY 100',d3,(3,3),f100,n3,[('Again.',XI+290,SUELOS[2]-120,5.3,d3+1,1,84)]); v.son(t0+.64,'pala',.4); v.son(t0+1.44,'pala',.4); v.son(t0+TS,'crujido',1.3); v.son(t0+TS+.15,'crujido',1.); v.son(t0+TS+.5,'golpe',.7); [v.son(t0+3.3+k,'latido',1.1) for k in range(3)]; v.son(t0+6.75,'pum',1.)
    def c365(L, t): L.encima = lambda c: tarjeta(c,365,t,1.55)
    t0 = v.escena('+365',D-v.dur,c365); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    # DAY 365: última tabla, cruza, abrazo
    d4 = 9.6; TC, TL = 1.7, 3.9; XE = 882
    def f365(L, t):
        c = L.c; y = SUELOS[2]; n = 15+min(3,max(0,(t+.12)*2.6)); fila(c,2,t,n,.5+.5*ramp(t,3.5,5)); g = 17
        if t < TC: p = mezcla(martilla((t+.12)*2.6),quieto(t),ramp(t,TC-.45,TC)); H = en_suelo(p,XI+PW*n-52-20,y,SP,g); t < TC-.4 and martillo(c,H,.6); espera(L,2,t,mezcla(quieto(t,.45),quieto(t,-.2),ramp(t,.4,1.)))
        elif t < TL: k = (t-TC)/(TL-TC); x0 = XI+PW*18-72; q = k; x = lp(x0,XE-6,ease(k)); p = mezcla(quieto(t),mezcla(anda(q*1.1),quieto(t),ramp(k,.8,1.)),ramp(k,0,.15)); H = en_suelo(p,x,y,SP,g); nino = mezcla(quieto(t),L_((80,350),(110,330),(-20,-256),(24,-256),0,-.2,0),ramp(k,.0,.4)); espera(L,2,t,nino,930+4*math.sin(t*14)*0)
        else:
            u = t-TL; ab = L_((150,-80),(140,-96),(-120,-120),(104,-132),.24,.10,0,kn=(1.,.6)); alza = L_((104,250),(116,236),(-22,-257),(26,-257),-.05,-.12,0)
            p = mezcla(quieto(t),ab,ramp(u,0,.4)); p = mezcla(p,alza,ramp(u,2.3,3.1)); H = en_suelo(p,XE-6,y,SP,g); sub = ramp(u,2.3,3.1); hx, hy = (H['hl'][0]+H['hr'][0])/2, (H['hl'][1]+H['hr'][1])/2; xn = lp(930,924,ramp(u,0,.4)); pn = mezcla(L_((120,190),(130,170),(-20,-256),(24,-256),.12,.2,0),L_((70,380),(-60,385),(-40+20*math.sin(t*7),-240),(50-20*math.sin(t*7),-236),0,-.2,0),sub); pn = mezcla(quieto(t,-.2),pn,ramp(u,0,.35)); HN = en_suelo(pn,xn,y,.27,17) if sub == 0 else huesos(pn,lp(xn,hx+4,sub),lp(y-6-256*.27,hy-10,sub),.27); pinta(L,HN if sub > .5 else izq(HN,xn),1.,.35*ramp(u,.3,2),17)
        pinta(L,H,1.,1.+.12*math.sin(t*6),g,.2)
    t0 = etapa('DAY 365',d4,(5,5),f365,lambda t: num((15+min(3,max(0,(t+.12)*2.6)))*100/18+.01)+'%' if t < TL+2.2 else '',[('You came.',650,SUELOS[2]-175,TL+.5,TL+2.6,0,62)],True); v.son(t0,'golpe',1.4); [v.son(t0+k*.385+.2,'pala',.6) for k in range(3)]; [v.son(t0+TC+.3+k*.36,'paso',.7) for k in range(5)]; v.son(t0+TL+.2,'cristal',1.); v.son(t0+TL+2.5,'publico',.6)
    # final: por su puente cruzan todos
    d5 = 56.4-v.dur; SU = 1180; A_, B_ = 230, 800; sg = .42
    def puente_y(x): u = clamp((x-A_)/(B_-A_)); return SU+34*4*u*(1-u)
    def gente(i): r = random.Random(i*13+1); return dict(t0=4.2+i*.42-(i > 8)*(i-8)*.17,v=112+20*r.random(),s=sg*(.72+.34*r.random()),ph=r.random())
    def final(L, t):
        c = L.c; z = lp(1.7,1.,ease(t/3.4)); fx_, fy_ = lp(830,540,ease(t/3.4)), lp(1040,960,ease(t/3.4)); am = ramp(t,.5,13.2); c.save(); L.r.save()
        for q in (c,L.r): q.translate(540,960); q.scale(z,z); q.translate(-fx_,-fy_)
        cielo(c,am,540,SU+60-330*am,1920,165)
        for j, (b, q) in enumerate(((SU+40,(.20,.09,.07)),(SU+130,(.10,.05,.045)))):
            c.new_path(); c.move_to(-900,3000); [c.line_to(x,b+50*math.sin(x*.006+j*2)+24*math.sin(x*.017+j)) for x in range(-900,2000,40)]; c.line_to(2000,3000); c.close_path(); g = cairo.LinearGradient(0,b-40,0,b+420); g.add_color_stop_rgb(0,q[0]*(1+am),q[1]*(1+am),q[2]); g.add_color_stop_rgb(1,.016,.010,.013); c.set_source(g); c.fill()
        for x0, x1, q in ((-900,A_,1),(B_,2000,-1)):
            r = random.Random(q+5); c.new_path(); c.move_to(x0,SU); c.line_to(x1,SU); X = x1 if q > 0 else x0; pts = [(X-q*(k*7+r.random()*36),SU+k*75) for k in range(1,14)]
            if q > 0: [c.line_to(*p) for p in pts]; c.line_to(x0,SU+1200)
            else: c.line_to(x1,SU+1200); [c.line_to(*p) for p in reversed(pts)]
            c.close_path(); g = cairo.LinearGradient(0,SU,0,SU+600); g.add_color_stop_rgb(0,.20,.12,.085); g.add_color_stop_rgb(1,.045,.032,.028); c.set_source(g); c.fill_preserve(); c.set_line_width(4); c.set_source_rgb(.36,.22,.15); c.stroke(); c.rectangle(x0,SU-3,x1-x0,7); c.set_source_rgb(1,.64,.36); c.fill()
        n = 24; w = (B_-A_)/n
        for k in range(n): x = A_+w*(k+.5); tabla(c,x,puente_y(x),w,math.atan2(puente_y(x+4)-puente_y(x-4),8),1.,1.1)
        c.set_line_width(5); c.set_source_rgb(.95,.70,.42); c.move_to(A_-6,SU-74); [c.line_to(x,puente_y(x)-74+16*math.sin(math.pi*(x-A_)/(B_-A_))) for x in range(A_,B_+1,15)]; c.stroke(); [((c.move_to(x,puente_y(x)),c.line_to(x,puente_y(x)-74+16*math.sin(math.pi*(x-A_)/(B_-A_))),c.stroke())) for x in range(A_,B_+1,95)]
        for i in range(30):                                                             # soñador, planificador... y una multitud
            G_ = gente(i); x = -60+G_['v']*(t-G_['t0'])
            if i < 2: x = lp(-60,A_-46-82*i,ramp(t,1.8+.3*i,3.4+.3*i)) if t < G_['t0']+.6 else A_-46-82*i+G_['v']*(t-G_['t0']-.6)
            if x < -50: continue
            x = min(x,1200); quiet = i < 2 and 3.7 < t < G_['t0']+.6; s = sg*(1. if i < 2 else G_['s']/sg); p = quieto(t+i,-.1) if quiet else anda(x/(4*78*s)+G_['ph']); yy = puente_y(x) if A_ < x < B_ else SU; k = min(1,.62+.38*ramp(x,A_-100,A_+300)) if i < 2 else .92; H = en_suelo(p,x,yy,s); pinta(L,H,k); i == 1 and x < B_ and plano(c,H,t) if quiet else 0
        xh = 905; ll = L_((120-44*math.sin(t*6),330+20*math.cos(t*6)),(40,-50),(-20,-258),(24,-258),0,-.05,0); H = en_suelo(mezcla(quieto(t),ll,ramp(t,2.2,2.7)*(1-ramp(t,6.4,7.))),xh,SU,.50,17); pinta(L,izq(H,xh),1.,1.1+.2*am,17,.2); pinta(L,izq(en_suelo(L_((60,340+14*math.sin(t*9)),(-50,-40),(-20,-257),(24,-257),0,-.1,abs(8*math.sin(t*4.5))),985,SU,.30,17),985),1.,.35,17); c.restore(); L.r.restore(); polvo(c,t)
        def enc(c): frase(c,'COME.',830,800,fr(t,2.4,5.6),ROJO,100); pregunta(c,t-8.3)
        L.encima = enc
    t0 = v.escena('final',d5,final); v.son(t0+.05,'cristal',.9); v.son(t0+2.4,'golpe',.6); [v.son(t0+4.2+k*.3,'paso',.35) for k in range(28)]; v.son(t0+8.3,'golpe',1.); v.son(t0+8.35,'cristal',.9); v.son(t0+8.5,'publico',.9)
    return v
