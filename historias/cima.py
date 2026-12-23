"""Lo subió a hombros para que viera el amanecer. Él nunca lo había visto. (acaba en lo más alto)"""
from motor import *
from extra import *
from luz import halo
PI = '#fbfaf7'; AZ = '#3f74c4'; MA = '#8a5a34'
_p = dict(pants='#38332d', hair='#2a2320', extra=('barba',))
LOOKS.update(papa=L(shirt=MA, shoe='#5a3a22', **_p), papa_f=L(shirt='#c9c4b8', shoe='#5a3a22', **_p), papa_d=L(shirt='#c9c4b8', shoe='#f0d9c4', **_p),
  papa_m=L(shirt=MA, shoe='#5a3a22', **{**_p,'hair':'#6d6a6c'}), papa_v=L(shirt=MA, shoe='#5a3a22', **{**_p,'hair':'#b9bac0'}),
  crio=L(shirt=AZ, pants='#2c3550', shoe='#d9d9e0', hair='#2a2320'), crio_a=L(shirt=MA, pants='#2c3550', shoe='#d9d9e0', hair='#2a2320'), crio_b=L(shirt=MA, pants='#2c3550', shoe='#5a3a22', hair='#2a2320'), hijo_a=L(shirt=AZ, pants='#2c3550', shoe='#4a3a30', hair='#2a2320'))
