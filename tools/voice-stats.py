#!/usr/bin/env python3
"""voice-stats.py <file.md>... [--targets] [--narrator lamar|sophie|hannah|hark]  — per-file narrator statistics (Lamar default)
(voice/lamar-voice.md § Checkable rules). Header comments stripped; quoted speech stripped for the sentence rows.
With --targets, marks rows that miss the Book 2 target with '!'."""
import sys,re,pathlib,statistics
files=[a for a in sys.argv[1:] if not a.startswith('--')]; T='--targets' in sys.argv
NARR=sys.argv[sys.argv.index('--narrator')+1] if '--narrator' in sys.argv and sys.argv[sys.argv.index('--narrator')+1] in ('sophie','hannah','hark') else 'lamar'
files=[f for f in files if f not in ('sophie','lamar','hannah','hark')]
def narration(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S); t=re.sub(r'^#.*$','',t,flags=re.M)
    return t
def sents(t):
    t=re.sub(r'"[^"]*"|“[^”]*”','',t); t=re.sub(r'\*','',t)
    s=re.split(r'(?<=[.!?])\s+(?=[A-Z])',t)
    return [x.strip() for x in s if len(x.split())>0]
R=[
 ('words',None,None),
 ('mean sentence',lambda t,S:round(statistics.mean(len(s.split()) for s in S),1),lambda v:v<=15),
 ('sentences 60+ words',lambda t,S:sum(len(s.split())>=60 for s in S),lambda v:v<=2),
 ('"I" openers %',lambda t,S:round(100*sum(bool(re.match(r"I\b",s)) for s in S)/max(1,len(S))),lambda v:v<=25),
 ('three "I" sentences in a row',lambda t,S:sum(1 for i in range(len(S)-2) if all(re.match(r"I\b",S[j]) for j in (i,i+1,i+2))),lambda v:v==0),
 ('", and" per 1k',lambda t,S:round(1000*len(re.findall(r', and\b',t))/max(1,len(t.split())),1),lambda v:v<=15),
 ('filing (beside/column/lay it over/put it away)',lambda t,S:len(re.findall(r'\b(put|place|set|lay|laid)\b[^.]{0,30}\bbeside\b|\bcolumn\b|\blay it over\b|\bput (it|that|them) away\b',t)),lambda v:v==0),
 ('smell as knowledge',lambda t,S:len(re.findall(r'\b(smell|smelt|smelled|nose)\b',t)),lambda v:v==0),
 ('"I want that/you to" meta',lambda t,S:len(re.findall(r'\bI want (that|you to|to be exact|it (said|exact|plain|placed))',t)),lambda v:v<=1),
 ('telling-about-telling',lambda t,S:len(re.findall(r'\bI (will|am going to|am) (give|tell|giving|telling) you\b',t)),lambda v:v<=2),
 ('"I have told you"',lambda t,S:len(re.findall(r'\bI have told you\b',t)),lambda v:v<=2),
 ('refusal (I will not / I am not going to)',lambda t,S:len(re.findall(r'\bI (will not|am not going to)\b',t)),lambda v:v<=3),
 ('"dress" metaphor',lambda t,S:len(re.findall(r'\bdress(ing)? (it|that|this)\b|\bnot dress\b',t)),lambda v:v==0),
 ('"That is/was" opener',lambda t,S:sum(bool(re.match(r'That (is|was)\b',s)) for s in S),lambda v:v<=1),
 ('"Here is" opener',lambda t,S:sum(bool(re.match(r'Here is\b',s)) for s in S),lambda v:v<=1),
 ('"That is the chapter"',lambda t,S:len(re.findall(r'That is the chapter',t)),lambda v:v==0),
 ('"I have thought/decided since"',lambda t,S:len(re.findall(r'\bI have (thought|decided|wondered|come to think) since\b',t)),lambda v:v<=1),
 ('"never once"',lambda t,S:len(re.findall(r'\bnever once\b',t)),lambda v:v<=2),
 ('"the way ..." comparison',lambda t,S:len(re.findall(r'\bthe way (you|he|she|a|an|one|they|I|it|we)\b',t)),lambda v:v<=2),
 ('since (conj.)',lambda t,S:len(re.findall(r'\bsince\b',t)),lambda v:v<=8),
 ('"not known to me"',lambda t,S:len(re.findall(r'not known to me',t)),lambda v:v<=1),
 ('quotation marks',lambda t,S:len(re.findall(r'["“”]',t)),lambda v:v==0),
 ('"You thought it was"',lambda t,S:len(re.findall(r'\bYou thought it was\b',t)),lambda v:v<=1),
 ('"The exit ... was"',lambda t,S:len(re.findall(r'\b[Tt]he exit\b',t)),lambda v:v<=2),
 ('durations (minutes/hours/seconds with a number)',lambda t,S:len(re.findall(r'\b(\w+(?:-\w+)?|\d+) (minutes?|hours?|seconds?)\b',t)),None),
 ('sections opening on a time',lambda t,S:None,None),
]

