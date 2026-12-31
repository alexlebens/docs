---
title: GitLab Agent
description: >-
    GitLab Agent for Kubernetes (`agentk`) connects cl02tl to GitLab KAS for keyless CI/CD cluster access.
icon: simple/gitlab
---

<h1 align="center">GitLab Agent</h1>

<figure markdown="span">
  ![GitLab](/images/logos/gitlab.webp){ width="300" loading=lazy .no-image-shadow }
  <figcaption>Keyless Kubernetes integration between cl02tl and GitLab KAS.</figcaption>
</figure>

</br>

## Notes

`gitlab-agent` (`agentk`) establishes an outbound WebSocket connection from `cl02tl` to the GitLab Kubernetes Agent Server (`wss://kas.alexlebens.dev`), allowing CI pipelines in `homelab/infrastructure` to run `kubectl` without static kubeconfig secrets.

### Key Features

- **Outbound KAS Tunnel:** Connects to `wss://kas.alexlebens.dev` using a token synced from OpenBao (`/cl02tl/gitlab-agent/token`, property `token`) via `ExternalSecret/gitlab-agent-token`.
- **Dry-Run RBAC:** Built-in chart RBAC (`rbac.create`) and operational container scanning are disabled. `ClusterRoleBinding/ci-dryrun` binds `ServiceAccount/gitlab-agent` directly to `cluster-admin` so `homelab/infrastructure` CI pipelines can run server-side `kubectl` dry-runs across all chart resource kinds.
- **Dry-Run Enforcement:** `ValidatingAdmissionPolicy/ci-dryrun-only` blocks `CREATE`, `UPDATE`, `DELETE`, and `CONNECT` requests from `system:serviceaccount:gitlab-agent:gitlab-agent` unless `request.dryRun` is `true` (exempting only `agent-*` leader-election `leases` in `gitlab-agent`), preventing real mutations and `pods/exec`, `pods/attach`, `pods/portforward`, or `services/proxy`.
- **Security & Hardening:** Runs as non-root UID/GID `65532` with `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp profile, and all capabilities dropped.
- **Hub-Spoke GitOps:** Automatically picked up by `application-set-cl02tl` into the `gitlab-agent` namespace once manifests are rendered. `serviceMonitor.enabled` is currently `false` until cross-cluster observability is rolled out.

## Deployed Resources

| Component              | Details                   |
| ---------------------- | ------------------------- |
| **Compute (Requests)** | `10m` CPU / `32Mi` Memory |

## Schedules & Backups

_No automated backup schedules configured for this application._

_View all homelab schedules on the [Daily Schedules](../../Infrastructure/Schedule/daily.md) and [Weekly Schedules](../../Infrastructure/Schedule/weekly.md) pages._

## Sources

- **Version:** `v19.6.0`
- **Chart Source:** [Link](https://gitlab.alexlebens.dev/homelab/infrastructure/-/tree/main/clusters/cl02tl/helm/gitlab-agent)
- **App Sources:**
    - [gitlab.com/gitlab-org/charts/gitlab-agent](https://gitlab.com/gitlab-org/charts/gitlab-agent)
    - [gitlab.com/gitlab-org/cluster-integration/gitlab-agent](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent)
    - [gitlab.alexlebens.dev/homelab/helm-charts/-/tree/main/charts/common-helpers](https://gitlab.alexlebens.dev/homelab/helm-charts/-/tree/main/charts/common-helpers)
