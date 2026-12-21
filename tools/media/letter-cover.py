"""letter-cover.py <in.png> <out.png> <TITLE> <SUBLINE> [--y 0.76] [--size 118] [--wave 0] [--period 260] [--subwave 0.4]
Sets the series lettering (Didot Bold caps, cream, letter-spaced Didot subline) on a rendered cover.
--y is the top of the title as a fraction of height. --wave A ripples the lettering as if it lay on water: columns shift
vertically by up to A px on two mixed sines of period P, rendered at 3x and downsampled so the edges stay smooth;
the subline gets --subwave of the title's amplitude."""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
a=sys.argv[1:]; src,out,title,sub=a[0],a[1],a[2],a[3]
def opt(k,d): return type(d)(a[a.index(k)+1]) if k in a else d
y=opt('--y',0.76); size=opt('--size',118); wave=opt('--wave',0.0); period=opt('--period',260.0); subwave=opt('--subwave',0.4)
K=3
im=Image.open(src).convert('RGBA'); W,H=im.size; w,h=W*K,H*K
cream=(242,230,208,255)
TTC='/System/Library/Fonts/Supplemental/Didot.ttc'
def font(sz,bold=True):
    for i in range(3):
        f=ImageFont.truetype(TTC,sz,index=i); n=f.getname()[1].lower()
        if (bold and 'bold' in n) or (not bold and n=='regular'): return f
    return ImageFont.truetype(TTC,sz)
def width(d,text,f,track): return sum(d.textlength(c,font=f)+track for c in text)-track
def spaced(d,xy,text,f,fill,track):
    x,yy=xy
    for ch in text: d.text((x,yy),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+track
def ripple(L,amp,per):
    if not amp: return L
    ww,hh=L.size; o=Image.new('RGBA',L.size,(0,0,0,0))
    for x in range(ww):
        dy=amp*math.sin(2*math.pi*x/per)+0.45*amp*math.sin(2*math.pi*x/(per*0.37)+1.3)
        col=L.crop((x,0,x+1,hh)); o.paste(col,(x,int(round(dy))),col)
    o2=Image.new('RGBA',L.size,(0,0,0,0))
    for r in range(hh):
        dx=0.3*amp*math.sin(2*math.pi*r/(per*0.22))
        row=o.crop((0,r,ww,r+1)); o2.paste(row,(int(round(dx)),r),row)
    return o2
def text_layer(text,f,track,top,fill):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); tw=width(d,text,f,track); spaced(d,((w-tw)/2,top),text,f,fill,track); return L
sz=size*K; ft=font(sz); tr=sz*0.10
dd=ImageDraw.Draw(Image.new('RGBA',(1,1)))
while width(dd,title,ft,tr)>w*0.86: sz-=2*K; ft=font(sz); tr=sz*0.10
fs=font(int(sz*0.27),False); trs=sz*0.11
ty=h*y; sy=ty+sz*1.08
layers=[]
for text,f,track,top,amp in [(title,ft,tr,ty,wave*K),(sub,fs,trs,sy,wave*K*subwave)]:
    halo=text_layer(text,f,track,top,(0,0,0,255)).filter(ImageFilter.GaussianBlur(sz*0.12)); halo.putalpha(halo.getchannel('A').point(lambda v:int(v*0.55)))
    ink=text_layer(text,f,track,top,cream)
    layers.append((ripple(halo,amp,period*K),ripple(ink,amp,period*K)))
for halo,ink in layers:
    im.alpha_composite(halo.resize((W,H),Image.LANCZOS))
for halo,ink in layers:
    im.alpha_composite(ink.resize((W,H),Image.LANCZOS))
im.convert('RGB').save(out); print(out, im.size)
