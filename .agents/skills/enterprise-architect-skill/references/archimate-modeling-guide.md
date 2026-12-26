# ArchiMate 3.2 Modelling Guide for Enterprise Application Architecture

## Contents
1. Layers and aspects
2. Which element to use (per domain)
3. Relationships: rules and the patterns you need
4. Viewpoints per stakeholder
5. Specialisations for AI and security
6. Naming and properties conventions
7. JSON model format for `archimate_builder.py`
8. Automatic views and layout
9. Importing, validating and maintaining the model
10. Common modelling mistakes

---

## 1. Layers and aspects

| Layer | Purpose | Colour (convention) |
|---|---|---|
| Motivation | Why: stakeholders, drivers, goals, principles, requirements | Lilac |
| Strategy | What the enterprise can do: capabilities, value streams, resources, courses of action | Beige |
| Business | Who does what: actors, roles, processes, services, objects | Yellow |
| Application | Software: components, services, interfaces, data objects | Blue |
| Technology / Physical | Infrastructure: nodes, system software, technology services, artifacts, networks | Green |
| Implementation and Migration | How we get there: work packages, deliverables, plateaus, gaps | Pink |

Aspects within each core layer: **active structure** (who/what performs: actor, role, component, node), **behaviour** (what is done: process, function, service, event), **passive structure** (what is acted on: business object, data object, artifact).

## 2. Which element to use

| You want to show | Use | Not |
|---|---|---|
| A person or organisation unit | BusinessActor | BusinessRole for named units |
| A responsibility someone fulfils (underwriter, reviewer) | BusinessRole | Actor |
| An ability the business has (stable, outcome-level) | Capability | BusinessFunction or process |
| End-to-end value delivery for a stakeholder | ValueStream | a long process chain |
| A sequence of activities with a result | BusinessProcess | Function |
| Grouping of behaviour by skill or resource (e.g. "Finance") | BusinessFunction | Process |
| What the business offers externally | BusinessService | Process |
| Information concept (customer, application) | BusinessObject | DataObject |
| A deployable / logical software unit | ApplicationComponent | Node |
| Functionality exposed by software | ApplicationService | Component |
| An API or UI access point | ApplicationInterface | Service |
| Internal software behaviour (guardrail, retrieval) | ApplicationFunction / ApplicationProcess | Service |
| Data structured for automated processing | DataObject | BusinessObject |
| Infrastructure resource (VM, cluster, server, cloud account) | Node / Device | SystemSoftware |
| Platform software (DBMS, Kubernetes, vector DB) | SystemSoftware | Node |
| Infrastructure capability consumed (storage, managed K8s, LLM API) | TechnologyService | Node |
| A deployable file (container image, model weights, config) | Artifact | DataObject |
| Network (VPC, WAN) | CommunicationNetwork / Path | Node |
| A site or region | Location | Node |
| A stable state of the architecture over time | Plateau | WorkPackage |
| A unit of change work | WorkPackage | Plateau |

## 3. Relationships

| Relationship | Meaning | Typical use | Rules enforced by the builder |
|---|---|---|---|
| Composition | Whole made of parts (lifecycle bound) | Capability → sub-capability; Node → SystemSoftware | Warn if across layers (except Strategy, Grouping, Location, Plateau) |
| Aggregation | Groups parts (independent lifecycle) | Plateau → components in that state | As above |
| Assignment | Who/what performs or is deployed | Role → Process; Component → Function; Node → Artifact | Error if source not active structure |
| Realization | Implements / makes real | Process → Capability; Component → Service; DataObject → BusinessObject; Element → Requirement | Error if target is Driver/Stakeholder/Assessment |
| Serving | Provides functionality to | AppService → BusinessProcess; TechService → AppComponent | Error with passive or motivation; warn if pointing down the stack |
| Access | Reads/writes information | Process → BusinessObject (Write) | Error if target not passive; `accessType` Read/Write/ReadWrite/Access |
| Influence | Affects motivation | Driver → Goal; Constraint → Requirement | Warn if neither end is motivation |
| Triggering | Temporal / causal order | Process → Process; Plateau → Plateau | Error with passive or motivation |
| Flow | Transfer of information/value | Component → Component "documents" | Error with passive or motivation |
| Specialization | Kind-of | Same type only | Error if types differ |
| Association | Unspecified link | Stakeholder — Driver; Gap — Plateau | Always allowed |

