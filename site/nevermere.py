#!/usr/bin/env python3
"""The Nevermere website.

  python3 site/nevermere.py build     check everything and build site/out/site
  python3 site/nevermere.py preview   the whole site as one file, site/out/Nevermere.html
  python3 site/nevermere.py studio    the editor, in your browser

Words and places are in site/content. Pictures stay in the folder named in
content/settings.json. A numbered picture ("28 Zirconia - The Market.png")
goes on that suburb's page by itself. Needs Python 3 and Pillow.
"""
import base64, functools, glob, hashlib, html, json, os, re, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
C, T, OUT = (os.path.join(HERE, d) for d in ('content', 'theme', 'out'))
NEW = OUT + '/site.new'
esc = lambda s: html.escape(s or '', quote=True)


def load(name):
    with open(os.path.join(C, name + '.json')) as f:
        return json.load(f)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


# ---------- pictures
CODE = re.compile(r'([A-Z]?)(\d+) ')  # the number at the front of a picture's name: 27, or A1


def secret(ref):
    """The word in a picture's filename that gives the story away, if there is one."""
    m = keep_off(re.I).search(re.sub(r'[-_]', ' ', os.path.splitext(os.path.basename(ref))[0]))
    return m and m[1]


def keep_off(flags=0):
    return re.compile(r'\b(%s)(?:s|’s)?\b' % '|'.join(map(re.escape, load('keep-off')['words'])), flags)


class Pictures:
    def __init__(self):
        self.root = os.path.expanduser(load('settings')['pictures'])
        self.notes = load('pictures')
        self.suburbs = [s['name'] for s in load('suburbs')['suburbs']]
        self.all = sorted(os.path.relpath(os.path.join(d, f), self.root) for d, _, fs in os.walk(self.root) for f in fs
                          if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')))
        # Numbered pictures (27, A1) go on the site by themselves: loose ones, and ones filed under a suburb.
        # Anything unnumbered, or in another folder (Melancholia, Under Nevermere), stays off until a page names it.
        self.files = sorted((f for f in self.all if CODE.match(os.path.basename(f)) and os.path.dirname(f) in [''] + self.suburbs), key=os.path.basename)

    def find(self, ref):
        """The file for a reference. A picture can move to another folder, and a numbered one can be renamed."""
        if ref in self.all:
            return ref
        name = os.path.basename(ref)
        hits = [f for f in self.all if os.path.basename(f) == name]
        m = CODE.match(name)
        if not hits and m:
            hits = [f for f in self.files if re.match(r'%s0*%d ' % (m[1], int(m[2])), os.path.basename(f))]
        return hits[0] if len(hits) == 1 else None

    def about(self, f):
        """Title and suburb, from the folder and the filename unless pictures.json says otherwise."""
        stem = os.path.splitext(os.path.basename(f))[0]
        note = self.notes.get(stem, {})
        s = CODE.sub('', stem)
        a, _, b = s.partition(' - ')
        sub, title = (a, b) if a in self.suburbs and b else (None, s.replace(' - ', ', '))
        sub = os.path.dirname(f) or sub or self.notes.get('places', {}).get(a)
        return dict(file=f, title=note.get('title', title), suburb=note.get('suburb', sub), hide=bool(note.get('hide')))

    def gallery(self):
        return [a for a in map(self.about, self.files) if not a['hide'] and not secret(a['file'])]

    def render(self, ref, crop, width, fmt, q):
        """A web copy, cached so a rebuild only touches what changed."""
        p = os.path.join(self.root, ref)
        st = os.stat(p)
        key = hashlib.sha1(repr((ref, st.st_mtime_ns, st.st_size, crop, width, fmt, q)).encode()).hexdigest()[:14]
        d = os.path.join(OUT, 'cache')
        os.makedirs(d, exist_ok=True)
        f = os.path.join(d, key + '.' + fmt)
        if not os.path.exists(f):
            i = Image.open(p).convert('RGB')
            if crop:
                i = i.crop(crop)
            if i.width > width:
                i = i.resize((width, round(i.height * width / i.width)), Image.LANCZOS)
            i.save(f, fmt.upper(), quality=q)
        return f


# ---------- the words
def norm(s):
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).replace('*', '')
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"')):
        s = s.replace(a, b)
    return re.sub(r'(\w-)\s+(?=\w)', r'\1', re.sub(r'\s+', ' ', s)).strip().lower()


