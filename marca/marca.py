import sys,os; R=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[R+'/../motor']
from motor import *
def pulso(c,x0,x1,y,h,w):
    m=(x0+x1)/2; c.set_line_cap(1); c.set_line_join(1); c.set_line_width(w); c.set_source_rgb(*hexc('#e0322d')); c.move_to(x0,y)
    for dx,dy in ((-1.2,0),(-.9,-.25),(-.6,0),(-.35,.35),(0,-1),(.35,.7),(.6,0)): c.line_to(m+dx*h,y+dy*h)
    c.line_to(x1,y); c.stroke()
def fondo_(c,w,h,x,y,r):
    c.set_source_rgb(.015,.015,.025); c.paint(); g=cairo.RadialGradient(x,y,10,x,y,r); g.add_color_stop_rgba(0,1,.65,.3,.42); g.add_color_stop_rgba(1,1,.5,.2,0); c.set_source(g); c.paint()
def par(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); LOOKS['alma']={**LOOKS['boxer'],'guante':None,'short':None,'hands':LOOKS['boxer']['skin']}
    Actor('alma',352,y=0,face=-1,pose=dict(base='pull',hip=.84,lean=48,hf=(165,238))).draw(c,0)
    Actor('alma',-150,y=0,scale=.66,pose=dict(base='sit',hip=.12,lean=-14,head=-16,hf=(262,-100),hb=(-90,250),ff=(330,0),fb=(270,0))).draw(c,0); c.restore()
s=cairo.ImageSurface(cairo.FORMAT_RGB24,800,800); c=cairo.Context(s); fondo_(c,800,800,400,330,430); par(c,360,515,.52); pulso(c,90,710,552,46,12); E.rotulo(c,'MUTE',400,674,78); E.rotulo(c,'HEARTBEAT',400,738,58,hexc('#e0322d')); s.write_to_png(R+'/logo.png')
s=cairo.ImageSurface(cairo.FORMAT_RGB24,2560,1440); c=cairo.Context(s); fondo_(c,2560,1440,1280,700,900); par(c,770,865,.36)
E.rotulo(c,'MUTE HEARTBEAT',1450,715,96); E.rotulo(c,'Stories you feel without a voice.',1450,785,42,(.8,.78,.72),fam='Inter'); pulso(c,560,2000,880,42,8); s.write_to_png(R+'/banner.png')
