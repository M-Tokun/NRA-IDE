#!/usr/bin/env python3
"""文書索引ビューアを作る（標準ライブラリのみ、対象リポジトリは読むだけ）。build_index.py と build_city.py を同じフォルダに置く。

例:
  python build_index_viewer.py --repo . --canon theory/AXIOMS.md --canon FORMULA.md --exclude obsidian-map --alias aliases.json --title NRA-IDE
"""
import argparse, base64, collections, datetime, glob, gzip, hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_city as B, build_index as X

def newest(pat):
    f = sorted(glob.glob(os.path.join(HERE, pat)))
    return f[-1] if f else None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--repo', default='.')
    for k in ('--canon', '--exclude'): ap.add_argument(k, action='append', default=[])
    ap.add_argument('--alias'); ap.add_argument('--title'); ap.add_argument('--local-root', default='')
    ap.add_argument('--template', default=newest('doc-index-viewer_template-*.html')); ap.add_argument('--manual', default=newest('README_Doc_Index_Viewer_*.md')); ap.add_argument('--out')
    a = ap.parse_args(); root = B.git(a.repo, 'rev-parse', '--show-toplevel').strip(); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))
    title = a.title or os.path.basename(root); out = a.out or f"{title}_doc-index-viewer-{now:%Y%m%d-%H%M}.html"
    if os.path.exists(out): sys.exit(f'STOP: 同じ名前のファイルがあるため上書きしません: {out}')
    files = [f for f in B.git(root, 'ls-files', '-z').split('\0') if f and os.path.isfile(os.path.join(root, f)) and B.ext_of(f) in ('md', 'txt', 'html', 'py')
             and not any(f.startswith(x.rstrip('/')+'/') for x in a.exclude)]
    for c in a.canon:
        if c not in files: sys.exit(f'STOP: 正典ファイルが見つかりません: {c}')
    docs, secs, seen = [], [], collections.defaultdict(list)
    for f in files:
        t = open(os.path.join(root, f), encoding='utf-8-sig', errors='replace').read().replace('\r\n', '\n').replace('\r', '\n'); e = B.ext_of(f); name = kind = ''
        if e == 'md': d = B.frontmatter(t)[0]; name, kind = d.get('title', ''), d.get('kind', ''); S = X.md_sections(t)
        elif e == 'py': S = X.py_sections(t)
        else:
            if e == 'html': m = re.search(r'<title[^>]*>(.*?)</title>', t, re.S|re.I); name = B.html.unescape(m[1]).strip() if m else ''; t = X.html_sections(t)[0][2]
            S = [(1, [], t)]
        if not name and e == 'md': name = next((h[0] for _, h, _ in S if h), '')
        n = len(t.split('\n')); docs.append([f, name, kind or ('未分類' if e == 'md' else e), int(f in a.canon), t])
        for j, (line, h, b) in enumerate(S):
            k = re.sub(r'\s+', '', b)
            if len(k) >= 80: seen[hashlib.sha1(k.encode()).hexdigest()].append(len(secs))
            secs.append([len(docs)-1, line, h, line if e == 'md' and h else line-1, S[j+1][0]-1 if j+1 < len(S) else n, -1])
    dup = [v for v in seen.values() if len({secs[i][0] for i in v}) > 1]
    for g, v in enumerate(dup):
        for i in v: secs[i][5] = g
    head = B.git(root, 'rev-parse', 'HEAD').strip(); url = ''
    try:
        u = re.sub(r'^git@([^:]+):', r'https://\1/', re.sub(r'\.git$', '', B.git(root, 'config', '--get', 'remote.origin.url').strip()))
        if u.startswith('https://github.com/'): url = f'{u}/blob/{head}/'
    except B.subprocess.CalledProcessError: pass
    data = {'title': title, 'url': url, 'root': a.local_root, 'stamp': f'{head[:7]} / {now:%Y-%m-%d %H:%M} 作成', 'docs': docs, 'secs': secs,
            'alias': json.load(open(a.alias, encoding='utf-8')) if a.alias else [], 'manual': open(a.manual, encoding='utf-8').read() if a.manual else '# 使い方\n\n説明書が組み込まれていません。'}
    z = base64.b64encode(gzip.compress(json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode(), 9, mtime=0)).decode()
    tpl = open(a.template, encoding='utf-8').read(); assert tpl.count('__DATA__') == 1
    open(out, 'w', encoding='utf-8', newline='\n').write(tpl.replace('__DATA__', z))
    print(f'DONE 文書={len(docs)} 節={len(secs)} 同文={len(dup)}組 {os.path.getsize(out)//1024}KB -> {out}')

if __name__ == '__main__': main()
