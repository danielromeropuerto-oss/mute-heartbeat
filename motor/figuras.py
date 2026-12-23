"""Muñecos: esqueleto con cinemática inversa, poses, apariencia y objetos."""
import cairo, math
from math import sin, cos, pi, hypot, atan2, acos, radians

LINE = (0.035, 0.04, 0.06)
def mix(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))
def clamp(v, a=0., b=1.): return max(a, min(b, v))
def ease(k): k = clamp(k); return k * k * (3 - 2 * k)
def ease_out_back(k):
    k = clamp(k); return 1 + 2.4 * (k - 1) ** 3 + 1.4 * (k - 1) ** 2
def ramp(t, a, b): return ease((t - a) / max(1e-6, b - a))
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

# hf/hb: mano delantera/trasera desde el hombro (x adelante, y abajo).
# ff/fb: pie delantero/trasero desde debajo de la cadera (x adelante, y arriba).
POSES = {
 'idle':  dict(lean=2, head=3, hip=1, hf=(22,284), hb=(-18,282), ff=(38,0), fb=(-34,0)),
 'sad':   dict(lean=10, head=30, hip=.99, hf=(34,282), hb=(10,284), ff=(30,0), fb=(-26,0)),
 'point': dict(lean=5, head=-4, hip=1, hf=(284,-18), hb=(-10,270), ff=(60,0), fb=(-46,0)),
 'laugh': dict(lean=-13, head=-20, hip=.98, hf=(70,170), hb=(110,120), ff=(52,0), fb=(-40,0)),
 'cover': dict(lean=16, head=30, hip=.98, hf=(108,-58), hb=(92,-50), ff=(30,0), fb=(-28,0)),
 'hold':  dict(lean=3, head=14, hip=1, hf=(178,128), hb=(160,128), ff=(38,0), fb=(-34,0)),
 'reach': dict(lean=15, head=14, hip=.98, hf=(228,130), hb=(190,140), ff=(60,0), fb=(-40,0)),
 'open':  dict(lean=-4, head=-8, hip=1, hf=(200,140), hb=(-150,190), ff=(44,0), fb=(-40,0)),
 'yell':  dict(lean=18, head=2, hip=.98, hf=(215,20), hb=(-90,190), ff=(80,0), fb=(-60,0)),
 'cheer': dict(lean=-6, head=-22, hip=1, hf=(95,-268), hb=(-70,-272), ff=(50,0), fb=(-46,0)),
 'fist':  dict(lean=0, head=-10, hip=1, hf=(80,-230), hb=(-30,270), ff=(50,0), fb=(-46,0)),
 'proud': dict(lean=-5, head=-10, hip=1, hf=(30,284), hb=(-24,282), ff=(46,0), fb=(-42,0)),
 'sit':   dict(lean=5, head=8, hip=.53, hf=(172,106), hb=(150,108), ff=(222,0), fb=(190,0)),
 'sitsad':dict(lean=14, head=34, hip=.53, hf=(150,104), hb=(128,106), ff=(222,0), fb=(190,0)),
 'sitcry':dict(lean=30, head=32, hip=.53, hf=(118,-48), hb=(98,-40), ff=(222,0), fb=(190,0)),
 'siteat':dict(lean=8, head=10, hip=.53, hf=(112,-22), hb=(172,104), ff=(222,0), fb=(190,0)),
 'sitcall':dict(lean=2, head=6, hip=.53, hf=(66,-80), hb=(178,112), ff=(222,0), fb=(190,0)),
 'sitlook':dict(lean=6, head=22, hip=.53, hf=(150,90), hb=(172,98), ff=(222,0), fb=(190,0)),
 'call':  dict(lean=2, head=4, hip=1, hf=(66,-80), hb=(-18,282), ff=(38,0), fb=(-34,0)),
 'lookat':dict(lean=4, head=24, hip=1, hf=(140,90), hb=(-10,282), ff=(38,0), fb=(-34,0)),
 'kneel': dict(lean=14, head=26, hip=.5, hf=(170,190), hb=(150,196), ff=(170,0), fb=(-205,12)),
 'kneelcry':dict(lean=30, head=34, hip=.5, hf=(112,-40), hb=(96,-34), ff=(170,0), fb=(-205,12)),
 'fall':  dict(lean=38, head=28, hip=.5, hf=(60,290), hb=(120,285), ff=(150,0), fb=(-205,12)),
 'carry': dict(lean=22, head=26, hip=.96, hf=(60,-62), hb=(-30,-60), ff=(50,0), fb=(-40,0)),
 'hug':   dict(lean=12, head=16, hip=.98, hf=(196,70), hb=(186,130), ff=(46,0), fb=(-40,0)),
 'sithug':dict(lean=20, head=16, hip=.53, hf=(196,50), hb=(180,110), ff=(222,0), fb=(190,0)),
 'kneelhug':dict(lean=6, head=-4, hip=.5, hf=(196,30), hb=(186,100), ff=(150,0), fb=(-205,12)),
 'digup': dict(lean=4, head=16, hip=.98, hf=(150,40), hb=(60,110), ff=(90,0), fb=(-70,0)),
 'digdown':dict(lean=34, head=22, hip=.9, hf=(170,200), hb=(90,130), ff=(110,0), fb=(-90,0)),
 'clawup':dict(lean=20, head=16, hip=.6, hf=(150,-40), hb=(120,180), ff=(130,0), fb=(-150,0)),
 'clawdown':dict(lean=42, head=20, hip=.55, hf=(130,250), hb=(150,120), ff=(130,0), fb=(-150,0)),
 'guard': dict(lean=9, head=8, hip=.95, hf=(122,-18), hb=(84,8), ff=(92,0), fb=(-92,0)),
 'jab':   dict(lean=17, head=6, hip=.93, hf=(292,-24), hb=(74,-10), ff=(120,0), fb=(-110,0)),
 'cross': dict(lean=27, head=2, hip=.91, hf=(60,0), hb=(292,-10), ff=(125,0), fb=(-135,0)),
 'upper': dict(lean=-4, head=-8, hip=.99, hf=(170,-190), hb=(60,40), ff=(90,0), fb=(-80,0)),
 'duck':  dict(lean=38, head=10, hip=.72, hf=(110,-40), hb=(80,-20), ff=(130,0), fb=(-130,0)),
 'block': dict(lean=6, head=20, hip=.93, hf=(92,-80), hb=(76,-66), ff=(80,0), fb=(-100,0)),
 'hit':   dict(lean=-24, head=-36, hip=.93, hf=(120,40), hb=(-110,60), ff=(110,0), fb=(-60,0)),
 'lieback':dict(lean=-86, head=3, hip=.095, hf=(262,24), hb=(-205,14), ff=(405,0), fb=(420,0)),
 'lieup': dict(lean=-74, head=16, hip=.095, hf=(190,-205), hb=(20,60), ff=(380,0), fb=(300,0)),
 'fours': dict(lean=74, head=4, hip=.49, hf=(30,276), hb=(80,276), ff=(-205,8), fb=(-215,8)),
 'kneelup':dict(lean=4, head=-22, hip=.5, hf=(258,14), hb=(60,230), ff=(165,0), fb=(-205,12)),
 'give':  dict(lean=20, head=14, hip=.97, hf=(240,110), hb=(-30,270), ff=(80,0), fb=(-50,0)),
 'pull':  dict(lean=60, head=-6, hip=.79, hf=(138,252), hb=(-20,230), ff=(110,0), fb=(-90,0)),
 'wave':  dict(lean=-3, head=-6, hip=1, hf=(130,-200), hb=(-18,280), ff=(38,0), fb=(-34,0)),
 'count': dict(lean=22, head=12, hip=.95, hf=(180,190), hb=(-30,250), ff=(70,0), fb=(-60,0)),
}