XC, YC, K_ = 2600, 432, .38
def tierra(x): return 1420-K_*x+7*math.sin(x*.021)+5*math.sin(x*.047) if x < XC else YC+7*math.sin(XC*.021)+5*math.sin(XC*.047)
V = lambda q, t: q(t) if callable(q) else q
def monte(dia=0., p=.4):
    """dia 0 noche .. 1 amanecer pleno; p fuerza de la luz del sol"""
    def f(c, t):
        d, k = V(dia,t), V(p,t); c.save(); g = cairo.LinearGradient(0,-1300,0,1300)
        for s_, a, b in ((0,(.02,.03,.10),(.12,.20,.50)),(.40,(.05,.08,.21),(.40,.28,.56)),(.62,(.10,.14,.30),(.86,.40,.42)),(.80,(.15,.19,.36),(.98,.60,.32)),(1,(.19,.24,.42),(1.,.78,.48))): g.add_color_stop_rgb(s_,*mix(a,b,d))
        c.set_source(g); c.rectangle(-3000,-2600,9000,6000); c.fill(); r = random.Random(5)
        for i in range(330): x, y = -1800+r.random()*6600, -1500+r.random()*2100; c.arc(x,y,1.3+r.random()*2.8,0,7); c.set_source_rgba(1,1,1,max(0,1-d*1.5)*(.25+.55*r.random())); c.fill()
        sx, sy = XC+1130, 760-560*d; c.set_operator(cairo.OPERATOR_ADD)
        for R, q in ((2500,.34),(850,.42)): g = cairo.RadialGradient(sx,sy,20,sx,sy,R); g.add_color_stop_rgba(0,1,.76,.40,q*k); g.add_color_stop_rgba(.4,1,.52,.24,q*k*.34); g.add_color_stop_rgba(1,1,.4,.15,0); c.set_source(g); c.arc(sx,sy,R,0,7); c.fill()
        for i in range(16):
            a = i*.3927+t*.045; w = .06+.03*math.sin(i*2.3); g = cairo.RadialGradient(sx,sy,120,sx,sy,2400); g.add_color_stop_rgba(0,1,.82,.5,.17*k*d); g.add_color_stop_rgba(1,1,.7,.3,0); c.new_path(); c.move_to(sx,sy); c.line_to(sx+2400*math.cos(a-w),sy+2400*math.sin(a-w)); c.line_to(sx+2400*math.cos(a+w),sy+2400*math.sin(a+w)); c.close_path(); c.set_source(g); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); c.arc(sx,sy,150,0,7); c.set_source_rgba(1,.95,.78,ramp(d,.12,.4)); c.fill()
        for j in range(3):                                                    # cordilleras
            c.move_to(-3000,2600); r = random.Random(20+j); x = -3000; up = 1
            while x < 6200: c.line_to(x,(820+j*130)-(r.random()*300+120 if up else 0)*(1-.2*j)); x += 150+r.random()*190; up ^= 1
            c.line_to(6200,2600); c.close_path(); c.set_source_rgb(*mix((.13-.02*j,.17-.025*j,.33-.05*j),(.72-.12*j,.42-.09*j,.50-.09*j),d)); c.fill()
        for j in range(4):                                                    # mar de nubes
            y0 = 900+j*95; r = random.Random(40+j); q = mix((.20+.03*j,.25+.03*j,.43+.04*j),(1.,.72+.05*j,.58+.08*j),d)
            for i in range(46): x = -3000+i*200+r.random()*90+t*(5+3*j); rr = 95+r.random()*85; c.arc(x,y0+r.random()*34,rr,0,7); c.set_source_rgb(*q); c.fill(); c.arc(x-12,y0-rr*.28,rr*.66,0,7); c.set_source_rgba(1,1,1,.05+.10*d); c.fill()
            c.rectangle(-3000,y0+30,9200,2000); c.set_source_rgb(*q); c.fill()
        def perfil(off=0):
            c.new_path(); c.move_to(-3000,3000); c.line_to(-3000,tierra(-3000)+off)
            for x in range(-1500,XC,30): c.line_to(x,tierra(x)+off)
            y = tierra(XC)+off; c.line_to(XC,y); c.line_to(XC+760,y); c.line_to(XC+800,y+60); c.line_to(XC+770,y+300); c.line_to(XC+900,y+700); c.line_to(XC+1000,3000); c.close_path()
        perfil(); c.set_source_rgb(*LINE); c.set_line_width(20); c.set_line_join(1); c.stroke()
        perfil(); g = cairo.LinearGradient(-200,0,1500,0); g.add_color_stop_rgb(0,*mix((.22,.29,.26),(.45,.52,.30),d)); g.add_color_stop_rgb(.5,*mix((.36,.40,.50),(.66,.55,.50),d)); g.add_color_stop_rgb(1,*mix((.62,.70,.88),(1.,.88,.82),d)); c.set_source(g); c.fill()
        perfil(70); g = cairo.LinearGradient(0,0,0,1); c.set_source_rgba(*mix((.10,.12,.22),(.42,.26,.32),d),.55); c.fill()
        c.save(); perfil(70); c.clip(); r = random.Random(9)
        for i in range(210):
            x = -1300+r.random()*4600; y = tierra(x)+100+r.random()*900; w = 40+r.random()*120; c.new_path(); c.move_to(x,y); c.line_to(x+w,y-w*.3); c.line_to(x+w*.8,y+w*.35); c.close_path(); c.set_source_rgba(*((0,0,.03,.22) if i%2 else (1,1,1,.05+.05*d))); c.fill()
        c.restore(); r = random.Random(12)
        for i in range(26):                                                   # pinos abajo, rocas arriba
            x = -1100+i*118+r.random()*50; y = tierra(x)
            if x < 950 and not -60 < x < 760:
                h = 220+r.random()*190
                for m in range(3): yy = y-h*.18-m*h*.25; w = h*(.30-.07*m); c.new_path(); c.move_to(x-w,yy); c.line_to(x,yy-h*.42); c.line_to(x+w,yy); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*mix((.10,.19,.20),(.28,.36,.22),d)); c.fill()
                c.rectangle(x-7,y-h*.2,14,h*.24); c.set_source_rgb(*LINE); c.fill()
        c.restore()
    return f