SOPHIE_ROWS=[
 ('"I knew"',lambda t,S:len(re.findall(r'\bI knew\b',t)),lambda v:v<=5),
 ('then/now I understand',lambda t,S:len(re.findall(r'(did not understand|did not know) (it )?then|I understand (it )?now|now I do\b',t)),lambda v:v<=1),
 ('trailers (I will come to / I am going to)',lambda t,S:len(re.findall(r'\bI (will|am going to) come to\b|\bI am going to\b',t)),lambda v:v<=2),
 ('day names (the Weekday)',lambda t,S:len(re.findall(r'\bthe (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b',t)),lambda v:v<=2),
 ('clock times',lambda t,S:len(re.findall(r"\b(half|quarter) past\b|\bo'clock\b|\b(a little|just) (before|after) (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|noon|midnight)\b",t)),lambda v:v==0),
 ('operative words (report/checking/arrange)',lambda t,S:len(re.findall(r'\b(report|checking|arrange that|the count came out)\b',t)),lambda v:v<=1),
 ('passive dodges (will not be said/told)',lambda t,S:len(re.findall(r'\bwill not be (said|told|given|written)\b|\b\w+ (he|she) got\.',t)),lambda v:v==0),
 ('auditor you (as you know / you will want)',lambda t,S:len(re.findall(r'\bas you know\b|\byou will (want|have|not get)\b',t)),lambda v:v<=1),
 ('Laurel addressed (You used to / You were)',lambda t,S:len(re.findall(r'\bYou (used to|were|drew|told him|know the)\b',t)),lambda v:v>=1),
 ('"the boy"',lambda t,S:len(re.findall(r'\bthe boy\b',t)),None),
 ('ownership refusal (is his/hers/theirs)',lambda t,S:len(re.findall(r'\bis (his|hers|theirs)\b',t)),lambda v:v<=3),
]

if NARR=='sophie':
    R=[r for r in R if r[0] not in ('"You thought it was"','"The exit ... was"','"not known to me"')]+SOPHIE_ROWS
    # Sophie targets differ on a few shared rows
    SOPH_T={'mean sentence':lambda v:14<=v<=18,'sentences 60+ words':lambda v:v<=5,'"I" openers %':lambda v:18<=v<=30,'", and" per 1k':lambda v:v<=32,'refusal (I will not / I am not going to)':lambda v:v<=2,'"I have told you"':lambda v:v<=1,'"I want that/you to" meta':lambda v:v==0,'smell as knowledge':lambda v:v==0,'durations (minutes/hours/seconds with a number)':lambda v:v<=2}
    R=[(n,f,SOPH_T.get(n,ok)) for n,f,ok in R]

