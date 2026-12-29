# Phase 1 verifier: compares extractor log vs hard tool log.
# Worker = does task. Extractor = writes numbers. Verifier = checks numbers.

hard_log = {
    "task": "T1", "agent": "A6", "start": "09:00", "end": "10:30",
    "cost": 24.00, "errors": 1, "retries": 1, "quality": 0.90,
}
extractor_log = {
    "task": "T1", "agent": "A6", "start": "09:00", "end": "10:00",  # wrong end
    "cost": 24.00, "errors": 0, "retries": 1, "quality": 0.99,  # wrong errors/quality
}

def verify(hard, extracted):
    problems = []
    for field in hard:
        if hard[field] != extracted.get(field):
            problems.append(f"{field}: extractor says {extracted.get(field)}, hard log says {hard[field]}")
    confidence = 1 - (len(problems) / len(hard))
    decision = "auto-pass" if not problems else "escalate to human"
    return problems, round(confidence, 2), decision

problems, confidence, decision = verify(hard_log, extractor_log)
print("Problems found:")
for p in problems:
    print("-", p)
print("Confidence:", confidence)
print("Decision:", decision)
