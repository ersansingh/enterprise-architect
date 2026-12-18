#!/usr/bin/env python3
"""Application portfolio analyser: TIME, 7 Rs, duplicates, debt, AI checks, vendors, maturity.

Standard library only.

Usage:
    python scripts/apm_analyze.py --example > apm-input.json
    python scripts/apm_analyze.py apm-input.json                    # markdown report
    python scripts/apm_analyze.py apm-input.json --csv scored.csv   # + scored inventory
    python scripts/apm_analyze.py apm-input.json --json             # machine-readable

Sections run when their input is present: applications, vendor_evaluation,
maturity_answers. Rules mirror references/*.md; output is a starting point that the
architect agrees with business owners, not a verdict.
"""
import argparse
import csv
import datetime as dt
import json
import sys

HIGH = 3.0  # scores >= HIGH count as high value / good fit

DEBT_RATINGS = [(0.05, "A"), (0.10, "B"), (0.20, "C"), (0.50, "D"), (float("inf"), "E")]

EXAMPLE = {
    "organisation": {"name": "Astra Mutual Insurance (fictional)"},
    "as_of": "2026-12-19",
    "integration_links": 310,
    "applications": [
        {"id": "APP-001", "name": "PolicyCore", "capability": "Policy Admin", "owner": "Head of Policy Ops",
         "annual_cost": 2400000, "support_end": "2027-09-30", "hosting": "on-prem", "pace_layer": "record",
         "integrations": 42, "differentiating": True,
         "value": {"criticality": 5, "users": 5, "revenue_impact": 5},
         "fit": {"supportability": 1, "security": 2, "scalability": 2, "cost": 2},
         "debt": {"fix_days": 900, "build_days": 3000}},
        {"id": "APP-002", "name": "Customer Mobile App", "capability": "Digital Sales", "owner": "CDO",
         "annual_cost": 600000, "support_end": None, "hosting": "paas", "pace_layer": "differentiation",
         "integrations": 6, "value": {"criticality": 4, "users": 5, "revenue_impact": 4},
         "fit": {"supportability": 4, "security": 4, "scalability": 5, "cost": 4},
         "debt": {"fix_days": 120, "build_days": 1500}},
        {"id": "APP-003", "name": "CRM North", "capability": "Customer Mgmt", "owner": "Sales Director",
         "annual_cost": 450000, "support_end": "2026-03-31", "hosting": "on-prem", "pace_layer": "record",
         "integrations": 14, "commodity": True, "value": 2, "fit": 2},
        {"id": "APP-004", "name": "CRM Cloud", "capability": "Customer Mgmt", "owner": "Sales Director",
         "annual_cost": 700000, "hosting": "saas", "pace_layer": "record", "integrations": 9, "commodity": True,
         "value": 4, "fit": 4},
        {"id": "APP-005", "name": "Leave Request Tool", "capability": "Workforce", "owner": None,
         "annual_cost": 40000, "hosting": "on-prem", "pace_layer": "record", "integrations": 1,
         "value": 2, "fit": 4},
        {"id": "AI-001", "name": "Claims Summariser (Claims)", "capability": "Claims Intake",
         "owner": "Head of Claims Ops", "annual_cost": 180000, "hosting": "saas", "pace_layer": "innovation",
         "integrations": 3, "value": 4, "fit": 2,
         "ai": {"type": "bespoke", "provider_model": "provider-x/model-2024", "risk_tier": 1, "eval_status": "stale",
                "data_sent": "personal", "trains_on_our_data": False, "model_deprecation": "2027-04-30",
                "human_oversight": "review all", "via_gateway": False}},
        {"id": "AI-002", "name": "Doc Summariser (Legal)", "capability": "Claims Intake", "owner": "General Counsel",
         "annual_cost": 60000, "hosting": "saas", "pace_layer": "innovation", "integrations": 1,
         "value": 2, "fit": 2,
         "ai": {"type": "ai_saas", "risk_tier": None, "eval_status": "none", "data_sent": "personal",
                "trains_on_our_data": "unknown", "via_gateway": False}},
        {"id": "AI-003", "name": "CRM Copilot (embedded)", "capability": "Customer Mgmt", "owner": "Sales Director",
         "annual_cost": 90000, "hosting": "saas", "pace_layer": "innovation", "integrations": 0,
         "value": 3, "fit": 4,
         "ai": {"type": "embedded", "risk_tier": 3, "eval_status": "none", "data_sent": "personal",
                "trains_on_our_data": False, "via_gateway": False}},
    ],
    "vendor_evaluation": {
        "criteria": {"Functional fit": 25, "Security & compliance": 20, "Integration & APIs": 15,
                     "3-year TCO": 20, "Lock-in & exit terms": 10, "Vendor viability": 10},
        "vendors": {
            "Vendor A": {"Functional fit": 4, "Security & compliance": 5, "Integration & APIs": 3,
                         "3-year TCO": 3, "Lock-in & exit terms": 2, "Vendor viability": 4},
            "Vendor B": {"Functional fit": 3, "Security & compliance": 4, "Integration & APIs": 5,
                         "3-year TCO": 4, "Lock-in & exit terms": 4, "Vendor viability": 3},
        },
    },
    "maturity_answers": {"inventory_with_owners": True, "run_cost_and_support_dates": True,
                         "value_and_fit_scored": False, "funded_retirements": False,
                         "debt_on_roadmap": False, "ai_registered": False},
}

