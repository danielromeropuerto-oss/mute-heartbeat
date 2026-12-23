"""Sin palabras. Nadie le dio la mano al niño; años después, el niño se la da al hombre."""
from motor import *
from motor import T
def video():
    v = Video('05_levantate', dict(titulo=T('Nadie lo ayudó a levantarse 🥊','Nobody helped him get up 🥊'),
        descripcion=T('La única mano que te levanta siempre es la tuya.\n\n#shorts #motivacion #disciplina #boxeo #animacion','The one hand that always lifts you is your own.\n\n#shorts #motivation #discipline #boxing #animation'),
        etiquetas=['motivation','discipline','boxing','animation','stickman','nevergiveup'], comentario=T('¿Qué le dirías a tu yo de niño? 👇','What would you tell your younger self? 👇')),
        dict(seed=31, tono=43, bpm=110, plan=[(0,'tension'),(4.6,'triste'),(13.45,'base'),(21.55,'tension'),(26.95,'silencio'),(33.65,'drop'),(48.05,'final')], mudo=[(24.8,27.9),(33.25,33.65)], ahogo=[(.35,2.4),(24.85,29.7)]))
    CAL = dict(luz=(500,400), color=(1,.74,.42), brillo=.5, oscuro=.8)
    def lamp(x=500):
        def f(c, t):
            E.linea(c,(x,-100),(x,350),w=6,a=1); c.new_path(); c.move_to(x-26,345); c.line_to(x+26,345); c.line_to(x+84,400); c.line_to(x-84,400); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(.75,.72,.66); c.fill()
            c.save(); c.translate(x,402); c.scale(74,13); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(1,.96,.82); c.fill()
        return f
    def marcas(n0, n1=None, tn=99):
        def f(c, t):
            n = n1 if n1 is not None and t >= tn else n0; r = random.Random(2); c.set_line_cap(1)
            for i in range(n):
                g, j = divmod(i, 5); x, y = 300+(g%5)*62, 660+(g//5)*62
                if g % 5 >= 4: continue
                c.set_source_rgba(.95,.93,.86,.85); c.set_line_width(5)
                if j < 4: c.move_to(x+j*10, y+r.random()*4); c.line_to(x+j*10+r.random()*4-2, y+40)
                else: c.move_to(x-8, y+32); c.line_to(x+40, y+8)
                c.stroke()
        return f
    def saco(x, golpes):
        def f(c, t):
            a = sum(math.exp(-(t-h)*2.6)*math.sin((t-h)*7.5)*.26 for h in golpes if t > h)
            c.save(); c.translate(x, -60); c.rotate(-a); c.set_source_rgb(*LINE); c.set_line_width(12); c.set_dash([20,10]); c.move_to(0,0); c.line_to(0,690); c.stroke(); c.set_dash([])
            caja(c,-74,690,148,470,'#8a4a26',9,44); c.rectangle(-50,730,26,390); c.set_source_rgba(1,1,1,.13); c.fill()
            for y in (770,1050): c.rectangle(-74,y,148,26); c.set_source_rgb(*hexc('#c9ced8')); c.fill()
            c.restore()
        return f
    def combo(e, a, t, seq, son='pum', g=.8, back='guard'):
        hits = []
        for p, d in seq:
            a.pose(t, p, .1).pose(t+.17, back, .16); hits.append(t+.08); e.son(t+.07, son, g); t += d
        return hits
    def chispa(ts, x, y, big=1.):
        def f(c, t):
            for h in ts:
                u = t-h
                if 0 <= u < .22:
                    r = random.Random(int(h*50)); c.set_line_cap(1)
                    for i in range(11): a = i*.571+r.random()*.3; r0, r1 = (26+u*560)*big, (74+u*820)*big; c.move_to(x+math.cos(a)*r0, y+math.sin(a)*r0); c.line_to(x+math.cos(a)*r1, y+math.sin(a)*r1)
                    c.set_source_rgba(1,.96,.85,1-u/.22); c.set_line_width(9*big); c.stroke()
        return f
    # 1. cae y nadie le da la mano
    e = v.escena('caida', 4.6, 'gimnasio', **CAL); e.pinta(lamp(), -2).pinta(marcas(0), -2)
    n = e.actor('boxer', 440, scale=.66, pose='guard', z=3).pose(.42,'hit',.12).pose(.62,'lieback',.4).move(.45,1.,340,None).pose(1.9,'lieup',.45).pose(4.1,'lieback',.8)
    b = e.actor('abuson', 895, scale=1., face=-1, pose='guard', z=2).pose(.18,dict(base='cross',lean=36,hb=(280,90)),.12).pose(.75,'idle',.4).pose(1.2,'laugh',.3).shake(1.2,2.6,7).pose(2.6,'idle',.3).turn(2.95,1).move(3.0,5.6,1400)
    for x, s_, d in ((1110,.95,.2),(40,.92,.45)): q = e.actor('gris' if x > 500 else 'gris2', x, scale=s_, face=-1 if x > 500 else 1, pose='laugh', tone=.72).shake(0,2.8,7).pose(2.7,'idle',.3); q.turn(3.+d,1 if x > 500 else -1); q.move(3.05+d,5.7,1500 if x > 500 else -500)
    e.pinta(chispa([.3], 520, 990), 8).cam0(560,1010,1.18).cam(.45,350,1110,1.35,.5).cam(1.9,235,1200,1.8,1.2).cam(3.4,470,1060,1.1,1.7)
    e.son(.28,'golpe',1.).tiembla(.28,34,.5).son(.95,'pum',.9).son(1.2,'multitud_risa',1.1).son(2.1,'latido',.8).son(4.4,'pum',.3)
    # 2. solo: se levanta y hace la primera marca
    e = v.escena('solo', 4.25, 'gimnasio', luz=(500,400), color=(1,.74,.42), brillo=.3, oscuro=.93, entra='negro'); e.pinta(lamp(), -2).pinta(marcas(0,1,3.6), -2)
    n = e.actor('boxer', 640, scale=.66, pose='lieback', z=3).pose(.5,'fours',.8).pose(1.35,'kneel',.45).pose(1.9,'sad',.5).turn(2.35,-1).move(2.4,3.05,495).pose(3.15,dict(base='fist',hf=(150,-190)),.25).pose(3.6,dict(base='fist',hf=(150,-120)),.12)
    e.cam0(520,1180,1.5).cam(1.2,570,1060,1.35,1.2).cam(2.9,370,900,1.95,1.).son(1.4,'latido',1.).son(2.2,'latido',.8).son(3.6,'crujido',1.).son(3.62,'golpe',.45)
    # 3. escaleras: vuelve a caer, vuelve a subir
    e = v.escena('escalera', 4.6, 'escalera', luz=(700,300), color=(.75,.85,1), brillo=.2, oscuro=.62, entra='barrido'); e.lluvia = 1.; e.haz = 0
    n = e.actor('boxer', -260, scale=.72, z=2).move(0,1.7,240,'run').pose(1.6,'fours',.28).pose(2.6,'kneel',.4).pose(3.05,'idle',.2).move(3.1,4.6,820,'run'); n.yf, n.pisa = E.rampa, E.peldano
    e.cam0(-90,1080,1.2).cam(0,230,950,1.3,1.6).cam(1.7,270,960,1.75,.6).cam(3.,620,700,1.1,1.6).son(1.75,'golpe',.9).tiembla(1.75,24,.4).son(2.5,'latido',1.)
    # 4. tres edades, el mismo saco
    for i, (sc, m, sq) in enumerate(((.74,9,(('jab',.5),('cross',.5))),(.87,34,(('jab',.34),('cross',.34),('jab',.34))),(1.,100,(('jab',.24),('cross',.24),('jab',.24),('upper',.3))))):
        e = v.escena('saco%d'%i, 1.5, 'gimnasio', entra='flash', **{**CAL,'luz':(540,400)}); e.pinta(lamp(540), -2).pinta(marcas(m), -2)
        x = 760-300*sc-60*(1-sc); h = e.actor('boxer', x, scale=sc, pose='guard', z=3).sweat(.2); hs = combo(e, h, .25, sq, g=.7+.15*i)
        e.pinta(saco(790, hs), 1).pinta(chispa(hs, 716, 1420-760*sc, .7+.2*i), 8).cam0(560,1000,1.12).cam(0,570,980,1.2+.05*i,1.5)
        for q in hs: e.tiembla(q, 9+7*i, .22)
    # 5. la tentación: se va la fiesta, él se queda
    e = v.escena('puerta', 3.6, 'gimnasio', entra='barrido', **{**CAL,'luz':(300,400),'oscuro':.86}); e.pinta(lamp(300), -2).pinta(marcas(100), -2)
    def puerta(c, t):
        a = 1-ramp(t,2.5,2.9); caja(c,860,640,330,720,'#2a1a10',10); w = 300*a
        if w > 4:
            g = cairo.LinearGradient(0,650,0,1360); g.add_color_stop_rgb(0,1,.82,.5); g.add_color_stop_rgb(1,.85,.5,.25); c.rectangle(875,655,w,700); c.set_source(g); c.fill()
            c.new_path(); c.move_to(875,1360); c.line_to(875+w,1360); c.line_to(790+w*.7,1700); c.line_to(520,1700); c.close_path(); g = cairo.LinearGradient(0,1360,0,1700); g.add_color_stop_rgba(0,1,.75,.4,.5); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.fill()
        if w < 296: caja(c,875+w,655,300-w,700,'#5b3a22',5)
    e.pinta(puerta, -1)
    for x, s_ in ((950,.9),(1090,.94)): e.actor('gris' if x < 1000 else 'gris2', x, scale=s_, face=-1, pose='wave', tone=1.5, z=0).pose(.35,dict(base='wave',hf=(190,-160)),.2).pose(.6,'wave',.2).pose(.85,dict(base='wave',hf=(190,-160)),.2).pose(1.3,'idle',.4).turn(1.75,1).move(1.8,2.5,x+330)
    h = e.actor('boxer', 470, scale=1., pose='idle', face=1, z=3).pose(1.1,'sad',.4).turn(1.9,-1).pose(2.0,'guard',.3); hs = combo(e, h, 2.85, (('jab',.22),('cross',.3)), g=1.)
    e.pinta(saco(120, hs), 2).pinta(chispa(hs, 196, 690), 8).cam0(640,960,1.03).cam(1.9,400,940,1.25,1.1).son(.2,'multitud_risa',.35).son(2.85,'puerta',.6)
    # 6. el combate
    def cuerdas(c, t):
        for y in (1640,1790): c.set_line_width(40); c.set_source_rgb(.02,.025,.05); c.move_to(-1200,y); c.line_to(2300,y+60); c.stroke(); c.set_line_width(24); c.set_source_rgb(.35,.4,.55); c.move_to(-1200,y-3); c.line_to(2300,y+57); c.stroke()
    def flashes(c, t):
        r = random.Random(5); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(26):
            u = (t*.9+r.random()*9) % 3.; x, y = -300+r.random()*1700, 560+r.random()*400
            if u < .13: g = cairo.RadialGradient(x,y,2,x,y,120); g.add_color_stop_rgba(0,.9,.95,1,.9); g.add_color_stop_rgba(1,.7,.8,1,0); c.set_source(g); c.rectangle(x-120,y-120,240,240); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    RG = dict(luz=(540,380), color=(.78,.87,1), brillo=.24, oscuro=.66)
    e = v.escena('combate', 5.4, 'ring', entra='flash', **RG); e.pinta(flashes, -3).pinta(cuerdas, 9)
    h = e.actor('boxer', 330, pose='guard', z=3).sweat(.5,3); r_ = e.actor('rival', 810, scale=1.13, face=-1, pose='guard', z=2)
    combo(e, h, .35, (('jab',.32),('cross',.5)), g=.7); r_.pose(.4,'block',.1).pose(1.1,'guard',.2)
    combo(e, r_, 1.3, (('jab',.55),), g=.9); h.pose(1.36,'hit',.1).pose(1.7,'block',.25); combo(e, r_, 2.0, (('cross',.35),('jab',.4)), g=.9); h.move(2.05,2.5,310,None).pose(2.75,'guard',.15)
    r_.pose(2.95,'duck',.22).pose(3.2,'upper',.11).pose(3.9,'guard',.4); h.pose(3.26,dict(base='hit',lean=-34,head=-50,hf=(150,-90),hb=(-150,-60)),.12).pose(3.55,dict(base='lieback',hip=.5,lean=-60),.4).pose(3.95,'lieback',.45).move(3.3,4.3,250,None)
    r_.pose(4.7,'cheer',.4); a = e.actor('arbitro', 1250, scale=.95, face=-1, z=1).move(4.2,5.1,640); [a.pose(5.0+i*.45,dict(base='count',hf=(180,190 if i%2 == 0 else 40)),.2) for i in range(3)]
    e.pinta(chispa([1.38,2.08,2.43], 440, 690), 8).pinta(chispa([3.27], 430, 600, 1.7), 8)
    e.son(3.26,'golpe',1.3).son(4.3,'golpe',.9).son(.05,'cristal',1.).son(0,'publico',.8); [e.tiembla(q,a_,d) for q,a_,d in ((1.38,16,.25),(2.08,18,.25),(3.26,52,.7),(4.32,26,.4))]
    e.cam0(540,1010,1.).cam(.2,540,970,1.16,1.6).cam(3.1,480,900,1.4,.25).cam(3.5,230,1130,1.15,.8).cam(4.9,140,1210,1.45,1.)
    # 7. el niño le tiende la mano
    e = v.escena('mano', 6.7, 'ring', luz=(690,380), color=(1,.88,.66), brillo=.3, oscuro=.97, radio=980, entra='negro'); e.haz = .3; e.cy = 850
    h = e.actor('boxer', 480, pose='lieback', z=2).pose(1.8,dict(base='lieback',lean=-70,head=28),.5).pose(3.1,'fours',.8).pose(4.0,'kneel',.45).pose(4.6,'kneelup',.6)
    n = e.actor('boxer', 1250, scale=.66, face=-1, z=3).move(.7,2.5,910).pose(2.8,dict(base='give',hf=(262,60)),.5).pose(4.7,dict(base='give',hf=(250,-10),head=0),.5)
    def aura(c, t):
        x = n.joints(t)['hip'][0]; c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x,1130,20,x,1130,430); q = .34+.05*math.sin(t*2.5); g.add_color_stop_rgba(0,1,.78,.42,q); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.arc(x,1130,430,0,7); c.fill()
        k = ramp(t,5.1,6.6)
        if k: a = h.joints(t)['hf']; g = cairo.RadialGradient(*a,4,*a,60+700*k); g.add_color_stop_rgba(0,1,.95,.8,k); g.add_color_stop_rgba(1,1,.8,.5,0); c.set_source(g); c.rectangle(-900,-300,3000,2600); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    e.pinta(aura, 1).cam0(300,1230,1.5).cam(1.2,610,1070,1.08,1.6).cam(3.9,690,1000,1.3,1.).cam(5.0,735,900,2.,1.5)
    [e.son(q,'latido',1.2) for q in (.4,1.5,2.7,3.8,4.7,5.4)]; e.son(5.2,'cristal',1.1).son(4.9,'subida:1.8',1.)
    # 8. se levanta (golpe musical)
    e = v.escena('arriba', 2.6, 'ring', entra='flash', **RG); e.pinta(flashes, -3).pinta(cuerdas, 9)
    r_ = e.actor('rival', 820, scale=1.13, face=1, pose='cheer', z=1).pose(1.1,'idle',.3).turn(1.3,-1).pose(1.6,'guard',.3)
    h = e.actor('boxer', 330, pose='kneel', z=3).pose(.25,dict(base='idle',lean=20,head=18,hf=(60,240)),.8).pose(1.2,dict(base='proud',hf=(70,220)),.35).pose(1.8,'guard',.2)
    e.cam0(330,1180,1.75).cam(.2,350,900,1.65,1.).cam(1.3,540,960,1.12,.9).son(0,'golpe',1.3).son(.2,'publico',1.1).son(1.8,'pum',.9)
    # 9. remontada
    e = v.escena('remontada', 5.6, 'ring', entra='barrido', **RG); e.pinta(flashes, -3).pinta(cuerdas, 9)
    h = e.actor('boxer', 330, pose='guard', z=3).sweat(.3,3); r_ = e.actor('rival', 810, scale=1.13, face=-1, pose='guard', z=2)
    r_.pose(.25,'cross',.12).pose(.55,'guard',.2); h.pose(.2,'duck',.12).pose(.5,'guard',.12); hs = combo(e, h, .7, (('jab',.24),('cross',.26),('jab',.22),('cross',.26),('jab',.22),('cross',.3)), g=1.); h.move(.7,2.2,430,None); r_.move(.75,2.3,890,None)
    for i, q in enumerate(hs): r_.pose(q,dict(base='hit',lean=-12-3*(i%2),head=-14-8*(i%2),hf=(110,-10),hb=(40,20)),.07)
    h.pose(2.3,'duck',.2).pose(2.62,dict(base='upper',lean=-14,hf=(150,-262),hip=1.),.1).pose(3.5,'proud',.5); r_.pose(2.68,dict(base='hit',lean=-38,head=-54,hf=(160,-110),hb=(-160,-80)),.12).pose(3.0,dict(base='lieback',hip=.5,lean=-60),.35).pose(3.35,'lieback',.4).move(2.7,3.7,980,None)
    e.pinta(chispa(hs, 735, 610, 1.), 8).pinta(chispa([2.7], 700, 520, 2.), 8); [e.tiembla(q,15,.2) for q in hs]; e.tiembla(2.7,60,.8).tiembla(3.72,26,.4)
    e.son(.25,'whoosh',.8).son(2.68,'golpe',1.5).son(3.7,'golpe',1.).son(2.75,'publico',1.3).cam0(540,970,1.12).cam(.6,590,930,1.35,1.6).cam(2.55,620,860,1.5,.15).cam(2.95,600,970,1.02,.9)
    # 10. la gloria, con el niño al lado
    e = v.escena('gloria', 6.2, 'ring', entra='flash', luz=(540,380), color=(1,.9,.7), brillo=.4, oscuro=.6); e.haz = .3; e.pinta(flashes, -3)
    h = e.actor('boxer', 450, pose='proud', z=3).pose(.4,'cheer',.3).pose(2.2,dict(base='fist',hf=(60,-250),head=16),.5)
    n = e.actor('boxer', 735, scale=.66, face=-1, pose='idle', z=3).pose(.8,'cheer',.25).pose(2.3,dict(base='fist',head=-24),.4)
    def conf(c, t):
        r = random.Random(3)
        for i in range(170):
            x = r.random()*1900-420; y = -900+r.random()*1500+(330+r.random()*330)*t; c.save(); c.translate(x+math.sin(t*3+i)*30, y); c.rotate(t*4+i); c.scale(1, math.sin(t*6+i) or .01); c.rectangle(-14,-9,28,18); c.restore(); c.set_source_rgb(*hexc(r.choice(['#e0322d','#ffd166','#f4f4f4']))); c.fill()
    e.pinta(conf, 7).cam0(560,1000,1.25).cam(0,560,960,1.02,2.).cam(2.2,590,980,1.3,1.8).son(0,'publico',1.3).son(.4,'golpe',.7)
    # 11. la mano que le faltó (enlaza con el principio)
    e = v.escena('circulo', 8.35, 'gimnasio', entra='negro', **CAL); e.pinta(lamp(), -2).pinta(marcas(0), -2)
    n = e.actor('boxer', 425, scale=.66, pose='lieup', z=3).pose(2.35,dict(base='sit',hip=.3,lean=-8,head=-14,hf=(215,-130),ff=(250,0),fb=(210,0)),.6).pose(2.95,dict(base='idle',hf=(200,-60),head=-24),.55).pose(3.9,'guard',.3).move(2.4,3.4,440,None)
    pal = [4.7,5.2,5.45,6.1,6.35,6.6]
    for i, q in enumerate(pal): n.pose(q,('jab','cross')[i%2],.1).pose(q+.13,'guard',.12); e.son(q+.07,'pum',.6)
    n.pose(7.2,'cheer',.25)
    h = e.actor('boxer', 1230, face=-1, z=2).move(.2,1.5,760).pose(1.55,'pull',.55).pose(2.45,dict(base='give',lean=22,hf=(230,120)),.7).pose(3.7,dict(base='idle',head=20),.5).pose(4.2,dict(base='idle',lean=14,head=16,hf=(150,130),hb=(120,150)),.4).pose(7.1,dict(base='fist',head=14),.35)
    e.cam0(320,1200,1.8).cam(.9,500,1040,1.22,1.1).cam(3.6,560,1010,1.18,1.3).cam(4.6,560,1060,1.4,1.5).cam(7.0,560,1000,1.12,1.2).son(2.1,'cristal',1.).son(2.2,'golpe',.5).son(3.9,'pum',.4)
    return v
