#!/usr/bin/env python3
"""EA governance assessor: triage, RACI, dispensations, principles, maturity, KPIs, ROI.

Standard library only.

Usage:
    python scripts/gov_assess.py --example > gov-input.json
    python scripts/gov_assess.py gov-input.json          # markdown report
    python scripts/gov_assess.py gov-input.json --json   # machine-readable

Each section runs only when its key is present: requests, raci, dispensations,
principles, maturity, kpis, roi. Thresholds mirror references/review-workflow.md;
publish your own and pass them under "triage_thresholds".
"""
import argparse
import datetime as dt
import json
import sys

DEFAULT_THRESHOLDS = {"cost_high": 1_000_000, "cost_low": 100_000, "high": 4, "low": 2}
TIER_ROUTE = {1: ("ARB", 10), 2: ("Domain forum", 5), 3: ("Auto-approved by guardrails", 0)}
LEVELS = {1: "Initial", 2: "Developing", 3: "Defined", 4: "Managed", 5: "Optimising"}

EXAMPLE = {
    "organisation": {"name": "Meridian Assurance (fictional)"},
    "as_of": "2026-12-19",
    "requests": [
        {"id": "REQ-101", "title": "New claims triage GenAI service", "cost": 1_400_000, "data_sensitivity": 5,
         "novelty": 4, "approved_pattern": False, "ai_tier": 1},
        {"id": "REQ-102", "title": "Add field to broker portal", "cost": 20_000, "data_sensitivity": 2,
         "novelty": 1, "approved_pattern": True},
        {"id": "REQ-103", "title": "Internal meeting-notes assistant on AI platform", "cost": 30_000,
         "data_sensitivity": 2, "novelty": 2, "approved_pattern": True, "ai_tier": 3},
        {"id": "REQ-104", "title": "Customer FAQ chatbot", "cost": 250_000, "data_sensitivity": 3,
         "novelty": 3, "approved_pattern": True, "ai_tier": 2},
        {"id": "REQ-105", "title": "Emotion recognition of employees", "cost": 50_000, "data_sensitivity": 5,
         "novelty": 4, "ai_tier": 0},
    ],
    "raci": {
        "roles": ["Exec Board", "EA Council", "ARB", "Domain Arch", "Solution Arch", "Delivery Team", "Business Owner"],
        "decisions": {
            "Set EA strategy and principles": "A R C C I I -",
            "Approve technology standards": "I A C R C I -",
            "Approve Tier-1 design": "I I A C R C C",
            "Approve Tier-2 design": "- I I A R C C",
            "Grant a dispensation": "- I A C R I C",
            "Raise AI autonomy level": "I I A C R C C",
            "Suspend an AI system (kill switch)": "I I I C C R A",
            "Approve new model provider": "I A A R C I I",
        },
    },
    "dispensations": [
        {"id": "DSP-07", "standard": "Approved databases", "owner": "Team Atlas lead", "expiry": "2027-02-28",
         "exit_plan": "Migrate to PostgreSQL or propose as standard"},
        {"id": "DSP-03", "standard": "No direct model provider calls", "owner": None, "expiry": "2026-10-31",
         "exit_plan": None},
    ],
    "principles": [
        {"name": "Reuse before buy before build", "owner": "Chief Architect", "check": "ADR reuse section",
         "enforcement": 5, "last_review": "2026-03-01"},
        {"name": "API-first", "owner": "Head of Integration", "check": "OpenAPI lint in CI", "enforcement": 4,
         "last_review": "2026-03-01"},
        {"name": "AI through the enterprise platform", "owner": "Head of AI Platform",
         "check": "egress rules + secret scanning", "enforcement": 4, "last_review": "2026-09-01"},
        {"name": "Evaluate AI before and after release", "owner": "Head of AI Platform", "check": None,
         "enforcement": 1, "last_review": "2026-09-01"},
        {"name": "Cloud first", "owner": None, "check": None, "enforcement": 1, "last_review": "2023-05-01"},
    ],
    "maturity": [
        {"dimension": "Governance and decision rights", "now": 2, "target": 4, "impact": 3,
         "evidence": "Draft RACI; no charter"},
        {"dimension": "Review and approval process", "now": 2, "target": 4, "impact": 3,
         "evidence": "Monthly ARB; 6-week lead time"},
        {"dimension": "Principles and enforcement", "now": 3, "target": 4, "impact": 2, "evidence": "10 principles"},
        {"dimension": "Repository and EA tooling", "now": 1, "target": 3, "impact": 2, "evidence": "Spreadsheets"},
        {"dimension": "Value measurement", "now": 1, "target": 3, "impact": 3, "evidence": None},
        {"dimension": "Business engagement", "now": 2, "target": 4, "impact": 2, "evidence": "BU heads on Council"},
        {"dimension": "AI governance integration", "now": 1, "target": 3, "impact": 3,
         "evidence": "Separate AI ethics committee"},
    ],
    "kpis": [
        {"name": "Review lead time Tier 1 (days)", "value": 8, "target": 10, "lower_is_better": True},
        {"name": "Compliance at go-live (%)", "value": 84, "target": 90},
        {"name": "Apps retired this year (%)", "value": 12, "target": 10},
        {"name": "Apps on unsupported versions (%)", "value": 14, "target": 10, "lower_is_better": True},
        {"name": "Reuse of approved patterns (%)", "value": 61, "target": 60},
        {"name": "Funded initiatives mapped to capabilities (%)", "value": 92, "target": 100},
        {"name": "AI systems registered with owner & tier (%)", "value": 78, "target": 100},
        {"name": "Direct model integrations (count)", "value": 3, "target": 0, "lower_is_better": True},
    ],
    "roi": {"benefits": {"Licence and hosting retired": 3_200_000, "Duplicate builds avoided": 1_500_000,
                         "Audit and incident risk reduced": 600_000},
            "ea_cost": 1_400_000, "currency": "$", "illustrative": True},
}


