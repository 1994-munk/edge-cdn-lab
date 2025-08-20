# Runbook: Cache hit ratio drop

**Symptom:** Global cache hit ratio < 80% for 10m (normal floor ~92%).

## Likely causes (in order I usually find them)

1. **New deploy added Set-Cookie or `Cache-Control: private`** to a hot
   path. Check `tests/regression_cache_headers.sh` — if it now fails,
   you found it.
2. **Cache key changed.** Look for recent edits to `proxy_cache_key`.
3. **Cache evicted faster than expected.** Long-tail traffic spike; check
   `cache_inactive` and `max_size` on the affected PoP.
4. **Cold PoP after restart.** Run `./scripts/warm_cache.sh`.

## Mitigation while diagnosing

- Increase `inactive` and `max_size` via Ansible variables, roll one PoP
  first as a canary.
