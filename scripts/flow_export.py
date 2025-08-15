"""Read nginx JSON access logs, emit Kentik-shaped flow records on stdout.

Tail-friendly: works with `tail -F edge.json | python flow_export.py`.
"""
from __future__ import annotations
import json, sys, time

def to_flow(rec: dict) -> dict:
    return {
        "ts": rec.get("ts"),
        "src_ip": rec.get("client"),
        "dst_pop": rec.get("pop"),
        "l4_dst_port": 80,
        "application": "http",
        "in_bytes": 0,
        "out_bytes": int(rec.get("bytes", 0)),
        "status": rec.get("status"),
        "cache": rec.get("cache"),
        "rt_ms": int(float(rec.get("rt", 0)) * 1000),
    }

def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        print(json.dumps(to_flow(rec)), flush=True)

if __name__ == "__main__":
    main()
