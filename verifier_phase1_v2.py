fields = ["task","agent","start","end","cost","errors","retries","approvals","quality","source","confidence","deadline_met","blocker","self_check"]
hard = {"task":"T1","agent":"A6","start":"09:00","end":"10:30","cost":24.0,"errors":1,"retries":1,"approvals":1,"quality":0.90,"source":"tool-log","confidence":0.95,"deadline_met":True,"blocker":"none","self_check":"rechecked steps, found 1 error"}
extracted = dict(hard, end="10:00", errors=0, quality=0.99, self_check="looks fine")
problems=[]
for f in fields:
    if hard[f] != extracted.get(f):
        problems.append(f"{f}: extractor {extracted.get(f)} vs hard {hard[f]}")
print(f"Fields checked: {len(fields)}")
print("Problems:", len(problems))
for p in problems: print("-",p)
print("Confidence:", round(1-len(problems)/len(fields),2))
print("Decision:", "escalate" if problems else "auto-pass")
