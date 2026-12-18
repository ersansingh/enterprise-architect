# Master Data Management and the Single Source of Truth

## 1. How a golden record is built

| Step | Action |
|---|---|
| 1 Ingest | Collect records from CRM, ERP and web |
| 2 Standardise | Clean formats and validate addresses |
| 3 Match | Rules and fuzzy logic find duplicates |
| 4 Merge | Survivorship rules keep the best values |
| 5 Publish | Share the golden record via hub and APIs |

**Survivorship rules** decide which value wins per attribute: most trusted source (e.g. billing for address), most recent, most complete, or verified (e.g. postal-validated). Write them as owner-approved rules, not code-only decisions.

**Matching:** deterministic rules (exact IDs, normalised email) first; probabilistic or ML-based fuzzy matching for names and addresses, with thresholds: auto-merge above a high score, steward review in the grey zone, no match below. Measure precision and recall of matching on a labelled sample. A false merge (two people into one) is usually worse than a missed duplicate, especially for privacy.

## 2. Four MDM implementation styles

Styles run from least to most control and effort (Gartner's MDM implementation styles).

| Style | How it works | Best when |
|---|---|---|
| Registry | Hub indexes matched IDs; data stays in sources | Quick, low-impact unified view |
| Consolidation | Hub copies and cleans data into a golden record | Analytics and reporting come first |
| Coexistence | Golden record syncs back to source systems | Gradual migration over time |
| Centralised | Hub is the system of entry and record | Strict control; highest effort |

Selection questions:
1. Is the main need a cross-reference view, without changing sources? → Registry.
2. Is the main need clean data for analytics, reporting and AI training? → Consolidation.
3. Must operational systems use the corrected values, with sources still in use? → Coexistence.
4. Must all creation and change go through one governed hub? → Centralised.

Styles often evolve: registry or consolidation first to prove value and measure duplicates, then coexistence when operations need the fix.

## 3. Pitfall

**MDM as an IT project with no business owner.** **Fix:** name business data owners and fund MDM by outcomes (e.g. duplicate rate 23% → 2%; returned-mail cost; KYC rework; better model features).

## 4. MDM and AI

- Clean entities make better features (customer tenure, product hierarchy) and better retrieval (a single customer view for service copilots).
- ML-based matching can raise match rates; treat the matching model as an AI system: evaluate it on labelled pairs, keep steward review for the grey zone, log decisions, and re-evaluate after source changes.
- Golden-record IDs give AI systems a stable key for lineage, consent and erasure: one ID to find everything a model or index holds about a person.

## 5. Self-check answer: Q1

**CRM and billing disagree on customer addresses. Which MDM style would you start with?**
If the first need is to see and measure the conflict with low impact, start with **registry** (or **consolidation** if reporting needs clean addresses). Because operational systems keep sending mail and invoices to wrong addresses, plan to move to **coexistence**: build a golden address with survivorship (for example, postal-verified, then most recent from billing) and sync it back to CRM and billing. NorthStar used coexistence for customer MDM. Centralised is rarely the starting point: it is the most control, but also the most effort and disruption.
