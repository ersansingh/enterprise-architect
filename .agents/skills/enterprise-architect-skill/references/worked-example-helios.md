# Worked Example: Helios Bank (fictional), AI-Assisted Loan Origination

Reproduce it with `python scripts/archimate_builder.py --example > model.json` and then `python scripts/archimate_builder.py model.json --out helios`. All figures are illustrative.

## Step 0: Intake

"Personal-loan decisions take 9 days on a 20-year-old origination monolith with manual document checks; applicants abandon. Build the target architecture, using AI where it helps, within 15 months." Archetypes: legacy modernisation + SaaS adoption + ML decision support + GenAI document extraction. Depth: Standard.

## Step 1: Vision

- Stakeholders: COO Retail Lending (sponsor), CRO (risk), DPO, CISO, underwriters, applicants.
- Drivers: 9-day decisions and abandonment; regulator scrutiny of credit models. Assessment: monolith and manual checks.
- Goals: decide 80% within 24 hours; fair, explainable decisions. Outcome: median time to decision < 1 day, abandonment −30%.
- Principles: API-first, reuse before buy before build; humans decide adverse credit outcomes.
- AI tiers: credit scoring = **Tier 1** (creditworthiness is high-risk under the EU AI Act; confirm with legal); document extraction = Tier 2. Autonomy: L1 (recommend; underwriter decides).

## Step 2: Business

Capability *Loan origination* (high importance, low performance) is composed of *Credit risk assessment* and *Document verification* (both AI-augmented), and it serves the value stream *Acquire loan customer*. Process chain: Apply → Verify documents → Assess credit → Decide and offer. The underwriter («HITL Reviewer») is assigned to *Decide and offer*, which realises the requirement "Underwriter decides every decline and borderline case".

## Step 3: Data

Loan application (personal, confidential) realised by the Application record; the credit feature vector in a feature store; training set v3 and a fairness and back-test evaluation set. AI data readiness: the training set is ready with conditions (label review, deletion propagation to features); document images are ready for extraction only with PII redaction at the gateway.

## Step 4: Application

- **Buy** a SaaS origination platform (vendor scorecard, Step 4 of the application skill); **build** the credit model (differentiating); **reuse** the enterprise LLM gateway for document extraction.
- Integration: portal → API gateway → origination → (document AI, credit model, core banking booking, CRM events).
- Disposition: legacy monolith = **Retire** after plateau T1 (it realises the intake service only in the baseline).

## Step 5: Technology

EU-region cloud landing zone with managed Kubernetes, feature store, model registry (credit-model v3.2 artifact), an LLM API within the EU data boundary, secrets and key management, SIEM and AI observability; core banking stays in the on-premise data centre. RTO 4 h and RPO 15 min for origination.

## Step 6: Security and compliance

Zero Trust requirement realised by the identity provider (customer and workforce SSO, MFA) and the API gateway; PII redaction guardrail; secrets in a vault; logs to the SIEM. Threat model includes prompt injection through uploaded documents (OWASP LLM01) and model inversion. Control mapping: GDPR (lawful basis, DPIA), EU AI Act high-risk obligations (risk management, data governance, logging, human oversight, accuracy), consumer credit rules.

## Step 7: AI overlay

Credit: gradient-boosted model (not an LLM) with reason codes; release gate on AUC, calibration and fairness thresholds by the validation and monitoring service; drift and fairness monitoring; underwriter decides declines. Documents: LLM extraction through the gateway with output schema validation, confidence threshold and human verification below it. Kill switch: route to manual processing.

## Step 8: Transition

Plateaus: Baseline → **T1 (+6 months)**: SaaS origination and document AI with human verification (monolith still serves legacy products) → **Target (+15 months)**: ML credit recommendation with the underwriter deciding; monolith retired. Work packages: WP1 API gateway, identity and core banking integration → WP2 SaaS origination and document AI → WP3 credit model, feature store and validation, and retire the monolith. Change: underwriters have high impact on roles and decision authority; the ADKAR plan focuses on Desire (trust in reason codes) and Knowledge (when to override).

## Step 9: Governance

Tier-1 review at the ARB with model risk and the DPO; ADRs: buy SaaS origination; GBM over LLM for credit; gateway reuse; human decision on declines. Architecture contract AI clauses. KPIs: time to decision, abandonment, override rate, fairness gap, cost per application. 90-day post-go-live check.

## Step 10: Model and views

65 elements, 100 relationships, 0 errors, 0 warnings, 0 completeness gaps. Views generated: a custom *Credit decision AI* view for the model risk committee, plus Motivation, Strategy and capability, Business process cooperation, Information structure, Application cooperation, Technology and deployment, Layered, AI system, Security and compliance, and Implementation and migration. The generated `model.xml` validates against the Open Group ArchiMate 3.1 exchange schema and imports into Archi with all 11 diagrams.

Lessons the example shows:
- Use the simplest AI that fits: the credit decision uses classic ML with explanations, not an LLM.
- Model the HITL role, evaluation and guardrails explicitly; the builder checks for them.
- Retire the monolith only once the plateau that replaces it is stable.