**Core traceability chain:** Driver → (Influence) Goal ← (Realization) Outcome ← (Realization) Capability ← (Realization) BusinessProcess ← (Serving) ApplicationService ← (Realization) ApplicationComponent ← (Serving) TechnologyService ← (Realization) Node.
Requirements and principles are realised by the design elements that satisfy them.

**Serving a process directly from a component** is a valid derived shortcut for summary views. Prefer the service in detailed views.

## 4. Viewpoints per stakeholder

| Stakeholder | Viewpoint(s) | Auto view produced by the builder |
|---|---|---|
| Executive sponsor, board | Motivation, Goal Realization, Strategy, Capability Map | Motivation view; Strategy and capability view |
| Business owners, process leads | Business Process Cooperation, Value Stream | Business process cooperation view |
| Data owners, DPO | Information Structure | Information structure view |
| Solution and application architects | Application Cooperation, Layered, Service Realization | Application cooperation view; Layered view |
| Infrastructure, platform, operations | Technology, Implementation and Deployment | Technology and deployment view |
| CISO, risk, audit | Layered (security elements and neighbours) | Security and compliance view |
| Model risk, AI governance, ARB | Layered (AI elements and neighbours), Requirements Realization | AI system view |
| PMO, programme, portfolio | Implementation and Migration, Migration, Project | Implementation and migration view |

Add custom views for a specific audience (e.g. "Credit decision AI for the model risk committee").

## 5. Specialisations for AI and security

ArchiMate has no AI- or security-specific elements, so use standard elements with a **specialisation** (stored as a property in the exchange file). The builder recognises these names for the AI and security views and the completeness checks.

**AI:**

| Concept | Element | Specialisation |
|---|---|---|
| Model you run (ML or LLM) | ApplicationComponent | AI Model (property `risk_tier`) |
| Agent | ApplicationComponent (+ ApplicationProcess loop) | Agent (properties `risk_tier`, `autonomy`) |
| Tool an agent calls | ApplicationService | Agent Tool |
| LLM gateway / orchestrator | ApplicationComponent | LLM Gateway |
| Guardrail (input/output, PII, injection) | ApplicationFunction | Guardrail |
| Evaluation harness / validation | ApplicationComponent | Evaluation Service |
| Golden / evaluation set | DataObject | Evaluation Set |
| Training data | DataObject | Training Dataset |
| Embeddings / index | DataObject (+ SystemSoftware) | Embedding Index (+ Vector Store) |
| Prompt templates | DataObject | Prompt |
| Feature store, model registry | SystemSoftware | Feature Store, Model Registry |
| Model weights | Artifact | Model Artifact |
| External model API | TechnologyService | Model Provider |
| AI tracing, cost, quality monitoring | TechnologyService | AI Observability |
| GPU cluster | Node | GPU Pool |
| Human reviewer | BusinessRole | HITL Reviewer |
| AI output used in decisions | BusinessObject | AI Decision |
| AI-specific requirement | Requirement | AI Requirement |
| Regulation | Constraint | Regulation |

**Security:** Identity Provider, API Gateway, WAF, Firewall, Secrets Vault, Key Management, SIEM, PAM, DLP, Policy Enforcement Point, Policy Decision Point, Trust Zone (Grouping), Security Control, Security Requirement, Data Classification. Alternatively set property `security=true`.

## 6. Naming and properties

- Names are business-readable: processes as verb + noun ("Assess credit"), capabilities as nouns ("Credit risk assessment"), components as product or system names, services by what they provide.
- Avoid technology names in business-layer elements.
- Useful properties: `owner`, `lifecycle` (Invest / Tolerate / Migrate / Eliminate, or Retain / Retire), `classification`, `personal_data`, `risk_tier`, `autonomy`, `criticality`, `rto`, `rpo`, `cost`, `vendor`, `heat`, `ai_augmented`.

**TOGAF properties on technology elements** (Node, Device, SystemSoftware, TechnologyService, CommunicationNetwork). The builder reports any that are missing or `TBD`.