def L(**k):
    d = dict(shirt='#46546a', pants='#3a3630', shoe='#2c2622', skin='#f7f3ea', hair='#17151a',
             style='cap', coat=None, extra=(), hands='#f7f3ea', dim=0., guante=None, short=None, fino=1.)
    d.update(k)
    for c in ('shirt','pants','shoe','skin','hair','coat','hands','guante','short'):
        if d[c]: d[c] = hexc(d[c])
    return d
LOOKS = {
 'nino':   L(shirt='#4a5d7c', extra=('parche',)),
 'nino_roto': L(shirt='#4a5d7c', extra=('parche','cinta'), shoe='#6e675e'),
 'nino_rojo': L(shirt='#4a5d7c', extra=('parche','suela'), shoe='#e0322d'),
 'joven_rojo': L(shirt='#e9e4d8', pants='#26334d', extra=('suela','dorsal'), shoe='#e0322d'),
 'padre':  L(shirt='#6b5335', pants='#38332d', hair='#2a2320', extra=('barba',)),
 'obrero': L(shirt='#5b4a35', pants='#38332d', style='casco', hair='#e8b322', extra=('barba','chaleco','rota')),
 'padre_bolsas': L(shirt='#5b4a35', pants='#38332d', hair='#2a2320', extra=('barba','bolsas'), shoe='#b9c4cf'),
 'padre_viejo': L(shirt='#6b5335', pants='#38332d', hair='#a7a7ad', extra=('barba','rota')),
 'padre_viejo_rojo': L(shirt='#6b5335', pants='#38332d', hair='#a7a7ad', extra=('barba','suela'), shoe='#e0322d'),
 'madre':  L(coat='#7a5a34', shirt='#7a5a34', hair='#231c1a', style='mono', extra=('parches',)),
 'madre2': L(coat='#7a5a34', shirt='#7a5a34', hair='#5d5a5c', style='mono', extra=('parches',)),
 'madre3': L(coat='#7a5a34', shirt='#7a5a34', hair='#b4b4ba', style='mono', extra=('parches',)),
 'hijo':   L(shirt='#3f5a86', pants='#2c3040'),
 'hijo_traje': L(shirt='#23283a', pants='#1d212f', extra=('corbata',)),
 'matón':  L(shirt='#4b515e', pants='#2a2d36', skin='#a9adb8', hands='#a9adb8', style='pinchos', hair='#1e2028'),
 'gris':   L(shirt='#454b58', pants='#2a2d36', skin='#8d92a0', hands='#8d92a0', hair='#1e2028'),
 'gris2':  L(shirt='#524a52', pants='#2a2d36', skin='#8d92a0', hands='#8d92a0', hair='#1e2028', style='mono'),
 'corredor':L(shirt='#4c5570', pants='#2a2d3a', skin='#9ba1b2', hands='#9ba1b2', hair='#1e2028'),
 'blanco': L(shirt='#f1f1f4', pants='#f1f1f4', shoe='#e4e4ea', hair='#f7f3ea', style='nada'),
 'boxer': L(shirt='#f4f4f6', pants='#f4f4f6', shoe='#f4f4f6', skin='#fbfaf7', style='nada', guante='#e0322d', short='#e0322d', fino=.8),
 'rival': L(shirt='#7d8498', pants='#7d8498', shoe='#2c3142', skin='#8b92a6', style='nada', guante='#2b8fa8', short='#20283a', fino=.92),
 'abuson':L(shirt='#5d6373', pants='#2a2d36', skin='#8d92a0', style='pinchos', hair='#1e2028', guante='#3a3f4e'),
 'arbitro':L(shirt='#5b6780', pants='#232a3c', skin='#8d92a0', hands='#8d92a0', style='cap', hair='#1e2028'),
 'apagado':L(shirt='#777c88', pants='#777c88', shoe='#6c717c', skin='#868b96', hands='#868b96', style='nada'),
}

