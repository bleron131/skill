from geo import *
from buildF import arches, TILE
from buildG import silhouette
F='../fonts/'
TERRA='#B4532A'; LAKE='#24506B'; CREAM='#F6EFE4'; INK='#1F2A30'
def svg(w,h,body,title='alma by Paulo Pinto – Logo'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title>{body}</svg>\n'
def parts(sw=26, w=192, base=132, ay=112, gap=12, sq=0.6, lines=(10,8,6), lgap=8, cy=6):
    xl=128-w/2
    m,_=arches(xl,w,sw,base,ay); sil=silhouette(xl,w,sw,base,ay)
    refl=transform(sil,(1,0,0,-sq,0,base+gap+sq*base))
    B=pathops.Path(); y=base+gap
    for h in lines: B=U(B,rect(0,y,256,h)); y+=h+lgap
    refl=I(refl,B)
    return transform(m,(1,0,0,1,0,cy)), transform(refl,(1,0,0,1,0,cy))
mtn, lake = parts()
def sym_body(c1,c2,t=(1,0,0,1,0,0)):
    return f'<path fill="{c1}" d="{d(transform(mtn,t))}"/><path fill="{c2}" d="{d(transform(lake,t))}"/>'
# symbol variants
open('out/alma-symbol-color.svg','w').write(svg(256,256,sym_body(TERRA,LAKE)))
open('out/alma-symbol-black.svg','w').write(svg(256,256,sym_body('#000','#000')))
open('out/alma-symbol-white.svg','w').write(svg(256,256,sym_body('#fff','#fff')))
tile=D(P(TILE),U(mtn,lake))
_b=bounds(U(mtn,lake)); _k=0.78; _t=(_k,0,0,_k,128-(_b[0]+_b[2])/2*_k,124-(_b[1]+_b[3])/2*_k)
open('out/alma-appicon.svg','w').write(svg(256,256,f'<path fill="{LAKE}" d="{d(P(TILE))}"/>'+sym_body(CREAM,CREAM,_t)))
open('out/alma-symbol-small.svg','w').write(svg(256,256,sym_body(TERRA,LAKE)))
# --- horizontal lockup: symbol + 'alma' + 'by Paulo Pinto'
x0,y0,x1,y1=bounds(U(mtn,lake))
sh=y1-y0; S=180/sh   # symbol height 180 in a 256-high lockup
st=(S,0,0,S,24-x0*S,38-y0*S)
word,ww=text(F+'Fraunces-144-600.ttf','alma',150,0,0,-1)
wb=bounds(word)
# align: x-height top of wordmark ~ top of arches; baseline to horizon line (base y)
horizon=(132+6-y0)*S+38
sx=24+(x1-x0)*S+34
word=transform(word,(1,0,0,1,sx-wb[0],horizon))
sub,sw_=text(F+'Outfit-500.ttf','BY PAULO PINTO',24,0,0,5.2)
sub=transform(sub,(1,0,0,1,sx+4,horizon+44))
W=int(max(bounds(word)[2],bounds(sub)[2])+28)
def lock(c1,c2,c3,c4):
    return (sym_body(c1,c2,st)+f'<path fill="{c3}" d="{d(word)}"/><path fill="{c4}" d="{d(sub)}"/>')
open('out/alma-logo-horizontal-color.svg','w').write(svg(W,256,lock(TERRA,LAKE,INK,LAKE)))
open('out/alma-logo-horizontal-black.svg','w').write(svg(W,256,lock('#000','#000','#000','#000')))
open('out/alma-logo-horizontal-white.svg','w').write(svg(W,256,lock('#fff','#fff','#fff','#fff')))
# --- stacked lockup
S2=1.0; ssym=(S2,0,0,S2,(400-256)/2,-40)
word2,w2=text(F+'Fraunces-144-600.ttf','alma',120,0,0,-1); b2=bounds(word2)
word2=transform(word2,(1,0,0,1,200-(b2[0]+b2[2])/2,322))
sub2,_=text(F+'Outfit-500.ttf','BY PAULO PINTO · WEGGIS',17,0,0,3.6); b3=bounds(sub2)
sub2=transform(sub2,(1,0,0,1,200-(b3[0]+b3[2])/2,368))
open('out/alma-logo-stacked-color.svg','w').write(svg(400,392,sym_body(TERRA,LAKE,ssym)+f'<path fill="{INK}" d="{d(word2)}"/><path fill="{LAKE}" d="{d(sub2)}"/>'))
print(W)

open('out/alma-logo-stacked-black.svg','w').write(svg(400,392,sym_body('#000','#000',ssym)+f'<path d="{d(word2)}"/><path d="{d(sub2)}"/>'))
mtn_s, lake_s = parts(sw=32, lines=(14,12), lgap=12, sq=0.7)
open('out/alma-symbol-small.svg','w').write(svg(256,256,f'<path fill="{TERRA}" d="{d(mtn_s)}"/><path fill="{LAKE}" d="{d(lake_s)}"/>'))
