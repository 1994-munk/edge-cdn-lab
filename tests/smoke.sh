#!/usr/bin/env bash
# Smoke tests run after every deploy.
set -euo pipefail
BASE="${BASE:-http://localhost:8080}"
fail() { echo "FAIL: $*" >&2; exit 1; }

curl -fsS "$BASE/healthz" >/dev/null || fail "router /healthz down"
for pop in iad fra sin; do
  curl -fsS "http://edge-$pop/healthz" >/dev/null || fail "edge-$pop down"
done

# Second hit on a cacheable path should be a HIT.
curl -s -o /dev/null "$BASE/"
status=$(curl -s -D - -o /dev/null "$BASE/" | awk '/X-Cache-Status/ {print $2}' | tr -d '\r')
[ "$status" = "HIT" ] || fail "expected HIT, got '$status'"

echo "OK"
