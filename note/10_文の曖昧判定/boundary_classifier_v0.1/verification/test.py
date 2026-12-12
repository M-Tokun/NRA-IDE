# test.py (2026_1212_1240 JST)
from judge import judge,affected
from itertools import product
import json
from pathlib import Path
base=dict(asof=2,fixed=True,required=['根拠'],finished=['根拠'],due=None,gaps=[])
p=dict(id='P',known=1,fit=True,origin='A',locator='仮想原簿1行',side='+',reason='対象一致')
n=dict(p,id='N',origin='B',side='-',reason='同一対象に反対記録',locator='仮想監査簿1行')
cases=[]
def case(name,rows,expected,**kw):
    x=dict(base,name=name,rows=rows,**kw)
    out=judge(x)
    if out['state']+'/'+out['decision']!=expected: raise AssertionError(name)
    cases.append(x)
case('未発見',[],'不足/採用停止')
case('原簿',[p],'支持/候補')
case('反対記録',[n],'反証/採用停止')
case('両立不能',[p,n],'競合/採用停止')
case('逆順',[n,p],'競合/採用停止')
case('転載',[p,dict(p,id='P2'),n],'競合/採用停止')
case('未審査反証',[p,dict(n,fit=None)],'支持/保留')
case('未完',[p],'支持/保留',finished=[])
case('当初',[dict(p,known=3)],'不足/採用停止')
case('後日',[dict(p,known=3)],'支持/候補',asof=3)
case('撤回前',[dict(p,withdrawn=3)],'支持/候補')
case('撤回後',[dict(p,withdrawn=3)],'不足/採用停止',asof=3)
case('期限前',[],'不足/履行待ち',due=3)
case('早期完了',[p],'支持/候補',due=3)
case('期限到来',[],'不足/保留',due=2,gaps=['完了時刻未取得'])
case('対象外',[dict(p,fit=False,reason='別年度')],'不足/採用停止')
case('命題不定',[p],'未集計/保留',fixed=False)
case('根拠検査欠落',[p],'未集計/保留',required=['時刻'],finished=['時刻'])
case('出典位置なし',[dict(p,locator='')],'不足/保留')
case('除外理由なし',[p,dict(n,fit=False,reason='')],'支持/保留')
for s,r,f,m,g,w in product([False,True],repeat=6):
    x=dict(base,rows=[p]*s+[n]*r,fixed=f,finished=['根拠']*m,
           gaps=['?']*g,due=3 if w else None)
    if (judge(x)['decision']=='候補')!=(f and m and not g and s and not r):
        raise AssertionError(x)
if affected(['A'],[('A','B'),('B','C'),('C','B'),('D','E')])!=['A','B','C']:
    raise AssertionError('graph')
print(len(cases),'cases, 64 gate combinations, 1 graph passed')
if __name__=='__main__' and '--export' in __import__('sys').argv:
    Path('cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2),encoding='utf8')
