# Change Impact Analysis and Organisational Change

Assess who is affected and how much, then move each group through ADKAR.

## 1. Change impact heatmap

Rate each stakeholder group on five dimensions of change (Low / Medium / High):

| Stakeholder group | Process | Systems | Roles and skills | Structure | Behaviour |
|---|---|---|---|---|---|
| Customer service agents | High | High | Medium | Low | Medium |
| Field sales | Medium | High | Low | Low | Medium |
| Finance | Medium | Medium | Low | Low | Low |
| IT operations | High | High | High | Medium | Medium |
| Customers | Low | Medium | Low | Low | Low |

(Ratings reconstructed from the course slide; use your own assessment.)

Steps: 1. identify affected groups and owners → 2. rate impact on each dimension → 3. plan interventions and track readiness.

Scoring (used by `scripts/transform_plan.py`): L=1, M=2, H=3; overall impact = sum (5–15); ≥ 11 high, 8–10 medium, ≤ 7 low. Weight interventions toward high-impact, large groups. For AI changes add a sixth dimension, **decision authority / trust** (how much judgement shifts to or is checked against AI).

## 2. ADKAR

| Stage | Meaning | Interventions |
|---|---|---|
| Awareness | Why change is needed | Explain why: business case and target-state story |
| Desire | Personal motivation to support it | Engage leaders and champions; answer "what's in it for me" |
| Knowledge | How to change | Role-based training, playbooks, sandbox environments |
| Ability | Applying it in practice | Coaching, floor-walkers and hypercare at go-live |
| Reinforcement | Making it stick | Adoption KPIs, recognition, switch off the old tools |

ADKAR is sequential: the **barrier point** is the first element scoring below 3 (on 1–5). Fix that first. Training (Knowledge) does not help if Desire is low.

## 3. Readiness gate before go-live

| Check | Threshold (example) |
|---|---|
| ADKAR average per high-impact group | ≥ 3.5, and no element below 3 |
| Training completion (role-based) | ≥ 90% |
| Super-users / champions in place | 1 per 15–20 users |
| Hypercare staffed | Floor-walkers, extended support hours, fast fix path |
| Old tools switch-off date set | Yes, with exceptions process |
| Leaders briefed and visible | Yes |

## 4. Self-check Q4: "Go-live is in 8 weeks, but agents' readiness scores are low."

Diagnose before acting: find the **ADKAR barrier point** per group (low Awareness/Desire is a leadership and story problem; low Knowledge/Ability is a training and practice problem). Then: run targeted interventions (leader and champion sessions on why and what's in it for agents; role-based training in a sandbox with real scenarios; floor-walkers and super-users), re-measure readiness every two weeks, and set a **go/no-go readiness gate**. If readiness won't reach the threshold, **phase the rollout** (pilot team or region first) or move the date for that group rather than go big-bang. Plan hypercare and reinforcement (adoption KPIs, recognition, switching off the old tool) from day one.

## 5. AI workforce change

AI changes how work is done and who decides, so it needs more than training:

| ADKAR stage | AI-specific focus |
|---|---|
| Awareness | Why AI, what it will and won't do, honest position on roles and jobs |
| Desire | Address replacement fears; show career upside; involve staff in designing AI-assisted workflows; works council or union consultation where required |
| Knowledge | Role-based AI literacy (executives, product and business leads, knowledge workers, technical teams): safe use, verifying outputs, data rules, when to override |
| Ability | Sandbox practice; human-in-the-loop design with time to review; champions (about 1–2 per 50 staff); clear escalation |
| Reinforcement | Adoption and quality KPIs, recognition, updated job descriptions and objectives; retire the old workflow |

Watch for both failure modes: **under-trust** (staff ignore or redo AI output; adoption stays low) and **over-trust / automation bias** (staff accept wrong outputs). Measure acceptance, override and correction rates, and sample quality. Regulations may require AI literacy for staff operating AI systems (e.g. EU AI Act), so confirm with legal.

## 6. Adoption KPIs

Active users and usage depth; readiness score trend; proficiency (task time, error rate); old-tool usage (should fall to zero); support tickets; satisfaction; for AI: acceptance and override rates, quality of AI-assisted work, time saved, and value realised.
