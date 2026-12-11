from geo import *
def svg(vb, body, title):
    w,h=vb; return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{title}</title>{body}</svg>\n'
TILE="M44 16 H212 A28 28 0 0 1 240 44 V212 A28 28 0 0 1 212 240 H44 A28 28 0 0 1 16 212 V44 A28 28 0 0 1 44 16 Z"
def arches(xl, w, sw, base, ay):
    # monoline m: 3 stems, 2 semicircular arches; stems from base up to ay (arch centre line)
    # stem centre x positions
    c=[xl+sw/2, xl+w/2, xl+w-sw/2]; r=(c[1]-c[0])/2
    p=pathops.Path()
    for cx in c: p=U(p,rect(cx-sw/2, ay, sw, base-ay))
    for i in range(2):
        mx=(c[i]+c[i+1])/2; R=r+sw/2; ri=r-sw/2
        ring=P(f"M{mx-R} {ay} A{R} {R} 0 0 1 {mx+R} {ay} H{mx+ri} A{ri} {ri} 0 0 0 {mx-ri} {ay} Z")
        p=U(p,ring)
    return p, r
def make(name, sw=28, w=176, base=128, ay=100, gap=10, bands=None, tile=True, extra=None):
    xl=128-w/2
    m,r=arches(xl,w,sw,base,ay)
    refl=transform(m,(1,0,0,-1,0,2*base+gap))
    B=pathops.Path()
    for a,b in bands: B=U(B,rect(0,a,256,b-a))
    refl=I(refl,B)
    shape=U(m,refl)
    if tile: shape=D(P(TILE),shape)
    open(f'{name}-symbol.svg','w').write(svg((256,256),f'<path fill="#000" d="{d(shape)}"/>',f'alma – {name}'))
    return shape
# refl spans base+gap .. base+gap+(base-top)
make('F1',bands=[(138,160),(168,184),(192,204),(212,218)])
make('F2',sw=32,w=184,base=124,ay=104,gap=12,bands=[(136,156),(164,178),(186,196),(204,210)])
make('F3',sw=28,w=176,base=124,ay=96,gap=12,bands=[(136,158),(166,182),(190,200)],tile=False)