def triage(reqs, th):
    out = []
    for r in reqs:
        cost, sens, nov = r.get("cost") or 0, r.get("data_sensitivity") or 0, r.get("novelty") or 0
        ai = r.get("ai_tier")
        reasons = []
        if ai == 0:
            out.append({**r, "tier": 0, "route": "Reject at intake (prohibited AI practice)", "sla_days": 0,
                        "reasons": ["AI Tier 0"]})
            continue
        if cost >= th["cost_high"]:
            reasons.append("cost high")
        if sens >= th["high"]:
            reasons.append("data sensitivity high")
        if nov >= th["high"]:
            reasons.append("novelty high")
        if ai == 1:
            reasons.append("AI Tier 1")
        if reasons:
            tier = 1
        elif (cost < th["cost_low"] and sens <= th["low"] and nov <= th["low"] and r.get("approved_pattern")
              and ai in (None, 3)):
            tier, reasons = 3, ["low cost, sensitivity and novelty on an approved pattern"]
        else:
            tier = 2
            reasons = ["medium risk"] + (["AI Tier 2"] if ai == 2 else [])
        route, sla = TIER_ROUTE[tier]
        extra = []
        if ai == 1:
            extra.append("model risk, privacy and security join the ARB; impact assessment and eval evidence required")
        elif ai == 2:
            extra.append("AI platform lead reviews; eval results, guardrails, disclosure")
        out.append({**r, "tier": tier, "route": route, "sla_days": sla, "reasons": reasons, "ai_notes": extra})
    dist = {t: sum(1 for x in out if x["tier"] == t) for t in (0, 1, 2, 3)}
    return {"requests": out, "distribution": dist}


def raci(m):
    roles = m.get("roles", [])
    issues, rows = [], []
    for decision, letters in m.get("decisions", {}).items():
        cells = letters.split() if isinstance(letters, str) else list(letters)
        if len(cells) != len(roles):
            issues.append(f"'{decision}': {len(cells)} entries for {len(roles)} roles")
            continue
        a = [roles[i] for i, c in enumerate(cells) if "A" in c.upper()]
        rr = [roles[i] for i, c in enumerate(cells) if "R" in c.upper()]
        if len(a) != 1:
            issues.append(f"'{decision}': {len(a)} Accountable ({', '.join(a) or 'none'}) - need exactly one")
        if not rr:
            issues.append(f"'{decision}': no Responsible role")
        rows.append({"decision": decision, "accountable": a, "responsible": rr})
    return {"rows": rows, "issues": issues}


