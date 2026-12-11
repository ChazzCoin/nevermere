#!/usr/bin/env python3
"""Prose statistics for a literary review (voice/literary-review.md § Numbers).
Usage: python3 tools/prose-stats.py <file.md> [more]   (-l lists the longest sentences and one-line paragraphs)
Headers and <!-- --> comments are stripped. Numbers are evidence for an editor's judgment, not a verdict."""
import re, sys, statistics as st
from collections import Counter
FILTER = re.compile(r'\bI (saw|heard|felt|knew|watched|noticed|realized|realised|could see|could hear|could feel|remember|remembered)\b')
ADV = re.compile(r'\b[a-z]+ly\b'); HEDGE = re.compile(r'\b(a little|almost|something like|a kind of|somehow|perhaps|rather)\b')
NOTBUT = re.compile(r'\bnot\b[^.;]{1,60}\bbut\b'); TRIAD = re.compile(r'\b\w+, \w+(?: \w+)?,? and \w+\b')
ITAL = re.compile(r'(?<!\*)\*[^*\n]+\*(?!\*)'); QUOTE = re.compile(r'"[^"]*"|“[^”]*”'); QMARK_IN_DIAL = re.compile(r'\?["”]')
STOP = set('the a an and or but of to in on at by for with from as is was were be been it its that this these those i you he she we they me him her them my your his our their not no so if then than when where which who what how there here out up down over under into back one two'.split())
def prose(path):
    t = re.sub(r'<!--.*?-->', '', open(path).read(), flags=re.S)
    return '\n'.join(l for l in t.splitlines() if not l.startswith('#'))
def sentences(t):
    t = re.sub(r'\s+', ' ', t)
    return [p.strip() for p in re.split(r'(?<=[.!?])["”’]?\s+(?=[A-Z"“‘])', t) if p.strip()]
def pct(n, d): return 100 * n // max(1, d)
def report(path, listing):
    t = prose(path); words = t.split(); W = max(1, len(words)); per = lambda n: 1000 * n / W
    paras = [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip() and p.strip() != '---']
    S = sentences(t); L = [len(s.split()) for s in S] or [0]
    short = sum(1 for x in L if x <= 5); long_ = sum(1 for x in L if x >= 35)
    print(f'== {path}  ({W:,} prose words, {len(paras)} paragraphs, {len(S)} sentences)')
    print(f'  sentence length: mean {st.mean(L):.1f}  median {st.median(L):.0f}  sd {st.pstdev(L):.1f}   <=5 words {short} ({pct(short,len(L))}%)   >=35 words {long_}')
    starts = Counter(s.split()[0].strip('"“‘') for s in S if s.split())
    print('  sentence openers (top 5): ' + ', '.join(f'{w} {n}' for w, n in starts.most_common(5)) + '   [guide: no opener above ~25% of sentences]')
    dial = sum(len(m) for m in QUOTE.findall(t))
    print(f'  dialogue share: {pct(dial, len(t))}% of characters')
    short_end = sum(1 for p in paras if len(sentences(p)[-1].split()) <= 6) if paras else 0
    print(f'  paragraphs ending on a sentence of <=6 words: {short_end} ({pct(short_end,len(paras))}%)   [guide: under 25%; past that the aphoristic close is a tic]')
    print(f'  -ly adverbs: {per(len(ADV.findall(t))):.1f}/1k   filter verbs (I saw/felt/knew...): {per(len(FILTER.findall(t))):.1f}/1k   [guides: adverbs under 4; filters under 3]')
    print(f'  "not X but Y" frames: {len(NOTBUT.findall(t))}   triads (a, b and c): {len(TRIAD.findall(t))}   rhetorical questions in narration: {t.count("?") - len(QMARK_IN_DIAL.findall(t))}')
    print(f'  hedges (a little, almost, something like, a kind of, somehow, perhaps, rather): {per(len(HEDGE.findall(t))):.1f}/1k   [guide: under 2]')
    print(f'  italics: {len(ITAL.findall(t))}   em dashes: {t.count(chr(8212))}   semicolons: {t.count(";")}   exclamation marks: {t.count("!")}')
    toks = [w.lower().strip('"“”‘’.,;:!?()') for w in words]
    rep = [(w, n) for w, n in Counter(w for w in toks if len(w) >= 6 and w not in STOP).most_common(40) if n >= 4]
    print('  uncommon words used 4+ times: ' + ', '.join(f'{w} {n}' for w, n in rep[:15]))
    if listing:
        print('  longest sentences:'); [print('     ', s[:200]) for s in sorted(S, key=lambda s: -len(s.split()))[:3]]
        print('  one-line paragraphs:', sum(1 for p in paras if len(sentences(p)) == 1))
if __name__ == '__main__':
    files = [a for a in sys.argv[1:] if a != '-l']
    for f in files: report(f, '-l' in sys.argv)
