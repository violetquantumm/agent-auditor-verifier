base={"task":"T1","agent":"A6","start":540,"end":630,"cost":24.0,"errors":1,"retries":1,"approvals":1,"quality":0.90,"source":"tool-log","confidence":0.95,"deadline_met":True,"blocker":"none","self_check":"rechecked"}
def verify(h,e):
    p=[]
    for f in ["task","agent","errors","retries","approvals","source","deadline_met","blocker","self_check"]:
        if h[f]!=e.get(f): p.append(f)
    if abs(h["start"]-e["start"])>5: p.append("start")
    if abs(h["end"]-e["end"])>5: p.append("end")
    if abs(h["cost"]-e["cost"])>h["cost"]*0.01: p.append("cost")
    if abs(h["quality"]-e["quality"])>0.02: p.append("quality")
    if e["confidence"]<0.80: p.append("confidence")
    return p
cases=[]
for i in range(10):
    e=dict(base,end=630+i%4,cost=24+0.1*(i%2),quality=0.90+0.005*(i%3))
    cases.append((f"clean{i+1}",e,True))
bad=[("missing source",{"source":""}),("wrong agent",{"agent":"A2"}),("hidden errors",{"errors":0}),("deadline lie",{"deadline_met":False}),("fake self_check",{"self_check":"looks fine"}),("big cost",{"cost":20}),("big time",{"end":600}),("big quality",{"quality":0.99}),("missing blocker",{"blocker":""}),("low confidence",{"confidence":0.50})]
for name,change in bad:
    e=dict(base); e.update(change); cases.append((name,e,False))
correct=0
for name,e,should_pass in cases:
    problems=verify(base,e); passed=not problems
    ok=passed==should_pass; correct+=ok
    print(name,"PASS" if passed else "ESCALATE "+",".join(problems),"correct" if ok else "WRONG")
print(f"Accuracy {correct}/{len(cases)} = {correct/len(cases):.0%}")
