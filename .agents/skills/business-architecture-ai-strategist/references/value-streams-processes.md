# Value Streams, Process Architecture and AI Insertion Points

## 1. Value stream example: Settle Claim

Triggering stakeholder: **claimant**.

| Stage | Report Loss | Assess Claim | Decide Settlement | Pay Claim | Close & Learn |
|---|---|---|---|---|---|
| Value delivered | Claim registered | Liability confirmed | Offer accepted | Funds received | Insight captured |
| Enabling capabilities | Claims Intake, Customer Mgmt | Claims Assessment, Fraud Detection | Settlement Decision, Customer Comms | Payment Processing, Recovery Mgmt | Claims Analytics, Quality Mgmt |

Rules for value streams:
- Name with verb + noun from the stakeholder's viewpoint ("Settle Claim", "Onboard Customer", "Acquire Product").
- A few stages (typically 4–8), each delivering a **value item** the stakeholder would recognise.
- No roles, systems or decision logic: those belong to processes.
- Start with the triggering stakeholder and end when they receive the value.

## 2. Value stream vs process: how they fit

- **Value stream**: the stakeholder's view of value; few stages, no roles or systems.
- **Process**: detailed steps, roles, rules and systems, modelled in BPMN.
- **Link them**: stage → enabling capabilities → processes that realise them.
- **Tip**: map value streams first, then detail only the processes you will change.

## 3. Process architecture levels (APQC-style)

| Level | Name | Example |
|---|---|---|
| L0 | Category | Manage claims |
| L1 | Group | Settle claims |
| L2 | Process | Assess claim |
| L3 | Activity | Verify coverage |
| L4 | Task | Check policy status (BPMN) |

## 4. Placing AI on the value stream

For each stage of a priority value stream:

1. **Colour the enabling capabilities** with heat-map actions. A red, important capability shows where the value stream breaks.
2. **Ask whether AI fits** the stage's work (see AI suitability in `capability-modeling.md` §6). Typical patterns:

| Stage pattern | AI pattern | Example |
|---|---|---|
| Intake of unstructured input | Document intelligence, extraction, classification | Read FNOL documents, extract fields |
| Assessment / triage | Predictive scoring, GenAI summarisation, retrieval | Severity and fraud scoring; summarise file for handler |
| Decision | Decision support (recommend), rules + ML | Suggest settlement range; human decides |
| Communication | GenAI drafting with templates and guardrails | Draft customer letters for approval |
| Payment / fulfilment | Usually deterministic automation; anomaly detection | Flag unusual payee changes |
| Learn / improve | Analytics, root-cause clustering | Cluster complaint themes |

3. **Mark the human decision points**: who decides, with what information, in what time, and with what escalation path. Decisions with legal or significant effect on a person (denial, rejection, pricing) keep a human decision-maker unless policy, law and risk appetite explicitly allow otherwise.
4. **Record the value-stream KPI** the AI should move (e.g. "Report Loss → Claim registered: from 2 days to same day") and its baseline.
5. **Note information concepts** read and produced (Claim, Policy, Customer, AI recommendation, Explanation). These go to data architecture.

## 5. Process detail for AI-touched steps (L3–L4)

Only for the stages you will change, model in BPMN:
- the AI task (service task) and the human task (user task) that reviews or decides;
- the confidence gateway: high confidence → straight-through (only if approved for that segment); low confidence → human queue;
- the exception and fallback path when AI is unavailable;
- feedback capture: reviewer corrections become labelled data.

Changes to roles, workload and skills go to the organisation lens and to change management.
