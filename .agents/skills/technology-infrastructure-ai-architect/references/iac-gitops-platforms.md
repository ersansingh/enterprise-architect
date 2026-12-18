# IaC, GitOps and Container Platforms at Enterprise Scale

## Contents
1. One pull request, two delivery paths
2. Enterprise guardrails
3. Layered repositories
4. Brownfield: getting existing estate into code
5. Kubernetes vs OpenShift vs Rancher
6. Platform selection rules (what the script applies)
7. Tenancy model
8. Platform engineering and self-service

---

## 1. One pull request, two delivery paths

1. **Pull request**: an engineer proposes a change in Git.
2. **Automated checks**: plan, tests, security scan, policy as code.
3. **Review and merge**: peer review plus architecture rules approve.
4a. **Infrastructure pipeline**: Terraform / OpenTofu plan → apply to cloud and data centre.
4b. **GitOps agent**: Argo CD / Flux pull manifests into clusters.
5. **Drift detection**: live state compared with Git; alert or auto-revert to the approved version.

## 2. Enterprise guardrails

- **Versioned module registry**: teams consume approved, tested building blocks (network, cluster, database, GPU node pool) instead of writing raw resources.
- **Policy as code** (OPA/Conftest, Sentinel, Checkov, Kyverno/Gatekeeper at admission) blocks non-compliant changes **before merge**, e.g. public buckets, unencrypted volumes, unapproved regions, missing tags, unapproved instance or GPU types.
- **Separate state and credentials per environment**; **no personal admin keys**; CI reaches clouds via OIDC federation with plan (read) and apply (write) roles separated.
- **Git is the audit trail**: author, reviewer and reason for every change.
- **Pull-based GitOps** keeps cluster credentials inside the cluster; CI never holds cluster-admin.
- **Production consoles read-only**; break-glass access is time-bound, alarmed and reviewed.
- **Drift detection** scheduled (e.g. nightly `plan` in a read-only role) with alerts; clusters self-heal via GitOps.

## 3. Layered repositories

Consumed top-down, owned by different teams:

| Layer | Contains | Owner | Change cadence |
|---|---|---|---|
| Module registry | Reusable, versioned IaC modules and Helm/Kustomize bases | Platform team | Releases with semver |
| Landing zone | Org hierarchy, guardrail policies, shared network, identity, logging | Cloud foundation team | Slow, high review |
| Environments | Per-environment composition (dev/test/prod/DR), cluster definitions, GPU pools | Platform team | Moderate |
| Workloads | App manifests, app infra (queues, DBs), model endpoints | Product teams | Fast, self-service within policy |

## 4. Brownfield: getting existing estate into code

ClickOps in production (IaC only used for new projects) is the common failure. Fix:
1. Make production consoles read-only for humans.
2. **Import** existing resources into code (Terraform `import` blocks, Azure export tools, `terraformer`-style generators), then refactor into modules.
3. Track "% of infrastructure changes via code" monthly; the Kestrel case went 15% → 92%.
4. Treat any manual change as an incident: detect via drift, then codify or revert.

## 5. Kubernetes vs OpenShift vs Rancher

| Criterion | Kubernetes (EKS · AKS · GKE) | Red Hat OpenShift | SUSE Rancher |
|---|---|---|---|
| What it is | Open-source orchestrator; the cloud runs the control plane. | Supported Kubernetes with CI/CD, registry and security built in. | Manager for many clusters on any Kubernetes: cloud, on-prem, edge. |
| Main strength | Fastest start in one cloud; vast ecosystem; low entry cost. | Same supported platform on-prem and in every cloud; secure defaults. | One pane for mixed clusters; light K3s and RKE2 for edge. |
| Main trade-off | You assemble security, ingress and observability; differs per cloud. | Subscription cost, opinionated choices, heavier footprint. | You still own the add-ons and the underlying distributions. |
| Choose it when | Cloud-first teams with strong platform engineering skills. | Regulated hybrid estates wanting vendor support and standards. | Many clusters across sites or providers, or large edge fleets. |
| AI notes | Managed GPU node pools, cloud ML integrations. | OpenShift AI, GPU operator support, MicroShift for edge. | K3s/RKE2 with GPU operator; fleet management for edge AI. |

**Rule of thumb: standardise on one platform per tier (cloud, data centre, edge) and one management plane above them all.**

## 6. Platform selection rules (what the script applies)

`scripts/tech_assess.py` `platform` section, per tier context:

- **Edge tier** with many sites (≥ 20) → Rancher with K3s/RKE2, or MicroShift if OpenShift is the data-centre standard (single-vendor support). Few sites → same distribution as the data-centre tier.
- **Data-centre tier**: regulated or vendor support required → OpenShift; strong skills and cost-sensitive → upstream/RKE2 managed by Rancher.
- **Cloud tier**: single cloud with strong platform skills → that cloud's managed Kubernetes; regulated hybrid wanting one platform everywhere → OpenShift on the cloud (ROSA/ARO-style managed offerings) or managed K8s with a common policy layer.
- **Management plane**: mixed distributions or many providers → Rancher (neutral); OpenShift everywhere → its multi-cluster management; one cloud dominant → that cloud's fleet/Arc-style tooling.

## 7. Tenancy model

One shared mega-cluster with no tenancy or quota model fails noisily (noisy neighbours, blast radius, unclear cost). Choose explicitly:

| Model | Use when | Controls |
|---|---|---|
| Namespace per team/app | Trusted internal teams, similar risk | ResourceQuotas, LimitRanges, NetworkPolicies, RBAC, admission policies, cost allocation by namespace |
| Cluster per domain or risk class | Different regulators, strong isolation, PCI/PHI | Separate clusters per domain, shared management plane |
| Virtual clusters | Many teams wanting admin-like freedom | vcluster-style isolation within shared hosts |

GPU nodes: dedicated node pools with taints/tolerations, GPU quotas per namespace, and priority classes so production inference pre-empts experiments, not the reverse.

## 8. Platform engineering and self-service

- Treat the platform as a product: a catalogue of golden paths (new service, new model endpoint, new GPU notebook) that create compliant resources through the module registry.
- Measure environment lead time; target hours, not weeks.
- An internal developer portal is a means, not an end; adopt it only if teams use the golden paths.
