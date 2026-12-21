#!/usr/bin/env python3
"""hannah-split.py <chapter.md> [--over N] — splits sentences longer than N words (default 40) at the first '; ' or at
', and <subject>' when both halves are long enough. Leaves dialogue alone. Prints how many it split. Re-read afterward:
a split at ', and that' can leave a fragment."""
import re,sys
p=sys.argv[1]; N=int(sys.argv[sys.argv.index('--over')+1]) if '--over' in sys.argv else 40
s=open(p).read()
m=re.search(r'^\*[^*\n]+\*\s*$',s,re.M); head,body=s[:m.end()],s[m.end():]
subj=r'(the|he|she|I|we|they|it|my|his|her|there|nobody|one|once|then|at|in|out|under|on|from|a|an|sir|their|by|what|whatever|so|this|now|nothing|neither|two|everyone|mr|mrs|each|lettie|amos|tom|marian|clara|nell|fairway)'
n=0; out=[]
for para in body.split('\n\n'):
    sents=re.split(r'(?<=[.!?])\s+',para); new=[]
    for x in sents:
        if len(x.split())>N and not x.lstrip().startswith('"') and '"' not in x:
            done=False
            if '; ' in x:
                i=x.index('; '); a,b=x[:i],x[i+2:]
                if len(a.split())>=9 and len(b.split())>=9: x=a+'. '+b[0].upper()+b[1:]; done=True; n+=1
            if not done:
                for mm in re.finditer(r', and (?=%s\b)'%subj, x, flags=re.I):
                    a=x[:mm.start()]; b=x[mm.end():]
                    if len(a.split())>=14 and len(b.split())>=11 and not re.match(r'(that|which|who)\b',b):
                        x=a+'. '+b[0].upper()+b[1:]; n+=1; break
        new.append(x)
    out.append(' '.join(new))
open(p,'w').write(head+'\n\n'.join(out)); print('split',n)
