import cairosvg, io, sys
from PIL import Image, ImageDraw
def png(path, w=None, h=None):
    b=cairosvg.svg2png(url=path, output_width=w, output_height=h); return Image.open(io.BytesIO(b)).convert('RGBA')
d=sys.argv[1]; out=sys.argv[2]
W=Image.new('RGB',(1600,1000),'#F6EFE4')
s=png(f'{d}/alma-logo-stacked-color.svg',w=560); W.paste(s,(60,60),s)
h=png(f'{d}/alma-logo-horizontal-color.svg',w=780); W.paste(h,(700,80),h)
dark=Image.new('RGB',(780,300),'#24506B'); hw=png(f'{d}/alma-logo-horizontal-white.svg',w=700); dark.paste(hw,(40,20),hw); W.paste(dark,(700,420))
x=700
for sz in [128,64,32,16]:
    src = 'alma-appicon.svg'
    i=png(f'{d}/{src}',w=sz,h=sz); W.paste(i,(x,800+ (128-sz)//2),i); x+=sz+40
for sz,src in [(64,'alma-symbol-color.svg'),(32,'alma-symbol-small.svg'),(16,'alma-symbol-favicon16.svg')]:
    i=png(f'{d}/{src}',w=sz,h=sz); W.paste(i,(x,800+(128-sz)//2),i); x+=sz+40
W.save(out)
