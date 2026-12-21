"""letter-cover.py <in.png> <out.png> <TITLE> <SUBLINE> [--y 0.76] [--size 118] [--reflect]
Sets the series lettering (Didot caps, cream, letter-spaced subline) on a rendered cover; --reflect doubles it faintly in the water below."""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
a=sys.argv[1:]; src,out,title,sub=a[0],a[1],a[2],a[3]
def opt(k,d):
    return type(d)(a[a.index(k)+1]) if k in a else d
y=opt('--y',0.76); size=opt('--size',118); reflect='--reflect' in a
im=Image.open(src).convert('RGBA'); W,H=im.size
cream=(242,230,208,255)
def font(sz,bold=True):
    ttc='/System/Library/Fonts/Supplemental/Didot.ttc'
    for i in range(4):
        f=ImageFont.truetype(ttc,sz,index=i); n=f.getname()[1].lower()
        if (bold and 'bold' in n) or (not bold and n=='regular'): return f
    return ImageFont.truetype(ttc,sz)
def spaced(d,xy,text,f,fill,track):
    x,yy=xy
    for ch in text:
        d.text((x,yy),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+track
def width(d,text,f,track): return sum(d.textlength(c,font=f)+track for c in text)-track
layer=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(layer)
ft=font(size,True); tr=size*0.10; tw=width(d,title,ft,tr)
while tw>W*0.86: size-=2; ft=font(size,True); tr=size*0.10; tw=width(d,title,ft,tr)
tx=(W-tw)/2; ty=H*y
fs=font(int(size*0.27),False); trs=size*0.11; sw=width(d,sub,fs,trs); sx=(W-sw)/2; sy=ty+size*1.08
# soft dark halo for legibility
halo=Image.new('RGBA',im.size,(0,0,0,0)); hd=ImageDraw.Draw(halo)
spaced(hd,(tx,ty),title,ft,(0,0,0,255),tr); spaced(hd,(sx,sy),sub,fs,(0,0,0,255),trs)
halo=halo.filter(ImageFilter.GaussianBlur(size*0.12)); halo.putalpha(halo.getchannel('A').point(lambda v:int(v*0.55)))
spaced(d,(tx,ty),title,ft,cream,tr); spaced(d,(sx,sy),sub,fs,cream,trs)
if reflect:
    box=(0,int(ty-10),W,int(sy+size*0.5)); strip=layer.crop(box)
    ref=ImageOps.flip(strip); 
    # ripple: shear rows slightly
    import math
    rw,rh=ref.size; rip=Image.new('RGBA',ref.size,(0,0,0,0))
    for r in range(rh):
        row=ref.crop((0,r,rw,r+1)); rip.paste(row,(int(3*math.sin(r/6.0)),r))
    rip=rip.filter(ImageFilter.GaussianBlur(2)); rip.putalpha(rip.getchannel('A').point(lambda v:int(v*0.28)))
    layer.alpha_composite(rip,(0,box[3]+int(size*0.12)))
im.alpha_composite(halo); im.alpha_composite(layer)
im.convert('RGB').save(out); print(out, im.size)
