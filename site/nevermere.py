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
import reader

HERE = os.path.dirname(os.path.abspath(__file__))
C, T, OUT = (os.path.join(HERE, d) for d in ('content', 'theme', 'out'))
NEW = OUT + '/site.new'
PAGES = ('home', 'voyages', 'visit', 'suburbs', 'people', 'book', 'members')     # one file of words for each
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


def book_one():
    return reader.entries(tuple(load('settings')['manuscript']))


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
    yield from dig(load('voyages'), 'voyages')
    yield from dig(load('visit'), 'visit')
    for p in load('people')['people']:
        for t in ([p['quote'].strip('“”')] if p['quote'] else []):
            yield 'people/' + p['id'], t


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

    trips = load('voyages')['voyages']
    for v in trips:
        if not v['picture'] or not v['stops']:
            bad.append('voyages: “%s” needs a picture and at least one stop' % v['name'])
    if len({v['id'] for v in trips}) < len(trips):
        bad.append('voyages: two voyages have the same id')
    deep = dict(voyages={v['id'] for v in trips}, visit={x['id'] for x in load('visit')['sections']}, members=set(), people=people, book=set(map(str, reader.DAYS)), suburbs={s['id'] for s in subs} | {'around-the-lake'})

    def link(at, to):
        a, _, b = to.lstrip('#').partition('/')
        ok = a in live and not b or a in deep and (not b or b in deep[a])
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
                    if v or at.startswith('walk/'):     # a stop or a note can go without a link; a sign on the walk cannot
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
    for n in PAGES:
        dig(load(n), n)
    for s in subs:
        if s.get('walk') and s['walk'] not in live:
            bad.append('suburbs: %s walks to “%s”, which is not on the site' % (s['name'], s['walk']))
        for k, v in s['colors'].items():
            if not re.fullmatch('#[0-9a-fA-F]{6}', v):
                bad.append('suburbs: %s has “%s” for the %s color. It should look like #1b2026' % (s['name'], v, k))
    keep = keep_off()
    if journal():
        bad += reader.problems(book_one(), load, pics.find, link, keep)
    else:
        bad.append('The journal has no pages, because no manuscript was found. See “manuscript” in content/settings.json')

    def read(o, at):
        """Every line a visitor could read."""
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in ('picture', 'cover', 'to', 'id', 'kind', 'colors'):
                    yield from read(v, at)
        elif isinstance(o, list):
            for v in o:
                yield from read(v, at)
        elif isinstance(o, str):
            yield at, o
    seen_by = [('walk/' + i, s) for i, s in live.items()] + [(n, load(n)) for n in PAGES]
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
        if not s['views'] and not any(a['suburb'] == s['name'] for a in g):
            know.append('%s has no picture yet' % s['name'])
    used = os.path.join(OUT, 'seen.json')
    old = set(json.load(open(used))) if os.path.exists(used) else set()
    new = [a for a in g if os.path.basename(a['file']) not in old]
    if old and new:
        know += ['New picture: “%s”, on %s' % (a['title'], a['suburb'] or 'Around the lake') for a in new]
    return bad, know


# ---------- the pages
class Faces:
    """How to crop somebody's portrait, asked for by any name the picture goes by."""
    def __init__(self, by, pics):
        self.by, self.pics = by, pics

    def get(self, ref):
        return self.by.get(self.pics.find(ref))


