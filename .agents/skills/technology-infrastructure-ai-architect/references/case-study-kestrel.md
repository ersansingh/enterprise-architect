# Worked Example: Kestrel Logistics (+ AI extension) and Self-Check Answers

Kestrel is the fictional Module 4 case. Sections 1–6 follow the course material. Section 7 is an **illustrative AI extension** written for this skill (not part of the course case) to show the AI overlay in use.

## 1. Context

Freight and warehousing · 12,000 staff · 160 warehouses · 2 data centres · 640 applications.

## 2. Challenge

- Data centre 2 lease ends in **24 months**; its hardware is end-of-life.
- AWS, Azure and GCP were adopted by different teams with **no shared controls**.
- Warehouse servers are **patched by hand**; outages halt order picking.
- Cloud spend is rising fast, **with no cost owner**.

## 3. Approach

- **Placement principles**: Azure primary; AWS for analytics; GCP retired.
- **7R plan**: 640 apps in 9 waves; **115 retired first**.
- **Automation**: Terraform module registry, policy as code, Argo CD GitOps.
- **Platforms**: OpenShift on-prem, AKS in Azure, K3s per warehouse (one platform per tier, one management plane).
- **Governance**: quarterly radar run by the design authority.

## 4. Roadmap (24 months)

| Months | Plateau | Delivered |
|---|---|---|
| 1–6 | Decide | Placement principles, radar v1, 7R for 640 apps |
| 7–12 | Foundations | Landing zones, Terraform modules, waves 1–3 |
| 13–18 | Platforms | OpenShift on-prem + AKS; GitOps to 160 sites |
| 19–24 | Exit | Data centre 2 closed; FinOps; radar drives roadmap |

## 5. Outcomes

- Data centre 2 exited **on time**; run cost **down 28%**.
- Infrastructure changes via code: **15% → 92%**.
- Warehouse releases: **3 weeks → 1 day**; outages **down 60%**.

## 6. Lessons

- **Retire first**: 18% of apps were simply switched off.
- **One control plane mattered more than which cloud.**

## 7. Illustrative AI extension (not in the course case)

Kestrel now wants three AI use cases. How the overlay changes the technology architecture:

| Use case | Pattern | Risk tier (provisional) | Placement and reason | Model access |
|---|---|---|---|---|
| Pallet and label verification by camera at docks | Computer vision, edge inference | Tier 3 (operational quality check; human resolves exceptions) | **Edge**: latency on the conveyor, video bandwidth (cameras far exceed uplink), video stays on site, must work offline. Training in Azure. | Self-hosted small vision model on K3s nodes with an accelerator; models via fleet GitOps in rings, shadow mode first |
| Customer shipment-status assistant | RAG chatbot | Tier 2 (customer-facing GenAI) | **Azure (primary)**, same region as order data; vector search next to the data with customer-level access filters | Managed model service via private endpoint, through the LLM gateway; secondary provider route for failover |
| Demand and labour forecasting per warehouse | Predictive ML, batch | Tier 3 | **Azure** batch on spot capacity with checkpointing; results pushed to sites | In-house models in the model registry |

Technology consequences:
- TRM gains: LLM gateway, model serving (cloud and edge), vector search, model registry, evaluation service, GPU pool (Azure), edge accelerator profile in the large-site blueprint.
- Control plane extended: gateway is the single path to models; OpenTelemetry with GenAI conventions into the central stack; cost tags `ai_use_case`.
- Policy as code: deny public model endpoints; only approved models/regions; edge model artefacts must be signed.
- Radar: LLM gateway – Trial; K3s edge GPU inference – Assess → Trial after pilot at 5 sites; direct provider API keys in apps – Hold.
- Maturity: AI platform dimension scored 1 → target 3 in 12 months (gateway mandatory, standard serving, eval in CI).
- FinOps: the assistant's cost per conversation compared with the contact-centre cost per call; break-even shows managed API is cheaper than self-hosting at forecast volume, so no GPU reservation in year one.
- Roadmap: vision pilot in the Platforms plateau (after GitOps reaches sites); assistant after landing zones and gateway exist.

## 8. Self-check answers

**1. A retailer runs three clouds chosen by different teams. What do you put in place first?**
A common control plane and visibility, before moving anything: one cost view with tags and a named cost owner per account, federated identity, baseline guardrail policies and central logging. Then publish placement principles and require design-review approval for new providers. Only then choose the strategy (usually primary + secondary) and rationalise the non-strategic cloud through 7R. Migrating first just moves the chaos.

**2. An app runs on 2012-era servers and has no active users. Which R, and why?**
**Retire.** No users means no value; switching it off is pure saving, reduces risk from unsupported hardware, and shrinks every later wave. Archive data per retention rules, check for hidden dependencies (batch jobs, interfaces) in the dependency map first, and record the decision.

**3. A bank wants one container platform across two data centres and Azure. What fits?**
**Red Hat OpenShift** on-prem and on Azure (managed OpenShift offering): same supported platform everywhere, secure defaults and vendor support suit a regulated hybrid estate, with one multi-cluster management plane. Trade-off: subscription cost and a heavier footprint. AKS + Azure Arc is the alternative if the bank accepts different distributions on-prem and in cloud under Azure-anchored management.

**4. A factory loses connectivity every week. Which edge patterns keep production running?**
An on-site edge node (small K3s/MicroShift cluster, ideally 3 nodes for HA) running production-critical workloads locally; **store-and-forward** to queue data during outages (buffer sized for the longest outage); local-first apps; **fleet GitOps** so updates apply when the link returns, rolled out in rings; **zero-touch provisioning** for replacements; and a backup link (e.g. 5G) to shorten outages. Only filtered events go upstream.
