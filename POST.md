---
title: Clawmas Ops Triage — OpenClaw turns overnight logs into a 3-incident morning brief
published: false
tags: openclawchallenge
---

*This is a submission for the OpenClaw Challenge: Round 2.*

## Track
Workshop Wonders

## What I built
An OpenClaw skill (`clawmas-ops-triage`) for solo operators: paste overnight service logs, get a prioritized morning brief instead of 10,000 lines. The skill runs a stdlib-only triage script that fingerprints messages (numbers normalized), deduplicates repeats, scores severity, keeps evidence lines, and suggests one concrete next action per incident. OpenClaw then reports only the top 3, saves the brief to memory for new/recurring/resolved tracking, and — safety rule — asks before any remediation command when severity ≥ 80; diagnosis stays read-only.

## Demo
30-second walkthrough video: [attach demo.mp4 / YouTube link after upload]

Real run on the bundled `sample.log`:
- worker CRITICAL, severity 91 — queue stalled, page owner
- db ERROR ×3 deduplicated into one incident, severity 73 — open ticket with evidence
- cache WARN, severity 41 — watch only

## Code
[GitHub repo link after push — SKILL.md + scripts/triage.py + sample.log + demo-output.json]

## How to test
`python3 scripts/triage.py sample.log` — no dependencies, no API key. Then drop the skill folder into OpenClaw and ask: "what broke overnight?" with a log file attached.

AI disclosure: built with AI coding assistance; logic and tests verified locally.