THIGH = SHIN = 226; UARM = FARM = 146; TORSO = 300; LEG = 440

def ik(a, b, l1, l2, sgn):
    dx, dy = b[0]-a[0], b[1]-a[1]; d = hypot(dx, dy) or 1e-6; m = l1 + l2 - 1
    if d > m: b = (a[0]+dx*m/d, a[1]+dy*m/d); d = m
    d = max(d, abs(l1-l2)+1)
    ang = atan2(dy, dx) + sgn * acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d), -1, 1))
    return (a[0]+l1*cos(ang), a[1]+l1*sin(ang)), b

def lerp_pose(a, b, k):
    r = {}
    for n in a:
        r[n] = tuple(x+(y-x)*k for x, y in zip(a[n], b[n])) if isinstance(a[n], tuple) else a[n]+(b[n]-a[n])*k
    return r

class Actor:
    def __init__(s, look, x, y=1420, face=1, scale=1., pose='idle', z=0, tone=1., jitter=0):
        s.look, s.x0, s.y, s.scale, s.z, s.tone = look, x, y, scale, z, tone
        s.ph = (x * .013 + jitter) % 6.28
        s.poses = [(-9, s._p(pose), .01)]; s.moves = []; s.faces = [(-9, face)]; s.shakes = []; s.looks = [(-9, look)]
        s.fx = []; s.alpha = None; s.inplace = []; s.yf = None; s.pisa = None
    def _p(s, p): return dict(POSES[p]) if isinstance(p, str) else {**POSES[p.get('base', 'idle')], **{k: v for k, v in p.items() if k != 'base'}}
    def pose(s, t, p, d=.3): s.poses.append((t, s._p(p), d)); return s
    def move(s, t0, t1, x, gait='walk'): s.moves.append((t0, t1, x, gait)); return s
    def run(s, t0, t1, speed=900, gait='run'): s.inplace.append((t0, t1, speed, gait)); return s
    def turn(s, t, f): s.faces.append((t, f)); return s
    def change(s, t, look): s.looks.append((t, look)); return s
    def shake(s, t0, t1, amp=6): s.shakes.append((t0, t1, amp)); return s
    def tears(s, t0, t1=99): s.fx.append(('tears', t0, t1)); return s
    def sweat(s, t0, t1=99): s.fx.append(('sweat', t0, t1)); return s
    def steps(s):
        """tiempos de pisada para el audio"""
        out = []
        for t0, t1, x, g in s.moves:
            if g: out += [t0 + i * (.42 if g == 'walk' else .26) for i in range(1, int((t1-t0)/(.42 if g == 'walk' else .26))+1)]
        return out
    def state(s, t):
        cur = s.poses[0][1]
        for t0, p, d in s.poses[1:]:
            if t >= t0: cur = lerp_pose(cur, p, ease_out_back((t-t0)/d) if d < .5 else ease((t-t0)/d))
        x, dist, w, gait = s.x0, 0, 0, None
        for t0, t1, x1, g in s.moves:
            if t >= t0:
                k = clamp((t-t0)/(t1-t0)); k2 = k if g else ease(k)
                nx = x + (x1-x)*k2; dist += abs(nx-x)
                if g and t < t1+.15: w = min(clamp((t-t0)/.15), clamp((t1+.15-t)/.15)); gait = g
                x = nx
        for t0, t1, sp, g in s.inplace:
            if t0 <= t <= t1: w = min(clamp((t-t0)/.15+ (t0<=0)), clamp((t1-t)/.15+(t1>50))); gait = g; dist = sp*(t-t0)
        face = [f for t0, f in s.faces if t >= t0][-1]
        look = [f for t0, f in s.looks if t >= t0][-1]
        if gait:
            run = gait == 'run'; A = 185 if run else 105
            ph = 2*pi*dist/s.scale/(4*A) + s.ph
            f = lambda q: (A*cos(q), max(0, -sin(q))*(150 if run else 46))
            if run:
                g = dict(cur, lean=15, head=0, hip=.93+.035*sin(2*ph), ff=f(ph), fb=f(ph+pi),
                         hf=(70-135*cos(ph), 130+50*cos(ph)), hb=(70+135*cos(ph), 130-50*cos(ph)))
            else:
                g = dict(cur, hip=cur['hip']*(.965+.015*cos(2*ph)), ff=f(ph), fb=f(ph+pi))
                if cur['hf'][1] > 240: g.update(hf=(15-88*cos(ph), 272), hb=(15+88*cos(ph), 272))
            cur = lerp_pose(cur, g, w)
        b = sin(t*2.1+s.ph)
        cur = dict(cur, lean=cur['lean']+b*.7, head=cur['head']+sin(t*1.7+s.ph)*1.2)
        dx = 0
        for t0, t1, a in s.shakes:
            if t0 <= t <= t1:
                cur['lean'] += sin(t*31+s.ph)*a*.45; cur['head'] += sin(t*31+1+s.ph)*a*.6; dx += sin(t*47)*a*.25
        return cur, x+dx, face, look, b
    def joints(s, t):
        p, x, f, look, b = s.state(t); k = s.scale
        if s.yf: s.y = s.yf(x)
        W = lambda q: (x + f*k*q[0], s.y + k*q[1])
        hip = (0, -LEG*p['hip']); a = radians(p['lean'])
        sh = (hip[0]+sin(a)*TORSO, hip[1]-cos(a)*TORSO - b*2)
        a2 = a + radians(p['head'])
        neck = (sh[0]+sin(a)*22, sh[1]-cos(a)*22)
        head = (neck[0]+sin(a2)*88, neck[1]-cos(a2)*88)
        J = {}
        for n, hand, foot in (('f', p['hf'], p['ff']), ('b', p['hb'], p['fb'])):
            h = (sh[0]+hand[0], sh[1]+hand[1]); el, h = ik(sh, h, UARM, FARM, 1)
            ft = (foot[0], -foot[1]-16+((s.pisa(x+f*k*foot[0])-s.y)/k if s.pisa else 0)); kn, ft = ik(hip, ft, THIGH, SHIN, -1)
            J['el'+n], J['h'+n], J['kn'+n], J['ft'+n] = W(el), W(h), W(kn), W(ft)
        J.update(hip=W(hip), sh=W(sh), neck=W(neck), head=W(head), tilt=a2, f=f, k=k, look=look, x=x)
        return J

    def sombra(s, c, t, kx, a=.36):
        J = s.joints(t); k = J['k']; fy = s.y+10*k; ky = .23
        c.save(); c.push_group(); c.transform(cairo.Matrix(1, 0, -kx, -ky, fy*kx, fy+fy*ky)); c.set_source_rgb(0,0,.02); c.set_line_cap(1); c.set_line_join(1)
        for n in 'fb':
            for p, w in (((J['hip'],J['kn'+n],J['ft'+n]),54), ((J['sh'],J['el'+n],J['h'+n]),46)):
                c.set_line_width(w*k); c.move_to(*p[0]); c.line_to(*p[1]); c.line_to(*p[2]); c.stroke()
        c.set_line_width(92*k); c.move_to(*J['sh']); c.line_to(*J['hip']); c.stroke(); c.arc(*J['head'], 84*k, 0, 7); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    # ---- dibujo -------------------------------------------------------
    def draw(s, c, t):
        J = s.joints(t); k, f = J['k'], J['f']; lk = LOOKS[J['look']]; tn = s.tone
        C = lambda col, m=1.: tuple(clamp(v*m*tn) for v in col)
        def limb(pts, w, col):
            w *= lk['fino']
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            for ww, cc, off in ((w+13, LINE, 0), (w, C(col, .72), 0), (w*.5, C(col, 1.12), -w*.17)):
                c.set_line_width(ww*k); c.set_source_rgb(*cc)
                c.move_to(pts[0][0]+off*k, pts[0][1]+off*.5*k)
                for q in pts[1:]: c.line_to(q[0]+off*k, q[1]+off*.5*k)
                c.stroke()
        def dot(p, r, col):
            if lk['guante']:
                q = lk['guante'] if r > 20 else mix((0,0,0), lk['guante'], .72); R = 40 if r > 20 else 37
                c.arc(*p, (R+7)*k, 0, 7); c.set_source_rgb(*LINE); c.fill(); c.arc(*p, R*k, 0, 7); c.set_source_rgb(*C(q)); c.fill()
                c.arc(p[0]-8*k, p[1]-10*k, R*.55*k, 0, 7); c.set_source_rgba(1,1,1,.2); c.fill(); return
            c.arc(*p, (r+6)*k, 0, 7); c.set_source_rgb(*LINE); c.fill()
            c.arc(*p, r*k, 0, 7); c.set_source_rgb(*C(col, .92)); c.fill()
        def shoe(p, knee, dark):
            c.save(); c.translate(*p); c.scale(f*k, k)
            ang = clamp((p[0]-knee[0])*f/(226*k), -.95, .95)*.55 if p[1] < s.y-30*k else 0
            c.rotate(ang if ang > 0 else -ang*1.3)
            col = C(lk['shoe'], .75 if dark else 1.)
            def body(g):
                c.new_path(); c.move_to(-34-g, 14+g); c.curve_to(-42-g, -26-g, -6, -30-g, 14, -24-g)
                c.curve_to(40, -18-g, 74+g, -14-g, 72+g, 14+g); c.close_path()
            body(6); c.set_source_rgb(*LINE); c.fill(); body(0); c.set_source_rgb(*col); c.fill()
            e = lk['extra']
            if 'suela' in e:
                c.rectangle(-36, 6, 109, 10); c.set_source_rgb(*C((1,1,1))); c.fill()
                c.set_line_width(5); c.set_line_cap(1)
                for i in range(3): c.move_to(12+i*12, -20+i*3); c.line_to(20+i*12, -8+i*2)
                c.stroke()
            if 'cinta' in e:
                c.set_source_rgb(*C((.80,.82,.86)))
                c.move_to(-4,-29); c.line_to(16,-27); c.line_to(12,14); c.line_to(-8,14); c.fill()
                c.move_to(30,-22); c.line_to(45,-18); c.line_to(42,14); c.line_to(26,14); c.fill()
                c.set_source_rgb(*LINE); c.set_line_width(2.5); c.move_to(-4,-29); c.line_to(-8,14); c.move_to(16,-27); c.line_to(12,14); c.move_to(30,-22); c.line_to(26,14); c.move_to(45,-18); c.line_to(42,14); c.stroke()
            if 'cinta' in e or 'rota' in e:   # dedos asomando
                c.new_path(); c.move_to(50,-15); c.curve_to(56,-4,54,2,52,14); c.line_to(76,14); c.curve_to(76,-6,66,-14,50,-15)
                c.set_source_rgb(*LINE); c.fill()
                for i in range(2): c.arc(63+i*7, 6-i*5, 8, 0, 7); c.set_source_rgb(*C(lk['hands'])); c.fill()
            if 'bolsas' in e:       # bolsas de plástico atadas al tobillo
                for g, q in ((6, LINE), (0, C((.80,.88,.95), .8 if dark else 1.))):
                    c.new_path(); c.move_to(-30-g,-62-g); c.line_to(-8,-52); c.line_to(16+g,-66-g); c.curve_to(22,-34,86+g,-34-g,80+g,16+g); c.line_to(-40-g,16+g); c.curve_to(-54-g,-10,-34-g,-30,-30-g,-62-g); c.close_path(); c.set_source_rgb(*q); c.fill()
                c.set_source_rgb(*C((.55,.66,.78))); c.set_line_width(4); c.set_line_cap(1)
                for l in ((-26,-26,-14,8),(-4,-28,10,6),(22,-24,40,4),(48,-14,62,8)): c.move_to(*l[:2]); c.line_to(*l[2:])
                c.stroke(); c.set_source_rgb(*C((.85,.25,.2))); c.set_line_width(10); c.move_to(-32,-42); c.line_to(18,-42); c.stroke()
            c.restore()
        # pierna y brazo traseros
        for n, m in (('b', .62), ('f', .9)):
            if n == 'f' : pass
            limb([J['hip'], J['kn'+n], J['ft'+n]], 44, mix((0,0,0), lk['pants'], m)); shoe(J['ft'+n], J['kn'+n], n == 'b')
            if lk['short']: limb([J['hip'], tuple(u+(v-u)*.62 for u, v in zip(J['hip'], J['kn'+n]))], 66, mix((0,0,0), lk['short'], .68 if n == 'b' else 1.))
        limb([J['sh'], J['elb'], J['hb']], 36, mix((0,0,0), lk['shirt'], .68)); dot(J['hb'], 19, mix((0,0,0), lk['hands'], .82))
        # torso
        sh, hip = J['sh'], J['hip']
        if lk['coat']:
            s._coat(c, J, lk, C, t)
        else:
            limb([sh, hip], 78, lk['shirt'])
            c.save(); c.translate(*sh); c.rotate(atan2(hip[1]-sh[1], hip[0]-sh[0])-pi/2); c.scale(k*f, k)
            e = lk['extra']; H = TORSO
            if 'chaleco' in e:
                c.rectangle(-41, -8, 82, H*.86); c.set_source_rgb(*C(hexc('#e9a51c'))); c.fill()
                c.set_source_rgb(*C(hexc('#f3f0c8'))); c.rectangle(-41, 90, 82, 20); c.fill(); c.rectangle(-41, 170, 82, 20); c.fill()
            if 'dorsal' in e:
                c.rectangle(-22, 70, 56, 62); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke_preserve(); c.set_source_rgb(*C((1,1,1))); c.fill()
                c.select_font_face('Inter', 0, 1); c.set_font_size(40); c.set_source_rgb(.75,.12,.1)
                c.save(); c.translate(6, 115); c.scale(f, 1); c.move_to(-24, 0); c.show_text('07'); c.restore()
            if 'corbata' in e:
                c.set_source_rgb(*C((.92,.92,.95))); c.move_to(4,-6); c.line_to(40,0); c.line_to(36,80); c.close_path(); c.fill()
                c.set_source_rgb(*C(hexc('#c0332d'))); c.move_to(26,2); c.line_to(38,6); c.line_to(38,120); c.line_to(28,104); c.close_path(); c.fill()
            if 'parche' in e: s._patch(c, 8, 190, hexc('#8a94a8'), C)
            c.restore()
        # cuello y cabeza
        limb([sh, J['neck']], 26, lk['skin'])
        s._head(c, J, lk, C, t)
        limb([sh, J['elf'], J['hf']], 38, lk['shirt']); dot(J['hf'], 21, lk['hands'])
        for kind, a, b in s.fx:
            if a <= t <= b: s._drops(c, J, t-a, kind)
    def _patch(s, c, x, y, col, C, r=.12):
        c.save(); c.translate(x, y); c.rotate(r); c.rectangle(-17,-17,34,34); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke_preserve()
        c.set_source_rgb(*C(col, .8)); c.fill(); c.set_dash([6,5]); c.set_line_width(2.5); c.set_source_rgb(*C((.95,.92,.8))); c.rectangle(-12,-12,24,24); c.stroke(); c.set_dash([]); c.restore()
    def _coat(s, c, J, lk, C, t):
        k, f, sh, hip = J['k'], J['f'], J['sh'], J['hip']
        seated = abs(J['knf'][0]-hip[0]) > 130*k
        def outline():
            c.new_path(); c.move_to(sh[0]-36*k*f, sh[1]-6*k); c.line_to(sh[0]+34*k*f, sh[1]-4*k)
            if seated:
                kn = J['knf']; c.line_to(hip[0]+46*k*f, hip[1]-46*k); c.line_to(kn[0]+22*k*f, kn[1]-34*k)
                c.line_to(kn[0]+30*k*f, kn[1]+120*k); c.line_to(kn[0]-70*k*f, kn[1]+126*k); c.line_to(hip[0]-58*k*f, hip[1]+40*k)
            else:
                m = (J['ftf'][0]+J['ftb'][0])/2; y = s.y-78*k
                c.line_to(hip[0]+56*k*f, hip[1]-20*k); c.line_to(m+104*k*f, y); c.curve_to(m+40*k*f, y+14*k, m-40*k*f, y+14*k, m-98*k*f, y)
                c.line_to(hip[0]-58*k*f, hip[1]-20*k)
            c.close_path()
        c.set_line_join(1); outline(); c.set_line_width(15*k); c.set_source_rgb(*LINE); c.stroke()
        outline(); c.set_source_rgb(*C(lk['coat'], .74)); c.fill_preserve(); c.save(); c.clip()
        c.move_to(sh[0]-10*k, sh[1]); c.line_to(hip[0]-14*k, hip[1]); c.line_to(hip[0]-30*k, s.y); c.set_line_width(44*k); c.set_source_rgb(*C(lk['coat'], 1.08)); c.stroke(); c.restore()
        c.save(); c.translate(*hip); c.scale(k*f, k)
        cols = [hexc(x) for x in ('#7d8aa6','#5f8a66','#c9a04e','#8a7390')]
        pos = [(6,-120),(10,-30),(90,6),(150,20)] if seated else [(8,-60),(-24,60),(40,130),(-18,210)]
        for i, (px, py) in enumerate(pos if 'liso' not in lk['extra'] else ()): s._patch(c, px, py, cols[i], C, (-.2, .1, .25, -.12)[i])
        c.restore()
        c.arc(sh[0], sh[1]-6*k, 34*k, 0, 7); c.set_source_rgb(*LINE); c.set_line_width(12*k); c.stroke_preserve(); c.set_source_rgb(*C(mix(lk['coat'],(1,1,1),.45))); c.fill()
    def _head(s, c, J, lk, C, t):
        k, f = J['k'], J['f']; R = 78; st = lk['style']
        c.save(); c.translate(*J['head']); c.scale(f*k, k); c.rotate(J['tilt'])
        hair = C(lk['hair'], 1.); 
        if st == 'mono':
            c.arc(-74, 14, 32, 0, 7); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hair); c.fill()
        if st == 'pinchos':
            c.new_path()
            for i in range(8):
                a = -pi*1.12 + i*pi*1.05/7
                c.line_to(cos(a-.17)*R*.95, sin(a-.17)*R*.95); c.line_to(cos(a-.05)*R*1.55, sin(a-.05)*R*1.55); c.line_to(cos(a+.17)*R*.95, sin(a+.17)*R*.95)
            c.set_source_rgb(*mix(LINE, hair, .9)); c.set_line_width(8); c.stroke_preserve(); c.fill()
        c.arc(0, 0, R+6, 0, 7); c.set_source_rgb(*LINE); c.fill()
        g = cairo.RadialGradient(18, 10, 10, 0, 0, R); sk = lk['skin']
        g.add_color_stop_rgb(0, *C(sk, 1.04)); g.add_color_stop_rgb(.7, *C(sk, .97)); g.add_color_stop_rgb(1, *C(sk, .74))
        c.arc(0, 0, R, 0, 7); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
        if 'barba' in lk['extra']:
            c.new_path(); c.move_to(-R, 22); c.curve_to(-44, 34, -30, 52, 0, 50); c.curve_to(26, 48, 46, 40, R+4, 44); c.line_to(R, R+9); c.line_to(-R, R+9); c.close_path()
            c.set_source_rgb(*C(mix(lk['hair'] if st != 'casco' else hexc('#2a2320'), (.5,.5,.5), .22))); c.fill_preserve(); c.set_source_rgb(*LINE); c.set_line_width(5); c.stroke()
        if st != 'nada':
            c.move_to(-R-9, 26); c.line_to(R+9, -34); c.line_to(R+9, -R-9); c.line_to(-R-9, -R-9); c.close_path()
            c.set_source_rgb(*hair); c.fill(); c.move_to(-R-9, 26); c.line_to(R+9, -34); c.set_source_rgb(*LINE); c.set_line_width(7); c.stroke()
            c.arc(-14, -14, R*.82, -2.6, -1.3); c.set_source_rgba(1,1,1,.12); c.set_line_width(12); c.stroke()
        c.restore()
        if st == 'casco':
            c.new_path(); c.arc(-4, -16, R+8, pi*.97, pi*1.93); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hair); c.fill()
            c.set_line_cap(1); c.move_to(-R-6, 0); c.line_to(R+34, -34); c.set_source_rgb(*LINE); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(*C(lk['hair'], .85)); c.set_line_width(12); c.stroke()
        c.restore()
    def _drops(s, c, J, t, kind):
        k, f = J['k'], J['f']; hx, hy = J['head']; hx += f*46*k; hy += 16*k
        n = 3 if kind == 'tears' else 2
        for i in range(n):
            q = (t*.8 + i/n) % 1.; 
            if t*.8 + i/n < 1 and i: continue
            x, y = (hx+f*(8+i*9)*k, hy+q*q*330*k) if kind == 'tears' else (hx-f*(60+q*90+i*20)*k, hy-(60+q*40)*k+q*q*150*k)
            gota(c, x, y, 15*k, 1-max(0, q-.75)*4)

