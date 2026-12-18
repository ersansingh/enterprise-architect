# Metadata Management and Data Catalogs

A data catalog is a library catalogue for data: search, understand, trust, request access.

## 1. Three kinds of metadata

| Kind | Content | Example |
|---|---|---|
| Business | Glossary terms, definitions, owners and KPIs | "Active customer" = bought in the last 12 months |
| Technical | Schemas, columns, data types and lineage | customer_t.email VARCHAR(255), lineage CRM → silver → gold |
| Operational | Job runs, freshness, row counts, quality scores and usage | Last load 06:00, 99.2% valid, 340 queries/week |

AI metadata (add): dataset datasheets (purpose, collection, composition, labelling, known limitations), permitted AI uses, training-eligible flag, consent basis, model and AI system lineage (which models trained on or ground on this dataset), evaluation set versions, embedding model and chunking parameters for vector indexes.

## 2. Catalog implementation roadmap (indicative)

| Stage | Timing | Activities |
|---|---|---|
| 1 Scope | Weeks 0–4 | Pick 2–3 priority domains and the business questions they answer |
| 2 Select and connect | Weeks 4–10 | Choose a tool (Collibra, Alation, Purview, DataHub); scan top sources |
| 3 Curate | Weeks 8–16 | Stewards define glossary terms and certify key datasets |
| 4 Automate | Weeks 12–24 | Harvest lineage and quality scores from pipelines automatically |
| 5 Adopt and measure | Ongoing | Embed search in daily tools; track usage and coverage KPIs |

AI uses of the catalog: AI teams find certified, training-eligible data; risk teams see which AI systems use personal data; erasure and incident response follow lineage to models and indexes. AI can also help curate the catalog (see `ai-data-practices.md` §9).

## 3. Catalog entry: definition of done

- [ ] Owner and steward named
- [ ] Business description and glossary terms linked
- [ ] Classification and personal-data flags set
- [ ] Quality score published (automated)
- [ ] Lineage upstream and downstream (including reports, models, indexes)
- [ ] Freshness and SLA shown
- [ ] Access request route defined
- [ ] Certified status (yes / no / deprecated)
- [ ] For AI-relevant data: permitted AI uses, training-eligible flag, datasheet

## 4. Glossary term template

| Field | Example |
|---|---|
| Term | Active customer |
| Definition | A customer who bought in the last 12 months |
| Owner | Head of Customer |
| Calculation / rule | max(order_date) ≥ today − 365 days |
| Related terms | Customer, Lapsed customer |
| CDEs | customer_id, order_date |
| Used in | Retention KPI; churn model features |

## 5. Pitfall

**Data swamp**: a lake with no owners or metadata. **Fix:** catalog every dataset with owner, definition and quality score; nothing reaches silver/gold without a catalog entry.
