"""COMFORT vs OBSESSION: 365 mañanas a las 5:00. Los dos son la misma persona."""
from vs import *
from flexiones_vs import flex, funde
Y1, Y2 = 930, 1560; SR = .92; XR = 560
def etiqueta(c, y, pal, n, uds, rojo, vivo, a=1., pulso=0.):
    texto_l(c,pal,60,y,84,ROJO if rojo else W2,a); texto_l(c,n,1020,y+14,124+10*pulso,W2 if vivo else (.42,.41,.40),a,True); texto_l(c,uds,1020,y+54,32,(.42,.41,.40),a,True)
def suelo(c, y, gros=13): c.rectangle(-900,y,2900,gros); c.set_source_rgb(.030,.022,.018); c.fill(); c.rectangle(-900,y,2900,5); c.set_source_rgb(.62,.40,.25); c.fill()
def redon(c, x, y, w, h, r): c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def cama(c, x, y, t, s=1., brazo=0., sube=0., a=1., glow=0, L=None, vacia=False):
    """x = cabecero, y = suelo. sube 0 tumbado .. 1 incorporado"""
    c.save(); c.translate(x,y); c.scale(s,s); B = (.42,.29,.21)
    for px in (0,560): c.rectangle(px,-(190 if px == 0 else 120),22,190 if px == 0 else 120); c.set_source_rgb(*B); c.fill()
    c.rectangle(0,-70,580,26); c.set_source_rgb(*B); c.fill(); redon(c,20,-118,545,50,20); c.set_source_rgb(.62,.56,.50); c.fill(); redon(c,28,-152,130,46,22); c.set_source_rgb(.80,.75,.68); c.fill(); b = 4*math.sin(t*1.8)
    if not vacia:
        col = tuple(q*a for q in W2); hx, hy = lp(98,190,sube), lp(-176,-330,sube)-b*.3; c.set_line_cap(1); c.set_line_width(17); c.set_source_rgb(*col); c.move_to(hx+lp(40,6,sube),hy+lp(12,40,sube)); c.line_to(lp(260,205,sube),-140); c.stroke()
        if brazo > 0: sx, sy = hx+lp(60,10,sube), hy+lp(16,70,sube); c.move_to(sx,sy); c.line_to(lp(sx,-20,brazo),lp(sy,-262,brazo)); c.line_to(lp(sx,-88,brazo),lp(sy,-196,brazo)); c.stroke()
        c.arc(hx,hy,38,0,7); c.fill()
    k = 0 if vacia else 1; c.new_path(); c.move_to(lp(150,215,sube),-112); c.curve_to(lp(165,215,sube),-205*k-90*(1-k)-b,260,-196*k-100*(1-k)-b,340,-178*k-105*(1-k)-b); c.curve_to(430,-168*k-105*(1-k),520,-176*k-105*(1-k),566,-128); c.line_to(570,-62); c.line_to(150,-62); c.close_path(); c.set_source_rgb(.22,.25,.36); c.fill_preserve(); c.set_line_width(5); c.set_source_rgb(.36,.41,.56); c.stroke(); c.restore()
def reloj(c, x, y, t, hora='5:00', suena=0., s=1.):
    d = 5*math.sin(t*70)*suena; c.rectangle(x-52*s,y-105*s,104*s,105*s); c.set_source_rgb(.30,.21,.155); c.fill(); redon(c,x-66*s+d,y-172*s,132*s,68*s,12*s); c.set_source_rgb(.035,.03,.035); c.fill_preserve(); c.set_line_width(4*s); c.set_source_rgb(.5,.42,.36); c.stroke(); txt_ = (1,.25,.18) if suena or True else W2; txt(c,hora,x+d,y-119*s,48*s,txt_,1)
    if suena:
        c.set_line_width(6*s); c.set_line_cap(1); c.set_source_rgba(1,.3,.2,suena)
        for q in (-1,1):
            for j in (0,1): c.new_path(); r = (90+26*j+8*math.sin(t*30))*s; c.arc(x,y-138*s,r,(0 if q > 0 else math.pi)-.42,(0 if q > 0 else math.pi)+.42); c.stroke()
