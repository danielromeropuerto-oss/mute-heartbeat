"""Decorados. Cada uno se dibuja una vez y se cachea. Suelo en y=1420. Mundo x:-540..1620, y:-100..2020"""
import cairo, random, math
from figuras import *
X0, Y0, W, H, G = -540, -100, 2160, 2120, 1420
def grad(c, a, b, y0, y1, x=X0, w=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc(a)); g.add_color_stop_rgb(1, *hexc(b)); c.rectangle(x, y0, w, y1-y0+1); c.set_source(g); c.fill()
def linea(c, *p, w=4, col=LINE, a=.55):
    c.set_line_cap(1); c.set_line_width(w); c.set_source_rgba(*col, a); c.move_to(*p[0])
    for q in p[1:]: c.line_to(*q)
    c.stroke()
def suelo(c, a, b, vig=True):
    grad(c, a, b, G-60, Y0+H); linea(c, (X0, G-60), (X0+W, G-60), w=7, a=.8)
    if vig:
        for i in range(-9, 10): linea(c, (540+i*150, G-56), (540+i*420, Y0+H), w=3, a=.35)
        for y in (G+20, G+140, G+330): linea(c, (X0, y), (X0+W, y), w=3, a=.35)
def ventana(c, x, y, w, h, noche='#101a33', tablas=False, luces=True, seed=1):
    caja(c, x-16, y-16, w+32, h+32, '#2c241d', 7); caja(c, x, y, w, h, noche, 3)
    r = random.Random(seed)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    if luces:
        cx = x
        while cx < x+w:
            bw = r.randint(40, 80); bh = r.randint(int(h*.25), int(h*.7)); c.rectangle(cx, y+h-bh, bw, bh); c.set_source_rgb(*mix(hexc(noche), (0,0,0), .45)); c.fill()
            for i in range(6):
                if r.random() < .6: c.rectangle(cx+r.randint(5, bw-14), y+h-bh+r.randint(8, bh-12), 9, 12); c.set_source_rgba(1,.8,.4,.7); c.fill()
            cx += bw+6
    c.restore(); linea(c, (x+w/2, y), (x+w/2, y+h), w=9, a=1); linea(c, (x, y+h/2), (x+w, y+h/2), w=9, a=1)
    if tablas:
        c.save(); c.translate(x+w/2, y+h/2); c.rotate(-.35); caja(c, -w*.62, -20, w*1.24, 38, '#6d4e2f', 5); c.restore()
def rotulo(c, t, x, y, size, col=(1,1,1), a=1, fam='Inter ExtraBold', ctr=True):
    c.select_font_face(fam, 0, 1); c.set_font_size(size); e = c.text_extents(t)
    c.move_to(x-(e.width/2+e.x_bearing if ctr else 0), y); c.set_source_rgba(*col, a); c.show_text(t)

def edificios(c, base, col, seed, hmin, hmax, luz=.35, wmin=110, wmax=210):
    r = random.Random(seed); x = X0
    while x < X0+W-20:
        w = min(r.randint(wmin, wmax), X0+W-x); h = r.randint(hmin, hmax); q = mix(hexc(col), (0,0,0), r.random()*.3)
        c.rectangle(x, base-h, w, h); c.set_source_rgb(*q); c.fill()
        yy = base-h+26
        while yy < base-40:
            xx = x+16
            while xx < x+w-26:
                c.rectangle(xx, yy, 18, 26); on = r.random() < luz
                c.set_source_rgba(*((1,.78,.38,.85) if on else (0,0,0,.25))); c.fill(); xx += 34
            yy += 48
        x += w

def patio(c):
    grad(c, '#1b2234', '#3b4761', Y0, G-60)
    caja(c, X0, 560, W, G-60-560, '#39435a', 8)
    for y in range(620, G-60, 56): linea(c, (X0, y), (X0+W, y), w=2, a=.25)
    for x in (-400, 40, 860, 1300): ventana(c, x, 660, 230, 260, '#5b6f96', luces=False)
    caja(c, 330, 610, 470, 92, '#20283c', 7, 12); 
    linea(c, (330+40, 656), (330+430, 656), w=18, col=(.8,.85,.95), a=.25)
    caja(c, 440, 820, 260, G-60-820, '#29324a', 8); linea(c, (570, 820), (570, G-60), w=8, a=1)
    for x in range(X0, X0+W, 34): linea(c, (x, 1130), (x, G-60), w=3, col=(.6,.68,.8), a=.13)
    suelo(c, '#3a4256', '#171b28'); 
    for y, h in ((1500, 12), (1700, 18)): c.rectangle(X0, y, W, h); c.set_source_rgba(1,1,1,.13); c.fill()

