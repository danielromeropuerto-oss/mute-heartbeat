#!/usr/bin/env python3
"""python3 crear.py no_me_hacen_falta [--idioma en] [--hoja]   (--hoja: solo una lámina de fotogramas para revisar)"""
import sys, os, argparse, json, importlib, tempfile
R = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [R+'/motor', R+'/historias']
p = argparse.ArgumentParser(); p.add_argument('historia'); p.add_argument('--idioma', default='en'); p.add_argument('--hoja', action='store_true'); p.add_argument('--desde', type=float, default=0); p.add_argument('--hasta', type=float, default=999); p.add_argument('--paso', type=float, default=1.)
p.add_argument('--sin-texto', action='store_true'); p.add_argument('--salida'); a = p.parse_args(); os.environ['IDIOMA'] = a.idioma; os.environ['SIN_TEXTO'] = str(int(a.sin_texto))
import motor; v = importlib.import_module(a.historia).video()
if a.hoja:
    import numpy as np, cv2; from concurrent.futures import ProcessPoolExecutor
    ts = list(np.arange(a.desde, min(a.hasta, v.dur), a.paso))
    global f
    def f(t): im = cv2.resize(v.frame(t)[..., :3], (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(im, '%.1f' % t, (8, 24), 0, .7, (0,255,255), 2); return im
    with ProcessPoolExecutor(4) as ex: ims = list(ex.map(f, ts))
    while len(ims) % 8: ims.append(ims[0]*0)
    cv2.imwrite(a.salida or 'hoja.png', np.vstack([np.hstack(ims[i:i+8]) for i in range(0, len(ims), 8)])); print('dur', v.dur)
else:
    o = a.salida or f'{R}/videos/{v.slug}_{'sin_texto' if a.sin_texto else a.idioma}.mp4'
    with tempfile.TemporaryDirectory() as d: motor.render(v, o, d)
    json.dump(v.meta, open(o[:-4]+'.json', 'w'), ensure_ascii=False, indent=1); print(o, '%.1fs' % v.dur)
