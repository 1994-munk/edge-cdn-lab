#!/usr/bin/env bash
# Make sure we never accidentally cache responses that set Set-Cookie or
# Cache-Control: private. This caught a real bug once.
set -euo pipefail
BASE="${BASE:-http://localhost:8080}"
hdrs=$(curl -s -D - -o /dev/null "$BASE/")
echo "$hdrs" | grep -qi "^Set-Cookie" && { echo "FAIL: Set-Cookie at edge"; exit 1; }
echo "$hdrs" | grep -qi "Cache-Control: private" && { echo "FAIL: private cached"; exit 1; }
echo "OK"