class Site:
    def __init__(self, pics, one_file=False, q=None, wide=1280):
        self.p, self.one, self.q, self.wide = pics, one_file, q, wide
        self.shots, self.index = [], {}

    def shot(self, ref, crop=None, w=1672):
        """Register a picture and return its number."""
        f = self.p.find(ref)
        k = (f, tuple(crop) if crop else None)
        if k not in self.index:
            self.index[k] = len(self.shots)
            if self.one:
                small = w <= 700
                r = [self.p.render(f, crop, min(w, 640 if small else self.wide), 'avif', self.q + (6 if small else 0))]
                self.shots.append(['data:image/avif;base64,' + base64.b64encode(open(x, 'rb').read()).decode() for x in r])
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

    @staticmethod
    def light(c):
        """Whether a page color is pale enough to need dark words."""
        return sum(int(c[i:i + 2], 16) for i in (1, 3, 5)) > 390

    # the home page, one function for each kind of section
    def h_opening(s, d):
        return '<section class="open" data-tone="day">%s<h1>%s</h1><p>%s</p>%s</section>' % (s.img(d['picture']), esc(d['title']), esc(d['text']), s.link(d['link'], 'plain'))

    def h_find(s, d):
        V = load('voyages')['voyages']
        return '<section class="v-find" data-tone="pic"><h2>%s</h2>%s</section>' % (esc(d['title']), s.swap([(
            v['length'], s.img(v['picture']), '<h3>%s</h3><p>%s</p>%s' % (esc(v['name']), esc(v['line']), s.link(dict(to='voyages/' + v['id'], label='See this voyage')))) for v in V]))

    def h_plan(s, d):
        G = load('visit')['sections']
        return '<section class="v-plan" data-tone="day"><h2>%s</h2><ul>%s</ul></section>' % (
            esc(d['title']), ''.join('<li><a href="#visit/%s">%s</a></li>' % (x['id'], esc(x['name'])) for x in G))

    def h_turn(s, d):
        return '<section class="v-turn" data-tone="night"><p>%s</p></section>' % esc(d['text'])

    def h_roads(s, d):
        a, b = d['one'], d['two']
        return '<section class="roads" data-tone="night"><h2>%s</h2><figure>%s</figure><figure>%s</figure><blockquote>%s</blockquote></section>' % (
            esc(d['text']), s.img(a['picture'], sizes='60vw'), s.img(b['picture'], sizes='60vw'), s.said(b['quote']))

    def stops(s, d):
        """The buttons that go with a run of pictures. Scrolling moves through them too."""
        return ''.join('<button data-step="%d">%s</button>' % (i, esc(x['stop'])) for i, x in enumerate(d['steps']))

    def h_water(s, d):
        n = len(d['steps'])
        return '<section class="intro" data-tone="night"><h2>%s</h2></section><section class="pin water" data-tone="pic" data-steps="%d" style="height:%d00vh"><div class="hold">%s<div class="cap">%s</div><div class="route">%s</div></div></section>' % (
            esc(d['title']), n, n + 1, ''.join('<div class="st">%s</div>' % s.img(x['picture']) for x in d['steps']),
            ''.join('<div class="now"><h3>%s</h3><p>%s%s</p></div>' % (esc(x['stop']), esc(x['text']), ' ' + esc(d['end']) if i == n - 1 and d.get('end') else '') for i, x in enumerate(d['steps'])), s.stops(d))

    def h_suburbs(s, d):
        S = load('suburbs')['suburbs']
        def view(x):
            f = s.main(x)
            return s.img(f, alt='', sizes='70vw') if f else '<p class="none">Nobody has painted %s yet.</p>' % esc(x['name'])
        return '<section class="subs" data-tone="night">%s<div class="stage"><div class="plate">%s</div>%s</div></section>' % (
            s.list(S), ''.join('<div class="st">%s</div>' % view(x) for x in S),
            ''.join('<div class="about"><h3>%s</h3>%s</div>' % (esc(x['line']), s.link(dict(to='suburbs/' + x['id'], label='See ' + x['name']))) for x in S))

    def h_order(s, d):
        return '<section class="order" data-tone="day"><blockquote>%s</blockquote><dl>%s</dl></section>' % (
            s.said(d['quote']), ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(g['name']), s.said(g['quote'])) for g in d['groups']))

    def h_dusk(s, d):
        n = len(d['steps'])
        return '<section class="pin dusk" data-tone="pic" data-steps="%d" style="height:%d00vh"><div class="hold"><div class="fr">%s<i class="pale"></i><i class="night"></i>%s</div><div class="cap">%s</div></div></section>' % (
            n, n + 1, s.img(d['picture']), ''.join('<i class="gl" style="left:%s%%;top:%s%%;--r:%s;--n:%d"></i>' % (x, y, r, k) for k, (x, y, r) in enumerate(d['lamps'])),
            ''.join('<p class="now">%s</p>' % (s.said(t['quote']) if isinstance(t, dict) else esc(t)) for t in d['steps']))

    def h_clay(s, d):
        def line(l):
            t = '<blockquote>%s</blockquote><p class="by"%s>Clay’s journal</p>' % (s.said(l['quote']), s.cite(l['quote'])) if 'quote' in l else '<p>%s</p>' % esc(l['text'])
            return t + (s.link(l['link']) if 'link' in l else '')
        return '<section class="clay" data-tone="night"><figure>%s</figure><div class="tx"><h2>%s</h2>%s</div></section>' % (
            s.img(d['picture'], w=1024, alt=d['name'], sizes='50vw'), esc(d['name']), ''.join(map(line, d['lines'])))

    def h_fire(s, d):
        n = len(d['steps'])
        return '<section class="pin fire" data-tone="night" data-steps="%d" style="height:%d00vh"><div class="hold"><div class="tx"><h2>%s</h2><p class="date">%s</p><div class="pass">%s</div><div class="stand">%s</div></div><div class="plate">%s</div></div></section>' % (
            n, n + 1, esc(d['title']), esc(d['date']), ''.join('<div class="now"><blockquote>%s</blockquote><p class="by"%s>Clay’s journal</p>%s</div>' % (s.said(x['quote']), s.cite(x['quote']), s.link(x['link'], 'plain')) for x in d['steps']), s.stops(d),
            ''.join('<div class="st">%s</div>' % s.img(x['picture'], x.get('crop'), sizes='60vw') for x in d['steps']))

    def h_count(s, d):
        n = len(d['sentences'])
        return '<section class="pin count" data-tone="night" data-steps="%d" style="height:%d0vh"><div class="hold"><div class="lamps" aria-hidden="true">%s</div><div class="cap">%s<div class="fin">%s</div></div></div></section>' % (
            n + 2, 7 * (n + 2) + 10, '<i></i>' * n, ''.join('<p>%s</p>' % esc(t) for t in d['sentences']), ''.join('<p>%s</p>' % esc(t) for t in d['end']))

    def h_old(s, d):
        return '<section class="full wall" data-tone="pic">%s<h2>%s</h2><div class="w"><blockquote>%s</blockquote>%s</div></section>' % (
            s.img(d['picture'], style='filter:brightness(%s)' % d.get('light', 1)), esc(d['title']), s.said(d['quote']), s.link(d['link']))

    def h_days(s, d):
        cal = ''.join('<li%s><b><a href="#book/%d">%d</a></b>%s</li>' % (' class="lit"' if str(n) in d['calendar'] else '', n, n, '<span>%s</span>' % esc(d['calendar'][str(n)]) if str(n) in d['calendar'] else '') for n in range(1, 23))
        return '<section class="days" data-tone="night"><h2>%s</h2><div class="tx">%s</div><ol aria-label="December 2002">%s</ol></section>' % (
            esc(d['title']), ''.join('<p>%s</p>' % esc(t) for t in d['text'] + [d['after']]), cal)

    def h_shelf(s, d):
        a, z = d['first'], d['last']
        return '<section class="shelf" data-tone="night"><h2>%s</h2><div class="row"><a href="#%s">%s</a><div class="blurb"><b>%s</b>%s%s</div><div class="shut">%s</div><div class="blurb"><b>%s</b>%s</div>%s</div></section>' % (
            esc(d['title']), a['link']['to'], s.img(a['cover'], w=700, alt='The cover of Stone of Melancholia', sizes='300px'), esc(a['title']), esc(a['text']), s.link(a['link'], 'plain'),
            ''.join('<div class="spine"><span>%s</span></div>' % esc(t) for t in d['shut']), esc(d['shut_title']), esc(d['shut_text']), s.img(z['cover'], w=700, alt='The cover of The Fairway', sizes='300px', cls='two'))

    def h_end(s, d):
        return '<section class="full end" data-tone="pic">%s<div class="w"><p>%s</p>%s<div class="more">%s</div><p class="v-note">%s</p></div></section>' % (
            s.img(d['picture'], style='filter:brightness(%s)' % d.get('light', 1)), esc(d['text']), s.link(d['link'], 'big'), ''.join(s.link(l, 'plain') for l in d['more']), esc(d['note']))

    def home(s):
        return ''.join(getattr(s, 'h_' + d['kind'])(d) for d in load('home')['sections'])

    # the voyages, what to know before you come, and the members' door
    @staticmethod
    def swap(items):
        """Buttons that change a picture and the words with it: (button, picture, words) for each."""
        on = lambda i: ' on' if not i else ''
        return '<div class="v-swap"><div class="v-plate">%s</div><div class="v-tabs">%s</div><div class="v-says">%s</div></div>' % (
            ''.join('<div class="st%s">%s</div>' % (on(i), p) for i, (_, p, _) in enumerate(items)),
            ''.join('<button aria-pressed="%s">%s</button>' % ('false' if i else 'true', esc(b)) for i, (b, _, _) in enumerate(items)),
            ''.join('<div class="v-t%s">%s</div>' % (on(i), t) for i, (_, _, t) in enumerate(items)))

    def words(s, x):
        """The words of a stop or a note: the guide's, Clay's, or both, and where they lead."""
        return ''.join((
            '<p>%s</p>' % esc(x['text']) if x.get('text') else '',
            '<blockquote>%s</blockquote><p class="by"%s>Clay’s journal</p>' % (s.said(x['quote']), s.cite(x['quote'])) if x.get('quote') else '',
            s.link(x) if x.get('to') else ''))

    def voyages(s):
        d = load('voyages')
        V = d['voyages']
        light = lambda x: '<i class="v-lamp" data-stop="%s"></i>' % esc(x.get('to'))
        out = '<div class="v-all"><header><h1>%s</h1><p>%s</p></header>%s</div>' % (esc(d['title']), esc(d['intro']), ''.join(
            '<a class="v-band" href="#voyages/%s" data-trip="%s">%s<span class="v-name"><b>%s</b><span>%s</span></span><span class="v-long"><b>%s</b><span class="v-row" aria-hidden="true">%s</span><em hidden>Kept</em></span></a>' % (
                v['id'], v['id'], s.img(v['picture'], alt=''), esc(v['name']), esc(v['line']), esc(v['length']), ''.join(map(light, v['stops']))) for v in V))
        for k, v in enumerate(V):
            n = V[(k + 1) % len(V)]
            out += '<article class="v-one" id="v-%s" aria-label="%s"><header>%s<div><h1>%s</h1><p>%s</p></div></header><div class="v-facts"><dl>%s</dl><button class="v-keep" data-trip="%s" aria-pressed="false">Keep this voyage</button></div><ol>%s</ol><p class="next">Next, <a href="#voyages/%s">%s</a></p></article>' % (
                v['id'], esc(v['name']), s.img(v['picture']), esc(v['name']), esc(v['line']),
                ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (a, esc(b)) for a, b in (('How long', v['length']), ('By', v['by']), ('Best', v['best']))), v['id'],
                ''.join('<li%s>%s<div><p class="v-when">%s</p><h2>%s</h2>%s</div>%s</li>' % (
                    '' if x['picture'] else ' class="v-bare"', light(x), esc(x['when']), esc(x['name']), s.words(x),
                    '<figure>%s</figure>' % s.img(x['picture'], sizes='(max-width:900px) 100vw, 60vw') if x['picture'] else '') for x in v['stops']),
                n['id'], esc(n['name']))
        return out

    def visit(s):
        d = load('visit')
        def part(x):
            k = x['kind']
            t = ''.join('<p>%s</p>' % esc(p) for p in x.get('text', []))
            if k == 'plain':
                return '<div class="v-side"><div>%s%s</div><figure>%s</figure></div>' % (t, s.link(x) if x.get('to') else '', s.img(x['picture'], sizes='(max-width:900px) 100vw, 50vw'))
            if k == 'list':
                return t + '<dl class="v-list">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(i['name']), s.words(i)) for i in x['items'])
            return t + s.swap([(i['name'], s.img(i['picture'], sizes='(max-width:900px) 100vw, 70vw'), '<p>%s</p>' % esc(i['text'])) for i in x[k]])
        G = d['sections']
        return '<nav class="v-index" aria-label="%s">%s</nav><div class="v-body"><header><h1>%s</h1><p>%s</p></header>%s</div>' % (
            esc(d['title']), ''.join('<a href="#visit/%s">%s</a>' % (x['id'], esc(x['name'])) for x in G), esc(d['title']), esc(d['intro']),
            ''.join('<section class="v-%s" id="g-%s"><h2>%s</h2>%s</section>' % (x['kind'], x['id'], esc(x['name']), part(x)) for x in G))

    def members(s):
        d = load('members')
        with open(os.path.join(T, 'members.html')) as f:
            t = f.read()
        for k in ('title', 'text', 'closed', 'kept', 'kept_text'):
            t = t.replace('{%s}' % k, esc(d[k]))
        return t.replace('{picture}', s.img(d['picture'], sizes='50vw'))

    # the suburbs
    def main(s, x):
        return x['views'][0]['picture'] if x.get('views') else next((a['file'] for a in s.p.gallery() if a['suburb'] == x['name']), None)

    def list(s, S):
        """The names down the left. Each one carries the colors its page turns."""
        out, under = '', None
        for x in S:
            if x.get('under') and x['under'] != under:
                under = x['under']
                out += '<h2>%s</h2>' % esc(under)
            c = x['colors']
            out += '<a href="#suburbs/%s"%s data-c="%s"><b>%s</b><span>%s</span></a>' % (
                x['id'], '' if x.get('under') else ' class="rest"', ' '.join((c['page'], c['words'], c['small'], 'day' if s.light(c['page']) else 'night')), esc(x['name']), esc(x['line']))
        return '<nav class="list" aria-label="Suburbs">%s</nav>' % out

    def suburbs(s):
        d = load('suburbs')
        out, S = [], d['suburbs']
        rest = [a for a in s.p.gallery() if a['suburb'] not in {x['name'] for x in S}]
        for k, x in enumerate(S + ([dict(d['rest'], loose=rest)] if rest else [])):
            g = x.get('loose') or [a for a in s.p.gallery() if a['suburb'] == x['name']]
            views = [(s.p.find(v['picture']), v['label']) for v in x.get('views', [])] or [(a['file'], a['title']) for a in g[:1]]
            g = [a for a in g if a['file'] not in [f for f, _ in views]]
            facts = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(a), esc(b)) for a, b in x.get('facts', []))
            nxt = S[(k + 1) % len(S)]
            out.append('<article class="sub" id="s-%s" aria-label="%s"><div class="plate">%s</div>%s<h1>%s</h1>%s%s%s<p class="next">Next, <a href="#suburbs/%s">%s</a></p></article>' % (
                x['id'], esc(x['name']),
                ''.join('<div class="st%s">%s</div>' % ('' if i else ' on', s.img(f, alt='%s, %s' % (x['name'], t), sizes='70vw')) for i, (f, t) in enumerate(views)) or '<p class="none">Nobody has painted %s yet.</p>' % esc(x['name']),
                '<div class="views">%s</div>' % ''.join('<button aria-pressed="%s">%s</button>' % ('false' if i else 'true', esc(t)) for i, (_, t) in enumerate(views)) if len(views) > 1 else '<div class="views"></div>',
                esc(x['line']), '<dl class="facts">%s</dl>' % facts if facts else '',
                '<a class="go" href="#%s">Walk %s</a>' % (x['walk'], esc(x['name'])) if x.get('walk') else '',
                '<div class="pics">%s</div>' % ''.join('<figure>%s<figcaption>%s</figcaption></figure>' % (s.img(a['file'], sizes='(max-width:900px) 100vw, 60vw'), esc(a['title'])) for a in g) if g else '',
                nxt['id'], esc(nxt['name'])))
        return '%s<div class="stage">%s</div>' % (s.list(S + ([d['rest']] if rest else [])), ''.join(out))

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
                c += '<blockquote>%s</blockquote><p class="by"%s>Clay’s journal</p>' % (esc(p['quote']), s.cite(p['quote']))
            if p['near']:
                c += '<p class="near">Usually with %s</p>' % ' and '.join('<a href="#people/%s">%s</a>' % (g, esc(names[g])) for g in p['near'])
            out.append('<article class="p" id="p-%s"><button aria-label="%s">%s<span><b>%s</b></span></button><div class="card">%s</div></article>' % (
                p['id'], esc(p['name']), s.img(p['picture'], p.get('crop'), 700, '', 'object-position:%s%% 50%%' % p['face'], '420px'), esc(p['name']), c))
        return '<header class="top"><div class="rule"><h1>%s</h1><p>%s</p></div></header><div class="line">%s</div>' % (esc(d['title']), esc(d['intro']), ''.join(out))

    def book(s):
        b = load('book')
        cal = reader.calendar(book_one(), load, lambda p, **k: s.img(p, **k))
        return '%s<div class="bk"><h1>%s</h1><p class="under">%s</p><p class="lead">%s</p><p><a class="go" id="start" href="#book/1">Read the first night</a></p>%s</div>' % (
            s.img(b['cover'], w=1024, alt='The cover of ' + b['title'], sizes='36vw'), esc(b['title']), esc(b['under']), esc(b['about']), cal)

    def days(s):
        P = load('people')['people']
        faces = {s.p.find(p['picture']): (p.get('crop'), p['face']) for p in P}
        return reader.render(book_one(), load, lambda p, **k: s.img(p, **k), Faces(faces, s.p), {i: p['name'] for i, p in places() if not p.get('draft')})

    def cite(s, quote):
        """Where in the journal a line of Clay's is. The page only links to it once you have read that far."""
        at = reader.page_of(book_one(), quote)
        return ' data-at="%d/%d"' % at if at else ''

    def walk(s):
        out, book = [], book_one()
        at = lambda l: reader.page_of(book, l['text']) if l.get('clay') else None
        for i, p in places():
            if p.get('draft'):
                continue
            out.append(dict(id=i, n=p['name'], s=p['suburb'], img=s.shot(p['picture'], p.get('crop')), g=p.get('light', 1), snow=p.get('snow', False), snd=p.get('sound', 'water'), fx=p.get('focus', 50), top=p.get('top', False), q=p.get('clay', False), t=p['text'], at=at(p),
                            lamps=[dict(l=l['label'], x=l['x'], y=l['y'], q=l.get('clay', False), t=l['text'], at=at(l), who=l.get('who'), red=l.get('red', False)) for l in p['lamps']],
                            exits=[dict(l=w['label'], x=w['x'], y=w['y'], to=w['to']) for w in p['ways']]))
        return out

    def page(s):
        read = lambda n: open(os.path.join(T, n)).read()
        t = read('site.html')
        parts = dict(HOME=s.home(), WALKDATA=json.dumps(s.walk(), ensure_ascii=False), SUBURBS=s.suburbs(), PEOPLE=s.people(), BOOK=s.book(), READ=s.days(), VOYAGES=s.voyages(), VISIT=s.visit(), MEMBERS=s.members())
        js = read('site.js').replace('@@D', parts.pop('WALKDATA')).replace('@@I', json.dumps(s.shots))
        for k, v in parts.items():
            t = t.replace('@@' + k, v)
        return t.replace('@@CSS', read('site.css')).replace('@@JS', js + read('members.js'))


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
    for q, wide in ((44, 1280), (38, 1280), (33, 1280), (28, 1200), (24, 1120), (22, 1000), (20, 900)):
        page = Site(pics, True, q, wide).page()
        if len(page.encode()) < limit:
            break
    with open(OUT + '/Nevermere.html', 'w') as f:
        f.write(page)
    print('Wrote site/out/Nevermere.html, %.1f MB, picture quality %d, %d wide.' % (len(page.encode()) / 1e6, q, wide))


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