def gota(c, x, y, r, a=1.):
    c.save(); c.translate(x, y); c.new_path(); c.move_to(0, -r*2); c.curve_to(r*.5, -r*.9, r, -r*.3, r, r*.2); c.arc(0, r*.2, r, 0, pi); c.curve_to(-r, -r*.3, -r*.5, -r*.9, 0, -r*2); c.close_path()
    c.set_source_rgba(*LINE, a); c.set_line_width(r*.45); c.stroke_preserve(); c.set_source_rgba(.45,.72,1,a); c.fill()
    c.arc(-r*.3, r*.2, r*.28, 0, 7); c.set_source_rgba(1,1,1,a*.9); c.fill(); c.restore()

# ---------------------------------------------------------------- objetos
def caja(c, x, y, w, h, col, lw=7, r=0):
    c.new_path()
    if r:
        c.arc(x+w-r, y+r, r, -pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, pi/2); c.arc(x+r, y+h-r, r, pi/2, pi); c.arc(x+r, y+r, r, pi, 1.5*pi); c.close_path()
    else: c.rectangle(x, y, w, h)
    if lw: c.set_source_rgb(*LINE); c.set_line_width(lw*2); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*(hexc(col) if isinstance(col, str) else col)); c.fill()
def mesa(c, x, y, w, h, col='#7a5a38'):
    q = hexc(col)
    for lx in (x+18, x+w-42): caja(c, lx, y+20, 24, h-20, mix((0,0,0), q, .7), 6)
    caja(c, x, y, w, 28, q, 7); c.rectangle(x, y, w, 8); c.set_source_rgba(1,1,1,.16); c.fill()
