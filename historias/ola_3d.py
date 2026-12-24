"""ROW ANYWAY (3D): todos huyen de la ola; un niño con miedo rema igual. Al pasar, levanta su luz. Imagen 3D en motor3d/ola.js"""
import os, json, math, numpy as np, cv2, cairo
from motor import WW, HH, CANAL, VIG, GRANO, GR0, FPS
from figuras import ramp, clamp, ease_out_back
D = 33.65; DIR = os.environ.get('F3D','/tmp/claude-0/s/987446995580/scratchpad/hd3')
# (desde, hasta, quién, texto, dx, dy, tamaño)
VIN = [(.55,3.3,'o0','TURN BACK!',190,-330,76),(3.95,6.0,'o0','No one gets\npast it.',-190,-330,70),(6.55,8.55,'kid','Someone has\nto be first.',30,-560,74),(19.15,20.2,'kid','Again.',0,-440,92),
       (27.6,29.9,'kid',"I'm scared.",40,-600,82),(31.35,33.2,'kid',"I'll row anyway.",-60,-560,84),(48.3,50.6,'kid','I made it!',20,-430,88),(53.9,57,'f0','We followed\nyour light.',-150,-330,86)]
def globo(c, s, hx, hy, dx, dy, z, k):
    ls = s.split('\n'); c.select_font_face('Inter ExtraBold',0,1); c.set_font_size(z); e = [c.text_extents(l) for l in ls]; w = max(q.x_advance for q in e)+74; h = len(ls)*z*1.14+50; x = min(max(hx+dx,w/2+36),WW-w/2-36); y = max(hy+dy,250+h/2); tx, ty = hx, max(y+h/2+34,hy-70)
    c.save(); c.translate(tx,ty); c.scale(k,k); c.translate(-tx,-ty)
    def forma():
        r = min(58,h/2); c.new_path(); c.arc(x+w/2-r,y-h/2+r,r,-math.pi/2,0); c.arc(x+w/2-r,y+h/2-r,r,0,math.pi/2); bx = min(max(tx,x-w/2+r+34),x+w/2-r-34); c.line_to(bx+30,y+h/2); c.line_to(bx+(tx-bx)*.8,min(ty,y+h/2+95)); c.line_to(bx-30,y+h/2); c.arc(x-w/2+r,y+h/2-r,r,math.pi/2,math.pi); c.arc(x-w/2+r,y-h/2+r,r,math.pi,1.5*math.pi); c.close_path()
    c.set_line_join(1); c.save(); c.translate(6,10); forma(); c.set_source_rgba(0,0,0,.30); c.fill(); c.restore(); forma(); c.set_source_rgb(1,1,.985); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(.06,.07,.10); c.stroke()
    for i, l in enumerate(ls): c.move_to(x-e[i].width/2-e[i].x_bearing,y-h/2+25+z*.90+i*z*1.14); c.show_text(l)
    c.restore()
G = np.arange(256)/255.; LUT = np.clip((G+.16*(G-.5)*4*G*(1-G)*1.6)*1.03,0,1); LUT = (LUT*255).astype(np.uint8)
class V3:
    slug = '19_ola_3d'; dur = 56.4
    meta = dict(titulo='Everyone Turned Back. He Kept Rowing 🌊',descripcion='He was scared too. He rowed anyway.\n\nSomeone is waiting to see you make it.\n\n#shorts #motivation #nevergiveup #animation #3danimation',etiquetas=['motivation','never give up','courage','fear','3d animation','inspirational story','mindset','animated short'],comentario='What wave are you facing right now? 👇')
    musica = dict(seed=171,tono=45,bpm=110,plan=[(0,'base'),(10.,'base'),(24.8,'silencio'),(D,'drop'),(56.3,'final')],mudo=[(D-.4,D)],continua=True)
    def eventos(s):
        r = [(.1,'whoosh',.8),(.6,'pop',.5),(3.95,'pop',.5),(6.55,'pop',.5),(.05,'lluvia:23',.30),(16.7,'whoosh',.8),(18.05,'agua',1.),(18.1,'golpe',.6),(19.15,'pop',.6),(23.0,'cristal',.5),(23.05,'whoosh',1.),(24.35,'agua',1.2),(24.4,'pum',.9),(27.6,'pop',.4),(31.35,'pop',.5),(31.0,'cristal',.6),(32.2,'subida:1.3',.9),(D,'golpe',1.4),(36.25,'crujido',.7),(39.75,'crujido',.8),(41.9,'subida:1.2',.8),(43.2,'golpe',1.2),(43.25,'agua',1.1),(43.4,'whoosh',.8),(45.85,'agua',1.3),(45.9,'pum',.8),(48.3,'pop',.6),(52.,'cristal',.8),(53.9,'pop',.7),(54.,'cristal',.7)]
        r += [(8.9+k*1.36,'agua',.35) for k in range(4)]+[(26.2+k*1.05,'latido',1.1) for k in range(6)]+[(D+.4+k*.75,'agua',.45) for k in range(12)]; return sorted(r)
    def frame(s, T):
        i = min(int(round(T*FPS)),int(s.dur*FPS)-1); b = cv2.imread(f'{DIR}/{i:05d}.jpg'); t = i/FPS; J = json.load(open(f'{DIR}/{i:05d}.json'))
        if b.shape[1] != WW: b = cv2.resize(b,(WW,HH),interpolation=cv2.INTER_CUBIC)
        b = cv2.LUT(b,LUT); q = cv2.resize(b,(WW//6,HH//6),interpolation=cv2.INTER_AREA).astype(np.float32); g = np.clip(q-172,0,255)*.60; g = cv2.GaussianBlur(g,(0,0),4)+cv2.GaussianBlur(g,(0,0),16)*.7; b = cv2.add(b,np.clip(cv2.resize(g,(WW,HH)),0,255).astype(np.uint8)); v = (VIG.astype(np.float32)*.6+255*.4).astype(np.uint8); b = cv2.multiply(b,v,scale=1/255.)
        if t < .25: b = (b*(.4+.6*t/.25)).astype(np.uint8)
        im = np.zeros((HH,WW,4),np.uint8); im[...,:3] = b; im[...,3] = 255; im = np.ascontiguousarray(im); sf = cairo.ImageSurface.create_for_data(im,cairo.FORMAT_RGB24,WW,HH); c = cairo.Context(sf)
        for a, z, w, tx, dx, dy, sz in VIN:
            if a <= t < z: k = ease_out_back((t-a+.03)/.28)*(1-ramp(t,z-.16,z)) if z < 56.4 else ease_out_back((t-a+.03)/.28); h = J[w]; k > .02 and globo(c,tx,h[0]*WW,h[1]*HH,dx,dy,sz,k)
        c.select_font_face('DejaVu Sans Mono',0,1); c.set_font_size(25); e = c.text_extents(CANAL); c.move_to(540-e.width/2,1560); c.set_source_rgba(1,1,1,.34); c.show_text(CANAL); sf.flush(); im[...,:3] = cv2.subtract(cv2.add(im[...,:3],GRANO[i%4]),GR0); return im
def video(): return V3()
