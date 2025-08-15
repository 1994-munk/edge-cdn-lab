# Netflow / Sflow notes

In production we'd run `softflowd` or `nfdump` on each edge VM and ship
flows to a collector (Kentik, ntopng, or a self-hosted nfdump). In this
lab we approximate the same shape by parsing nginx JSON access logs and
emitting per-flow counters via `scripts/flow_export.py`.

The exported metrics intentionally match Kentik field names so dashboards
written against Kentik can be re-used without changes:
  - in_bytes, out_bytes, src_ip, dst_ip, l4_dst_port, application
