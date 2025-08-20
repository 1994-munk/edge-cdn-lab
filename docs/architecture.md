# Architecture

```
              +----------------+
              | anycast-router |  (region-aware, health-checked)
              +-------+--------+
                      |
        +-------------+-------------+
        |             |             |
   +---------+   +---------+   +---------+
   | edge-iad|   | edge-fra|   | edge-sin|
   +----+----+   +----+----+   +----+----+
        \             |             /
         +------------+------------+
                      |
                  +---v---+
                  | origin|
                  +-------+
```

## Why this shape

- **Anycast-style entrypoint** so dashboards and runbooks see a single SLO
  per region instead of per box.
- **Per-PoP Nginx cache** sized for ~50G with stale-while-revalidate so a
  flaky origin doesn't melt the user experience.
- **Ansible rolling deploys** with `serial: 1` and a drain check between
  PoPs — one bad config can only burn one region.
- **JSON access logs** so we can feed both Prometheus (counters) and a
  Kentik-shaped flow collector without re-instrumenting the proxy.

## Failure modes we explicitly handle

| Failure                      | Behaviour                                        |
|------------------------------|--------------------------------------------------|
| Origin 5xx                   | Edge serves stale via `proxy_cache_use_stale`    |
| Single PoP unhealthy         | Router skips it, picks next-best PoP for region  |
| Bad nginx config             | `nginx -t` validates before reload (Ansible)     |
| Cache poisoning via cookies  | Regression test in `tests/`                      |
