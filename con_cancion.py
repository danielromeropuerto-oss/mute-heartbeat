"""python3 con_cancion.py <historia> <video.mp4> <salida.mp4>  – monta una canción CON PERMISO sobre un vídeo ya renderizado (imagen intacta)."""
import os,sys,subprocess,wave,importlib,numpy as np
os.environ.setdefault('SIN_TEXTO','1'); sys.path[:0]=['motor','historias']
import motor,sonido as so
SR=so.SR; MASTER=os.environ.get('CANCION','motor/cancion.npy'); GOLPE=33.65
h,vid,out=sys.argv[1:]; v=importlib.import_module(h).video(); n=int(v.dur*SR)
drop=next(t for t,s in v.musica['plan'] if s=='drop'); m=np.load(MASTER)
i=int(round((GOLPE-drop)*SR)); assert i==0, f'la canción no se toca: el golpe del vídeo debe estar en {GOLPE}, no en {drop}'
assert v.dur<=len(m)/SR; m=m[:n]                                           # canción desde su primer segundo, sin cortes ni bucles
t=np.arange(n)/SR; m/=np.sqrt((m[int((drop+1)*SR):int((drop+8)*SR)]**2).mean())/.2
for a,z in v.musica.get('ahogo',[]):                                          # música "bajo el agua"
    k=np.clip(np.minimum((t-a)/.05,(z-t)/.35),0,1)[:,None]; lo=np.stack([so.filt(m[:,c],260,'low',4) for c in (0,1)],1); m=m*(1-k)+lo*k*.8
if v.musica.get('continua'):                                                 # la música nunca se apaga: sube las partes flojas sin tocar la canción
    h=SR//10; e=np.array([np.sqrt((m[max(0,q-SR//2):q+SR//2]**2).mean())+1e-6 for q in range(0,n,h)]); db=20*np.log10(e); ob=np.where(np.arange(len(e))*h/SR<drop-.25,-17.5,-14.)
    g=np.clip(ob-db,0,16); g=np.convolve(np.pad(g,5,'edge'),np.ones(11)/11,'valid'); m=m*10**(np.interp(np.arange(n),np.arange(len(g))*h,g)/20)[:,None]
s=np.zeros((n+3*SR,2))
for j,(q,name,gg) in enumerate(v.eventos()): so.suma(s,so.fx(name),q,gg*.42,((j*37)%7-3)*.06)
s=so.reverb(s,1.2,.14)[:n]; fin=next((q for q,x in v.musica['plan'] if x=='final'),v.dur)
m*=np.interp(t,[0,fin-.2,fin+.4,v.dur-.35,v.dur],[1,1,.85,.85,0])[:,None]; b=np.tanh((m+s)*1.15); b*=.80/abs(b).max()
f=int(.02*SR); b[:f]*=np.linspace(0,1,f)[:,None]; tmp=out+'.wav'
with wave.open(tmp,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-i',tmp,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',out],check=True); os.remove(tmp)
d=[round(20*np.log10(np.sqrt((b[q:q+SR]**2).mean())+1e-6)) for q in range(0,n-SR,SR)]; mm=[round(20*np.log10(np.sqrt((m[q:q+SR//2]**2).mean())+1e-6)) for q in range(0,n-SR//2,SR//2)]; print('solo música, dB cada .5 s',[int(x) for x in mm]); print(out,'golpe',drop,'dB/s',[int(x) for x in d])
