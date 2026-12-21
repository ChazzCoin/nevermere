"""letter-cover.py <in.png> <out.png> <TITLE> <SUBLINE> [--y 0.76] [--size 118] [--wave 0] [--period 260] [--subwave 0.4]
                [--squeeze 1.0] [--fit 0.86] [--subgap 1.08] [--subtrack 0.11] [--halo 0.55] [--haloblur 0.12]
Sets the series lettering (Didot Bold caps, cream, letter-spaced Didot subline) on a rendered cover.
--y is the top of the title as a fraction of height. --wave A ripples the lettering as if it lay on water: columns shift
vertically by up to A px on two mixed sines of period P, rendered at 3x and downsampled so the edges stay smooth;
the subline gets --subwave of the title's amplitude.
--squeeze narrows the glyphs horizontally (0.75 matches the condensed face the model drew on Books 1-3); --fit is the
widest the title may run as a fraction of W; --subgap is the subline's offset below the title top in title sizes;
--subtrack is the subline's letter-spacing as a fraction of the title size. Series setting from 2026-12-21 (measured
on Books 1-3: caps about 0.037 W tall, cap top at 0.029 H, subline caps 0.010 W, about 0.55 W wide):
  --y 0.016 --size 76 --squeeze 0.75 --fit 0.89 --subgap 1.30 --subtrack 0.29
(the subline is sized from --size, not from the fitted title size, so it stays uniform across titles of any length).
--halo is the dark halo's opacity and --haloblur its blur in title sizes; The Fairway's lit water takes --halo 0.9 --haloblur 0.22.
zsh note: pass the flags written out; an unquoted $VAR holding several flags reaches the script as one argument and is ignored."""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
a=sys.argv[1:]; src,out,title,sub=a[0],a[1],a[2],a[3]
def opt(k,d): return type(d)(a[a.index(k)+1]) if k in a else d
y=opt('--y',0.76); size=opt('--size',118); wave=opt('--wave',0.0); period=opt('--period',260.0); subwave=opt('--subwave',0.4)
squeeze=opt('--squeeze',1.0); fit=opt('--fit',0.86); subgap=opt('--subgap',1.08); subtrack=opt('--subtrack',0.11); halo_a=opt('--halo',0.55); halo_b=opt('--haloblur',0.12)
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
    ww=int(round(w/squeeze)); L=Image.new('RGBA',(ww,h),(0,0,0,0)); d=ImageDraw.Draw(L); tw=width(d,text,f,track)
    spaced(d,((ww-tw)/2,top),text,f,fill,track)
    return L if ww==w else L.resize((w,h),Image.LANCZOS)
sz=size*K; ft=font(sz); tr=sz*0.10
dd=ImageDraw.Draw(Image.new('RGBA',(1,1)))
while width(dd,title,ft,tr)*squeeze>w*fit: sz-=2*K; ft=font(sz); tr=sz*0.10
fs=font(int(size*K*0.27),False); trs=size*K*subtrack
ty=h*y; sy=ty+size*K*subgap
layers=[]
for text,f,track,top,amp in [(title,ft,tr,ty,wave*K),(sub,fs,trs,sy,wave*K*subwave)]:
    halo=text_layer(text,f,track,top,(0,0,0,255)).filter(ImageFilter.GaussianBlur(sz*halo_b)); halo.putalpha(halo.getchannel('A').point(lambda v:int(v*halo_a)))
    ink=text_layer(text,f,track,top,cream)
    layers.append((ripple(halo,amp,period*K),ripple(ink,amp,period*K)))
for halo,ink in layers:
    im.alpha_composite(halo.resize((W,H),Image.LANCZOS))
for halo,ink in layers:
    im.alpha_composite(ink.resize((W,H),Image.LANCZOS))
im.convert('RGB').save(out); print(out, im.size)
