# test.py (2026_1212_1333 JST)
from judge import judge,FIELDS,NEEDS
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
def read(name):
    return json.loads((Path(__file__).parent/name).read_text(encoding="utf8"))
def check(ok):
    if not ok: raise AssertionError
x=read("B.json")
for bits in product([0,1],repeat=10):
    y=deepcopy(x)
    y["report"]={k:x["report"][k] for k,b in zip(FIELDS,bits) if b}
    before=deepcopy(y)
    v=judge(y)
    check(before==y and v["missing"]==[k for k,b in zip(FIELDS,bits) if not b])
    for i,z in enumerate(v["claims"].values()):
        expect=all(bits[j] for j in ([2,3,7,8],[1,2,3,7,8],range(10))[i])
        check((z["decision"]=="候補")==expect)
print("1024 masks, 3072 decisions, input unchanged")
a=read("A.json")
v=judge(a)
check([c["decision"] for c in v["claims"].values()]==["候補","保留","保留"])
check(all(c["decision"]=="候補" for c in judge(x)["claims"].values()))
check(judge(a)==v)
print("A, B, A replay passed")
for value in [None,""," ","未確認","不明","対象外",0]:
    y=deepcopy(x)
    y["report"]["When"]=value
    check(list(judge(y)["claims"].values())[1]["decision"]=="保留")
print("7 missing or unresolved representations passed")
for changes,decision in [
 (dict(side="-"),"採用停止"),(dict(known=9),"保留"),
 (dict(withdrawn=2),"保留"),(dict(locator=""),"保留"),
 (dict(fit=None),"保留"),(dict(fit=False,reason=""),"保留")]:
    y=deepcopy(x)
    next(iter(y["claims"].values()))["rows"][0].update(changes)
    check(next(iter(judge(y)["claims"].values()))["decision"]==decision)
y=deepcopy(x)
rows=next(iter(y["claims"].values()))["rows"]
rows.append(dict(rows[0],id="counter",side="-"))
check(next(iter(judge(y)["claims"].values()))["state"]=="競合")
print("7 evidence cases passed")
for tag in ["A","B"]:
    original=read(tag+".json")
    check(judge(original)==read(tag+"-result.json"))
y=deepcopy(x)
y["report"]=deepcopy(a["report"])
check(judge(y)["missing"]==["When"])
deadline=list(judge(y)["claims"].values())[1]
check(deadline["state"]=="支持" and deadline["decision"]=="保留")
print("Evidence-only change preserved missing When. Both saved results match.")
