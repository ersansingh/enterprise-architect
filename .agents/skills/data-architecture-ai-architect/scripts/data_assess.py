#!/usr/bin/env python3
"""Data architecture assessor: quality, maturity, mesh rule, platform, MDM, catalog, AI data readiness.

Standard library only.

Usage:
    python scripts/data_assess.py --example > data-input.json
    python scripts/data_assess.py data-input.json          # markdown report
    python scripts/data_assess.py data-input.json --json   # machine-readable

Each section runs only when its key is present: quality, maturity, mesh, platform,
mdm, catalog, ai_datasets. Rules mirror references/*.md and are a starting point
for judgement, not a verdict.
"""
import argparse
import json
import sys

LOWER_IS_BETTER = {"timeliness", "uniqueness", "duplicate_rate", "leakage", "reindex_lag"}
MATURITY_STATEMENTS = [
    ("owners", "Critical data has named owners and stewards"),
    ("quality_measured", "Quality is measured against agreed targets"),
    ("golden_record", "One golden record exists for customer and product"),
    ("catalog_findability", "Analysts find trusted data in minutes via the catalog"),
    ("platform_criteria", "Platform choices follow written decision criteria"),
]
LEVELS = {1: "Initial: ad hoc; data fixed by heroics",
          2: "Repeatable: some owners; project-level rules",
          3: "Defined: enterprise policies, glossary, MDM (typical target)",
          4: "Managed: quality measured against KPIs",
          5: "Optimised: automated; data run as products"}

MDM_STYLES = {
    "view": ("Registry", "Hub indexes matched IDs; data stays in sources - quick, low-impact unified view"),
    "analytics": ("Consolidation", "Hub copies and cleans data into a golden record - analytics, reporting and AI training first"),
    "operational_sync": ("Coexistence", "Golden record syncs back to source systems - gradual migration over time"),
    "central_control": ("Centralised", "Hub is the system of entry and record - strict control; highest effort"),
}

AI_BLOCKING = {
    "owner_approved": "owner has not approved this AI use",
    "lawful_basis": "no documented lawful basis / compatible purpose",
    "residency_cleared": "provider/region not cleared for this data",
}
AI_CONDITIONS = {
    "classified": "classification / personal-data flags not set",
    "representativeness_checked": "representativeness not assessed",
    "labels_quality_checked": "label quality not checked",
    "versioned": "dataset not versioned",
    "eval_separated": "evaluation set not separated / leakage unchecked",
    "lineage_recorded": "lineage to model/index not recorded",
    "retention_set": "retention not set",
    "deletion_propagates": "deletion does not propagate to features/embeddings/indexes",
}

