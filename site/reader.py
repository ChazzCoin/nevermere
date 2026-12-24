"""Book One, read from the manuscript: twenty-two days, with what goes beside them.

The words are never kept here. They come from the folders named in content/settings.json
every time the site is built, so a new draft is a rebuild away. The notes, pictures and
sounds that go with a day are in content/journal/, one file for each day.
"""
import datetime, functools, glob, html, json, os, re

esc = lambda s: html.escape(s or '', quote=True)
PARTS = {1: ('Part One', 'Who’s the Girl?'), 8: ('Part Two', 'Death of the First Crusade'), 15: ('Part Three', 'Forever in Time')}
DAYS = range(1, 23)
SOUNDS = ('water', 'wind', 'fire', 'fall', 'under', 'none')
date = lambda n: datetime.date(2002, 12, n)
long_date = lambda n: date(n).strftime('%A, December ') + str(n)
short_date = lambda n: 'December %d' % n


def curl(s):
    """Straight quotes to curly ones, a letter for a letter."""
    s = re.sub(r"'(?=(?:em|til|tis|twas|cause|n|round|\d0s|\d\d)\b)", '’', s)
    out = ''
    for i, c in enumerate(s):
        if c in '"\'':
            a, b = s[i - 1:i], s[i + 1:i + 2]
            opens = b.strip() and (not a.strip() or a in '([“‘' or (a in '—-' and b.isalnum()))
            c = ('“' if opens else '”') if c == '"' else ('‘' if opens else '’')
        out += c
    return out


def runs(md):
    """A paragraph of the manuscript as (its plain words, the style of every letter)."""
    text, style, now, i = '', [], [False, False], 0
    while i < len(md):
        m = re.match(r'\*+', md[i:])
        if m and len(m[0]) <= 3:
            n = len(m[0])
            if n & 1:
                now[0] = not now[0]
            if n & 2:
                now[1] = not now[1]
            i += n
            continue
        text += md[i]
        style.append(tuple(now))
        i += 1
    if any(now):
        raise ValueError('a * is never closed in “%s…”' % text[:60])
    return curl(text), style


@functools.lru_cache(1)
def entries(folders):
    """{day: [paragraph or None]}. A paragraph is (words, styles) and None is a pause."""
    out = {}
    for d in folders:
        for p in sorted(glob.glob(os.path.expanduser(d) + '/part-[123]-*/*.md')):
            m = re.search(r'-dec-(\d\d)-', os.path.basename(p))
            if not m:
                continue
            day = out.setdefault(int(m[1]), [])
            with open(p, encoding='utf-8') as f:
                t = re.sub(r'<!--.*?-->', '', f.read(), flags=re.S)
            day.append(None)
            for q in re.split(r'\n\s*\n', t):
                q = re.sub(r'\s+', ' ', q).strip()
                if not q or q.startswith('# ') or re.fullmatch(r'\*\*\w+, December \d+, 2002\.\*\*|\*?End scene\.?\*?', q):
                    continue
                if q == '---' or q.startswith('#'):
                    day.append(None)
                    continue
                q = re.sub(r'(\w-) (?=\w)', r'\1', q)
                day.append(runs(q))
    for n, day in out.items():      # one pause at a time, and none at either end
        keep = [q for i, q in enumerate(day) if q or (i and day[i - 1])]
        while keep and not keep[-1]:
            keep.pop()
        out[n] = [q for i, q in enumerate(keep) if q or i]
    return out


def flat(s):
    return re.sub(r'\s+', ' ', curl(s.replace('*', ''))).strip()


def find(day, phrase):
    """(paragraph, start, end) of the first place a day says something, or None."""
    p = flat(phrase)
    for i, q in enumerate(day):
        if q and p and p in q[0]:
            k = q[0].index(p)
            return i, k, k + len(p)


def page_of(book, quote):
    """Which day and paragraph a quoted line is on."""
    q = flat(quote).strip('“”')
    for t in (q, q.rstrip('.'), re.split(r'(?<=[.?!]) ', q)[0]):
        for n in sorted(book):
            at = find(book[n], t)
            if at:
                return n, at[0]


def day_file(n):
    return 'journal/%02d' % n


