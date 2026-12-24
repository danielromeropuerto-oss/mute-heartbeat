"""TALENT vs EFFORT vs OBSESSION: 365 días empujando la misma roca. La roca no cambió. Él sí."""
import motor
from vs import *
PAL = ('TALENT','EFFORT','OBSESSION'); XR = 730; RR = 128
def roca(c, x, suelo, r_, rot=0., cy=None, seed=2, luz=0.):
    y = suelo-r_*.93 if cy is None else cy; r = random.Random(seed); n = 13; pts = [((.90+.13*r.random())*r_*math.cos(i*2*math.pi/n),(.90+.13*r.random())*r_*math.sin(i*2*math.pi/n)) for i in range(n)]
    c.save(); c.translate(x,y); c.rotate(rot); c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_line_join(1); c.set_line_width(max(6,r_*.055)); c.set_source_rgb(.50+.4*luz,.34+.22*luz,.24+.1*luz); c.stroke_preserve(); g = cairo.RadialGradient(-r_*.35,-r_*.4,r_*.1,0,0,r_*1.1); g.add_color_stop_rgb(0,.235,.175,.145); g.add_color_stop_rgb(1,.085,.060,.050); c.set_source(g); c.fill()
    c.set_line_width(max(3,r_*.022)); c.set_source_rgba(0,0,0,.45); c.set_line_cap(1)
    for i in range(5): a = r.random()*6.28; q = r_*(.15+.5*r.random()); c.move_to(q*math.cos(a),q*math.sin(a)); c.line_to(q*math.cos(a)+r_*(r.random()-.5)*.6,q*math.sin(a)+r_*(r.random()-.5)*.6); c.stroke()
    c.restore()
def fila(c, i, t, luz=0., hueco=0.):
    """suelo + pared con la salida tapada por la roca"""
    y = SUELOS[i]
    if luz > 0:
        c.save(); c.set_operator(cairo.OPERATOR_ADD); g = cairo.LinearGradient(1080,0,120,0); g.add_color_stop_rgba(0,1,.74,.42,.85*luz); g.add_color_stop_rgba(.4,1,.5,.22,.28*luz); g.add_color_stop_rgba(1,1,.4,.15,0); c.set_source(g); c.new_path(); c.move_to(1080,y-262); c.line_to(200,y-120); c.line_to(200,y); c.line_to(1080,y); c.close_path(); c.fill(); c.restore()
    c.rectangle(0,y,WW,13); c.set_source_rgb(.030,.022,.018); c.fill(); c.rectangle(0,y,WW,5); c.set_source_rgb(.62,.40,.25); c.fill()
