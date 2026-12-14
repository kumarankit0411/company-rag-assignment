# Kubernetes Cluster Policy

Clusters run on managed Kubernetes in two regions (primary us-east, DR eu-west). Platform team owns control plane; service teams own namespaces.

## Namespaces

Each team receives a **non-production** and **production** namespace. Naming: `team-env` (example `billing-prod`). Network policies default deny cross-namespace ingress except via service mesh gateways.

Resource quotas set CPU/memory ceilings per team; requests above quota need platform review.

## Limits

Default CPU request/limit ratio is **1:2**. Memory limits equal requests for Java services unless profiled. Liveness probes mandatory for production deployments; readiness probes must gate service mesh routing.

Pod security standards: restricted profile in production; baseline allowed in dev only. No privileged containers without CISO exception.