def dispensations(ds, as_of):
    out = []
    for d in ds:
        flags = []
        exp = None
        try:
            exp = dt.date.fromisoformat(d.get("expiry")) if d.get("expiry") else None
        except ValueError:
            flags.append("invalid expiry date")
        if not exp:
            flags.append("no expiry (not time-boxed)")
        elif exp < as_of:
            flags.append("EXPIRED - escalate")
        elif exp <= as_of + dt.timedelta(days=30):
            flags.append("expires within 30 days")
        if not d.get("owner"):
            flags.append("no owner")
        if not d.get("exit_plan"):
            flags.append("no exit plan")
        out.append({"id": d.get("id"), "standard": d.get("standard"), "flags": flags})
    return out


def principles(ps, as_of):
    out, n = [], len(ps)
    for p in ps:
        flags = []
        if not p.get("owner"):
            flags.append("no owner")
        if not p.get("check"):
            flags.append("no check (not testable)")
        if (p.get("enforcement") or 0) < 3:
            flags.append("enforcement below 'review' - principle without teeth")
        try:
            lr = dt.date.fromisoformat(p["last_review"]) if p.get("last_review") else None
        except ValueError:
            lr = None
        if not lr or lr < as_of - dt.timedelta(days=365):
            flags.append("not reviewed in the last year")
        out.append({"name": p.get("name"), "enforcement": p.get("enforcement"), "flags": flags})
    count_note = None if 8 <= n <= 12 else f"{n} principles - aim for 8-12"
    return {"principles": out, "count_note": count_note}


def maturity(dims):
    scored = [d for d in dims if isinstance(d.get("now"), (int, float))]
    if not scored:
        return None
    mean = round(sum(d["now"] for d in scored) / len(scored), 2)
    gaps = sorted(scored, key=lambda d: -((d.get("target", d["now"]) - d["now"]) * (d.get("impact") or 1)))
    top = [d for d in gaps if d.get("target", 0) > d["now"]][:3]
    no_evidence = [d["dimension"] for d in scored if not d.get("evidence")]
    return {"mean": mean, "level": LEVELS[max(1, min(5, int(mean)))],
            "dimensions": [{"dimension": d["dimension"], "now": d["now"], "target": d.get("target"),
                            "gap": (d.get("target") or d["now"]) - d["now"]} for d in scored],
            "top_gaps": [d["dimension"] for d in top], "no_evidence": no_evidence}


def kpis(ks):
    out = []
    for k in ks:
        v, t = k.get("value"), k.get("target")
        if v is None or t is None:
            rag = "GREY"
        else:
            lower = k.get("lower_is_better")
            met = v <= t if lower else v >= t
            if met:
                rag = "GREEN"
            else:
                rel = (v - t) / t if t else (1 if lower else -1)
                miss = rel if lower else -rel
                rag = "AMBER" if miss <= 0.10 else "RED"
        out.append({**k, "rag": rag})
    return out


def roi(r):
    b = sum(r.get("benefits", {}).values())
    c = r.get("ea_cost") or 0
    return {"benefits_total": b, "ea_cost": c, "roi_pct": round(100 * (b - c) / c) if c else None,
            "breakdown": r.get("benefits", {}), "currency": r.get("currency", ""),
            "illustrative": r.get("illustrative", False)}


def analyse(d):
    try:
        as_of = dt.date.fromisoformat(d["as_of"]) if d.get("as_of") else dt.date.today()
    except ValueError:
        as_of = dt.date.today()
    th = {**DEFAULT_THRESHOLDS, **(d.get("triage_thresholds") or {})}
    r = {"organisation": d.get("organisation", {}), "as_of": as_of.isoformat()}
    if d.get("requests"):
        r["triage"] = triage(d["requests"], th)
    if d.get("raci"):
        r["raci"] = raci(d["raci"])
    if d.get("dispensations"):
        r["dispensations"] = dispensations(d["dispensations"], as_of)
    if d.get("principles"):
        r["principles"] = principles(d["principles"], as_of)
    if d.get("maturity"):
        r["maturity"] = maturity(d["maturity"])
    if d.get("kpis"):
        r["kpis"] = kpis(d["kpis"])
    if d.get("roi"):
        r["roi"] = roi(d["roi"])
    return r


