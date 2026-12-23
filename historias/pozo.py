from motor import *
from motor import T
X, PW, PH = 40, 1000, 405; YS = [300, 725, 1150]; SUP, AGUA = 178, 362
def video():
    v = Video('03_pozo', dict(
        titulo=T('Prisa vs Duda vs Constancia: ¿quién encuentra el agua?', 'Rush vs Doubt vs Consistency: who finds water?'),
        descripcion=T('Estaba a un golpe. ¿Cuál eres tú?\n\n#shorts #motivacion #disciplina #animacion #constancia', 'One hit away. Which one are you?\n\n#shorts #motivation #discipline #animation #stickman'),
        etiquetas=['disciplina','constancia','motivacion','stickman','animacion','mentalidad'], comentario=T('¿PRISA, DUDA o CONSTANCIA? Sé sincero 👇', 'RUSH, DOUBT or CONSISTENCY? Be honest 👇')),
        dict(seed=23, tono=41, bpm=78, plan=[(0,'base'),(12.31,'tension'),(17.6,'triste'),(23.6,'silencio'),(25.0,'drop'),(32.5,'final')], mudo=[(23.9,25.0)]))
    e = v.escena('paneles', 35.2, 'negro', foco=False); e.marca = 1600
    A = [Actor('blanco', 0, scale=.168) for _ in range(3)]
    def cava(a, t0, t1, per, up='digup', dn='digdown', g=.5, son='pala'):
        t = t0
        while t < t1-.3: a.pose(t, up, per*.4).pose(t+per*.52, dn, per*.16); e.son(t+per*.64, son, g); hits[A.index(a)].append(t+per*.64); t += per
    hits = [[],[],[]]
    P, D, C = A
    # PRISA: tres hoyos a medias
    P.x0 = 260; cava(P,.3,4.6,.55,g=.3); P.pose(4.6,dict(base='open'),.2).move(5.6,6.9,480); cava(P,7.,11.,.5,g=.28); P.pose(11.,'open',.2).move(11.7,12.8,700); cava(P,12.9,15.2,.45,g=.28); P.pose(15.2,'cover',.2).pose(16.8,'sad',.5).move(17.2,20.5,1080)
    # DUDA: a un palmo
    D.x0 = 430; cava(D,.4,11.9,.72,g=.4); D.pose(12.2,'lookat',.4).pose(13.4,dict(base='sad',head=34),.5).move(16.6,19.8,-60)
    # CONSTANCIA
    C.x0 = 500; cava(C,.5,9.4,.86,g=.45); C.pose(9.5,'lookat',.3).pose(10.9,'sad',.4); cava(C,20.0,23.4,.46,'clawup','clawdown',.55,'pum'); C.pose(23.5,'clawup',.3).pose(24.9,'clawdown',.12)
    C.pose(12.4,'clawup',.3); cava(C,12.6,19.7,.8,'clawup','clawdown',.25,'pum'); C.poses.sort(key=lambda q: q[0]); C.pose(25.1,'cheer',.3)
    e.son(9.4,'crujido',1.2).son(9.4,'golpe',.8).son(25.0,'golpe',1.2).son(25.05,'agua',1.).son(23.5,'latido',1.1).son(24.2,'latido',1.3).son(12.2,'latido',.8).son(16.0,'latido',.8)
    def esc(i, t0, t1, d0, d1):
        def f(t):
            hs = [h for h in hits[i] if t0 <= h <= t1]; n = sum(h <= t for h in hs); 
            if not hs: return d0
            u = [h for h in hs if h <= t]; k = (n-1+ease((t-u[-1])/.12)) if u else 0; return d0+(d1-d0)*k/len(hs)
        return f
    hp = [(260,esc(0,0,4.7,0,46)),(480,esc(0,7,11.2,0,62)),(700,esc(0,12.9,15.3,0,34))]
    dd = esc(1,0,12,0,AGUA-SUP-17); c1 = esc(2,0,9.6,0,92); c2 = esc(2,12.5,24,0,AGUA-SUP-92-9)
    prof = lambda t: c1(t)+c2(t)+(9 if t >= 25 else 0)
    def salida(t, x, h):   # altura del muñeco según el hoyo en el que esté
        return h
    def panel(c, i, t, bri):
        c.save(); c.rectangle(0,0,PW,PH); c.clip(); q = 25.
        flor = ramp(t,25.4,28.) if i == 2 else 0
        g = cairo.LinearGradient(0,0,0,SUP); ca, cb = mix(hexc('#0b0f1c'),hexc('#1b3a63'),flor), mix(hexc('#1d1c2a'),hexc('#e08a4a'),flor*.75); g.add_color_stop_rgb(0,*ca); g.add_color_stop_rgb(1,*cb); c.rectangle(0,0,PW,SUP); c.set_source(g); c.fill()
        if flor:
            c.arc(800,SUP+40-flor*85,58,0,7); c.set_source_rgba(1,.85,.5,flor); c.fill(); c.rectangle(0,SUP,PW,PH); c.set_source_rgb(0,0,0); c.fill()
        g = cairo.LinearGradient(0,SUP,0,PH); g.add_color_stop_rgb(0,*hexc('#6a4526')); g.add_color_stop_rgb(.55,*hexc('#3f2917')); g.add_color_stop_rgb(1,*hexc('#20150d')); c.rectangle(0,SUP,PW,PH-SUP); c.set_source(g); c.fill()
        r = random.Random(i+4)
        for k in range(46):
            x, y, w = r.random()*PW, SUP+22+r.random()*140, 5+r.random()*15; c.save(); c.translate(x,y); c.scale(1,.65); c.arc(0,0,w,0,7); c.restore(); c.set_source_rgba(*((0,0,0,.25) if k%2 else (1,.85,.6,.09))); c.fill()
        pul = .75+.25*math.sin(t*2.4+i)
        g = cairo.LinearGradient(0,AGUA-70,0,AGUA); g.add_color_stop_rgba(0,.2,.6,1,0); g.add_color_stop_rgba(1,.25,.7,1,.42*pul); c.rectangle(0,AGUA-70,PW,70); c.set_source(g); c.fill()
        def ola(y0, x0, x1):
            c.new_path(); c.move_to(x0,PH+4); x = x0
            while x <= x1: c.line_to(x,y0+math.sin(x*.045+t*3)*3); x += 10
            c.line_to(x1,PH+4); c.close_path(); c.set_source_rgb(.16,.52,.95); c.fill_preserve(); c.set_source_rgba(.65,.9,1,.9); c.set_line_width(3); c.stroke()
        ola(AGUA+3,-10,PW+10)
        def hoyo(x, d, w=62):
            if d < 1: return
            c.new_path(); c.move_to(x-w,SUP-4); c.line_to(x+w,SUP-4); c.line_to(x+w-7,SUP+d-9); c.curve_to(x+w-8,SUP+d+1,x-w+8,SUP+d+1,x-w+7,SUP+d-9); c.close_path(); c.set_source_rgb(*hexc('#0c0a0d')); c.fill()
            c.move_to(x-w,SUP); c.line_to(x-w+7,SUP+d-9); c.curve_to(x-w+8,SUP+d+1,x+w-8,SUP+d+1,x+w-7,SUP+d-9); c.line_to(x+w,SUP); c.set_source_rgb(*hexc('#a8713d')); c.set_line_width(4); c.stroke()
            for s in (-1,1): c.new_path(); c.move_to(x+s*(w+4),SUP); c.curve_to(x+s*(w+20),SUP-d*.24-4,x+s*(w+50),SUP-d*.24-4,x+s*(w+82),SUP); c.close_path(); c.set_source_rgb(*hexc('#7a5230')); c.fill()
        c.rectangle(0,SUP-3,PW,4); c.set_source_rgba(1,.75,.45,.5); c.fill()
        a = A[i]
        if i == 0:
            for x, f in hp: hoyo(x, f(t))
            ax = a.state(t)[1]; a.y = SUP+max([f(t)*clamp((62-abs(ax-x))/16) for x, f in hp])
        elif i == 1:
            hoyo(430, dd(t)); a.y = SUP+dd(t)*(1-ramp(t,15.2,16.5))
        else:
            hoyo(500, prof(t)); a.y = SUP+prof(t)-(prof(t)*ramp(t,25.05,25.5))
            if t >= 25:   # surtidor
                q = t-25; niv = AGUA+3-(AGUA-SUP+4)*ramp(q,0,.7); c.save(); c.rectangle(440,SUP,120,PH); c.clip(); ola(niv,440,560); c.restore()
                r = random.Random(1); fz = min(1,q*2.5)*(1-.5*ramp(q,3,6))
                for k in range(150):
                    u = (q*1.1+r.random())%1.; vx = (r.random()-.5)*430; x = 500+vx*u; y = SUP-(560*u-620*u*u)*fz*(.55+.45*r.random())
                    if y < SUP: c.arc(x,y,7*(1-u*.6),0,7); c.set_source_rgba(.5,.82,1,.85); c.fill()
                ola(SUP-3-6*ramp(q,.8,2.5), 500-460*ramp(q,.8,4), 500+460*ramp(q,.8,4)) if q > .8 and False else None
                r = random.Random(9)
                for k in range(70):   # florece
                    x = r.random()*PW
                    if 425 < x < 575: continue
                    cr = ease((q-.7-abs(x-500)/330)/.9); hh = (14+r.random()*34)*cr
                    if cr <= 0: continue
                    c.set_line_cap(1); c.move_to(x,SUP); c.curve_to(x,SUP-hh*.5,x+5,SUP-hh*.8,x+math.sin(t*2+k)*4,SUP-hh); c.set_source_rgb(.32,.72,.38); c.set_line_width(5); c.stroke()
                    if k%3 == 0: c.arc(x+math.sin(t*2+k)*4,SUP-hh,8*cr,0,7); c.set_source_rgb(*hexc(('#ffd166','#ff6b6b','#ffffff')[k%9//3])); c.fill()
        # pala
        J = a.joints(t); c.set_line_width(2)
        cav = any(-.5 < h-t < .55 for h in hits[i])
        if i == 0 and (cav or t < 15.2): pala(c, J['hb'], J['hf'] if cav else (J['hb'][0]+20,J['hb'][1]+60), s=.24)
        if i == 1:
            if t < 12.1: pala(c, J['hb'], J['hf'], s=.24)
            else: k = clamp((t-12.1)/.3); yy = SUP+dd(t); pala(c,(400,yy-12*k-30*(1-k)),(470,yy-8-14*(1-k)),s=.24)
        if i == 2:
            if t < 9.4: pala(c, J['hb'], J['hf'], s=.24)
            elif t < 25.2: yy = SUP+prof(t); pala(c,(J['hb'][0],J['hb'][1]),(J['hb'][0]+18,J['hb'][1]+30),True,.24) if t < 11.3 else pala(c,(585,SUP-14),(625,SUP-6),True,.24)
        if i == 1 and t > 13.2: a.look = 'apagado'; a.looks = [(-9,'apagado')]
        else: a.looks = [(-9,'blanco')]
        if i == 0 and t > 15.2: a.looks = [(-9,'apagado')]
        a.draw(c, t)
        # tierra que salta
        for h in hits[i]:
            u = t-h
            if 0 <= u < .55:
                r = random.Random(int(h*100))
                for k in range(9): c.arc(J['x']+24+(r.random()-.5)*190*u*2, a.y-6-(190+150*r.random())*u+620*u*u, 4.5*r.random()+2,0,7); c.set_source_rgb(*hexc('#c08a50')); c.fill()
        if i == 1 and 15.6 < t < 25:   # lo que faltaba
            k = .5+.5*math.sin(t*7); yy = SUP+dd(t); c.set_source_rgba(1,.25,.2,.55+.45*k); c.set_line_width(4); c.move_to(505,yy); c.line_to(530,yy); c.move_to(505,AGUA); c.line_to(530,AGUA); c.move_to(518,yy); c.line_to(518,AGUA); c.stroke()
        c.arc(26,30,7,0,7); col = ((1,.62,.2),(.62,.66,.75),(.35,.75,1))[i]; c.set_source_rgb(*col); c.fill(); MUDO or E.rotulo(c,(T('PRISA','RUSH'),T('DUDA','DOUBT'),T('CONSTANCIA','CONSISTENCY'))[i],44,40,28,(1,1,1),1,ctr=False)
        for t0, t1, j, tx, red in (() if MUDO else TX):
            if j == i and t0 <= t <= t1:
                al = min(ramp(t,t0,t0+.15),ramp(-t,-t1,-t1+.25)); E.rotulo(c,tx,(660 if t < 7 else 230 if t < 13 else 300) if i == 0 else (560 if i == 1 and t > 16 else 730), 98,34,(1,.3,.27) if red else (1,1,1),al)
        if bri < 1: c.rectangle(0,0,PW,PH); c.set_source_rgba(0,0,0,1-bri); c.fill()
        c.restore(); c.rectangle(0,0,PW,PH); c.set_source_rgba(*mix((.28,.3,.4),col,.35 if bri >= 1 else 0),.9); c.set_line_width(3); c.stroke()
    TX = [(4.5,6.4,0,T('AQUÍ NO HAY NADA.','NOTHING HERE.'),0),(11.,12.8,0,T('TAMPOCO.','NOT HERE EITHER.'),0),(15.2,17.4,0,T('ESTO NO FUNCIONA.',"THIS DOESN'T WORK."),1),
          (2.5,4.4,1,T('YA CASI...','ALMOST...'),0),(12.4,15.3,1,T('¿Y SI NO HAY NADA?',"WHAT IF THERE'S NOTHING?"),1),(16.8,20.,1,T('FALTABA UN GOLPE.','ONE HIT AWAY.'),1),
          (1.4,3.4,2,T('UN POCO CADA DÍA.','A LITTLE EVERY DAY.'),0),(9.5,11.2,2,'...',0),(11.5,13.4,2,T('SIN PALA, ENTONCES.','NO SHOVEL, THEN.'),0),(19.8,22.,2,T('UNO MÁS.','ONE MORE.'),1),(22.2,24.2,2,T('OTRO MÁS.','AND ONE MORE.'),1)]
    for t0, *_ in (() if MUDO else TX): e.son(t0,'pop',.4)
    def todo(c, t):
        for i in range(3):
            b = 1.
            if i != 1: b = 1-.7*(ramp(t,14.6,15.3)-ramp(t,20.,20.6))
            if i != 2: b *= 1-.65*ramp(t,22.8,23.8)
            c.save(); c.translate(X,YS[i]); panel(c,i,t,b); c.restore()
    e.pinta(todo)
    e.cam(14.4,540,YS[1]+205,1.0,.01) if 0 else None
    e.cam(14.6,540,960,1.06,.8).cam(15.8,520,1010,1.55,1.6).cam(19.6,540,930,1.,.9).cam(22.6,540,1330,1.5,1.6).cam(25.0,540,1300,1.25,.3).cam(27.6,540,1200,1.02,1.8).cam(31.4,540,960,1.,1.4).tiembla(25.,34,.7).tiembla(9.4,14)
    for h in hits[2]: e.tiembla(h, 3 if h < 20 else 8, .15)
    e.letrero(-1,14.4,T('¿QUIÉN ENCUENTRA EL AGUA?','WHO FINDS THE WATER?'),y=235,size=60,col=(1,.88,.62))
    e.letrero(19.9,22.4,T('¿QUIÉN ENCUENTRA EL AGUA?','WHO FINDS THE WATER?'),y=235,size=60,col=(1,.88,.62))
    e.letrero(27.4,31.4,T('EL AGUA SIEMPRE\nESTUVO AHÍ.','THE WATER WAS\nALWAYS THERE.'),y=420,size=78)
    e.letrero(31.9,35.6,T('¿CUÁL ERES TÚ?','WHICH ONE ARE YOU?'),y=235,size=84,col=(1,.42,.36))
    return v