def problems(book, load, known, link, keep):
    """What is wrong with the files in content/journal. known(picture) is its real path."""
    bad = []
    if sorted(book) != list(DAYS):
        return ['The journal has %s. Book One runs from December 1 to December 22. See “manuscript” in content/settings.json.' % (
            'days %s' % ', '.join(map(str, sorted(book))) if book else 'no pages, because no manuscript was found')]
    told = ''       # every word the reader has read so far
    for n in DAYS:
        at, d, day = day_file(n), load(day_file(n)), book[n]
        so_far = lambda i: told + ' '.join(q[0] for q in day[:i + 1] if q)

        def early(words, i, what):
            """A name from keep-off.json can stand beside the text once the text itself has said it."""
            for m in keep.finditer(words):
                if not re.search(r'\b%s\b' % re.escape(m[1]), so_far(i), re.I):
                    bad.append('%s: %s says “%s” before the journal does' % (at, what, m[1]))

        def picture(p, i, what):
            f = known(p)
            if not f:
                bad.append('%s: no picture called “%s”' % (at, p))
            else:
                early(re.sub(r'[-_]', ' ', os.path.basename(f)), i, what)
        picture(d['picture'], -1, 'the picture at the top')
        used, was = {}, (-1, 0)
        for x in d['notes']:
            w = find(day, x['on'])
            if not w:
                bad.append('%s: the journal does not say “%s” that day, so its note has nowhere to go' % (at, x['on']))
                continue
            if w[0] in used:
                bad.append('%s: two notes in one paragraph, on “%s” and “%s”' % (at, used[w[0]], x['on']))
            used[w[0]] = x['on']
            early(x.get('text', ''), w[0], 'the note on “%s”' % x['on'])
            if x.get('picture'):
                picture(x['picture'], w[0], 'the picture beside “%s”' % x['on'])
            if x.get('to'):
                link(at, x['to'])
                if not x.get('label'):
                    bad.append('%s: the link beside “%s” has no words on it' % (at, x['on']))
            b = x.get('back')
            if b and not (0 < b['day'] < n and find(book[b['day']], b['line'])):
                bad.append('%s: “%s” is not on December %s' % (at, b['line'], b['day']))
            if not b and not x.get('text'):
                bad.append('%s: the note on “%s” is empty' % (at, x['on']))
        for x in d.get('pictures', []):
            w = find(day, x['after'])
            if w:
                picture(x['picture'], w[0], 'the picture after “%s”' % x['after'])
            else:
                bad.append('%s: the journal does not say “%s” that day, so its picture has nowhere to go' % (at, x['after']))
        for x in d.get('sounds', []):
            if x['sound'] not in SOUNDS:
                bad.append('%s: there is no sound called “%s”' % (at, x['sound']))
            if not find(day, x['from']):
                bad.append('%s: the journal does not say “%s” that day, so its sound has nowhere to start' % (at, x['from']))
        told = so_far(len(day)) + ' '
    return bad


def prose(q, spot):
    """A paragraph as HTML. spot is (start, end, the tag that opens there)."""
    text, style = q
    out, now = '', (False, False)
    a, b, tag = spot or (-1, -1, '')

    def turn(to):
        s = ('</em>' if now[0] else '') + ('</strong>' if now[1] else '')
        return s + ('<strong>' if to[1] else '') + ('<em>' if to[0] else '')
    for i, c in enumerate(text):
        if i in (a, b):
            out += turn((False, False))
            now = (False, False)
            out += tag if i == a else '</span>'
        if style[i] != now:
            out += turn(style[i])
            now = style[i]
        out += esc(c)
    return out + turn((False, False)) + ('</span>' if b == len(text) else '')


