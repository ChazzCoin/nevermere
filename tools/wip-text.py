#!/usr/bin/env python3
"""wip-text.py <1|2|3> <out-dir> [--since <tag>] [--split] [--excerpt]
Plain-text working delivery of everything changed since the last locked tag (Chazz 2026-12-19: "all updates now are
given as the more raw text tiny sized files until i say we are ready for a new official rough draft render").
Writes one small Markdown file (or one per scene with --split) holding the full text of each changed scene, HTML
comments and CANON? flags stripped, with a '§ changed' marker above every paragraph that differs from the locked tag,
and a header naming the working version (locked minor + 1), the locked tag and the commits since it.\n--excerpt: only the changed paragraphs with one paragraph of context either side (the tiny form)."""
import sys,os,re,subprocess,pathlib,difflib,datetime
N=int(sys.argv[1]); out=pathlib.Path(sys.argv[2]); args=sys.argv[3:]
WT=pathlib.Path(os.environ.get('NEVERMERE_WT', pathlib.Path(__file__).resolve().parents[1]))
def git(*a): return subprocess.run(['git','-C',str(WT),*a],capture_output=True,text=True).stdout
since=args[args.index('--since')+1] if '--since' in args else git('describe','--tags','--abbrev=0','--match',f'book{N}-draft-*').strip()
split='--split' in args; excerpt='--excerpt' in args
m=re.match(rf'book{N}-draft-(\d+)(?:\.(\d+))?$',since); major,minor=(int(m.group(1)),int(m.group(2) or 0)) if m else (0,0)
work=f'{major}.{minor+1}'
dirs={1:['manuscript/part-1-whos-the-girl','manuscript/part-2-death-of-the-first-crusade','manuscript/part-3-forever-in-time'],2:['manuscript/book-2-entropy'],3:['manuscript/book-3-silence']}[N]
titles={1:'Book 1 · Stone of Melancholia',2:'Book 2 · The Book of Entropy',3:'Book 3 · The Book of Silence'}
files=[f for f in git('diff','--name-only',since,'HEAD','--',*dirs).split('\n') if f.endswith('.md')]
# uncommitted edits count too
files+= [f for f in git('diff','--name-only','--',*dirs).split('\n') if f.endswith('.md') and f not in files]
files=sorted(set(files))
def clean(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    return [p.strip() for p in re.split(r'\n\s*\n',t) if p.strip()]
log=[l for l in git('log','--format=- %h %s',f'{since}..HEAD').split('\n') if l.strip() and 'Co-' not in l]
head=[f'# Nevermere · {titles[N]} · Draft {work} (working)',f'',f'Working text, not an official render. Locked base: `{since}`. {datetime.date.today():%d %B %Y}.',
      f'Scenes changed since the lock: {len(files)}. Paragraphs marked `§ changed` differ from the locked text; everything else is as locked.','', '## Commits since the lock','']+ (log or ['- (uncommitted working edits)'])+['']
out.mkdir(parents=True,exist_ok=True); written=[]
def render(f):
    new=clean((WT/f).read_text()); old=clean(git('show',f'{since}:{f}'))
    sm=difflib.SequenceMatcher(None,old,new,autojunk=False); changed=set()
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal': changed.update(range(j1,j2))
    body=[]; keep=set(changed)
    if excerpt:
        for j in changed: keep.update({j-1,j+1})
    last=-2
    for j,p in enumerate(new):
        if excerpt and j not in keep: continue
        if excerpt and j-last>1 and last>=0: body.append('[...]'); body.append('')
        if j in changed: body.append('§ changed')
        body.append(p); body.append(''); last=j
    return f'\n\n## {f}\n\n'+'\n'.join(body)
if split:
    for f in files:
        o=out/f'Nevermere-B{N}-draft-{work}-wip-{pathlib.Path(f).stem}.md'; o.write_text('\n'.join(head)+render(f)); written.append(o)
    o=out/f'Nevermere-B{N}-draft-{work}-wip-00-CHANGES.md'; o.write_text('\n'.join(head)+'\n'.join(f'- {f}' for f in files)+'\n'); written.append(o)
else:
    o=out/f'Nevermere-Book-{N}-draft-{work}-wip.md'; o.write_text('\n'.join(head)+''.join(render(f) for f in files)); written.append(o)
for o in written: print(o.name, o.stat().st_size//1024,'KB')