@functools.lru_cache(1)
def journal():
    out = []
    for d in load('settings')['manuscript']:
        for p in sorted(glob.glob(os.path.expanduser(d) + '/part-*/*.md')):
            with open(p) as f:
                out.append(f.read())
    return norm(' '.join(out))


def in_journal(t):
    n = norm(t)
    return n in journal() or n.rstrip('.') in journal()


def places():
    order = load('walk')['order']
    have = {os.path.basename(p)[:-5] for p in glob.glob(C + '/walk/*.json')}
    return [(i, load('walk/' + i)) for i in order + sorted(have - set(order))]


def quotes():
    """Everything the site says is Clay's, and where it says it."""
    for i, s in places():
        if s.get('clay'):
            yield 'walk/' + i, s['text']
        for l in s['lamps']:
            if l.get('clay'):
                yield 'walk/' + i, l['text']

    def dig(o, at):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == 'quote' and v:
                    yield at, v
                elif k in ('sentences',) or (k == 'end' and o.get('kind') == 'count'):
                    for t in v:
                        yield at, t
                else:
                    yield from dig(v, at)
        elif isinstance(o, list):
            for v in o:
                yield from dig(v, at)
    yield from dig(load('home'), 'home')
    for p in load('people')['people']:
        for t in ([p['quote'].strip('“”')] if p['quote'] else []):
            yield 'people/' + p['id'], t
    for t in load('book')['page']:
        yield 'book', t


def check(pics):
    """(problems that stop a build, things worth knowing)"""
    bad, know = [], []
    P = places()
    live = {i: s for i, s in P if not s.get('draft')}
    people = {p['id'] for p in load('people')['people']}
    subs = load('suburbs')['suburbs']
    if journal():
        for at, t in quotes():
            if not in_journal(t):
                bad.append('%s: not in the manuscript as Clay’s words: “%s”' % (at, t[:90]))
    else:
        know.append('No manuscript found, so the quotes were not checked. See content/settings.json.')

    def link(at, to):
        a, _, b = to.lstrip('#').partition('/')
        ok = a in live or a in ('people', 'book', 'suburbs') and (not b or b in people or b in {s['id'] for s in subs} | {'around-the-lake'})
        if not ok:
            bad.append('%s: leads to “%s”, which is not on the site' % (at, to))

    def dig(o, at):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ('picture', 'cover') and v and not pics.find(v):
                    bad.append('%s: no picture called “%s”' % (at, v))
                elif k in ('picture', 'cover') and v and secret(pics.find(v)):
                    bad.append('%s: the picture “%s” gives something away. The list is content/keep-off.json' % (at, v))
                elif k == 'to':
                    link(at, v)
                else:
                    dig(v, at)
        elif isinstance(o, list):
            for v in o:
                dig(v, at)
    for i, s in live.items():
        dig(s, 'walk/' + i)
        for l in s['lamps']:
            if l.get('who') and slug(l['who']) not in people:
                bad.append('walk/%s: “%s” has no page under people' % (i, l['who']))
    for n in ('home', 'suburbs', 'people', 'book'):
        dig(load(n), n)
    for s in subs:
        if s.get('walk') and s['walk'] not in live:
            bad.append('suburbs: %s walks to “%s”, which is not on the site' % (s['name'], s['walk']))
        for f in s.get('december', []):
            if not pics.find(f):
                bad.append('suburbs: no picture called “%s”' % f)
    keep = keep_off()

    def read(o, at):
        """Every line a visitor could read."""
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ('picture', 'cover', 'to', 'id', 'kind', 'december'):
                    yield from read(v, at)
        elif isinstance(o, list):
            for v in o:
                yield from read(v, at)
        elif isinstance(o, str):
            yield at, o
    seen_by = [('walk/' + i, s) for i, s in live.items()] + [(n, load(n)) for n in ('home', 'suburbs', 'people', 'book')]
    for at, o in seen_by + [('the picture “%s”' % a['title'], a['title']) for a in pics.gallery()]:
        for w, t in read(o, at):
            m = keep.search(t)
            if m:
                bad.append('%s: “%s” gives something away, in “%s”. The list is content/keep-off.json' % (w, m[1], t[:80]))
    start = next(iter(live))
    seen, todo = set(), [start]
    while todo:
        i = todo.pop()
        if i in seen or i not in live:
            continue
        seen.add(i)
        todo += [w['to'] for w in live[i]['ways']]
    for i in live:
        if i not in seen:
            know.append('walk/%s: no way leads here yet' % i)
    know += ['Held back: “%s”. “%s” is in content/keep-off.json' % (os.path.basename(f), secret(f)) for f in pics.files if secret(f)]
    know += ['walk/%s is a draft and is not on the site' % i for i, s in P if s.get('draft')]
    g = pics.gallery()
    for s in subs:
        if not s.get('picture') and not any(a['suburb'] == s['name'] for a in g):
            know.append('%s has no picture yet' % s['name'])
    used = os.path.join(OUT, 'seen.json')
    old = set(json.load(open(used))) if os.path.exists(used) else set()
    new = [a for a in g if os.path.basename(a['file']) not in old]
    if old and new:
        know += ['New picture: “%s”, on %s' % (a['title'], a['suburb'] or 'Around the lake') for a in new]
    return bad, know


