"""MOTIVATION vs DISCIPLINE vs OBSESSION: 365 días de flexiones. 'Who would notice?' 'I would.'"""
from vs import *
PAL = ('MOTIVATION','DISCIPLINE','OBSESSION'); X0 = 215; SF = .97
LB, LP, HM = 488, 300, 462
def flex(x, su, s, k, g=15, aire=0., cab=.10, t=0, plano=0.):
    """x = pies. k 1 arriba, 0 abajo. aire = altura de las manos (palmada). plano 1 = tumbado boca abajo"""
    hn = lp(lp(58,200,k),20,plano)+aire; a = math.asin(min(.9,hn/LB)); w = lambda q: (x+s*q[0],su-g*s*.5-s*q[1]); ne = (LB*math.cos(a),LB*math.sin(a)); hip = (LP*math.cos(a),LP*math.sin(a)+5); m0 = (HM,aire); m = tuple(lp(m0[i],(LB+212,8)[i],plano) for i in (0,1)); m = (lp(m[0],ne[0]-30,ramp(aire,8,45)),m[1]+aire*.35)
    el, h = ik(ne,m,122,122,(-1,.5)); h2 = (m[0]+16,m[1]); e2, h2 = ik(ne,h2,122,122,(-1,.35)); c = a+cab-.45*plano; hd = (ne[0]+58*math.cos(c),max(40,ne[1]+58*math.sin(c))); kn = (LP/2*math.cos(a),LP/2*math.sin(a)+2)
    return dict(seg=[[w(q) for q in V] for V in ((ne,hip),(ne,el,h),(ne,e2,h2),(hip,kn,(0,8)),(hip,kn,(-10,6)))],head=w(hd),hl=w(h),hr=w(h2),fl=w((0,8)),fr=w((-10,6)),s=s)
