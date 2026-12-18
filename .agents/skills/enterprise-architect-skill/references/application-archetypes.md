# Application Archetypes, Key Decisions and Quality Attributes

Classify the system first; most real projects combine 2–3 archetypes. Start from the matching pattern (`scripts/archimate_builder.py --pattern <name>`) and merge.

## 1. Archetypes

| Archetype | Pattern | Key architecture decisions | Typical risks | Views to emphasise | Lead domain skills |
|---|---|---|---|---|---|
| Customer-facing digital app (web/mobile) | `digital-app` | Channel architecture, BFF/API gateway, CIAM, system-of-record integration, scalability, CDN/WAF | Peak load, identity fraud, integration latency, accessibility | Layered, application cooperation, security | Application, technology, security |
| Line-of-business / SaaS adoption (ERP, CRM, HCM) | `digital-app` (adapt) | Buy vs build, vendor scorecard, configuration vs customisation, integration (iPaaS), data migration, identity federation | Over-customisation, lock-in, data quality at migration | Application cooperation, information structure, migration | Application (sourcing), data, transformation |
| Integration / API platform | `digital-app` (adapt) | API-led layers (system/process/experience), events vs APIs, gateway, contracts, versioning | Point-to-point sprawl, coupling, governance | Application cooperation, technology | Application, governance |
| Data and analytics platform | `data-platform` | Warehouse vs lake vs lakehouse, medallion, MDM style, catalog, governance roles, mesh readiness | Data swamp, paper governance, cost | Information structure, technology, motivation | Data, technology |
| GenAI assistant / RAG | `genai-rag` | Corpus scope and ownership, permission-aware retrieval, LLM gateway, guardrails, evaluation, HITL, provider and residency | Hallucination, data leakage, prompt injection, stale content, cost | AI system, security, information structure | Data (AI readiness), security (AI), frameworks (AI tier) |
| ML decision support | `ml-decision` | Model type, features and feature store, explainability, validation and fairness, HITL on adverse outcomes, monitoring and drift | Bias, regulatory (high-risk AI), drift, automation bias | AI system, motivation (requirements), business process | Business (decision points), data, governance |
| Agentic workflow | `agentic` | Autonomy level, tools as governed APIs with least privilege, approval before state changes, budgets and step limits, audit trail, kill switch | Unintended actions, privilege escalation, runaway cost | AI system, security, business process | Security, governance (autonomy approvals), transformation (autonomy plateaus) |
| Legacy modernisation | `modernisation` | R per application, strangler facade, data migration and sync, plateaus, decommissioning | Parallel run costs, big-bang failure, knowledge loss | Implementation and migration, application cooperation | Transformation, application |
| Enterprise programme (multi-system) | combine | Capability-based roadmap, plateaus, portfolio dispositions, governance route, change management | Scope creep, change fatigue, value not landing | Motivation, capability, migration | All, led by transformation and governance |
| M&A integration | `modernisation` + overlap | Strategy per capability, Day 1 / Day 100, TSAs, identity federation, AI due diligence | Politics over criteria, duplicate run costs | Application cooperation, migration | Transformation (M&A), application |

## 2. Quality attributes (NFR) checklist

State each as a measurable target, decide the tactic, and record the trade-offs in ADRs.

| Attribute | Example target | Typical tactics |
|---|---|---|
| Availability | 99.9% monthly; RTO 1 h, RPO 15 min | Multi-AZ, health checks, failover, graceful degradation |
| Performance | p95 < 300 ms API; < 3 s page | Caching, async, CDN, right-sized data stores |
| Scalability | 10× peak in 5 min | Stateless services, autoscaling, queues |
| Security | Zero Trust; MFA; encryption at rest and in transit | IdP, gateway, secrets vault, segmentation, SIEM |
| Privacy | Data minimisation; residency in region; DSAR within 30 days | Classification, masking, retention, erasure paths |
| Observability | All requests traced; SLO dashboards | OpenTelemetry, structured logs, alerts |
| Maintainability / evolvability | Deploy daily; independent change of modules | Modularity, APIs, CI/CD, fitness functions |
| Interoperability | Standard APIs (OpenAPI, events) | API-first, contracts, versioning |
| Cost (FinOps) | Cost per transaction ≤ target | Tagging, budgets, right-sizing, reserved capacity |
| Sustainability | Region carbon intensity considered | Efficient compute, scale to zero |
| Accessibility | WCAG 2.2 AA | Design system, testing |
| **AI quality** | Groundedness ≥ 0.9; AUC ≥ 0.8; fairness gap ≤ 5 pp | Golden sets, eval gates, monitoring |
| **AI safety** | 0 critical guardrail bypasses in red-team | Guardrails, injection defences, HITL |
| **AI cost and latency** | ≤ $0.02 per answer; p95 < 4 s | Gateway routing, caching, smaller models |

## 3. AI best-practice checklist (any archetype with AI)

- [ ] AI risk tier (0–3) and autonomy level (L0–L3) stated with rationale
- [ ] Simplest suitable approach chosen (rules → ML → RAG → fine-tune → agent)
- [ ] Data readiness: owner approval, lawful basis, residency, quality, access control for retrieval
- [ ] Evaluation: metrics, golden set, thresholds, release gate, production monitoring
- [ ] Guardrails: input/output filters, PII, prompt-injection defences, output validation
- [ ] Human oversight: who reviews what, capacity, override path; humans decide consequential outcomes
- [ ] LLM gateway with approved models; no direct provider calls; provider terms checked
- [ ] Fallback, kill switch, rollback; cost budgets
- [ ] Logging and tracing; AI register entry; model or system card
- [ ] Regulatory mapping (EU AI Act category, NIST AI RMF, ISO 42001, sector rules)
- [ ] Adoption plan: literacy, change impact, acceptance and override KPIs
- [ ] Benefits measured at 30/90/180 days
