# edge-cdn-lab

A small but realistic multi-PoP CDN edge lab built around Nginx caching,
Ansible-managed configuration, simulated Anycast routing via Docker, and
Grafana/Prometheus observability with Netflow-style traffic exports.

The goal is to mimic the shape of a real CDN edge so it can be used to
practice operational workflows: cache tuning, config rollouts, incident
response, and capacity analysis.

## Layout

```
ansible/      Configuration management for edge nodes
nginx/        Edge cache config (per-PoP overrides)
origin/       Tiny static origin used as the upstream
monitoring/   Prometheus, Grafana dashboards, exporters
scripts/      Load generators, cache-warmers, ops helpers
tests/        Smoke and regression tests
docs/         Architecture, runbooks, post-mortems
```

## Quick start

```
docker compose up -d
ansible-playbook -i ansible/inventory/lab.yml ansible/site.yml
./scripts/loadgen.sh
open http://localhost:3000   # Grafana
```

See `docs/architecture.md` and `docs/runbooks/` for the operational story.
