# Technology Architecture & Infrastructure Plan: <Organisation / Programme>

> Version <x.y> · <date> · Author <name/role> · Status <Draft / For review / Approved>
> Inputs labelled **GIVEN** (stated by the user or documents), **DERIVED** (calculated from given inputs) or **ASSUMED** (stated assumption; see §16).

---

## Executive Decision Card

| Item | Decision / value |
|---|---|
| Target estate in one line | e.g. Azure primary, AWS analytics, GCP retired; OpenShift on-prem + AKS; K3s at 160 sites; one control plane |
| Driver and deadline | e.g. DC2 lease ends month 24 |
| Technology maturity now → 12-month target | e.g. 1.8 → 2.8 (lowest dimension first: automation) |
| AI platform readiness (if AI in scope) | e.g. Level 1 → 3 |
| AI risk tiers in scope | e.g. one Tier 2, two Tier 3 |
| First 90 days | 3–5 deliverables |
| Top 3 risks | with mitigation |
| Decisions needed from sponsor | numbered, with date needed |

---

## 1. Business context and outcomes

- Business question (one sentence).
- Outcomes and KPIs (3–5), each with baseline, target and date.
- Stakeholders and their concerns (CIO, CFO, CISO, ops, app owners, site managers, AI product owners).

## 2. Baseline technology estate

- Locations: data centres/colo (lease dates, hardware age), cloud accounts per provider and who owns them, edge sites (count, class, connectivity).
- Platforms in use (count each container platform, virtualisation, mainframe).
- Automation baseline: % changes via code, landing zones, CMDB quality.
- Cost baseline and cost ownership.
- AI baseline (if relevant): where models run today, who calls which provider, GPU usage, spend.

## 3. Technology maturity assessment

| Dimension | Score (1–5) | Evidence | 12-month target |
|---|---|---|---|
| Placement | | | |
| Automation | | | |
| Platforms | | | |
| Edge | | | |
| Governance | | | |
| AI platform | | | |
| **Average / level** | | | |

Priority: lowest dimension first. (From `scripts/tech_assess.py`.)

## 4. Technology reference model (target)

TRM by layer (business & application services · platform services · infrastructure services · locations · cross-cutting), blocks named as services. For each block: owner, standards, SBB and radar ring, lifecycle status. Include AI platform services where relevant. Add an ArchiMate view or diagram reference.

## 5. Placement principles and multi-cloud strategy

- Placement principles (numbered, testable).
- Chosen multi-cloud strategy (primary + secondary / best fit / portable) with what it costs and what is excluded.
- Common control plane: identity, policy, observability, GitOps, FinOps, model gateway; named SBB and owner for each.

## 6. Workload placement decisions

| Workload | Type | Placement | Reasons (edge tests, residency, utilization, latency) | GIVEN/ASSUMED inputs |
|---|---|---|---|---|

## 7. Consolidation and migration plan (if an estate moves)

- Discovery approach and dependency map status.
- 7R summary (counts per R, savings from retirements).
- Per-app 7R register (appendix or linked file).
- Move groups and waves: wave 0 retirements, wave 1 pilot, later waves; dependency warnings and how they are resolved.
- Migration factory, runbook standard, cut-over calendar, rollback policy.
- Exit: decommission, contract termination, data destruction.

## 8. Platform architecture

- Container platform per tier (cloud / data centre / edge) and management plane, with reasons and trade-offs.
- Tenancy model, quotas, GPU node pools.
- Platform engineering: golden paths, environment lead time target.

## 9. IaC and GitOps

- Repository layers (module registry, landing zone, environments, workloads) and owners.
- Pipeline: checks, policy as code rules (list), approvals.
- State and credentials per environment; OIDC; no personal admin keys.
- Drift detection and response; brownfield import plan; consoles read-only date.

## 10. Edge architecture (if sites exist)

- Site classes and blueprints; edge tests per workload.
- Fleet GitOps rings, zero-touch provisioning, store-and-forward sizing, offline target.
- Edge security and observability.

## 11. AI platform architecture (if AI is in scope)

- Use cases with pattern, risk tier and required infrastructure controls.
- AI workload placement and residency map (prompts, context, outputs, logs, training data).
- Model access pattern per use case, pinned versions and exit path.
- GPU/accelerator plan: type, quantity, region quota, sharing, utilization target, commitments policy.
- Model serving, LLM gateway, vector search, registries, evaluation service.
- MLOps as code: what is versioned, promotion flow, eval gates, AI policy-as-code rules, model signing.
- AI observability, security (agents, sandbox, egress), fallback ladder and kill switch.
- Unit economics and self-host vs API break-even (from `ai_capacity`), with prices marked "verify".

## 12. Resilience, security and observability (estate-wide)

- Availability tiers, RTO/RPO per tier, DR pattern, single points of failure.
- Security baselines per location; zero-trust admin access.
- Observability stack and SLO → alert → runbook coverage.

## 13. Technology radar

- Radar (embed `radar.svg`) and blip table: blip, quadrant, ring, score, rationale, date moved.
- Ring rules and enforcement (golden paths, policy deny rules, dispensation process).
- Owner and cadence.

## 14. Roadmap (24 months, default)

| Plateau | Months | Work packages | Value delivered | Maturity reached | AI scope unlocked | Exit criteria |
|---|---|---|---|---|---|---|
| Decide | 1–6 | | | | | |
| Foundations | 7–12 | | | | | |
| Platforms | 13–18 | | | | | |
| Exit & optimise | 19–24 | | | | | |

Dependencies, critical path and the first-90-day plan.

## 15. Governance, KPIs and risks

- Design authority, review gates, Architecture Contract clauses (including AI infrastructure clauses), dispensation process.
- KPIs with baseline and targets (code %, drift incidents, cost per workload, environment lead time, + AI KPIs).
- Risk register (risk, likelihood, impact, mitigation, owner).
- Pitfall check: confirm each listed anti-pattern is avoided.

## 16. Assumptions register

| # | Assumption | Label | Effect on recommendation if wrong | Owner to confirm |
|---|---|---|---|---|

## 17. Architecture decisions (ADR log)

| ADR | Decision | Options considered | Reason | Consequences |
|---|---|---|---|---|

## Appendices

- A. Script input (`tech-assessment.json`) and output report.
- B. 7R register per application.
- C. Wave plan detail.
- D. Hand-offs: what `enterprise-multicloud-infra-architect`, `ai-system-design-architect`, `ai-engineering-implementation-planner` and delivery teams need from this document.
