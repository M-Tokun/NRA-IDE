#!/usr/bin/env python3
"""Gitリポジトリを「街」のデータへ変換し、単一HTMLを作る（標準ライブラリのみ）。

例:
  python build_city.py --repo . --canon theory/AXIOMS.md --canon FORMULA.md --exclude obsidian-map
--canon を省くと、類似度の指標なしで作る。リポジトリ側のファイルは読むだけで変更しない。
"""
import argparse, collections, html, json, math, os, posixpath, re, statistics, subprocess, sys, unicodedata, urllib.parse

TEXT = {'md','txt','py','json','html','csv','js','css','xml','svg','ps1','sh','yml','yaml','toml','cff','tex','ts','base','ini'}
SIM_SKIP = {'csv','svg','css'}          # 文章として比べられない形式は類似度の対象外
MAX_CHARS = 400_000                     # 1ファイルで比較に使う文字数の上限

def git(repo, *a):
    return subprocess.run(['git','-C',repo,*a], check=True, capture_output=True).stdout.decode('utf-8','replace')

def ext_of(p):
    return posixpath.splitext(p)[1][1:].lower() or '(なし)'

def frontmatter(t):
    m = re.match(r'\ufeff?---\r?\n(.*?)\r?\n---', t, re.S)
    if not m: return {}, t
    d = {k: v.split('   #')[0].strip().strip('"\'') for k, v in re.findall(r'^([A-Za-z_]+):[ \t]*(.*)$', m[1], re.M)}
    return d, t[m.end():]

JA = re.compile(r'[\u3040-\u30ff\u4e00-\u9fff々ー]+')

def plain(t, ext):
    if ext == 'html':
        t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S|re.I)
        t = html.unescape(re.sub(r'<[^>]*>', ' ', t))
    t = re.sub(r'data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+', ' ', t)
    return unicodedata.normalize('NFKC', t).lower()[:MAX_CHARS]

def lang_of(t):
    j = sum(map(len, JA.findall(t))); e = len(re.findall(r'[a-z]', t))
    return 'ja' if j > 0.15*(j+e) else 'en'

def terms(t, lang):
    """日本語は文字2-gram、英語は単語。言語をまたいで混ぜない。"""
    if lang == 'en': return collections.Counter(re.findall(r'[a-z][a-z_]{2,}', t))
    return collections.Counter(r[i:i+2] for r in JA.findall(t) for i in range(len(r)-1))

def similarity(texts, canon):
    """TF-IDFコサイン類似度を言語別に計算する。正典が複数なら最大値を採る。
    日英の翻訳ペア（_EN / _JP）が10組以上あれば、英語側をペア比の中央値で割って尺度を揃える。
    戻り値: {path: (補正後, 補正前, 最も近い正典, 言語)}, 係数, ペア数"""
    texts = {p: t for p, t in texts.items() if len(t) >= 100 or p in canon}
    lang = {p: lang_of(t) for p, t in texts.items()}; raw = {}
    for L in ('ja', 'en'):
        fs = [p for p in texts if lang[p] == L]
        tf = {p: terms(texts[p], L) for p in {*fs, *canon}}
        df = collections.Counter(g for c in tf.values() for g in c); n = len(tf)
        def vec(c):
            v = {g: (1+math.log(k))*math.log((1+n)/(1+df[g])) for g, k in c.items()}
            return v, math.sqrt(sum(x*x for x in v.values())) or 1
        cv = [(p, *vec(tf[p])) for p in canon]
        for p in fs:
            v, z = vec(tf[p])
            raw[p] = max((sum(x*w[g] for g, x in v.items() if g in w)/(z*y), q) for q, w, y in cv)
    ratio = [raw[p][0]/raw[q][0] for p in raw if '_EN.' in p for q in [p.replace('_EN.', '_JP.')]
             if q in raw and lang[p] == 'en' and lang[q] == 'ja' and raw[q][0] > 0]
    k = statistics.median(ratio) if len(ratio) >= 10 else 1
    return {p: (s if p in canon else min(1, s/k if lang[p] == 'en' else s), s, q, lang[p]) for p, (s, q) in raw.items()}, k, len(ratio)