# ---------- the pages
class Site:
    def __init__(self, pics, one_file=False, q=None):
        self.p, self.one, self.q = pics, one_file, q
        self.shots, self.index = [], {}

    def shot(self, ref, crop=None, w=1672):
        """Register a picture and return its number."""
        f = self.p.find(ref)
        k = (f, tuple(crop) if crop else None)
        if k not in self.index:
            self.index[k] = len(self.shots)
            if self.one:
                small = w <= 700 or bool(crop)
                r = [self.p.render(f, crop, min(w, 640 if small else 1280), 'avif', self.q + (6 if small else 0))]
                self.shots.append(['data:image/avif;base64,' + base64.b64encode(open(x, 'rb').read()).decode() for x in r] * 2)
            else:
                r = [self.p.render(f, crop, min(w, 900), 'webp', 74), self.p.render(f, crop, w, 'webp', 80)]
                os.makedirs(NEW + '/pictures', exist_ok=True)
                name = slug(os.path.splitext(os.path.basename(f))[0]) + ('-part' if crop else '')
                names = []
                for x, tag in zip(r, ('-small', '')):
                    n = 'pictures/%s%s-%s.webp' % (name, tag, os.path.basename(x)[:6])
                    shutil.copy(x, NEW + '/' + n)
                    names.append(n)
                self.shots.append(names)
        return self.index[k]

    def img(self, ref, crop=None, w=1672, alt=None, style='', sizes='100vw', cls=''):
        n = self.shot(ref, crop, w)
        alt = self.p.about(self.p.find(ref))['title'] if alt is None else alt
        src = ''
        if not self.one:
            s, b = self.shots[n]
            src = ' src="%s" srcset="%s 900w, %s %dw" sizes="%s" loading="lazy" decoding="async"' % (b, s, b, w, sizes)
        return '<img data-i="%d" alt="%s"%s%s%s>' % (n, esc(alt), src, ' class="%s"' % cls if cls else '', ' style="%s"' % style if style else '')

    link = staticmethod(lambda l, c='': '<a class="go %s" href="#%s">%s</a>' % (c, l['to'], esc(l['label'])))
    said = staticmethod(lambda t: '“%s”' % esc(t))

    # the home page, one function for each kind of section
    def h_opening(s, d):
        return '<section class="open" data-tone="pic">%s<h1>%s</h1><div class="w"><p>%s</p><p class="hint">%s</p></div></section>' % (s.img(d['picture']), esc(d['title']), esc(d['text']), esc(d['hint']))

    def h_roads(s, d):
        a, b = d['one'], d['two']
        return '<section class="roads" data-tone="day"><h2>%s</h2><figure class="a">%s</figure><figure class="b">%s</figure><blockquote>%s</blockquote></section>' % (
            esc(d['text']), s.img(a['picture'], sizes='80vw'), s.img(b['picture'], sizes='64vw'), s.said(b['quote']))

    def h_water(s, d):
        n = len(d['steps'])
        return '<section class="pin water" data-tone="pic" data-steps="%d" style="height:%d00vh"><div class="hold">%s<h2>%s</h2><div class="cap">%s</div></div></section>' % (
            n, n + 1, ''.join('<div class="st">%s</div>' % s.img(x['picture']) for x in d['steps']), esc(d['title']),
            ''.join('<p>%s%s</p>' % (esc(x['text']), '<br><em>%s</em>' % esc(d['end']) if i == n - 1 and d.get('end') else '') for i, x in enumerate(d['steps'])))

    def h_suburbs(s, d):
        S = load('suburbs')['suburbs']
        def pic(x):
            f = s.main(x)
            return s.img(f, alt='') if f else '<p class="none">Nobody has painted %s yet.</p>' % esc(x['name'])
        return '<section class="subs" data-tone="pic"><div class="back">%s</div><div class="list"><h2>%s</h2>%s</div></section>' % (
            ''.join('<div class="st%s">%s</div>' % (' on' if i == 0 else '', pic(x)) for i, x in enumerate(S)), esc(d['title']),
            ''.join('<a href="#suburbs/%s"%s%s><b>%s</b><span>%s</span></a>' % (x['id'], ' class="town"' if x.get('town') else '', ' aria-current="true"' if i == 0 else '', esc(x['name']), esc(x['line'])) for i, x in enumerate(S)))

    def h_order(s, d):
        return '<section class="order" data-tone="day"><blockquote>%s</blockquote><dl>%s</dl></section>' % (
            s.said(d['quote']), ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(g['name']), s.said(g['quote'])) for g in d['groups']))

    def h_dusk(s, d):
        n = len(d['steps'])
        return '<section class="pin dusk" data-tone="pic" data-steps="%d" style="height:%d00vh"><div class="hold"><div class="fr">%s<i class="night"></i>%s</div><div class="cap">%s</div></div></section>' % (
            n, n + 1, s.img(d['picture']), ''.join('<i class="gl" style="left:%s%%;top:%s%%;--r:%s;--n:%d"></i>' % (x, y, r, k) for k, (x, y, r) in enumerate(d['lamps'])),
            ''.join('<p>%s</p>' % (s.said(t['quote']) if isinstance(t, dict) else esc(t)) for t in d['steps']))

    def h_clay(s, d):
        def line(l):
            t = '<blockquote>%s</blockquote>' % s.said(l['quote']) if 'quote' in l else '<p>%s</p>' % esc(l['text'])
            return t + (s.link(l['link']) if 'link' in l else '')
        return '<section class="clay" data-tone="night"><figure>%s</figure><div class="tx"><h2>%s</h2>%s</div></section>' % (
            s.img(d['picture'], w=1024, alt=d['name'], sizes='50vw'), esc(d['name']), ''.join(map(line, d['lines'])))

    def h_fire(s, d):
        return '<section class="full" data-tone="pic">%s<div class="w"><p>%s</p>%s</div></section>' % (s.img(d['picture'], style='filter:brightness(%s)' % d.get('light', 1)), esc(d['text']), s.link(d['link']))

    def h_count(s, d):
        n = len(d['sentences'])
        return '<section class="pin count" data-tone="night" data-steps="%d" style="height:%d0vh"><div class="hold"><div class="lamps" aria-hidden="true">%s</div><div class="cap">%s<div class="fin">%s</div></div></div></section>' % (
            n + 2, 7 * (n + 2) + 10, '<i></i>' * n, ''.join('<p>%s</p>' % esc(t) for t in d['sentences']), ''.join('<p>%s</p>' % esc(t) for t in d['end']))

    def h_old(s, d):
        b = d['second']
        f = lambda x, c, h='': '<section class="full %s" data-tone="pic">%s%s<div class="w"><blockquote>%s</blockquote>%s</div></section>' % (c, s.img(x['picture'], style='filter:brightness(%s)' % x.get('light', 1)), h, s.said(x['quote']), s.link(x['link']))
        return f(d, 'window', '<h2>%s</h2>' % esc(d['title'])) + f(b, 'wall')

    def h_days(s, d):
        cal = ''.join('<li%s><b>%d</b>%s</li>' % (' class="lit"' if str(n) in d['calendar'] else '', n, '<span>%s</span>' % esc(d['calendar'][str(n)]) if str(n) in d['calendar'] else '') for n in range(1, 23))
        return '<section class="days" data-tone="night"><figure>%s</figure><div class="tx"><h2>%s</h2>%s<p>%s</p>%s</div><ol aria-label="December 2002">%s</ol></section>' % (
            s.img(d['cover'], w=1024, alt='The cover of Stone of Melancholia', sizes='40vw'), esc(d['title']), ''.join('<p>%s</p>' % esc(t) for t in d['text']), esc(d['after']), s.link(d['link']), cal)

    def h_end(s, d):
        return '<section class="full end" data-tone="pic">%s<div class="w"><p>%s</p>%s<div class="more">%s</div></div></section>' % (
            s.img(d['picture'], style='filter:brightness(%s)' % d.get('light', 1)), esc(d['text']), s.link(d['link'], 'big'), ''.join(s.link(l) for l in d['more']))

    def home(s):
        return ''.join(getattr(s, 'h_' + d['kind'])(d) for d in load('home')['sections'])

    # the suburbs
    def main(s, x):
        f = x.get('picture') and s.p.find(x['picture'])
        return f or next((a['file'] for a in s.p.gallery() if a['suburb'] == x['name']), None)

    def suburbs(s):
        d = load('suburbs')
        out, S = [], d['suburbs']
        rest = [a for a in s.p.gallery() if a['suburb'] not in {x['name'] for x in S}]
        for k, x in enumerate(S + [dict(d['rest'], loose=rest)]):
            m = s.main(x) if 'loose' not in x else rest[0]['file'] if rest else None
            g = [a for a in x.get('loose', s.p.gallery()) if ('loose' in x or a['suburb'] == x['name']) and a['file'] != m]
            dec = [f for f in x.get('december', []) if not s.one]
            fig = lambda f, t: '<figure>%s<figcaption>%s</figcaption></figure>' % (s.img(f, sizes='(max-width:900px) 100vw, 60vw'), esc(t))
            facts = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(a), esc(b)) for a, b in x.get('facts', []))
            walk = '<a class="go big" href="#%s">Walk %s</a>' % (x['walk'], esc(x['name'])) if x.get('walk') else ''
            nxt = S[(k + 1) % len(S)]
            body = '<div class="facts">%s%s</div>' % ('<dl>%s</dl>' % facts if facts else '', walk) if facts or walk else ''
            pics = ''.join(fig(a['file'], a['title']) for a in g) + ''.join(fig(f, 'In December') for f in dec)
            out.append('<article class="sub" id="s-%s"><header%s>%s<div class="w"><h1>%s</h1><p>%s</p></div></header>%s%s<p class="next">Next, <a href="#suburbs/%s">%s</a></p></article>' % (
                x['id'], '' if m else ' class="bare"', s.img(m) if m else '<p class="none">Nobody has painted %s yet.</p>' % esc(x['name']), esc(x['name']), esc(x['line']), body,
                '<div class="pics">%s</div>' % pics if pics else '', nxt['id'], esc(nxt['name'])))
        tabs = ''.join('<a href="#suburbs/%s">%s</a>' % (x['id'], esc(x['name'])) for x in S + ([d['rest']] if rest else []))
        return '<nav class="tabs" aria-label="Suburbs">%s</nav>%s' % (tabs, ''.join(out))

    # the people and the book
    def people(s):
        d = load('people')
        names = {p['id']: p['name'].split()[0] for p in d['people']}
        out = []
        for p in d['people']:
            c = '<h2>%s</h2><p class="see">%s</p>' % (esc(p['name']), esc(p['see']))
            if p['facts']:
                c += '<dl>%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(a), esc(b)) for a, b in p['facts'])
            if p.get('note'):
                c += '<p class="see">%s</p>' % esc(p['note'])
            if p['quote']:
                c += '<blockquote>%s</blockquote><p class="by">Clay’s journal</p>' % esc(p['quote'])
            if p['near']:
                c += '<p class="near">Usually with %s</p>' % ' and '.join('<a href="#people/%s">%s</a>' % (g, esc(names[g])) for g in p['near'])
            out.append('<article class="p" id="p-%s"><button aria-label="%s">%s<span><b>%s</b></span></button><div class="card">%s</div></article>' % (
                p['id'], esc(p['name']), s.img(p['picture'], p.get('crop'), 700, '', 'object-position:%s%% 50%%' % p['face'], '420px'), esc(p['name']), c))
        return '<header class="top"><div class="rule"><h1>%s</h1><p>%s</p></div></header><div class="line">%s</div>' % (esc(d['title']), esc(d['intro']), ''.join(out))

    def book(s):
        b = load('book')
        return '%s<div class="bk"><h1>%s</h1><p class="under">%s</p><p class="lead">%s</p><div class="pg"><p class="d">%s</p>%s</div><p class="foot"><a href="#step">Stand on the Step</a><a href="#people">Meet the people</a></p></div>' % (
            s.img(b['cover'], w=1024, alt='The cover of ' + b['title'], sizes='46vw'), esc(b['title']), esc(b['under']), esc(b['about']), esc(b['date']), ''.join('<p>%s</p>' % esc(t) for t in b['page']))

    def walk(s):
        out = []
        for i, p in places():
            if p.get('draft'):
                continue
            out.append(dict(id=i, n=p['name'], s=p['suburb'], img=s.shot(p['picture'], p.get('crop')), g=p.get('light', 1), snow=p.get('snow', False), snd=p.get('sound', 'water'), fx=p.get('focus', 50), top=p.get('top', False), q=p.get('clay', False), t=p['text'],
                            lamps=[dict(l=l['label'], x=l['x'], y=l['y'], q=l.get('clay', False), t=l['text'], who=l.get('who'), red=l.get('red', False)) for l in p['lamps']],
                            exits=[dict(l=w['label'], x=w['x'], y=w['y'], to=w['to']) for w in p['ways']]))
        return out

    def page(s):
        read = lambda n: open(os.path.join(T, n)).read()
        t = read('site.html')
        parts = dict(HOME=s.home(), WALKDATA=json.dumps(s.walk(), ensure_ascii=False), SUBURBS=s.suburbs(), PEOPLE=s.people(), BOOK=s.book())
        js = read('site.js').replace('@@D', parts.pop('WALKDATA')).replace('@@I', json.dumps(s.shots))
        for k, v in parts.items():
            t = t.replace('@@' + k, v)
        return t.replace('@@CSS', read('site.css')).replace('@@JS', js)


