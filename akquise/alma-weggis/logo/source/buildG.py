from geo import *
from buildF import arches, svg, TILE
def silhouette(xl,w,sw,base,ay):
    c=[xl+sw/2, xl+w/2, xl+w-sw/2]; r=(c[1]-c[0])/2; p=rect(xl,ay,w,base-ay)
    for i in range(2):
        mx=(c[i]+c[i+1])/2; R=r+sw/2
        p=U(p,P(f"M{mx-R} {ay} A{R} {R} 0 0 1 {mx+R} {ay} Z"))
    return p
def make(name, sw=26, w=184, base=132, ay=116, gap=12, sq=0.55, lines=(10,8,6), lgap=8, tile=True, cy=0):
    xl=128-w/2
    m,r=arches(xl,w,sw,base,ay)
    sil=silhouette(xl,w,sw,base,ay)
    refl=transform(sil,(1,0,0,-sq,0,base+gap+sq*base))
    B=pathops.Path(); y=base+gap
    for h in lines: B=U(B,rect(0,y,256,h)); y+=h+lgap
    refl=I(refl,B)
    shape=transform(U(m,refl),(1,0,0,1,0,cy))
    if tile: shape=D(P(TILE),shape)
    open(f'{name}-symbol.svg','w').write(svg((256,256),f'<path fill="#000" d="{d(shape)}"/>',f'alma – {name}'))
    return shape
if __name__=='__main__':
    make('G1', cy=6)
    make('G2', sw=30, w=176, base=136, ay=120, sq=0.7, lines=(12,10,8,6), lgap=8, cy=-4)
    make('G3', sw=26, w=192, base=132, ay=112, sq=0.6, lines=(10,8,6), tile=False, cy=6)
