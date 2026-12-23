#!/usr/bin/env python3
"""Gitリポジトリの本文を見出し単位の索引にし、検索用の単一HTMLを作る（標準ライブラリのみ、読むだけ）。

例:
  python build_index.py --repo . --canon theory/AXIOMS.md --canon FORMULA.md --exclude obsidian-map --alias aliases.json
"""
import argparse, base64, collections, gzip, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_city as B

def md_sections(t):
    """(行番号, 見出しの階層リスト, 本文)。コードブロック内の # は見出しにしない。"""
    out, path, buf, line, fence = [], [], [], 1, None
    def flush():
        b = '\n'.join(buf).strip()
        if b or path: out.append((line, [h for _, h in path], b))
    lines = t.split('\n'); start = 0
    if lines and lines[0].strip() == '---':
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
        if end: start = end+1; line = start+1
    for i in range(start, len(lines)):
        s = lines[i]; f = re.match(r'\s{0,3}(`{3,}|~{3,})', s)
        if f:
            if fence is None: fence = f[1]
            elif f[1][0] == fence[0] and len(f[1]) >= len(fence): fence = None
        m = None if fence or f else re.match(r'(#{1,6})\s+(.+?)\s*#*\s*$', s)
        if m:
            flush(); n = len(m[1]); path = [p for p in path if p[0] < n]+[(n, re.sub(r'[*`]', '', m[2]))]; buf, line = [], i+1
        else: buf.append(s)
    flush(); return out

def py_sections(t):
    out, name, buf, line = [], [], [], 1
    for i, s in enumerate(t.split('\n')):
        m = re.match(r'(?:async\s+)?(?:def|class)\s+(\w+)', s)
        if m:
            out.append((line, name, '\n'.join(buf).strip())); name, buf, line = [m[0]], [], i+1
        buf.append(s)
    out.append((line, name, '\n'.join(buf).strip())); return [x for x in out if x[2]]

def html_sections(t):
    t = re.sub(r'<(script|style)\b.*?</\1>|<!--.*?-->', lambda m: '\n'*m[0].count('\n'), t, flags=re.S|re.I)
    return [(1, [], re.sub(r'\s*\n\s*', '\n', re.sub(r'[ \t]+', ' ', B.html.unescape(re.sub(r'<[^>]*>', ' ', t)))).strip()[:60000])]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.'); ap.add_argument('--canon', action='append', default=[])
    ap.add_argument('--exclude', action='append', default=[]); ap.add_argument('--alias'); ap.add_argument('--title')
    ap.add_argument('--local-root', default='', help='VS Codeで開くときの手元のリポジトリの場所'); ap.add_argument('--out', default='index.html')
    ap.add_argument('--template', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_template.html'))
    a = ap.parse_args(); root = B.git(a.repo, 'rev-parse', '--show-toplevel').strip()
    files = [f for f in B.git(root, 'ls-files', '-z').split('\0') if f and os.path.isfile(os.path.join(root, f))
             and B.ext_of(f) in ('md', 'txt', 'html', 'py') and not any(f.startswith(x.rstrip('/')+'/') for x in a.exclude)]
    for c in a.canon:
        if c not in files: sys.exit(f'STOP: 正典ファイルが見つかりません: {c}')
    docs, secs, seen = [], [], collections.defaultdict(list)
    for f in files:
        t = open(os.path.join(root, f), encoding='utf-8-sig', errors='replace').read().replace('\r\n', '\n'); e = B.ext_of(f); title = ''; kind = ''
        if e == 'md': d = B.frontmatter(t)[0]; title, kind = d.get('title', ''), d.get('kind', '')
        if e == 'html': m = re.search(r'<title[^>]*>(.*?)</title>', t, re.S|re.I); title = B.html.unescape(m[1]).strip() if m else ''
        S = md_sections(t) if e == 'md' else py_sections(t) if e == 'py' else html_sections(t) if e == 'html' else [(1, [], t.strip())]
        if not title: title = next((h[0] for _, h, _ in S if h), '') if e == 'md' else ''
        docs.append([f, title, kind or ('未分類' if e == 'md' else e), int(f in a.canon)])
        for line, h, b in S:
            k = re.sub(r'\s+', '', b); g = -1
            if len(k) >= 80: seen[hashlib.sha1(k.encode()).hexdigest()].append(len(secs))
            secs.append([len(docs)-1, line, h, b, g])
    dup = [v for v in seen.values() if len({secs[i][0] for i in v}) > 1]
    for g, v in enumerate(dup):
        for i in v: secs[i][4] = g
    url = ''
    try:
        u = re.sub(r'\.git$', '', B.git(root, 'config', '--get', 'remote.origin.url').strip()); u = re.sub(r'^git@([^:]+):', r'https://\1/', u)
        if u.startswith('https://github.com/'): url = f"{u}/blob/{B.git(root, 'rev-parse', 'HEAD').strip()}/"
    except B.subprocess.CalledProcessError: pass
    data = {'title': a.title or os.path.basename(root), 'url': url, 'root': a.local_root, 'alias': json.load(open(a.alias, encoding='utf-8')) if a.alias else [], 'docs': docs, 'secs': secs}
    z = base64.b64encode(gzip.compress(json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode(), 9, mtime=0)).decode()
    tpl = open(a.template, encoding='utf-8').read(); assert tpl.count('__DATA__') == 1
    open(a.out, 'w', encoding='utf-8', newline='\n').write(tpl.replace('__DATA__', z))
    base = collections.Counter(os.path.basename(f) for f in files)
    print(f'DONE docs={len(docs)} sections={len(secs)} 同文の節={sum(map(len, dup))}（{len(dup)}組） 同名ファイル={sum(v for v in base.values() if v > 1)} HTML={os.path.getsize(a.out)//1024}KB')

if __name__ == '__main__': main()
