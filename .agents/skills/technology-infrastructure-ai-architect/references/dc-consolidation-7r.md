# Data-Centre Consolidation and Migration (7R)

Consolidation is a **portfolio decision first and a technical move second**.

## Contents
1. The five steps
2. The 7 Rs and how to choose
3. Decision rules (what the script applies)
4. Move groups and waves
5. Migration factory and cut-over
6. TCO and the business case
7. AI workloads in a migration
8. Pitfalls

---

## 1. The five steps

| Step | Activities | Outputs |
|---|---|---|
| **1 · Discover** | CMDB reconciliation plus an automated discovery scan (agents or network flow analysis) for 4–8 weeks to catch monthly jobs; interview app owners. | App inventory with owner, users, hosting, cost, criticality; **dependency map** (who talks to whom, how often, how latency-sensitive). |
| **2 · Assess** | One 7R decision per application; TCO per app; risk and compliance check. | 7R register with reasons; business case. |
| **3 · Plan waves** | Group tightly coupled apps into move groups; sequence waves; write runbooks; agree a cut-over calendar with the business (avoid peak periods, freezes). | Wave plan, runbooks, cut-over calendar, rollback plans. |
| **4 · Migrate** | **Pilot wave first** (low criticality, representative), learn, then scale through a migration factory. | Migrated apps, lessons log, updated runbooks. |
| **5 · Exit and optimise** | Right-size after 30–60 days of real usage, decommission source hardware, cancel contracts, **end the lease**. | Closed facility, savings realised, FinOps baseline. |

## 2. The 7 Rs and how to choose

| R | Meaning | When | Benefit / effort |
|---|---|---|---|
| **Retire** | Switch it off. | No users, or a duplicate. | Pure saving; do first. |
| **Retain** | Leave it where it is for now. | Not ready, recently invested, or blocked (licence, hardware coupling); revisit later. | No change; must be in the exit plan if the facility closes. |
| **Rehost** | Lift and shift as-is. | Deadline pressure; low change appetite. | Fastest, least benefit; costs can rise if not right-sized. |
| **Relocate** | Move a VMware estate unchanged to cloud VMware (e.g. VMware services on a hyperscaler). | Large VMware estate, hard deadline. | Very fast; same licences and skills; little modernisation. |
| **Replatform** | Small changes, e.g. managed database or containers. | OS/DB end-of-life; operations burden. | Moderate effort, real operational gains. |
| **Repurchase** | Replace with SaaS (e.g. on-prem CRM → SaaS CRM). | Commodity capability; good SaaS exists. | Removes the app from your estate; data migration and process change. |
| **Refactor** | Re-architect cloud-native. | Strategic, differentiating, needs scale or speed of change, and value justifies the cost. | Highest effort and highest long-term benefit. |

**Order of work: retire, then retain, then the rest.** Retiring is pure saving and shrinks everything after it. In the Kestrel case 18% of apps were simply switched off.

## 3. Decision rules (what the script applies)

`scripts/tech_assess.py` `portfolio` section suggests one R per app, in this order (first match wins). An explicit `decision` in the input overrides it; the report then shows it as GIVEN.

1. `active_users == 0` or `duplicate_of` set → **Retire**
2. `recently_invested`, `not_ready`, or hosting is `mainframe` without a modernisation plan → **Retain**
3. `saas_alternative` and `business_value <= 3` (commodity) → **Repurchase**
4. `business_value >= 4` and (`needs_scale` or `change_frequency == "high"`) → **Refactor**
5. hosting is `vmware` and the deadline is ≤ 12 months → **Relocate**
6. `os_or_db_eol` or `managed_db_candidate` → **Replatform**
7. otherwise → **Rehost**

Treat suggestions as a starting point for the app-owner conversation, not a verdict.

## 4. Move groups and waves

- **Move group**: apps that must move together because they talk often or latency-sensitively. In the input, `dependencies` are treated as tight (grouped); `loose_dependencies` (async, batch, API over the WAN) are not.
- **Wave 0** = retirements (decommission, archive data per retention).
- **Wave 1 = pilot**: a small, low-criticality, representative move group. Its purpose is learning, not volume.
- Later waves: remaining groups ordered by risk (criticality and complexity) from low to high, packed up to a capacity per wave (default 10 apps). A group larger than the capacity gets its own wave.
- **Warnings the script raises**: an app depending on a retired app (remove the dependency first); a migrating app with a tight dependency on a retained app (needs hybrid connectivity and latency testing, or rethink one of the decisions).

## 5. Migration factory and cut-over

- **Factory**: standard runbook templates per R, automation (replication tools, IaC landing zones, image pipelines), a cut-over team, a wave cadence (e.g. every 3–4 weeks), and a lessons loop after every wave.
- **Runbook per move group**: pre-checks, data sync method and lag, freeze window, cut-over steps with owners and times, smoke tests, go/no-go criteria, **rollback steps and the point of no return**, hypercare period.
- **Landing zone first**: nothing migrates into an account/subscription that is not under the control plane (identity, policy, logging, cost tags).
- **Data**: large data sets move first (offline transfer appliances or sustained replication) so cut-over only syncs deltas.

## 6. TCO and the business case

Per app and per wave: current run cost (hardware depreciation, facilities/power, licences, support, staff) vs target run cost (cloud consumption at right-size, licences, managed-service fees, operations) plus one-off migration cost and dual-running during the transition. Include the cost of **not** moving (hardware refresh, lease extension penalties). Show savings by R; retirements are usually the fastest payback.

Mark every price as "verify current pricing"; use the provider's calculators and actual bills, not list prices from memory.

## 7. AI workloads in a migration

- **GPU workloads**: check GPU type and quota availability in the target region before choosing the wave; reserve capacity ahead of cut-over.
- **Training data and feature stores**: move compute to the data, or move the data once in bulk; do not train across a WAN.
- **Model artefacts and registries**: migrate the registry with lineage; re-run the evaluation suite on the target platform before switching traffic (numerical differences across hardware and library versions happen).
- **Vector indexes**: usually rebuild from source rather than copy, and verify retrieval quality on the golden set.
- **On-prem inference with data residency constraints**: often **Retain** or **Replatform** to a private GPU platform rather than Rehost to a foreign region.
- **Embedded AI in SaaS (Repurchase)**: register it in the AI register; check data-use terms and residency.

## 8. Pitfalls

| Anti-pattern | Fix |
|---|---|
| Lift-and-shift everything: costs rise and nothing improves. | Decide a 7R path per app; retire and right-size before moving. |
| Migrating without a dependency map. | Discovery scan long enough to catch periodic jobs; move groups from the map. |
| Big-bang cut-over. | Pilot wave, then a factory with small waves and rollback plans. |
| Forgetting Retain apps when the facility closes. | Every Retain has a destination and date in the exit plan. |
| Not ending the contracts. | Exit step owns decommission, data destruction certificates and contract termination. |