def lapida(papa=lambda t: 0):
    """piedra de la cumbre con el nombre de los que llegaron"""
    def f(c, t):
        x, y = XC+385, tierra(XC+9); c.new_path(); c.move_to(x-165,y+6); c.line_to(x-150,y-430); c.curve_to(x-120,y-540,x+110,y-550,x+150,y-430); c.line_to(x+168,y+6); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(18); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(.44,.47,.56); c.fill_preserve(); c.save(); c.clip(); c.rectangle(x-170,y-560,46,600); c.set_source_rgba(1,1,1,.13); c.fill(); c.restore()
        if MUDO: return
        E.rotulo(c,'WHO REACHED',x,y-448,31,(.10,.11,.16)); E.rotulo(c,'THE TOP',x,y-412,31,(.10,.11,.16))
        for i, n in enumerate(('ANNA','TOM','LEO','SARA','JACK','MIA','NOAH','EMMA')): E.rotulo(c,n,x-70+(i%2)*140,y-350+(i//2)*56,34,(.17,.18,.25))
        k = V(papa,t)
        if k > 0: halo(c,x,y-92,250,.30*k); [E.rotulo(c,'DAD',x+7*math.cos(q*.785),y-52+7*math.sin(q*.785),104,(.16,.07,.05),a=k) for q in range(8)]; E.rotulo(c,'DAD',x,y-52,104,(1,.80,.30),a=k)
    return f
def nieve(f_=1., v=520):
    def f(c, t):
        q = V(f_,t); r = random.Random(3); c.set_line_cap(1)
        x0, y0 = c.device_to_user(-60,-60); x1, y1 = c.device_to_user(1140,1980); W_, H_ = x1-x0, y1-y0
        for i in range(int(230*q)):
            z = .4+r.random(); x = x1-((r.random()*W_+v*z*t) % W_); y = y0+((r.random()*H_+230*z*t+26*math.sin(t*2+i)) % H_); c.arc(x,y,2+4.2*z*r.random(),0,7); c.set_source_rgba(1,1,1,.30+.5*r.random()); c.fill()
    return f
def bandera(a, si=lambda t: 1, fin=lambda t: 0):
    def f(c, t):
        if not si(t): return
        J = a.joints(t); k = J['k']*(1+.35*fin(t)); x, y = J['hf']; c.save(); c.translate(x,y); c.rotate(.10*J['f']+.05*math.sin(t*3)); c.scale(k,k); c.set_line_cap(1)
        for w, q in ((18,LINE),(8,hexc('#c79a63'))): c.set_line_width(w); c.set_source_rgb(*q); c.move_to(0,60); c.line_to(0,-270); c.stroke()
        c.new_path(); c.move_to(0,-268)
        P = [(-i*24,-268+9*i*.5+(3+i*1.9)*math.sin(t*8-i*.8)) for i in range(9)]
        for q in P: c.line_to(*q)
        for i, q in reversed(list(enumerate(P))): c.line_to(q[0],q[1]+126-i*5)
        c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(13); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*hexc('#e0322d')); c.fill(); c.restore()
    return f
LLEVA = dict(base='idle',lean=13,head=2,hip=.97,hf=(86,60),hb=(70,68)); AHOR = dict(base='idle',lean=5,head=-6,hip=1.,ff=(135,215),fb=(120,222))
class Voz:                                                                       # ancla del bocadillo a un lado de la cara
    def __init__(s, a, dx, dy): s.a, s.dx, s.dy = a, dx, dy
    def joints(s, t): J = dict(s.a.joints(t)); J['head'] = (J['head'][0]+s.dx, J['head'][1]+s.dy); return J
def monta(e, r, a, t0=-9, t1=99):
    """r va a hombros de a entre t0 y t1"""
    J0 = r.joints; r.z = a.z-.1; mv, x00 = r.moves, r.x0
    def jt(t):
        k = ramp(t,t0,t0+.55)*(1-ramp(t,t1,t1+.5)) if t0 > -5 else 1-ramp(t,t1,t1+.5)
        r.moves, r.x0, r.yf, r.pisa = mv, x00, tierra, (tierra if k < .02 else None)
        if k < .02: return J0(t)
        x = r.state(t)[1]; A = a.joints(t); X, Y = A['neck'][0]-A['f']*30*A['k'], A['neck'][1]+440*r.scale+2*A['k']; r.moves = []; r.x0 = x+(X-x)*k; y = tierra(x)+(Y-tierra(x))*k-90*math.sin(math.pi*k); r.yf = lambda q: y; return J0(t)
    r.joints = jt
    def pierna(c, t):
        J = r.joints(t)
        if not (t0+.4 < t < t1+.1): return
        k = J['k']; lk = LOOKS[J['look']]; c.set_line_cap(1); c.set_line_join(1)
        for w, q in ((57,LINE),(44,tuple(v*.8*r.tone for v in lk['pants']))): c.set_line_width(w*k); c.set_source_rgb(*q); c.move_to(*J['hip']); c.line_to(*J['knf']); c.line_to(*J['ftf']); c.stroke()
        x, y = J['ftf']; c.save(); c.translate(x+14*k*J['f'],y+4*k); c.rotate(.5*J['f']); c.scale(44*k,24*k); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(12*k); c.stroke_preserve(); c.set_source_rgb(*(v*r.tone for v in lk['shoe'])); c.fill()
        for q, w in ((LINE,51),(tuple(v*.95*a.tone for v in LOOKS[a.joints(t)['look']]['shirt']),38)): A = a.joints(t); c.set_line_width(w*A['k']); c.set_source_rgb(*q); c.move_to(*A['sh']); c.line_to(*A['elf']); c.line_to(*A['hf']); c.stroke()
        c.arc(*A['hf'],27*A['k'],0,7); c.set_source_rgb(*LINE); c.fill(); c.arc(*A['hf'],21*A['k'],0,7); c.set_source_rgb(*(v*a.tone for v in hexc(PI))); c.fill()
    e.pinta(pierna, a.z+.05); return r
def vaho(a):
    def f(c, t):
        q = (t*.55) % 1; J = a.joints(t); x, y = J['head'][0]+J['f']*(90+80*q)*J['k'], J['head'][1]+(20-46*q)*J['k']
        for i in range(3): c.arc(x+i*17*J['k'],y-i*9*J['k'],(12+26*q)*J['k'],0,7); c.set_source_rgba(1,1,1,.20*math.sin(math.pi*q)); c.fill()
    return f
def ojo(x, z, H=900, M=250):
    """altura de cámara para que quepan cabeza (H sobre el suelo) y bocadillo"""
    return tierra(x)-H-M+960/z
def video():
    D = 33.65; MV = 'MANY TIMES.'
    v = Video('10_cima', dict(titulo='His dad said he had seen it "many times" 🌅', descripcion='He never saw the view. He was too busy carrying his son.\n\n#shorts #dad #motivation #animation #stickman', etiquetas=['dad','father','family','motivation','emotional story','animated story','stickman animation'], comentario='What did your dad give up for you? 👇'),
        dict(seed=81, tono=45, bpm=110, plan=[(0,'triste'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')], mudo=[(D-.4,D)], continua=True))
    K = dict(foco=False)
    def en(*A):
        for a in A: a.yf = a.pisa = tierra
        return A[0]
    # 1. la pregunta
    e = v.escena('base', 5.2, 'negro', **K); e.pinta(monte(.30,.7),-9)
    n = en(e.actor('crio', 330, scale=.60, z=3, pose=dict(base='fist',hf=(150,-200),head=-28))); p = en(e.actor('papa', 610, face=-1, z=2, pose=dict(base='idle',head=14)))
    n.pose(1.6,dict(base='fist',hf=(110,-120),head=-20),.3); p.pose(1.45,dict(base='point',hf=(-215,-95),head=-12),.35).pose(2.7,dict(base='idle',head=18),.35).pose(3.85,dict(base='idle',head=-4,hf=(60,200)),.4)
    e.pinta(bandera(n),2.9).di(.15,1.5,"WHAT'S\nUP THERE?",n).di(1.55,2.6,'THE SUNRISE.',p).di(2.65,3.8,'HAVE YOU\nSEEN IT?',n).di(3.85,5.12,MV,p)
    e.cam0(560,ojo(610,.80,900,420),.80).cam(.2,520,ojo(610,1.1,960),1.1,1.5).cam(2.7,500,ojo(610,1.3),1.3,.9)
    # 2. el abrigo
    e = v.escena('frio', 4.9, 'negro', entra='barrido', **K); e.pinta(monte(.06,.4),-9).pinta(nieve(.8),9)
    p = en(e.actor('papa', 1130, z=2, pose=LLEVA)).move(-1,1.5,1290).change(2.1,'papa_f').pose(1.65,dict(LLEVA,lean=8,hf=(40,-150),hb=(20,-140)),.35).pose(2.35,LLEVA,.35).move(2.6,4.9,1440).shake(2.7,9,5)
    n = e.actor('crio', 1130, scale=.60, pose=AHOR).shake(0,2.0,5).change(2.1,'crio_a'); monta(e,n,p); n.pose(.1,dict(AHOR,hf=(60,60),hb=(50,70),head=14),.2).pose(2.4,dict(AHOR,hf=(120,-60)),.35)
    e.pinta(bandera(n,si=lambda t: t > 2.5),1.85).pinta(vaho(p),5).di(.25,1.5,"I'M COLD.",n).di(2.35,3.25,'AND YOU?',n).di(3.3,4.75,'NEVER.',Voz(p,250,40)).son(2.1,'whoosh',.4)
    e.cam0(1190,ojo(1190,1.0,1150),1.0).cam(1.5,1330,ojo(1300,1.15,1150),1.15,1.).cam(3.1,1440,ojo(1400,1.2,1200,190),1.2,1.3)
    # 3. las botas
    e = v.escena('botas', 4.9, 'negro', entra='negro', **K); e.pinta(monte(.12,.4),-9).pinta(nieve(.45),9)
    n = en(e.actor('crio_a', 1620, scale=.60, z=3, pose=dict(base='sad',head=30))).pose(1.6,dict(base='idle',head=16),.4).change(2.5,'crio_b').pose(2.6,dict(base='idle',head=-20),.3)
    p = en(e.actor('papa_f', 1890, face=-1, z=2, pose='idle')).pose(1.35,dict(base='kneel',head=6,hf=(200,235),hb=(170,235)),.45).change(2.5,'papa_d').pose(2.75,dict(base='idle',head=16),.45).shake(3.6,9,3).turn(3.75,1).move(3.8,4.9,2010)
    e.di(.25,1.5,'MY FEET HURT.',n).di(2.55,3.3,'AND YOURS?',n).di(3.3,4.15,'I LIKE SNOW.',p).son(2.5,'cristal',.6).son(4.0,'paso',.8).son(4.4,'paso',.8)
    e.cam0(1750,ojo(1890,1.12),1.12).cam(1.4,1750,ojo(1890,1.25),1.25,.9).cam(4.15,1960,tierra(1960)-130,2.1,.45)
    # 4. los años
    for i, (ed, q, x, ln) in enumerate((('AGE 8','papa',1180,14),('AGE 12','papa',1500,20),('AGE 16','papa_m',1850,26),('AGE 20','papa_v',2180,34))):
        e = v.escena('anos%d'%i, 1.2, 'negro', entra='flash', **K); e.pinta(monte((.32,.05,.34,.05)[i],.6),-9).pinta(nieve(.25+.15*i),9)
        p = en(e.actor(q, x-30, z=2, pose=dict(LLEVA,lean=ln,head=ln*.4) if i < 2 else dict(base='idle',lean=ln,head=ln*.5,hf=(120,215)))).move(-1,1.2,x+60)
        if i < 2: n = e.actor('crio', x, scale=(.60,.74)[i], pose=dict(AHOR,hf=(110,-90))); monta(e,n,p)
        else: n = en(e.actor('hijo_a', x+190, scale=(.88,.98)[i-2], z=3, pose=dict(base='idle',hf=(110,-70)))).move(-1,1.2,x+300)
        e.pinta(bandera(n),n.z-.05).letrero(-1,2,ed,y=1500,size=104).cam0(x+90,tierra(x)-370,1.0-.02*i).cam(0,x+110,tierra(x)-370,1.09-.02*i,1.2).son(0,'golpe',.5+.12*i)
    # 5. sigue tú
    e = v.escena('sigue', 5.0, 'negro', entra='negro', **K); e.pinta(monte(.10,.5),-9).pinta(nieve(.5),9)
    p = en(e.actor('papa_v', 2010, z=2, pose=dict(base='idle',lean=30,head=14))).move(-.5,.5,2060).pose(.55,dict(base='fall',lean=32,head=0),.3).pose(1.0,dict(base='kneel',lean=16,head=-12,hf=(150,200)),.4).pose(2.9,dict(base='kneel',lean=6,head=-14,hf=(190,60)),.4).pose(4.0,dict(base='kneel',lean=20,head=22),.6)
    n = en(e.actor('hijo_a', 2450, scale=.98, z=3, pose='idle')).turn(.65,-1).pose(.7,dict(base='idle',head=16),.3).pose(1.6,dict(base='give',hf=(200,130)),.4).pose(3.2,'idle',.4).turn(3.7,1).move(3.75,5.0,2760)
    e.pinta(bandera(n),2.95).pinta(vaho(p),5).di(.75,1.65,'GO AHEAD.',Voz(p,-90,0)).di(1.7,2.85,"YOU'LL MISS IT.",n).di(2.9,4.35,"I'VE SEEN IT\nMANY TIMES.",Voz(p,-60,0)).son(.65,'golpe',.7)
    e.cam0(2230,ojo(2450,1.02),1.02).cam(2.7,2210,ojo(2450,1.12),1.12,1.).cam(3.9,2130,ojo(2060,1.4,700),1.4,1.)
    # 6. la piedra de los nombres
    e = v.escena('nombres', 4.9, 'negro', entra='barrido', **K); e.pinta(monte(.14,.7),-9).pinta(lapida(),-1).pinta(nieve(.2),9)
    n = en(e.actor('hijo_a', 2520, scale=.98, z=3)).move(-.3,1.1,XC+95).pose(1.2,dict(base='point',hf=(215,-40),head=-6),.4).pose(1.9,dict(base='point',hf=(225,60),head=4),.5).pose(2.5,dict(base='point',hf=(215,150),head=20),.5).pose(3.2,dict(base='sad',head=26),.6).tears(3.6)
    e.di(1.35,2.9,"WHERE'S DAD?",n).di(3.2,4.8,'HE NEVER\nSAW IT.',n).son(3.2,'latido',1.2).son(4.0,'latido',1.2)
    e.cam0(XC+100,ojo(XC,1.0),1.0).cam(.9,XC+220,ojo(XC,1.4),1.4,.9).cam(3.0,XC+190,ojo(XC,1.32),1.32,.8)
    # 7. abajo, saluda
    e = v.escena('abajo', D-v.dur, 'negro', entra='negro', **K); e.pinta(monte(.12,.6),-9).pinta(nieve(.3),9)
    n = en(e.actor('hijo_a', XC+40, scale=.98, face=-1, z=3, pose=dict(base='sad',head=30))).tears(0).pose(2.75,dict(base='yell',lean=20,hf=(120,150)),.25).move(3.0,3.95,2500,'run')
    p = en(e.actor('papa_v', 1960, z=2, pose=dict(base='sit',hip=.3,lean=6,head=-8,hf=(120,-190),ff=(230,0),fb=(190,0)))); [p.pose(.3+i*.32,dict(base='sit',hip=.3,lean=6,head=-8,hf=(120 if i%2 else 190,-190 if i%2 else -160),ff=(230,0),fb=(190,0)),.22) for i in range(10)]
    e.recuerdo(.9,2.8,v.esc[0],3.75,(600,400),350,250,.52,(490,760),cola=n).di(1.1,2.75,MV,pos=(600,790))
    e.cam0(1990,440,1.3).cam(.5,2300,170,.72,1.).cam(1.6,2330,170,.77,1.6).son(.4,'latido',1.).son(1.3,'latido',1.).son(2.2,'latido',1.1).son(D-e.t0-1.6,'subida:1.5',1.)
    # 8. vuelve a por él
    e = v.escena('vuelve', 5.2, 'negro', entra='flash', **K); e.pinta(monte(.18,.7),-9).pinta(nieve(.6),9)
    p = en(e.actor('papa_v', 1960, z=2, pose=dict(base='kneel',lean=20,head=26))).pose(1.2,dict(base='kneel',lean=6,head=-14),.4).pose(3.0,dict(base='kneel',lean=14,head=24),.4).pose(3.8,dict(base='kneel',lean=2,head=-16,hf=(210,30)),.5).tears(3.2)
    n = en(e.actor('hijo_a', 2580, scale=.98, face=-1, z=3)).move(-.2,.8,2330,'run').pose(.85,dict(base='kneel',lean=4,head=6),.35).pose(3.6,dict(base='kneel',lean=10,head=10,hf=(215,60)),.5).tears(1.4)
    def estela(c, t):
        if t < 1.0: r = random.Random(int(t*30)); x = n.joints(t)['x']; [ (c.arc(x+r.random()*170,tierra(x)-r.random()*70,8+r.random()*22,0,7), c.set_source_rgba(1,1,1,.4), c.fill()) for _ in range(14)]
    e.pinta(estela,4).di(1.6,2.95,'YOU NEVER\nSAW IT.',n).di(3.1,5.05,'I WAS\nCARRYING YOU.',Voz(p,-20,0)).son(.85,'golpe',.8).cam0(2420,ojo(2500,.92),.92).cam(.2,2150,ojo(2330,1.2,720),1.2,1.2).cam(2.9,2140,ojo(2330,1.42,720),1.42,.9)
    # 9. me toca
    e = v.escena('turno', 3.3, 'negro', **K); e.pinta(monte(.2,.75),-9).pinta(nieve(.5),9)
    n = en(e.actor('hijo_a', 2250, scale=.98, z=2, pose=dict(base='kneel',lean=16,head=6,hf=(80,90),hb=(60,95)))).pose(2.1,LLEVA,.6).move(2.75,3.3,2300); p = en(e.actor('papa_v', 1960, z=1.9, scale=.92, pose=dict(base='kneel',head=-10))).pose(.7,dict(base='idle',lean=14),.4).move(.95,1.35,2130).pose(1.4,AHOR,.4); monta(e,p,n,1.35)
    e.di(.2,1.45,'MY TURN.',n).son(2.1,'golpe',1.1).tiembla(2.1,16,.4).cam0(2130,ojo(2250,1.32,720),1.32).cam(.6,2190,ojo(2250,.98,1200,200),.98,1.1)
    # 10. la tormenta
    e = v.escena('tormenta', 5.4, 'negro', entra='barrido', **K); e.pinta(monte(lambda t: .05+.03*t,lambda t: .4+.1*t),-9).pinta(nieve(1.5,1150),9)
    n = en(e.actor('hijo_a', 2235, scale=.98, z=2, pose=dict(LLEVA,lean=22,head=8))).move(-.5,3.1,2400).pose(3.15,dict(LLEVA,lean=34,head=20,hip=.55,ff=(150,0),fb=(-205,12)),.2).pose(4.1,dict(LLEVA,lean=16,head=-10),.5).move(4.5,5.4,2500)
    p = e.actor('papa_v', 2235, scale=.92, pose=dict(AHOR,lean=12,head=14,hf=(90,40))).pose(3.2,dict(AHOR,lean=22,head=22,hf=(80,60)),.3).pose(4.2,dict(AHOR,head=-4,hf=(100,20)),.4); monta(e,p,n)
    e.pinta(vaho(n),5).di(.35,1.6,'AM I HEAVY?',p).di(1.75,3.0,'NEVER.',Voz(n,250,60)).son(3.25,'golpe',1.).tiembla(3.25,30,.5).son(4.1,'pum',.8).cam0(2290,ojo(2260,.95,1220),.95).cam(.2,2370,ojo(2390,1.05,1220),1.05,2.8).cam(3.1,2440,ojo(2400,1.2,1000,200),1.2,.4).cam(4.2,2500,ojo(2480,.98,1220,200),.98,1.1); e.son(0,'lluvia:5.4',.25)
    # 11. el amanecer: aquí acaba
    e = v.escena('amanecer', 56.4-v.dur, 'negro', **K); A_ = 1.55; e.pinta(monte(lambda t: .21+.30*ramp(t,A_,A_+.9)+.30*ramp(t,A_+.6,8.6),lambda t: .75+.35*ramp(t,A_,A_+.9)+.12*ramp(t,3.,8.6)),-9).pinta(lapida(lambda t: ramp(t,5.2,6.0)),-1).pinta(nieve(lambda t: .9*(1-ramp(t,.6,2.2)),700),9)
    n = en(e.actor('hijo_a', 2500, scale=.98, z=2, pose=dict(LLEVA,lean=18,head=2))).move(-.3,1.5,XC+620).pose(1.6,dict(LLEVA,lean=2,head=-10),.5)
    p = e.actor('papa_v', 2500, scale=.92, pose=dict(AHOR,head=16,hf=(90,40))).pose(A_+.15,dict(AHOR,lean=-3,head=-12,hf=(110,-60)),.6).pose(3.95,dict(AHOR,lean=0,head=-4,hf=(130,60),hb=(-90,120)),.7).pose(5.2,dict(AHOR,lean=-8,head=-22,hf=(130,-235),hb=(-150,-190)),.6).tears(2.5); monta(e,p,n)
    e.pinta(bandera(p,si=lambda t: t > 5.15,fin=lambda t: ramp(t,5.2,5.8)),1.85)
    def motas(c, t):
        r = random.Random(3); c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(170):
            q = A_+r.random()*6; u = t-q; x0, y0, vx, vy, z = XC-500+r.random()*1900, 560+r.random()*300, 20+r.random()*70, 150+r.random()*230, 3+r.random()*6
            if u > 0: x, y = x0+vx*u, y0-vy*u; b = min(1,u*2)*max(0,1-u/6); g = cairo.RadialGradient(x,y,0,x,y,z*4.5); g.add_color_stop_rgba(0,1,.95,.75,.9*b); g.add_color_stop_rgba(.3,1,.75,.4,.45*b); g.add_color_stop_rgba(1,1,.5,.2,0); c.set_source(g); c.arc(x,y,z*4.5,0,7); c.fill()
        c.restore()
    e.pinta(motas,8).di(2.05,3.6,'CAN YOU\nSEE IT, DAD?',Voz(n,-260,90)).di(3.9,5.05,'YES.',p,size=84).son(A_,'golpe',.9).son(A_,'cristal',.9).son(5.2,'golpe',1.1).son(5.3,'cristal',1.1).tiembla(5.2,16,.4)
    e.cam0(2620,ojo(2600,1.05,1220,200),1.05).cam(.2,XC+500,ojo(XC,1.05,1220,200),1.05,1.4).cam(2.3,XC+540,ojo(XC,1.12,1220,250),1.12,1.3).cam(4.6,XC+590,ojo(XC,.86,1540,190),.86,.65).cam(5.5,XC+620,ojo(XC,.74,1540,330),.74,3.0)
    return v
