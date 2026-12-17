---
name: clawmas-ops-triage
description: Triage noisy service logs into a prioritized morning brief with deduplication, severity scoring, and suggested next actions. Use when a user pastes logs or asks what broke overnight.
---

# Clawmas Ops Triage

When triggered:
1. Run `scripts/triage.py` on the supplied log file (or stdin sample).
2. Read the JSON brief: incidents grouped by fingerprint, severity score, first/last seen, count, and a suggested owner action.
3. Reply with the top 3 incidents only, each with evidence lines and one concrete next step. Never invent log lines.
4. If severity >= 80, ask before running any remediation command. Read-only diagnosis is always allowed.
5. Save the brief to memory so tomorrow's run can report "new / recurring / resolved".