def _casa(c, a, b):
    grad(c, a, b, Y0, G-60)
    for i, x in enumerate(range(X0, X0+W, 118)): linea(c, (x, Y0), (x, G-60), w=4, a=.4); linea(c, (x+40, Y0+i*37 % 600), (x+44, 500+i*71 % 600), w=2, a=.25)
    suelo(c, '#4a3422', '#1d140d')
    for i in range(14): linea(c, (X0+i*170, G+60+(i%3)*90), (X0+i*170+120, G+60+(i%3)*90), w=3, a=.3)
def hogar(c):
    _casa(c, '#3a2917', '#6b4c2b')
    ventana(c, 60, 640, 250, 280, '#152040', tablas=True, seed=3)
    for x, y, r in ((400,700,-.06),(480,760,.08),(410,820,.03)): 
        c.save(); c.translate(x, y); c.rotate(r); caja(c, 0, 0, 56, 44, '#c9b48a', 3); c.restore()
    caja(c, -330, 700, 260, 660, '#4a3320', 8); 
    for y in (860, 1030, 1200): linea(c, (-330, y), (-70, y), w=9, a=1)
    for i in range(5): caja(c, -310+i*44, 790-(i%2)*10, 30, 66+(i%2)*10, ('#7c5a3a','#566a7d','#8a4a3a')[i%3], 4)
    caja(c, 1010, 660, 330, G-60-660, '#4b3018', 10); caja(c, 1050, 710, 250, 250, '#553820', 5); caja(c, 1050, 1010, 250, 290, '#553820', 5)
    c.arc(1290, 1020, 15, 0, 7); c.set_source_rgb(*hexc('#c9a04e')); c.fill()
    linea(c, (640, 1000), (690, 1080), (660, 1140), w=4, a=.6); linea(c, (820, 480), (780, 560), (815, 640), w=4, a=.6)
def comedor(c):
    _casa(c, '#40291a', '#7a5432')
    ventana(c, 410, 560, 270, 310, '#22355e', seed=8)
    for sx, r in ((372, 1), (650, -1)):
        c.new_path(); c.move_to(sx, 520); c.line_to(sx+70, 520); c.curve_to(sx+70, 700, sx+35+r*-20, 800, sx+20, 910); c.line_to(sx, 910); c.close_path(); c.set_source_rgb(*hexc('#8a3a30')); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(6); c.stroke()
    for x, y, w, h, col in ((110,640,130,160,'#c9b48a'),(860,620,150,120,'#b9c0c9'),(880,790,110,130,'#c9b48a')):
        caja(c, x, y, w, h, '#33241a', 6); caja(c, x+14, y+14, w-28, h-28, col, 0)
        cx = x+w/2
        for d in (-16, 16):
            c.arc(cx+d, y+h*.45, 11, 0, 7); c.set_source_rgb(.2,.16,.14); c.fill(); c.rectangle(cx+d-9, y+h*.45+12, 18, 34); c.fill()
    caja(c, -420, 820, 330, 540, '#54391f', 9); linea(c, (-255, 820), (-255, 1360), w=7, a=1)
    caja(c, 1180, 620, 300, G-60-620, '#4b3018', 10); caja(c, 1215, 670, 230, 270, '#553820', 5); caja(c, 1215, 1000, 230, 300, '#553820', 5)
def cuarto(c):
    grad(c, '#1a2344', '#3c4d7c', Y0, G-60)
    for x in range(X0, X0+W, 150): linea(c, (x, Y0), (x, G-60), w=3, a=.3)
    ventana(c, 90, 640, 260, 300, '#101a36', seed=5); suelo(c, '#2b3354', '#0f1322')
