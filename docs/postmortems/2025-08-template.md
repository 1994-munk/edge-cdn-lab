# Post-mortem template

**Date:**
**Author:**
**Severity:** SEV-?

## Summary
One paragraph. What broke, who saw it, how long.

## Timeline (UTC)
- HH:MM — first alert
- HH:MM — engineer acked
- HH:MM — mitigated
- HH:MM — resolved

## Impact
Customers, regions, request volume affected.

## Root cause
What actually broke, mechanically.

## What went well
## What went badly
## Action items
- [ ] Owner — short, dated, linked to an issue.

---
Example incident below — real one we hit in the lab.

# 2025-08-26: edge-fra returned stale 502s for 6 minutes

**Severity:** SEV-3

## Summary
edge-fra kept serving cached 502 responses for ~6m after a transient origin
blip because `proxy_cache_valid 404 30s;` was unintentionally matching 502s
in an earlier draft of the config.

## Root cause
Missing explicit `proxy_cache_valid 5xx 0` rule. Default Nginx behavior
combined with `proxy_cache_use_stale` extended the lifetime of the bad
response.

## Fix
Added `proxy_cache_valid 500 502 503 504 0;` and a regression test that
asserts a 502 response is never cached.

## Action items
- [x] Add explicit non-caching for 5xx
- [x] Add regression test
- [ ] Add a Grafana panel for "cached 5xx ratio"
