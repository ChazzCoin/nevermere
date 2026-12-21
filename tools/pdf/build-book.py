#!/usr/bin/env python3
"""build-book.py <1|2|3|4> <out.pdf>  (4 = The Fairway, the spin-off)  — designed reader PDF of one Nevermere book (6x9in, Hoefler Text, cover, front matter)."""
import sys,re,glob,pathlib,subprocess,datetime,html
import os
WT=pathlib.Path(os.environ.get('NEVERMERE_WT', pathlib.Path(__file__).resolve().parents[2])); F=pathlib.Path(os.environ.get('NEVERMERE_FILES','/Users/chazzromeo/rAI/galt-crews/finish-the-full-rough-a124/files'))
N=int(sys.argv[1]); OUT=pathlib.Path(sys.argv[2])
WORDS=['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen','Twenty','Twenty-One']
ORN='<p class="orn">⁂</p>'
def clean(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    return re.sub(r'\n{3,}','\n\n',t)
def body_md(t, drop_h1=True):
    out=[]; first=True
    for line in t.split('\n'):
        s=line.strip()
        if s.startswith('# '):
            if not drop_h1: out.append(line)
            continue
        if s=='---': out.append(ORN); continue
        # Chazz 2026-12-21: "take out all of the 'scene n' and 'end scene' text. this needs to be a journal."
        # A scene header becomes a section ornament; the drafters' end-of-scene marker is dropped.
        if N==1 and s.startswith('## '): out.append(ORN); continue   # every Book 1 scene header ("Scene 3", "Cold Open", "Coda"): the journal has days, not scenes
        if re.match(r'^\*End scene\.?\*$',s,re.I) or re.match(r'^End scene\.?$',s,re.I): continue
        if s.startswith('## '):
            out.append(f'<p class="scene">{html.escape(s[3:].replace("*",""))}</p>'); continue
        if s.startswith('### '):
            out.append(f'<p class="sub">{html.escape(s[4:].replace("*",""))}</p>'); continue
        out.append(line)
    return '\n'.join(out)
def finish(md):
    out=[]; seen=False
    for para in md.split('\n\n'):
        q=para.strip()
        if not q: continue
        if q==ORN and out and out[-1]==ORN: continue
        if not seen:
            if q==ORN: continue
            if not q.startswith('<p class="scene">') and not q.startswith('<p class="sub">') and not (q.startswith('**') and q.endswith('**')):
                seen=True; q='<div class="first">\n\n'+q+'\n\n</div>'
        out.append(q)
    return '\n\n'.join(out)

# ---- Plates: photographs placed into the book (Chazz 2026-12-18). (jpg in F/plates, caption). Key = chapter number; 0 = frontispiece.
PLATES={
1:{0:[('portrait-clay-brun-01','The one photograph of me from that winter that I will allow.')],
   1:[('the-step-and-the-cup-01','The Step, the first of December. The fog in the Cup is the hot water, not the weather.'),('hillside-manor-02','Hillside Manor from the water. The dock is my great-grandfather\'s, 1908.')],
   2:[('melancholia-village-02','Mondamin, a quarter to five.'),('flat-rock-machine-house-01','From the canal you see a roofline. That is the point.')],
   3:[('boats-fon-brun-at-speed-01','The Fon Brun on the Limerock. She leaves no wake. Nobody asks why.')],
   4:[('house-basement-slip-01','Our basement. You come home by water and step onto your own floor.')],
   5:[('sophies-fortress-porch-01','The porch, as I first saw it. The red is the lamp.')],
   6:[('laurel-park-high-school-02','The senior dock and the stadium, a game morning.')],
   7:[('the-poinsettia-ball-01','The Poinsettia Ball. The old women at the top table do not dance.')],
   8:[('the-red-bricks-01','The Red Bricks. The caller walks on the left and speaks.')],
   9:[('plantation-walk-canal-01','Plantation Walk, the last real day.')],
   10:[('boats-board-launch-01','A Board launch at a dock. You hear nothing. Then it is there.')],
   13:[('flat-rock-canal-01','Flat Rock. The trees close over you and the light goes.')],
   14:[('village-cove-square-01','The Village square-dock, midnight, the week everything happened.')],
   17:[('village-cove-stair-01','A stair into the water. She went down it ahead of me and was dry.')],
   19:[('boats-clays-dinghy-01','The dinghy, which looks like nothing. That is also the point.')],
   20:[('flat-rock-the-fairway-01','The Fairway, December the twentieth.')],
   21:[('village-cove-aerial-with-mouth-01','The Village from the mountain, the last night.')]},
2:{0:[('portrait-lamar-artare-01','Taken by Clay. I did not know he had the camera.')],
   1:[('hillside-manor-02','The porch where the toast was. I can see the top step from here.')],
   3:[('limerock-channel-02','The Limerock at dusk. We skipped and went down it.')],
   5:[('sophies-fortress-porch-01','Her porch. I watched it for three years before I told anyone.')],
   7:[('plantation-walk-house-01','Rachel\'s water. Pete on the dock, before.')],
   9:[('house-water-door-01','The water door. I knew the house by the sound of the door.')],
   11:[('melancholia-village-02','A quarter to five, the slough. The brazier is lit.')],
   13:[('boats-board-launch-01','The launch that came for me. Two men in grey, a leather folder.')],
   16:[('held-water-passage-01','A passage under the Village. The walls are the lake. Nobody explains it.')],
   19:[('boats-fon-brun-settled-01','The Fon Brun settled at the senior dock. The cabin lit under the water.')],
   21:[('village-cove-aerial-full-ring-01','The whole ring. I will be allowed back to it one day.')]},
3:{0:[('portrait-sophie-laswell-01','Laurel took this. I am looking at the lamp.')],
   1:[('sophies-fortress-porch-01','The porch, the fire pit, the chair. The other chair is his.')],
   4:[('the-wall-placeholder','')],
   6:[('the-poinsettia-ball-01','The Ball I was never at. He described it; this is how I see it.')],
   10:[('held-water-ceiling-01','The room with the lake for a ceiling. A boat went over while we talked.')],
   11:[('held-water-passage-01','The passage. Hark built the water so.')],
   13:[('boats-fon-brun-settled-01','His boat, settled, lit under the water. I watched it from the window.')],
   14:[('the-step-and-the-cup-01','The Step. The boy, fourth from the left, was him.')],
   17:[('flat-rock-machine-house-01','The house that shows only a roofline. The first board was under it.')],
   19:[('boats-board-launch-01','The launch at the front room dock, the thirteenth.')],
   21:[('flat-rock-the-fairway-01','The Fairway, where it ended and started.')]},
}
PLATES[3].pop(4)
PLATES[4]={}
PLATES[5]={}
_man=os.environ.get('NEVERMERE_MANIFEST'); GALLERY=[]; GALLERY_TITLE='The People and the Places'
if _man:
    _ns={}; exec(pathlib.Path(_man).read_text(), _ns); PLATES[N]=_ns['PLATES']; GALLERY=_ns.get('GALLERY',[]); GALLERY_TITLE=_ns.get('GALLERY_TITLE',GALLERY_TITLE)
def _jpg(src,W,Q):
    # cached jpeg thumbnail of an absolute-path image (shared by plates and the gallery)
    import hashlib
    from PIL import Image, ImageOps
    src=pathlib.Path(src); cache=F/'plates-cache'; cache.mkdir(exist_ok=True)
    jp=cache/(hashlib.md5(f'{src}|{W}|{Q}'.encode()).hexdigest()+'.jpg')
    if not jp.exists():
        im=ImageOps.exif_transpose(Image.open(src)).convert('RGB'); im.thumbnail((W,W)); im.save(jp,quality=Q,optimize=True)
    return jp
def gallery_html(gal):
    # Back matter (Chazz 2026-12-20): the people and the places, as small prints. gal = [(heading, kind, [(abs path, name, caption)])];
    # kind 'people' (4 a page, portrait crop) or 'places' (6 a page, landscape crop). Captions in the narrator's voice.
    if not gal: return ''
    W=int(os.environ.get('NEVERMERE_GALLERY_PX','480')); Q=int(os.environ.get('NEVERMERE_PLATE_Q','60'))
    out=[f'<section class="part"><p class="partnum">{html.escape(GALLERY_TITLE)}</p></section>\n']
    for heading,kind,items in gal:
        per=4 if kind=='people' else 6
        figs=[]
        for src,name,cap in items:
            if not os.path.exists(src): print('MISSING GALLERY IMAGE', src, file=sys.stderr); continue
            figs.append(f'<figure><div class="print"><img src="{_jpg(src,W,Q)}"></div><figcaption><span class="gname">{html.escape(name)}</span>{html.escape(cap)}</figcaption></figure>')
        for i in range(0,len(figs),per):
            out.append(f'<section class="gallery {kind}"><p class="chnum">{html.escape(heading)}</p><div class="grid">{"".join(figs[i:i+per])}</div></section>\n')
    return ''.join(out)
_pn=[0]
def plate_html(items, front=False):
    out=[]
    for img,cap in items:
        if os.path.isabs(img):
            src=pathlib.Path(img)
            if not src.exists(): print('MISSING PLATE', img, file=sys.stderr); continue
            import hashlib
            from PIL import Image, ImageOps
            cache=F/'plates-cache'; cache.mkdir(exist_ok=True)
            W=int(os.environ.get('NEVERMERE_PLATE_PX','760')); Q=int(os.environ.get('NEVERMERE_PLATE_Q','60'))
            jp=cache/(hashlib.md5(f'{img}|{W}|{Q}'.encode()).hexdigest()+'.jpg')
            if not jp.exists():
                im=ImageOps.exif_transpose(Image.open(src)).convert('RGB'); im.thumbnail((W,W)); im.save(jp,quality=Q,optimize=True)
        else:
            jp=F/os.environ.get('NEVERMERE_PLATES','plates')/f'{img}.jpg'
            if not jp.exists(): continue
        if front: label='Frontispiece'; tilt=-0.5
        else: _pn[0]+=1; label=f'Plate {_pn[0]}'; tilt=(-0.7,0.6,-0.4,0.8,-0.9,0.5)[_pn[0]%6]
        out.append(f'<section class="plate"><div class="print" style="transform:rotate({tilt}deg)"><img src="{jp}"></div><p class="platecap"><span class="platenum">{label}</span>{html.escape(cap)}</p></section>\n')
    return ''.join(out)

def chapter(head_html, md):
    return f'<section class="chapter">\n{head_html}\n<div class="text">\n\n{md}\n\n</div>\n</section>\n'
if N==1:
    title='Stone of Melancholia'; book='Book One'; sub='Brother Joel: the journal of Clay Brun'; narr='Clay Brun'
    parts=[('part-1-whos-the-girl','Part One',"Who's the Girl?"),('part-2-death-of-the-first-crusade','Part Two','Death of the First Crusade'),('part-3-forever-in-time','Part Three','Forever in Time')]
    chapters=[]; toc=[]; ep=0; last=None
    for d,pn,pt in parts:
        toc.append(('part',pn,pt)); chapters.append(f'<section class="part"><p class="partnum">{pn}</p><h1>{html.escape(pt)}</h1></section>\n')
        cur=None
        for f in sorted(glob.glob(str(WT/'manuscript'/d/'*.md'))):
            day=int(re.search(r'dec-(\d\d)',f).group(1)); t=clean(pathlib.Path(f).read_text())
            if day!=last and day!=22:
                if cur: chapters.append(cur)
                ep+=1; last=day; date=datetime.date(2002,12,day).strftime('%A, December %-d, 2002')
                if ep==21: date='Saturday, December 21, and Sunday, December 22, 2002'
                toc.append(('ch',f'Episode {WORDS[ep]}',date))
                if ep in PLATES[1]: chapters.append(plate_html(PLATES[1][ep]))
                cur=chapter(f'<p class="chnum">Episode {WORDS[ep]}</p><h2 class="date">{date}</h2>','')
            cur=cur.replace('\n\n</div>', '\n\n'+body_md(t)+'\n\n</div>') if cur else cur
        chapters.append(cur); last=None
    chapters=[re.sub(r'<div class="text">\n\n(.*?)\n\n</div>',lambda m:'<div class="text">\n\n'+finish(m.group(1))+'\n\n</div>',c,flags=re.S) for c in chapters]
else:
    if N==2: title='Stone of Entropy'; book='Book Two'; sub='The confession of Lamar Artare, to Clay'; d='book-2-entropy'; PARTS={1:('Movement One',''),8:('Movement Two',''),15:('Movement Three','')}
    elif N==3: title='Stone of Silence'; book='Book Three'; sub="Sophie Laswell's account, to Laurel"; d='book-3-silence'; PARTS={1:('Movement One',''),8:('Movement Two',''),15:('Movement Three','')}
    elif N==5: title='Stone of the Eternal'; book='Book Four'; sub="Hark's account, written at Laurel's house in 2003, for the two of them"; d='book-4-eternal'; PARTS={1:('Movement One','Before the Water, 1453 to 1754'),8:('Movement Two','The Two Cities, 1754 to 1889'),15:('Movement Three','The Water, from the Other Side, 1998 to 2003')}
    else: title='The Fairway'; book='A Nevermere story'; sub="Hannah's account, written at Flat Rock in 1889, for the shelf"; d='the-fairway'; PARTS={1:('Part One','My Sixteenth Year: Watching'),5:('Part Two','My Seventeenth Year: Friendship'),8:('Part Three','My Eighteenth Year: Love'),11:('Part Four','Entering My Nineteenth Year: Departure')}
    chapters=[]; toc=[]
    files=sorted(p for p in glob.glob(str(WT/'manuscript'/d/'*.md')) if not p.endswith('README.md'))
    for i,f in enumerate(files,1):
        if i in PARTS:
            m,mt=PARTS[i]; toc.append(('part',m,mt)); chapters.append(f'<section class="part"><p class="partnum">{m}</p>'+(f'<h1>{html.escape(mt)}</h1>' if mt else '')+'</section>\n')
        t=clean(pathlib.Path(f).read_text()); h=re.search(r'^# (.+)$',t,re.M); ct=h.group(1).replace('*','') if h else pathlib.Path(f).stem[3:].replace('-',' ').title()
        toc.append(('ch',WORDS[i],ct))
        if i in PLATES[N]: chapters.append(plate_html(PLATES[N][i]))
        chapters.append(chapter(f'<p class="chnum">{WORDS[i]}</p><h2>{html.escape(ct)}</h2>',finish(body_md(t))))
if GALLERY: chapters.append(gallery_html(GALLERY))
def _version(n):
    v=os.environ.get('NEVERMERE_VERSION')
    if v: return v
    pre='fairway' if n==4 else ('book4' if n==5 else f'book{n}')
    r=subprocess.run(['git','-C',str(WT),'describe','--tags','--match',f'{pre}-draft-*'],capture_output=True,text=True).stdout.strip()
    if not r: return 'untagged'
    m=re.match(rf'{pre}-draft-(\S+?)(?:-(\d+)-g[0-9a-f]+)?$',r)
    if not m: return r
    if not m.group(2): return f'Draft {m.group(1)}'
    mm=re.match(r'(\d+)\.(\d+)$',m.group(1)); nxt=f'{mm.group(1)}.{int(mm.group(2))+1}' if mm else m.group(1)+'+'
    return f'Draft {nxt} working ({m.group(2)} commits past {m.group(1)})'
import datetime; version=_version(N); built=datetime.date.today().strftime('%B %Y')
if N==4:
    notice=f'<p>This is a working draft of <i>{html.escape(title)}</i>, a story of <i>Nevermere</i> set beside the three books. It is written in Flat Rock in September 1889, over seven days, by a girl the water takes for nineteen, and tells the three summers before. Open canon questions are kept in the project\'s notes and do not appear in this reading copy.</p><p>Set in Hoefler Text and Didot. Cover: the slope from across the water, a party night. The plates and the gallery were made for this story from its own pages; nothing in them is from the three books\' time.</p>'
elif N==5:
    notice=f'<p>This is a working draft of <i>{html.escape(title)}</i>, {book.lower()} of <i>Nevermere</i> and the last of the four. It is written in 2003 by the man the water calls Mr. Panorama, at a table on the island, and runs from Rome in 1453 to the winter of 2002 and once beyond it. Open canon questions are kept in the project\'s notes and do not appear in this reading copy.</p><p>Set in Hoefler Text and Didot. Cover: made for this volume from its own pages.</p>'
else:
    notice=f'<p>This is a working draft of <i>{html.escape(title)}</i>, {book.lower()} of <i>Nevermere</i>. The story runs from Sunday, December 1, to Sunday, December 22, 2002, in the canal city of Nevermere. Open canon questions are kept in the project\'s notes and do not appear in this reading copy.</p><p>Set in Hoefler Text and Didot. Cover: the register of the city, 1888.</p>'
cover_src=pathlib.Path(os.environ.get('NEVERMERE_COVER', str(F/'covers'/f'book{N}.png'))); cover=(F/'covers'/f'book{N}-used.jpg'); subprocess.run(['sips','-s','format','jpeg','-s','formatOptions',os.environ.get('NEVERMERE_COVER_Q','82'),str(cover_src),'--out',str(cover)],capture_output=True)
toc_html=''.join((f'<p class="tpart">{html.escape(a)}{(": "+html.escape(b)) if b else ""}</p>' if k=='part' else f'<p class="tch"><span>{html.escape(a)}</span> {html.escape(b)}</p>') for k,a,b in toc)
front=f'''<section class="cover"><img src="{cover}"></section>
<section class="half"><p class="series">Nevermere</p></section>
{plate_html(PLATES[N].get(0,[]), front=True)}<section class="title"><p class="series">Nevermere</p><p class="booknum">{book}</p><h1>{html.escape(title)}</h1><p class="rule">❦</p><p class="sub">{html.escape(sub)}</p><p class="imprint">Official rough draft · {version} · {built}</p></section>
<section class="notice">{notice}</section>
<section class="toc"><p class="chnum">Contents</p>{toc_html}</section>
'''
md=f'---\ntitle: "{title}"\n---\n\n'+front+'\n'+''.join(chapters)
css=(pathlib.Path(__file__).resolve().parent/'book.css'); (F/'pdf'/f'book{N}.md').write_text(md)
h=F/'pdf'/f'book{N}.html'
subprocess.run(['pandoc','-f','markdown+smart','-s','--metadata',f'title={title}','--css',str(css),'--embed-resources',str(F/'pdf'/f'book{N}.md'),'-o',str(h)],check=True)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+str(OUT),str(h)],capture_output=True)
pages=subprocess.run(['pdfinfo',str(OUT)],capture_output=True,text=True).stdout
print(OUT.name, re.search(r'Pages:\s+(\d+)',pages).group(1),'pages', OUT.stat().st_size//1024,'KB')
