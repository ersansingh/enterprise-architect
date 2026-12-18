# [System / Project]: Enterprise Architecture Document

| Field | Value |
|---|---|
| Sponsor / business owner | |
| Architect(s) | |
| Version / date / status | Draft · For review · Approved |
| Depth | Lite / Standard / Full |
| Review route | Tier 1 ARB / Tier 2 domain forum / Tier 3 fast lane |
| ArchiMate model | `model.xml` (Open Exchange) · `model.json` (source) |

---

## 1. Architecture Summary Card

| Item | Summary |
|---|---|
| Problem and goal | |
| Scope (in / out) | |
| Target architecture in one sentence | |
| Key decisions (ADR ids) | |
| AI use and risk tier / autonomy | |
| Top risks | |
| Plateaus and dates | |
| Cost / benefit headline | (illustrative unless measured) |
| Decisions needed | |

## 2. Context, Stakeholders and Motivation

Stakeholders and concerns · drivers and assessments · goals and outcomes (KPIs) · principles · requirements and constraints (regulation).

*View: Motivation (from `architecture-views.md`).*

## 3. Approach

Frameworks and ADM phases in scope, tailoring, depth, assumptions about the existing estate and standards.

## 4. Business Architecture

Capabilities (with heat), value stream, processes, actors and roles (including HITL), business objects, services. Where AI is and isn't used, and why.

*Views: Strategy and capability · Business process cooperation.*

## 5. Data Architecture

Conceptual model, systems of record, classification and personal data, owners, quality targets, master data, analytics and AI data flow, AI data readiness verdicts.

*View: Information structure.*

## 6. Application Architecture

Components and services, APIs and interfaces, integration patterns, architecture style, build/buy/reuse and vendors, dispositions of existing applications.

*Views: Application cooperation · Layered.*

## 7. Technology Architecture

Placement and hosting, runtime platforms, data stores, network, environments, resilience (RTO/RPO), scalability, observability, FinOps, AI infrastructure.

*View: Technology and deployment.*

## 8. Security and Compliance

Threat model summary (STRIDE + OWASP LLM Top 10 if AI), Zero Trust and IAM, data protection, secrets, logging and monitoring, DevSecOps, control mapping (regulation → control → element).

*View: Security and compliance.*

## 9. AI System Design (if applicable)

| Item | Decision |
|---|---|
| Use case, risk tier, autonomy level | |
| Approach (and simpler options rejected) | |
| Models / providers, gateway | |
| Data and readiness | |
| Evaluation: metrics, golden set, thresholds, release gate | |
| Guardrails | |
| Human oversight design | |
| Monitoring (quality, drift, cost, latency) | |
| Fallback / kill switch | |
| Register entry, documentation | |

*View: AI system (plus custom stakeholder views).*

## 10. Quality Attributes (NFRs)

| Attribute | Target | Tactic | Verified by |
|---|---|---|---|

## 11. Gaps, Transition and Roadmap

Gaps · work packages · plateaus with exit criteria · migration approach · Now/Next/Later · change impact and adoption plan · AI autonomy path.

*View: Implementation and migration.*

## 12. Governance and Decisions

Principle compliance table · review route and conditions · dispensations · architecture contract clauses (incl. AI) · KPIs and 90-day check.

### Architecture Decision Records

| ADR | Decision | Options considered | Rationale | Consequences | Status |
|---|---|---|---|---|---|

## 13. Risks, Assumptions, Open Questions

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|

| Input | Value | GIVEN / DERIVED / ASSUMED | Source | Confidence |
|---|---|---|---|---|

Open questions and next steps:

## Appendix A: Model Validation

Builder result (errors, warnings, completeness gaps) and how each remaining item was resolved or accepted.

## Appendix B: Element Catalogue

From `architecture-views.md`.
