"""Música original (phonk lento + piano triste) y efectos, todo sintetizado: sin derechos de terceros."""
import numpy as np, random, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
def t_(d): return np.arange(int(d*SR))/SR
def filt(x, f, k='low', o=2): return sosfilt(butter(o, np.array(f)/(SR/2), k, output='sos'), x)
def hz(m): return 440*2**((m-69)/12)
def env(n, a, d): t = np.arange(n)/SR; return np.minimum(t/a, 1)*np.exp(-np.maximum(t-a, 0)/d)
RNG = np.random.default_rng(3)
def ruido(d): return RNG.standard_normal(int(d*SR))
def piano(m, d=2.6, v=1.):
    t = t_(d); f = hz(m); x = sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t+h)*a*np.exp(-t*(1.1+h*.75)) for h, a in ((1,1),(2,.42),(3,.2),(4,.1),(5,.05)))
    x += filt(ruido(d), 900)*np.exp(-t*60)*.5; x *= np.minimum(t/.006, 1)*np.minimum((d-t)/.1, 1); return x*v*.3
def campana(m, d=.55, v=1.):   # cencerro phonk
    t = t_(d); f = hz(m); x = np.sign(np.sin(2*np.pi*f*t))*.5+np.sign(np.sin(2*np.pi*f*1.504*t))*.33
    return np.tanh(filt(x, [f*.8, min(f*6, 9000)], 'band')*env(len(t), .002, d*.28)*2.2)*v*.27
def colchon(ms, d, v=1., corte=700):
    t = t_(d); x = sum(2*((hz(m)*q*t+p) % 1)-1 for m in ms for q, p in ((.996,.1),(1.004,.6),(.5,.3)))
    return filt(x, corte)*np.minimum(t/.5, 1)*np.minimum((d-t)/.4, 1)*v*.05
def b808(m, d, v=1., m2=None):
    t = t_(d); f = np.full(len(t), hz(m)); 
    if m2: f = hz(m)*(hz(m2)/hz(m))**np.clip((t-d*.55)/(d*.25), 0, 1)
    f = f*(1+1.6*np.exp(-t*45)); x = np.sin(2*np.pi*np.cumsum(f)/SR); x = np.tanh(x*3.0)*.7+np.sin(2*np.pi*np.cumsum(f)/SR)*.4
    return filt(x, 1500)*np.minimum(t/.003, 1)*np.minimum((d-t)/.04, 1)*np.exp(-t*.9)*v*.55
def bombo(v=1.): t = t_(.4); return np.tanh(np.sin(2*np.pi*(46*t+11*(1-np.exp(-t*32))))*2.2)*np.exp(-t*10)*v*.8
def palma(v=1.): t = t_(.35); e = np.exp(-t*17)+.7*np.exp(-((t-.012)*240)**2)+.6*np.exp(-((t-.026)*240)**2); return filt(ruido(.35), [900,6500], 'band')*e*v*.42
def hat(v=1., d=.05): t = t_(d*3); return filt(ruido(d*3), 7500, 'high')*np.exp(-t/d*2)*v*.17