def zetas(c, x, y, t, a=1.):
    for j in range(3): u = (t*.38+j/3)%1; texto_l(c,'Z',x+60*u+14*math.sin(u*7),y-150*u,34+34*u,W2,a*.75*math.sin(math.pi*u))
def calle(c, y, d, t):
    """farolas y rayas que pasan; d = metros en px"""
    c.save(); c.rectangle(0,y-440,WW,470); c.clip()
    for i in range(-1,4):
        x = i*620-(d*.62)%620; c.set_line_width(11); c.set_source_rgb(.17,.125,.105); c.move_to(x,y); c.line_to(x,y-385); c.line_to(x+74,y-385); c.stroke(); c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(0,y-380,0,y); g.add_color_stop_rgba(0,1,.62,.28,.30); g.add_color_stop_rgba(1,1,.5,.2,.02); c.set_source(g); c.new_path(); c.move_to(x+56,y-376); c.line_to(x+98,y-376); c.line_to(x+230,y); c.line_to(x-70,y); c.close_path(); c.fill(); c.restore(); c.rectangle(x+50,y-391,54,14); c.set_source_rgb(1,.80,.50); c.fill()
    c.restore()
    for i in range(-1,9): x = i*170-d%170; c.rectangle(x,y+26,84,7); c.set_source_rgba(.62,.44,.32,.55); c.fill()
def cae_agua(c, t, n, nieve=False, y0=1090, y1=1560):
    r = random.Random(5); c.save(); c.rectangle(0,y0,WW,y1-y0); c.clip(); c.set_line_cap(1)
    for i in range(n):
        v = .6+r.random(); x, y = r.random()*1300, r.random()*(y1-y0)
        if nieve: x = (x-t*330*v)%1300-100; y = y0+(y+t*170*v)%(y1-y0); c.arc(x,y,2.5+3.5*r.random(),0,7); c.set_source_rgba(.93,.95,1,.4+.4*r.random()); c.fill()
        else: x = (x-t*420*v)%1300-100; y = y0+(y+t*1250*v)%(y1-y0); c.move_to(x,y); c.line_to(x+11,y-36); c.set_line_width(3); c.set_source_rgba(.75,.85,1,.34); c.stroke()
    c.restore()
