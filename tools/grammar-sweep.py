#!/usr/bin/env python3
"""grammar-sweep.py <file>...  Mechanical checks for objective errors in manuscript prose (header comments skipped).
Reports, never edits: doubled words, double spaces, space before punctuation, unbalanced double quotes in a paragraph,
straight quotes where the file uses curly (or the reverse), a stray lowercase after a sentence end inside narration,
common misspellings, and 'a' / 'an' mismatches. Each line: file:line: code: excerpt."""
import sys,re
MISS={'recieve':'receive','seperate':'separate','occured':'occurred','definately':'definitely','untill':'until','alot':'a lot','wierd':'weird','accross':'across','thier':'their','truely':'truly','grammer':'grammar','neccessary':'necessary','occassion':'occasion','recomend':'recommend','embarass':'embarrass','existance':'existence','acheive':'achieve','begining':'beginning','beleive':'believe','calender':'calendar','cemetary':'cemetery','concious':'conscious','enviroment':'environment','goverment':'government','harrass':'harass','independant':'independent','judgement?':'judgment','liason':'liaison','millenium':'millennium','noticable':'noticeable','occurence':'occurrence','persistant':'persistent','posession':'possession','priviledge':'privilege','publically':'publicly','refered':'referred','relevent':'relevant','rythm':'rhythm','sieze':'seize','suprise':'surprise','tommorow':'tomorrow','wich':'which','writting':'writing','lenght':'length','strenght':'strength','heighth':'height','greatful':'grateful','dissapoint':'disappoint','alright':'all right'}
VOWEL=re.compile(r"\b(a) ([aeio][a-z]+)\b"); AN=re.compile(r"\b(an) ([b-df-hj-np-tv-z][a-z]+)\b")
AN_OK={'hour','honest','honor','heir','herb','honour'}; A_OK={'one','once','unit','united','use','used','useful','user','usual','uniform','union','unique','university','european','eulogy','euphoria','utility','ubiquitous'}
for path in sys.argv[1:]:
    t=open(path).read()
    body=re.sub(r'<!--.*?-->',lambda m:'\n'*m.group(0).count('\n'),t,flags=re.S)
    curly=body.count('“')+body.count('”'); straight=body.count('"')
    style='curly' if curly>=straight else 'straight'
    # paragraphs: some files are hard-wrapped, so quotes balance per paragraph, not per line
    paras=[]; start=None; buf=[]
    for i,l in enumerate(body.split('\n'),1):
        if l.strip():
            if start is None: start=i
            buf.append(l.strip())
        elif buf: paras.append((start,' '.join(buf))); buf=[]; start=None
    if buf: paras.append((start,' '.join(buf)))
    for i,line in paras:
        if line.startswith('#'): continue
        out=lambda code,ex: print(f'{path}:{i}: {code}: {ex.strip()[:90]}')
        for m in re.finditer(r"\b([A-Za-z]+) \1\b",line):
            if m.group(1).lower() not in ('that','had','is','do','no','very','so','long','far','well'): out('DOUBLED',line[max(0,m.start()-30):m.end()+30])
        if '  ' in line: out('DOUBLE-SPACE',line[max(0,line.find('  ')-30):line.find('  ')+30])
        for m in re.finditer(r"\w [,.;:?!]",line): out('SPACE-BEFORE-PUNCT',line[max(0,m.start()-30):m.end()+30])
        q=line.count('“')-line.count('”')
        if q!=0 and not (q==1 and line.rstrip().endswith(('“',))): out('QUOTES-UNBALANCED',line)
        if style=='curly' and '"' in line: out('STRAIGHT-QUOTE',line[max(0,line.find('"')-30):line.find('"')+30])
        if style=='straight' and ('“' in line or '”' in line): out('CURLY-QUOTE',line[:80])
        if line.count('"')%2==1 and style=='straight': out('QUOTES-UNBALANCED',line)
        for w,fix in MISS.items():
            for m in re.finditer(r'\b'+w+r'\b',line,flags=re.I): out('SPELL '+fix,line[max(0,m.start()-30):m.end()+30])
        for m in VOWEL.finditer(line):
            if m.group(2).lower() not in A_OK: out('A-BEFORE-VOWEL',line[max(0,m.start()-30):m.end()+30])
        for m in AN.finditer(line):
            if m.group(2).lower() not in AN_OK: out('AN-BEFORE-CONSONANT',line[max(0,m.start()-30):m.end()+30])
        for m in re.finditer(r"[.!?]”? ([a-z])",line):
            pre=line[max(0,m.start()-12):m.start()+1]
            if not re.search(r'\b(Mr|Mrs|Ms|Dr|St|Jr|Sr|vs|etc|a\.m|p\.m)\.$',pre): out('LOWER-AFTER-STOP',line[max(0,m.start()-30):m.end()+30])