if NARR=='hannah':
    # Hannah (voice/hannah-voice.md § Checkable rules): the long composed sentence, the stranger addressed, nothing of the other three.
    HANNAH_ROWS=[
     ('short sentences (<=6 words) per 1k',lambda t,S:round(1000*sum(len(s.split())<=6 for s in S)/max(1,len(t.split())),1),lambda v:v<=2),
     ('reader "you"',lambda t,S:len(re.findall(r'\b[Yy]ou\b',t)),lambda v:2<=v<=4),
     ('"dear reader" / "you who"',lambda t,S:len(re.findall(r'\bdear reader\b|\byou who\b',t,flags=re.I)),lambda v:v==0),
     ('em dashes',lambda t,S:t.count('\u2014'),lambda v:v==0),
     ('other narrators (sniff/column/Joel/the Thursday/clock/I knew/second time)',lambda t,S:len(re.findall(r"\b(sniff\w*|column|Joel|the (Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day|\d{1,2}:\d{2}|I knew|the second time of)\b",t)),lambda v:v==0),
     ('withholding flourish (I cannot tell you / there are things / you will learn)',lambda t,S:len(re.findall(r"\bI cannot tell you\b|\bthere are things\b|\byou will (learn|see|understand)\b",t)),lambda v:v==0),
     ('the train mentioned',lambda t,S:len(re.findall(r'\btrain\b',t)),lambda v:v==1),
     ('"as if"',lambda t,S:len(re.findall(r'\bas if\b',t)),lambda v:v<=4),
     ('summary sentences (paragraph-final general present) per 1k',lambda t,S:round(1000*sum(1 for para in re.split(r'\n\s*\n',t) for last in [sents(para)[-1:]] if last and re.search(r'\b(is|are|has|have|do|does)\b',last[0]) and not re.search(r'\b(I|he|she|we|they|you)\b',last[0]))/max(1,len(t.split())),1),lambda v:v<=1),
     ('own feelings stated (I felt / I was afraid / I loved / I wanted)',lambda t,S:len(re.findall(r"\bI (felt|was afraid|loved|wanted|hated|was happy|was glad)\b",t)),lambda v:v<=2),
    ]
    keep=('words','mean sentence','sentences 60+ words','"I" openers %','three "I" sentences in a row','", and" per 1k','smell as knowledge','"I have told you"','refusal (I will not / I am not going to)')
    R=[r for r in R if r[0] in keep]+HANNAH_ROWS
    HAN_T={'mean sentence':lambda v:20<=v<=26,'sentences 60+ words':lambda v:v<=8,'"I" openers %':lambda v:v<=12,'", and" per 1k':None,'smell as knowledge':lambda v:v==0,'"I have told you"':lambda v:v==0,'refusal (I will not / I am not going to)':lambda v:v<=1}
    R=[(n,f,HAN_T.get(n,ok)) for n,f,ok in R]