def funde(A, B, k): f = lambda a, b: (lp(a[0],b[0],k),lp(a[1],b[1],k)); return {q: ([[f(a,b) for a, b in zip(*z)] for z in zip(A[q],B[q])] if q == 'seg' else lp(A[q],B[q],k) if q == 's' else f(A[q],B[q])) for q in A}
onda = lambda x: .5+.5*math.cos(2*math.pi*x)
def fila(c, i, luz=0.): y = SUELOS[i]; c.rectangle(0,y,WW,13); c.set_source_rgb(.030,.022,.018); c.fill(); c.rectangle(0,y,WW,5); c.set_source_rgb(.62,.40,.25); c.fill()
def video():
    D = 33.65; v = VideoVS('22_flexiones_vs',dict(titulo='Motivation vs Discipline vs Obsession: 365 Days of Push-Ups 🔥',descripcion='Motivation started strong. Look who was still there on day 365.\n\nWhich one are you?\n\n#shorts #motivation #discipline #pushups #obsession',etiquetas=['motivation vs discipline vs obsession','push ups','discipline','gym motivation','obsession','365 days','never give up','stickman animation'],comentario='Drop and give me 10. Who did it? 👇'),musica(222)); v.son(.05,'pum',.9)
    M, O_ = dict(g=16,mus=.35), dict(g=11.5,mus=0.); RM, TM = 2.3, 5.65; RD = .85; RO = .42
    tumb = lambda t: flex(X0,SUELOS[0],SF,0,16,0,0,t,1.)
    def dia1(L, t):
        c = L.c; fondo(c,t,.4); focos(c,t,SUELOS); [fila(c,i) for i in range(3)]; H = flex(X0,SUELOS[0],SF,onda(t*RM),16)
        if t > TM: H = funde(H if t < TM+.02 else flex(X0,SUELOS[0],SF,onda(TM*RM),16),tumb(t),ease((t-TM)/.5))
        pinta(L,H,1-.4*ramp(t,7,9),0,**M); pinta(L,flex(X0,SUELOS[1],SF,onda(t*RD),14),1,0,14,.12); k = onda(t*RO); pinta(L,flex(X0+3*math.sin(t*46)*(math.sin(2*math.pi*t*RO) < 0),SUELOS[2],SF,k,11.5),1,.34,**O_); polvo(c,t)
        def enc(c): gancho(c,t,'WHO LASTS','365 DAYS?',1.6); hud_filas(c,'DAY 1',PAL,[str(int(q+.05)) for q in (min(t,TM)*RM,t*RD,t*RO)],'PUSH-UPS',(t < TM+.3,1,1),ramp(t,1.6,1.9)); frase(c,'Too easy.',600,SUELOS[0]-150,fr(t,TM+1.,9.6)); negro(c,ramp(t,10.55,10.95))
        L.encima = enc
    v.escena('dia1',11.,dia1); [v.son((k+.5)/RM,'paso',.5) for k in range(13)]; v.son(TM+.3,'pum',.6)
    carta(v,30,1.5)
    def etapa(dia, dur, f3, n2, n3, dich, md=.12, ult=False, ego=None):
        def f(L, t):
            c = L.c; fondo(c,t,.4); focos(c,t,SUELOS); [fila(c,i) for i in range(3)]; H, a = ego(t) if ego else (tumb(t),.45); pinta(L,H,a,0,**M); pinta(L,flex(X0,SUELOS[1],SF,onda(t*RD),15),1,0,15,md); f3(L,t); polvo(c,t)
            def enc(c):
                hud_filas(c,dia,PAL,('13',num(n2(t)),num(n3(t))),'PUSH-UPS',(0,1,1),1.,max(0,1-(t*2.2%1)*3)*.6 if ult else 0); [frase(c,s,x,y,fr(t,a_,z),ROJO if q else (.86,.85,.82),sz) for s, x, y, a_, z, q, sz in dich]
                destello(c,t) if ult else negro(c,max(1-ramp(t,0,.3),ramp(t,dur-.35,dur)))
            L.encima = enc
        return v.escena(dia,dur,f)
    def f30(L, t): pinta(L,flex(X0,SUELOS[2],SF,onda(t*1.15),14),1,.58,14,.30)
    t0 = etapa('DAY 30',10.8,f30,lambda t: 290+t*RD,lambda t: 1500+t*1.15,[('On Monday...',600,SUELOS[0]-140,1.2,5.2,0,58)],.25); [v.son(t0+.43+k/1.15,'paso',.55) for k in range(12)]
    carta(v,100,1.5); d3 = 32.1-v.dur; TC = 2.1; TL = d3-1.35
    def f100(L, t):
        H = flex(X0,SUELOS[2],SF,onda(t*1.0)*(1-.35*ramp(t,.5,TC)),17); T_ = flex(X0,SUELOS[2],SF,0,17,0,0,t,1.); u = t-TC
        if u > 0: H = funde(flex(X0,SUELOS[2],SF,onda(TC)*.65,17),T_,ease(u/.35))
        if t > TL: H = funde(T_,flex(X0+3*math.sin(t*46),SUELOS[2],SF,ease((t-TL)/1.1),17),ease((t-TL)/.6))
        pinta(L,H,1,(.7 if u < 0 else max(.05,.7-1.3*u)+1.0*ramp(t,TL-.5,TL+.8)),17,.62)
    t0 = etapa('DAY 100',d3,f100,lambda t: 940+t*RD,lambda t: 9997.0+min(t,TC)+(t > TL+1.0),[('Quit. Who would notice?',540,SUELOS[2]+110,TC+.9,TC+3.0,0,62),('I WOULD.',540,SUELOS[2]+120,TC+3.2,d3+1,1,100)],.38); v.son(t0+TC+.25,'pum',1.); [v.son(t0+TC+1.+k*.95,'latido',1.1) for k in range(4)]
    t0 = v.escena('+365',D-v.dur,lambda L, t: setattr(L,'encima',lambda c: tarjeta(c,365,t,1.55))); v.son(t0+.05,'golpe',.4); v.son(t0+.15,'subida:1.35',1.)
    # DAY 365: flexiones con palmada
    d4 = 8.6; R6 = 1.5; O6 = dict(g=20,mus=1.15)
    def expl(x, su, s, t): ph = (t*R6)%1; k = onda(ph) if ph < .5 else ease((ph-.5)/.22); a = 95*math.sin(math.pi*clamp((ph-.68)/.32)) if ph > .68 else 0; return flex(x,su,s,k,20,a)
    def f365(L, t):
        pinta(L,expl(X0,SUELOS[2],SF,t),1,1.1+.12*math.sin(t*6),**O6); polvareda(L.c,X0+HM*SF,SUELOS[2],((t*R6)%1)/.8 if t*R6 > 1 else 0,.9)
    def ego(t): k = ramp(t,3.2,4.4); return funde(tumb(t),en_suelo(rodillas(t,-.1,.05),X0+330,SUELOS[0],SF*.95,16),k), .45+.4*k
    t0 = etapa('DAY 365',d4,f365,lambda t: 3642+t*RD,lambda t: 50000+t*R6,[('Still here?!',800,SUELOS[0]-70,4.4,8.2,0,54)],.6,True,ego); v.son(t0,'golpe',1.4); v.son(t0+.05,'crujido',.8); [v.son(t0+k/R6,'pum',.7) for k in range(1,13)]
    # final: el que lo dejó, vuelve
    SU = 1330; d5 = 56.4-v.dur; s7 = .80; X7 = 625; TA, TB = 1.7, 5.2
    def final(L, t):
        c = L.c; am = ramp(t,.5,13.5); z = 1.06-.06*ease((t-5.2)/2.6); c.save(); L.r.save()
        for q in (c,L.r): q.translate(540,1150); q.scale(z,z); q.translate(-540,-1150)
        cielo(c,am,560,SU-70-380*am,SU,170); c.rectangle(-900,SU,2900,2000); g = cairo.LinearGradient(0,SU,0,SU+520); g.add_color_stop_rgb(0,.13+.1*am,.075+.05*am,.05); g.add_color_stop_rgb(1,.015,.011,.010); c.set_source(g); c.fill(); c.rectangle(-900,SU-4,2900,8); c.set_source_rgb(1,.62,.34); c.fill()
        # el de la disciplina, más atrás; y al final muchos más
        for j in range(7):
            q = ramp(t,TB+1.7+j*.32,TB+2.3+j*.32) if j else 1; sj = .40; xj = (300,-330,20,600,890,1180,-620)[j]
            if q > 0: H = flex(xj,SU-30 if 0 else SU,sj,onda(t*(.85+.05*j)+j*.21),15); [traza(c,H,(1.,.90,.80),q,15,0,.4)]
        # obsesión
        X = X7-60; H = expl(X,SU+150,s7,t) if t < 1.33 else flex(X,SU+150,s7,1 if t < TB else onda((t-TB)*1.1),20,cab=.10-.0*t); pinta(L,H,1,1.1+.25*am,**O6)
        xm = lp(-160,170,min(1,t/TA)); su2 = SU+150
        if t < TA: p = anda(t/TA*310/(4*78*s7)); K = en_suelo(p,xm,su2,s7,16)
        elif t < TB-.9: K = en_suelo(quieto(t,.35),xm,su2,s7,16)
        else: K = funde(en_suelo(quieto(t,.35),xm,su2,s7,16),flex(50,su2,s7,1,16),ease((t-TB+.9)/.85)); K = flex(50,su2,s7,onda((t-TB)*1.1),16) if t > TB else K
        pinta(L,K,1,.85*ramp(t,TB,TB+1.6),**M); c.restore(); L.r.restore(); polvo(c,t)
        def enc(c): frase(c,'Is it too late\nto start?',540,560,fr(t,TA+.1,3.6),size=84,ancho=960); frase(c,'YOU JUST DID.',540,620,fr(t,TB-.1,7.7),ROJO,116,980); pregunta(c,t-(d5-3.6))
        L.encima = enc
    t0 = v.escena('final',d5,final); [v.son(t0+.1+k*.38,'paso',.6) for k in range(4)]; v.son(t0+TB-.1,'golpe',1.); v.son(t0+TB+1.8,'publico',.9); [v.son(t0+TB+.45+k/1.1,'pum',.6) for k in range(8)]; v.son(t0+d5-3.6,'golpe',1.); v.son(t0+d5-3.55,'cristal',.9)
    return v
