"""Papá, ¿pesa? — Para nada."""
from motor import *
from motor import T
from extra import *
LOOKS.update(padre_gris={**LOOKS['padre'],'hair':hexc('#6d6a6c')}, hijo_c=L(shirt='#4a6fa5', pants='#2f3a52', hair='#2a2320'), hijo_h=L(shirt='#e9e4d8', pants='#2f3a52', hair='#2a2320'))
def video():
    D = 33.65; NO = 'NOT AT ALL.'
    v = Video('07_carga', dict(titulo='"Is it heavy, Dad?" He always said no 💔', descripcion='You only feel the weight when it is your turn to carry it.\n\n#shorts #dad #motivation #family #animation #stickman', etiquetas=['dad','father','family','motivation','emotional','animation','stickman'], comentario='What did your parents carry without telling you? 👇'),
        dict(seed=52, tono=45, bpm=110, plan=[(0,'triste'),(10.,'base'),(23.,'tension'),(28.2,'silencio'),(D,'drop'),(50.6,'final')], mudo=[(D-.4,D)], ahogo=[(3.3,4.9),(22.2,24.6),(26.8,29.6)]))
    def en(*A):
        for a in A: a.yf = a.pisa = ladera
        return A[0]
    AT = dict(luz=(700,420), color=(1,.75,.45), brillo=.14, oscuro=.5); NO_ = dict(luz=(700,340), color=(.72,.84,1), brillo=.16, oscuro=.66)
    FIRME, ROTO = dict(base='carry',lean=12,head=6), dict(base='carry',lean=34,head=32,hip=.86)
    # 1. la pregunta
    e = v.escena('pregunta', 4.9, 'cuesta', **AT); e.haz = 0
    p = en(e.actor('padre', 170, pose=ROTO, z=2)).move(-1,1.2,300).pose(.7,FIRME,.35).move(1.3,3.2,330).pose(3.35,ROTO,.45).shake(3.4,9,5).sweat(3.4).tears(3.8)
    n = en(e.actor('nino', 560, scale=.62, pose=dict(base='fist',hf=(70,-120)), z=3)).move(-1,.5,690).turn(.6,-1).turn(3.0,1).move(3.05,4.9,960)
    e.pinta(carga(p,4),1.5).pinta(lambda c,t,n=n: globo(c,n,t,.8),2.5).di(.45,1.95,'IS IT HEAVY,\nDAD?',n).di(2.0,3.25,NO,p)
    e.cam0(480,960,1.0).cam(1.7,420,900,1.12,.8).cam(3.2,350,900,1.55,.9).son(3.4,'crujido',.8).son(3.5,'latido',1.1).son(4.3,'latido',1.1)
    # 2. la cena
    e = v.escena('cena', 5.3, 'comedor', entra='negro', luz=(540,470), color=(1,.78,.45), brillo=.42, oscuro=.72)
    e.pinta(lambda c,t: (silla(c,205,1420,1),silla(c,875,1420,-1)),0).pinta(lambda c,t: mesa(c,350,1150,380,270),3)
    n = e.actor('nino', 210, scale=.78, pose='sit', z=2).pose(3.9,'siteat',.35); p = e.actor('padre', 870, face=-1, pose='sit', z=1).pose(1.9,dict(base='sit',hf=(250,100),lean=14,head=2),.5).pose(3.2,'sit',.4).pose(4.0,dict(base='sit',lean=16,head=32,hf=(60,190),hb=(70,170)),.5)
    def platos(c, t):
        k = ramp(t,2.0,3.0); cuenco(c,640-190*k,1146)
    e.pinta(platos,4).di(.5,1.95,"AREN'T YOU\nHUNGRY?",n).di(2.2,3.7,'I ALREADY ATE.',p).cam0(540,1000,1.12).cam(2.2,540,1000,1.25,1.4).cam(3.9,790,1010,1.7,.9).son(4.3,'vibra',.45).son(2.1,'whoosh',.25)
    # 3. la lluvia
    e = v.escena('lluvia', 4.4, 'cuesta_noche', entra='barrido', **NO_); e.lluvia = 1.; e.haz = 0; PG = dict(base='carry',lean=20,head=16,hf=(235,-75))
    p = en(e.actor('padre', 200, pose=PG, z=2)).move(-1,4.4,430).shake(0,9,3.5); n = en(e.actor('nino', 440, scale=.62, z=3, pose='idle')).move(-1,4.4,670).turn(.5,-1).turn(2.0,1)
    def paraguas(c, t, p=p):
        x, y = p.joints(t)['hf']; c.set_line_cap(1); c.set_line_width(20); c.set_source_rgb(*LINE); c.move_to(x,y+40); c.line_to(x+50,y-190); c.stroke(); c.set_line_width(8); c.set_source_rgb(.8,.8,.85); c.move_to(x,y+40); c.line_to(x+50,y-190); c.stroke()
        c.save(); c.translate(x+52,y-150); c.rotate(.12); c.new_path(); c.arc(0,0,190,math.pi,2*math.pi)
        for i in range(4): c.arc(190-47.5-i*95,0,47.5,0,math.pi) if 0 else c.curve_to(190-i*95-20,-30,190-i*95-75,-30,190-(i+1)*95,0)
        c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(14); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*hexc('#d8302b')); c.fill()
        for i in (-1,1): c.move_to(0,-186); c.curve_to(i*50,-150,i*88,-80,i*95,-8)
        c.set_source_rgba(0,0,0,.35); c.set_line_width(6); c.stroke(); c.restore()
    e.pinta(carga(p,4),1.5).pinta(paraguas,4).di(.4,1.9,"AREN'T YOU\nCOLD?",n).di(1.95,3.3,NO,p).cam0(400,930,1.05).cam(.4,480,880,1.15,1.5).cam(3.,370,800,1.45,1.2).son(3.3,'gota',.6)
    # 4. los años
    for i, (ed, sc, lk, q, a_, st) in enumerate((('AGE 8',.72,'nino','padre',18,'cuesta'),('AGE 13',.86,'hijo_c','padre_gris',26,'cuesta_noche'),('AGE 18',.98,'hijo_h','padre_viejo',34,'cuesta'))):
        e = v.escena('edad%d'%i, 1.4, st, entra='flash', **(NO_ if i == 1 else AT)); e.haz = 0
        p = en(e.actor(q, 290, pose=dict(base='carry',lean=a_,head=a_*.7,hip=.97-.04*i), z=2)).move(-1,1.4,350); en(e.actor(lk, 660, scale=sc, z=3)).move(-1,1.4,760)
        e.pinta(carga(p,4+i,1-.06*i),1.5).letrero(-1,2,ed,y=1450,size=96).di(.12,1.35,NO,pos=(560,1270),size=60-4*i).cam0(500,900,.98+.03*i).cam(0,500,890,1.05+.03*i,1.4).son(0,'golpe',.6+.15*i).son(.1,'pum',.7)
    # 5. date prisa
    e = v.escena('prisa', 4.5, 'cuesta', entra='barrido', **AT); e.haz = 0
    p = en(e.actor('padre_viejo', 200, pose=dict(base='carry',lean=36,head=20,hip=.86), z=2)).move(0,1.5,270).pose(1.8,dict(base='carry',lean=32,head=-4,hip=.88),.4).pose(3.5,dict(base='carry',lean=44,head=34,hip=.5,ff=(150,0),fb=(-205,12)),.4).shake(3.4,9,4).sweat(.2)
    n = en(e.actor('hijo_h', 760, z=3, pose=dict(base='open',head=0))).turn(.05,-1).turn(1.7,1).pose(1.75,'idle',.3).move(2.2,4.3,1500)
    e.pinta(carga(p,6,.88),1.5).di(.2,1.7,'HURRY UP, DAD.',n).di(1.9,3.4,'GO AHEAD, SON.',p).cam0(560,860,.98).cam(1.7,420,880,1.12,.8).cam(3.2,330,930,1.4,.9).son(3.6,'golpe',.9).tiembla(3.6,20,.4)
    # 6. la primera caja
    e = v.escena('una', 5.2, 'cuesta_noche', entra='negro', **NO_); e.haz = .1
    n = en(e.actor('hijo_h', 420, z=2, pose='proud')).pose(.75,'fall',.16).pose(1.7,dict(base='carry',lean=34,head=20,hip=.52,ff=(170,0),fb=(-205,12)),.5).shake(1.6,9,5).sweat(1.4)
    def cae(c, t, n=n):
        x, y, r, k = lomo(n, t); q = clamp(t/.7)**2; bulto(c, x, y-(1-q)*1100, 0, r+(1-q)*.8, 1.05)
    e.pinta(cae,3).di(1.6,3.2,"IT'S JUST\nONE BOX...",n).di(3.45,5.1,'HE CARRIED SIX.',n).son(.7,'golpe',1.3).tiembla(.7,34,.5).son(3.45,'latido',1.2).son(4.3,'latido',1.2).cam0(440,900,1.05).cam(1.4,440,980,1.35,1.).cam(3.4,470,1000,1.65,1.)
    # 7. entiende
    dd = D-v.dur; e = v.escena('entiende', dd, 'cuesta_noche', entra='negro', **NO_); e.haz = .1
    n = en(e.actor('hijo_h', 420, z=2, pose='sad')).tears(.9).pose(1.6,'cover',.5).pose(3.3,dict(base='idle',head=-4),.3).turn(3.4,-1).move(3.6,5.6,-900,'run')
    e.pinta(lambda c,t: bulto(c,690,ladera(690)+4,0,-.29,1.05),1)
    e.recuerdo(.3,3.2,v.esc[0],2.1,(540,315),330,185,.47,(420,800),cola=n).di(.7,3.1,NO,pos=(620,575)).cam0(450,790,1.15).cam(1.4,440,720,1.2,1.6).cam(3.3,300,1000,1.05,.8); [e.son(q,'latido',1.2) for q in (.5,1.4,2.3,3.1)]; e.son(dd-1.6,'subida:1.5',1.)
    # 8. me toca a mí
    e = v.escena('turno', 5.4, 'cuesta', entra='flash', **{**AT,'brillo':.24}); e.haz = 0; K0, K1 = .75, 1.45
    p = en(e.actor('padre_viejo', 330, z=2, pose=dict(base='carry',lean=44,head=34,hip=.5,ff=(150,0),fb=(-205,12)))).pose(1.5,dict(base='kneel',head=0),.4).pose(2.9,dict(base='idle',lean=10,head=0),.8).pose(4.0,dict(base='proud',head=-4),.6).tears(2.6)
    n = en(e.actor('hijo_h', 1250, face=-1, z=3)).move(-.3,.6,720,'run').pose(.6,dict(base='cheer',lean=14,hf=(200,-190),hb=(170,-200)),.2).turn(1.2,1).pose(1.2,dict(base='carry',lean=24,head=18,hip=.86),.3).pose(2.2,dict(base='carry',lean=10,head=-4),.5)
    def pasa(c, t, p=p, n=n):
        a, b = lomo(p, min(t,K0)), lomo(n, max(t,K1)); k = ramp(t,K0,K1); x, y, r = (a[i]*(1-k)+b[i]*k for i in range(3)); y -= 330*math.sin(math.pi*k)
        for i in range(6): bulto(c, x+math.sin(r)*i*86+((i*37)%5-2)*6, y-math.cos(r)*i*86, i, r+.02*math.sin(t*3+i), .88)
    e.pinta(pasa,1.5).di(2.2,4.0,'MY TURN, DAD.',n).cam0(520,930,1.0).cam(.9,560,925,.97,.6).cam(2.4,570,860,1.08,1.2).cam(4.,480,860,1.2,1.2).son(0,'golpe',1.2).son(1.45,'golpe',1.2).tiembla(1.45,30,.5)
    # 9. suben juntos, el peso se va rompiendo
    e = v.escena('suben', 4.2, 'cuesta_alba', entra='flash', luz=(760,420), color=(1,.9,.6), brillo=.04, oscuro=.4); e.haz = 0; R_ = [.7+.52*i for i in range(6)]
    n = en(e.actor('hijo_h', 160, z=2, pose=dict(base='carry',lean=20,head=6))).move(-1,4.2,520); p = en(e.actor('padre_viejo', 520, z=3, pose=dict(base='idle',head=-4))).move(-1,4.2,900)
    for i, q in enumerate(R_): n.pose(q,dict(base='carry',lean=17-3.4*i,head=4-3*i),.25); e.son(q,'crujido',1.).son(q,'pum',.7)
    def rompe(c, t, n=n, R_=R_):
        x, y, r, k = lomo(n, t)
        for i in range(6):
            u = t-R_[5-i]; X, Y = x+((i*37)%5-2)*6, y-i*86
            if u < 0: bulto(c, X, Y, i, r, .88)
            elif u < .9:
                rr = random.Random(i)
                for j in range(14): a = rr.random()*6.28; s = 150+rr.random()*380; c.save(); c.translate(X+math.cos(a)*s*u-u*160, Y-50+math.sin(a)*s*u+600*u*u); c.rotate(a+u*9); c.rectangle(-22,-9,44,18); c.restore(); c.set_source_rgba(*hexc(TONOS[i]),1-u/.9); c.fill()
    e.pinta(rompe,1.5).cam0(400,900,1.0).cam(0,540,820,1.05,4.)
    # 10. la misma pregunta, al revés
    e = v.escena('cima', 8.4, 'cima', entra='negro', luz=(400,480), color=(1,.9,.65), brillo=.03, oscuro=.4); e.haz = .03
    e.pinta(lambda c,t: (caja(c,610,1190,340,30,'#8a5a34',7),caja(c,635,1220,24,200,'#6b4527',6),caja(c,896,1220,24,200,'#6b4527',6)),0)
    m = e.actor('madre3', 1000, face=-1, scale=.92, z=0, pose='idle').pose(.6,'wave',.4).pose(2.2,'idle',.4)
    reg = dict(base='sit',hf=(165,190),hb=(140,194)); p = e.actor('padre_viejo', 790, face=-1, z=1, pose=reg).pose(.9,dict(reg,head=2,hf=(200,120)),.4).pose(3.5,dict(reg,head=14),.5).pose(4.7,'sitcry',.6).tears(4.8).pose(6.3,'sithug',.6)
    n = e.actor('hijo_h', -140, z=2).move(-.5,1.0,290).pose(2.7,dict(base='open',head=-2,hf=(120,200),hb=(-90,240)),.4).pose(5.2,'kneel',.5).move(6.0,6.4,395,None).pose(6.2,dict(base='kneelhug',lean=14,hip=.56,ff=(70,0)),.5)
    e.di(1.1,2.9,'WAS IT HEAVY,\nSON?',p).di(3.1,4.7,NO,n).son(3.1,'latido',1.).son(6.4,'golpe',.5).son(5.2,'gota',.6).cam0(540,960,1.05).cam(2.6,470,960,1.25,.9).cam(4.4,640,1010,1.45,.9).cam(6.3,580,1010,1.5,.8).cam(7.2,560,940,1.02,1.3)
    # 11. el globo -> enlaza con el principio
    e = v.escena('globo', 4.75, 'cuesta_alba', entra='negro', luz=(760,420), color=(1,.9,.6), brillo=.03, oscuro=.4); e.haz = 0
    n = en(e.actor('hijo_h', 170, z=2)).move(-1,4.4,430); p = en(e.actor('padre_viejo', 540, z=3, pose=dict(base='fist',hf=(70,-120),head=-10))).move(-1,1.6,720).turn(1.8,-1).pose(1.8,dict(base='cheer',hf=(70,-140),hb=(-90,-180)),.3).turn(3.0,1).pose(3.0,dict(base='fist',hf=(70,-120)),.3).move(3.1,4.4,860)
    e.pinta(lambda c,t: globo(c,p,t,1.),2.5).son(1.8,'cristal',.7).cam0(520,860,1.03).cam(1.2,540,820,1.05,2.)
    return v
