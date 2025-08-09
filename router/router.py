"""
Tiny BGP/Anycast-style router simulation.

A real CDN announces the same IP from multiple PoPs and lets BGP pick the
closest one. We can't do that in Docker, so we fake it: each request comes
in with a client region hint (header or query param) and we proxy it to the
edge node whose latency profile we configured as closest. If the chosen PoP
is unhealthy we fall through to the next-best one (graceful failover).

This is intentionally small. The point is to give the rest of the lab a
single entrypoint that mimics anycast withdraw/announce behavior so the
runbooks and dashboards have something to react to.
"""
from __future__ import annotations
import os, random, time
from flask import Flask, request, Response
import requests

# Latency map: region -> ordered list of PoPs, best first.
ROUTING = {
    "na":  ["edge-iad", "edge-fra", "edge-sin"],
    "eu":  ["edge-fra", "edge-iad", "edge-sin"],
    "ap":  ["edge-sin", "edge-fra", "edge-iad"],
}
HEALTH_TTL = 5  # seconds
_health_cache: dict[str, tuple[float, bool]] = {}

app = Flask(__name__)

def is_healthy(pop: str) -> bool:
    now = time.time()
    cached = _health_cache.get(pop)
    if cached and now - cached[0] < HEALTH_TTL:
        return cached[1]
    try:
        ok = requests.get(f"http://{pop}/healthz", timeout=0.5).ok
    except requests.RequestException:
        ok = False
    _health_cache[pop] = (now, ok)
    return ok

def pick_pop(region: str) -> str | None:
    for pop in ROUTING.get(region, ROUTING["na"]):
        if is_healthy(pop):
            return pop
    return None

@app.route("/healthz")
def healthz():
    return "ok\n", 200

@app.route("/", defaults={"path": ""}, methods=["GET", "HEAD"])
@app.route("/<path:path>", methods=["GET", "HEAD"])
def proxy(path: str):
    region = request.headers.get("X-Client-Region") \
        or request.args.get("region") \
        or random.choice(list(ROUTING.keys()))
    pop = pick_pop(region)
    if not pop:
        return Response("no healthy PoP", status=503)
    upstream = f"http://{pop}/{path}"
    r = requests.request(request.method, upstream, headers={"Host": "lab.local"},
                         params=request.args, stream=True, timeout=5)
    resp = Response(r.iter_content(8192), status=r.status_code)
    for h in ("Content-Type", "X-Cache-Status", "X-Edge-PoP"):
        if h in r.headers: resp.headers[h] = r.headers[h]
    resp.headers["X-Anycast-Region"] = region
    return resp

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
