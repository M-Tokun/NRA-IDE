# depth.py (2026_1212_1240 JST)
from judge import judge
# Each entry is the earliest level revealing the reviewed item.
# R = relevant but wrong scope, ? = a known unresolved discriminating question
# Gold is an external scenario stipulation. K deliberately supplies a wrong review.
design=[
 ('A',1,['','+','','','']),
 ('B',0,['','R','','','']),
 ('C',0,['','+','-','','']),
 ('D',0,['','+','','-','']),
 ('E',1,['','','','+','']),
 ('F',0,['','','','','-']),
 ('G',1,['','','','','+']),
 ('H',0,['','+?','','','']),
 ('I',1,['','+?','','','']),
 ('J',0,['','R','R','R','R']),
 ('K',0,['','+','','','']),
 ('L',1,['','+','+','+','+'])]
print('level,rule,TP,FP,FN,TN')
for d in range(5):
    counts=[[0]*4 for _ in range(3)]
    for name,truth,steps in design:
        marks=''.join(steps[:d+1])
        rows=[dict(id=str(i),origin=name if name=='L' else str(i),
                   fit=a!='R',side='-' if a=='-' else '+',known=0,
                   locator='synthetic',reason='out of scope' if a=='R' else 'fixture')
              for i,a in enumerate(marks) if a!='?']
        x=dict(asof=d,rows=rows,gaps=['?'] if '?' in marks else [],
               required=['根拠'],finished=['根拠'],fixed=True,due=None)
        decisions=['+' in marks or 'R' in marks,'+' in marks,judge(x)['decision']=='候補']
        for k,v in enumerate(decisions):
            counts[k][2*int(not v)+int(not truth)]+=1
    for k,c in enumerate(counts): print(d,['relevance','support','gate'][k],*c,sep=',')