def build(again=2):
    journal.cache_clear()
    pics = Pictures()
    bad, know = check(pics)
    for b in bad:
        print('FIX   ' + b)
    for k in know:
        print('NOTE  ' + k)
    if bad:
        print('Nothing was built. %d thing%s to fix first.' % (len(bad), '' if len(bad) == 1 else 's'))
        return bad, know
    # built beside the old one and swapped in, so a failed build never leaves half a site
    shutil.rmtree(NEW, ignore_errors=True)
    os.makedirs(NEW)
    try:
        page = Site(pics).page()
    except FileNotFoundError:       # a picture was moved or renamed while this was running
        if not again:
            raise
        return build(again - 1)
    with open(NEW + '/index.html', 'w') as f:
        f.write(page)
    shutil.rmtree(OUT + '/site', ignore_errors=True)
    os.rename(NEW, OUT + '/site')
    with open(OUT + '/seen.json', 'w') as f:
        json.dump([os.path.basename(p) for p in pics.files], f)
    size = sum(os.path.getsize(p) for p in glob.glob(OUT + '/site/**/*.*', recursive=True)) / 1e6
    print('Built site/out/site: %d places, %d pictures, %.1f MB in all.' % (len([1 for _, s in places() if not s.get('draft')]), len(glob.glob(OUT + '/site/pictures/*')) // 2, size))
    return bad, know


def preview(limit=6.6e6):
    pics = Pictures()
    bad, _ = check(pics)
    if bad:
        return build()
    for q in (44, 38, 33, 28, 24, 20):
        page = Site(pics, True, q).page()
        if len(page.encode()) < limit:
            break
    with open(OUT + '/Nevermere.html', 'w') as f:
        f.write(page)
    print('Wrote site/out/Nevermere.html, %.1f MB, picture quality %d.' % (len(page.encode()) / 1e6, q))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'build'
    if what == 'build':
        sys.exit(1 if build()[0] else 0)
    elif what == 'preview':
        preview()
    elif what == 'studio':
        sys.path.insert(0, HERE)
        import studio
        studio.run()
    else:
        print(__doc__)