def links(files, texts):
    S = set(files); base = collections.defaultdict(list)
    for f in files:
        b = posixpath.basename(f); base[b].append(f); base[posixpath.splitext(b)[0]].append(f)
    E = {}
    def add(a, b, t):
        if a != b: E.setdefault((a, b), t)       # 同じ組は link > path > import の順で1本
    for f, t in texts.items():
        if ext_of(f) != 'md': continue
        for m in re.findall(r'\]\(<?([^)\s>]+)', t):
            if re.match(r'[a-z]+:|#', m): continue
            p = posixpath.normpath(posixpath.join(posixpath.dirname(f), urllib.parse.unquote(m.split('#')[0])))
            if p in S: add(f, p, 'link')
        for m in re.findall(r'\[\[([^\]|#]+)', t):
            c = base.get(m.strip().split('/')[-1], [])
            if len(c) == 1: add(f, c[0], 'link')
    for f, t in texts.items():
        if ext_of(f) != 'md': continue
        for m in re.findall(r'`([^`\s]+/[^`\s]+\.\w{1,5})`', t):
            if m in S: add(f, m, 'path')
    for f, t in texts.items():
        if ext_of(f) != 'py': continue
        for a, b in re.findall(r'^\s*(?:from\s+([\w.]+)\s+import|import\s+([\w.]+))', t, re.M):
            c = [x for x in base.get((a or b).split('.')[-1], []) if x.endswith('.py')]
            if len(c) == 1: add(f, c[0], 'import')
    return E

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.'); ap.add_argument('--canon', action='append', default=[])
    ap.add_argument('--exclude', action='append', default=[], help='除外するフォルダ')
    ap.add_argument('--attr', default='kind', help='色分けに使うfrontmatterの属性')
    ap.add_argument('--title'); ap.add_argument('--out', default='city.html')
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument('--template', default=os.path.join(here, 'city_template.html'))
    a = ap.parse_args()
    root = git(a.repo, 'rev-parse', '--show-toplevel').strip()
    files = [f for f in git(root, 'ls-files', '-z').split('\0') if f and os.path.isfile(os.path.join(root, f))
             and not any(f == x or f.startswith(x.rstrip('/')+'/') for x in a.exclude)]
    for c in a.canon:
        if c not in files: sys.exit(f'STOP: 正典ファイルが見つかりません: {c}')
    raw = {f: open(os.path.join(root, f), encoding='utf-8-sig', errors='replace').read() for f in files if ext_of(f) in TEXT}
    fm = {f: frontmatter(t) for f, t in raw.items() if ext_of(f) == 'md'}
    sim, k, pairs = similarity({f: plain(fm[f][1] if f in fm else t, ext_of(f)) for f, t in raw.items()
                      if ext_of(f) not in SIM_SKIP}, a.canon) if a.canon else ({}, 1, 0)
    E = links(files, raw); idx = {f: i for i, f in enumerate(files)}
    ind, outd = collections.Counter(b for _, b in E), collections.Counter(x for x, _ in E)
    nodes = []
    for f in files:
        d = fm.get(f, ({}, ''))[0]
        s = sim.get(f)
        nodes.append({'p': f, 't': d.get('title', ''),
            'c': {'kind': d.get(a.attr) or ('未分類' if ext_of(f) == 'md' else 'Markdown以外'),
                  'area': f.split('/')[0] if '/' in f else '(直下)', 'ext': ext_of(f), 'lang': {'ja':'日本語','en':'英語など'}[s[3]] if s else '対象外'},
            'm': {'sim': round(s[0], 4) if s else None, 'in': ind[f], 'out': outd[f],
                  'size': os.path.getsize(os.path.join(root, f))},
            **({'near': s[2], 'raw': round(s[1], 4)} if s else {}), **({'canon': 1} if f in a.canon else {})})
    try:
        url = re.sub(r'\.git$', '', git(root, 'config', '--get', 'remote.origin.url').strip())
        url = re.sub(r'^git@([^:]+):', r'https://\1/', url)
    except subprocess.CalledProcessError: url = ''
    head = git(root, 'rev-parse', 'HEAD').strip()
    metrics = ([{'key':'sim','label':'正典との類似度','digits':3,'desc':'語句の近さ（TF-IDFコサイン、日英別に計算）。比較先は '+'、'.join(a.canon)+'。'+(f'英語文書は翻訳ペア{pairs}組の比の中央値{k:.2f}で割って補正。' if k != 1 else '')+'正しさや正典との整合は示しません。'}] if sim else []) + [
        {'key':'in','label':'参照されている数','digits':0,'desc':'リンク、パス表記、importで参照しているファイルの数。'},
        {'key':'out','label':'参照している数','digits':0,'desc':'このファイルから参照しているファイルの数。'},
        {'key':'size','label':'ファイルサイズ','digits':0,'unit':'bytes','desc':'ファイルの大きさ（バイト）。'}]
    data = {'title': a.title or posixpath.basename(root), 'commit': head[:7],
        'url': f'{url}/blob/{head}/' if url.startswith('https://github.com/') else '',
        'metrics': metrics, 'height': metrics[0]['key'], 'base': 'size',
        'categories': [{'key':'kind','label':'種別'},{'key':'area','label':'領域'},{'key':'ext','label':'拡張子'},{'key':'lang','label':'言語'}], 'color': 'kind',
        'edgeTypes': [{'key':'link','label':'リンク'},{'key':'path','label':'パス表記'},{'key':'import','label':'import'}],
        'nodes': nodes, 'edges': [[idx[x], idx[y], t] for (x, y), t in E.items()]}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    out = os.path.splitext(a.out)[0]
    open(out+'.json', 'w', encoding='utf-8', newline='\n').write(js)
    tpl = open(a.template, encoding='utf-8').read()
    assert tpl.count('/*DATA*/null') == 1
    open(a.out, 'w', encoding='utf-8', newline='\n').write(tpl.replace('/*DATA*/null', js.replace('<', '\\u003c')))
    print(f'DONE files={len(files)} edges={len(E)} sim={len(sim)} 補正係数={k:.3f}({pairs}組) -> {a.out}')

if __name__ == '__main__': main()
