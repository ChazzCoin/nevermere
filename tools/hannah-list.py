#!/usr/bin/env python3
"""hannah-list.py <chapter.md> [--long N] — lists the sentences a Hannah chapter must recast: long (>=N words, default 55),
short (<=6), "I" openers, other-narrator markers, feelings, and the shapes.py-style phrases. Body = text after the first
'*...*' date line. Companion to voice-stats.py --narrator hannah."""
import re,sys
p=sys.argv[1]; N=int(sys.argv[sys.argv.index('--long')+1]) if '--long' in sys.argv else 55
s=open(p).read(); s=re.sub(r'<!--.*?-->','',s,flags=re.S)
m=re.search(r'^\*[^*\n]+\*\s*$',s,re.M); body=s[m.end():] if m else s
sents=[x for x in re.split(r'(?<=[.!?])\s+',body) if x.strip()]
print(len(sents),'sentences')
for x in sents:
    if len(x.split())>=N: print('LONG',len(x.split()),x[:110])
for x in sents:
    if len(x.split())<=6: print('SHORT',x)
print('I-OPEN',[x[:45] for x in sents if re.match(r'^"?I\b',x)])
print('MARK',[x[:70] for x in sents if re.search(r"\bI knew\b|second time|o'clock|\bcolumn|sniff|\bJoel\b|\bthe (Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day\b|\bat (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",x)])
print('FEEL',[x[:70] for x in sents if re.search(r'I felt|I was afraid|I loved|I wanted',x)])
print('SHAPE',[(k,x[:60]) for x in sents for k in ('a man who','a woman who','a man with','which is','which was','which is to say','the only','I think','as if','the way ','and I did not','and I do not','the thing','the kind of') if k in x])
print('YOU',sum(1 for x in sents if re.search(r'\b[Yy]ou\b|\byour\b',x)))
print('TRAIN',sum(x.lower().count('train') for x in sents))