EXAMPLE = {
    "organisation": {"name": "NorthStar Insurance (fictional)"},
    "quality": [
        {"cde": "customer.email", "domain": "Customer", "dimension": "completeness", "value": 96.5, "target": 98},
        {"cde": "customer.address", "domain": "Customer", "dimension": "accuracy", "value": 95.4, "target": 95},
        {"cde": "customer.id", "domain": "Customer", "dimension": "uniqueness", "value": 2.0, "target": 1},
        {"cde": "claim.status", "domain": "Claims", "dimension": "validity", "value": 99.6, "target": 99},
        {"cde": "claim.paid_amount", "domain": "Claims", "dimension": "timeliness", "value": 6, "target": 4},
        {"cde": "fraud_training.label", "domain": "Claims", "dimension": "label_quality", "value": 97, "target": 98},
    ],
    "maturity": {"owners": 4, "quality_measured": 3, "golden_record": 3, "catalog_findability": 2,
                 "platform_criteria": 3},
    "mesh": {"self_serve_platform": False, "federated_governance": True,
             "domains": [{"name": "Claims", "maturity": 3, "data_skills": True},
                         {"name": "Policy", "maturity": 3, "data_skills": True},
                         {"name": "Customer", "maturity": 2, "data_skills": True},
                         {"name": "Finance", "maturity": 3, "data_skills": False}]},
    "platform": {"workloads": {"regulatory_bi": True, "raw_semi_structured": True, "ml_ai": True,
                               "unstructured_rag": True, "low_cost_archive": False}},
    "mdm": {"primary_need": "operational_sync", "entities": ["customer"]},
    "catalog": [
        {"dataset": "gold.claims_settled_daily", "owner": "Head of Claims", "definition": True,
         "quality_score": 97, "lineage": True, "classification": "internal"},
        {"dataset": "silver.customer", "owner": "Head of Customer", "definition": True,
         "quality_score": 93, "lineage": True, "classification": "confidential-personal"},
        {"dataset": "bronze.web_clickstream", "owner": None, "definition": False,
         "quality_score": None, "lineage": False, "classification": None},
    ],
    "ai_datasets": [
        {"name": "Policy wording corpus", "use_case": "Claims copilot (RAG)", "usage": "retrieval",
         "owner_approved": True, "lawful_basis": True, "residency_cleared": True, "classified": True,
         "access_control_propagated": True, "versioned": True, "eval_separated": True,
         "lineage_recorded": True, "retention_set": True, "deletion_propagates": True,
         "quality_score": 70, "quality_target": 95, "notes": "30% superseded versions"},
        {"name": "Claims fraud training set", "use_case": "Fraud model", "usage": "training",
         "owner_approved": True, "lawful_basis": True, "residency_cleared": True, "classified": True,
         "representativeness_checked": True, "labels_quality_checked": False, "versioned": True,
         "eval_separated": True, "lineage_recorded": True, "retention_set": True,
         "deletion_propagates": False, "quality_score": 96, "quality_target": 98},
        {"name": "Shared drive 'Claims-Misc'", "use_case": "Claims copilot (RAG)", "usage": "retrieval",
         "owner_approved": False, "lawful_basis": None, "residency_cleared": True,
         "access_control_propagated": False},
    ],
}


def quality(rules):
    rows, by_domain = [], {}
    for r in rules:
        dim = str(r.get("dimension", "")).lower()
        v, t = r.get("value"), r.get("target")
        if v is None or t is None:
            ok = None
        elif r.get("lower_is_better", dim in LOWER_IS_BETTER):
            ok = v <= t
        else:
            ok = v >= t
        rows.append({**r, "pass": ok})
        d = by_domain.setdefault(r.get("domain", "(none)"), [0, 0])
        if ok is not None:
            d[1] += 1
            d[0] += int(ok)
    scores = {k: round(100 * p / n, 1) if n else None for k, (p, n) in by_domain.items()}
    return {"rules": rows, "domain_pass_rate": scores}


def maturity(m):
    vals = {k: m[k] for k, _ in MATURITY_STATEMENTS if isinstance(m.get(k), (int, float))}
    if not vals:
        return None
    mean = round(sum(vals.values()) / len(vals), 2)
    level = max(1, min(5, int(mean)))
    weakest = sorted(vals.items(), key=lambda kv: kv[1])[:2]
    return {"mean": mean, "level": level, "description": LEVELS[level],
            "weakest": [(dict(MATURITY_STATEMENTS)[k], v) for k, v in weakest],
            "missing": [s for k, s in MATURITY_STATEMENTS if k not in vals]}


def mesh(m):
    qualifying = [d["name"] for d in m.get("domains", []) if (d.get("maturity") or 0) >= 3 and d.get("data_skills")]
    platform = bool(m.get("self_serve_platform"))
    gov = bool(m.get("federated_governance"))
    ok = len(qualifying) >= 3 and platform
    reasons = []
    if len(qualifying) < 3:
        reasons.append(f"only {len(qualifying)} domain(s) at maturity >= 3 with data skills (need 3+)")
    if not platform:
        reasons.append("no self-serve data platform")
    if not gov:
        reasons.append("no federated governance enforced as code")
    return {"recommend_mesh": ok and gov, "qualifying_domains": qualifying, "blockers": reasons,
            "advice": ("Mesh is viable: scale domain data products on the platform with computational governance."
                       if ok and gov else
                       "Not yet: centralise the platform, build governance as code, and federate ownership "
                       "domain by domain. Avoid mesh by rebranding.")}


