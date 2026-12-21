#!/usr/bin/env python3
"""Sentence-shape lint. NOTE for revisers: a synonym swap keeps the shape ("the way" -> "as/like"; "That is" -> "There is";
"the only" -> "the one"; "I know now" -> "Now I know"). The caps on those swaps are here so a pass cannot hide one shape under another.
 for Nevermere prose (voice/sentence-shapes.md).
Usage: python3 tools/shapes.py <file.md> [more files]   (add -l to list the lines for each over-cap pattern)
Counts recurring constructions (case-insensitive) per 1,000 prose words (headers and <!-- --> comments stripped) against the caps."""
import re, sys
CAPS = {  # pattern name: (regex, cap per 1,000 words)
 'the way':                 (r'\bthe way\b', 0.6),
 'That is / That was opener':(r'(?m)(^|[.;!?] )(That is|That was)\b', 0.5),
 'the thing':               (r'\bthe thing\b', 0.4),
 'and I did/do not':        (r'\band I (did|do) not\b', 0.5),
 'which is/was':            (r'\bwhich (is|was)\b', 0.4),
 'a man/woman who|with':    (r'\ba (man|woman|boy|girl) (who|with)\b', 0.3),
 'the only':                (r'\bthe only\b', 0.4),
 'I know now/that | Now I know': (r'\bI know (now|that)\b|\bNow I know\b', 0.15),
 'There is/was the (opener)': (r'(?m)(^|[.;!?] )There (is|was) the\b', 0.3),
 'the one <noun> (piece/part/habit/person/place...)': (r'\bthe one (piece|part|habit|person|place|lie|slip|word|time|day|night|room|hand|thing|wrong)\b', 0.3),
 'like a/an ... (comparison)': (r'\blike (a|an|the)\b', 1.5),
 'as if':                   (r'\bas if\b', 0.3),
 'I think':                 (r'\bI think\b', 0.3),
 'the kind of':             (r'\bthe kind of\b', 0.1),
 'which is to say':         (r'\bwhich is to say\b', 0.05),
 'and stopped/stayed/said nothing.': (r'\b(and stopped|and stayed|said nothing)\.', 0.1),
}
def prose(path):
    t = re.sub(r'<!--.*?-->', '', open(path).read(), flags=re.S)
    return '\n'.join(l for l in t.splitlines() if not l.startswith('#'))
def main():
    files = [a for a in sys.argv[1:] if a != '-l']; listing = '-l' in sys.argv
    for f in files:
        txt = prose(f); w = max(1, len(txt.split())); over = []
        print(f'== {f}  ({w:,} prose words)')
        for name, (rx, cap) in CAPS.items():
            hits = list(re.finditer(rx, txt, re.I)); rate = 1000 * len(hits) / w
            flag = 'OVER' if rate > cap else 'ok  '
            print(f'  {flag} {name:36s} {len(hits):4d}  {rate:5.2f}/1k  (cap {cap})')
            if listing and rate > cap:
                for m in hits:
                    s = txt.rfind('\n', 0, m.start()) + 1; e = txt.find('\n', m.end()); e = len(txt) if e < 0 else e
                    print('        ' + txt[s:e].strip()[:160])
if __name__ == '__main__': main()
