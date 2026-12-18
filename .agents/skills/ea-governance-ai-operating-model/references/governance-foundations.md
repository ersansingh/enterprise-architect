# Governance Foundations: Concepts, Structure, Decision Rights

## 1. Govern, manage, operate

| Concept | What it does | Cycle | Analogy |
|---|---|---|---|
| Governance | Decides direction and rules, and checks that they are followed | Evaluate · Direct · Monitor | The city council that sets zoning laws and grants permits |
| Management | Does the architecture work within that direction, day to day | Plan · Build · Run · Monitor | The architects and builders who design and build to code |
| EA operating model | How the EA function is organised: roles, processes, cadence, tools, funding | Who · How · When · With what | How the planning office is staffed and how permits flow |

Keeping them apart reduces friction: governance bodies shouldn't redo design work, and design teams shouldn't set policy.

## 2. Operating model archetypes

| Archetype | How it works | Strength | Risk |
|---|---|---|---|
| Centralised | One central team decides | Strong control | Can bottleneck |
| Federated | Architects in each business unit | Fast | Standards drift |
| Hybrid (hub-and-spoke) | Central guardrails, embedded architects | Balance; most common at scale | Needs clear decision rights between hub and spokes |

Match it to the business operating model and maturity: centralised suits small or early-stage practices, hybrid suits most large enterprises, and federated suits diversified conglomerates with strong shared guardrails.

## 3. Key terms

| Term | Definition | Analogy |
|---|---|---|
| Decision rights | Who may make, approve or veto each type of architecture decision | Signing limits on a company card |
| Architecture Review Board (ARB) | Cross-functional body that reviews major designs and approves, conditions or rejects them | A building inspector for IT |
| Architecture principle | A durable rule, with rationale and implications, that guides every design choice | The articles of a constitution |
| Dispensation (waiver) | A recorded, time-boxed exception to a standard, with an owner and exit plan | A temporary permit, not a new law |
| Architecture contract | TOGAF agreement between EA and a delivery team on what is built and checked | Signed, approved building plans |
| EA repository | The single source of truth for models, standards, decisions and the app inventory | The city's land registry |
| ADR | Architecture Decision Record: context, decision, options, consequences | The minutes of a planning decision |

## 4. Governance structure and cadence

Direction and standards flow down; escalations and dispensation requests flow up.

| Body | Members | Decides | Cadence |
|---|---|---|---|
| Executive / Investment Board | CIO, CFO, business unit heads | EA strategy, EA funding, top-risk escalations | Quarterly |
| EA Council (Architecture Board) | Chief Architect, domain leads, CISO | Principles, standards, target-state roadmaps | Monthly |
| Architecture Review Board (ARB) | Design authority: lead architects, security, operations (+ model risk / AI for AI Tier 1) | Tier-1 designs and dispensations | Weekly or fortnightly |
| Domain architecture forums | Business, data, application, technology, security (+ AI platform) | Domain patterns and Tier-2 designs | Fortnightly |
| Delivery teams | Solution architects, product owners, engineers | Tier-3 designs within guardrails, logged as ADRs | Continuous |

```mermaid
flowchart TB
  EB[Executive / Investment Board<br/>quarterly] --> EC[EA Council<br/>monthly]
  EC --> ARB[Architecture Review Board<br/>weekly / fortnightly]
  ARB --> DF[Domain forums<br/>fortnightly]
  DF --> DT[Delivery teams<br/>continuous, ADRs]
  DT -. escalations & dispensation requests .-> ARB
  ARB -. top risks .-> EB
```

## 5. Decision rights RACI

The higher the risk, the higher the single Accountable owner sits. **Golden rule: exactly one A per decision. If two people are accountable, nobody is.**

| Decision | Exec Board | EA Council | ARB | Domain Arch. | Solution Arch. | Delivery Team |
|---|---|---|---|---|---|---|
| Set EA strategy and principles | A | R | C | C | I | I |
| Approve technology standards | I | A | C | R | C | I |
| Approve Tier-1 (high-risk) design | I | I | A | C | R | C |
| Approve Tier-2 design (guardrails) | – | I | I | A | R | C |
| Grant a dispensation (waiver) | – | I | A | C | R | I |
| Retire or replace an application | I | A | C | R | C | C |

R = Responsible (does the work) · A = Accountable (one owner, final say) · C = Consulted (gives input before) · I = Informed (told afterwards).

The deck's matrix is reconstructed here from the slide; adapt the specific letters to your organisation, but keep one A per row. AI decision rows are in `ai-governance-integration.md` §3.