def platform(p):
    w = p.get("workloads", {})
    needs_bi, needs_raw = w.get("regulatory_bi"), w.get("raw_semi_structured") or w.get("unstructured_rag")
    needs_ai = w.get("ml_ai") or w.get("unstructured_rag")
    if needs_bi and (needs_raw or needs_ai):
        rec = "Lakehouse (medallion: bronze raw, silver conformed, gold certified) - BI and AI on one copy of data"
    elif needs_bi:
        rec = "Data warehouse (schema on write) for trusted BI and regulatory reporting"
    elif needs_raw or needs_ai or w.get("low_cost_archive"):
        rec = "Data lake on object storage (schema on read) - govern with catalog to avoid a swamp; consider lakehouse as BI needs grow"
    else:
        rec = "Insufficient workload information"
    notes = []
    if w.get("unstructured_rag"):
        notes.append("RAG: build vector indexes from governed silver/gold content with source access controls and lineage")
    if w.get("ml_ai"):
        notes.append("ML: feature tables and versioned training/eval sets in gold; consider a feature store")
    if needs_bi and (needs_raw or needs_ai):
        notes.append("Lakehouse risk: newer skills and maturing tooling - plan training")
    return {"recommendation": rec, "notes": notes}


def mdm(m):
    need = m.get("primary_need")
    style = MDM_STYLES.get(need)
    if not style:
        return {"error": f"primary_need must be one of {sorted(MDM_STYLES)}"}
    out = {"style": style[0], "why": style[1], "entities": m.get("entities", [])}
    if need in ("operational_sync", "central_control"):
        out["path"] = "Consider starting with registry/consolidation to measure duplicates, then move to " + style[0]
    out["reminder"] = "Name a business owner; fund by outcomes (e.g. duplicate rate, rework avoided)"
    return out


def catalog(ds):
    n = len(ds)
    if not n:
        return None
    def pct(f):
        return round(100 * sum(1 for d in ds if f(d)) / n, 1)
    dod = [d["dataset"] for d in ds if not (d.get("owner") and d.get("definition") and d.get("quality_score")
                                              is not None and d.get("lineage") and d.get("classification"))]
    return {"datasets": n, "pct_owner": pct(lambda d: d.get("owner")),
            "pct_definition": pct(lambda d: d.get("definition")),
            "pct_quality_score": pct(lambda d: d.get("quality_score") is not None),
            "pct_lineage": pct(lambda d: d.get("lineage")),
            "pct_classified": pct(lambda d: d.get("classification")),
            "not_done": dod}


def ai_readiness(datasets):
    out = []
    for d in datasets:
        blockers = [msg for k, msg in AI_BLOCKING.items() if not d.get(k)]
        if d.get("usage") == "retrieval" and not d.get("access_control_propagated"):
            blockers.append("source access controls not carried into the retrieval index")
        qs, qt = d.get("quality_score"), d.get("quality_target")
        conditions = []
        for k, msg in AI_CONDITIONS.items():
            if k in ("representativeness_checked", "labels_quality_checked") and d.get("usage") != "training":
                continue
            if k == "eval_separated" and d.get("usage") not in ("training", "evaluation"):
                continue
            if not d.get(k):
                conditions.append(msg)
        if qs is None:
            conditions.append("quality not measured")
        elif qt is not None and qs < qt:
            (blockers if qs < 0.8 * qt else conditions).append(f"quality {qs} below target {qt}")
        verdict = "Not ready" if blockers else ("Ready with conditions" if conditions else "Ready")
        out.append({"name": d.get("name"), "use_case": d.get("use_case"), "usage": d.get("usage"),
                    "verdict": verdict, "blockers": blockers, "conditions": conditions, "notes": d.get("notes")})
    return out