def _m(cur, x):
    return f"{cur}{x / 1e6:.1f}M" if x >= 1e6 else f"{cur}{x:,.0f}"


def render_md(r):
    L = [f"# EA Governance Assessment: {r['organisation'].get('name', 'Organisation')} (as of {r['as_of']})\n"]
    t = r.get("triage")
    if t:
        L.append("## Review triage")
        L.append("| Id | Request | Tier | Route | SLA (days) | Why | AI notes |\n|---|---|---|---|---|---|---|")
        for x in t["requests"]:
            L.append(f"| {x.get('id')} | {x.get('title')} | {x['tier']} | {x['route']} | {x['sla_days']} | "
                     f"{', '.join(x['reasons'])} | {'; '.join(x.get('ai_notes', [])) or '-'} |")
        dist, n = t["distribution"], len(t["requests"])
        L.append(f"\nDistribution: Tier 1 {dist[1]}, Tier 2 {dist[2]}, Tier 3 {dist[3]}, rejected {dist[0]} "
                 f"(healthy flow: most in Tier 3). Fast-lane share: {round(100 * dist[3] / n) if n else 0}%")
    rc = r.get("raci")
    if rc:
        L.append("\n## RACI check (exactly one A per decision)")
        if rc["issues"]:
            L += [f"- **Issue:** {i}" for i in rc["issues"]]
        else:
            L.append("All decisions have exactly one A and at least one R.")
        L.append("\n| Decision | Accountable | Responsible |\n|---|---|---|")
        L += [f"| {x['decision']} | {', '.join(x['accountable']) or '-'} | {', '.join(x['responsible']) or '-'} |"
              for x in rc["rows"]]
    ds = r.get("dispensations")
    if ds:
        L.append("\n## Dispensation register check")
        L += [f"- {x['id']} ({x['standard']}): {'; '.join(x['flags']) or 'OK'}" for x in ds]
    p = r.get("principles")
    if p:
        L.append("\n## Principles check")
        if p["count_note"]:
            L.append(f"- Note: {p['count_note']}")
        L.append("\n| Principle | Enforcement (1-5) | Issues |\n|---|---|---|")
        L += [f"| {x['name']} | {x['enforcement']} | {'; '.join(x['flags']) or 'OK'} |" for x in p["principles"]]
        L.append("\n_Enforcement: 1 educate · 2 embed · 3 review · 4 automate · 5 fund._")
    m = r.get("maturity")
    if m:
        L.append(f"\n## EA maturity: {m['mean']} / 5 ({m['level']})")
        L.append("| Dimension | Now | Target | Gap |\n|---|---|---|---|")
        L += [f"| {x['dimension']} | {x['now']} | {x['target']} | {x['gap']} |" for x in m["dimensions"]]
        L.append(f"\nClose first (gap × impact): {', '.join(m['top_gaps'])}")
        if m["no_evidence"]:
            L.append(f"Scores without evidence: {', '.join(m['no_evidence'])}")
    k = r.get("kpis")
    if k:
        L.append("\n## KPI scorecard")
        L.append("| KPI | Value | Target | Status |\n|---|---|---|---|")
        L += [f"| {x['name']} | {x.get('value')} | {x.get('target')} | {x['rag']} |" for x in k]
    ro = r.get("roi")
    if ro:
        cur = ro["currency"]
        L.append("\n## EA ROI" + (" (illustrative)" if ro["illustrative"] else ""))
        L += [f"- {name}: {_m(cur, v)}" for name, v in ro["breakdown"].items()]
        L.append(f"- Benefits {_m(cur, ro['benefits_total'])} · EA cost {_m(cur, ro['ea_cost'])} · "
                 f"**ROI = (benefits − cost) ÷ cost = {ro['roi_pct']}%**")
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
