#!/usr/bin/env python3
"""Prose word count for Nevermere manuscript files (standards.md rule 11).

Prose = the text after every HTML comment (<!-- ... -->, including comments that span lines) and every line that
starts with '#' (a header) is removed; words = whitespace-separated tokens of what is left. This is the one counter:
editors' logs, audits and plans quote this number, so nobody rewrites it in /tmp.

Usage: python3 tools/count.py <file-or-folder ...> [--at <git-ref>] [--json]
  A folder stands for its chapter files (NN-slug.md, sorted; a README is not prose). --at reads each path from a
  git ref (a tag, a commit) instead of the working tree, so a log's 'before' column can be reproduced."""
import argparse, json, os, re, subprocess, sys

COMMENT = re.compile(r'<!--.*?-->', re.S)
CHAPTER = re.compile(r'^\d{2}-.*\.md$')


def prose(text):
    """Return the prose of a manuscript file as one string (comments and header lines removed)."""
    text = COMMENT.sub('', text)
    return '\n'.join(l for l in text.splitlines() if not l.startswith('#'))


def count(text):
    return len(prose(text).split())


def read(path, ref=None):
    if ref is None:
        with open(path, encoding='utf-8') as fh:
            return fh.read()
    out = subprocess.run(['git', 'show', f'{ref}:{path}'], capture_output=True, text=True)
    if out.returncode:
        raise FileNotFoundError(f'{ref}:{path}: {out.stderr.strip()}')
    return out.stdout


def expand(paths, ref=None):
    """Folders become their chapter files (at the ref when given); files pass through."""
    files = []
    for p in paths:
        p = p.rstrip('/')
        if ref is None:
            if os.path.isdir(p):
                files += sorted(os.path.join(p, f) for f in os.listdir(p) if CHAPTER.match(f))
            else:
                files.append(p)
        else:
            out = subprocess.run(['git', 'ls-tree', '--name-only', ref, '--', p + '/'], capture_output=True, text=True)
            names = [n for n in out.stdout.split('\n') if CHAPTER.match(os.path.basename(n))]
            files += sorted(names) if names else [p]
    return files


def count_files(paths, ref=None):
    """[(path, words)] for the expanded paths; raises FileNotFoundError on a missing one."""
    return [(f, count(read(f, ref))) for f in expand(paths, ref)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('paths', nargs='+', help='manuscript files or folders')
    ap.add_argument('--at', metavar='REF', help='read the files from this git ref instead of the working tree')
    ap.add_argument('--json', action='store_true', help='print {"files": {path: words}, "total": n}')
    a = ap.parse_args(argv)
    try:
        rows = count_files(a.paths, a.at)
    except FileNotFoundError as e:
        sys.exit(f'count.py: {e}')
    total = sum(w for _, w in rows)
    if a.json:
        print(json.dumps({'ref': a.at, 'files': {f: w for f, w in rows}, 'total': total}, indent=1))
        return
    for f, w in rows:
        print(f'{w:>8,}  {f}')
    if len(rows) > 1:
        print(f'{total:>8,}  total ({len(rows)} files)')


if __name__ == '__main__':
    main()