MATURITY_Q = [
    ("inventory_with_owners", "Every application listed with an accountable owner"),
    ("run_cost_and_support_dates", "Annual run cost and support end date known for each app"),
    ("value_and_fit_scored", "Every app scored for business value and technical fit"),
    ("funded_retirements", "Each retirement decision has a funded plan and date"),
    ("debt_on_roadmap", "Technical debt visible in product roadmaps and budgets"),
]
MATURITY_LEVELS = {1: "Ad hoc", 2: "Inventoried", 3: "Assessed", 4: "Managed", 5: "Optimised"}


def _score(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    vals = [x for x in v.values() if isinstance(x, (int, float))]
    return round(sum(vals) / len(vals), 2) if vals else None


def _date(s):
    try:
        return dt.date.fromisoformat(s) if s else None
    except ValueError:
        return None


def time_quadrant(value, fit):
    if value is None or fit is None:
        return None
    if value >= HIGH:
        return "Invest" if fit >= HIGH else "Migrate"
    return "Tolerate" if fit >= HIGH else "Eliminate"


def suggest_r(app, quadrant, dup_best):
    if quadrant == "Invest":
        return "Retain and enhance"
    if quadrant == "Migrate":
        if app.get("commodity"):
            return "Repurchase (SaaS)"
        if app.get("differentiating"):
            return "Refactor / re-architect (Strangler Fig)"
        return "Replatform"
    if quadrant == "Tolerate":
        return "Retain at minimum cost" + ("; consider rehost to cut cost" if app.get("hosting") == "on-prem" else "")
    if quadrant == "Eliminate":
        return f"Consolidate into {dup_best}" if dup_best else "Retire"
    return "Score value and fit first"


def debt(app):
    d = app.get("debt") or {}
    fix, build = d.get("fix_days"), d.get("build_days")
    if not fix or not build:
        return None
    ratio = fix / build
    rating = next(r for limit, r in DEBT_RATINGS if ratio <= limit)
    return {"ratio_pct": round(100 * ratio, 1), "rating": rating, "principal_days": fix}


def ai_flags(app, as_of):
    ai = app.get("ai")
    if not ai:
        return []
    f = []
    tier = ai.get("risk_tier")
    if tier is None:
        f.append("AI: no risk tier")
    if ai.get("eval_status") in (None, "none"):
        f.append("AI: no evaluation")
    elif ai.get("eval_status") == "stale":
        f.append("AI: evaluation stale")
    t = ai.get("trains_on_our_data")
    if t is True:
        f.append("AI: provider trains on our data")
    elif t in (None, "unknown"):
        f.append("AI: training-on-data terms unknown")
    dep = _date(ai.get("model_deprecation"))
    if dep and dep <= as_of + dt.timedelta(days=183):
        f.append(f"AI: model deprecated {dep.isoformat()} (within 6 months)")
    if ai.get("via_gateway") is False and ai.get("type") in ("bespoke", "agent"):
        f.append("AI: direct provider calls (not via LLM gateway)")
    if tier == 1 and ai.get("human_oversight") in (None, "none"):
        f.append("AI: Tier 1 without human oversight")
    if ai.get("data_sent") in ("personal", "special") and tier is None:
        f.append("AI: personal data sent but not risk-tiered")
    return f


def analyse_apps(apps, as_of):
    rows = []
    for a in apps:
        v, fi = _score(a.get("value")), _score(a.get("fit"))
        rows.append({"app": a, "value": v, "fit": fi, "quadrant": time_quadrant(v, fi)})
    # duplicates per capability: best = highest value+fit
    by_cap = {}
    for r in rows:
        cap = r["app"].get("capability")
        if cap:
            by_cap.setdefault(cap, []).append(r)
    dup_best = {}
    duplicates = []
    for cap, rs in by_cap.items():
        non_embedded = [r for r in rs if (r["app"].get("ai") or {}).get("type") != "embedded"]
        if len(non_embedded) > 1:
            best = max(non_embedded, key=lambda r: (r["value"] or 0) + (r["fit"] or 0))
            duplicates.append({"capability": cap, "apps": [r["app"]["name"] for r in non_embedded],
                               "keep_candidate": best["app"]["name"]})
            for r in non_embedded:
                if r is not best:
                    dup_best[r["app"]["id"]] = best["app"]["name"]
    out = []
    for r in rows:
        a = r["app"]
        flags = []
        if not a.get("owner"):
            flags.append("no owner")
        if a.get("annual_cost") is None:
            flags.append("no run cost")
        se = _date(a.get("support_end"))
        if se and se < as_of:
            flags.append("out of support")
        elif se and se <= as_of + dt.timedelta(days=365):
            flags.append("support ends within 12 months")
        if (a.get("integrations") or 0) > 10:
            flags.append("integration hotspot")
        if r["quadrant"] is None:
            flags.append("not scored")
        flags += ai_flags(a, as_of)
        q = r["quadrant"]
        dup = dup_best.get(a.get("id"))
        disposition = suggest_r(a, q, dup if q == "Eliminate" else None)
        if dup and q != "Eliminate":
            disposition += f"; duplicate capability: consolidate with {dup}"
        if a.get("ai"):
            if q == "Migrate":
                disposition = ("Replatform behind the LLM gateway; refactor to add evaluation and guardrails"
                               if not a.get("commodity") else "Repurchase under enterprise AI terms")
            elif q == "Eliminate":
                disposition += "; delete provider-held data, prompts and indexes"
        out.append({"id": a.get("id"), "name": a.get("name"), "capability": a.get("capability"),
                    "owner": a.get("owner"), "annual_cost": a.get("annual_cost"), "value": r["value"],
                    "fit": r["fit"], "quadrant": q, "disposition": disposition, "debt": debt(a),
                    "ai_type": (a.get("ai") or {}).get("type"), "flags": flags})
    return out, duplicates


def summarise(rows, apps, links):
    n = len(rows)
    cost = sum(r["annual_cost"] or 0 for r in rows)
    by_q = {}
    for r in rows:
        q = r["quadrant"] or "Unscored"
        s = by_q.setdefault(q, {"count": 0, "cost": 0})
        s["count"] += 1
        s["cost"] += r["annual_cost"] or 0
    elim_cost = by_q.get("Eliminate", {}).get("cost", 0)
    supported = sum(1 for r in rows if "out of support" not in r["flags"])
    integ = [a.get("integrations") for a in apps if isinstance(a.get("integrations"), (int, float))]
    ai_rows = [r for r in rows if r["ai_type"]]
    ai_clean = [r for r in ai_rows if not any(f.startswith("AI:") for f in r["flags"]) and r["owner"]]
    return {"applications": n, "annual_run_cost": cost, "by_quadrant": by_q,
            "eliminate_run_cost": elim_cost,
            "pct_supported": round(100 * supported / n, 1) if n else None,
            "avg_integrations_per_app": round(sum(integ) / len(integ), 1) if integ else None,
            "integration_links": links,
            "max_point_to_point_links": n * (n - 1) // 2 if n else 0,
            "ai_items": len(ai_rows), "ai_items_without_issues": len(ai_clean)}


def vendors(ev):
    crit = ev.get("criteria", {})
    total_w = sum(crit.values())
    if not total_w:
        return {"error": "criteria weights missing"}
    w = {k: v / total_w for k, v in crit.items()}
    notes = []
    if abs(total_w - 1) > 1e-6 and abs(total_w - 100) > 1e-6:
        notes.append(f"weights sum to {total_w}; normalised to 100%")

    def totals(weights):
        res = {}
        for name, sc in ev.get("vendors", {}).items():
            res[name] = round(sum(weights[c] * float(sc.get(c, 0)) for c in weights), 2)
            missing = [c for c in weights if c not in sc]
            if missing and weights is w:
                notes.append(f"{name}: no score for {', '.join(missing)} (counted as 0)")
        return res

    base = totals(w)
    ranked = sorted(base.items(), key=lambda kv: -kv[1])
    winner = ranked[0][0] if ranked else None
    margin = round(ranked[0][1] - ranked[1][1], 2) if len(ranked) > 1 else None
    flips = []
    for c in w:
        for delta in (0.05, -0.05):
            nw = dict(w)
            nw[c] = max(0.0, w[c] + delta)
            rest = sum(v for k, v in w.items() if k != c)
            for k in nw:
                if k != c and rest:
                    nw[k] = w[k] * (1 - nw[c]) / rest
            t = totals(nw)
            alt = max(t.items(), key=lambda kv: kv[1])[0]
            if alt != winner:
                flips.append(f"{c} {'+' if delta > 0 else '-'}5 pts → {alt} wins")
    return {"totals": base, "winner": winner, "margin": margin, "flips": flips, "notes": notes,
            "weights_pct": {k: round(100 * v, 1) for k, v in w.items()}}


def maturity(ans):
    yes = [k for k, _ in MATURITY_Q if ans.get(k)]
    level = min(5, 1 + len(yes))
    return {"yes": len(yes), "level": level, "name": MATURITY_LEVELS[level],
            "gaps": [q for k, q in MATURITY_Q if not ans.get(k)],
            "ai_registered": ans.get("ai_registered")}


def analyse(d):
    as_of = _date(d.get("as_of")) or dt.date.today()
    r = {"organisation": d.get("organisation", {}), "as_of": as_of.isoformat()}
    apps = d.get("applications") or []
    if apps:
        rows, dups = analyse_apps(apps, as_of)
        r["applications"], r["duplicates"] = rows, dups
        r["summary"] = summarise(rows, apps, d.get("integration_links"))
    if d.get("vendor_evaluation"):
        r["vendors"] = vendors(d["vendor_evaluation"])
    if d.get("maturity_answers"):
        r["maturity"] = maturity(d["maturity_answers"])
    return r


def _m(x):
    return f"{x:,.0f}" if isinstance(x, (int, float)) else "-"


def render_md(r):
    L = [f"# Application Portfolio Analysis: {r['organisation'].get('name', 'Organisation')} (as of {r['as_of']})\n"]
    s = r.get("summary")
    if s:
        L.append("## Summary")
        L.append(f"- Applications: {s['applications']} · annual run cost: {_m(s['annual_run_cost'])}")
        L.append(f"- On supported versions: {s['pct_supported']}% · avg integrations per app: {s['avg_integrations_per_app']}")
        if s["integration_links"]:
            L.append(f"- Integration links: {s['integration_links']} (point-to-point worst case for "
                     f"{s['applications']} apps: {s['max_point_to_point_links']})")
        L.append(f"- Run cost in Eliminate quadrant (retirement saving potential): {_m(s['eliminate_run_cost'])}")
        if s["ai_items"]:
            L.append(f"- AI items: {s['ai_items']} ({s['ai_items_without_issues']} with no AI governance flags)")
        L.append("\n| Quadrant | Apps | Run cost |\n|---|---|---|")
        for q in ("Invest", "Migrate", "Tolerate", "Eliminate", "Unscored"):
            if q in s["by_quadrant"]:
                L.append(f"| {q} | {s['by_quadrant'][q]['count']} | {_m(s['by_quadrant'][q]['cost'])} |")
    if r.get("applications"):
        L.append("\n## Scored inventory")
        L.append("| Id | Application | Capability | Value | Fit | TIME | Suggested disposition | Debt | Flags |")
        L.append("|---|---|---|---|---|---|---|---|---|")
        for a in sorted(r["applications"], key=lambda a: (a["quadrant"] or "~", a["capability"] or "")):
            dbt = f"{a['debt']['ratio_pct']}% ({a['debt']['rating']})" if a["debt"] else "-"
            L.append(f"| {a['id']} | {a['name']}{' 🤖' if a['ai_type'] else ''} | {a['capability'] or '-'} | "
                     f"{a['value'] if a['value'] is not None else '-'} | {a['fit'] if a['fit'] is not None else '-'} | "
                     f"**{a['quadrant'] or '-'}** | {a['disposition']} | {dbt} | {'; '.join(a['flags'])} |")
        L.append("\n_TIME: value and fit ≥ 3 count as high. 🤖 = AI application or feature. "
                 "Agree every placement with the business owner._")
    if r.get("duplicates"):
        L.append("\n## Duplicate capabilities (consolidation candidates)")
        L += [f"- **{d['capability']}**: {', '.join(d['apps'])} → keep candidate: {d['keep_candidate']}"
              for d in r["duplicates"]]
    v = r.get("vendors")
    if v:
        L.append("\n## Vendor scorecard")
        if "error" in v:
            L.append(v["error"])
        else:
            L.append("| Vendor | Weighted total |\n|---|---|")
            L += [f"| {k} | {t} |" for k, t in sorted(v["totals"].items(), key=lambda kv: -kv[1])]
            L.append(f"\nWinner: **{v['winner']}** by {v['margin']}.")
            if v["flips"]:
                L.append("Sensitivity: the winner changes if " + "; ".join(v["flips"])
                         + ". Too close to decide on arithmetic alone: decide on hard-to-fix criteria "
                           "(security, integration, exit) and record the rationale.")
            else:
                L.append("Sensitivity: winner stable under ±5-point weight shifts.")
            L += [f"- Note: {n}" for n in v["notes"]]
    m = r.get("maturity")
    if m:
        L.append(f"\n## Portfolio management maturity: Level {m['level']} ({m['name']}), approximate")
        L.append(f"{m['yes']} of 5 self-assessment answers are 'yes'; each 'yes' moves you roughly one level up.")
        if m["gaps"]:
            L.append("Next 'yes' to earn:")
            L += [f"- {g}" for g in m["gaps"]]
        if m["ai_registered"] is False:
            L.append("- AI flag: AI applications and embedded AI features are not all registered with owner and risk tier")
    return "\n".join(L) + "\n"


def write_csv(path, rows):
    cols = ["id", "name", "capability", "owner", "annual_cost", "value", "fit", "quadrant", "disposition",
            "debt_ratio_pct", "debt_rating", "ai_type", "flags"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for a in rows:
            w.writerow([a["id"], a["name"], a["capability"], a["owner"], a["annual_cost"], a["value"], a["fit"],
                        a["quadrant"], a["disposition"], a["debt"]["ratio_pct"] if a["debt"] else "",
                        a["debt"]["rating"] if a["debt"] else "", a["ai_type"] or "", "; ".join(a["flags"])])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?")
    p.add_argument("--json", action="store_true")
    p.add_argument("--csv", help="write the scored inventory as CSV")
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
    print(json.dumps(r, indent=2, default=str) if a.json else render_md(r))
    if a.csv and r.get("applications"):
        write_csv(a.csv, r["applications"])
        print(f"Wrote {a.csv}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
