# Legacy Modernisation: Choosing the Right R

Decide per application, never one strategy for the whole estate.

## 1. Decision tree

```mermaid
flowchart TD
  Q1{Is the application still needed?} -- No --> RET[Retire]
  Q1 -- Yes --> Q2{Can a SaaS product meet the need?}
  Q2 -- Yes --> REP[Repurchase]
  Q2 -- No --> Q3{Need speed with minimal change?}
  Q3 -- Yes --> REH[Rehost]
  Q3 -- No --> Q4{Will small platform changes add value?}
  Q4 -- Yes --> REPL[Replatform]
  Q4 -- No --> REF[Refactor / re-architect to cloud-native]
  Q1 -. Not ready yet? .-> RETAIN[Retain and revisit]
```

## 2. Options

| Option | What changes | Effort |
|---|---|---|
| Retire | Switch off; archive the data | Low |
| Retain | Keep as-is; review next cycle | None |
| Rehost | Lift-and-shift to cloud VMs; no code change | Low |
| Replatform | Small tweaks: managed DB, containers | Medium |
| Repurchase | Replace with SaaS; migrate the data | Medium |
| Refactor | Re-architect into cloud-native services | High |

Effort, cost and risk rise from Retire to Refactor, and so does long-term agility. (Relocate is a seventh R in some models, moving hypervisor-level workloads such as VMware to cloud unchanged; treat it like Rehost.)

Inputs that inform the tree: business value and capability fit (from TIME), technical condition and debt, support status, compliance and data residency, licence constraints, dependencies, skills, and cloud cost fit (steady-state vs elastic load).

## 3. Migration waves

Group applications into waves by dependency cluster (move what talks to each other together), risk (start with low-risk, learn), and business calendar (avoid peak seasons). **Wave readiness checklist:** data migration rehearsed and reconciled; cutover plan with a go/no-go; tested rollback; integrations and identity verified; performance baseline; support and hypercare staffed; users ready (change readiness gate); for AI-dependent apps, retrieval indexes and feature pipelines rebuilt and re-evaluated in the new environment.

## 4. Self-check Q1: "A CFO wants all 200 apps in the cloud within 12 months."

Propose a **6R/7R assessment per application** instead of a blanket lift-and-shift: retire what is no longer needed first (often 10–20%), repurchase where SaaS fits, rehost only where it fits (speed, little change), replatform or refactor the differentiating apps over longer horizons, and retain what isn't ready. Sequence it into migration waves and plateaus with a cloud landing zone first. Why: lift-and-shift everything tends to move the cost and debt to the cloud and then reveal a higher cloud bill; a mixed approach delivers run-cost savings earlier (retirements), lowers risk, and gives a realistic timeline. Offer a 12-month plateau commitment (e.g. landing zone, retirements and waves 1–3) with business-case KPIs, not "all 200".

## 5. AI-assisted modernisation

Generative AI can speed up modernisation, but treat it as an engineering aid with controls:

| Use | Value | Controls |
|---|---|---|
| Code comprehension of legacy (COBOL, PL/I, old Java) | Documentation, dependency maps, business rule extraction for systems few people understand | SMEs validate extracted rules; keep source code in approved environments; check provider data terms |
| Code translation / refactoring assistance | Faster refactor and replatform | Characterisation (golden-master) tests before translation; equivalence testing; code review; no unreviewed AI code to production |
| Test generation | Higher coverage before change | Review generated tests; measure mutation or coverage |
| Data migration mapping | Faster source-to-target mapping | Reconciliation and steward sign-off |
| Discovery of app inventory and dependencies | Better disposition decisions | Cross-check with CMDB and network flows |

Measure AI-assisted modernisation: velocity, defect escape rate, test coverage, and equivalence failures. Don't assume a "translate all COBOL to Java" approach is cheaper; it often yields unidiomatic code ("JOBOL"). Choose the R first, then use AI to accelerate it.

## 6. AI-specific dispositions

| Situation | Disposition |
|---|---|
| Duplicate AI pilots doing the same job | Retire, consolidate onto a shared service on the AI platform |
| Custom AI where a mature SaaS or platform AI feature now exists | Repurchase (check data terms, evaluation, exit) |
| Model calls embedded directly in apps | Replatform behind the LLM gateway; add evaluation and guardrails |
| Rule engines with brittle logic where ML/LLM adds value | Refactor with evaluation baseline vs the rules; keep rules as guardrails |
| Legacy ML models without monitoring | Replatform onto MLOps (registry, monitoring) or retire |