def analyse(d):
    r = {"organisation": d.get("organisation", {})}
    if d.get("quality"):
        r["quality"] = quality(d["quality"])
    if d.get("maturity"):
        r["maturity"] = maturity(d["maturity"])
    if d.get("mesh"):
        r["mesh"] = mesh(d["mesh"])
    if d.get("platform"):
        r["platform"] = platform(d["platform"])
    if d.get("mdm"):
        r["mdm"] = mdm(d["mdm"])
    if d.get("catalog"):
        r["catalog"] = catalog(d["catalog"])
    if d.get("ai_datasets"):
        r["ai_readiness"] = ai_readiness(d["ai_datasets"])
    return r


def render_md(r):
    L = [f"# Data Architecture Assessment: {r['organisation'].get('name', 'Organisation')}\n"]
    q = r.get("quality")
    if q:
        L.append("## Data quality vs targets")
        L.append("| Domain | CDE | Dimension | Value | Target | Result |\n|---|---|---|---|---|---|")
        for x in q["rules"]:
            res = {True: "pass", False: "**FAIL**", None: "not measured"}[x["pass"]]
            L.append(f"| {x.get('domain')} | {x.get('cde')} | {x.get('dimension')} | {x.get('value')} | "
                     f"{x.get('target')} | {res} |")
        L.append("\nRule pass rate by domain: " + ", ".join(f"{k} {v}%" for k, v in q["domain_pass_rate"].items()))
    m = r.get("maturity")
    if m:
        L.append(f"\n## Data management maturity: {m['mean']} / 5 (Level {m['level']})")
        L.append(m["description"])
        L.append("\nWeakest: " + "; ".join(f"{s} ({v})" for s, v in m["weakest"]))
        if m["missing"]:
            L.append("Not scored: " + "; ".join(m["missing"]))
    me = r.get("mesh")
    if me:
        L.append(f"\n## Data mesh decision: {'consider mesh' if me['recommend_mesh'] else 'not yet'}")
        L.append(f"Qualifying domains: {', '.join(me['qualifying_domains']) or 'none'}")
        L += [f"- Blocker: {b}" for b in me["blockers"]]
        L.append(me["advice"])
    p = r.get("platform")
    if p:
        L.append(f"\n## Platform pattern\n{p['recommendation']}")
        L += [f"- {n}" for n in p["notes"]]
    md = r.get("mdm")
    if md:
        L.append("\n## MDM style")
        if "error" in md:
            L.append(md["error"])
        else:
            L.append(f"**{md['style']}**: {md['why']}")
            if md.get("path"):
                L.append(f"- Path: {md['path']}")
            L.append(f"- {md['reminder']}")
    c = r.get("catalog")
    if c:
        L.append(f"\n## Catalog coverage ({c['datasets']} datasets)")
        L.append(f"Owner {c['pct_owner']}% · definition {c['pct_definition']}% · quality score {c['pct_quality_score']}% "
                 f"· lineage {c['pct_lineage']}% · classified {c['pct_classified']}%")
        if c["not_done"]:
            L.append("Not meeting definition of done: " + ", ".join(c["not_done"]))
    ai = r.get("ai_readiness")
    if ai:
        L.append("\n## AI data readiness")
        L.append("| Dataset | Use case | Usage | Verdict | Blockers | Conditions |\n|---|---|---|---|---|---|")
        for x in ai:
            L.append(f"| {x['name']} | {x['use_case']} | {x['usage']} | **{x['verdict']}** | "
                     f"{'; '.join(x['blockers']) or '-'} | {'; '.join(x['conditions']) or '-'} |")
        L.append("\n_Blockers stop lawful or safe use; conditions need a dated plan. Confirm lawful basis with the DPO._")
    return "\n".join(L) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?")
    p.add_argument("--json", action="store_true")
    p.add_argument("--example", action="store_true")
    a = p.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if a.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not a.input:
        p.error("input JSON required (or use --example)")
    with open(a.input, encoding="utf-8") as fh:
        r = analyse(json.load(fh))
    print(json.dumps(r, indent=2) if a.json else render_md(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