if NARR=='hark':
    # Hark (voice/hark-voice.md § Checkable rules): principle, instance, correction; never raises his voice, never asks forgiveness.
    def maxims(t,S):
        n=0
        for para in re.split(r'\n\s*\n',t):
            last=sents(para)[-1:]
            if last and re.search(r'\b(is|are|has|have|does|do|keeps|wins|lasts|costs)\b',last[0]) and not re.search(r'\b(I|he|she|we|they|you|him|her|them|me|us|my|his|hers|their|our)\b',last[0]) and not re.search(r'\b1\d{3}\b|\b2\d{3}\b',last[0]): n+=1
        return round(1000*n/max(1,len(t.split())),1)
    HARK_ROWS=[
     ('exclamation marks',lambda t,S:t.count('!'),lambda v:v==0),
     ('em dashes',lambda t,S:t.count('\u2014'),lambda v:v==0),
     ('asks forgiveness (forgive me/I am sorry/apologise/I regret)',lambda t,S:len(re.findall(r'\bforgive me\b|\bI am sorry\b|\bI apologi[sz]e\b|\bI regret\b',t,flags=re.I)),lambda v:v==0),
     ('"I remember/recall"',lambda t,S:len(re.findall(r'\bI (remember|recall|recalled|remembered)\b',t)),lambda v:v==0),
     ('"I have it" (recall stated)',lambda t,S:len(re.findall(r'\bI have (it|that|all of it|them)\b(?! (from|in|on|by))',t)),lambda v:v<=2),
     ('refusal (I am not going to / I will not give|say|tell|write)',lambda t,S:len(re.findall(r'\bI (am not going to|will not (give|say|tell|write|mark|name))\b',t)),lambda v:v<=2),
     ('maxims per 1k (para-final general present, no person)',maxims,lambda v:v<=4),
     ('rhetorical questions',lambda t,S:t.count('?'),lambda v:v<=3),
     ('address (you two / the two of you)',lambda t,S:len(re.findall(r'\byou two\b|\bthe two of you\b|\bboth of you\b',t,flags=re.I)),lambda v:v<=3),
     ('other "you" (outside quotes)',lambda t,S:len(re.findall(r'\b[Yy]ou\b',re.sub(r'"[^"]*"|“[^”]*”','',t)))-len(re.findall(r'\byou two\b|\bthe two of you\b|\bboth of you\b',t,flags=re.I)),lambda v:v<=12),
     ('"god"',lambda t,S:len(re.findall(r'\bgod\b',t,flags=re.I)),None),
     ('quotation marks',lambda t,S:len(re.findall(r'["“”]',t)),lambda v:v<=8),
     ('other narrators (sniff/column/Joel/the Thursday/clock/I knew/second time of/set it down/how things work)',lambda t,S:len(re.findall(r"\b(sniff\w*|column|Joel|the (Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day|\d{1,2}:\d{2}|I knew|the second time of|set it down|how things work|dear reader)\b",t)),lambda v:v==0),
     ('years as digits',lambda t,S:len(re.findall(r'\b(1\d{3}|2\d{3}|\d,\d{3})\b',t)),None),
    ]
    keep=('words','mean sentence','sentences 60+ words','"I" openers %','three "I" sentences in a row','", and" per 1k','smell as knowledge','"I have told you"','"the way ..." comparison','"That is/was" opener','"which is/was"')
    R=[r for r in R if r[0] in keep]+HARK_ROWS
    HARK_T={'mean sentence':lambda v:14<=v<=20,'sentences 60+ words':lambda v:v<=3,'"I" openers %':lambda v:v<=20,'", and" per 1k':None,'smell as knowledge':None,'"I have told you"':lambda v:v==0}
    R=[(n,f,HARK_T.get(n,ok)) for n,f,ok in R]
hdr=['measure']+[pathlib.Path(f).stem[:14] for f in files]
rows=[]
for name,fn,ok in R:
    row=[name]
    for f in files:
        t=narration(pathlib.Path(f).read_text()); S=sents(t)
        if name=='words': v=len(t.split())
        elif name.startswith('sections opening'):
            secs=[s.strip() for s in re.split(r'\n---\n',t) if s.strip()]
            first=[re.sub(r'\s+',' ',s).split('.')[0] for s in secs]
            n=sum(bool(re.search(r'\b(morning|evening|night|noon|midnight|dawn|dusk|o\'clock|past|minutes?|hour|a little (before|after)|quarter|half|late|early|first grey|first light|after|before|[0-9]|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|the (Saturday|Sunday|Monday|Tuesday|Wednesday|Thursday|Friday))\b',x,re.I)) for x in first)
            v=f'{n}/{len(secs)}'
        else: v=fn(t,S)
        mark='' if (not T or ok is None or isinstance(v,str) or ok(v)) else ' !'
        row.append(f'{v}{mark}')
    rows.append(row)
w=[max(len(str(r[i])) for r in rows+[hdr]) for i in range(len(hdr))]
for r in [hdr]+rows: print('  '.join(str(c).ljust(w[i]) for i,c in enumerate(r)))
