# audit.py (2026_1212_1240 JST)
from fractions import Fraction
from judge import judge
from itertools import product

def completion(low,high,due):
    if low>high: raise ValueError('bounds')
    return '支持' if high<=due else '反証' if low>due else '不足'

def verify():
    for low,high,due in product(range(5),repeat=3):
        if low>high: continue
        vals={i<=due for i in range(low,high+1)}
        if completion(low,high,due)!=({True:'支持',False:'反証'}[next(iter(vals))] if len(vals)==1 else '不足'):
            raise AssertionError((low,high,due))
    print('75 intervals passed')
    print('field,area,region bounds:',Fraction(10,50),Fraction(10,90),Fraction(10,60),Fraction(20,60))
    print('Brier:',[(.2-y)**2 for y in [1,0]])
    for name,fit,reason,needed in [
        ('件数割合',True,'50筆中10筆を再集計','再集計'),
        ('来年の確率',False,'同年の標本だけでは来年に移せない','予測仕様'),
        ('発言時使用',False,'後日提示のみ','当時の操作記録')]:
        x=dict(asof=2,fixed=True,required=['根拠',needed],finished=['根拠','再集計'],
               due=None,gaps=[],rows=[dict(id='a',known=2,fit=fit,origin='A',
               locator='架空原簿1–50',side='+',reason=reason)])
        print(name,judge(x))
if __name__=='__main__': verify()
