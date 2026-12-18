# Business Architecture Foundations

## 1. From strategy to execution

```
Strategy                  → goals and objectives
Business capabilities     → what we must be able to do
Value streams & processes → how value reaches stakeholders
Initiatives & roadmap     → where we invest, and when
```

**Why it matters (the business problem):**
- Strategy lives in slide decks; IT funds projects without a shared business view.
- Each business unit buys its own systems for the same capability.
- Leaders cannot see which investments actually move strategic goals.

**The cost of getting it wrong:** duplicate applications and rising run costs for the same capabilities; programmes that deliver technology but no measurable business outcome; slow response to market, regulatory or merger-driven change.

**Where it sits:** business strategy and motivation (vision, goals, objectives) → **business architecture** (capabilities, value streams, operating model, governance) → data, application and technology architecture. Business architecture is the bridge: it turns strategy into clear requirements for the data, application and technology layers.

**AI version of the problem:** AI pilots spring up per unit, often duplicating the same capability (three "document summarisers" in three divisions), none tied to an objective with a baseline. Business architecture fixes this the same way it fixes duplicate applications: map AI to capabilities, prioritise by capability gap, and reuse across units.

## 2. Five lenses on the business

| Lens | Concept | Meaning | Example |
|---|---|---|---|
| WHAT | Business capability | What the business does; stable over time | Claims Mgmt > Claims Intake |
| FLOW | Value stream | How value flows end to end to a stakeholder, in stages | Settle Claim > Report Loss |
| HOW | Business process | How work is done: ordered steps, roles, rules and systems | Register loss → check policy → assign handler |
| WHO | Organisation unit | Who performs the work: divisions, teams, partners | Claims Contact Centre |
| DATA | Information concept | What the business must know | Claim, Policy, Customer |

Example: one activity ("customer files a motor claim") seen through all five lenses. Keep the lenses distinct; mixing them (e.g. a "capability" called "Claims Contact Centre") is the most common modelling error.

**AI through the lenses:** AI *augments a capability* (WHAT), *acts at a value-stream stage* (FLOW), *performs or assists process steps* (HOW), *changes roles and decision rights* (WHO), and *depends on and produces information* (DATA). Record all five for each AI use case.

## 3. Key terminology, with analogies

| Term | Definition | Analogy |
|---|---|---|
| Capability map | A one-page, layered (L1–L3) model of every capability the enterprise has | The floor plan of the business |
| Capability-based planning | Planning and funding change by the capabilities to improve, not by project or department | Renovating rooms by need, not by who asks loudest |
| Ends vs means (BMM) | Ends are what we want to achieve; means are how we achieve them | A destination vs the route |
| Operating model | The level of process integration and standardisation needed across business units | Franchise vs conglomerate |
| Heat map | A capability map coloured by a score such as performance, risk or investment need | A weather map for the business |
| BA governance | The roles, forums and rules that keep artefacts current and used in decisions | Building regulations for change |

## 4. BIZBOK business architecture domains

Source: BIZBOK Guide, Business Architecture Guild.

- **Core domains** (describe the business itself): Capabilities, Value Streams, Organisation, Information.
- **Extended domains** (link the core to the outside): Strategies, Initiatives, Products, Policies, Stakeholders.

The value is in **cross-mapping**, for example:
- capability ↔ value-stream stage (which capabilities enable each stage)
- capability ↔ organisation (who performs it; duplicates across units)
- capability ↔ information (what each capability creates and uses)
- strategy ↔ capability (which capabilities a strategy needs to uplift)
- initiative ↔ capability (what each investment changes)
- policy ↔ capability (which rules govern it; AI policies included)
- stakeholder ↔ value stream (who triggers and receives value)

## 5. Business architecture in TOGAF and ArchiMate

**TOGAF ADM Phase B:**
- Builds the **baseline and target** business architecture, and the **gap** between them.
- **Inputs:** principles (Preliminary) and vision, drivers, stakeholders (Phase A).
- **Outputs:** feed Phases C–F (data, application, technology and migration planning).

**ArchiMate key business-architecture elements:**

| Layer | Elements | Typical relationships |
|---|---|---|
| Motivation | Goal (also Driver, Outcome, Principle, Requirement) | Course of action *realises* goal |
| Strategy | Course of Action, Capability, Value Stream, Resource | Capability *serves* value stream; Course of action *realises*/influences capability |
| Business | Business Actor, Business Role, Business Process, Business Object | Actor *assigned to* process; process *accesses* object; process *realises* capability |

For AI, a course of action like "Digitise claims end to end" realises the goal; AI-augmented capabilities can carry a property `ai_augmented=true`; HITL reviewers are business roles assigned to review processes.
