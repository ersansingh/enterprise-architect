# FEAF v2, Gartner Outcome-Driven EA, and ArchiMate 3.1/3.2

## Contents
1. FEAF v2
2. Gartner outcome-driven EA practice
3. ArchiMate 3.1/3.2
   - 3.1 Layers × aspects
   - 3.2 Relationship families
   - 3.3 Worked example: claims handling
   - 3.4 Modelling AI systems in ArchiMate
   - 3.5 Modelling style guide
   - 3.6 Useful viewpoints for AI programmes
   - 3.7 Tool interchange

---

## 1. FEAF v2: standardised reference models for government

Six reference models give agencies a common vocabulary for comparing and consolidating investments:

| Model | Covers |
|---|---|
| PRM (Performance) | Goals and measures |
| BRM (Business) | Functions and services |
| DRM (Data) | Information exchange |
| ARM (Application) | Systems and components |
| IRM (Infrastructure) | Hosting and networks |
| SRM (Security) | Spans all layers |

**Method:** Collaborative Planning Methodology (CPM): organise and plan, then implement and measure.

**Used by:** US federal agencies, for OMB reporting and cross-agency investment alignment.

**Borrow it:** shared reference models help any multi-division or public-sector organisation. Even outside government, a BRM-like function taxonomy plus a PRM-like measures catalogue make portfolios comparable across business units.

**Watch out for:** government-specific content; rigid elsewhere.

**AI use:** tag each AI system against the BRM function it serves and the PRM measures it should move. That gives a comparable cross-division AI portfolio view. Public-sector AI also typically requires an AI use-case inventory and impact assessments, so align the DRM/SRM with those requirements.

## 2. Gartner: outcome-driven EA practice

Four principles:
1. **Start from business outcomes**, not current-state models.
2. **Define the future state first**; analyse only the gaps that matter.
3. **Deliver "just enough" artefacts**, in formats leaders use (one-page canvases, heatmaps, roadmaps, not 80-page documents).
4. **Measure business value; iterate continuously.**

Gartner offers practice guidance and research, not a certified, prescriptive standard. It relies on team skill.

**Use it when** leaders want fast, visible business value with lean deliverables.

**AI use:** a good default for an AI programme's first 90 days. Pick one outcome, define the target state, prove value with evaluation evidence, then add more ADM rigour as risk tier and scale grow.

## 3. ArchiMate 3.1/3.2: a common language

ArchiMate gives every element a fixed place, symbol and meaning. ArchiMate 3.2 (2022) refines 3.1, and models stay compatible.

### 3.1 Layers × aspects

| Layer | Passive structure | Behaviour | Active structure | Motivation (cross-cutting) |
|---|---|---|---|---|
| Strategy | Resource | Capability, Value stream, Course of action | — | Stakeholder, Driver, Assessment, Goal, Outcome, Principle, Requirement, Constraint, Meaning, Value |
| Business | Business object, Contract, Representation | Business process / function / interaction / event / service | Business actor, role, collaboration, interface | |
| Application | Data object | Application function / process / interaction / event / service | Application component, collaboration, interface | |
| Technology | Artifact | Technology function / process / interaction / event / service | Node, Device, System software, Technology interface, Path, Communication network | |
| Physical | Material | (technology behaviour) | Equipment, Facility, Distribution network | |
| Implementation & Migration | Deliverable | Work package, Implementation event | — | Plateau, Gap |

### 3.2 Relationship families

| Family | Relationships | Typical use |
|---|---|---|
| Structural | Composition, Aggregation, Assignment, Realisation | "consists of", "performs", "implements" |
| Dependency | Serving, Access, Influence, Association | "used by", "reads/writes", "contributes to" |
| Dynamic | Triggering, Flow | sequence and information/value flow |
| Other | Specialisation, Junction | type hierarchies, and/or splits |

Direction tips:
- **Serving** points from the provider to the user (Application service → serves → Business process).
- **Realisation** points from the concrete to the abstract (Application component → realises → Application service; Capability ← realised by ← process/component).
- **Access** points from behaviour or active structure to the passive object (process → accesses → data object), with read/write noted.
- **Assignment** points from the actor/component to the behaviour it performs or the role it fills.

### 3.3 Worked example: claims handling

```
Business process      "Assess claim"
        ▲ serves
Application service   "Claims assessment service"
        ▲ realises
Application component "Claims system"
        ▲ serves
Technology node       "Cloud container platform"
```

Answer to "how do you model *the claims system serves the Assess Claim process*?": Application component *Claims system* realises Application service *Claims assessment service*, which serves Business process *Assess claim*. A direct Serving from the component to the process is a valid derived shortcut for summary views.

### 3.4 Modelling AI systems in ArchiMate

ArchiMate has no AI-specific elements. Use standard elements with **specialisations** (profiles, supported since 3.1) so AI parts are queryable in the repository. Recommended conventions:

