from motor import *
from motor import T
def video():
    v = Video('04_no_me_hacen_falta', dict(
        titulo=T('Su padre siempre decía "no me hacen falta" 💔', 'His dad always said "I don\'t need any" 💔'),
        descripcion=T('¿Qué te dijo tu padre para que no te preocuparas?\n\n#shorts #animacion #motivacion #padre #historias', 'What did your dad say so you wouldn\'t worry?\n\n#shorts #animation #motivation #dad #stickman'),
        etiquetas=['animacion','padre','motivacion','historias','stickman','emocional','superacion'], comentario=T('¿Qué mentira te contaban tus padres para que no sufrieras? 👇', 'What lie did your parents tell so you wouldn\'t hurt? 👇')),
        dict(seed=11, tono=45, bpm=108, plan=[(0,'base'),(5.2,'tension'),(10.2,'triste'),(23.3,'silencio'),(26.6,'triste'),(32.3,'base'),(36.6,'drop'),(54.6,'final')], mudo=[(23.55,26.5),(36.15,36.6)], ahogo=[(23.55,26.5)]))
    foco = lambda x: (lambda c,t: (c.arc(x,470,30,0,7), c.set_source_rgb(1,.95,.8), c.fill(), E.linea(c,(x,-100),(x,440),w=5,a=1)))
    NF = T('NO ME HACEN\nFALTA.', "I DON'T\nNEED ANY.")
    # 1. la burla
    e = v.escena('burla', 5.2, 'patio', luz=(540,430), color=(.8,.88,1), oscuro=.8)
    n = e.actor('nino_roto', 300, scale=.8, z=2).pose(1.5,'sad',.4).tears(2.6)
    m1 = e.actor('matón', 720, scale=.95, face=-1, pose='point', z=1).pose(1.9,'laugh',.3).shake(1.9,9,7)
    e.actor('gris', 950, scale=.92, face=-1, pose='laugh', tone=.8).shake(.9,9,8).pose(3.4,'point'); e.actor('gris2', 30, scale=.9, tone=.75).pose(1.3,'laugh').shake(1.3,9,7)
    e.cam0(315,1330,2.9).cam(.75,520,960,1.,.55).cam(3.,430,1000,1.3,2.2)
    e.di(1.05,3.0,T('¿ESO SON\nZAPATOS?','YOU CALL THOSE\nSHOES?'),m1).son(.75,'whoosh',.6).son(1.0,'golpe',.7).son(1.7,'multitud_risa',1).son(3.1,'multitud_risa',.8).son(3.4,'gota').son(4.3,'gota').tiembla(1.05,12)
    # 2. la culpa
    e = v.escena('casa', 5.0, 'hogar', luz=(560,470), color=(1,.72,.35), oscuro=.86, entra='barrido', brillo=.55)
    p = e.actor('padre', 790, face=-1, z=1).pose(1.4,'sad',.7).pose(3.3,dict(base='kneel',hf=(150,235),hb=(130,235)),.5).pose(4.0,dict(base='kneel',head=34,hf=(140,90),hb=(120,100)),.45)
    n = e.actor('nino_roto', 300, scale=.8, z=2).pose(.25,dict(base='fist',hf=(-40,-190)),.25).pose(.65,'yell',.14).shake(.7,2.1,4).turn(2.2,-1).pose(2.2,'cover').move(2.3,3.8,-430,'run')
    def bota(c, t, n=n, p=p):
        if t < .7: J = n.joints(t); x, y, r = J['hf'][0], J['hf'][1]-10, t*3
        elif t < 1.15: k = (t-.7)/.45; x, y, r = 520+130*k, 780+610*k*k-120*k, 2.5+k*9
        elif t < 3.95: x, y, r = 640, 1404, 0
        else: J = p.joints(t); k = ramp(t,3.95,4.4); x, y, r = 640+(J['hf'][0]-640)*k, 1404+(J['hf'][1]-25-1404)*k, -.3*k
        c.save(); c.translate(x, y); c.rotate(r); zapatilla(c, 0, 0, .85, -1, '#6e675e'); c.rectangle(-22,-34,17,48); c.set_source_rgb(.8,.82,.86); c.fill(); c.restore()
    e.pinta(bota, 5).pinta(foco(560), -1).di(.5,2.4,T('¡ES TU CULPA,\nPAPÁ!',"IT'S YOUR FAULT,\nDAD!"),n).son(.65,'whoosh',.4).son(1.15,'golpe',.9).tiembla(1.15,20).son(3.9,'puerta',.6)
    e.cam0(540,960,1.1).cam(2.5,720,1110,1.6,2.2)
    # 3. la obra
    e = v.escena('obra', 5.2, 'obra', luz=(640,400), color=(1,.85,.55), oscuro=.86, entra='barrido', brillo=.5); e.lluvia = 1.
    e.pinta(lambda c,t: E.pila_ladrillos(c,860,1422,6,4), -1)
    o = e.actor('obrero', -100, pose='carry', z=2).move(0,2.1,520).sweat(.5,2.5).move(2.3,2.8,620).pose(2.8,'fall',.22).pose(3.8,'carry',.6).move(4.35,5.2,820)
    def saco(c, t, o=o):
        J = o.joints(t); c.save(); c.translate(J['neck'][0]-30, J['neck'][1]-46); c.rotate(J['tilt']*.45)
        for j in range(3):
            for i in range(3-(j==2)): caja(c, -140+i*76+(j%2)*12, -42*j-34, 72, 38, mix(hexc('#a14f35'),(0,0,0),((i+j)%3)*.1), 5)
        c.restore()
    e.pinta(saco, 3).letrero(.2,1.8,T('ESA MISMA NOCHE','THAT SAME NIGHT')).di(3.7,5.05,T('UNA MÁS.','ONE MORE.'),o)
    e.cam0(300,960,1.15).cam(1.3,540,1310,2.5,.6).cam(2.65,600,1050,1.3,.3).cam(4.2,660,960,1.15,1.)
    e.son(2.85,'golpe',1.).tiembla(2.85,26,.5).son(3.8,'latido',.9)
    # 4. el escaparate: lo que cuesta
    e = v.escena('escaparate', 3.6, 'escaparate', luz=(730,760), color=(1,.72,.35), oscuro=.72, entra='barrido', brillo=.06); e.lluvia = .8
    o = e.actor('obrero', 235, pose=dict(base='lookat',head=-2,hf=(120,200)), z=2).pose(.9,dict(base='lookat',head=28,hf=(150,110),hb=(120,150)),.35).pose(2.3,dict(base='lookat',head=4,hf=(150,110)),.35)
    def producto(c, t):
        g = cairo.RadialGradient(735,1020,5,735,1020,210); g.add_color_stop_rgba(0,1,.95,.75,.22); g.add_color_stop_rgba(1,1,.9,.6,0); c.set_source(g); c.arc(735,1020,210,0,7); c.fill()
        zapatilla(c,716,1048,1.05); zapatilla(c,752,1056,1.05); caja(c,665,1120,140,76,'#fff7e2',5,8); E.rotulo(c,T('90 €','$90'),735,1177,52,(.75,.12,.1))
    def monedas(c, t, o=o):
        if t < 1.0: return
        J = o.joints(t); x, y = J['hf']
        for i,(dx,dy) in enumerate(((-12,-20),(10,-22),(-2,-34),(18,-36))): c.arc(x+dx+6,y+dy,12,0,7); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke_preserve(); c.set_source_rgb(*hexc('#f0b93a')); c.fill()
    e.pinta(producto, 0).pinta(monedas, 4).cam0(640,1010,1.25).cam(.85,400,830,2.6,.5).cam(2.25,745,1060,1.9,.6).son(1.1,'cristal',.4).son(2.4,'latido',1.)
    # 5. el regalo y la mentira
    e = v.escena('regalo', 9.0, 'hogar', luz=(380,470), color=(1,.8,.45), oscuro=.5, entra='negro', brillo=.6)
    e.pinta(lambda c,t: mesa(c,330,1090,330,330), 1)
    n = e.actor('nino', 210, scale=.8, z=2).pose(.5,dict(base='reach',lean=12,hf=(210,60),hb=(180,80)),.35).pose(1.3,'hold',.3).pose(1.75,'cheer',.25).pose(2.5,dict(base='hold',head=-4),.3).pose(6.5,dict(base='sad',hf=(120,120),hb=(110,130)),1.).tears(6.8)
    p = e.actor('padre_bolsas', 700, face=-1, pose=dict(base='idle',head=10), z=2).turn(4.35,1).pose(4.35,'sad',.4).move(4.5,7.6,1290)
    def zap(c, t, n=n):
        J = n.joints(t); k = ramp(t,1.1,1.35); bx, by = 495, 1086; hx, hy = (J['hf'][0]+J['hb'][0])/2+14, J['hf'][1]-14
        x, y = bx+(hx-bx)*k, by-16+(hy-by+16)*k
        if t > .75: zapatilla(c, x-14, y-8, .72); zapatilla(c, x+10, y, .72)
    def cj(c, t):
        a = ramp(t,.65,.9); c.save(); c.translate(495, 1088); caja(c,-90,-64,180,64,'#b52a26',6); c.rectangle(-14,-64,28,64); c.set_source_rgb(1,.85,.45); c.fill(); c.translate(-96,-64); c.rotate(-a*1.9); caja(c,0,-22,192,24,'#d8362f',6); c.restore()
        if .7 < t < 2.2:
            g = cairo.RadialGradient(495,1010,5,495,1010,260); q=.6*min(1,(t-.7)*4)*min(1,(2.2-t)*2); g.add_color_stop_rgba(0,1,.8,.4,q); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.rectangle(200,700,600,600); c.fill()
    e.pinta(zap, 4).pinta(cj, 3).pinta(foco(380), -1)
    e.di(2.5,3.45,T('¿Y LOS TUYOS?','AND YOURS?'),n).di(3.35,4.7,NF,p)
    # los pies del padre no se ven hasta que la cámara baja: plano alto primero
    e.cam0(440,725,1.55).cam(1.6,455,722,1.58,2.6).cam(4.75,860,1330,2.4,.45).cam(5.2,1050,1330,2.5,1.3).cam(6.35,330,1000,1.5,.4).cam(7.3,320,900,1.95,1.5)
    e.son(.75,'cristal',1).son(1.75,'cristal',.5).son(5.0,'latido',1.3).son(5.8,'latido',1.3).son(6.7,'latido',1.2).son(7.6,'latido',1.1).son(7.3,'gota').son(8.1,'gota')
    regalo = e
    # 6. los años: misma frase, mismos pies
    for i,(ed,sc,lk,pl) in enumerate(((T('10 AÑOS','AGE 10'),.84,'nino_rojo','padre'),(T('14 AÑOS','AGE 14'),.92,'nino_rojo','padre'),(T('18 AÑOS','AGE 18'),1.,'joven_rojo','padre_viejo'))):
        e = v.escena('edad%d'%i, 1.45, 'hogar', luz=(540,470), color=(1,.76,.4), oscuro=.7, entra='flash', brillo=.5)
        e.actor(lk, 300, scale=sc, pose=dict(base='open',hf=(150,130),hb=(-20,280)), z=2); LOOKS.setdefault('p_rota', {**LOOKS['padre'], 'extra':('barba','rota')})
        q = e.actor('p_rota' if i < 2 else pl, 770, face=-1, pose=dict(base='idle',lean=3+4*i,head=8+5*i,hf=(90,230)), z=2)
        e.pinta(foco(540), -1).letrero(-1,2,ed,y=265,size=84).di(.12,1.4,NF,q,size=54-6*i).cam0(540,860,1.02+.03*i).cam(0,540,860,1.08+.03*i,1.45).son(0,'golpe',.6+.15*i)
    # 7. el esfuerzo
    e = v.escena('entreno', 4.25, 'calle', luz=(540,560), color=(1,.8,.5), oscuro=.72, entra='barrido', scroll=lambda t: 950*t, brillo=.15); e.lluvia = 1.
    j = e.actor('joven_rojo', 500, z=2).run(-1,99,1000).sweat(0)
    e.recuerdo(.9,3.3,regalo,5.0,(540,400),350,215,.8,(990,1270),cola=j).cam0(540,1330,2.1).cam(.45,540,830,.94,.6).cam(3.2,560,800,1.5,.95)
    [e.son(.13+i*.26,'paso',.5) for i in range(16)]; e.son(2.35,'subida:1.8',1.1)
    # 8. la meta (golpe)
    e = v.escena('meta', 5.2, 'estadio', luz=(540,300), color=(.75,.87,1), oscuro=.5, entra='flash', scroll=lambda t: 1100*min(t,2.6)+(990*(1-math.exp(-(t-2.6)/.9)) if t>2.6 else 0), brillo=.3)
    e.actor('corredor', 620, y=1400, scale=.93, z=0, tone=.85).run(-1,99,1050).move(.1,2.1,-330,None); e.actor('corredor', 850, y=1410, scale=.96, z=1, tone=.9).run(-1,99,1050).move(.5,2.6,-420,None)
    e.actor('joven_rojo', 380, y=1440, z=2).run(-1,3.,1100).move(.2,2.3,560,None).pose(2.9,'cheer',.3)
    def cinta(c, t):
        x = 560+(2.6-t)*1100
        if -200 < x < 1700 and t < 2.56: caja(c,x+60,560,18,860,'#e8e8ee',5); c.set_source_rgb(.95,.2,.17); c.rectangle(x+54,800,30,34); c.fill()
        if t >= 2.5:
            q = t-2.5; c.set_source_rgb(.95,.2,.17); c.set_line_width(26); c.set_line_join(1); c.move_to(640-q*300, 790+q*q*200)
            for i in range(24): c.line_to(610-i*24-q*330, 800+math.sin(i*.5+t*12)*30*min(1,i/4)+q*q*330)
            c.stroke()
    def conf(c, t):
        if t < 2.6: return
        r = random.Random(3); q = t-2.6
        for i in range(190):
            x = r.random()*1900-420; vy = 300+r.random()*420; y = -160-r.random()*900+vy*q*1.7; c.save(); c.translate(x+math.sin(t*3+i)*30, y); c.rotate(t*4+i); c.scale(1, math.sin(t*7+i) or .01); c.rectangle(-15,-10,30,20); c.restore(); c.set_source_rgb(*hexc(r.choice(['#e0322d','#ffd166','#f4f4f4','#4d9de0']))); c.fill()
    e.pinta(cinta, 1.5).pinta(conf, 6).cam0(480,1000,1.35).cam(.15,560,960,1.05,1.7).cam(2.8,560,860,1.22,1.6)
    e.son(0,'golpe',1.1).son(.1,'publico',.6).son(2.55,'golpe',1).son(2.6,'publico',1.2).tiembla(2.55,24,.5)
    # 9. la deuda: la frase se da la vuelta
    e = v.escena('deuda', 12.6, 'estadio', luz=(560,520), color=(1,.85,.6), oscuro=.8, entra='negro', brillo=.32)
    e.pinta(lambda c,t: (caja(c,700,1190,340,30,'#5a4028',7), caja(c,725,1220,24,200,'#3c2b1b',6), caja(c,986,1220,24,200,'#3c2b1b',6)), 0)
    reg = dict(base='sit',hf=(165,190),hb=(140,194))
    p = e.actor('padre_viejo', 880, face=-1, pose=reg, z=1).pose(2.6,dict(reg,head=26,hf=(210,70)),.35).pose(4.3,dict(reg,head=24),.4).change(6.5,'padre_viejo_rojo').pose(7.6,'sitcry',.6).tears(7.8).pose(10.0,'sithug',.6)
    j = e.actor('joven_rojo', -120, z=2).move(0,1.5,300).pose(1.7,'kneel',.45).pose(5.0,dict(base='kneel',lean=34,hf=(170,185),hb=(150,190)),.4).pose(7.0,dict(base='kneel',head=-14,hf=(120,200),hb=(100,200)),.5).move(9.7,10.1,480,None).pose(9.8,dict(base='kneelhug',lean=14,hip=.56,ff=(70,0)),.5)
    def nuevas(c, t, j=j):
        if t > 6.5: return
        k = ramp(t,5.9,6.5); J = j.joints(min(t,5.89)); x, y = J['hf'][0]+12+k*46, J['hf'][1]-14+k*30
        zapatilla(c, x-16, y-6, .85, -1); zapatilla(c, x+10, y, .85, -1)
    e.pinta(nuevas, 3).di(2.6,4.4,NF,p).di(4.6,6.9,T('SIEMPRE TE\nHICIERON FALTA.','YOU ALWAYS\nNEEDED THEM.'),j)
    e.son(6.5,'cristal',1).son(8.1,'gota').son(9.,'gota').son(10.0,'golpe',.6)
    e.cam0(500,960,1.12).cam(2.2,640,1010,1.35,.8).cam(5.1,640,1260,1.95,1.).cam(7.2,650,1060,1.5,.9).cam(9.9,650,1020,1.55,1.).cam(11.,600,960,1.0,1.6)
    # 10. la cadena sigue -> vuelve al primer plano
    e = v.escena('cadena', 5.3, 'patio', luz=(540,430), color=(1,.85,.6), oscuro=.72, entra='negro', brillo=.4)
    j = e.actor('joven_rojo', 760, face=-1, pose=dict(base='kneel',hf=(200,150),hb=(180,160)), z=2).pose(1.7,dict(base='kneel',head=0,hf=(150,200),hb=(130,200)),.4).turn(2.6,1).pose(2.6,'proud',.45).move(2.9,5.3,1330)
    LOOKS.setdefault('nina_rota', L(shirt='#6b5a86', extra=('parche','cinta'), shoe='#6e675e', style='mono', hair='#3a2418'))
    n = e.actor('nina_rota', 300, scale=.74, pose=dict(base='sad',head=20), z=3).pose(1.1,dict(base='hold',hf=(170,90),hb=(150,95)),.35).pose(2.4,dict(base='hold',head=-8,hf=(120,110),hb=(110,120)),.4)
    def caj(c, t, n=n, j=j):
        a = j.joints(min(t,1.6))['hf']; b = n.joints(t)['hf']; k = ramp(t,1.2,1.7); x, y = a[0]-30+(b[0]+34-a[0]+30)*k, a[1]-4+(b[1]-a[1]+4)*k
        caja(c,x-78,y-50,156,64,'#b52a26',6); caja(c,x-84,y-66,168,24,'#d8362f',6); c.rectangle(x-13,y-66,26,80); c.set_source_rgb(1,.85,.45); c.fill()
    e.pinta(caj, 4).di(.5,2.4,T('A TI SÍ TE\nHACEN FALTA.','YOU DO\nNEED THEM.'),j).son(1.6,'cristal',.8)
    e.cam0(540,1010,1.2).cam(2.4,430,1010,1.35,1.2).cam(4.3,325,1330,2.9,.95)
    return v
