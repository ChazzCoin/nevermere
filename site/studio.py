"""The studio: a page in your browser for changing the site. Only this computer can reach it."""
import json, os, re, sys, threading, webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlsplit
import nevermere as N
import reader

PORT = 8302
FILES = re.compile(r'(home|voyages|visit|suburbs|people|book|members|pictures|walk|walk/[a-z0-9-]+|journal/(0[1-9]|1\d|2[0-2]))$')
lock = threading.Lock()


def state():
    pics = N.Pictures()
    walked = {pics.find(p['picture']) for _, p in N.places()}
    bad, know = N.check(pics)
    return dict(
        walk=[dict(p, id=i) for i, p in N.places()],
        pages={n: N.load(n) for n in list(N.PAGES) + ['pictures'] + [reader.day_file(n) for n in reader.DAYS]},
        all=pics.all, walked=sorted(filter(None, walked)),
        gallery=pics.gallery(), bad=bad, know=know)


def save(name, data):
    path = os.path.join(N.C, name + '.json')
    with open(path + '.tmp', 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(path + '.tmp', path)


class Studio(SimpleHTTPRequestHandler):
    def __init__(self, *a):
        super().__init__(*a, directory=N.OUT)

    def log_message(self, *a):
        pass

    def ours(self):
        """Refuse any request another website could have sent here."""
        home = self.headers.get('Host', '') in ('127.0.0.1:%d' % PORT, 'localhost:%d' % PORT)
        origin = self.headers.get('Origin')
        if home and (origin is None or urlsplit(origin).netloc == self.headers['Host']):
            return True
        self.send_error(403)
        return False

    def reply(self, body, kind='application/json', code=200):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', kind + ('' if kind.startswith('image') else '; charset=utf-8'))
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass    # the page moved on before the picture arrived

    def do_GET(self):
        if not self.ours():
            return
        u = urlsplit(self.path)
        if u.path == '/':
            with open(os.path.join(N.HERE, 'studio.html'), 'rb') as f:
                return self.reply(f.read(), 'text/html')
        if u.path == '/state':
            return self.reply(state())
        if u.path == '/picture':
            q = dict(parse_qsl(u.query))
            pics = N.Pictures()
            f = pics.find(q.get('f', ''))
            if not f:
                return self.send_error(404)
            crop = [int(v) for v in q['crop'].split(',')] if q.get('crop') else None
            with open(pics.render(f, crop, 320 if q.get('small') else 1672, 'webp', 74), 'rb') as h:
                return self.reply(h.read(), 'image/webp')
        if u.path.startswith('/site/'):
            return super().do_GET()
        self.send_error(404)

    def do_POST(self):
        if not self.ours():
            return
        try:
            d = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            if self.path == '/quote':
                return self.reply(dict(ok=N.in_journal(d['text']) if d['text'].strip() else None))
            if self.path == '/line':    # is this line in the journal that day, and where
                day = N.book_one().get(d['day'], [])
                at = reader.find(day, d['text'])
                return self.reply(dict(ok=bool(at), text=day[at[0]][0] if at else ''))
            if self.path == '/save' and all(FILES.fullmatch(k) for k in d):
                with lock:
                    for k, v in d.items():
                        save(k, v)
                    bad, know = N.build()
                return self.reply(dict(bad=bad, know=know))
        except Exception as e:
            return self.reply(dict(bad=['Something went wrong: %s' % e], know=[]), code=500)
        self.send_error(404)


def run():
    url = 'http://127.0.0.1:%d/' % PORT
    try:
        server = ThreadingHTTPServer(('127.0.0.1', PORT), Studio)
    except OSError:
        print('The studio is already open at ' + url)
        return webbrowser.open(url)
    N.build()
    print('\nThe studio is open at %s\nClose this window to stop it.' % url)
    if '--quiet' not in sys.argv:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
