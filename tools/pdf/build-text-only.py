#!/usr/bin/env python3
"""build-text-only.py <manuscript-dir> <out.pdf> <first-episode-number> [title]  — minimum-size text-only PDF (unembedded Times, no front matter)."""
import sys,re,glob,pathlib,html,datetime
from reportlab.lib.pagesizes import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
D,OUT,EP0=sys.argv[1],sys.argv[2],int(sys.argv[3]); TITLE=sys.argv[4] if len(sys.argv)>4 else 'Nevermere'
body=ParagraphStyle('b',fontName='Times-Roman',fontSize=11,leading=14.5,alignment=TA_JUSTIFY,spaceAfter=5)
head=ParagraphStyle('h',fontName='Times-Roman',fontSize=14,leading=18,spaceAfter=14,spaceBefore=6)
doc=SimpleDocTemplate(OUT,pagesize=(6*inch,9*inch),leftMargin=.65*inch,rightMargin=.65*inch,topMargin=.7*inch,bottomMargin=.7*inch,title=TITLE,author='Clay Brun',pageCompression=1)
story=[]; ep=EP0-1; last=None
for f in sorted(glob.glob(D+'/*.md')):
    m=re.search(r'dec-(\d\d)',f)
    if not m: continue
    day=int(m.group(1)); t=re.sub(r'<!--.*?-->','',pathlib.Path(f).read_text(),flags=re.S)
    if day!=last and day!=22:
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
