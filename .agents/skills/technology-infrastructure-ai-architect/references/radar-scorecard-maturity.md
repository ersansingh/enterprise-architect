# Technology Radar, Scorecard, Maturity, KPIs and Pitfalls

## Contents
1. The technology radar
2. Blip scorecard
3. Operating the radar
4. Technology maturity model
5. KPIs
6. Pitfalls and fixes

---

## 1. The technology radar

- **Quadrants**: Platforms, Tools, Infrastructure, Techniques.
- **Rings** and the rule each carries:

| Ring | Meaning | Rule |
|---|---|---|
| **Adopt** | Proven here; the default choice. | Use it unless you have a reason; no extra approval. |
| **Trial** | Worth using on real work with a named team. | Allowed for named projects with exit criteria and a review date. |
| **Assess** | Worth exploring to understand. | Time-boxed spikes only; no production use. |
| **Hold** | Do not start new use. | Blocks new use; existing use needs a dispensation and a retirement date. |

Example blips (Module 4): Managed Kubernetes – Adopt · OpenShift (regulated) – Trial · Wasm at the edge – Assess · Terraform/OpenTofu – Adopt · Policy as code – Trial · Argo CD/Flux – Trial · Hand-built VMs – Hold · K3s edge fleets – Trial · FinOps unit costs – Trial · Platform engineering – Assess.

AI blips to consider (score them for the context, do not copy rings): LLM gateway · Model serving runtime (e.g. vLLM/Triton/KServe) · Managed foundation-model APIs · Vector database vs vector search in existing DB · GPU sharing (MIG/time-slicing) · Kubernetes batch queueing for GPUs · Evaluation framework · Prompt/semantic caching · Agent frameworks · Small language models at the edge · Model signing / provenance · Direct provider API keys in apps (usually Hold).

## 2. Blip scorecard

Score each criterion 1–5, multiply by weight, sum.

| Criterion | Key question | Weight |
|---|---|---|
| Business value | Does it advance a priority capability? | 30% |
| Architecture fit | Does it match our principles? | 20% |
| Maturity | Ecosystem, support, references? | 20% |
| Skills and cost | Can we run it affordably? | 15% |
| Risk and exit | Security, lock-in, exit path? | 15% |

Thresholds:
- **≥ 4.0** → Adopt **after a trial** (if not yet trialled here, it goes to Trial first).
- **3.0–3.9** → Trial.
- **< 3.0** → Assess (new technology) or Hold (already in the estate and should not grow).

Scoring guidance for AI blips: weigh **risk and exit** carefully (model deprecation cadence, provider data terms, licence of open-weight models, single-provider lock-in), and **skills and cost** with real unit costs (cost per 1k requests, GPU hours), not list prices.

`scripts/tech_assess.py` `radar` section computes scores and rings and, with `--svg`, draws the radar.

## 3. Operating the radar

- Owned by the **design authority**; refreshed **quarterly**; anyone may propose a blip with a filled scorecard.
- Published with a one-line rationale per blip and the date it moved.
- **Linked to rules**: Adopt is the default in golden paths and module registry; Hold appears as a policy-as-code deny rule where possible (e.g. deny hand-built VM images, deny unapproved model endpoints).
- Feeds the TRM (each SBB carries its ring) and, at higher maturity, **drives the roadmap** (Hold items get retirement work packages).

## 4. Technology maturity model

| Level | Name | Description |
|---|---|---|
| 1 | Initial | Manual builds and tickets; no standard platform. |
| 2 | Repeatable | Scripts, templates and a first landing zone. |
| 3 | Defined | IaC standard, approved platforms, radar published. |
| 4 | Managed | GitOps and policy as code everywhere; cost per workload tracked. |
| 5 | Optimised | Self-service platform, automated fleets; radar drives the roadmap. |

Score the organisation 1–5 on each dimension:

| Dimension | Question |
|---|---|
| Placement | Is there a written, followed cloud placement policy? |
| Automation | What share of infrastructure changes go through code? |
| Platforms | How many container platforms run, and is each justified? |
| Edge | Can one Git commit safely update every site? |
| Governance | Does the radar actually block Hold technologies? |
| **AI platform** (add when AI is in scope) | Is there a governed path from model to production: gateway, serving, GPU pool with quotas, eval gates in CI, cost per inference tracked? |

AI platform levels: 1 ad-hoc notebooks and direct API keys · 2 shared GPU/project accounts, first gateway or approved provider list · 3 standard serving platform, model registry, gateway mandatory, eval in CI · 4 GitOps-promoted models with eval gates, GPU quotas and unit cost tracked, AI observability · 5 self-service model platform, automated retraining/evaluation, capacity planned from demand.

**Average the scores. Aim one level higher in 12 months, lowest dimension first.** An edge score of N/A (no sites) is excluded from the average.

## 5. KPIs

Module 4 core: **% changes via code · drift incidents · cost per workload · environment lead time**.

Add as relevant: apps retired / migrated per wave · DC floor space and power · % workloads under the common control plane · unowned cloud spend % · mean time to restore · edge release lead time and outage minutes · radar compliance (new use of Hold items).

AI KPIs: GPU utilization (allocated vs used) · idle GPU hours · cost per inference / per business transaction vs baseline · model deployment lead time · eval pass rate at release · p95 latency / time to first token · provider fallback success · % model calls via the gateway.

## 6. Pitfalls and fixes

| Anti-pattern: what goes wrong | Fix: best practice |
|---|---|
| Lift-and-shift everything: costs rise and nothing improves. | Decide a 7R path per app; retire and right-size before moving. |
| Accidental multi-cloud: each team picks its own provider. | Publish placement principles; approve new providers at design review. |
| ClickOps in production: IaC used only for new projects. | Make consoles read-only; import existing resources into code. |
| One shared mega-cluster with no tenancy or quota model. | Define tenancy: namespaces, quotas, policies, or a cluster per domain. |
| Edge sites built by hand, one truck roll at a time. | Zero-touch provisioning plus fleet GitOps, rolled out in rings. |
| Radar as a hype list that nobody has to follow. | Link rings to rules: Adopt is the default; Hold blocks new use. |
| AI: GPUs bought or reserved before demand is proven; idle most of the time. | Start on demand/managed APIs; commit capacity only at measured steady utilization; share GPUs. |
| AI: every team calls model providers directly with its own keys. | One LLM gateway; provider keys only in the gateway. |
| AI: model versions float with the provider. | Pin versions; treat provider changes as change events with re-evaluation. |
