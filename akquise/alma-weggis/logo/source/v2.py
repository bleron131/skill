from geo import *
import math
F='../fonts/'
TERRA='#B4532A'; LAKE='#24506B'; CREAM='#F6EFE4'; INK='#1F2A30'
TILE="M44 16 H212 A28 28 0 0 1 240 44 V212 A28 28 0 0 1 212 240 H44 A28 28 0 0 1 16 212 V44 A28 28 0 0 1 44 16 Z"
def svg(w,h,body,title='alma by Paulo Pinto – Logo'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title>{body}</svg>\n'
def mark(sw=26, w=192, base=132, ay=112, drop=9):
    xl=128-w/2; c=[xl+sw/2, xl+w/2, xl+w-sw/2]; r=(c[1]-c[0])/2
    p=pathops.Path(); sil=rect(xl,ay,w,base-ay)
    for cx in c: p=U(p,rect(cx-sw/2, ay, sw, base-ay))
    for i in range(2):
        mx=(c[i]+c[i+1])/2; R=r+sw/2; ri=r-sw/2
        k = drop if i==0 else 0          # left dome lower (Rigi profile rises to the right)
        Ry=R-k; riy=ri-k
        p=U(p,P(f"M{mx-R} {ay} A{R} {Ry} 0 0 1 {mx+R} {ay} H{mx+ri} A{ri} {riy} 0 0 0 {mx-ri} {ay} Z"))
        sil=U(sil,P(f"M{mx-R} {ay} A{R} {Ry} 0 0 1 {mx+R} {ay} Z"))
    return p, sil, xl, w
def wave_band(x0,x1,y,h,A,lam,phase=0,step=None):
    step=step or lam/8
    n=int(math.ceil((x1-x0)/step)); xs=[x0+i*(x1-x0)/n for i in range(n+1)]
    f=lambda x: y+A*math.sin(2*math.pi*(x-x0)/lam+phase)
    top=[(x,f(x)) for x in xs]; bot=[(x,f(x)+h) for x in reversed(xs)]
    def cr(pts):  # catmull-rom -> cubic
        s=f"{pts[0][0]:.2f} {pts[0][1]:.2f}"; out=""
        for i in range(len(pts)-1):
            p0=pts[max(i-1,0)]; p1=pts[i]; p2=pts[i+1]; p3=pts[min(i+2,len(pts)-1)]
            c1=(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
            out+=f" C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}"
        return s,out
    s1,o1=cr(top); s2,o2=cr(bot)
    return P(f"M{s1}{o1} L{s2}{o2} Z")
def parts(sw=26, base=132, gap=16, lines=((12,0),(10,10)), A=3, sq=0.62, cy=4, drop=9, clip=True):
    m,sil,xl,w=mark(sw=sw,base=base,drop=drop)
    lam=w/2
    refl=transform(sil,(1,0,0,-sq,0,base+gap+sq*base-4))
    lake=pathops.Path(); y=base+gap
    for i,(h,g) in enumerate(lines):
        y+=g; inset=0 if i==0 else 22
        band=wave_band(xl-8,xl+w+8,y,h,A,lam,phase=math.pi/2)
        lake=U(lake,I(band,rect(xl+inset,0,w-2*inset,256))); y+=h
    t=(1,0,0,1,0,cy)
    return transform(m,t), transform(lake,t)
mtn,lake=parts()
def body(c1,c2,t=(1,0,0,1,0,0),M=None,Lk=None):
    M=M or mtn; Lk=Lk or lake
    return f'<path fill="{c1}" d="{d(transform(M,t))}"/><path fill="{c2}" d="{d(transform(Lk,t))}"/>'
import os; os.makedirs('out2',exist_ok=True)
for n,(a,b) in {'color':(TERRA,LAKE),'black':('#000','#000'),'white':('#fff','#fff'),'mono-blue':(LAKE,LAKE)}.items():
    open(f'out2/alma-symbol-{n}.svg','w').write(svg(256,256,body(a,b)))
# small cuts
mS,lS=parts(sw=36,gap=18,lines=((16,0),),A=2.5,sq=0.9)
open('out2/alma-symbol-small.svg','w').write(svg(256,256,body(TERRA,LAKE,M=mS,Lk=lS)))
mXS,_=parts(sw=36)
_b=bounds(mXS); _k=200/(_b[2]-_b[0]); 
open('out2/alma-symbol-favicon16.svg','w').write(svg(256,256,f'<path fill="{TERRA}" d="{d(transform(mXS,(_k,0,0,_k,128-(_b[0]+_b[2])/2*_k,128-(_b[1]+_b[3])/2*_k)))}"/>'))
# app icon
_b=bounds(U(mtn,lake)); _k=0.76; _t=(_k,0,0,_k,128-(_b[0]+_b[2])/2*_k,126-(_b[1]+_b[3])/2*_k)
open('out2/alma-appicon.svg','w').write(svg(256,256,f'<path fill="{LAKE}" d="{d(P(TILE))}"/>'+body(CREAM,CREAM,_t)))
# horizontal lockup
x0,y0,x1,y1=bounds(U(mtn,lake)); S=170/(y1-y0); st=(S,0,0,S,24-x0*S,43-y0*S)
horizon=(132+4-y0)*S+43
word,_=text(F+'Fraunces-144-600.ttf','alma',150,0,0,-1); wb=bounds(word)
sx=24+(x1-x0)*S+72
word=transform(word,(1,0,0,1,sx-wb[0],horizon))
sub,_=text(F+'Outfit-500.ttf','BY PAULO PINTO',30,0,0,5.4)
sub=transform(sub,(1,0,0,1,sx+4,horizon+50))
W=int(max(bounds(word)[2],bounds(sub)[2])+28)
def lockH(a,b,c,e): return body(a,b,st)+f'<path fill="{c}" d="{d(word)}"/><path fill="{e}" d="{d(sub)}"/>'
for n,cols in {'color':(TERRA,LAKE,INK,LAKE),'black':('#000',)*4,'white':('#fff',)*4}.items():
    open(f'out2/alma-logo-horizontal-{n}.svg','w').write(svg(W,256,lockH(*cols)))
# stacked lockup (primary)
k=1.15; sb=bounds(U(mtn,lake)); ssym=(k,0,0,k,220-(sb[0]+sb[2])/2*k,24-sb[1]*k)
symbottom=24+(sb[3]-sb[1])*k
word2,_=text(F+'Fraunces-144-600.ttf','alma',128,0,0,-1); b2=bounds(word2)
word2=transform(word2,(1,0,0,1,220-(b2[0]+b2[2])/2,symbottom+40-b2[1]))
wb2=bounds(word2)
sub2,_=text(F+'Outfit-500.ttf','BY PAULO PINTO · WEGGIS',21,0,0,4.6); b3=bounds(sub2)
sub2=transform(sub2,(1,0,0,1,220-(b3[0]+b3[2])/2,wb2[3]+36-b3[1]))
H=int(bounds(sub2)[3]+24)
def lockS(a,b,c,e): return body(a,b,ssym)+f'<path fill="{c}" d="{d(word2)}"/><path fill="{e}" d="{d(sub2)}"/>'
for n,cols in {'color':(TERRA,LAKE,INK,LAKE),'black':('#000',)*4,'white':('#fff',)*4}.items():
    open(f'out2/alma-logo-stacked-{n}.svg','w').write(svg(440,H,lockS(*cols)))
print(W,H)