def video():
    D = 33.65; T_ = dict(titulo='Talent vs Effort vs Obsession: 365 Days Pushing the Same Rock 🪨',descripcion="The rock didn't change. He did.\n\nWhich one are you?\n\n#shorts #motivation #discipline #obsession #stickman",etiquetas=['talent vs effort vs obsession','motivation','discipline','obsession','mindset','365 days','never give up','stickman animation'],comentario='Which one are you? Be honest 👇')
    v = VideoVS('17_roca_vs',T_,musica(151)); v.son(.15,'pum',.7); S3 = .50; XH = lambda s: XR-RR*.93-286*s+6
    PA, PB, PC = 5.2/.98, 5.2, 9.6
    ciclo = lambda t, w: max(0,t)*w
    def emp(t, w): return empuja(2*math.pi*ciclo(t,w)-math.pi/2)
    def dia1(L, t):
        c = L.c; fondo(c,t,.4); focos(c,t,SUELOS)
        for i in range(3): fila(c,i,t); roca(c,XR+(1.6*math.sin(t*40) if i == 0 and 2. < t < 5.2 and math.sin(t*6) > .3 else 0),SUELOS[i],RR,seed=2)
        for i, (s, g, m, t1, w, gl) in enumerate(((.56,18,.75,1.55,1.05,0),(.51,14,.12,1.75,.92,0),(.48,11,0,1.40,1.55,.34*ramp(t,.3,1.4)))):
            xh = XH(s)
            if t < t1: k = t/t1; x = lp(-90-60*i,xh,k); p = anda(k*(xh+90+60*i)/(4*78*s)); p = mezcla(p,emp(0,1),ramp(t,t1-.25,t1))
            else: x = xh; p = emp(t-t1,w)
            if i == 0 and t > 5.4:
                u = t-5.4; x = lp(xh,xh+50,ease(u/.9)); p = mezcla(emp(5.4-t1,w),mezcla(quieto(t,-.2),sienta_l(t,.15,-.30),ramp(u,.55,1.3)),ramp(u,0,.45)); H = en_suelo(p,x,SUELOS[0],s,g); k = ramp(u,.3,.5); H = izq(H,x) if u > .4 else H; pinta(L,H,1-.42*ramp(u,1.3,2.6),0,g,m); continue
            pinta(L,en_suelo(p,x,SUELOS[i],s,g),1.,gl,g,m)
        polvo(c,t)
        def enc(c):
            n = [num(max(0,min(t,5.3)-1.55)*1.05+.5),num(max(0,t-1.75)*.92+.5),num(max(0,t-1.40)*1.55+.5)]; gancho(c,t,'WHO MOVES','THE ROCK?'); a = ramp(t,1.55,1.85); hud_filas(c,'DAY 1',PAL,n,'PUSHES',(t < 5.5,1,1),a); frase(c,'Boring.',300,SUELOS[0]-150,fr(t,7.1,10.6)); negro(c,ramp(t,10.55,10.95))
        L.encima = enc
    v.escena('dia1',11.,dia1); [v.son(1.6+k*.645,'pala' if 0 else 'paso',.55) for k in range(14)]; v.son(5.4,'pum',.4)
    carta(v,30,1.5)
    def etapa(dia, dur, f3, n2, n3, dich, extra=None, ult=False, mus=(0,0,0)):
        def f(L, t):
            c = L.c; fondo(c,t,.4); focos(c,t,SUELOS); lu = extra(t) if extra else 0
            for i in range(3): fila(c,i,t,lu if i == 2 else 0); i < 2 and roca(c,XR,SUELOS[i],RR)
            x0 = XH(.56)+50; H = en_suelo(sienta_l(t,.15+(-.5*ramp(t,3.0,3.6) if ult else 0),-.30),x0,SUELOS[0],.56,18); pinta(L,izq(H,x0),.55 if not ult else .55+.3*ramp(t,3.,3.8),0,18,.75)
            if ult and t > 3.2: H = en_suelo(mezcla(emp(3.2,.8),quieto(t,.25),ramp(t,3.2,3.8)),XH(.52)-215*ramp(t,3.1,3.9),SUELOS[1],.52,15); pinta(L,H,1.,0,15,.3)
            else: pinta(L,en_suelo(emp(t,.72),XH(.52),SUELOS[1],.52,15),1.,0,15,mus[1])
            f3(L,t); polvo(c,t)
            def enc(c):
                hud_filas(c,dia,PAL,('4',num(n2(t)),num(n3(t)) if n3(t) is not None else ''),'PUSHES',(0,1,1),1.,max(0,1-(t*2.2%1)*3)*.6 if ult and t < 1.6 else 0)
                for s, x, y, a, z, q, sz in dich: frase(c,s,x,y,fr(t,a,z),ROJO if q else (.86,.85,.82),sz)
                if not ult: negro(c,max(1-ramp(t,0,.3),ramp(t,dur-.35,dur)))
                else: destello(c,t)
            L.encima = enc
        return v.escena(dia,dur,f)
    def f30(L, t): roca(L.c,XR,SUELOS[2],RR); pinta(L,en_suelo(emp(t,1.7),XH(.52),SUELOS[2],.52,14),1.,.55+.05*math.sin(t*3),14,.35)
    t0 = etapa('DAY 30',10.8,f30,lambda t: 214+t*.72,lambda t: 2380+t*1.7,[('Tomorrow.',300,SUELOS[0]-150,1.2,5.2,0,56)],None,mus=(0,.2,0)); [v.son(t0+.3+k*.588,'paso',.5) for k in range(17)]
    carta(v,100,1.5); d3 = 32.1-v.dur; TS = 2.3
    gl3 = lambda t: max(.06,.70-1.1*max(0,t-TS))+.62*ramp(t,6.0,7.0)
    def f100(L, t):
        roca(L.c,XR,SUELOS[2],RR); s, g, m = .555, 17, .85; x = XH(s); u = t-TS; p = emp(t,.95)
        if u > 0: p = mezcla(emp(TS,.95),rodillas(t,.55),ramp(u,0,.6)); p = mezcla(p,{**rodillas(t,.32,.10),'hl':(120,120),'hr':(134,100)},ramp(u,2.0,2.7)); x = lp(x,x-14,ramp(u,0,.6))
        pinta(L,en_suelo(p,x,SUELOS[2],s,g),1.,gl3(t),g,m)
    t0 = etapa('DAY 100',d3,f100,lambda t: 690+t*.72,lambda t: 8904+min(t,TS)*.95,[("The rock didn't change.",540,SUELOS[2]+100,TS+1.0,d3+1,1,68)],None,mus=(0,.28,0)); v.son(t0+TS+.35,'pum',.9); [v.son(t0+TS+1.2+k,'latido',1.1) for k in range(4)]
    def c365(L, t): L.encima = lambda c: tarjeta(c,365,t,1.55)
    t0 = v.escena('+365',D-v.dur,c365); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    # DAY 365: la levanta
    s6, g6, m6 = .70, 21, 1.25; d4 = 9.6; T1, T2, T3 = 1.7, 2.9, 4.6; VW = 125
    def f365(L, t):
        c = L.c; y = SUELOS[2]; x = XH(s6)+10; ry = y-RR*.93; rx = XR; rot = 0; cargado = mezcla(quieto(t),L_((-52,385),(66,385),(-62,-248),(66,-248),0,-.10,0),1)
        if t < T1: k = ease(t/T1); rx = XR+34*k; rot = .28*k; p = empuja(t*9-1.5); x += 34*k
        elif t < T2: k = ease((t-T1)/(T2-T1)); p = mezcla(empuja(T1*9-1.5),L_((190,-60),(170,-80),(-95,-165),(70,-175),.42,-.35,0),k); x = lp(x+34,XR-RR-70,k); rx = XR+34; rot = .28
        else: k = ease((t-T2)/(T3-T2)); x = XR-RR-70; p = mezcla(L_((190,-60),(170,-80),(-95,-165),(70,-175),.42,-.35,0),cargado,k); rx = XR+34; rot = .28
        xw = max(0,t-T3-.7)*VW
        if xw > 0: w_ = anda(xw/(4*78*s6)); p = {**w_,'hl':cargado['hl'],'hr':cargado['hr'],'lean':.0}; p = mezcla(cargado,p,ramp(t,T3+.7,T3+1.)); x += xw
        H = en_suelo(p,x,y,s6,g6)
        if t >= T2: k = ease((t-T2)/(T3-T2)); hx_, hy = (H['hl'][0]+H['hr'][0])/2, min(H['hl'][1],H['hr'][1]); q = ease((k-.0)); rx, ry = lp(XR+34,hx_+4,q), lp(y-RR*.93,hy-RR*.80,q); rot = .28-.5*q
        tem = 3*math.sin(t*55)*(1 if t < T3-.3 else 0); roca(c,rx+tem,y,RR,rot,ry,luz=.35*ramp(t,T2,T3)); pinta(L,H,1.,1.05+.12*math.sin(t*6),g6,m6); polvareda(c,XR-60,y,(t-.05)/.9,1.4)
    t0 = etapa('DAY 365',d4,f365,lambda t: 2410+min(t,3.2)*.72,lambda t: 31536+min(t,T1)*2.2 if t < T3+1.2 else None,[('I DID.',300,SUELOS[2]-30-140,T3-.3,T3+3.3,1,92)],lambda t: ramp(t,.1,1.2)*.35+.65*ramp(t,T2,T3+1.5),True)
    v.son(t0,'golpe',1.4); v.son(t0+.05,'crujido',1.); v.son(t0+T2,'subida:1.5',.7); v.son(t0+T3-.05,'golpe',1.1); [v.son(t0+T3+.9+k*.70,'pum',.6) for k in range(6)]
    # final: una roca más grande
    SU = 1330; RG = 430; XG = 800; d5 = 56.4-v.dur; s7, g7, m7 = .50, 21, 1.25
    def final(L, t):
        c = L.c; mov = 0 if t < 7.2 else 26*(t-7.2)+9*(t-7.2)**2; am = ramp(t,5.5,13.2); z = lp(1.32,1.,ease((t-1.)/3.2)); fx_, fy_ = lp(330,540,ease((t-1.)/3.2)), lp(1130,960,ease((t-1.)/3.2)); c.save(); L.r.save()
        for q in (c,L.r): q.translate(540,960); q.scale(z,z); q.translate(-fx_,-fy_)
        cielo(c,am,700,SU-330-60*am,SU,175); xg = XG+mov; c.rectangle(-900,SU,2900,2000); g = cairo.LinearGradient(0,SU,0,SU+520); g.add_color_stop_rgb(0,.13+.1*am,.075+.05*am,.05); g.add_color_stop_rgb(1,.015,.011,.010); c.set_source(g); c.fill(); c.rectangle(-900,SU-4,2900,8); c.set_source_rgb(1,.62,.34); c.fill()
        TL = 2.3; x = lp(-60,250,min(1,t/1.7)); carg = L_((-52,385),(66,385),(-62,-248),(66,-248),0,-.10,0)
        if t < 1.7: w_ = anda(t/1.7*310/(4*78*s7)); p = {**w_,'hl':carg['hl'],'hr':carg['hr'],'lean':0.}
        elif t < TL+.5: p = mezcla(carg,L_((-190,300),(-160,330),(-62,-240),(76,-240),-.28,-.1,0),ramp(t,TL-.45,TL)); p = mezcla(p,quieto(t),ramp(t,TL+.1,TL+.5))
        else: p = quieto(t,-.30*ramp(t,2.8,3.5))
        xa = xg-RG*.985-286*s7+30
        if t > 4.3: k = min(1,(t-4.3)/.9); x = lp(250,XG-RG*.985-286*s7+30,k); p = mezcla(mezcla(quieto(t,-.3),anda(k*.35),ramp(t,4.3,4.5)),empuja(t*8),ramp(t,4.9,5.3))
        if t > 5.3: x = xa; p = empuja(t*(5 if t < 7.2 else 4)); 
        if t > 7.2: w_ = anda(mov/(4*78*s7),70,34,.5,226); p = mezcla(p,{**w_,'hl':(280,145),'hr':(272,100),'lean':.55,'head':-.14},ramp(t,7.2,7.7))
        roca(c,xg+(2.5*math.sin(t*50) if 5.6 < t < 7.4 else 0),SU,RG,mov/RG,seed=8,luz=.5*am); H = en_suelo(p,x,SU,s7,g7)
        if t < TL: hx_, hy = (H['hl'][0]+H['hr'][0])/2, min(H['hl'][1],H['hr'][1]); roca(c,hx_+3,SU,92,-.2,hy-74)
        else:
            u = t-TL; X = 250-70-420*u; Y = min(SU-86,SU-430-220*u+1500*u*u); roca(c,X,SU,92,-u*5,Y)
        polvareda(c,60,SU,(t-TL-.62)/.8,1.5); polvareda(c,xg-RG*.4,SU,((t-7.2)%1.3)/1.3 if t > 7.2 else 0,1.6); pinta(L,H,1.,1.1+.25*am,g7,m7); c.restore(); L.r.restore(); polvo(c,t)
        def enc(c): frase(c,'NEXT.',235,790,fr(t,3.2,6.0),ROJO,92); pregunta(c,t-8.3); 1 if t > .3 else negro(c,1-t/.3)
        L.encima = enc
    t0 = v.escena('final',d5,final); v.son(t0+2.0,'whoosh',.9); v.son(t0+2.95,'golpe',.8); v.son(t0+3.2,'pum',.8); v.son(t0+5.6,'crujido',.8); v.son(t0+6.4,'crujido',.9); v.son(t0+7.2,'golpe',1.2); v.son(t0+7.3,'publico',.8); v.son(t0+8.3,'golpe',.9); v.son(t0+8.35,'cristal',.9)
    return v
