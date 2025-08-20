# Runbook: Origin degraded

**Symptom:** Origin egress error rate > 1% for 5m, or p95 origin RTT > 2s.

## 1. Confirm

- Grafana → Edge Overview → Origin egress panel: is it global or per-PoP?
- `curl -s http://origin/healthz` from a jump host.

## 2. Contain

- If global: cache TTL is already saving us. **Do not flush caches.**
- Bump stale TTL temporarily:
  ```
  ansible-playbook -i ansible/inventory/lab.yml ansible/site.yml \
    -e stale_codes='["error","timeout","updating","http_500","http_502","http_503","http_504"]' \
    -e cache_inactive=60m
  ```
- If single PoP only: page the region owner.

## 3. Diagnose

- `tail -F /var/log/nginx/edge.json | jq 'select(.status>=500)'`
- Check origin logs and recent deploys (`git log --oneline -20`).

## 4. Recover

- Roll back the last origin deploy if correlated.
- Once origin is green: `./scripts/warm_cache.sh` to pre-warm new objects.

## 5. Post-incident

- File a post-mortem in `docs/postmortems/`. Blameless. Focus on the
  detection gap and the recovery time, not the human who deployed.
