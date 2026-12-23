"""Motor: escenas, cámara, luz, viñetas, transiciones y render en paralelo."""
import os, sys, subprocess, math, random, json
import numpy as np, cv2, cairo
from multiprocessing import Process
from figuras import *
import escenarios as E
FPS, WW, HH = 30, 1080, 1920
IDIOMA = os.environ.get('IDIOMA', 'en')
CANAL = os.environ.get('CANAL', '@MuteHeartbeat')
MUDO = os.environ.get('SIN_TEXTO') == '1'   # sin viñetas, rótulos ni marca de agua
def T(es, en): return es if IDIOMA == 'es' else en
_cache = {}
CS = 1.25
def fondo(n):
    if n not in _cache:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, int(E.W*CS), int(E.H*CS)); c = cairo.Context(s); c.scale(CS, CS); c.translate(-E.X0, -E.Y0); E.SETS[n](c); _cache[n] = s
    return _cache[n]

def fondo_blur(n):
    if n+'~' not in _cache:
        s = fondo(n); s.flush(); w, h = s.get_width(), s.get_height(); a = np.ndarray((h, s.get_stride()//4, 4), np.uint8, s.get_data()); q = cv2.GaussianBlur(cv2.resize(a, (w//3, h//3), interpolation=cv2.INTER_AREA), (0,0), 5)
        d = cairo.ImageSurface(cairo.FORMAT_RGB24, w//3, h//3); np.ndarray((h//3, d.get_stride()//4, 4), np.uint8, d.get_data())[:, :w//3] = q; d.mark_dirty(); _cache[n+'~'] = d
    return _cache[n+'~']
class Escena:
    def __init__(s, nombre, dur, set='negro', luz=(540, 480), color=(1,.82,.5), oscuro=.72, radio=1150, entra='corte', scroll=0, foco=True, brillo=.42):
        s.nombre, s.dur, s.set, s.luz, s.color, s.oscuro, s.radio, s.entra, s.scroll, s.foco, s.brillo = nombre, dur, set, luz, color, oscuro, radio, entra, scroll, foco, brillo
        s.actores, s.items, s.burb, s.caps, s.cams, s.temb, s.sfx, s.recs = [], [], [], [], [(0,540,960,1.,0)], [], [], []
        s.lluvia = 0; s.marca = 1545; s.haz = .16; s.cy = 420; s.t0 = 0; s.post = None; s.tono = 1.
    def actor(s, look, x, **k): a = Actor(look, x, **k); s.actores.append(a); return a
    def pinta(s, f, z=0): s.items.append((z, f)); return s         # f(ctx, t)
    def cam(s, t, x, y, zoom, d=.8): s.cams.append((t, x, y, zoom, d)); return s
    def cam0(s, x, y, zoom): s.cams[0] = (0, x, y, zoom, 0); return s
    def tiembla(s, t, amp=18, d=.35): s.temb.append((t, amp, d)); return s
    def di(s, t0, t1, txt, quien=None, pos=None, col=(1,1,1), size=56):
        if not MUDO: s.burb.append((t0, t1, txt, quien, pos, col, size)); s.son(t0, 'pop', .5)
        return s
    def letrero(s, t0, t1, txt, y=330, size=72, col=(1,1,1)):
        if not MUDO: s.caps.append((t0, t1, txt, y, size, col))
        return s
    def son(s, t, n, g=1.): s.sfx.append((t, n, g)); return s
    def recuerdo(s, t0, t1, escena, te, pos=(540, 420), rx=330, ry=215, zoom=.62, foco=(540, 1050), cola=None): s.recs.append((t0, t1, escena, te, pos, rx, ry, zoom, foco, cola)); return s
    def camara(s, t):
        _, x, y, z, _ = s.cams[0]
        for t0, x1, y1, z1, d in s.cams[1:]:
            k = ease((t-t0)/d); x += (x1-x)*k; y += (y1-y)*k; z += (z1-z)*k
        for t0, a, d in s.temb:
            if t0 <= t < t0+d:
                q = (1-(t-t0)/d)**2*a; x += math.sin(t*97)*q; y += math.cos(t*83)*q
        z *= 1+.012*math.sin(t*.55)
        return x, y, z
    def mundo(s, c, t):
        sx = 0
        if s.scroll: sx = (s.scroll(t) if callable(s.scroll) else s.scroll*t) % E.W
        for k in ((0, 1) if s.scroll else (0,)):
            c.save(); c.translate(E.X0-sx+k*E.W, E.Y0); c.scale(1/CS, 1/CS); c.set_source_surface(fondo(s.set), 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint()
            q = ramp(s.camara(t)[2], 1.45, 2.1)
            if q > .02: c.scale(3, 3); c.set_source_surface(fondo_blur(s.set), 0, 0); c.paint_with_alpha(q)
            c.restore()
        todo = [(z, i, lambda c, t, f=f: f(c, t)) for i, (z, f) in enumerate(s.items)] + [(a.z, 100+i, a.draw) for i, a in enumerate(s.actores)]
        for z, i, f in sorted(todo, key=lambda q: q[:2]):
            a = f.__self__ if hasattr(f, '__self__') else None
            if a:
                J = a.joints(t); fy = a.y+2; g = cairo.RadialGradient(0, 0, 5, 0, 0, 1)
                if fy >= 1300 or True:
                    c.save(); c.translate(J['hip'][0], fy); c.scale(150*a.scale, 24*a.scale); g = cairo.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,0,0,0,.6); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.arc(0,0,1,0,7); c.fill(); c.restore()
                    dx = clamp((J['hip'][0]-s.luz[0])/500, -1, 1); c.save(); c.translate(J['hip'][0]+dx*150*a.scale, fy+26*a.scale); c.scale(250*a.scale, 34*a.scale); g = cairo.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,0,0,0,.42); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.arc(0,0,1,0,7); c.fill(); c.restore()
            if a and s.foco and a.y > 1200: a.sombra(c, t, clamp((J['hip'][0]-s.luz[0])/620, -.75, .75))
            f(c, t)
        if s.lluvia:
            r = random.Random(7); c.set_line_width(4); c.set_source_rgba(.7,.8,1,.30*s.lluvia)
            for i in range(110):
                v = 1700+r.random()*900; x = E.X0+r.random()*E.W; y = (r.random()*2200+v*t) % 2200-150; c.move_to(x-y*.12, y); c.line_to(x-y*.12-9, y+70)
            c.stroke()
            for i in range(26):
                x = E.X0+r.random()*E.W; q = (t*2.2+r.random()) % 1; c.save(); c.translate(x, 1400+r.random()*330); c.scale(1,.28); c.arc(0,0,8+34*q,0,7); c.restore(); c.set_source_rgba(.75,.85,1,.35*(1-q)*s.lluvia); c.set_line_width(3); c.stroke()
        if s.foco:
            lx, ly = s.luz; g = cairo.RadialGradient(lx, ly+s.cy, 120, lx, ly+s.cy, s.radio)
            g.add_color_stop_rgba(0,0,0,.01,0); g.add_color_stop_rgba(.45,0,0,.01,s.oscuro*.32); g.add_color_stop_rgba(1,0,0,.012,s.oscuro)
            c.rectangle(-3000,-3000,8000,8000); c.set_source(g); c.fill()
            c.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(lx, ly, 10, lx, ly, 640); q = s.brillo
            g.add_color_stop_rgba(0,*s.color,q); g.add_color_stop_rgba(.3,*s.color,q*.35); g.add_color_stop_rgba(1,*s.color,0); c.rectangle(lx-640, ly-640, 1280, 1280); c.set_source(g); c.fill()
            h = s.haz                                  # haz de luz y motas de polvo
            for q0, w in ((.6, 1.), (.4, .62)):
                g = cairo.LinearGradient(0, ly, 0, 1500); g.add_color_stop_rgba(0,*s.color,h*q0); g.add_color_stop_rgba(1,*s.color,0); c.new_path(); c.move_to(lx-34, ly); c.line_to(lx+34, ly); c.line_to(lx+470*w, 1500); c.line_to(lx-470*w, 1500); c.close_path(); c.set_source(g); c.fill()
            if h and not s.lluvia:
                r = random.Random(12)
                for i in range(34):
                    x = lx+(r.random()-.5)*860+26*math.sin(t*.5+i*1.7); y = ly+(r.random()*980+t*(8+r.random()*16)) % 980; c.arc(x, y, 1.6+r.random()*3, 0, 7); c.set_source_rgba(*s.color, .30*(.5+.5*math.sin(t*1.3+i))*(1-abs(x-lx)/480)); c.fill()
            c.set_operator(cairo.OPERATOR_OVER)
    def capa_texto(s, c, t):
        cx, cy, z = s.camara(t); P = lambda p: ((p[0]-cx)*z+540, (p[1]-cy)*z+960)
        for t0, t1, esc, te, pos, rx, ry, zo, foco, cola in s.recs:
            if not t0 <= t <= t1: continue
            k = min(ease_out_back((t-t0)/.35), ease((t1-t)/.25)); 
            if k <= .02: continue
            if cola:
                h = P(cola.joints(t)['head'])
                for i in (1, 2, 3):
                    q = i/4; c.arc(h[0]+(pos[0]-h[0])*q, h[1]-90*z+(pos[1]+ry-h[1]+90*z)*q, (9+6*i)*k, 0, 7); c.set_source_rgb(.96,.93,.84); c.fill()
            c.save(); c.translate(*pos); c.scale(k, k); c.save(); c.scale(rx, ry); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.96,.93,.84); c.set_line_width(14); c.stroke_preserve(); c.clip()
            c.scale(zo, zo); c.translate(-foco[0], -foco[1]); esc.mundo(c, te+(t-t0)); c.restore()
        for t0, t1, txt, q, pos, col, size in s.burb:
            if not t0 <= t <= t1: continue
            k = min(ease_out_back((t-t0)/.22), ease((t1-t)/.12)); 
            if k <= .02: continue
            if q: J = q.joints(t); a = P((J['head'][0], J['head'][1]-112*J['k']))
            else: a = pos
            burbuja(c, txt, a, k, col, size)
        for t0, t1, txt, y, size, col in s.caps:
            if t0 <= t <= t1:
                a = min(ramp(t, t0, t0+.3), ramp(-t, -t1, -t1+.3)); titulo(c, txt, y, size, col, a, 1.06-.06*ramp(t, t0, t0+.5))

def _ajusta(c, lineas, size, maxw):
    while True:
        c.set_font_size(size); w = max(c.text_extents(l).width for l in lineas)
        if w <= maxw or size < 20: return size, w
        size -= 2
def burbuja(c, txt, a, k=1, col=(1,1,1), size=56):
    ls = txt.split('\n'); c.select_font_face('Inter ExtraBold', 0, 1); size, w = _ajusta(c, ls, size, 880)
    bw, bh = w+64, len(ls)*size*1.14+44
    x = clamp(a[0], bw/2+36, WW-bw/2-36); y = clamp(a[1]-bh/2-26, bh/2+190, 1500)
    c.save(); c.translate(clamp(a[0], x-bw/2+40, x+bw/2-40), y+bh/2+20); c.scale(k, k); c.translate(x-clamp(a[0], x-bw/2+40, x+bw/2-40), -bh/2-20)
    tx = clamp(a[0]-x, -bw/2+44, bw/2-44); r = 20; X, Y = -bw/2, -bh/2
    c.new_path(); c.arc(X+bw-r, Y+r, r, -pi/2, 0); c.arc(X+bw-r, Y+bh-r, r, 0, pi/2); c.line_to(tx+20, Y+bh); c.line_to(tx, Y+bh+24); c.line_to(tx-20, Y+bh); c.arc(X+r, Y+bh-r, r, pi/2, pi); c.arc(X+r, Y+r, r, pi, 1.5*pi); c.close_path()
    c.set_source_rgba(.02,.02,.035,.97); c.fill_preserve(); c.set_source_rgb(.97,.97,.97); c.set_line_width(5); c.stroke()
    for i, l in enumerate(ls): E.rotulo(c, l, 0, Y+24+size*.92+i*size*1.14, size, col)
    c.restore()
def titulo(c, txt, y, size, col=(1,1,1), a=1, k=1):
    ls = txt.split('\n'); c.select_font_face('Inter ExtraBold', 0, 1); size, w = _ajusta(c, ls, size, 960)
    c.save(); c.translate(540, y); c.scale(k, k)
    for i, l in enumerate(ls):
        c.set_font_size(size); e = c.text_extents(l); c.move_to(-e.width/2-e.x_bearing, i*size*1.2); c.text_path(l); c.set_line_join(1); c.set_source_rgba(.01,.01,.02,a); c.set_line_width(size*.22); c.stroke_preserve(); c.set_source_rgba(*col, a); c.fill()
    c.restore()

class Video:
    def __init__(s, slug, meta, musica):
        s.slug, s.meta, s.musica, s.esc = slug, meta, musica, []
    def escena(s, *a, **k):
        e = Escena(*a, **k); e.t0 = sum(q.dur for q in s.esc); s.esc.append(e)
        if e.entra == 'barrido': e.son(-.15, 'whoosh', .8)
        return e
    @property
    def dur(s): return sum(e.dur for e in s.esc)
    def frame(s, T_):
        T_ = min(T_, s.dur-1e-4); i = max(j for j, e in enumerate(s.esc) if T_ >= e.t0-1e-6); e = s.esc[i]; t = T_-e.t0
        sal = s.esc[i+1].entra if i+1 < len(s.esc) else 'corte'; rest = e.dur-t
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, WW, HH); c = cairo.Context(surf); c.set_source_rgb(0,0,0); c.paint()
        off = blur = 0; D = .2
        if e.entra == 'barrido' and t < D: k = (1-t/D)**2; off = 900*k; blur = k
        if sal == 'barrido' and rest < D: k = (1-rest/D)**2; off = -900*k; blur = k
        cx, cy, z = e.camara(t)
        vel = 0
        for a in e.actores:
            A, B = a.joints(t), a.joints(t-1/60)
            if -300 < (A['hip'][0]-cx)*z+540 < 1380: vel = max(vel, *(hypot(A[q][0]-B[q][0], A[q][1]-B[q][1])*z for q in ('hf','hb','ftf','ftb','head')))
        n = 1 if vel < 14 else 3 if vel < 34 else 5          # obturador: desenfoque de movimiento real
        im = np.ndarray((HH, surf.get_stride()//4, 4), np.uint8, surf.get_data())[:, :WW]; acc = None
        for q in range(n):
            tq = max(0, t-q/n/50); cx, cy, z = e.camara(tq); gi = .0055*math.sin(tq*.43+e.t0)+sum(math.sin((tq-t0)*40)*am*.0007*(1-(tq-t0)/d)**2 for t0, am, d in e.temb if t0 <= tq < t0+d)
            c.set_source_rgb(0,0,0); c.paint(); c.save(); c.translate(540+off*.5, 960); c.rotate(gi); c.scale(z*1.012, z*1.012); c.translate(-cx, -cy); e.mundo(c, tq); c.restore(); surf.flush()
            if n > 1: acc = im.astype(np.uint16) if acc is None else acc+im
        if n > 1: im[:] = (acc//n).astype(np.uint8)
        # bloom
        s8 = cv2.resize(im[..., :3], (WW//6, HH//6), interpolation=cv2.INTER_AREA).astype(np.float32); hi = np.clip(s8-120, 0, 255)*.75
        hi = cv2.GaussianBlur(hi, (0,0), 7)+cv2.GaussianBlur(hi, (0,0), 20)*.6
        im[..., :3] = cv2.add(im[..., :3], np.clip(cv2.resize(hi, (WW, HH)), 0, 255).astype(np.uint8))
        im[..., :3] = cv2.multiply(im[..., :3], VIG, scale=1/255.)
        if blur > .03: n = int(blur*260)|1; im[..., :3] = cv2.blur(im[..., :3], (n, 1))
        surf.mark_dirty(); e.capa_texto(c, t)
        if not MUDO: E.rotulo(c, CANAL, 540, e.marca, 25, (1,1,1), .34, 'DejaVu Sans Mono')
        neg = 0
        if e.entra == 'negro' and t < .45: neg = 1-ease(t/.45)
        if sal == 'negro' and rest < .45: neg = 1-ease(rest/.45)
        if neg: c.set_source_rgba(0,0,0,neg); c.paint()
        if e.entra == 'flash' and t < .35: c.set_source_rgba(1,1,1,(1-t/.35)**2); c.paint()
        surf.flush()
        if e.post: im[..., :3] = e.post(im[..., :3], t)
        g = GRANO[int(T_*FPS) % 4]; im[..., :3] = cv2.subtract(cv2.add(im[..., :3], g), GR0)
        return im
    def eventos(s):
        ev = []
        for e in s.esc:
            ev += [(max(0, e.t0+t), n, g) for t, n, g in e.sfx]
            for a in e.actores: ev += [(e.t0+t, 'paso', .35) for t in a.steps() if t < e.dur]
            if e.lluvia: ev.append((e.t0, 'lluvia:%.2f' % e.dur, .5*e.lluvia))
        return sorted(ev)
_y, _x = np.mgrid[0:HH, 0:WW]; _d = np.sqrt(((_x-540)/760)**2+((_y-930)/1250)**2)
VIG = np.repeat((255*(1-.62*np.clip(_d-.42, 0, 1)**1.4)).astype(np.uint8)[..., None], 3, 2)
_r = np.random.default_rng(1); GRANO = [np.repeat(_r.integers(3, 8, (HH, WW, 1), np.uint8), 3, 2) for _ in range(4)]; GR0 = np.full((HH, WW, 3), 5, np.uint8)

def _trozo(v, a, b, out):
    cv2.setNumThreads(1)
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{WW}x{HH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','22','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-threads','1',out], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(np.ascontiguousarray(v.frame(f/FPS)).data)
    p.stdin.close(); assert p.wait() == 0
def render(v, out, tmp):
    import sonido
    os.makedirs(tmp, exist_ok=True); n = int(round(v.dur*FPS)); k = os.cpu_count() or 4; cortes = [n*i//k for i in range(k+1)]
    ps = [Process(target=_trozo, args=(v, cortes[i], cortes[i+1], f'{tmp}/{i}.mp4')) for i in range(k)]; [p.start() for p in ps]
    sonido.mezcla(v, f'{tmp}/a.wav'); [p.join() for p in ps]; assert all(p.exitcode == 0 for p in ps)
    open(f'{tmp}/l.txt', 'w').write(''.join(f"file '{tmp}/{i}.mp4'\n" for i in range(k)))
    subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-i',f'{tmp}/a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out])