def fx(n):
    n, _, a = n.partition(':')
    if n == 'pop': t = t_(.09); return np.sin(2*np.pi*(420*t+1900*t*t))*np.exp(-t*42)*.5
    if n == 'whoosh': t = t_(.5); x = ruido(.5); return (filt(x, 700)*(1-t/.5)+filt(x, [800,3500], 'band')*t/.5)*np.exp(-((t-.2)*8)**2)*.9
    if n == 'golpe': t = t_(1.3); return np.tanh((np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*25))))*np.exp(-t*3.4)+filt(ruido(1.3), 500)*np.exp(-t*12)*1.2)*2)*.8
    if n == 'pum': t = t_(.3); return (np.sin(2*np.pi*(75*t+4*(1-np.exp(-t*40))))+filt(ruido(.3), 1400)*1.1)*np.exp(-t*16)*.7
    if n == 'paso': t = t_(.12); return filt(ruido(.12), 480)*np.exp(-t*38)*1.4
    if n == 'pala': t = t_(.3); return (filt(ruido(.3), [500,3800], 'band')*np.exp(-t*15)+np.sin(2*np.pi*1450*t)*np.exp(-t*28)*.12+np.sin(2*np.pi*80*t)*np.exp(-t*20)*.6)*.75
    if n == 'gota': t = t_(.5); return np.sin(2*np.pi*(700*t+900*t*t))*np.exp(-t*16)*.4
    if n == 'latido': 
        o = np.zeros(int(.8*SR)); k = bombo(.8)*1.; k = filt(k, 160); o[:len(k)] += k; i = int(.24*SR); o[i:i+len(k)] += k*.7; return o
    if n == 'vibra': t = t_(.95); return np.tanh(np.sin(2*np.pi*155*t)*3)*filt(np.ones(len(t)), 9)*((t % .5) < .36)*.16
    if n == 'puerta': t = t_(.9); return np.sin(2*np.pi*(150*t+35*np.sin(t*9)))*filt(ruido(.9), 30)*6*np.sin(np.pi*t/.9)*.3+filt(ruido(.9), 700)*np.exp(-((t-.05)*30)**2)*.8
    if n == 'cristal' : t = t_(1.6); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f, d in ((1318,3),(1975,4),(2637,5),(3951,7)))*.13
    if n == 'publico': d = 5.; t = t_(d); return filt(ruido(d), [380,2300], 'band')*np.minimum(t/.5,1)*np.exp(-t*.42)*(1+.3*np.sin(t*21)*np.sin(t*3))*.5
    if n == 'agua': d = 5.; t = t_(d); return filt(ruido(d), [250,5200], 'band')*np.minimum(t/.12,1)*np.exp(-t*.45)*.55
    if n == 'crujido': t = t_(.35); return filt(ruido(.35)*(RNG.random(int(.35*SR)) < .02), [600,6000], 'band')*np.exp(-t*7)*5
    if n == 'rebobina': d = 1.3; t = t_(d); return (np.sin(2*np.pi*(300*t+900*t**2+130*np.sin(t*60)))*.28+filt(ruido(d), [1500,7000], 'band')*.35)*np.minimum(t/.05,1)*np.minimum((d-t)/.05,1)
    if n == 'subida': d = float(a or 1.5); t = t_(d); x = ruido(d); return (filt(x, [900,5000], 'band')*(t/d)**2.5*.6+np.sin(2*np.pi*(120*t+260*t*t/d))*(t/d)**2*.14)
    if n == 'lluvia': d = float(a); t = t_(d); return (filt(ruido(d), [900,7000], 'band')*.13+filt(ruido(d), 380)*.2)*np.minimum(t/.2,1)*np.minimum((d-t)/.2,1)
    if n == 'multitud_risa':
        d = 1.7; t = t_(d); x = np.zeros(len(t))
        for i in range(7): f = 150+i*37; x += filt(np.sign(np.sin(2*np.pi*f*(t+.012*np.sin(t*7+i)))), [500+i*60, 1500+i*90], 'band')*np.clip(np.sin(2*np.pi*(4.6+i*.23)*t+i), 0, 1)**2
        return x*np.minimum(t/.1,1)*np.minimum((d-t)/.5,1)*.05
    raise KeyError(n)

ACORDES = [[-4,0,3],[-2,2,5],[0,3,7],[0,3,7]]      # VI VII i i, un acorde por compás corto
def melodia(seed):
    r = random.Random(seed); esc = [0,2,3,5,7,8,10,12]; m = []; i = 4
    for _ in range(4):
        fr = []
        for p in ((0, 3, 6) if _ % 2 == 0 else (0, 3, 5, 6)):   # síncopa 3-3-2
            i = max(0, min(7, i+r.choice((-2,-1,-1,1,1,2)))); fr.append((p, esc[i]))
        m.append(fr)
    return m
def suma(b, x, t, g=1., pan=0.):
    i = int(t*SR)
    if i < 0 or i >= len(b): return
    x = x[:len(b)-i]; b[i:i+len(x), 0] += x*g*(1-max(0, pan)); b[i:i+len(x), 1] += x*g*(1+min(0, pan))
