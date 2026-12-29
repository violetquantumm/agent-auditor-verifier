def check(name, hard, extracted, tol):
    diff=abs(hard-extracted)
    print(name, "hard", hard, "extractor", extracted, "diff", round(diff,4), "tolerance", tol, "PASS" if diff<=tol else "FAIL/escalate")
check("end_minutes_small", 630, 633, 5)
check("end_minutes_big", 630, 600, 5)
check("cost_small", 24.00, 24.20, 0.24)
check("cost_big", 24.00, 20.00, 0.24)
check("quality_small", 0.90, 0.91, 0.02)
check("quality_big", 0.90, 0.99, 0.02)
