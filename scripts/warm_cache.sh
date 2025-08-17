#!/usr/bin/env bash
# Pre-warm the edge cache after a cold start or full purge.
set -euo pipefail
TARGET="${1:-http://localhost:8080}"
for path in / /large.txt /healthz; do
  for region in na eu ap; do
    curl -s -o /dev/null -H "X-Client-Region: $region" "$TARGET$path" \
      && echo "warmed $region $path"
  done
done
