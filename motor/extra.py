"""Decorados y objetos de las historias 'La fila' y 'Lo que cargaba'."""
import escenarios as E, cairo, math, random
from escenarios import *
from figuras import *
def ladera(x): return 1560-(x+540)*.30
def _cuesta(c, a, b, tierra, hierba, astro, lomas, noche=False):
    grad(c, a, b, Y0, 1500)
    ax, ay, ar, ac = astro; g = cairo.RadialGradient(ax, ay, ar*.6, ax, ay, ar*6); g.add_color_stop_rgba(0,*ac,.32); g.add_color_stop_rgba(1,*ac,0); c.set_source(g); c.rectangle(X0,Y0,W,H); c.fill()
    c.arc(ax, ay, ar, 0, 7); c.set_source_rgb(*mix(ac,(1,1,1),.45)); c.fill(); r = random.Random(4)
    if noche:
        for i in range(90): c.arc(X0+r.random()*W, Y0+r.random()*900, 1+r.random()*2.6, 0, 7); c.set_source_rgba(1,1,1,.2+.5*r.random()); c.fill()
    else:
        for i in range(7):
            x, y = X0+r.random()*W, 150+r.random()*420
            for j in range(5): c.save(); c.translate(x+j*46, y+(j%2)*8); c.scale(1,.3); c.arc(0,0,64-abs(j-2)*12,0,7); c.restore(); c.set_source_rgba(1,.93,.85,.13); c.fill()
    for j, q in enumerate(lomas):
        c.move_to(X0, Y0+H)
        for x in range(X0, X0+W+40, 40): c.line_to(x, 1120+j*120-(x+540)*(.10+.07*j)+70*math.sin(x*.0042+j*2.1)+26*math.sin(x*.011+j))
        c.line_to(X0+W, Y0+H); c.close_path(); c.set_source_rgb(*hexc(q)); c.fill()
    c.move_to(X0, ladera(X0)); c.line_to(X0+W, ladera(X0+W)); c.line_to(X0+W, Y0+H); c.line_to(X0, Y0+H); c.close_path()
    g = cairo.LinearGradient(0, 1000, 0, 2000); g.add_color_stop_rgb(0,*hexc(tierra)); g.add_color_stop_rgb(1,*mix(hexc(tierra),(0,0,0),.75)); c.set_source(g); c.fill()
    linea(c, (X0, ladera(X0)+4), (X0+W, ladera(X0+W)+4), w=26, a=1); linea(c, (X0, ladera(X0)+4), (X0+W, ladera(X0+W)+4), w=14, col=hexc(hierba), a=1)
    for i in range(150):
        x = X0+r.random()*W; y = ladera(x); h = 12+r.random()*22; linea(c, (x, y+2), (x+(r.random()-.5)*16, y-h), w=5, col=mix(hexc(hierba),(0,0,0),r.random()*.4), a=1)
    for i in range(60):
        x = X0+r.random()*W; y = ladera(x)+50+r.random()*600; c.save(); c.translate(x,y); c.rotate(-.29); c.scale(1,.5); c.arc(0,0,8+r.random()*22,0,7); c.restore(); c.set_source_rgba(0,0,0,.2); c.fill()
def cuesta(c): _cuesta(c, '#2b2a52', '#f0935a', '#6b4a35', '#8a7a3e', (760,560,74,(1,.72,.42)), ('#8d5a62','#6a4456','#4a3346'))
def cuesta_noche(c): _cuesta(c, '#080d20', '#2c3d68', '#2f3550', '#3f5668', (850,330,58,(.75,.85,1)), ('#1f2b4c','#18223d','#121a30'), True)
def cuesta_alba(c): _cuesta(c, '#4487c0', '#eebf83', '#8a6540', '#7fae4e', (800,520,84,(1,.9,.6)), ('#a9c4a4','#8db183','#6f9a68'))
def cima(c):
    grad(c, '#4487c0', '#ecc08a', Y0, G-60); g = cairo.RadialGradient(300,620,50,300,620,620); g.add_color_stop_rgba(0,1,.85,.5,.35); g.add_color_stop_rgba(1,1,.85,.5,0); c.set_source(g); c.rectangle(X0,Y0,W,H); c.fill(); c.arc(300,620,86,0,7); c.set_source_rgb(1,.96,.82); c.fill()
    for j, q in enumerate(('#b2cbb0','#93b68c','#7aa36f')):
        c.move_to(X0, Y0+H)
        for x in range(X0, X0+W+40, 40): c.line_to(x, 1130+j*85+60*math.sin(x*.004+j*2)+20*math.sin(x*.012+j))
        c.line_to(X0+W, Y0+H); c.close_path(); c.set_source_rgb(*hexc(q)); c.fill()
    caja(c, 760, 880, 520, G-60-880, '#e9dcc0', 10)
    c.new_path(); c.move_to(700,890); c.line_to(1020,640); c.line_to(1340,890); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(20); c.set_line_join(1); c.stroke_preserve(); c.set_source_rgb(*hexc('#c0473a')); c.fill()
    caja(c, 830, 960, 150, 150, '#ffe6a0', 9); linea(c,(905,960),(905,1110),w=8,a=1); linea(c,(830,1035),(980,1035),w=8,a=1); caja(c, 1060, 1010, 140, 350, '#7a4d2c', 9)
    suelo(c, '#83a852', '#3f5a2c', False); r = random.Random(3)
    for i in range(240):
        x, y = X0+r.random()*W, G-50+r.random()*440; linea(c, (x,y), (x+(r.random()-.5)*14, y-14-r.random()*20), w=5, col=hexc(r.choice(('#6d9443','#94bb5f'))), a=1)
        if i % 6 == 0: c.arc(x, y-24, 8, 0, 7); c.set_source_rgb(*hexc(r.choice(('#ffffff','#e0322d','#ffd166')))); c.fill()
