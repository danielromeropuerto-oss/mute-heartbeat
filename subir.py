#!/usr/bin/env python3
"""Sube un vídeo a YouTube. Por defecto PRIVADO. Necesita YT_CLIENT_ID, YT_CLIENT_SECRET y YT_REFRESH_TOKEN (permiso youtube.upload).
python3 subir.py videos/SEED.mp4 [--publicar 2027-01-05T18:00:00Z]"""
import sys, os, json, argparse, urllib.request as U, urllib.parse as P
p = argparse.ArgumentParser(); p.add_argument('video'); p.add_argument('--publicar'); a = p.parse_args()
faltan = [k for k in ('YT_CLIENT_ID','YT_CLIENT_SECRET','YT_REFRESH_TOKEN') if not os.environ.get(k)]
if faltan: sys.exit('Faltan variables: '+', '.join(faltan))
m = json.load(open('TEXTOS.json'))[os.path.basename(a.video)[:-4]]
tok = json.load(U.urlopen('https://oauth2.googleapis.com/token', P.urlencode(dict(client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'], refresh_token=os.environ['YT_REFRESH_TOKEN'], grant_type='refresh_token')).encode()))['access_token']
st = dict(privacyStatus='private', selfDeclaredMadeForKids=False)
if a.publicar: st['publishAt'] = a.publicar
body = json.dumps(dict(snippet=dict(title=m['titulo'][:100], description=m['descripcion'], tags=m['etiquetas'], categoryId='1', defaultLanguage='en'), status=st)).encode()
r = U.Request('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', body, {'Authorization':'Bearer '+tok,'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Type':'video/mp4','X-Upload-Content-Length':str(os.path.getsize(a.video))})
url = U.urlopen(r).headers['Location']
print('Subido: https://youtube.com/shorts/'+json.load(U.urlopen(U.Request(url, open(a.video,'rb').read(), {'Content-Type':'video/mp4'}, method='PUT')))['id'])
