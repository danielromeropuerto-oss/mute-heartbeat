"""EGO vs OBSESSION: 365 días de dominadas. El que hacía cero acaba levantando al que se reía."""
from vs import *
XS = (285,795); S_ = .90; SUE = 1500; BAR = 790; PIE = SUE-258*S_-6; TOP = 172
def barra(c, x, y=BAR, su=SUE, k=1.):
    c.set_line_cap(1)
    for w, col in ((26*k,(.02,.015,.013)),(15*k,(.40,.29,.22))):
        c.set_line_width(w); c.set_source_rgb(*col)
        for q in (-1,1): c.move_to(x+q*185*k,su); c.line_to(x+q*185*k,y); c.stroke()
    c.set_line_width(24*k); c.set_source_rgb(.02,.015,.013); c.move_to(x-205*k,y); c.line_to(x+205*k,y); c.stroke(); c.set_line_width(13*k); c.set_source_rgb(.86,.66,.48); c.move_to(x-205*k,y); c.line_to(x+205*k,y); c.stroke()
def suelo(c, luz=0.):
    c.rectangle(-900,SUE,2900,1400); g = cairo.LinearGradient(0,SUE,0,SUE+420); g.add_color_stop_rgb(0,.10+.1*luz,.062+.05*luz,.045); g.add_color_stop_rgb(1,.015,.011,.010); c.set_source(g); c.fill(); c.rectangle(-900,SUE-3,2900,7); c.set_source_rgb(.75,.48,.29); c.fill()
def cuelga(k, t=0, w=88, bal=0.):
    """k: 0 colgado, 1 barbilla por encima"""
    h = lp(398,TOP,k); b = bal*math.sin(t*2.6); q = 20*k; return P((-w-b,h),(w-b,h),(-26+b*1.4,-252+q),(26+b*1.4,-252+q),-.0006*b*4,-.20*k,0,(1.,.3))
yb = lambda k, y=BAR, s=S_: y+lp(398,TOP,k)*s
brazos_arriba = lambda: P((-88,398),(88,398),(-34,-256),(34,-256),0,-.25,0)
musculo = lambda t=0: P((-92,262+6*math.sin(t*3)),(92,262+6*math.sin(t*3)),(-52,-254),(52,-254),0,.12*math.sin(t*1.5),0)
cruzado = lambda t=0: P((58,72),(-58,56),(-46,-256),(46,-256),0,.14+.03*math.sin(t*2),2*math.sin(t*2))
onda = lambda x: .5-.5*math.cos(2*math.pi*x)
def aterriza(u, y0, t, tras):
    """soltarse de la barra: u = segundos desde que se suelta -> pose, y"""
    y = min(PIE,y0+1300*u*u); tf = math.sqrt(max(0,PIE-y0)/1300); p = mezcla(brazos_arriba(),P((-105,40),(105,40),(-62,-190),(62,-190),0,.35,-62),ramp(u,0,tf+.08)); return mezcla(p,tras,ramp(u,tf+.12,tf+.6)), y
def salta(u, d=.75):
    """de pie -> agarra la barra en d s"""
    ag = P((-60,-20),(60,-20),(-62,-190),(62,-190),0,-.2,-62); k = ramp(u,0,d*.45); j = ease(clamp((u-d*.45)/(d*.55)))
    return (mezcla(mezcla(de_pie(0,-.2),ag,k),cuelga(0),j), lp(PIE,yb(0),j))
def mono(L, x, p, y, a=1., glow=0., g=15, mus=0., s=S_, esp=False):
    H = huesos(p,x,y,s); H = izq(H,x) if esp else H; pinta(L,H,a,glow,g,mus); return H
EG, OB = dict(g=20,mus=.85), dict(g=11.5,mus=0.)
def hud2(c, dia, n, vivo, a=1., pulso=0., uds='PULL-UPS'):
    txt(c,dia,540,222,150,W2,a)
    for i, x in enumerate(XS): txt(c,('EGO','OBSESSION')[i],x,322,84,ROJO if i else W2,a); txt(c,str(n[i]),x,472,150+(16*pulso if i else 0),W2 if vivo[i] else (.42,.41,.40),a); txt(c,uds,x,514,34,(.42,.41,.40),a)