def avenida(c):
    grad(c, '#20242e', '#5a6272', Y0, G-60)
    for j, (h, q, w) in enumerate(((980,'#3c4351',216),(760,'#2d333f',216))):          # bloques idénticos
        for i in range(int(W/w)+1):
            x = X0+i*w+j*108-108; c.rectangle(x+7, G-60-h, w-14, h); c.set_source_rgb(*hexc(q)); c.fill(); linea(c,(x+7,G-60-h),(x+w-7,G-60-h),w=7,col=(.6,.65,.75),a=.3)
            if j:
                for yy in range(G-60-h+50, G-190, 92):
                    for xx in range(3): c.rectangle(x+32+xx*56, yy, 34, 50); c.set_source_rgb(*hexc('#525b6c' if (i*7+xx+yy//92)%5 else '#7d8798')); c.fill()
    for x in (-250, 830): caja(c, x-9, 560, 18, G-60-560, '#1b1f28', 6); altavoz(c, x, 560)
    suelo(c, '#474d59', '#14161c')
    for x in range(X0, X0+W, 270):                                                      # flechas: una sola dirección
        c.save(); c.translate(x+120, 1610); c.move_to(-90,-10); c.line_to(20,-10); c.line_to(6,-32); c.line_to(90,0); c.line_to(-14,32); c.line_to(6,10); c.line_to(-100,10); c.close_path(); c.set_source_rgba(1,1,1,.20); c.fill(); c.restore()
    for y in (1500, 1716): c.rectangle(X0, y, W, 10); c.set_source_rgba(1,1,1,.18); c.fill()
def altavoz(c, x, y):
    for s in (1,-1): c.new_path(); c.move_to(x+s*14,y-16); c.line_to(x+s*74,y-48); c.line_to(x+s*74,y+48); c.line_to(x+s*14,y+16); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hexc('#7d8798')); c.fill()
for f in (cuesta, cuesta_noche, cuesta_alba, cima, avenida): E.SETS[f.__name__] = f

def globo(c, a, t, k=1.):
    J = a.joints(t); x, y = J['hf']; X, Y = x-26*k+18*math.sin(t*1.7)*k-J['f']*10, y-330*k+10*math.sin(t*2.3)
    c.set_source_rgb(.95,.93,.88); c.set_line_width(4); c.move_to(x,y); c.curve_to(x+14,y-90*k,X-20*k,Y+170*k,X,Y+88*k); c.stroke()
    c.save(); c.translate(X,Y); c.rotate(.08*math.sin(t*1.7)); c.scale(k,k); c.save(); c.scale(70,84); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*LINE); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*hexc('#e0322d')); c.fill()
    c.move_to(0,80); c.line_to(-14,102); c.line_to(14,102); c.close_path(); c.set_source_rgb(*hexc('#b3241f')); c.fill(); c.save(); c.translate(-24,-32); c.rotate(.5); c.scale(13,24); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(1,1,1,.5); c.fill(); c.restore()
CARGAS = ('RENT','FOOD','BILLS','SCHOOL','DEBT','COLLEGE'); TONOS = ('#a5713f','#8c5a34','#b58350','#96633a','#7d4f2f','#a87646')
def bulto(c, x, y, i, r=0., k=1., a=1.):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k)
    if a < 1: c.push_group()
    w = 250-(i%2)*26; caja(c,-w/2,-100,w,96,TONOS[i],8,6); c.rectangle(-w/2,-100,w,13); c.set_source_rgba(1,1,1,.13); c.fill()
    if os.environ.get('SIN_TEXTO') != '1': E.rotulo(c, CARGAS[i], 0, -34, 46, (1,.94,.8))
    else: c.rectangle(-17,-100,34,96); c.set_source_rgba(1,.9,.7,.25); c.fill()
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def lomo(a, t):
    J = a.joints(t); k = J['k']; return J['neck'][0]-J['f']*66*k, J['neck'][1]+4*k, J['tilt']*.30*J['f'], k
def carga(a, n, k1=1.):
    """cajas sobre la espalda de a; n = número o f(t)"""
    def f(c, t):
        x, y, r, k = lomo(a, t); q = n(t) if callable(n) else n
        for i in range(int(q)): bulto(c, x+math.sin(r)*i*98*k*k1+((i*37)%5-2)*6*k, y-math.cos(r)*i*98*k*k1, i, r+.02*math.sin(t*3+i)*(1+i*.4), k*k1)
    return f