def render(book, load, img, faces, names):
    """All twenty-two days. img(picture, **how) makes a picture; names gives the walk's places their names."""
    out = []
    for n in DAYS:
        d, day = load(day_file(n)), book[n]
        notes, after, sound, been = {}, {}, {}, []
        for k, x in enumerate(d['notes']):
            i, a, b = find(day, x['on'])
            notes[i] = (k, a, b, x)
            to = (x.get('to') or '').lstrip('#')
            if to in names and to not in been:
                been.append(to)
        for x in d.get('pictures', []):
            after.setdefault(find(day, x['after'])[0], []).append(x)
        for x in d.get('sounds', []):
            sound[find(day, x['from'])[0]] = x['sound']
        body, words = '', sum(len(q[0].split()) for q in day if q)
        for i, q in enumerate(day):
            if not q:
                body += '<div class="j-rest" role="separator"></div>'
                continue
            note, spot = '', None
            if i in notes:
                k, a, b, x = notes[i]
                me = 'n%d-%d' % (n, k)
                spot = (a, b, '<span class="j-w" role="button" tabindex="0" aria-expanded="false" aria-controls="%s">' % me)
                p, inner = x.get('picture'), ''
                if p:
                    face = faces.get(p) or ((None, 50) if p.startswith('People/') else None)
                    inner += '<div class="%s">%s</div>' % ('j-face' if face else 'j-place', img(p, crop=face and face[0], w=700, alt='', sizes='300px', style='object-position:%s%% 30%%' % face[1] if face else ''))
                if x.get('text'):
                    inner += '<p>%s</p>' % esc(curl(x['text']))
                if x.get('back'):
                    m = x['back']['day']
                    line = flat(x['back']['line'])
                    inner += '<blockquote>%s</blockquote><a class="j-back" href="#book/%d/%d">Back on %s</a>' % (esc(line if line[:1] == '“' else '“%s”' % line), m, find(book[m], x['back']['line'])[0], short_date(m))
                if x.get('to'):
                    inner += '<a href="#%s">%s</a>' % (esc(x['to'].lstrip('#')), esc(x['label']))
                note = '<aside class="j-n" id="%s">%s</aside>' % (me, inner)
            body += '<div class="j-b" id="p%d-%d"%s>%s<p>%s</p></div>' % (n, i, ' data-s="%s"' % sound[i] if i in sound else '', note, prose(q, spot))
            for x in after.get(i, []):
                body += '<figure class="j-pl">%s<figcaption>%s</figcaption></figure>' % (img(x['picture'], alt=x['caption'], sizes='(max-width:1180px) 100vw, 990px'), esc(curl(x['caption'])))
        part = '<p class="j-part">%s, <i>%s</i></p>' % PARTS[n] if n in PARTS else ''
        end = '<p class="next">Next, <a href="#book/%d">%s</a></p>' % (n + 1, long_date(n + 1)) if n < 22 else '<p class="next">That is the whole book. <a href="#book/1">Go back to the first night</a></p>'
        walked = '<p class="j-been">Stand where it happened: %s</p>' % ', '.join('<a href="#%s">%s</a>' % (i, esc(names[i][0].lower() + names[i][1:] if names[i].startswith(('The ', 'Under ', 'Inside ', 'A ')) else names[i])) for i in been) if been else ''
        out.append('<article class="j-day" id="d%d" data-n="%d" aria-label="%s"><header>%s<div>%s<h1>%s</h1><p>%s</p></div></header><div class="j-text">%s<footer>%s%s</footer></div></article>' % (
            n, n, long_date(n), img(d['picture'], alt='', style='filter:brightness(%s)' % d['light'] if d.get('light') else ''), part, long_date(n).replace(', ', ',<br>'), '%d minutes to read' % round(words / 230), body, walked, end))
    strip = ''.join('<a href="#book/%d" data-n="%d" aria-label="%s"%s><span>%s</span></a>' % (n, n, long_date(n), ' class="wk"' if n in (8, 15, 22) else '', long_date(n)) for n in DAYS)
    return '<nav class="j-strip" aria-label="Days">%s</nav><div class="j-tools"><button id="lamp" aria-pressed="false">Read by lamplight</button><button id="bare" aria-pressed="false">Hide the notes</button><button id="hear" aria-pressed="false">Turn the sound on</button><a href="#book">All twenty-two days</a></div>%s' % (strip, ''.join(out))


def calendar(book, load, img):
    """December 2002 as it fell: it began on a Sunday, so each part of the book is a week."""
    out = ''
    for n in DAYS:
        if n in PARTS:
            out += '<h2>%s</h2>' % PARTS[n][1]
        out += '<a href="#book/%d" data-n="%d" aria-label="%s">%s<b>%d</b></a>' % (n, n, long_date(n), img(load(day_file(n))['picture'], alt='', sizes='(max-width:900px) 100vw, 180px'), n)
    return '<nav class="j-cal" aria-label="The days">%s<p id="calnote">One entry for each day. They light as you read them.</p></nav>' % out