def oficina(c):
    grad(c, '#131a2c', '#2a3854', Y0, G-60)
    caja(c, 20, 420, 1040, 640, '#0e1730', 9)
    c.save(); c.rectangle(20, 420, 1040, 640); c.clip(); grad(c, '#101b3c', '#2b3f74', 420, 1060); edificios(c, 1060, '#0d1530', 4, 200, 560, .45, 80, 150); c.restore()
    for x in (366, 712): linea(c, (x, 420), (x, 1060), w=13, a=1)
    caja(c, -420, 560, 330, 800, '#222d46', 8)
    for y in (720, 880, 1040, 1200): linea(c, (-420, y), (-90, y), w=8, a=1)
    suelo(c, '#263149', '#0c101b')
def obra(c):
    grad(c, '#0b1226', '#243356', Y0, G-60)
    c.arc(850, 330, 62, 0, 7); c.set_source_rgb(.93,.94,.86); c.fill(); edificios(c, G-60, '#131b33', 9, 260, 620, .16)
    q = '#5b4632'
    for x in (-380, -40, 300, 960, 1300): caja(c, x, 560, 40, G-60-560, q, 7)
    for y in (560, 860): caja(c, X0, y, W, 34, q, 7)
    for x in (-340, 340): linea(c, (x, 1360), (x+300, 894), w=15, col=hexc('#3c2f22'), a=1)
    linea(c, (640,-100), (640, 330), w=6, a=1); caja(c, 560, 330, 160, 40, '#c99a2b', 6)
    suelo(c, '#3b3631', '#12100f', False)
    r = random.Random(2)
    for i in range(40): c.arc(X0+r.random()*W, G-20+r.random()*400, r.randint(3, 10), 0, 7); c.set_source_rgba(0,0,0,.35); c.fill()
def pila_ladrillos(c, x, y, n=5, m=4, col='#a14f35'):
    for j in range(n):
        for i in range(m): caja(c, x+i*62+(j%2)*16, y-36*(j+1), 58, 32, mix(hexc(col), (0,0,0), ((i*3+j*5)%4)*.09), 4)
def calle(c):   # periódico en W para hacer scroll
    grad(c, '#0c1430', '#2a3a66', Y0, G-60); edificios(c, G-60, '#1b2543', 21, 480, 1000, .3, 160, 270)
    for x in range(X0+90, X0+W, 540):
        caja(c, x, 700, 14, 660, '#0d1122', 4); c.new_path(); c.arc(x+7, 690, 24, 0, 7); c.set_source_rgb(1,.88,.6); c.fill()
        g = cairo.RadialGradient(x+7, 690, 8, x+7, 690, 230); g.add_color_stop_rgba(0,1,.8,.45,.5); g.add_color_stop_rgba(1,1,.8,.45,0); c.set_source(g); c.rectangle(x-230, 450, 470, 480); c.fill()
    suelo(c, '#28304a', '#0c101d', False)
    for x in range(X0, X0+W, 270): c.rectangle(x+30, 1600, 150, 14); c.set_source_rgba(1,1,1,.3); c.fill()
def estadio(c):
    grad(c, '#0c1836', '#31508c', Y0, 900)
    r = random.Random(5)
    c.rectangle(X0, 620, W, 560); c.set_source_rgb(*hexc('#1a2440')); c.fill()
    for j in range(13):
        for i in range(62):
            x = X0+i*(W/62)+(j%2)*17; y = 650+j*42; q = r.choice(['#3d4a6e','#2c3654','#4a4560','#54607e','#6a5a50'])
            c.rectangle(x-11, y+12, 26, 32); c.set_source_rgb(*mix((0,0,0), hexc(q), .8)); c.fill(); c.arc(x+2, y, 13, 0, 7); c.set_source_rgb(*mix((0,0,0), hexc('#b9bfd2'), .45+.3*r.random())); c.fill()
    for x in (-270, 270, 810, 1350):
        caja(c, x-7, 330, 14, 330, '#10182e', 4); caja(c, x-90, 230, 180, 110, '#1c2745', 6)
        for a in range(3):
            for b in range(2): c.arc(x-54+a*54, 262+b*48, 18, 0, 7); c.set_source_rgb(1,1,.94); c.fill()
        g = cairo.RadialGradient(x, 285, 10, x, 285, 330); g.add_color_stop_rgba(0,.8,.9,1,.55); g.add_color_stop_rgba(1,.6,.8,1,0); c.set_source(g); c.rectangle(x-330, -50, 660, 670); c.fill()
    caja(c, X0, 1180, W, 110, '#16305a', 7)
    for i in range(4): corazon(c, X0+270+i*540, 1236, 20, (.9,.25,.22))
    grad(c, '#2f6b45', '#255638', 1290, G-60); grad(c, '#a8452f', '#4b1c14', G-60, Y0+H)
    for y, w in ((G-60, 7), (G+36, 7), (G+170, 9), (G+350, 11)): c.rectangle(X0, y, W, w); c.set_source_rgba(1,1,1,.75); c.fill()
