# Business Motivation Model (BMM) and Strategy Mapping

## 1. Ends and means

| ENDS: what we want | Example | MEANS: how we get there | Example |
|---|---|---|---|
| Vision | Easiest insurer to claim with | Mission | Settle claims fairly and fast |
| Goal | Improve the claims experience | Strategy | Digitise claims end to end |
| Objective | Cycle time 18 → 9 days by 2027 | Tactic | App-based photo claims |

- Means are chosen to achieve ends.
- **Directives** (policies and rules) govern the means, e.g. "low-value claims auto-approved".
- **Influencers** (regulation, competitors, customers, technology) are judged by an **assessment** (e.g. SWOT) for their impact on ends and means.

Distinctions that matter:
- **Goal** is qualitative and long-lived; **objective** is measurable and time-bound (SMART: specific, measurable, achievable, relevant, time-bound) with a KPI, baseline, target and date.
- **Strategy** is a broad course of action; a **tactic** is a specific, narrower means that implements a strategy.
- **Business policy** governs, but isn't directly enforceable; a **business rule** is precise and actionable ("claims under €1,000 with photo evidence are auto-approved").

## 2. Strategy mapping: trace a goal to investment

| Level | Example |
|---|---|
| Goal | Improve the claims experience |
| Objective (KPI) | Cut cycle time from 18 to 9 days by end-2027 |
| Strategy | Digitise claims end to end |
| Capabilities | Claims Intake, Assessment, Payments (heat-map gaps) |
| Initiatives | Photo-claims app, rules engine, instant payments |

The chain must be unbroken. Each initiative names the objective(s) it moves and the capability gap(s) it closes, with the expected KPI contribution. `scripts/ba_analyze.py` checks the chain and reports the % of spend traced to goals.

## 3. AI in the BMM

| BMM element | AI examples | Common mistake |
|---|---|---|
| Influencer | EU AI Act and sector guidance; competitor AI services; customer expectations of instant service; foundation-model price drops | Ignoring regulation until build |
| Assessment | SWOT: "Strength: 10 years of labelled claims; Threat: AI-native insurers settle in hours" | Assessing the technology, not the impact on ends |
| Goal / Objective | Business outcomes only ("cut cycle time to 9 days") | "Deploy GenAI" as a goal or objective |
| Strategy | "Augment claims handlers with AI decision support" | Strategy with no capability link |
| Tactic | "AI triage of FNOL documents", "GenAI letter drafting" | Tactic not tied to an objective KPI |
| Business policy (directive) | "Humans decide any claim denial"; AI acceptable-use policy; AI risk appetite | Policies written but not linked to capabilities or processes |
| Business rule (directive) | "Recommendations below 0.8 confidence go to a handler"; "No customer data to non-approved models" | Thresholds buried in code, not owned by the business |

AI kill criteria are part of the means. Record them with the tactic: "Stop if field extraction accuracy is below 95% on the evaluation set after two iterations."

## 4. Self-check answer: Q4

"Reduce claim cycle time to 9 days by 2027" is an **objective**: a measurable, time-bound end that quantifies the goal "Improve the claims experience".
