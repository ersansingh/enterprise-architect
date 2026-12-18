# Domain Skill Map: What to Load at Each Step

All the sibling skills live next to this one in `.agents/skills/`. Paths below are relative to this skill folder. Load only what the step needs (progressive disclosure). If a sibling skill is unavailable, use the "minimum if unavailable" column.

| Step | Skill | Read first | Scripts | Minimum if unavailable | ArchiMate output |
|---|---|---|---|---|---|
| 1 Vision and approach | `../ea-frameworks-ai-architect` | `references/togaf-adm-ai-overlay.md`, `references/ai-project-best-practices.md` | `ea_assess.py` (framework fit, AI tier, Zachman coverage) | Stakeholders, drivers, goals, principles, scope, AI tier 0–3 | Stakeholder, Driver, Assessment, Goal, Outcome, Principle, Requirement, Constraint |
| 2 Business | `../business-architecture-ai-strategist` | `references/capability-modeling.md`, `references/value-streams-processes.md`, `references/ai-business-architecture-practices.md` | `ba_analyze.py` (capability lint, heat actions, AI value positioning, traceability) | L1–L2 capabilities, value stream, processes, roles, objects; AI where value and suitability are high | Capability, ValueStream, BusinessActor/Role/Process/Service/Object |
| 3 Data | `../data-architecture-ai-architect` | `references/data-foundations.md`, `references/governance-quality.md`, `references/ai-data-practices.md` | `data_assess.py` (quality, MDM style, platform, AI data readiness) | Entities, systems of record, classification, owners, quality, AI data readiness | BusinessObject, DataObject (+ classification, personal_data, owner), Access |
| 4 Application | `../application-portfolio-ai-architect` | `references/architecture-styles-apis-integration.md`, `references/portfolio-rationalisation.md`, `references/ai-application-practices.md` | `apm_analyze.py` (TIME, 7R, vendor scorecard, debt) | Components, services, APIs, integration, style, build/buy, dispositions | ApplicationComponent/Service/Interface/Function, Flow, Serving |
| 5 Technology | `../technology-infrastructure-ai-architect` | `references/concepts-and-trm.md`, `references/hybrid-multicloud-placement.md`, `references/ai-infrastructure-best-practices.md` | `tech_assess.py` | Placement, platform, stores, network, resilience, observability, AI infrastructure | Node, SystemSoftware, TechnologyService, Artifact, Location, CommunicationNetwork |
| 6 Security | `../security-compliance-ai-architect` | `references/foundations-patterns-threat-modelling.md`, `references/zero-trust.md`, `references/iam-architecture.md`, `references/ai-security-best-practices.md`, `references/compliance-control-mapping.md` | `sec_assess.py`; `templates/threat-model-worksheet.md` | STRIDE (+ OWASP LLM Top 10), IAM, data protection, logging, control mapping | Security specialisations, Requirement «Security Requirement», Constraint «Regulation» |
| 7 AI overlay | `../ea-frameworks-ai-architect` + the AI references above | `references/ai-project-best-practices.md` | — | Simplest pattern, evaluation, guardrails, HITL, gateway, monitoring, kill switch | AI specialisations (see modelling guide §5) |
| 8 Transition | `../enterprise-transformation-ai-architect` | `references/transformation-foundations.md`, `references/modernisation.md`, `references/change-management.md`, `references/ai-transformation-practices.md` | `transform_plan.py` (R per app, plateau sequencing, ADKAR, M&A) | Gaps, work packages, plateaus, roadmap, change impact | Plateau, Gap, WorkPackage, Deliverable, ImplementationEvent |
| 9 Governance | `../ea-governance-ai-operating-model` | `references/review-workflow.md`, `references/principles-enforcement.md`, `references/ai-governance-integration.md` | `gov_assess.py` (review tier triage, RACI check) | ADRs, review tier, principle compliance, contract clauses, KPIs | Principle, Requirement; decisions documented outside the model (ADRs) |

## Related AI skills (other repository)

If available in the environment, the AI solution-architecture skills deepen Step 7: `ai-system-design-architect` (AI system design), `ai-ml-observability-architect` (monitoring), `ai-strategy-transformation-governance` (AI operating model and governance), `ai-engineering-implementation-planner` (delivery plan), and `ai-implementation-reviewer` (implementation review).

## Consolidation rules

- One model: each domain adds elements to the same `model.json`. Use id prefixes per type to avoid clashes: `drv_`, `goal_`, `req_`, `cap_`, `vs_`, `ba_`, `br_`, `bp_`, `bs_`, `bo_`, `ac_`, `as_`, `ai_`, `af_`, `do_`, `nd_`, `ss_`, `ts_`, `art_`, `pl_`, `wp_`, `gap_`.
- Conflicts between domains (e.g. a technology choice vs a security constraint) become ADRs.
- Keep domain detail in the domain artefacts (heat maps, threat models, scorecards). The ArchiMate model holds the structure and traceability.