def silla(c, x, y, f=1, col='#6b4d2f', h=228):
    q = hexc(col); c.save(); c.translate(x, y); c.scale(f, 1)
    for lx in (-62, 62): caja(c, lx-9, -h+16, 18, h-16, mix((0,0,0), q, .7), 6)
    caja(c, -80, -h-330+90, 20, 270, q, 6)
    for i in range(3): caja(c, -80, -h-220+i*62, 20, 14, mix(q,(1,1,1),.15), 0)
    caja(c, -84, -h, 164, 24, q, 6); c.restore()
def zapatilla(c, x, y, s=1., f=1, col='#e0322d'):
    c.save(); c.translate(x, y); c.scale(s*f, s)
    for g, q in ((7, LINE), (0, hexc(col))):
        c.new_path(); c.move_to(-46-g, 14+g); c.curve_to(-54-g,-20,-52-g,-44-g,-40,-48-g); c.line_to(-8,-50-g); c.curve_to(6,-30-g,70+g,-26-g,72+g,14+g); c.close_path(); c.set_source_rgb(*q); c.fill()
    c.rectangle(-47, 4, 119, 11); c.set_source_rgb(1,1,1); c.fill()
    c.set_line_width(5); c.set_line_cap(1)
    for i in range(3): c.move_to(0+i*13, -36+i*7); c.line_to(12+i*13, -20+i*5)
    c.stroke(); c.restore()
