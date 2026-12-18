#!/usr/bin/env python3
"""build-book.py <1|2|3> <out.pdf>  — designed reader PDF of one Nevermere book (6x9in, Hoefler Text, cover, front matter)."""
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
        if not seen:
            if q==ORN: continue
            if not q.startswith('<p class="scene">') and not q.startswith('<p class="sub">') and not (q.startswith('**') and q.endswith('**')):
                seen=True; q='<div class="first">\n\n'+q+'\n\n</div>'
        out.append(q)
    return '\n\n'.join(out)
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
                cur=chapter(f'<p class="chnum">Episode {WORDS[ep]}</p><h2 class="date">{date}</h2>','')
            cur=cur.replace('\n\n</div>', '\n\n'+body_md(t)+'\n\n</div>') if cur else cur
        chapters.append(cur); last=None
    chapters=[re.sub(r'<div class="text">\n\n(.*?)\n\n</div>',lambda m:'<div class="text">\n\n'+finish(m.group(1))+'\n\n</div>',c,flags=re.S) for c in chapters]
else:
    if N==2: title='The Book of Entropy'; book='Book Two'; sub='The confession of Lamar Artare, to Clay'; d='book-2-entropy'
    else: title='The Book of Silence'; book='Book Three'; sub="Sophie Laswell's account, to Laurel"; d='book-3-silence'
    chapters=[]; toc=[]
    files=sorted(p for p in glob.glob(str(WT/'manuscript'/d/'*.md')) if not p.endswith('README.md'))
    for i,f in enumerate(files,1):
        if i in (1,8,15):
            m={1:'Movement One',8:'Movement Two',15:'Movement Three'}[i]; toc.append(('part',m,'')); chapters.append(f'<section class="part"><p class="partnum">{m}</p></section>\n')
        t=clean(pathlib.Path(f).read_text()); h=re.search(r'^# (.+)$',t,re.M); ct=h.group(1).replace('*','') if h else pathlib.Path(f).stem[3:].replace('-',' ').title()
        toc.append(('ch',WORDS[i],ct)); chapters.append(chapter(f'<p class="chnum">{WORDS[i]}</p><h2>{html.escape(ct)}</h2>',finish(body_md(t))))
cover=(F/'covers'/f'book{N}.jpg'); subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','82',str(F/'covers'/f'book{N}.png'),'--out',str(cover)],capture_output=True)
toc_html=''.join((f'<p class="tpart">{html.escape(a)}{(": "+html.escape(b)) if b else ""}</p>' if k=='part' else f'<p class="tch"><span>{html.escape(a)}</span> {html.escape(b)}</p>') for k,a,b in toc)
front=f'''<section class="cover"><img src="{cover}"></section>
<section class="half"><p class="series">Nevermere</p></section>
<section class="title"><p class="series">Nevermere</p><p class="booknum">{book}</p><h1>{html.escape(title)}</h1><p class="rule">❦</p><p class="sub">{html.escape(sub)}</p><p class="imprint">Rough draft · December 2026</p></section>
<section class="notice"><p>This is a working draft of <i>{html.escape(title)}</i>, {book.lower()} of <i>Nevermere</i>. The story runs from Sunday, December 1, to Sunday, December 22, 2002, in the canal city of Nevermere. Open canon questions are kept in the project's notes and do not appear in this reading copy.</p><p>Set in Hoefler Text and Didot. Cover: the register of the city, 1888.</p></section>
<section class="toc"><p class="chnum">Contents</p>{toc_html}</section>
'''
md=f'---\ntitle: "{title}"\n---\n\n'+front+'\n'+''.join(chapters)
css=(pathlib.Path(__file__).resolve().parent/'book.css'); (F/'pdf'/f'book{N}.md').write_text(md)
h=F/'pdf'/f'book{N}.html'
subprocess.run(['pandoc','-f','markdown+smart','-s','--metadata',f'title={title}','--css',str(css),'--embed-resources',str(F/'pdf'/f'book{N}.md'),'-o',str(h)],check=True)
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+str(OUT),str(h)],capture_output=True)
pages=subprocess.run(['pdfinfo',str(OUT)],capture_output=True,text=True).stdout
print(OUT.name, re.search(r'Pages:\s+(\d+)',pages).group(1),'pages', OUT.stat().st_size//1024,'KB')
