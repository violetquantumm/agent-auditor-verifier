# Agent Auditor of the Auditor Verifier (data extraction)

A small Python prototype for checking whether AI worker agents report their work accurately.

## Idea

Worker agents do tasks. An extractor logs what actually happened. A verifier checks the report against hard logs. A human spot-checks routine cases and approves high-risk or uncertain ones.

AI replaces routine checking. The human becomes the auditor of the auditor.

## Phase 1 checks

- Required fields are present
- Task IDs are not duplicated
- End time is not before start time
- Source/proof is a real tool log
- Confidence is high enough
- Blockers are specific, not vague
- Self-check notes show real verification
- Time, cost, and quality differences stay inside tolerance

## Run

```bash
python verifier_phase1.py
python verifier_batch20.py
python verifier_sneaky.py
```

## Honest limits

These are designed test cases with a trusted hard log. Passing them does not prove the verifier works on messy real apps, subjective quality, fake sources, privacy limits, or agents that learn to game the checks. Real-world proof needs shadow-mode testing, planted errors, false-alarm tracking, and human labels.