def cuenco(c, x, y, s=1., comida=True, tapa=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    if comida:
        for i, dx in enumerate((-38,-6,28)): c.arc(dx, -62-(i%2)*8, 25, 0, 7); c.set_source_rgb(*LINE); c.set_line_width(9); c.stroke_preserve(); c.set_source_rgb(*hexc('#f3dcae')); c.fill()
    for g, q in ((7, LINE), (0, hexc('#d62d28'))):
        c.new_path(); c.move_to(-78-g,-58-g); c.line_to(78+g,-58-g); c.curve_to(74+g,-14,44,0+g,34,0+g); c.line_to(-34,0+g); c.curve_to(-44,0+g,-74-g,-14,-78-g,-58-g); c.close_path(); c.set_source_rgb(*q); c.fill()
    c.rectangle(-76,-57,152,9); c.set_source_rgba(1,1,1,.3); c.fill(); corazon(c, 0, -27, 15, (1,.93,.85))
    if tapa:
        c.new_path(); c.arc(0,-60,80,pi,2*pi); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(13); c.stroke_preserve(); c.set_source_rgb(*hexc('#c9ced8')); c.fill()
        c.arc(0,-146,13,0,7); c.set_source_rgb(*LINE); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(*hexc('#c9ced8')); c.fill()
    c.restore()
def corazon(c, x, y, r, col):
    c.new_path(); c.move_to(x, y+r); c.curve_to(x-r*1.8, y-r*.3, x-r*.9, y-r*1.4, x, y-r*.4); c.curve_to(x+r*.9, y-r*1.4, x+r*1.8, y-r*.3, x, y+r); c.set_source_rgb(*col); c.fill()
def movil(c, x, y, s=1., rot=0, on=True, col=(.35,.65,1)):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); caja(c, -24, -44, 48, 88, (.08,.08,.11), 5, 9)
    c.rectangle(-18, -36, 36, 70); c.set_source_rgb(*(col if on else (.05,.05,.07))); c.fill(); c.restore()
