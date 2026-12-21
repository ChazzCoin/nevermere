#!/usr/bin/env python3
"""build-text-only.py <manuscript-dir> <out.pdf> <first-episode-number|chapters> [title] [author]  — minimum-size text-only PDF (unembedded Times, no front matter).
Book 1 parts are dated episodes; pass the first episode number. Books 2/3 are titled chapters; pass the word chapters."""
import sys,re,glob,pathlib,html,datetime
from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
D,OUT=sys.argv[1],sys.argv[2]; CH=sys.argv[3]=='chapters'; EP0=0 if CH else int(sys.argv[3]); TITLE=sys.argv[4] if len(sys.argv)>4 else 'Nevermere'; AUTHOR=sys.argv[5] if len(sys.argv)>5 else 'Clay Brun'
WORDS=['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen','Twenty','Twenty-One']
body=ParagraphStyle('b',fontName='Times-Roman',fontSize=11,leading=14.5,alignment=TA_JUSTIFY,spaceAfter=5)
head=ParagraphStyle('h',fontName='Times-Roman',fontSize=14,leading=18,spaceAfter=14,spaceBefore=6)
doc=SimpleDocTemplate(OUT,pagesize=(6*inch,9*inch),leftMargin=.65*inch,rightMargin=.65*inch,topMargin=.7*inch,bottomMargin=.7*inch,title=TITLE,author=AUTHOR,pageCompression=1)
story=[]; ep=0 if CH else EP0-1; last=None
for f in sorted(glob.glob(D+'/*.md')):
    if f.endswith('README.md'): continue
    t=re.sub(r'<!--.*?-->','',pathlib.Path(f).read_text(),flags=re.S)
    if CH:
        ep+=1; h=re.search(r'^# (.+)$',t,re.M); ct=h.group(1).replace('*','') if h else pathlib.Path(f).stem[3:].replace('-',' ').title()
        if story: story.append(PageBreak())
        story.append(Paragraph(f'{WORDS[ep]}. {html.escape(ct)}',head)); day=None
    else:
        m=re.search(r'dec-(\d\d)',f)
        if not m: continue
        day=int(m.group(1))
    if not CH and day!=last and day!=22:
        ep+=1; last=day
        if story: story.append(PageBreak())
        date=datetime.date(2002,12,day).strftime("%A, December %-d, 2002")
        if ep==21: date='Saturday, December 21, and Sunday, December 22, 2002'
        story.append(Paragraph(f'Episode {ep}. {date}',head))
    for para in re.sub(r'\n{3,}','\n\n',t).split('\n\n'):
        q=para.strip()
        if not q or q.startswith('#') or q=='---': continue
        q=html.escape(q).replace('\n',' '); q=re.sub(r'\*\*(.+?)\*\*',r'\1',q); q=re.sub(r'\*(.+?)\*',r'<i>\1</i>',q)
        story.append(Paragraph(q,body))
doc.build(story)
import os; print(pathlib.Path(OUT).name, os.path.getsize(OUT)//1024,'KB')
