# Architecture Review and Approval Workflow

Risk-tiered, predictable and logged: fast lanes for the many, full ARB for the few.

## 1. The five steps

| Step | What happens | Artefact |
|---|---|---|
| 1 Intake and triage | Submit a short request; score cost, data sensitivity and novelty (and AI risk tier) to set Tier 1, 2 or 3 | Request and risk score |
| 2 Self-assess | Team checks the design against principles, patterns and the security checklist (and the AI checklist) | Compliance checklist |
| 3 Review by tier | Tier 1: ARB, high risk, 10 days · Tier 2: domain forum, medium, 5 days · Tier 3: auto-approved by guardrails | Review notes |
| 4 Decide | Approve, approve with conditions, grant a dispensation, or reject | ADR; dispensation register |
| 5 Track and verify | Close conditions; check compliance before go-live and 90 days after | Compliance verification |

Design for flow: route most changes through fast lanes, so ARB time goes to the few decisions that carry real risk. A healthy distribution is roughly 70–80% Tier 3, 15–25% Tier 2, and under 10% Tier 1.

## 2. Triage rubric (used by `scripts/gov_assess.py`)

| Factor | Low (1) | Medium (2–3) | High (4–5) |
|---|---|---|---|
| Cost | < 100k | 100k–1M | ≥ 1M |
| Data sensitivity | Public / internal | Confidential | Personal, special-category, regulated, payment |
| Novelty | Approved pattern, golden path | Variation of a pattern | New technology, vendor or pattern; cross-domain |
| AI risk tier | None or Tier 3 | Tier 2 | Tier 1 (Tier 0 = reject at intake) |

Rules:
- **Tier 1 (ARB)**: any factor high (cost ≥ 1M, sensitivity ≥ 4, novelty ≥ 4, or AI Tier 1).
- **Tier 3 (auto)**: cost < 100k, sensitivity ≤ 2, novelty ≤ 2, uses an approved pattern, and no AI or AI Tier 3 on an approved platform.
- **Tier 2 (domain forum)**: everything else.

Adjust the thresholds to the organisation, but publish them, so teams can predict their route.

## 3. ADR template

```
# ADR-<n>: <decision title>
Status: proposed | accepted | superseded by ADR-<m>
Date / deciders (with the A) / tier
Context: the problem, forces, constraints, principles involved
Options considered: A, B, C with pros and cons
Decision: the chosen option and why
Consequences: positive, negative, follow-ups, conditions and dates
Compliance: principles met / dispensations linked
AI (if applicable): model/provider and version, risk tier, evaluation thresholds, human oversight, fallback
```

## 4. Dispensation (waiver) register

| Field | Content |
|---|---|
| ID, requester, system | |
| Standard or principle waived | |
| Reason and risk | Including risk rating |
| Conditions | e.g. no production or personal data; isolated environment |
| Owner | Named person accountable for the exit |
| Granted by | The A for dispensations (ARB) |
| Expiry date | Time-boxed (e.g. 3 months for a pilot) |
| Exit plan | Migrate to standard, adopt as standard via Council, or decommission |
| Status | Active / expired / closed |

A dispensation is a temporary permit, not a new law. Expired dispensations without an exit are escalated. Repeated dispensations for the same standard mean the standard needs review.

## 5. Architecture contract

A TOGAF agreement between EA and the delivery team on what is built and checked: scope, principles and standards to meet, conditions from the review, quality attributes, checkpoints (go-live and 90-day), and the AI clauses for AI systems (evaluation thresholds, human oversight, monitoring, logging, fallback and kill switch, provider terms, documentation, change triggers).

## 6. Post-go-live verification (90 days)

Check that conditions were closed, the system matches the approved design, dispensations are on track, KPIs and SLOs are met, and for AI: production quality vs thresholds, override rate, incidents, cost per transaction, and drift. Feed the results into the decision log and, where patterns repeat, into standards.

## 7. Self-check answers

**Q1. Teams wait six weeks for a monthly ARB. Which two changes would you make first?**
(1) **Risk-tier the reviews with fast lanes**: Tier 3 auto-approved by guardrails, Tier 2 delegated to domain forums with a 5-day SLA, so only Tier 1 reaches the ARB. (2) **Move the ARB to a weekly or fortnightly cadence with a published 10-day SLA** (with async reviews for straightforward items). Publishing self-assessment checklists and patterns also cuts rework.

**Q2. A team wants an unapproved database for a 3-month pilot. What do you grant and record?**
A **time-boxed dispensation** (3 months) with a named owner, conditions (e.g. no production or personal data, isolated environment, security baseline), and an exit plan (migrate to an approved database, propose it as a new standard to the Council, or decommission). Record it in the **dispensation register** and an **ADR**, and set a review date before expiry.
