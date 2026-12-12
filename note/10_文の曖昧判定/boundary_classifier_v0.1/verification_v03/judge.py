# judge.py (2026_1212_1333 JST)
"""Read one frozen report. No enrichment or external lookup."""
import json, sys, hashlib
from pathlib import Path

FIELDS = "Who When Where What Why How HowMuch Result Verification Remaining".split()
NEEDS = {
    "成果物の内容一致": ["Where","What","Result","Verification"],
    "期限内の内容一致": ["Where","What","Result","Verification","When"],
    "作業全体の完了": FIELDS,
}

def present(v):
    return isinstance(v,str) and bool(v.strip()) and v.strip() not in {
        "不明","未確認","未記載","対象外","不詳","?","-","N/A"}

def judge(x):
    t=x["asof"]
    a=x["report"]
    if type(t)!=int or type(a)!=dict or not present(x["id"]):
        raise ValueError("invalid snapshot")
    if set(a)-set(FIELDS): raise ValueError("unknown field")
    missing=[f for f in FIELDS if f not in a or a[f] is None or
             (isinstance(a[f],str) and not a[f].strip())]
    unconfirmed=[f for f in FIELDS if f not in missing and not present(a[f])]
    digest=hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()
    out={}
    if set(x["claims"])!=set(NEEDS): raise ValueError("claim set")
    for c,need in NEEDS.items():
        z=x["claims"][c]
        signs={"+":set(),"-":set()}
        trace={}
        if type(z["gaps"])!=list or type(z["rows"])!=list:
            raise ValueError("invalid lists")
        gaps=z["gaps"].copy()
        if z["fixed"] is not True: gaps.append("事前条件未確定")
        if z["reviewed"] is not True: gaps.append("審査未完了")
        for e in z["rows"]:
            k=e["known"]
            if type(k)!=int: raise ValueError("known")
            if k>t: continue
            i=e["id"]
            if not present(i) or i in trace: raise ValueError("id")
            w=e.get("withdrawn")
            if w is not None:
                if type(w)!=int or w<k: raise ValueError("withdrawn")
                if w<=t:
                    trace[i]="撤回済み"
                    continue
            if e["fit"] is False and present(e.get("reason")):
                trace[i]="除外 "+e["reason"]
            elif (e["fit"] is True and e.get("side") in signs and
                  all(present(e.get(f)) for f in ["origin","locator","reason"])):
                signs[e["side"]].add(e["origin"])
                trace[i]=e["side"]+e["reason"]
            else:
                gaps.append(i+" 要審査")
                trace[i]="未確定"
        s,r=bool(signs["+"]),bool(signs["-"])
        blocked=[f for f in need if f in missing+unconfirmed]
        decision=("採用停止" if r else "保留" if blocked or gaps or not s
                  else "候補")
        out[c]=dict(state=["不足","支持","反証","競合"][s+2*r],
                    decision=decision,blocked=blocked,gaps=gaps,trace=trace,
                    origins={k:sorted(v) for k,v in signs.items()})
    return dict(id=x["id"],sha256=digest,missing=missing,
                unconfirmed=unconfirmed,claims=out)

def unique(pairs):
    d=dict(pairs)
    if len(d)!=len(pairs): raise ValueError("duplicate key")
    return d

if __name__=="__main__":
    x=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"),
                 object_pairs_hook=unique)
    print(json.dumps(judge(x),ensure_ascii=False,indent=2))
