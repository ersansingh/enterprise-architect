# Worked Example: Asterra Insurance (fictional)

## Part 1: Course case (EA consolidation)

**Context:** general insurer, 9,000 staff, 3 countries, grown through two acquisitions.

**Challenge:** 420 applications, 3 policy platforms, 9-month product launches, repeat audit findings on data lineage.

**Approach:** tailored TOGAF ADM + ArchiMate + Zachman + Gartner-style outcome focus.

| Iteration | Timing | Work | Artefacts |
|---|---|---|---|
| Prelim + A | Weeks 0–6 | Principles; outcome targets agreed with the board | Vision, stakeholder map |
| B → C → D | Months 2–4 | Baseline and target modelled in ArchiMate; Zachman coverage check | Capability map, application heatmap |
| E → F | Months 5–6 | Consolidation options grouped into transition states | Roadmap, 3 transitions |
| G → H | Months 7–18 | Governed delivery; legacy platforms retired | Contracts, reviews |

**Outcomes after 18 months (illustrative):** applications 420 → 260 (−38%); product launch time 9 → 4 months; policy platforms 3 → 1; repeat audit findings → 0.

**Lessons learned:** lead with outcomes; tailor the ADM; one notation and repository made reviews fast.

Why this blend:
- Large, multi-unit and regulated → TOGAF (tailored) as the method.
- Many teams modelling across acquired companies → ArchiMate as the common language.
- "Complete picture" requests from the board and audit → Zachman as a coverage check, not a plan.
- Board impatience → Gartner-style outcome targets and lean deliverables.

## Part 2: AI extension (illustrating this skill)

After consolidation, Asterra wants **GenAI claims triage**: summarise first-notice-of-loss documents, extract fields, suggest a severity and route, and flag possible fraud for investigators. Volume is 30,000 claims per month across 3 countries (EU and UK).

### Step 0–1: Intake and framing (abridged)
- Business question: "How do we cut claims intake handling time by 40% without raising leakage or complaints?"
- Stakeholders and concerns: Head of Claims (cycle time), CFO (cost per claim, leakage), CRO / model risk (consequential decisions), DPO (health and personal data in claims), CISO (data leaving the estate), regulators (fair treatment).
- AI classification: document intelligence + generative summarisation + predictive fraud score. Autonomy target: L1 Recommend for routing; fraud flags never auto-decide.
- **Provisional tier: Tier 1 (High)**, because outputs influence insurance claims handling and may affect individuals' outcomes. Health data may be present. GIVEN: EU operations. ASSUMED: no automated claim denial (to confirm with the sponsor).

### Step 2: Fit and maturity
- EA maturity: 3 (Defined) after the consolidation programme.
- AI readiness: governance 2, data foundation 3, MLOps/LLMOps 1, evaluation 1, skills 2. Readiness lags EA maturity, so the roadmap starts with AI platform and evaluation foundations.

### Step 3: Blend

| Kind | Choice | Why |
|---|---|---|
| Method | Tailored TOGAF ADM (existing practice), 90-day Gartner-style outcome cycles inside it | Reuse the working practice; show value fast |
| Notation | ArchiMate 3.2 with AI specialisations | Same repository as consolidation; AI elements queryable |
| Completeness | Zachman rows Executive → Engineer | Board and audit history; catch missing Who/Why for AI |
| Reference models | NIST AI RMF + ISO/IEC 42001 controls, EU AI Act classification, insurance industry reference model | Tier 1 obligations; comparable controls |

### Step 4: ADM overlay highlights
- Prelim: AI principles AI-1…AI-11 adopted; AI register created; model risk joins the Architecture Board.
- A: baseline 38 minutes intake handling per claim; KPI target 23 minutes; kill criterion "field extraction accuracy below 95% on the golden set after 2 iterations".
- B: claims value stream with the HITL "Confirm triage" step; decision rights keep severity and fraud referral with handlers.
- C: claims documents processed in-region; health data minimised; evaluation set of 1,500 labelled historical claims, stratified by country and line of business.
- D: model access through the enterprise LLM gateway, in-region inference, zero data retention with the provider, fallback to the manual queue.
- E/F: T1 summarise only (L0) → T2 extract + suggest routing (L1) → T3 auto-route low-severity motor glass claims (L2) after 3 months of stable metrics.
- G: Architecture Contract with all 12 AI clauses; compliance review each release.
- H: triggers are drift in extraction accuracy, override rate above 20%, provider model deprecation, or regulatory guidance changes.

### Step 5: ArchiMate (core elements)
Business process "Triage claim" ← serves ← Application service "Claim triage service" ← realises ← Application component «LLM Gateway» "Claims AI gateway"; the gateway accesses Data object «Embedding Index» "Policy wording index" and is served by Technology service «Model Provider» "In-region LLM API". Application function «Guardrail» "PII redaction" is assigned to the gateway. Business role «HITL Reviewer» "Claims handler" is assigned to Business process "Confirm triage". Requirement «AI Requirement» "Humans decide fraud referral" is associated with "Confirm triage". (See `scripts/archimate_model.py --example`.)

## Self-check answers

**Q1. 300-person fintech, visible EA value in 90 days.**
A Gartner-style, outcome-driven practice: pick one or two business outcomes, define the target state first, analyse only the gaps that matter, deliver just-enough artefacts (capability map, roadmap, a few ArchiMate views), measure value. Use a thin, tailored ADM (Prelim-lite + A, then a light B–F for one value stream) rather than full TOGAF, which would be too heavy for 90 days. Add ArchiMate early so models stay consistent as the team grows. Fintech regulation means you still need minimal governance gates, especially for any AI in credit or fraud.

**Q2. CIO asks for "a complete picture".**
Zachman organises existing and planned artefacts by perspective × interrogative and shows what is missing: for example, no Who column at Architect level means no human-interface or decision-rights design. It stops there. It has no process, no prioritisation and no roadmap, so the CIO must still choose which gaps matter (driven by stakeholder concerns) and a method like the ADM must sequence the work. Do not fill every cell.

**Q3. Where is the migration roadmap built, and what feeds it?**
Phase F (Migration Planning) produces the prioritised migration plan. It is fed by Phase E work packages and transition architectures, the gap analyses from Phases B–D, business value and priorities from the Vision, dependencies, risks and resource/implementation constraints, and (for AI) the evaluation gates and unit economics per transition.

**Q4. "The claims system serves the Assess Claim process" in ArchiMate.**
Application component *Claims system* realises Application service *Claims assessment service*, which serves Business process *Assess claim*. A direct Serving relationship from the component to the process is a valid derived shortcut for summary views. On the technology side, Node *Cloud container platform* serves the application component.
