#!/usr/bin/env python3
"""Group noisy logs into a prioritized incident brief (stdlib only)."""
import json, re, sys
from collections import defaultdict

SEV = {"FATAL": 100, "CRITICAL": 90, "ERROR": 70, "WARN": 40, "WARNING": 40, "INFO": 5}
LINE = re.compile(r"^(?P<ts>\S+)\s+(?P<level>FATAL|CRITICAL|ERROR|WARN|WARNING|INFO)\s+\[(?P<svc>[^\]]+)\]\s+(?P<msg>.*)$")

def fingerprint(msg):
    return re.sub(r"\d+", "#", msg).strip().lower()[:120]

def triage(lines):
    groups = defaultdict(lambda: {"count": 0, "first": None, "last": None, "evidence": []})
    for raw in lines:
        m = LINE.match(raw.strip())
        if not m:
            continue
        key = (m["svc"], fingerprint(m["msg"]))
        g = groups[key]
        g.update(service=m["svc"], level=m["level"], message=m["msg"])
        g["count"] += 1
        g["first"] = g["first"] or m["ts"]; g["last"] = m["ts"]
        if len(g["evidence"]) < 2:
            g["evidence"].append(raw.strip())
    incidents = []
    for g in groups.values():
        score = min(100, SEV[g["level"]] + min(20, g["count"]))
        action = ("page owner now; read-only diagnosis first" if score >= 80 else
                  "open ticket with evidence attached" if score >= 50 else "watch; no action yet")
        incidents.append({**g, "severity": score, "suggested_action": action})
    return {"incidents": sorted(incidents, key=lambda x: -x["severity"])}

if __name__ == "__main__":
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    print(json.dumps(triage(src), indent=2))
