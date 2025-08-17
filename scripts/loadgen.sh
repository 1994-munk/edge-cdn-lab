#!/usr/bin/env bash
# Tiny load generator. Mixes hot keys (cache hits) with long-tail
# (cache misses) so the dashboards have realistic traffic to chew on.
set -euo pipefail
TARGET="${1:-http://localhost:8080}"
DURATION="${2:-60}"
echo "Hitting $TARGET for ${DURATION}s..."
end=$(( $(date +%s) + DURATION ))
hits=0
while [ "$(date +%s)" -lt "$end" ]; do
  region=$(printf "na\neu\nap\n" | shuf -n1)
  if [ $((RANDOM % 4)) -eq 0 ]; then
    path="/large.txt?v=$RANDOM"   # long-tail miss
  else
    path="/"                       # hot key, should HIT
  fi
  curl -s -o /dev/null -H "X-Client-Region: $region" "$TARGET$path"
  hits=$((hits+1))
done
echo "issued $hits requests"
