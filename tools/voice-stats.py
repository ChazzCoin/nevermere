#!/usr/bin/env python3
"""voice-stats.py <file.md>... [--targets]  — per-file narrator statistics for the Lamar voice rules
(voice/lamar-voice.md § Checkable rules). Header comments stripped; quoted speech stripped for the sentence rows.
With --targets, marks rows that miss the Book 2 target with '!'."""
import sys,re,pathlib,statistics
files=[a for a in sys.argv[1:] if not a.startswith('--')]; T='--targets' in sys.argv
NARR='sophie' if '--narrator' in sys.argv and sys.argv[sys.argv.index('--narrator')+1]=='sophie' else 'lamar'
files=[f for f in files if f!='sophie' and f!='lamar']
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
