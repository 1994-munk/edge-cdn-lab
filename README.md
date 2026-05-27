<!-- HEADER -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,100:6366f1&height=200&section=header&text=edge-cdn-lab&fontSize=58&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=A%20miniature%20multi-PoP%20CDN%20for%20learning%20edge%20performance&descAlignY=60&descSize=16" alt="header"/>
</p>

<p align="center">
  <a href="https://github.com/1994-munk/edge-cdn-lab"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=20&duration=2800&pause=900&color=0EA5E9&center=true&vCenter=true&width=720&lines=Anycast-style+routing+across+simulated+PoPs;Nginx+tiered+caching+%2B+stale-while-revalidate;Ansible-provisioned+edges+%E2%80%A2+Prometheus+%2B+Grafana;Cache-hit+ratio%2C+TTFB+and+origin-offload+SLOs" alt="typing"/></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white"/>
  <img src="https://img.shields.io/badge/Ansible-EE0000?style=for-the-badge&logo=ansible&logoColor=white"/>
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white"/>
  <img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white"/>
  <img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
</p>

<p align="center">
  <img src="https://img.shields.io/github/last-commit/1994-munk/edge-cdn-lab?style=flat-square&color=0ea5e9"/>
  <img src="https://img.shields.io/github/languages/top/1994-munk/edge-cdn-lab?style=flat-square&color=6366f1"/>
  <img src="https://img.shields.io/github/repo-size/1994-munk/edge-cdn-lab?style=flat-square&color=22c55e"/>
  <img src="https://img.shields.io/badge/status-active-success?style=flat-square"/>
  <img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square"/>
</p>

---

## ✦ What this is

A hands-on lab that recreates the moving parts of a small **content delivery network** end-to-end: edge nodes, anycast-style request steering, tiered caching, origin shielding, and observability. Built to mirror the kind of work a Senior Network Engineer does at a CDN — but small enough to run on a single laptop with Docker Compose.

> Think of it as a "CDN in a box" you can break, profile, and tune.

---

## ✦ Architecture

```
            ┌────────────┐      anycast-ish        ┌────────────┐
  client ─► │  geo-LB    │ ──────────────────────► │  edge PoP  │ ──► cache hit ─► client
            └────────────┘   (lowest-latency map)  │  (nginx)   │
                  │                                 └─────┬──────┘
                  │                                       │ miss
                  ▼                                       ▼
            metrics + logs ◄──── Prometheus ◄──── origin shield ──► origin
                                  │
                                  ▼
                               Grafana
```

- **Edges:** Nginx with `proxy_cache`, `stale-while-revalidate`, conditional GETs
- **Steering:** weighted/geo map → nearest PoP (simulated RTT via `tc netem`)
- **Shield:** single mid-tier cache collapsing requests before they hit origin
- **Provisioning:** Ansible roles for repeatable PoP rollout
- **Observability:** Prometheus + Grafana dashboards (cache-hit %, TTFB p50/p95, origin RPS)

---

## ✦ Quick start

```bash
git clone https://github.com/1994-munk/edge-cdn-lab.git
cd edge-cdn-lab
docker compose up -d
./scripts/seed-traffic.sh         # synthetic load across PoPs
open http://localhost:3000        # Grafana (admin/admin)
```

Provision a fresh PoP:

```bash
ansible-playbook -i inventories/lab ansible/site.yml --limit pop-fra
```

---

## ✦ What you can measure

| Signal | Why it matters | Where |
|---|---|---|
| Cache-hit ratio | Direct lever on origin cost & TTFB | Grafana → `CDN / Edge` |
| TTFB p50 / p95 | User-perceived latency | Grafana → `CDN / Latency` |
| Origin RPS | Validates shield + collapsing | Grafana → `Origin` |
| 5xx rate | Health under stress | Grafana → `SLO` |

---

## ✦ Runbooks

- `docs/runbooks/cache-poisoning.md` — invalidation & purge workflow
- `docs/runbooks/pop-failover.md` — pulling a PoP out of rotation
- `docs/runbooks/origin-overload.md` — shield tuning + request collapsing

---

## ✦ Roadmap

- [x] Multi-PoP Nginx with tiered cache
- [x] Prometheus + Grafana dashboards
- [x] Ansible provisioning
- [ ] QUIC / HTTP3 edge listener
- [ ] eBPF-based connection accounting
- [ ] Synthetic RUM beacon

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366f1,100:0ea5e9&height=110&section=footer"/>
</p>