cansado = lambda t: L_((92,-116+4*math.sin(t*6)),(80,-120),(-26,-246),(38,-246),.98,-.35+.05*math.sin(t*6),-6+4*math.sin(t*6))
def video():
    D = 33.65; v = VideoVS('24_cama_vs',dict(titulo='Comfort vs Obsession: 365 Mornings at 5 AM ⏰',descripcion="Same alarm. Same person. Two different lives.\n\nWhich one are you?\n\n#shorts #motivation #5am #discipline #running",etiquetas=['comfort vs obsession','5am','wake up early','running motivation','discipline','obsession','365 days','stickman animation'],comentario='Did you hit snooze today? Be honest 👇'),musica(241)); SN, DK = 1.45, 3.
    v.son(.0,'vibra',1.)
    def cuarto(c, t, suena, brazo, sube=0., a=1., z=1.): suelo(c,Y1); reloj(c,140,Y1,t,'5:00',suena); cama(c,245,Y1,t,1.06,brazo,sube,a); sube < .1 and brazo < .3 and zetas(c,400,Y1-240,t,z)
    # DAY 1
    TP, V1 = 5.2, 640
    def dia1(L, t):
        c = L.c; fondo(c,t,.4); focos(c,t,(Y1,Y2),.9); ph = (t/1.95)%1 if t > .35 else 0; br = max(0,math.sin(math.pi*clamp((t%1.95-.55)/.7))); so = 1. if t%1.95 < .92 else 0; d = V1*min(t,TP)+V1*.35*(1-math.exp(-max(0,t-TP)*3)); calle(c,Y2,d,t); cuarto(c,t,so,br,0,1,1); suelo(c,Y2); x = lp(-80,XR,ease(t/1.4)) if t < 1.4 else XR
        p = corre_l(t*1.35)
        if t > TP: p = mezcla(corre_l(TP*1.35),cansado(t),ease((t-TP)/.6)); p = mezcla(p,rodillas(t,.5),ramp(t,8.0,8.7))
        pinta(L,en_suelo(p,x,Y2,SR,12.5),1,.36+.08*math.sin(t*3),12.5,0); polvo(c,t)
        def enc(c):
            gancho(c,t,'5:00 AM.','WHO GETS UP?',1.7); a = ramp(t,1.7,2.0)
            txt(c,'DAY 1',540,232,150,W2,a); etiqueta(c,430,'COMFORT',str(1+int((t+.6)/1.95)),'SNOOZES',0,1,a); etiqueta(c,1110,'OBSESSION','%.1f'%(min(t,TP)*.058),'KM',1,t < TP+.5,a); frase(c,'5 more minutes.',730,Y1-290,fr(t,3.2,6.0),size=54); frase(c,"I can't breathe.",560,Y2+115,fr(t,6.2,9.6),size=62); negro(c,ramp(t,10.55,10.95))
        L.encima = enc
    v.escena('dia1',11.,dia1); [v.son(q*1.95,'vibra',.7) for q in range(1,6)]; [v.son(q*1.95+.92,'pum',.5) for q in range(5)]; [v.son(.2+k*.37,'paso',.55) for k in range(14)]; v.son(8.5,'pum',.6)
    carta(v,30,1.5)
    def etapa(dia, dur, run, ns, km, dich, clima=None, ult=False, room=None):
        def f(L, t):
            c = L.c; fondo(c,t,.4); focos(c,t,(Y1,Y2),.9); d, p, x, gl, g, mus = run(t); calle(c,Y2,d,t); room(c,t) if room else cuarto(c,t,1. if t%2.6 < .9 else 0,max(0,math.sin(math.pi*clamp((t%2.6-.5)/.7))),0,.62); suelo(c,Y2); pinta(L,p if 'seg' in p else en_suelo(p,x,Y2,SR,g),1,gl,g,mus); clima and clima(c,t); polvo(c,t)
            def enc(c):
                txt(c,dia,540,232,150,W2); etiqueta(c,430,'COMFORT',num(ns(t)),'SNOOZES',0,0); etiqueta(c,1110,'OBSESSION',num(km(t)),'KM',1,1,1,max(0,1-(t*2.2%1)*3)*.6 if ult else 0); [frase(c,s,X,Y,fr(t,a,z),ROJO if q else (.86,.85,.82),sz) for s, X, Y, a, z, q, sz in dich]; destello(c,t) if ult else negro(c,max(1-ramp(t,0,.3),ramp(t,dur-.35,dur)))
            L.encima = enc
        return v.escena(dia,dur,f)
    t0 = etapa('DAY 30',10.8,lambda t: (760*t,corre_l(t*1.45),XR,.58+.05*math.sin(t*3),14,.25),lambda t: 214+(t+2)/2.6,lambda t: 96+t*.25,[("It's raining...",730,Y1-290,1.2,5.,0,54)],lambda c, t: cae_agua(c,t,110)); [v.son(t0+.2+k*.345,'paso',.5) for k in range(30)]; v.son(t0,'lluvia:10',.5)
    carta(v,100,1.5); d3 = 32.1-v.dur; TC = 1.9; TL = d3-1.7
    def r100(t):
        u = t-TC; H0 = en_suelo(corre_l(t*1.4),XR,Y2,SR,15); d = 740*min(t,TC)
        if u < 0: return d, H0, XR, .7, 15, .42
        T_ = flex(XR-310,Y2,SR,0,15,0,0,t,1.); H = funde(en_suelo(corre_l(TC*1.4),XR,Y2,SR,15),T_,ease(u/.4)); d += 150*(1-math.exp(-u*4)); gl = max(.04,.7-1.4*u)
        if t > TL: w = t-TL; H = funde(T_,en_suelo(rodillas(t,-.1,.1),XR,Y2,SR,15),ease(w/.6)) if w < .8 else en_suelo(mezcla(rodillas(t,-.1,.1),corre_l(.1+max(0,w-1.1)*1.4),ease((w-.8)/.5)),XR,Y2,SR,15); gl += 1.*ramp(w,-.3,.9); d += 500*max(0,w-1.1)
        return d, H, XR, gl, 15, .42
    t0 = etapa('DAY 100',d3,r100,lambda t: 731+(t+2)/2.6,lambda t: 604,[('Go back to bed.',600,Y2+115,TC+.9,TC+2.8,0,64),('GET UP.',600,Y2+125,TC+3.0,d3+1,1,104)],lambda c, t: cae_agua(c,t,150,True)); v.son(t0+TC+.3,'pum',1.); [v.son(t0+TC+1.+k*.95,'latido',1.1) for k in range(4)]
    t0 = v.escena('+365',D-v.dur,lambda L, t: setattr(L,'encima',lambda c: tarjeta(c,365,t,1.55))); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    d4 = 8.0
    def room4(c, t): cuarto(c,t,0,0,ease((t-3.2)/.7),.62+.38*ramp(t,3.2,4.2),1-ramp(t,2.6,3.1))
    t0 = etapa('DAY 365',d4,lambda t: (1650*t,corre_l(t*2.25),XR+70*ease(t/3),1.05+.12*math.sin(t*6),18,.85),lambda t: 2602,lambda t: 3642+t*1.0,[('Who is that?',760,Y1-330,4.4,7.8,0,60)],None,True,room4); v.son(t0,'golpe',1.4); [v.son(t0+.1+k*.222,'paso',.6) for k in range(35)]; v.son(t0,'whoosh',.8)
    # final: la ventana. Es él mismo.
    SU = 1480; d5 = 56.4-v.dur; WX, WY, WW_, WH = 640, 700, 380, 560; TA, TG, TT, TX = 1.5, 5.3, 7.0, 7.9
    def final(L, t):
        c = L.c
        if t < TX:
            z = 1+.10*ease(t/4)+.12*ease((t-TT)/.9); fx_, fy_ = lp(540,600,ease(t/4)), 1080; c.save(); L.r.save()
            for q in (c,L.r): q.translate(540,1000); q.scale(z,z); q.translate(-fx_,-fy_)
            c.set_source_rgb(.030,.026,.036); c.rectangle(-900,-900,2900,3600); c.fill(); lu = .55+.45*ramp(t,TT-.6,TX)
            c.save(); c.rectangle(WX,WY,WW_,WH); c.clip(); g = cairo.LinearGradient(0,WY,0,WY+WH); g.add_color_stop_rgb(0,.20,.10,.20); g.add_color_stop_rgb(1,1,.50,.22); c.set_source(g); c.paint(); c.arc(WX+290,WY+WH-70,95,0,7); c.set_source_rgb(1,.80,.45); c.fill(); c.restore()
            k = min(1,t/TA); xr = lp(WX+WW_+240,WX+190,ease(k)); p = corre_l(t*2) if k < 1 else quieto(t,.0); p = mezcla(corre_l(TA*2),p,ramp(t,TA,TA+.4)) if k == 1 else p; p = mezcla(p,L_((150,150),(-14,-52),(-20,-258),(24,-258),.08,.05,0),ramp(t,TT-.9,TT-.35)); c.save(); L.r.save()
            for q in (c,L.r): q.rectangle(WX,WY,WW_,WH); q.clip()
            pinta(L,izq(huesos(p,xr,SU-258*SR+20,SR),xr),1,1.05+.2*math.sin(t*4)*.3,18,.85); c.restore(); L.r.restore()
            c.set_line_width(20); c.set_source_rgb(.44,.31,.23); c.rectangle(WX,WY,WW_,WH); c.stroke(); c.rectangle(WX-28,WY+WH,WW_+56,22); c.fill()
            c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(WX,0,0,0); g.add_color_stop_rgba(0,1,.55,.25,.55*lu); g.add_color_stop_rgba(1,1,.4,.15,.05); c.set_source(g); c.new_path(); c.move_to(WX,WY+80); c.line_to(WX,WY+WH); c.line_to(-160,SU+300); c.line_to(-160,SU-350); c.close_path(); c.fill(); c.restore()
            suelo(c,SU); c.rectangle(-900,SU+13,2900,900); c.set_source_rgb(.035,.026,.024); c.fill(); reloj(c,-20,SU,t); fuera = t > TG; cama(c,60,SU,t,.95,0,1.,1.,vacia=fuera)
            if fuera:
                u = t-TG; x0, x1 = 300, 575; k = ease(clamp((u-.55)/1.0)); q = mezcla(sienta_l(t,-.1,-.05),quieto(t,-.05),ease(u/.6)); q = mezcla(q,anda(k*(x1-x0)/(4*78*SR)),ramp(u,.5,.7)*(1-ramp(u,1.4,1.65))); q = mezcla(q,L_((130,150),(-14,-52),(-20,-258),(24,-258),.08,.05,0),ramp(u,1.2,1.75)); pinta(L,en_suelo(q,lp(x0,x1,k),SU,SR,15),1,1.0*ramp(t,TT-.1,TX),15,.1)
            c.restore(); L.r.restore(); polvo(c,t)
            def enc(c): frase(c,'WHO ARE YOU?',360,560,fr(t,TA+.2,TA+1.6),size=72,ancho=640); frase(c,'YOU.',760,450,fr(t,3.2,6.9),ROJO,150); frase(c,'IF YOU GET UP.',540,560,fr(t,3.9,6.9),ROJO,96,960); t > TX-.15 and (c.set_source_rgba(1,.92,.85,ramp(t,TX-.15,TX)),c.paint())
        else:
            u = t-TX; am = ramp(u,0,5.6); c.save(); L.r.save(); z = 1.12-.12*ease(u/3)
            for q in (c,L.r): q.translate(540,1100); q.scale(z,z); q.translate(-540,-1100)
            cielo(c,am,640,SU-120-380*am,SU,175); c.rectangle(-900,SU,2900,1500); g = cairo.LinearGradient(0,SU,0,SU+420); g.add_color_stop_rgb(0,.14+.1*am,.08+.05*am,.05); g.add_color_stop_rgb(1,.015,.011,.010); c.set_source(g); c.fill(); c.rectangle(-900,SU-4,2900,8); c.set_source_rgb(1,.62,.34); c.fill(); d = 1500*u
            for i in range(-2,10): x = i*170-d%170; c.rectangle(x,SU+40,90,8); c.set_source_rgba(1,.7,.45,.5); c.fill()
            k = ease(clamp((u-.5)/2.2)); xa, xb = lp(250,520,k), lp(700,520,k); fa = 1-ramp(u,2.4,2.8)
            pinta(L,en_suelo(corre_l(t*2),xb,SU,1.08,18),1,1.1+.25*am,18,.85)
            if fa > 0: pinta(L,en_suelo(corre_l(t*2),xa,SU,1.08,lp(14,18,k)),1,.9,lp(14,18,k),lp(.1,.85,k))
            if u > 2.55: w = u-2.6; c.save(); c.set_operator(cairo.OPERATOR_ADD); a = max(0,1-w/.8)*min(1,(w+.05)*20); g = cairo.RadialGradient(540,SU-300,10,540,SU-300,300+900*max(0,w)); g.add_color_stop_rgba(0,1,.7,.45,.9*a); g.add_color_stop_rgba(1,1,.3,.1,0); c.set_source(g); c.paint(); c.restore()
            c.restore(); L.r.restore(); polvo(c,t)
            def enc(c): pregunta(c,u-2.6); u < .4 and (c.set_source_rgba(1,.92,.85,1-u/.4),c.paint())
        L.encima = enc
    t0 = v.escena('final',d5,final); [v.son(t0+k*.25,'paso',.6) for k in range(6)]; v.son(t0+3.2,'golpe',.9); v.son(t0+3.9,'latido',1.); v.son(t0+TG+.3,'pum',.6); [v.son(t0+TG+.7+k*.35,'paso',.5) for k in range(3)]; v.son(t0+TX-.6,'whoosh',.8); v.son(t0+TX,'cristal',1.); [v.son(t0+TX+.1+k*.25,'paso',.6) for k in range(22)]; v.son(t0+TX+2.6,'golpe',1.2); v.son(t0+TX+2.6,'publico',.6)
    return v