| AI concept | ArchiMate element | Specialisation |
|---|---|---|
| AI-augmented business ability | Capability | — (mark in heatmap property `ai_augmented=true`) |
| Deployed model / LLM endpoint you run | Application component | «AI Model» |
| External LLM provider API | Technology service (served by an external Node) | «Model Provider» |
| Model weights / fine-tuned adapter file | Artifact | «Model Artifact» |
| Agent | Application component (+ Application process for its loop) | «Agent» |
| Tool an agent can call | Application service / Application interface | «Agent Tool» |
| Orchestrator / LLM gateway | Application component | «LLM Gateway» |
| Guardrail (input/output filter, PII redaction) | Application function (assigned to a component) | «Guardrail» |
| Evaluation harness | Application component + Application process "Evaluate model" | «Evaluation Service» |
| Prompt template / policy | Data object (logical) and Artifact (deployed) | «Prompt», «Policy» |
| Training / evaluation dataset | Data object | «Training Dataset», «Evaluation Set» |
| Vector index / embeddings | Data object (logical) + System software (vector DB) | «Embedding Index», «Vector Store» |
| Feature store / model registry | System software or Application component | «Feature Store», «Model Registry» |
| GPU cluster | Node (composed of Devices) | «GPU Pool» |
| Human reviewer | Business role assigned to Business process "Review AI output" | «HITL Reviewer» |
| AI decision output | Business object | «AI Decision» |
| Evaluation result / model card | Assessment (motivation) or Representation | «Eval Result», «Model Card» |
| Regulation (e.g. EU AI Act) | Constraint / Driver | «Regulation» |
| Evaluation threshold, oversight need | Requirement | «AI Requirement» |
| Transition with higher autonomy | Plateau | e.g. "T2 Recommend" |

Patterns:
- **RAG**: Business process ← serves ← App service "Grounded answer" ← realises ← App component «LLM Gateway»; the gateway accesses Data object «Embedding Index» (read) and uses Technology service «Model Provider» (serving); App function «Guardrail» is assigned to the gateway; Business role «HITL Reviewer» is assigned to Business process "Review low-confidence answer", which the main process triggers.
- **Predictive ML**: App component «AI Model» realises App service "Risk score", which serves the decision process; the model accesses Data object "Feature vector"; Artifact «Model Artifact» realises the component; Node «GPU Pool» or "Container platform" serves it.
- **Agent**: App component «Agent» is assigned to App process "Plan and act", which triggers calls to App services «Agent Tool». Every state-changing tool has Requirement "Approval before action" associated with it.
- **Motivation chain**: Driver "Claims backlog" → influences → Goal "Cut cycle time 40%" → realised by → Outcome; Principle "Humans decide adverse outcomes" → realised by → Requirement «AI Requirement» "HITL on denials" → realised by → App component/process.

### 3.5 Modelling style guide (adopt one, enforce it)

- Names: Business process = verb + noun ("Assess claim"); service = noun phrase ending in "service"; component = system/product name; capability = noun ("Claims assessment").
- One element per real thing. Reuse it across views; never duplicate an element with the same meaning.
- Show specialisations in the label («AI Model») or with a consistent colour or icon.
- Every view states its viewpoint, stakeholder and concern in the view's documentation.
- Prefer fewer, purposeful views over one giant diagram. Each view answers one concern.
- Avoid boxes and lines with private meanings. If a relationship type is unclear, use Association with a label sparingly and fix it later.
- Keep baseline and target as separate plateaus or separate views; never mix them unlabelled.

### 3.6 Useful viewpoints for AI programmes

| Viewpoint | Concern it answers | Typical stakeholder |
|---|---|---|
| Capability map / strategy | Where AI adds value, what to invest in | CEO, strategy |
| Motivation | Why: drivers, goals, principles, regulatory constraints, AI requirements | Sponsor, risk |
| Business process co-operation | Where AI acts and where humans decide | Business owner, operations |
| Application co-operation | How AI components, gateway, guardrails and systems of record interact | Solution architects |
| Information structure | What data is used for training, eval and inference, and its lineage | CDO, DPO |
| Technology usage / deployment | Where models run, residency, resilience | Platform, CISO |
| Implementation & migration | Transitions (plateaus), gaps, work packages, autonomy steps | PMO, sponsor |

### 3.7 Tool interchange

- **Open Group ArchiMate Model Exchange File Format** (XML) is the vendor-neutral interchange format. Archi (File → Import → Open Exchange XML Model), BiZZdesign, Sparx EA and others import it.
- `scripts/archimate_model.py` generates it from a simple JSON model, adds specialisations as properties, and emits a Mermaid diagram for documents. Views are not generated: lay out views in the tool after import.
- Tools: Archi (free ArchiMate modeller); Sparx EA (broad, low cost); BiZZdesign and MEGA HOPEX (enterprise suites); SAP LeanIX and Ardoq (SaaS, portfolio focus).
