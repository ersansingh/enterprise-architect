# Concepts and the Technology Reference Model

## Contents
1. Where technology architecture sits
2. Core terms: where workloads run
3. Core terms: how the estate is run
4. The technology reference model (TRM)
5. Modelling it: TOGAF Phase D and ArchiMate
6. Baseline, target and gap for technology

---

## 1. Where technology architecture sits

Technology architecture is the foundation layer under business, application and data architecture. It turns business capabilities into **placement** (where workloads run), **platform** (what they run on) and **automation** (how the estate is changed and run) decisions. It is produced in TOGAF ADM **Phase D**, and its migration planning continues in Phases E and F.

Why it matters, in the terms executives recognise:

| Symptom | What is going wrong underneath |
|---|---|
| Runaway cloud spend | Bills grow faster than value because placement and sizing are unmanaged. |
| Fragile operations | Unknown dependencies turn a simple migration into a major outage. |
| Lock-in and sprawl | Three clouds and five platforms mean triple skills, tools and risk. |
| Slow delivery | Weeks to get an environment erode the business case for new products. |

## 2. Core terms: where workloads run

Four location types: **edge site** (store, plant, vehicle) → **regional hub** (colocation or telco near-edge) → **private data centre** (owned, VMware, mainframe) → **public cloud** (AWS, Azure, GCP).

| Term | Precise meaning | Analogy |
|---|---|---|
| **Edge computing** | Compute placed close to where data is created, for speed, autonomy or data residency. | A local pharmacy serving urgent needs. |
| **Consolidation** | Fewer, better facilities by retiring apps and moving the rest to colocation or cloud. | Merging three old warehouses into one hub. |
| **Hybrid cloud** | Private and public infrastructure run with **one operating model**. Having both is not hybrid; running them as one estate is. | Owning a home and renting flats, one key ring. |
| **Multi-cloud** | Two or more public providers used **deliberately**, by design, not by accident. | Flying two airlines for resilience and price. |

## 3. Core terms: how the estate is run

| Term | Precise meaning | Analogy |
|---|---|---|
| **Infrastructure as Code (IaC)** | Servers, networks and policies defined in versioned code (Terraform/OpenTofu, Bicep, CloudFormation, Pulumi). | A blueprint a builder follows exactly. |
| **GitOps** | Git holds the desired state; an agent (Argo CD, Flux) continuously makes the live system match it and reverts drift. | A thermostat: set the target, it corrects. |
| **Container orchestration** | Places, scales and heals containers across many machines (Kubernetes and its distributions). | Air-traffic control for workloads. |
| **Technology radar** | A reviewed view of what to Adopt, Trial, Assess or Hold. | A menu: specials, regulars, withdrawn dishes. |

How a change flows (desired state → actual state):
1. **Git repository**: desired state as IaC files and app manifests.
2. **Pipeline checks**: tests, security scan, policy as code.
3. **GitOps agent** (Argo CD / Flux): pulls approved changes and applies them.
4. **Orchestrated cluster**: Kubernetes schedules, heals and scales containers. On drift, the agent reverts the cluster to what Git says.

## 4. The technology reference model (TRM)

After the TOGAF TRM and the ArchiMate technology layer. Each layer consumes services from the layer below.

| Layer | Example services |
|---|---|
| Business and application services | Customer apps, ERP / SaaS, APIs and events |
| Platform services | Container platform (Kubernetes), serverless, integration, data platforms; **AI: model serving, LLM gateway, vector search, feature store, model registry, evaluation service** |
| Infrastructure services | Compute (incl. **GPU/accelerator pool**), storage, network and SD-WAN, identity |
| Locations | Private DC / colocation, cloud regions, edge sites |
| Cross-cutting (every layer, every location) | Security, observability, IaC / GitOps, FinOps; **AI: guardrails, AI observability, model supply-chain security** |

Rules for a useful TRM:
- **Name blocks as services, not products**: "container platform", not "OpenShift". Products are SBBs mapped onto the service.
- **Cross-cutting services apply to every layer and every location.** If the edge has no observability, the TRM has a gap, not an exception.
- **Give every block an owner, standards and a lifecycle status** (e.g. Invest / Maintain / Tolerate / Eliminate, or the radar ring of its SBB).
- **Model it in ArchiMate and store it in the EA repository**, so impact analysis ("what runs on the platform we're retiring?") is a query, not a project.

TRM block card (one per service):

| Field | Example |
|---|---|
| Service (ABB) | Container platform – data centre tier |
| Purpose | Run containerised workloads on-prem with secure defaults |
| SBB(s) and radar ring | Red Hat OpenShift 4.x (Adopt) |
| Owner | Platform engineering lead |
| Standards | CIS benchmark, namespace-per-team, quotas mandatory, GitOps-only changes |
| Consumers | 140 apps (from CMDB) |
| Lifecycle | Invest until month 24, review at radar refresh |
| SLO | 99.9% control plane availability |

## 5. Modelling it: TOGAF Phase D and ArchiMate

**Phase D outputs**: baseline and target technology architecture, gap analysis, candidate roadmap components, Technology Standards (from the radar), technology portfolio catalogue, platform decomposition, environments and locations, network and communications views, and impacts on the Architecture Requirements Specification.

**ArchiMate technology layer elements to use**:

| Concept | ArchiMate element | Notes |
|---|---|---|
| Platform service (e.g. container platform, model serving) | Technology Service | Name as a service. |
| Kubernetes cluster, GPU pool | Node (with nested Device / System Software) | One node per cluster or pool. |
| OpenShift, K3s, vLLM | System Software | The SBB, realising the service. |
| GPU server, edge box | Device | |
| Location (DC, region, site) | Location | Aggregates nodes. |
| WAN, SD-WAN, interconnect | Communication Network / Path | |
| Container image, model weights, IaC module | Artifact | Model weights are artifacts too; version them. |
| Landing zone, edge site template | Grouping or Node | |

Key relationships: Node **realises** Technology Service; Technology Service **serves** Application Component; Artifact **realises** Application Component (deployment); Location **aggregates** Node.

## 6. Baseline, target and gap for technology

| Column | Baseline | Target | Gap → work package |
|---|---|---|---|
| Example row | 3 clouds chosen by teams, no shared controls | Azure primary, AWS analytics, GCP retired; one control plane | Placement principles; landing zones; migrate GCP workloads (wave 4); identity federation |

Only model the gaps that matter to the outcomes. Every gap becomes a work package with an owner, a wave or plateau, and a KPI.
