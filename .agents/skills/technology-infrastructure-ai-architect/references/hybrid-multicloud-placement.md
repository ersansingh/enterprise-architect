# Hybrid, Multi-Cloud and Workload Placement

## Contents
1. Three multi-cloud strategies
2. The common control plane
3. Hybrid extensions per provider
4. Placement principles
5. Placement decision rules (what the script applies)
6. Cross-cloud equivalence (short)
7. Fixing accidental multi-cloud

---

## 1. Three multi-cloud strategies

| Strategy | What it means | Choose when | Cost of the choice |
|---|---|---|---|
| **1 · Primary + secondary** | One strategic cloud; a second for DR, regulation or exit leverage. | Most enterprises. Regulators want a credible exit; negotiating leverage matters. | Second cloud must be kept warm and tested or it is a fiction. |
| **2 · Best fit per workload** | Analytics on one cloud, ERP on another. | Clear best-of-breed needs (e.g. data/AI services on one provider, Microsoft estate on another). | More skills, tools and egress; integration paths cost money. |
| **3 · Portable by design** | Kubernetes and open tooling everywhere; workloads can move. | Critical systems where provider failure or exit must be survivable quickly. | Costliest: you give up managed-service productivity and own more of the stack. |

Pick one as the default and allow the others only by exception at design review. "All three, depending on the team" is accidental multi-cloud.

## 2. The common control plane

**Rule: one identity, one policy engine and one observability stack everywhere**, plus one GitOps mechanism and one FinOps view. This mattered more than which cloud was chosen in every successful consolidation (see the Kestrel lesson).

| Control-plane service | What "one" means | Typical SBBs (verify fit) |
|---|---|---|
| Identity | One workforce IdP federated into every cloud and cluster; workload identity without long-lived keys. | Entra ID, Okta; IAM Identity Center; workload identity federation |
| Policy | One policy language and library, enforced in pipelines and at admission. | OPA/Gatekeeper, Kyverno, Sentinel, cloud-native policy services |
| Observability | One telemetry standard and one place to see estate health. | OpenTelemetry collectors → central backend (Grafana stack, Datadog, Splunk, etc.) |
| GitOps | One way changes reach clusters and sites. | Argo CD, Flux |
| FinOps | One tagging standard, one cost view, one owner per cost. | FOCUS-format billing exports, cloud cost tools, Kubecost/OpenCost |
| **AI: model gateway** | One entry point for model calls: auth, quotas, routing, redaction, logging, cost attribution. | Cloud API gateways with AI policies, open-source/commercial LLM gateways |

## 3. Hybrid extensions per provider

Each provider extends its control plane to your data centre and edge. Useful, but each pulls you toward its cloud.

| Provider | Hybrid / edge offer | Notes |
|---|---|---|
| AWS | Outposts, EKS Anywhere | AWS hardware or software on-prem; strongest when AWS is primary. |
| Azure | Azure Arc, Azure Local | Arc projects on-prem and other-cloud resources into Azure management and policy. |
| Google Cloud | GKE Enterprise, Google Distributed Cloud (GDC) | Fleet management of GKE clusters anywhere; GDC air-gapped options. |
| Neutral | OpenShift, Rancher, VMware | Same platform across private DC/colo and every cloud; edge with K3s, MicroShift, SUSE Edge. |

Decide whether the management plane is **cloud-anchored** (Arc, GKE Enterprise) or **neutral** (Rancher, OpenShift ACM). Cloud-anchored fits primary + secondary; neutral fits portable by design.

## 4. Placement principles

Placement principles are short, testable rules applied at design review. Starter set (adapt):

| # | Principle | Rationale |
|---|---|---|
| P1 | New workloads default to the primary cloud's managed PaaS. | Speed and lower operations burden. |
| P2 | A second provider needs a written reason: DR, regulation, a unique capability, or exit leverage. | Prevents accidental multi-cloud. |
| P3 | Data classified Restricted stays in the approved jurisdictions, including for AI inference and training. | Residency and lawful basis. |
| P4 | Compute goes to the data when data is large; data does not cross clouds without a cost and residency check. | Egress cost and latency. |
| P5 | Edge only when an edge test is met (§5). | Edge is expensive to run per site. |
| P6 | Steady, high-utilization or sovereign workloads may stay in private DC/colo; elastic and spiky ones go to cloud. | Unit economics. |
| P7 | Every location is under the common control plane before production traffic. | One operating model. |
| P8 | AI: model calls go through the enterprise gateway; no direct provider keys in apps. | Control, cost, exit. |

## 5. Placement decision rules (what the script applies)

`scripts/tech_assess.py` `placement` section evaluates these in order. Explain and override with reasons where context demands.

**Edge tests** (any one true → edge or regional hub):
1. A cloud round trip is too slow for the process (`latency_ms_required` < `cloud_rtt_ms`, assumed 60 ms if not given).
2. Sending raw data costs too much bandwidth (raw GB/day > 50% of uplink capacity; uplink GB/day ≈ Mbps × 10.8).
3. Data must stay on site (residency, privacy, e.g. video).
4. Operations must continue when the link fails (`must_run_offline`).

If the latency need is met by a nearby hub (≤ ~20 ms) and many sites share the workload, prefer a **regional hub** over per-site compute.

**Otherwise**:
- AI training / fine-tuning → central cloud region with GPU capacity, or private DC GPU pool if data is sovereign and utilization is steady and high. Never edge (federated learning is the exception).
- Mainframe-coupled or steady high-utilization + sovereign/regulated → private DC / colocation.
- Spiky, elastic, or needing managed services → public cloud (primary unless a principle says otherwise).
- Data residency in a specific country → region in that country or private DC there; flag if the provider lacks the needed service (e.g. a model) in-region.

## 6. Cross-cloud equivalence (short)

| Capability | AWS | Azure | GCP | Neutral / on-prem |
|---|---|---|---|---|
| Org hierarchy / landing zone | Organizations, Control Tower | Management groups, Azure Landing Zones | Organization, folders | — |
| Managed Kubernetes | EKS | AKS | GKE | OpenShift, Rancher RKE2 |
| Hybrid control | Outposts, EKS Anywhere | Arc, Azure Local | GKE Enterprise, GDC | OpenShift, Rancher |
| Private circuit | Direct Connect | ExpressRoute | Interconnect | MPLS / colo cross-connect |
| Private PaaS access | PrivateLink | Private Endpoint | Private Service Connect | — |
| Managed model access | Bedrock | Azure OpenAI / AI Foundry | Vertex AI | Self-hosted serving |
| ML platform | SageMaker | Azure ML | Vertex AI | Kubeflow, MLflow |
| GPU VMs / K8s GPU pools | EC2 GPU, EKS node groups | N-series, AKS GPU pools | GPU VMs, GKE GPU pools | GPU servers + GPU operator |

For full landing-zone and network design (12 infra domains, IP plan, connectivity matrix, Draw.io), hand off to `enterprise-multicloud-infra-architect`.

## 7. Fixing accidental multi-cloud

Symptom: each team picked its own provider; no shared controls; spend rising with no owner.

What to put in place first (in order):
1. **Visibility**: one cost view and tagging standard across all clouds; name a cost owner per account/subscription/project.
2. **Control plane**: federate identity, apply baseline guardrail policies, centralise logs. This reduces risk immediately without moving anything.
3. **Placement principles** published and enforced at design review; new providers approved only there.
4. **Rationalise**: decide the strategy (usually primary + secondary), then move or retire workloads on the non-strategic cloud through the 7R process.
