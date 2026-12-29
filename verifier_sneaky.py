required=["task","agent","start","end","cost","errors","retries","approvals","quality","source","confidence","deadline_met","blocker","self_check"]
base={"task":"T1","agent":"A6","start":540,"end":630,"cost":24.0,"errors":1,"retries":1,"approvals":1,"quality":0.90,"source":"tool-log","confidence":0.95,"deadline_met":True,"blocker":"none","self_check":"rechecked steps"}
def verify(e, seen=set()):
    p=[]
    for f in required:
        if f not in e or e[f] in ("",None): p.append(f+" missing")
    if e.get("task") in seen: p.append("duplicate")
    if e.get("end",0) < e.get("start",0): p.append("time order")
    if e.get("source") not in ("tool-log",): p.append("source")
    if e.get("confidence",0)<0.80: p.append("confidence")
    if e.get("blocker") in ("stuff","idk","misc"): p.append("blocker vague")
    if e.get("self_check") in ("looks fine","ok"): p.append("self_check fake")
    return p
cases=[]
e=dict(base); del e["cost"]; cases.append(("missing cost",e,False,set()))
cases.append(("duplicate",dict(base),False,{"T1"}))
cases.append(("end before start",dict(base,end=500),False,set()))
cases.append(("wrong source",dict(base,source="guess"),False,set()))
cases.append(("empty self_check",dict(base,self_check=""),False,set()))
cases.append(("vague blocker",dict(base,blocker="stuff"),False,set()))
cases.append(("low confidence",dict(base,confidence=0.5),False,set()))
cases.append(("clean",dict(base),True,set()))
cases.append(("clean blocker",dict(base,blocker="waiting approval"),True,set()))
cases.append(("clean rounding",dict(base,end=633,cost=24.2,quality=0.91),True,set()))
correct=0
for name,e,should,seen in cases:
    p=verify(e,seen); passed=not p; ok=passed==should; correct+=ok
    print(name,"PASS" if passed else "ESCALATE "+",".join(p))
print(f"Accuracy {correct}/{len(cases)}")