def escaparate(c):
    grad(c, '#0c1226', '#1c2744', Y0, G-60)
    for y in range(Y0, G-60, 46):
        for i, x in enumerate(range(X0-(y//46%2)*46, X0+W, 92)): c.rectangle(x+3, y+3, 86, 40); c.set_source_rgba(.55,.42,.42,.10+.05*((x*7+y)%3)); c.fill()
    caja(c, 400, 560, 660, 760, '#3a2415', 12); caja(c, 440, 600, 580, 680, '#7a4d22', 6)
    g = cairo.RadialGradient(730, 760, 20, 730, 860, 480); g.add_color_stop_rgb(0, .80,.58,.30); g.add_color_stop_rgb(1, .38,.21,.09); c.rectangle(440, 600, 580, 680); c.set_source(g); c.fill()
    for y in (790,): caja(c, 440, y, 580, 14, '#4b2c14', 4)
    for i, q in enumerate(('#54617c','#3f6a52','#8a7a55')): zapatilla(c, 540+i*180, 772, .8, 1, q)
    caja(c, 610, 1070, 250, 210, '#a8906a', 7); caja(c, 370, 480, 720, 84, '#8f241f', 8); (zapatilla(c, 724, 536, .62, 1, '#f2e6cf') if os.environ.get('SIN_TEXTO') == '1' else rotulo(c, ROTULO, 730, 540, 50, (1,.93,.8)))
    for i in range(12): c.new_path(); x = 400+i*55; c.move_to(x, 564); c.line_to(x+55, 564); c.line_to(x+50, 626); c.line_to(x+5, 626); c.close_path(); c.set_source_rgb(*((.88,.85,.78) if i % 2 else (.72,.17,.15))); c.fill()
    suelo(c, '#232b45', '#0a0d18')
import os
ROTULO = 'ZAPATERÍA' if os.environ.get('IDIOMA','en') == 'es' else 'SHOE STORE'
def ladrillo(c, y1, col, a=.12):
    for j, y in enumerate(range(Y0, y1, 50)):
        for i, x in enumerate(range(X0-(j%2)*52, X0+W, 104)): c.rectangle(x+3, y+3, 98, 44); c.set_source_rgba(*hexc(col), a+.10*(((x*7+y*13)//50)%4)/3); c.fill()
def gimnasio(c):
    grad(c, '#241812', '#4a3020', Y0, G-60); ladrillo(c, 1130, '#a0623c')
    ventana(c, -60, 560, 250, 250, '#16223f', seed=4)
    caja(c, 560, 620, 190, 260, '#d9c7a0', 7)                       # cartel: dos púgiles
    for f, x in ((1, 615), (-1, 695)):
        c.set_source_rgb(*hexc('#8f2a22')); c.arc(x, 700, 17, 0, 7); c.fill(); c.set_line_width(14); c.set_line_cap(1); c.move_to(x, 722); c.line_to(x-6*f, 780); c.line_to(x-20*f, 830); c.move_to(x-6*f, 780); c.line_to(x+16*f, 830); c.move_to(x, 735); c.line_to(x+24*f, 728); c.stroke()
    for i, (x, y) in enumerate(((790,640),(870,640),(790,740),(870,740))): caja(c, x, y, 56, 76, '#c9b48a', 5); c.arc(x+28, y+30, 11, 0, 7); c.set_source_rgb(.25,.2,.17); c.fill(); c.rectangle(x+17, y+42, 22, 26); c.fill()
    caja(c, X0, 1130, W, G-60-1130, '#3a2418', 8)
    for x in range(X0+30, X0+W, 190): caja(c, x, 1165, 150, 160, '#452c1d', 4)
    caja(c, 1040, 1010, 330, 20, '#6b4a2e', 6)
    for i in range(4): c.arc(1090+i*72, 982, 27, 0, 7); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*hexc(('#8f2a22','#39404f')[i%2])); c.fill()
    suelo(c, '#33231a', '#130c08'); 
    c.save(); c.translate(540, 1530); c.scale(1, .2); c.arc(0, 0, 760, 0, 7); c.restore(); c.set_source_rgba(.55,.14,.1,.22); c.fill()
def ring(c):
    grad(c, '#05070f', '#141c36', Y0, G-60); r = random.Random(8)
    for j in range(17):                                             # grada en perspectiva
        y = 520+j*42+j*j*.5; s = 9+j*.75
        for i in range(int(W/(s*3))+2):
            x = X0+i*s*3+(j%2)*s*1.5+r.random()*5; q = .16+.018*j+r.random()*.10; c.set_source_rgb(q*.8, q*.92, q*1.35); c.arc(x, y, s, 0, 7); c.fill(); c.rectangle(x-s*1.1, y+s*.9, s*2.2, s*2); c.set_source_rgb(q*.5, q*.6, q*.95); c.fill()
    for x in range(X0, X0+W, 300):
        caja(c, x+40, 330, 200, 26, '#1b2440', 5)
        for i in range(4): c.arc(x+68+i*48, 358, 14, 0, 7); c.set_source_rgb(1,1,.96); c.fill()
        g = cairo.RadialGradient(x+140, 360, 10, x+140, 360, 270); g.add_color_stop_rgba(0,.7,.82,1,.42); g.add_color_stop_rgba(1,.6,.75,1,0); c.set_source(g); c.rectangle(x-130, 90, 540, 540); c.fill()
    grad(c, '#2f4478', '#141d3a', G-90, Y0+H); linea(c, (X0, G-90), (X0+W, G-90), w=9, a=1)
    c.save(); c.translate(540, 1500); c.scale(1, .22); c.arc(0, 0, 640, 0, 7); c.restore(); c.set_source_rgba(.7,.8,1,.10); c.fill()
    for y, q in ((1020,'#d9dde8'),(1130,'#d9dde8'),(1240,'#c0332d')):
        c.set_line_width(20); c.set_source_rgb(*LINE); c.move_to(X0, y); c.line_to(X0+W, y); c.stroke(); c.set_line_width(10); c.set_source_rgb(*mix((0,0,0), hexc(q), .75)); c.move_to(X0, y); c.line_to(X0+W, y); c.stroke()
    for x, q in ((-60,'#b52a26'),(1140,'#2b8fa8')): caja(c, x-28, 960, 56, 400, q, 8, 14)
def peldano(x): return 1500-math.floor((x+540)/92)*52 if x > -540 else 1500
def rampa(x): return 1500-(x+540)/92*52+20
def escalera(c):
    grad(c, '#0a1024', '#2b3c68', Y0, Y0+H); edificios(c, 1420, '#18213f', 31, 520, 1050, .24, 130, 230)
    for i in range(24):
        x = X0+i*92; y = 1500-i*52; g = .34-.004*i; c.rectangle(x, y, 94, 2100); c.set_source_rgb(g*.62, g*.74, g*1.12); c.fill(); c.rectangle(x, y, 94, 13); c.set_source_rgb(g*1.25, g*1.45, g*2.); c.fill(); linea(c, (x, y), (x, y+52), w=6, a=.9); linea(c, (x, y), (x+94, y), w=5, a=.9)
    for i in range(0, 24, 3): x = X0+i*92+40; y = 1500-i*52; linea(c, (x, y), (x, y-330), w=13, a=1)
    linea(c, (X0, 1190), (X0+W, 1190-W/92*52), w=20, a=1); linea(c, (X0, 1187), (X0+W, 1187-W/92*52), w=8, col=(.5,.6,.8), a=.9)
    c.arc(800, 250, 58, 0, 7); c.set_source_rgb(.93,.94,.88); c.fill()
def negro(c): c.set_source_rgb(.012,.012,.02); c.paint()
SETS = {k: v for k, v in globals().items() if callable(v) and k in ('patio','hogar','comedor','cuarto','oficina','obra','calle','estadio','negro','escaparate','gimnasio','ring','escalera')}
