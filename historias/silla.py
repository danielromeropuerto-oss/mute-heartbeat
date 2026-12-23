from motor import *
from motor import T
def video():
    v = Video('02_silla', dict(
        titulo=T('Todos los domingos ponía dos platos. Él nunca venía.', 'Every Sunday she set two plates. He never came.'),
        descripcion=T('Aún estás a tiempo. Llama hoy.\n\n#shorts #motivacion #animacion #madre #familia', 'You still have time. Call today.\n\n#shorts #motivation #animation #mom #family'),
        etiquetas=['madre','familia','animacion','reflexion','stickman','emocional'], comentario=T('¿A quién tienes que llamar hoy? 👇', 'Who do you need to call today? 👇')),
        dict(seed=5, tono=43, bpm=72, plan=[(0,'triste'),(9.6,'tension'),(17.4,'triste'),(22.9,'silencio'),(33.9,'drop'),(43.5,'final')], mudo=[(22.7,26.0),(31.2,33.9)], ahogo=[(22.7,26.0)]))
    LUZ = dict(luz=(540,430), color=(1,.74,.38), brillo=.6)
    def lampara(on=1.):
        def f(c, t):
            E.linea(c,(540,-100),(540,370),w=6,a=1); c.new_path(); c.move_to(500,370); c.line_to(580,370); c.line_to(640,430); c.line_to(440,430); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(.55,.2,.16); c.fill()
            c.save(); c.translate(540,432); c.scale(60,14); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*mix((.15,.13,.12),(1,.93,.7),on)); c.fill()
        return f
    def memoria(c, t):      # retrato y vela: no hace falta decir nada
        caja(c,372,852,116,152,'#2a1c12',7); caja(c,384,864,92,128,'#6f6450',0); c.save(); c.rectangle(384,864,92,128); c.clip()
        c.save(); c.translate(430,1012); c.scale(.36,.36); caja(c,-90,-110,180,200,'#7a5a34',8,60); c.arc(-74,-196,32,0,7); c.set_source_rgb(*hexc('#b4b4ba')); c.fill()
        c.arc(0,-210,80,0,7); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hexc('#f7f3ea')); c.fill_preserve(); c.clip(); c.move_to(-90,-184); c.line_to(90,-244); c.line_to(90,-300); c.line_to(-90,-300); c.close_path(); c.set_source_rgb(*hexc('#b4b4ba')); c.fill(); c.restore()
        c.move_to(440,864); c.line_to(476,864); c.line_to(476,872); c.line_to(476,900); c.close_path(); c.set_source_rgb(.03,.03,.04); c.fill(); c.restore()
        caja(c,522,940,26,66,'#efe6cf',5); f = 1+.12*math.sin(t*13)+.07*math.sin(t*29)
        g = cairo.RadialGradient(535,915,4,535,915,230*f); g.add_color_stop_rgba(0,1,.72,.3,.6); g.add_color_stop_rgba(1,1,.6,.2,0); c.set_source(g); c.arc(535,915,230*f,0,7); c.fill()
        c.save(); c.translate(535,926); c.scale(1,f); c.new_path(); c.move_to(0,-26); c.curve_to(14,-8,12,10,0,10); c.curve_to(-12,10,-14,-8,0,-26); c.set_source_rgb(1,.85,.45); c.fill(); c.restore()
    def comedor(nombre, dur, look='madre', on=1., hum=True, tapa=lambda t: False, tel=True, madre=True, **k):
        e = v.escena(nombre, dur, 'comedor', **{**LUZ, 'oscuro': .8, 'brillo': .6*on, **k})
        e.pinta(lampara(on), -2).pinta(lambda c,t: silla(c,235,1420,1), -1).pinta(lambda c,t: silla(c,845,1420,-1), -1).pinta(lambda c,t: mesa(c,335,1010,410,410,'#8a6238'), 1)
        def platos(c, t):
            cuenco(c,440,1008,.72,hum,False) if madre else memoria(c,t); cuenco(c,650,1008,.72,hum,tapa(t))
            if hum:
                humo(c,440,940,t,.7,a=.25)
                if not tapa(t): humo(c,650,940,t+1,.7,a=.25)
        e.pinta(platos, 2); a = None
        if madre: a = e.actor(look, 235, pose='sitlook', z=0)
        if a and tel: e.pinta(lambda c,t: (lambda J: movil(c,J['hf'][0]+12,J['hf'][1]-34,.9,.15))(a.joints(t)), .5)
        return e, a
    # 1. dos platos
    e, m = comedor('domingo', 4.9)
    m.pose(3.1, dict(base='sit',head=-2), .5)
    e.letrero(.0,1.6,T('DOMINGO','SUNDAY'),y=300).di(.3,2.9,T('¿VIENES A COMER,\nHIJO?','COMING FOR LUNCH,\nSON?'),m)
    e.cam0(540,960,1.03).cam(2.6,800,1060,1.65,1.6).son(3.2,'latido',.7)
    # 2. ocupado
    def oficina(nombre, dur, look, **k):
        e = v.escena(nombre, dur, 'oficina', luz=(540,520), color=(.55,.72,1), oscuro=.78, brillo=.3, **k)
        e.pinta(lambda c,t: silla(c,270,1420,1,'#2b3550'), -1).pinta(lambda c,t: mesa(c,390,1010,560,410,'#3a4766'), 1)
        def pc(c, t):
            caja(c,770,980,90,30,'#171c2b',5); caja(c,800,900,28,90,'#171c2b',5); caja(c,700,690,230,220,'#171c2b',7,10); c.rectangle(712,702,206,196); c.set_source_rgb(.38,.6,.95); c.fill()
            r = random.Random(1)
            for i in range(8): c.rectangle(726,718+i*21,40+r.random()*130,9); c.set_source_rgba(1,1,1,.55); c.fill()
        e.pinta(pc, 2); return e, e.actor(look, 270, pose='sit', z=0)
    e, h = oficina('oficina', 4.7, 'hijo', entra='barrido')
    h.pose(.3,dict(base='sit',hf=(230,125),hb=(215,120)),.2).pose(.9,'sitlook',.35).pose(3.1,dict(base='sit',hf=(230,125),hb=(215,120)),.3)
    e.pinta(lambda c,t,h=h: (lambda J: movil(c,J['hf'][0]+12,J['hf'][1]-34,.9,.15))(h.joints(t)) if .95<t<3.15 else movil(c,560,1002,.9,1.57,False), 3)
    e.di(1.3,3.3,T('HOY NO PUEDO,\nMAMÁ.',"CAN'T TODAY,\nMOM."),h).son(.4,'vibra',1).cam0(560,980,1.1).cam(1.,470,900,1.35,2.)
    # 3. los años pasan, la silla sigue vacía
    for i,(lk,cap,b,d) in enumerate((('madre',T('EL MES SIGUIENTE','NEXT MONTH'),T('¿VIENES HOY?','COMING TODAY?'),2.6),('madre2',T('3 AÑOS DESPUÉS','3 YEARS LATER'),T('¿Y ESTE DOMINGO?','THIS SUNDAY?'),2.6),('madre3',T('10 AÑOS DESPUÉS','10 YEARS LATER'),T('TE GUARDO UN PLATO.',"I'LL SAVE YOU A PLATE."),3.0))):
        e, m = comedor('espera%d'%i, d, lk, on=1-.2*i, entra='barrido' if i==0 else 'flash', oscuro=.8+.05*i, tapa=(lambda t: t>1.9) if i==2 else (lambda t: False))
        m.poses[0] = (-9, m._p(dict(base='sitlook', lean=6+8*i, head=22+4*i)), .01)
        if i == 2: m.tears(1.7)
        e.letrero(.1,d-.2,cap,y=300).di(.45,d-.25,b,m,size=52-5*i).cam0(540,960,1.03+.03*i).cam(0,540,960,1.1+.06*i,d); e.son(0,'golpe',.55+.15*i)
    # 4. la llamada que no cogió
    e, h = oficina('perdida', 5.1, 'hijo_traje', entra='barrido')
    telx = lambda t: math.sin(t*90)*4*((t%1.)<.6 and t<2.6)
    h.pose(.1,dict(base='sit',hf=(230,125),hb=(215,120)),.1).pose(1.3,dict(base='sit',head=24,hf=(215,140),hb=(215,120)),.4).pose(2.5,dict(base='sit',lean=18,hf=(235,128),hb=(180,150)),.3).pose(3.2,dict(base='sit',head=-4,hf=(230,125),hb=(215,120)),.4)
    def tel(c, t):
        c.save(); c.translate(530+telx(t),1000); on = t < 2.65
        caja(c,-62,-16,124,14,'#0c0d14',5,5)
        if on:
            g = cairo.RadialGradient(0,-20,5,0,-20,190); g.add_color_stop_rgba(0,.4,1,.6,.55); g.add_color_stop_rgba(1,.3,1,.5,0); c.set_source(g); c.rectangle(-190,-210,380,205); c.fill()
        c.restore()
    e.pinta(tel, 3)
    e.di(.35,2.6,T('📞 MAMÁ','📞 MOM').replace('📞 ',''),pos=(560,1000),col=(.45,1,.6),size=62).di(3.0,4.7,T('LUEGO LA LLAMO.',"I'LL CALL LATER."),h)
    e.son(.2,'vibra',1.2).son(1.2,'vibra',1.2).son(2.65,'pum',.8).cam0(560,1000,1.2).cam(.6,540,1000,1.5,1.8).cam(2.9,480,900,1.35,.5)
    perd = e; T_LL = e.t0
    # 5. demasiado tarde
    e, _ = comedor('tarde', 8.6, on=0., hum=False, tapa=lambda t: True, madre=False, entra='negro', oscuro=.93, color=(.5,.6,.9)); e.luz=(560,560); e.brillo=.12
    h = e.actor('hijo_traje', 1290, face=-1, pose='idle', z=3).move(.7,2.2,1010).pose(2.6,'sad',.6).move(3.9,4.5,960).pose(4.5,dict(base='reach',lean=20,hf=(230,190),hb=(150,200)),.4).pose(5.2,dict(base='lookat',head=30),.4).pose(6.9,'kneelcry',.5).tears(6.6).shake(7.1,9,3)
    def flores(c, t, h=h):
        J = h.joints(min(t,2.75)); x, y = J['hf']; r = .5
        if t > 2.75: k = clamp((t-2.75)/.45); y += (1405-y)*k*k; r += k*1.2
        c.save(); c.translate(x,y); c.rotate(-r); c.set_line_width(7); c.set_source_rgb(.25,.5,.3)
        for i in range(5): c.move_to(0,20); c.line_to(-30+i*15,-70)
        c.stroke()
        for i in range(5): c.arc(-34+i*17,-78-(i%2)*18,15,0,7); c.set_source_rgb(*LINE); c.set_line_width(8); c.stroke_preserve(); c.set_source_rgb(*hexc(('#e0322d','#ffd166')[i%2])); c.fill()
        c.restore()
    def nota(c, t, h=h):
        if t < 4.95: c.save(); c.translate(735,985); c.rotate(-.15); caja(c,-30,-26,60,44,'#f4ecd2',4); c.restore()
        else: J = h.joints(t); c.save(); c.translate(J['hf'][0]-14,J['hf'][1]-20); c.rotate(-.1); caja(c,-34,-28,68,52,'#f4ecd2',4); c.restore()
    e.pinta(flores, 4).pinta(nota, 5)
    e.di(5.4,8.3,T('"TE GUARDÉ UN PLATO.\nMAMÁ"','"I SAVED YOU A PLATE.\nMOM"'),pos=(540,560),col=(1,.9,.62),size=60)
    e.son(.35,'puerta',1.).son(2.7,'latido',1.2).son(3.2,'pum',.7).son(3.9,'latido',1.2).son(5.2,'latido',1.2).son(6.9,'pum',.8).son(7.4,'gota').son(8.0,'gota')
    e.cam0(900,960,1.25).cam(2.4,400,960,1.6,1.1).cam(4.2,760,960,1.4,.8).cam(6.8,820,1080,1.6,1.2)
    # 6. rebobinar
    ini = T_LL+1.0; fin = e.t0+8.2
    r = v.escena('rebobina', 1.5, 'negro', foco=False)
    def reb(im, t):
        k = ease(t/1.45); f = v.frame(fin+(ini-fin)*k)[...,:3].astype(np.float32)*.8; g = f.mean(2, keepdims=True); f = f*.45+g*np.array([.75,.6,.5],np.float32)
        f[(np.arange(HH)+int(t*900))%8 < 3] *= .6
        for q in range(3): y = int((t*1500+q*700)%HH); f[y:y+46] = np.roll(f[y:y+46], 60+q*40, 1)*1.5
        return np.clip(f,0,255).astype(np.uint8)
    r.post = reb; r.son(0,'rebobina',1.1)
    # 7. aún estás a tiempo
    e, h = oficina('otra_vez', 4.2, 'hijo_traje', entra='flash')
    h.poses[0] = (-9, h._p(dict(base='sit',head=24,hf=(215,140),hb=(215,120))), .01); h.pose(1.45,dict(base='sit',hf=(235,125),hb=(150,190)),.2).pose(1.8,'sitcall',.25).pose(2.5,dict(base='sitcall',head=-12,lean=-3),.4)
    def tel2(c, t, h=h):
        if t < 1.65: c.save(); c.translate(math.sin(t*90)*4,0); tel(c, .1); c.restore()
        else: J = h.joints(t); movil(c,J['hf'][0]-4,J['hf'][1]-14,.9,.2,True,(.4,1,.6))
    e.pinta(tel2, 3); e.letrero(.0,1.5,T('AÚN ESTÁS A TIEMPO.','YOU STILL HAVE TIME.'),y=330,size=80,col=(1,.85,.5))
    e.di(2.0,3.95,T('MAMÁ, VOY\nPARA ALLÁ.','MOM, I\'M ON\nMY WAY.'),h).son(.05,'vibra',1.).son(1.6,'golpe',1.).cam0(540,1000,1.5).cam(1.6,440,900,1.3,.5)
    # 8. la silla ocupada
    e, m = comedor('llega', 7.4, 'madre3', entra='barrido', tel=False, oscuro=.66)
    m.poses[0] = (-9, m._p('sitsad'), .01); m.pose(.9,dict(base='sit',head=-6),.3)
    m.pose(1.15,'idle',.45).move(1.2,1.25,300,None)
    # se levanta y lo abraza delante de la mesa
    m2 = m; m.z = 3; m.move(1.6,2.6,485).pose(2.5,'hug',.3).tears(3.0)
    h = e.actor('hijo_traje', 1290, face=-1, pose='idle', z=4).move(.5,2.5,775,'walk').pose(2.45,'hug',.35).tears(3.2)
    e.di(3.7,6.9,T('PERDÓN POR\nTARDAR.','SORRY I\nTOOK SO LONG.'),h).son(.3,'puerta',.7).son(2.6,'golpe',.9).son(2.6,'cristal',.8).son(4,'gota')
    e.cam0(640,960,1.1).cam(2.3,610,900,1.45,1.2).cam(4.5,610,860,1.6,2.5)
    # 9. los dos platos (enlaza con el principio)
    e, m = comedor('juntos', 4.4, 'madre3', entra='negro', tel=False, oscuro=.7)
    m.poses[0] = (-9, m._p(dict(base='siteat',lean=6)), .01); m.pose(1.4,'sit',.4).pose(2.2,'siteat',.4)
    h = e.actor('hijo_traje', 845, face=-1, pose='sit', z=0).pose(.8,'siteat',.4).pose(1.9,'sit',.4).pose(2.7,'siteat',.4)
    e.letrero(.6,4.2,T('LLÁMALA HOY.','CALL HER TODAY.'),y=330,size=86,col=(1,.85,.5)).cam0(540,960,1.3).cam(0,540,960,1.03,4.2)
    return v
