# [Organisation]: Application Architecture, Portfolio & AI Landscape Roadmap

| Field | Value |
|---|---|
| Sponsor | |
| Prepared by | |
| Date / version / next review | |
| Evidence status | Owner-agreed, or Provisional (scores not yet agreed, see §11) |

---

## 1. Executive Portfolio Card

| Measure | Today | Target | By |
|---|---|---|---|
| Applications | | | |
| Annual run cost | | | |
| Integration links | | | |
| % on supported versions | | | |
| AI applications / features registered (with owner and tier) | | | |
| Direct (non-gateway) model integrations | | 0 | |

TIME distribution: Invest n · Migrate n · Tolerate n · Eliminate n.
Top retirements and consolidations:
Decisions needed:

## 2. Context and Scope

Capabilities in scope (link to business architecture), drivers, constraints, inventory sources and data quality.

## 3. Application Inventory Summary

| Attribute | Coverage (%) | Notes |
|---|---|---|
| Owner | | |
| Run cost (TCO) | | |
| Support dates | | |
| Capability mapping | | |
| AI attributes (type, provider/model, tier, evaluation, data terms) | | |

Shadow IT and shadow AI found:

## 4. Value / Fit Scoring and TIME

Scoring criteria (value: criticality, users, revenue impact, strategic fit; fit: supportability, security, scalability, cost; AI fit: evaluation health, model supportability, guardrails, cost efficiency, integration hygiene).

```mermaid
quadrantChart
    title TIME model
    x-axis Low technical fit --> High technical fit
    y-axis Low business value --> High business value
    quadrant-1 Invest
    quadrant-2 Migrate
    quadrant-3 Eliminate
    quadrant-4 Tolerate
```

Disposition heatmap by capability:

| Capability | Applications (TIME) | Duplicates? | Disposition |
|---|---|---|---|

## 5. Dispositions (7 Rs)

| Application | TIME | 7 R | Rationale | Owner | Wave | Cost | Saving |
|---|---|---|---|---|---|---|---|

## 6. Target Application Landscape

Reference layers: channels → API management (+ LLM gateway) → integration (ESB/iPaaS + event backbone) → applications by pace layer → SaaS platforms → data.

Phase C artefacts: Application Portfolio Catalog · Application/Function Matrix · Application Communication Diagram (ArchiMate application layer).

### 6.1 Architecture style decisions

| System | Current style | Target style | Domain / team / scaling / release / ops rationale | Migration path |
|---|---|---|---|---|

### 6.2 AI in the landscape

| AI capability | Pattern (sync, event, RAG, agent) | Exposed as | Gateway | Writes to systems of record via | Fallback | Tier |
|---|---|---|---|---|---|---|

## 7. API and Integration Strategy

- API-first lifecycle and standards (naming, errors, paging, versioning, security, catalogue, ownership).
- API-led layers: experience · process · system (+ agent tool APIs and scopes).
- Integration pattern per need (point-to-point / ESB / gateway / events) with rationale.
- Event catalogue and schema registry.

## 8. Sourcing and Vendor Decisions

| Need | Commodity / differentiator | Sourcing | Vendor scorecard result | Sensitivity | Exit terms |
|---|---|---|---|---|---|

AI vendor due diligence (data use, retention, residency, model deprecation, evaluation, regulatory support, pricing, portability):

## 9. Technical Debt

| Application | Debt ratio (rating) | Principal (days / money) | Interest (per change) | Exposure | Plan |
|---|---|---|---|---|---|

AI debt (evaluation, prompts and config, model dependency, data dependency, observability):

## 10. Roadmap and Governance

| Wave | Timing | Retire / consolidate | Modernise | Integration foundations | AI actions | Cost | Saving |
|---|---|---|---|---|---|---|---|

Lifecycle gates G1–G4 with AI checks · quarterly portfolio review · design-review block on duplicates (including duplicate AI) · retirement owners and funding.

| KPI | Baseline | Target | Owner |
|---|---|---|---|
| Run cost per application | | | |
| % on supported versions | | | |
| Integrations per application | | | |
| Apps retired vs planned | | | |
| AI apps registered with owner, tier and current evaluation | | | |
| AI cost per transaction | | | |

Portfolio management maturity: current → target.

## 11. Assumptions, Risks and Hand-offs

| Input | Value | GIVEN / DERIVED / ASSUMED | Source | Confidence |
|---|---|---|---|---|

Risks: · Hand-offs: data architecture · technology/infrastructure · AI system design · engineering implementation planning.