def musica(dur, plan, seed=1, tono=45, bpm=74):
    """plan: [(t0, seccion)] con seccion en triste|tension|silencio|base|drop|final"""
    b = np.zeros((int(dur*SR)+SR*3, 2)); mel = melodia(seed); neg = 60/bpm; comp = 4*neg; pl = plan+[(dur, 'fin')]
    duck = np.ones(len(b))
    for (a, sec), (z, _) in zip(pl, pl[1:]):
        n = 0; t = a
        while t < z-.05:
            L = min(comp, z-t); ac = ACORDES[n % 4]; root = tono+ac[0]
            def nota(x, q, g=1., pan=0.):
                if q < L-.02: suma(b, x if t+q+len(x)/SR < z+.5 else x[:int((z+.5-t-q)*SR)]*np.linspace(1, 0, len(x[:int((z+.5-t-q)*SR)]))**.5, t+q, g, pan)
            if sec in ('triste', 'final'):
                suma(b, colchon([tono+12+k for k in ac], L+.35, 1., 520), t, .8)
                nota(piano(root), 0, .8)
                if sec == 'triste':
                    nota(filt(b808(root-12, min(comp, L)*.95, .75), 260), 0, .8)
                    for q, w in ((0, .8), (1.5, .5), (3, .6)): nota(filt(bombo(w), 200), q*neg, .8)
                    nota(filt(palma(.5), 1500), 2*neg, .5)
                for p, m in mel[n % 4]: nota(piano(tono+24+m), p*neg/2, .72, .2)
                for j, k in enumerate(ac): nota(piano(tono+12+k), (j+1)*neg*.5, .32, -.3)
            if sec == 'tension':
                suma(b, colchon([tono+k for k in ac]+[tono+12+ac[1]], L+.3, 1.3, 420), t, 1.1); nota(b808(root-12, min(comp, L), .55), 0, .7)
                for q in range(4): nota(filt(bombo(.7), 170), q*neg, .8)
                for p, m in mel[n % 4][::2]: nota(piano(tono+24+m), p*neg/2, .6)
            if sec in ('drop', 'base'):
                g = 1. if sec == 'drop' else .62
                nx = tono+ACORDES[(n+1) % 4][0]-12
                nota(b808(root-12, 1.5*neg, g), 0); nota(b808(root-12, .9*neg, g*.9), 1.5*neg); nota(b808(root-12, 1.4*neg, g, nx), 2.5*neg)
                for q in (0, 1.5, 2.5, 3.25):
                    nota(bombo(g), q*neg); i = int((t+q*neg)*SR); w = int(.22*SR)
                    if q < L/neg: duck[i:i+w] = np.minimum(duck[i:i+w], np.linspace(.45, 1, w)[:len(duck[i:i+w])])
                nota(palma(g*1.15), 2*neg, 1.)
                if sec == 'drop':
                    for q in np.arange(0, 4, .5): nota(hat(1. if q % 1 else .6), q*neg, 1, .25)
                    for q in ((3., 3.25, 3.5, 3.667, 3.833) if n % 2 else ()): nota(hat(.7), q*neg, 1, -.3)
                    for p, m in mel[n % 4]: nota(campana(tono+24+m), p*neg/2, 1., .15); nota(campana(tono+36+m, .3, .4), p*neg/2+neg*.375, .7, -.4)
                    suma(b, colchon([tono+12+k for k in ac], L+.3, 1.5, 1500), t)
                    for p, m in mel[n % 4][::2]: nota(piano(tono+36+m), p*neg/2, .5, -.2)
                else:
                    for p, m in mel[n % 4]: nota(piano(tono+24+m), p*neg/2, .75)
                    suma(b, colchon([tono+12+k for k in ac], L+.3, 1.2, 650), t)
            t += comp; n += 1
    return b*duck[:, None]
def reverb(b, d=2.2, m=.22):
    n = int(d*SR); t = np.arange(n)/SR; r = np.random.default_rng(8); o = b.copy()
    for ch in (0, 1): ir = filt(r.standard_normal(n), [250,4200], 'band')*np.exp(-t*3.2/d*1.4); ir /= np.sqrt((ir**2).sum()); o[:, ch] += fftconvolve(b[:, ch], ir)[:len(b)]*m
    return o
def mezcla(v, out):
    m = v.musica; b = reverb(musica(v.dur, m['plan'], m.get('seed', 1), m.get('tono', 45), m.get('bpm', 74)), m=.3)
    vol = dict(triste=.5, tension=.6, base=.68, silencio=.5, drop=1.25, final=.6); pl = m['plan']   # el golpe tiene que notarse
    b *= np.interp(np.arange(len(b))/SR, sum([[max(0, t-.03), t+.03] for t, _ in pl], []), sum([[vol[pl[max(0, i-1)][1]], vol[q]] for i, (_, q) in enumerate(pl)], []))[:, None]
    r = np.random.default_rng(4); b[:, 0] += filt(r.standard_normal(len(b))*(r.random(len(b)) < .0004), 5000)*.35; b[:, 1] = b[:, 1]+(b[:, 0]*0)
    s = np.zeros_like(b)
    for i, (t, n, g) in enumerate(v.eventos()): suma(s, fx(n), t, g*.8, ((i*37) % 7-3)*.06)
    b = b+reverb(s, 1.2, .14); n = int(v.dur*SR); b = b[:n]
    for a, z in m.get('mudo', []): i, j = int(a*SR), int(z*SR); w = int(.06*SR); e = np.zeros(j-i); e[:w] = np.linspace(1,0,w); b[i:j] = b[i:j]*e[:, None]+(reverb(s, 1.2, .14)[i:j])*(1-e[:, None])
    f = int(.05*SR); b[:f] *= np.linspace(0,1,f)[:, None]; b[-f:] *= np.linspace(1,0,f)[:, None]
    b = np.tanh(b*1.25)/1.02; b *= .84/np.abs(b).max()
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype('<i2').tobytes())
