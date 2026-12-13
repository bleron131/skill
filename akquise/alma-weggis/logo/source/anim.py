import sys, math, subprocess, io
import cairosvg
import v2
from v2 import *
FPS=30; DUR=6.0; N=int(FPS*DUR)
def ease_out(t): t=max(0,min(1,t)); return 1-(1-t)**3
def ease_io(t): t=max(0,min(1,t)); return 3*t*t-2*t*t*t
def seg(t,a,b): return (t-a)/(b-a)
mtn0,_sil,xl,w=mark()
base=132; cy=4; horizon=base+cy   # arches stand on y=136 (symbol coords)
lines=((12,0),(10,10)); gap=16; A=3; lam=w/2
def lake_at(phase, reveal1, reveal2):
    out=pathops.Path(); y=base+gap
    for i,((h,g),rv) in enumerate(zip(lines,(reveal1,reveal2))):
        y+=g; inset=0 if i==0 else 22
        if rv>0.001:
            band=wave_band(xl-40,xl+w+40,y,h,A,lam,phase=math.pi/2+phase*(1 if i==0 else -1))
            full=w-2*inset; vis=full*rv
            out=U(out,I(band,rect(128-vis/2,0,vis,256)))
        y+=h
    return transform(out,(1,0,0,1,0,cy))
def mtn_at(rise):
    off=(1-rise)*130
    m=transform(mtn0,(1,0,0,1,0,cy+off))
    return I(m,rect(0,-100,256,horizon+100))   # clipped at the horizon: rises out of the lake
def frame(t, Wd, Hd, scale, ox, oy):
    k=1.15*scale
    sb=bounds(U(v2.mtn,v2.lake))
    T=(k,0,0,k,ox+(220-(sb[0]+sb[2])/2*1.15)*scale, oy+(24-sb[1]*1.15)*scale)
    ph=t*2*math.pi*0.45
    r1=ease_out(seg(t,0.15,1.15)); r2=ease_out(seg(t,0.35,1.35))
    rise=ease_out(seg(t,0.9,2.2))
    a_word=ease_io(seg(t,2.0,2.8)); dy_word=(1-ease_out(seg(t,2.0,2.9)))*14
    a_sub=ease_io(seg(t,2.6,3.3))
    lk=lake_at(ph,r1,r2); mt=mtn_at(rise) if rise>0 else pathops.Path()
    Ttxt=lambda dy:f'translate({ox} {oy+dy*scale}) scale({scale})'
    body=(f'<rect width="{Wd}" height="{Hd}" fill="{CREAM}"/>'
          f'<path fill="{TERRA}" d="{d(transform(mt,T))}"/><path fill="{LAKE}" d="{d(transform(lk,T))}"/>'
          f'<g transform="{Ttxt(dy_word)}" opacity="{a_word:.3f}"><path fill="{INK}" d="{d(v2.word2)}"/></g>'
          f'<g transform="{Ttxt(0)}" opacity="{a_sub:.3f}"><path fill="{LAKE}" d="{d(v2.sub2)}"/></g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}" viewBox="0 0 {Wd} {Hd}">{body}</svg>'
def render(out, Wd, Hd, scale):
    ox=(Wd-440*scale)/2; oy=(Hd-v2.H*scale)/2
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-',
        '-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(cairosvg.svg2png(bytestring=frame(i/FPS,Wd,Hd,scale,ox,oy).encode(),output_width=Wd,output_height=Hd))
        if i in (20,45,70,90,179): cairosvg.svg2png(bytestring=frame(i/FPS,Wd,Hd,scale,ox,oy).encode(),write_to=f'renders/f{Wd}x{Hd}-{i:03d}.png',output_width=Wd//3,output_height=Hd//3)
    p.stdin.close(); p.wait()
if __name__=='__main__':
    render('renders/alma-animation-1080x1080.mp4',1080,1080,1.9)
    render('renders/alma-animation-1080x1920.mp4',1080,1920,2.1)
