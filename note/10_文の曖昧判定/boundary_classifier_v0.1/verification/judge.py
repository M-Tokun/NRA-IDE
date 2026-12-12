# judge.py (2026_1212_1240 JST)
"""A replayable reducer for reviewed evidence. Times are integer ticks."""
import json, sys
from pathlib import Path

def judge(x):
    t=x['asof']
    if type(t)!=int: raise ValueError('asof')
    evidence={'+':set(), '-':set()}
    gaps=set(x['gaps'])
    trace={}
    def tick(v):
        if type(v)!=int: raise ValueError('time')
        return v
    for e in x['rows']:
        if tick(e['known'])>t: continue
        key=e['id']
        if not key or key in trace: raise ValueError('id')
        if e.get('withdrawn') is not None:
            w=tick(e['withdrawn'])
            if w<e['known']: raise ValueError('withdrawal')
            if w<=t:
                trace[key]='撤回済み'
                continue
        if e['fit'] is False and e.get('reason'):
            trace[key]=e['reason']
            continue
        if (e['fit'] is not True or not e['origin'] or not e.get('reason')
            or e['side'] not in evidence or not e.get('locator')):
            gaps.add(key+' 要審査')
            trace[key]='要審査'
            continue
        evidence[e['side']].add(e['origin'])
        trace[key]=e['side']+' '+e['reason']
    s,r=bool(evidence['+']),bool(evidence['-'])
    state=('不足','支持','反証','競合')[int(s)+2*int(r)]
    required=set(x['required'])
    missing=required-set(x['finished'])
    if x['fixed'] is not True or '根拠' not in required:
        state,decision='未集計','保留'
    elif x['due'] is not None and t<tick(x['due']) and not s:
        decision='履行待ち'
    elif gaps or missing:
        decision='保留'
    elif s and not r:
        decision='候補'
    else:
        decision='採用停止'
    return dict(state=state,decision=decision,trace=trace,
                origins={k:sorted(v) for k,v in evidence.items()},
                gaps=sorted(gaps),missing=sorted(missing))

def affected(changed,edges):
    seen=set(changed)
    while True:
        nxt=seen|{b for a,b in edges if a in seen}
        if nxt==seen: return sorted(seen)
        seen=nxt

if __name__=='__main__':
    for x in json.loads(Path(sys.argv[1]).read_text(encoding='utf8')):
        print(json.dumps([x['name'],judge(x)],ensure_ascii=False))