def escenario(L, t): c = L.c; fondo(c,t,.55); focos(c,t,(SUE,),1.3); suelo(c); [barra(c,x) for x in XS]
def video():
    D = 33.65; v = VideoVS('21_dominadas_vs',dict(titulo='Ego vs Obsession: 365 Days of Pull-Ups 💪',descripcion="He laughed at zero.\n\n365 days later, he stopped laughing.\n\nWhich one are you?\n\n#shorts #motivation #pullups #obsession #gym",etiquetas=['ego vs obsession','pull ups','gym motivation','discipline','obsession','365 days','calisthenics','stickman animation'],comentario='How many pull-ups can you do? Be honest 👇'),musica(211))
    v.son(.05,'pum',.9)
    # DAY 1 -------------------------------------------------
    RE, TE, F1, J2, F2 = 1.75, 7.43, 3.5, 5.1, 8.0
    def ob1(t):
        tem = 4*math.sin(t*47)
        if t < F1: k = .34*ease(clamp((t-.3)/1.5))*(1-.5*ramp(t,3.,F1)); return cuelga(k), yb(k), tem*(t > .8)
        if t < J2: p, y = aterriza(t-F1,yb(.17),t,de_pie(t,-.25)); return p, y, 0
        if t < J2+.75: p, y = salta(t-J2); return p, y, 0
        if t < F2: k = .40*ease(clamp((t-J2-.8)/1.3))*(1-.6*ramp(t,F2-.4,F2)); return cuelga(k), yb(k), tem
        p, y = aterriza(t-F2,yb(.2),t,de_pie(t,.55)); return p, y, 0
    def dia1(L, t):
        c = L.c; escenario(L,t); k = onda(t*RE)
        if t < TE: p, y = cuelga(k), yb(k)
        else: p, y = aterriza(t-TE,yb(0),t,cruzado(t))
        mono(L,XS[0],p,y,1,0,**EG); p, y, tm = ob1(t); mono(L,XS[1]+tm,p,y,1,.30+.1*math.sin(t*3),**OB); polvareda(c,XS[1],SUE,(t-F1-.25)/.8); polvareda(c,XS[1],SUE,(t-F2-.25)/.8); polvo(c,t)
        def enc(c):
            gancho(c,t,'HE CAN DO','ZERO.',1.7); hud2(c,'DAY 1',(int(min(t,TE)*RE+.5),0),(1,0),ramp(t,1.7,2.0)); frase(c,'Zero? HA.',XS[0],660,fr(t,8.5,10.6),size=66,ancho=460); negro(c,ramp(t,10.55,10.95))
        L.encima = enc
    v.escena('dia1',11.,dia1); [v.son(.28+k/RE,'paso',.5) for k in range(13)]; [v.son(q,'pum',.7) for q in (F1+.28,F2+.28)]; v.son(J2+.7,'golpe',.4); v.son(8.6,'multitud_risa',.6)
    carta(v,30,1.5)
    # DAY 30 ------------------------------------------------
    def enc_(dia, n, vivo, dur, dich, pul=lambda t: 0, fin=True):
        def g(t):
            def enc(c):
                hud2(c,dia,n(t),vivo,1.,pul(t)); [frase(c,s,x,y,fr(t,a,z),ROJO if q else (.86,.85,.82),sz,480) for s, x, y, a, z, q, sz in dich]
                if fin: negro(c,max(1-ramp(t,0,.3),ramp(t,dur-.35,dur)))
                else: destello(c,t)
            return enc
        return g
    r3 = .82; e3 = enc_('DAY 30',lambda t: (13,int(t*r3+.5)),(0,1),10.8,[("I'm a natural.",XS[0],660,1.2,5.2,0,60)])
    def d30(L, t):
        escenario(L,t); k = onda(t*r3); mono(L,XS[0],musculo(t),PIE,.8,0,**EG); mono(L,XS[1]+2*math.sin(t*45)*(k > .3)*ramp(t,5,9),cuelga(k),yb(k),1,.55+.05*math.sin(t*3),g=13,mus=.22); polvo(L.c,t); L.encima = e3(t)
    t0 = v.escena('dia30',10.8,d30); [v.son(t0+.6+k/r3,'paso',.55) for k in range(9)]
    carta(v,100,1.5)
    # DAY 100: se cae, nadie mira ----------------------------
    d3 = 32.1-v.dur; FC = 1.95; J3 = d3-1.75; r4 = 1.05
    e4 = enc_('DAY 100',lambda t: (13,40+int(min(t,FC)*r4+.5)+(t > J3+1.35)),(0,1),d3,[('Rest day.',XS[0],1150,.3,2.3,0,56),("Nobody's\nwatching.",XS[1],640,FC+1.,FC+3.0,0,60),('ONE MORE.',XS[1],660,J3-.6,d3+1,1,84)])
    arrod = lambda t: P((-44,-40),(44,-40),(-70,-112),(70,-112),0,.75,-140+3*math.sin(t*2),(1.,.5))
    def d100(L, t):
        escenario(L,t); mono(L,XS[0],sentado(t,.5),PIE,.42,0,**EG); k = onda(t*r4); u = t-FC
        if u < 0: p, y = cuelga(k), yb(k)
        elif t < J3: p, y = aterriza(u,yb(onda(FC*r4)),t,arrod(t)); p = mezcla(p,de_pie(t,-.3),ramp(t,J3-.7,J3))
        elif t < J3+.75: p, y = salta(t-J3)
        else: k = ease(clamp((t-J3-.8)/.8)); p, y = cuelga(k), yb(k)
        gl = .70 if u < 0 else max(.05,.70-1.2*u)+.95*ramp(t,J3-.6,J3+.6); mono(L,XS[1],p,y,1,gl,g=15,mus=.50); polvareda(L.c,XS[1],SUE,(u-.2)/.9); polvo(L.c,t); L.encima = e4(t)
    t0 = v.escena('dia100',d3,d100); v.son(t0+FC,'crujido',.8); v.son(t0+FC+.3,'pum',1.); [v.son(t0+FC+1.1+k*.95,'latido',1.1) for k in range(4)]; v.son(t0+J3+.7,'golpe',.6)
    t0 = v.escena('+365',D-v.dur,lambda L, t: setattr(L,'encima',lambda c: tarjeta(c,365,t,1.55))); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    # DAY 365: 100 ------------------------------------------
    d4 = 9.4; r5 = 2.5; NE = 5.2; T1 = 8.6; n5 = lambda t: min(100,79+int(min(t,T1)*r5+.5-.0001)); MU = dict(g=19,mus=1.05)
    e5 = enc_('DAY 365',lambda t: (min(13,int(min(t,NE)*1.9+.5)),n5(t)),(1,1),d4,[('HOW?!',XS[0],760+270,6.6,9.3,0,80)],lambda t: max(0,1-(t*r5%1)*2) if t < T1 else 1-ramp(t,T1,T1+.6),False)
    def d365(L, t):
        c = L.c; escenario(L,t); q = .85+.3*ramp(t,0,T1); c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(XS[1],1100,20,XS[1],1100,620); g.add_color_stop_rgba(0,1,.12,.08,.20*q); g.add_color_stop_rgba(1,1,.1,.05,0); c.set_source(g); c.paint(); c.restore(); ke = onda(t*1.9*(1-.05*t))
        if t < NE: ke *= 1-.45*ramp(t,3.2,NE); p, y = cuelga(ke), yb(ke)
        else: p, y = aterriza(t-NE,yb(.3),t,sentado(t,-.35))
        mono(L,XS[0]+3*math.sin(t*50)*(3. < t < NE),p,y,1,0,**EG); k = onda(t*r5) if t < T1 else lp(onda(T1*r5),1,ramp(t,T1,T1+.2)); mono(L,XS[1],cuelga(k),yb(k),1,q,**MU); polvareda(c,XS[0],SUE,(t-NE-.25)/.9,1.4); polvo(c,t); L.encima = e5(t)
    t0 = v.escena('dia365',d4,d365); v.son(t0,'golpe',1.4); [v.son(t0+.2+k/r5,'pum',.5) for k in range(21)]; v.son(t0+NE+.3,'golpe',.7); v.son(t0+T1,'golpe',1.2); v.son(t0+T1+.05,'publico',.8); v.son(t0+T1+.05,'cristal',.8)
    # final: la mano ------------------------------------------
    d5 = 56.4-v.dur; TB, TW, TM, TU, TJ = .15, .75, 2.0, 2.9, 5.6; XO = 505
    def final(L, t):
        c = L.c; am = ramp(t,1.,12.); z = lp(1.,1.20,ease((t-.6)/2.2))-.20*ease((t-TJ)/1.8); cx, cy = lp(540,400,ease((t-.6)/2.2)*(1-ease((t-TJ)/1.8))), lp(960,1150,ease((t-.6)/2.2)*(1-ease((t-TJ)/1.8))); c.save(); L.r.save()
        for q in (c,L.r): q.translate(540,960); q.scale(z,z); q.translate(-cx,-cy)
        cielo(c,am,860,SUE-110-330*am,SUE,135); suelo(c,am); [barra(c,x) for x in XS]
        # obsesión
        if t < TW: p, y = aterriza(t-TB,yb(1),t,quieto(t)) if t > TB else (cuelga(1),yb(1)); x = XS[1]; esp = False
        elif t < TM: k = (t-TW)/(TM-TW); x = lp(XS[1],XO,k); p = anda(k*(XS[1]-XO)/(4*78*S_)); y = PIE; esp = True
        else:
            x = XO; y = PIE; esp = True; m = L_((205,40),(-20,-50),(-60,-240),(70,-240),.34,.10,-10); p = mezcla(quieto(t,.1),m,ramp(t,TM,TM+.5)); p = mezcla(p,quieto(t,-.05),ramp(t,TU+.8,TU+1.3)); emp = L_((150,170),(140,150),(-50,-250),(50,-250),.12,-.35,0); p = mezcla(p,emp,ramp(t,TJ+.6,TJ+1.1))
        ho = mono(L,x,p,y,1,1.05+.2*am,s=S_,esp=esp,**MU)
        # ego
        XG = XS[0]; r6 = .62; u = t-TJ-.85
        if t < TU: p = mezcla(sentado(t,-.35),{**sentado(t,-.35),'hr':(122,150)},ramp(t,TM+.2,TM+.75)); y = PIE
        elif t < TJ: p = mezcla({**sentado(t,-.35),'hr':(122,150)},{**de_pie(t,.1),'hr':(118,60)},ease((t-TU)/.8)); p = mezcla(p,de_pie(t,-.1 if t < 4.6 else -.4),ramp(t,TU+.9,TU+1.4)); y = PIE
        elif u < 0: p, y = salta(t-TJ)
        else: k = onda(u*r6); p, y = cuelga(k), yb(k)
        mono(L,XG,p,y,1,.75*ramp(t,TJ+.8,TJ+2.6),**EG); c.restore(); L.r.restore(); polvo(c,t)
        def enc(c): frase(c,'GET UP.',540,420,fr(t,TM+.1,TU+.9),ROJO,120); frase(c,'TODAY IS YOUR',540,330,fr(t,4.0,6.6),W2,82,960); frase(c,'DAY 1.',540,462,fr(t,4.3,6.6),ROJO,130,960); pregunta(c,t-8.2)
        L.encima = enc
    t0 = v.escena('final',d5,final); v.son(t0+TB+.3,'pum',.9); [v.son(t0+TW+k*.31,'paso',.6) for k in range(4)]; v.son(t0+TU,'whoosh',.6); v.son(t0+4.3,'golpe',.8); v.son(t0+TJ+.7,'golpe',.6); [v.son(t0+TJ+1.65+k/.62,'pum',.6) for k in range(3)]; v.son(t0+8.2,'golpe',1.); v.son(t0+8.25,'cristal',.9)
    return v