| Property | Value |
|---|---|
| `trm_category` | A TOGAF TRM service category (Data Interchange, Data Management, Graphics and Imaging, International Operation, Location and Directory, Network, Operating System, Software Engineering, Transaction Processing, User Interface, Security, System and Network Management), Communications Infrastructure, or AI Platform (extension), which is not part of the TRM |
| `building_block` | `ABB` (capability needed) or `SBB` (product chosen) |
| `standard` | Entry in the organisation's standards catalogue |
| `lifecycle` | Invest / Tolerate / Migrate / Eliminate, or Retain / Retire |
| `owner` | Accountable role or team |

Mark values you have assumed, for example `Platform engineering (ASSUMED)`. Do not invent standards.

---

## 7. JSON model format

```json
{
  "name": "System - target architecture",
  "documentation": "Scope, version, author",
  "auto_views": true,
  "elements": [
    {"id": "ac_orig", "type": "ApplicationComponent", "name": "Origination platform (SaaS)",
     "specialization": "optional", "documentation": "optional", "properties": {"lifecycle": "Invest"}}
  ],
  "relationships": [
    {"source": "ac_orig", "type": "Realization", "target": "as_apply"},
    {"source": "bp_apply", "type": "Access", "target": "bo_app", "accessType": "Write"},
    {"source": "ac_portal", "type": "Flow", "target": "ac_apigw", "name": "application"}
  ],
  "views": [
    {"name": "Model risk view", "viewpoint": "Layered", "elements": ["ac_model", "ac_eval", "br_uw"]},
    {"name": "All AI parts", "viewpoint": "Layered", "ai": true, "include_neighbours": true},
    {"name": "Customer data", "viewpoint": "Information Structure", "types": ["BusinessObject", "DataObject"]}
  ]
}
```

A view can select elements by `elements` (ids), `layers`, `types`, `specializations`, `ai: true`, or `security: true`, optionally with `include_neighbours`. Relationship types also accept aliases (serves, realises, triggers, accesses).

## 8. Automatic views and layout

With `auto_views: true` (the default), the builder adds each standard view that has at least two elements: Motivation, Strategy and capability, Business process cooperation, Information structure, Application cooperation, Technology and deployment, Layered, AI system, Security and compliance, Implementation and migration. Custom views with the same name replace the automatic one.

Layout: layer bands from top to bottom (Motivation, Strategy, Business, Application, Technology, Physical, Implementation), with sub-rows inside each band (e.g. services above components above data objects), wrapped at 6 per row. Connections are drawn for every relationship whose two ends are in the view. After import, tidy the important views by hand in Archi (move nodes, hide derived connections). The layout is a readable starting point, not presentation-ready.

## 9. Importing, validating, maintaining

- **Archi** (free): File → Import → Open Exchange XML Model → select `model.xml`. Elements, relationships, properties and diagrams appear. Use Archi's validator as a second check.
- **BiZZdesign, Sparx EA, MEGA and others**: use their ArchiMate Exchange import.
- **Schema validation** (optional): the output validates against the Open Group ArchiMate 3.1 exchange XSD (`archimate3_Diagram.xsd`, which imports `archimate3_View.xsd`, `archimate3_Model.xsd` and `xml.xsd`). Download them from opengroup.org/xsd/archimate/3.1/ and run `xmllint --noout --schema archimate3_Diagram.xsd model.xml`.
- **Round trip**: keep `model.json` in Git as the source. Regenerate after changes, or, once the model moves to the repository tool, treat the tool as the master and export from it.
- Specialisations are written as a `Specialization` property, because the exchange format has no specialisation field. In Archi, you can convert them to Specializations (profiles) later.

## 10. Common modelling mistakes

| Mistake | Fix |
|---|---|
| Component serves a component for everything | Use Flow for data exchange; Serving for use of a service |
| Process accesses a data object directly in business views | Business process accesses BusinessObject; DataObject realises it |
| Capability = process or org unit | Capabilities are stable "what"; processes are "how"; units are actors |
| Technology names in business layer | Keep business layer technology-neutral |
| Everything in one diagram | One model, many views; 15–30 elements per view |
| Missing motivation | Model at least drivers, goals and key requirements so the design is traceable |
| AI as a single "AI" box | Model the gateway or model, guardrails, evaluation, data, HITL role and provider separately |
| Security only as a note | Model identity, gateway, secrets, monitoring and the requirements they realise |
| Plateaus with no content | Aggregate the components that exist in each plateau; link work packages and deliverables |
