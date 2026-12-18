# Worked Example: NorthStar Insurance (fictional)

## Part 1: Course case

**Context:** fictional property and casualty insurer: 9,000 staff, 4 countries, 14 policy and claims systems.

**Challenge:** 23% duplicate customers, 10-day month-end reporting, no shared KPI definitions, IFRS 17 deadline.

**Approach (18-month programme):**

| Months | Theme | Artefacts |
|---|---|---|
| 1–6 | Govern and model | Council, owners and stewards; conceptual model of 6 domains; DQ scorecard |
| 4–12 | Master and platform | Coexistence customer MDM; lakehouse with bronze, silver and gold layers |
| 10–18 | Catalog and products | Catalog with glossary and lineage; Claims and Policy data products |

**Outcomes after 18 months (illustrative):** duplicate customers 23% → 2%; month-end reporting 10 days → 1 day; 85% of critical data with owners; US$4.1M annual savings.

**Lessons learned:** start with one painful KPI; business owners before tools; automate quality checks in pipelines.

## Part 2: AI extension (illustrating this skill)

In month 12, NorthStar wants two AI use cases: (a) a **claims-handler copilot** using RAG over policy wordings and claims guidelines, and (b) a **claims fraud model** trained on 6 years of claims.

AI data readiness (abridged):

| Check | Copilot corpus | Fraud training data |
|---|---|---|
| Owner approval | Claims owner approved | Claims owner approved; Financial Crime co-owner |
| Lawful basis / purpose | Internal documents; no personal data | Fraud prevention is a compatible purpose; DPIA completed |
| Quality | 30% of wordings were superseded versions | Duplicate customers fixed by MDM; 4% missing outcome labels |
| Representativeness | n/a | Country D under-represented (6% of rows vs 15% of claims) |
| Labels | n/a | "Confirmed fraud" labels audited; 3% label errors found |
| Train/eval separation | Question set for retrieval evaluation | Time-based split; evaluation set held out |
| Access control | Wordings public internally; guidelines restricted to handlers, so permissions carried into the index | Restricted to the data science workspace |
| Deletion path | Re-index on document change | Pseudonymised training snapshot; retention 7 years |
| **Verdict** | **Not ready** until superseded wordings are removed (quality far below target means stale answers) | **Ready with conditions**: fix labels, rebalance and plan deletion before training |

Architecture decisions: corpus built from gold "policy wording" data product with version metadata; vector index rebuilt on change events; fraud features in a feature store keyed on golden customer ID; model outputs written back with provenance ("AI score v3, not reviewed") and humans deciding referrals.

## Self-check answers

**Q1. CRM and billing disagree on customer addresses. Which MDM style would you start with?** Start low-impact (**registry**, or **consolidation** if reporting needs it) to see and measure the conflict; because operations need correct addresses, move to **coexistence** so the golden address syncs back to CRM and billing. See `mdm.md` §5.

**Q2. "One customer, three IDs" breaks which data quality dimension?** **Uniqueness** (duplicate records for one real-world entity). It usually shows up as **consistency** problems too, because the copies disagree.

**Q3. Raw clickstream and finance reports on one platform?** A **lakehouse** (medallion: raw in bronze, curated finance tables in gold).

**Q4. Two things that must exist before adopting data mesh?** A **self-serve data platform** and **federated governance with standards enforced as code**, plus domains with data skills at maturity 3+ (the decision rule asks for 3+ such domains).