def humo(c, x, y, t, s=1., n=3, a=.35, col=(1,1,1)):
    c.set_line_cap(1)
    for i in range(n):
        q = (t*.35+i/n) % 1
        c.new_path()
        for j in range(12):
            u = j/11; yy = y-(q*150+u*110)*s; xx = x+(i-(n-1)/2)*34*s+sin(u*5+t*2+i*2)*15*s*(.4+u)
            c.line_to(xx, yy)
        c.set_source_rgba(*col, a*sin(pi*q)); c.set_line_width(13*s); c.stroke()
def pala(c, h1, h2, rota=False, s=1.):
    a = atan2(h2[1]-h1[1], h2[0]-h1[0]); c.save(); c.translate(*h1); c.rotate(a); c.scale(s, s); c.set_line_cap(1)
    n = 130 if rota else 330
    c.move_to(-60,0); c.line_to(n,0); c.set_source_rgb(*LINE); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*hexc('#b07b43')); c.set_line_width(15); c.stroke()
    if not rota:
        c.new_path(); c.move_to(n-10,-40); c.line_to(n+60,-40); c.curve_to(n+110,-30,n+110,30,n+60,40); c.line_to(n-10,40); c.close_path(); c.set_source_rgb(*LINE); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*hexc('#c6ccd6')); c.fill()
    c.restore()
