# EA Foundations: Guidance Types, Terminology, Content Framework

## 1. Four kinds of EA guidance

People say "framework" for four different things. Name which one you mean.

| Kind | What it is | Examples | Analogy |
|---|---|---|---|
| **Framework** | A structure for organising architecture descriptions, concerns and artefacts | Zachman; TOGAF content framework | Zoning categories for a city |
| **Methodology** | A repeatable process for developing, governing and changing architecture | TOGAF ADM; FEAF Collaborative Planning Methodology (CPM); Gartner practice | The planning-permission process |
| **Modelling language** | A standard notation with defined elements, relationships and symbols | ArchiMate 3.1/3.2; BPMN; UML | Standard map symbols |
| **Reference model** | A reusable, pre-built template or classification for a domain | FEAF reference models; BIAN (banking); BIZBOK; NIST AI RMF profiles; cloud AI reference architectures | A catalogue of standard house designs |

In practice teams combine all four: TOGAF ADM as the method, ArchiMate for models, a reference model for content, Zachman to check coverage.

**AI note:** AI has reference models too, even though none is an EA framework: NIST AI RMF (Govern/Map/Measure/Manage), ISO/IEC 42001 (AI management system), ISO/IEC 23894 (AI risk management), the EU AI Act risk classes, and vendor AI reference architectures. Use them as **reference-model content** inside your chosen method. They do not replace the method.

## 2. BDAT domains

Business, Data, Application, Technology: the four architecture domains every framework covers in some form. Security spans all of them (as FEAF's SRM does). For AI programmes, add an **AI concerns overlay** across all four rather than a fifth silo:

- Business: AI-augmented capabilities, decision rights, human oversight, accountability.
- Data: training, evaluation and inference data; lineage; consent; quality; labelling.
- Application: models, prompts, agents, guardrails, evaluation services, registries.
- Technology: accelerators, model hosting or provider APIs, LLM gateway, vector stores, observability.

## 3. Key terminology

### Stakeholder → Concern → Viewpoint → View

How a stakeholder question becomes an architecture view:

| Stakeholder | Concern | Viewpoint (the template) | View (the result) |
|---|---|---|---|
| CFO | Cost of running apps | Portfolio cost viewpoint | Cost-by-application heatmap |
| CISO | Where sensitive data flows | Data flow / security viewpoint | PII flow view with controls |
| Chief Risk Officer | Which AI systems make consequential decisions | AI risk inventory viewpoint | AI system register by risk tier |
| Head of Claims | Where AI changes the claims process | Business process co-operation viewpoint | Claims process with AI and HITL steps |
| Platform lead | What runs where | Technology usage viewpoint | Deployment view of model serving |

Rule: every artefact you produce should appear in this table with a named consumer. If it does not, you are heading for artefact overload.

### Baseline, target and gap
- **Baseline**: today's architecture.
- **Target**: the desired future architecture.
- **Gap analysis**: the list of what must change (new, changed, retired) to move from baseline to target. Gaps become work packages in Phase E.

### ABB vs SBB
- **Architecture Building Block (ABB)**: a required capability, described independently of a product ("vector similarity search", "PII redaction", "model evaluation harness").
- **Solution Building Block (SBB)**: the specific product or component that delivers it ("pgvector on PostgreSQL 16", "Microsoft Presidio", "in-house eval runner").
- Keep ABBs stable and let SBBs change. This matters doubly for AI, where models and providers turn over every few months.

### Artefact vs deliverable
- **Artefact**: one catalogue, matrix or diagram.
- **Deliverable**: a signed-off package of artefacts (for example, the Architecture Definition Document).

### Architecture Repository
The managed store for models, standards, decisions and reusable building blocks. For AI, it should also index (or link to) the model registry, prompt and policy registry, dataset catalogue, evaluation results and model cards, so architecture and MLOps/LLMOps share one source of truth.

## 4. TOGAF 10 content framework (simplified metamodel)

| Layer | Core entities |
|---|---|
| Motivation | Principle, Driver/Goal, Requirement, Constraint |
| Business | Actor/Role, Capability, Process, Business Service |
| Data | Data Entity, Logical Data Component |
| Application | Application Component, Application Service |
| Technology | Technology Component, Technology Service |
| Realisation | Work Package, Architecture Contract, Standard |

Everything is recorded as **catalogues** (lists), **matrices** (relationships) or **diagrams** (views).

AI-relevant extensions (as entity specialisations, not new layers):
- Application Component «AI Model», «Agent», «Guardrail», «Evaluation Service»
- Data Entity «Training Dataset», «Evaluation Set», «Embedding Index», «Prompt Template»
- Requirement «Evaluation Threshold», «Human Oversight», «Explainability»
- Constraint «Regulatory (EU AI Act Art. x)», «Data Residency»
- Architecture Contract clauses for AI (see `ai-project-best-practices.md` §11)

## 5. Repository and Enterprise Continuum

The repository classifies assets from generic to specific:

1. **Foundation**: generic, applies to any organisation (for example, generic LLM-gateway ABB).
2. **Common Systems**: shared across many domains (for example, RAG reference architecture).
3. **Industry**: sector-specific (for example, BIAN, insurance claims reference model, healthcare AI controls).
4. **Organisation**: your specific architectures (for example, "Asterra claims triage target architecture").

Reuse flows left to right: harvest an organisation-specific AI pattern back into Common Systems once a second team uses it. "Reuse rate" (an EA KPI) measures this.

## 6. TOGAF 10 modular structure

- **Fundamental Content**: stable core (ADM, content framework, concepts).
- **Series Guides**: how-to guides, updated often (for example, guides on agile, digital, security, business architecture).

Tailor by choosing the phases, artefacts and guides that fit your context.
