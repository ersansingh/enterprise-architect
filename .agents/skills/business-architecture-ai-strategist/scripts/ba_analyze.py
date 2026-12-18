#!/usr/bin/env python3
"""Business architecture analyser: heat map, AI opportunities, traceability.

Standard library only.

Usage:
    python scripts/ba_analyze.py --example > ba-input.json
    python scripts/ba_analyze.py ba-input.json                     # markdown report
    python scripts/ba_analyze.py ba-input.json --html heatmap.html # + visual heat map
    python scripts/ba_analyze.py ba-input.json --json              # machine-readable

Sections run only when their input is present: operating_model, capabilities,
goals/objectives/initiatives, stakeholders. Rules mirror references/*.md so the
numbers can be explained; they are a starting point for judgement, not a verdict.
"""
import argparse
import html
import json
import re
import sys

# ---------------------------------------------------------------- reference data

OPERATING_MODELS = {
    ("high", "low"): ("Coordination",
                      "Shared customer, product and supplier data; units keep their own processes",
                      "Integrated data, single customer view, APIs",
                      "Hub-and-spoke AI CoE; shared customer/product data products and API-exposed AI "
                      "services reused across units"),
    ("high", "high"): ("Unification",
                       "Standard processes and shared data across the enterprise",
                       "One core platform (e.g. ERP), enterprise data",
                       "Centralised AI CoE moving to platform-as-a-product; AI embedded in the core platform "
                       "and end-to-end automation; watch lock-in and single points of failure"),
    ("low", "high"): ("Replication",
                      "Standard processes, but local customer data",
                      "A reusable platform 'template' per unit",
                      "Central build of a standard AI solution template replicated per unit with local data; "
                      "control template drift and per-unit data rights"),
    ("low", "low"): ("Diversification",
                     "Little shared; units largely independent",
                     "Shared infrastructure and services only",
                     "Federated AI: units own use cases; central team runs shared AI platform services "
                     "(gateway, guardrails) and enterprise-wide minimum policies and AI register"),
}
WARNING_SIGNS = {
    "one_erp_forced_on_different_units": "One ERP forced on units with very different businesses",
    "no_single_customer_view_despite_shared_customers": "No single customer view, though units share customers",
    "branches_reinvent_identical_processes": "Branches reinvent processes that should be identical",
}

VERBS = {"manage", "managing", "handle", "handling", "process", "create", "assess", "settle", "pay",
         "sell", "onboard", "register", "approve", "review", "perform", "do", "run", "maintain",
         "provide", "deliver", "support", "make", "build", "check", "verify", "send", "collect",
         "calculate", "issue", "track", "monitor", "analyse", "analyze", "plan", "execute"}
ORG_WORDS = {"department", "dept", "team", "division", "centre", "center", "unit", "office", "desk",
             "branch", "squad", "bu"}
SYSTEM_WORDS = {"system", "app", "application", "platform", "portal", "erp", "crm", "sap",
                "salesforce", "oracle", "workday", "guidewire", "database", "tool", "software",
                "servicenow", "dynamics", "sharepoint"}
AI_WORDS = {"ai", "genai", "chatbot", "llm", "copilot", "ml", "gpt", "bot"}
INITIATIVE_WORDS = {"project", "programme", "program", "initiative", "migration", "rollout", "phase"}

ACTION_STYLE = {  # (label, colour)
    "Invest now": "#d9534f",
    "Improve": "#f0ad4e",
    "Maintain": "#5cb85c",
    "Tolerate": "#9e9e9e",
}

EXAMPLE = {
    "organisation": {"name": "Northbridge Mutual (fictional)", "notes": "9,000 staff, 4 countries, 3 mergers"},
    "operating_model": {
        "integration": "high", "standardisation": "low",
        "warning_signs": {"no_single_customer_view_despite_shared_customers": True},
    },
    "org_ai_readiness": None,
    "capabilities": [
        {"id": "CL-INT", "name": "Claims Intake", "l1": "Claims Mgmt", "tier": "core", "level": 2,
         "owner": "Head of Claims Operations", "importance": 5, "performance": 2, "risk": 4,
         "evidence": "FNOL-to-registration 2.1 days (Q3); 14% rekeying errors; 230 complaints/qtr",
         "ai": {"suitability": 5, "data_readiness": 3, "tier": 1}},
        {"id": "CL-ASS", "name": "Claims Assessment", "l1": "Claims Mgmt", "tier": "core", "level": 2,
         "owner": "Head of Claims Operations", "importance": 5, "performance": 3, "risk": 3,
         "evidence": "Assessment backlog 6 days; leakage estimate 3%",
         "ai": {"suitability": 4, "data_readiness": 2, "tier": 1}},
        {"id": "CL-FRD", "name": "Fraud Detection", "l1": "Claims Mgmt", "tier": "core", "level": 2,
         "owner": "Head of Financial Crime", "importance": 4, "performance": 3, "risk": 4,
         "evidence": "Detected fraud 0.6% vs industry 1-2%",
         "ai": {"suitability": 4, "data_readiness": 4, "tier": 1}},
        {"id": "PA-UW", "name": "Underwriting", "l1": "Policy Admin", "tier": "core", "level": 2,
         "owner": "Chief Underwriting Officer", "importance": 5, "performance": 4, "risk": 3,
         "evidence": "Loss ratio on plan; quote turnaround 1 day",
         "ai": {"suitability": 4, "data_readiness": 3, "tier": 1}},
        {"id": "DI-BRK", "name": "Broker Mgmt", "l1": "Distribution", "tier": "core", "level": 2,
         "owner": "Distribution Director", "importance": 3, "performance": 3, "risk": 3,
         "evidence": "Broker NPS 21"},
        {"id": "FI-BIL", "name": "Billing", "l1": "Finance", "tier": "supporting", "level": 2,
         "owner": "CFO", "importance": 2, "performance": 2, "risk": 2,
         "evidence": "Manual reconciliations; low customer impact",
         "ai": {"suitability": 3, "data_readiness": 4, "tier": 3}},
        {"id": "SP-STR", "name": "Strategic Planning", "l1": "Strategy & Planning", "tier": "strategic",
         "level": 2, "owner": "Chief Strategy Officer", "importance": 4, "performance": 3, "risk": 2},
        {"id": "X-BAD", "name": "Claims Contact Centre", "l1": "Claims Mgmt", "tier": "core", "level": 2,
         "importance": 3, "performance": 3, "risk": 2},
    ],
    "goals": [{"id": "G1", "name": "Improve the claims experience"},
              {"id": "G2", "name": "Lower the cost to serve"}],
    "objectives": [
        {"id": "O1", "goal": "G1", "name": "Cut claim cycle time", "kpi": "Average claim cycle time (days)",
         "baseline": 18, "target": 9, "by": "2027-12-31"},
        {"id": "O2", "goal": "G2", "name": "Reduce IT run cost", "kpi": "IT run cost", "baseline": None,
         "target": "-20%", "by": "2027-12-31"},
    ],
    "initiatives": [
        {"id": "I1", "name": "AI-assisted FNOL intake", "objectives": ["O1"], "capabilities": ["CL-INT"],
         "cost": 1200000, "ai": True},
        {"id": "I2", "name": "Single claims platform", "objectives": ["O1", "O2"],
         "capabilities": ["CL-INT", "CL-ASS"], "cost": 6500000},
        {"id": "I3", "name": "GenAI marketing content pilot", "objectives": [], "capabilities": [],
         "cost": 300000, "ai": True},
        {"id": "I4", "name": "Billing AI reconciliation build", "objectives": ["O2"], "capabilities": ["FI-BIL"],
         "cost": 800000, "ai": True},
    ],
    "stakeholders": [
        {"name": "CEO & exec team", "power": 5, "interest": 5},
        {"name": "Chief Risk Officer", "power": 5, "interest": 2},
        {"name": "Claims process owners", "power": 2, "interest": 5},
        {"name": "Wider staff", "power": 1, "interest": 2},
    ],
}

# ---------------------------------------------------------------- analysis


def _lvl(v):
    if isinstance(v, str):
        return "high" if v.strip().lower() in ("high", "h", "yes", "true") else "low"
    if isinstance(v, (int, float)):
        return "high" if v >= 3 else "low"
    return None


def operating_model(om):
    i, s = _lvl(om.get("integration")), _lvl(om.get("standardisation", om.get("standardization")))
    if i is None or s is None:
        return {"error": "operating_model needs integration and standardisation (high/low or 1-5)"}
    name, shares, ea_focus, ai_focus = OPERATING_MODELS[(i, s)]
    signs = [WARNING_SIGNS[k] for k, v in (om.get("warning_signs") or {}).items() if v and k in WARNING_SIGNS]
    return {"integration": i, "standardisation": s, "model": name, "shares": shares,
            "ea_focus": ea_focus, "ai_focus": ai_focus, "warning_signs": signs}


def _words(name):
    words = [w for w in re.split(r"[^a-z0-9]+", name.lower()) if w]
    # add singular forms so "Projects", "Systems", "Teams" are caught too
    return words + [w[:-1] for w in words[1:] if len(w) > 3 and w.endswith("s")]


def lint_names(caps):
    issues, seen = [], {}
    for c in caps:
        name, cid = c.get("name", ""), c.get("id", "?")
        w = _words(name)
        if not w:
            issues.append((cid, name, "empty name"))
            continue
        if w[0] in VERBS:
            issues.append((cid, name, "starts with a verb: capabilities are nouns (what), processes are verbs (how)"))
        if ORG_WORDS & set(w):
            issues.append((cid, name, "looks like an org unit: model what is done, not who does it"))
        if SYSTEM_WORDS & set(w):
            issues.append((cid, name, "names a system/technology: list systems separately and map them"))
        if INITIATIVE_WORDS & set(w):
            issues.append((cid, name, "names a project/initiative: initiatives uplift capabilities"))
        if AI_WORDS & set(w) and str(c.get("tier", "")).lower() != "supporting":
            issues.append((cid, name, "AI is not a business capability: AI augments one "
                                      "(only technology capabilities under Supporting may name AI)"))
        key = " ".join(w)
        if key in seen:
            issues.append((cid, name, f"duplicate of {seen[key]}: one capability, mapped to many units"))
        else:
            seen[key] = cid
        if (c.get("level") or 2) >= 3 and not c.get("in_change_scope"):
            issues.append((cid, name, "L3+ outside change scope: model L1-L2 fully, go deeper only where change is planned"))
        if not c.get("owner"):
            issues.append((cid, name, "no named business owner"))
    return [{"id": i, "name": n, "issue": m} for i, n, m in issues]


def heat_action(imp, perf, risk):
    if imp is None or perf is None:
        return None, []
    if imp >= 4 and perf <= 2:
        action = "Invest now"
    elif perf >= 4:
        action = "Maintain"
    elif imp >= 3 and perf <= 3:
        action = "Improve"
    else:
        action = "Tolerate"
    flags = ["mitigate risk"] if (risk or 0) >= 4 else []
    return action, flags


def ai_position(c, org_ai):
    ai = c.get("ai") or {}
    suit, ready = ai.get("suitability"), ai.get("data_readiness")
    imp, perf = c.get("importance"), c.get("performance")
    if None in (suit, ready, imp, perf):
        return None
    value = round(0.4 * imp + 0.3 * (6 - perf) + 0.3 * suit, 2)
    feas = ready if org_ai is None else round((ready + org_ai) / 2, 2)
    if value >= 3.5:
        pos = "Pursue now" if feas >= 3 else "Fix data first"
    else:
        pos = "Opportunistic" if feas >= 3 else "Defer"
    notes = []
    action, _ = heat_action(imp, perf, c.get("risk"))
    if action == "Maintain" and pos in ("Pursue now", "Fix data first"):
        notes.append("capability is Maintain: pursue AI only if it moves a named objective")
    if action == "Tolerate" and pos != "Defer":
        notes.append("capability is Tolerate: prefer embedded/bought AI, no bespoke programme")
    tier = ai.get("tier")
    if tier == 0:
        pos, notes = "Do not pursue", notes + ["Tier 0 prohibited practice"]
    elif tier == 1:
        notes.append("Tier 1: human decision rights, impact assessment and evaluation in scope and cost")
    return {"value": value, "feasibility": feas, "position": pos, "tier": tier, "notes": notes}


def analyse_capabilities(caps, org_ai):
    rows = []
    for c in caps:
        action, flags = heat_action(c.get("importance"), c.get("performance"), c.get("risk"))
        rows.append({"id": c.get("id"), "name": c.get("name"), "l1": c.get("l1", "(unassigned)"),
                     "tier": c.get("tier", ""), "owner": c.get("owner"),
                     "importance": c.get("importance"), "performance": c.get("performance"),
                     "risk": c.get("risk"), "action": action, "flags": flags,
                     "provisional": not c.get("evidence"), "ai": ai_position(c, org_ai)})
    return rows


def traceability(goals, objectives, initiatives, cap_rows):
    gids = {g["id"] for g in goals}
    oids = {o["id"]: o for o in objectives}
    caps = {c["id"]: c for c in cap_rows}
    findings = []
    for g in goals:
        if not any(o.get("goal") == g["id"] for o in objectives):
            findings.append(f"Goal {g['id']} '{g.get('name')}' has no objective")
    for o in objectives:
        if o.get("goal") not in gids:
            findings.append(f"Objective {o['id']} does not link to a known goal")
        missing = [k for k in ("kpi", "baseline", "target", "by") if o.get(k) in (None, "")]
        if missing:
            findings.append(f"Objective {o['id']} '{o.get('name')}' not SMART: missing {', '.join(missing)}")
        if re.search(r"\b(ai|genai|llm|chatbot)\b", str(o.get("name", "")).lower()):
            findings.append(f"Objective {o['id']} names a technology: AI is a means, not an end")
    total = traced = 0.0
    ai_total = ai_traced = 0.0
    funded_caps = set()
    for i in initiatives:
        cost = float(i.get("cost") or 0)
        total += cost
        objs = [x for x in i.get("objectives", []) if x in oids]
        cs = [x for x in i.get("capabilities", []) if x in caps]
        bad = [x for x in i.get("objectives", []) if x not in oids] + [x for x in i.get("capabilities", []) if x not in caps]
        if bad:
            findings.append(f"Initiative {i['id']} references unknown ids: {', '.join(bad)}")
        funded_caps.update(cs)
        ok = bool(objs and cs)
        if ok:
            traced += cost
        else:
            findings.append(f"Initiative {i['id']} '{i.get('name')}' is unaligned: "
                            + ("no objective" if not objs else "") + (" and " if not objs and not cs else "")
                            + ("no capability" if not cs else ""))
        if i.get("ai"):
            ai_total += cost
            if ok:
                ai_traced += cost
            for oid in objs:
                if oids[oid].get("baseline") in (None, ""):
                    findings.append(f"AI initiative {i['id']} targets objective {oid} with no measured baseline: "
                                    "benefits cannot be proven")
            for cid in cs:
                act = caps[cid]["action"]
                if act in ("Maintain", "Tolerate"):
                    findings.append(f"AI initiative {i['id']} invests in {caps[cid]['name']} ({act}): "
                                    "check it moves an objective or switch to embedded/bought AI")
    for c in cap_rows:
        if c["action"] == "Invest now" and c["id"] not in funded_caps:
            findings.append(f"Invest-now capability {c['name']} has no initiative (unfunded critical gap)")
    pct = round(100 * traced / total, 1) if total else None
    ai_pct = round(100 * ai_traced / ai_total, 1) if ai_total else None
    return {"findings": findings, "spend_total": total, "spend_traced": traced, "pct_spend_traced": pct,
            "ai_spend_total": ai_total, "pct_ai_spend_traced": ai_pct}


def stakeholder_grid(stks):
    out = []
    for s in stks:
        p, i = s.get("power", 0), s.get("interest", 0)
        if p >= 3 and i >= 3:
            q = "Manage closely"
        elif p >= 3:
            q = "Keep satisfied"
        elif i >= 3:
            q = "Keep informed"
        else:
            q = "Monitor"
        out.append({"name": s.get("name"), "power": p, "interest": i, "strategy": q})
    return out


def analyse(d):
    r = {"organisation": d.get("organisation", {})}
    if d.get("operating_model"):
        r["operating_model"] = operating_model(d["operating_model"])
    caps = d.get("capabilities") or []
    if caps:
        r["naming"] = lint_names(caps)
        r["heatmap"] = analyse_capabilities(caps, d.get("org_ai_readiness"))
    if d.get("initiatives") or d.get("objectives"):
        r["traceability"] = traceability(d.get("goals", []), d.get("objectives", []),
                                         d.get("initiatives", []), r.get("heatmap", []))
    if d.get("stakeholders"):
        r["stakeholders"] = stakeholder_grid(d["stakeholders"])
    return r

# ---------------------------------------------------------------- rendering


def _money(x):
    return f"{x:,.0f}"


def render_md(r):
    L = [f"# Business Architecture Analysis: {r['organisation'].get('name', 'Organisation')}\n"]
    om = r.get("operating_model")
    if om:
        L.append("## Operating model")
        if "error" in om:
            L.append(om["error"])
        else:
            L.append(f"**{om['model']}** (integration {om['integration']}, standardisation {om['standardisation']})\n")
            L.append(f"- Shares: {om['shares']}\n- EA focus: {om['ea_focus']}\n- AI focus: {om['ai_focus']}")
            if om["warning_signs"]:
                L.append("\nWarning signs of mismatch:")
                L += [f"- {s}" for s in om["warning_signs"]]
    if "naming" in r:
        L.append("\n## Capability map checks")
        if r["naming"]:
            L.append("| Id | Capability | Issue |\n|---|---|---|")
            L += [f"| {x['id']} | {x['name']} | {x['issue']} |" for x in r["naming"]]
        else:
            L.append("No naming, duplication, depth or ownership issues found.")
    if "heatmap" in r:
        L.append("\n## Heat map")
        L.append("| L1 | Capability (L2) | Imp | Perf | Risk | Action | Owner | Evidence |\n|---|---|---|---|---|---|---|---|")
        for c in sorted(r["heatmap"], key=lambda c: (c["l1"], c["name"] or "")):
            act = (c["action"] or "not scored") + (" + " + ", ".join(c["flags"]) if c["flags"] else "")
            L.append(f"| {c['l1']} | {c['name']} | {c['importance'] or '-'} | {c['performance'] or '-'} | "
                     f"{c['risk'] or '-'} | {act} | {c['owner'] or '**none**'} | "
                     f"{'provisional' if c['provisional'] else 'evidenced'} |")
        ai_rows = [c for c in r["heatmap"] if c["ai"]]
        if ai_rows:
            order = {"Pursue now": 0, "Fix data first": 1, "Opportunistic": 2, "Defer": 3, "Do not pursue": 4}
            ai_rows.sort(key=lambda c: (order[c["ai"]["position"]], -c["ai"]["value"]))
            L.append("\n## AI opportunities (value × feasibility)")
            L.append("| Capability | AI value | Feasibility | Position | Tier | Notes |\n|---|---|---|---|---|---|")
            for c in ai_rows:
                a = c["ai"]
                L.append(f"| {c['name']} | {a['value']} | {a['feasibility']} | **{a['position']}** | "
                         f"{a['tier'] if a['tier'] is not None else '?'} | {'; '.join(a['notes'])} |")
            L.append("\n_Value = 0.4·importance + 0.3·(6−performance) + 0.3·AI suitability; "
                     "feasibility = data readiness (averaged with org AI readiness if given). Tiers are provisional._")
    t = r.get("traceability")
    if t:
        L.append("\n## Strategy traceability (goal → objective → capability → initiative)")
        if t["pct_spend_traced"] is not None:
            L.append(f"- Spend traced to goals: **{t['pct_spend_traced']}%** "
                     f"({_money(t['spend_traced'])} of {_money(t['spend_total'])})")
        if t["pct_ai_spend_traced"] is not None:
            L.append(f"- AI spend traced to goals: **{t['pct_ai_spend_traced']}%** of {_money(t['ai_spend_total'])}")
        if t["findings"]:
            L.append("\nFindings:")
            L += [f"- {f}" for f in t["findings"]]
        else:
            L.append("\nChain complete; no findings.")
    if r.get("stakeholders"):
        L.append("\n## Stakeholder grid")
        L.append("| Stakeholder | Power | Interest | Strategy |\n|---|---|---|---|")
        L += [f"| {s['name']} | {s['power']} | {s['interest']} | {s['strategy']} |" for s in r["stakeholders"]]
    return "\n".join(L) + "\n"


def render_html(r):
    rows = r.get("heatmap", [])
    tiers = ["strategic", "core", "supporting", ""]
    by = {}
    for c in rows:
        by.setdefault(str(c["tier"]).lower(), {}).setdefault(c["l1"], []).append(c)
    title = html.escape(f"Capability heat map: {r['organisation'].get('name', '')}")
    parts = [f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>
<style>
:root{{--bg:#fff;--fg:#1d1d1f;--muted:#666;--card:#f6f6f8;--line:#ddd}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151517;--fg:#eee;--muted:#aaa;--card:#222226;--line:#333}}}}
body{{background:var(--bg);color:var(--fg);font:14px/1.4 system-ui,sans-serif;margin:0;padding:16px}}
h1{{font-size:20px}} h2{{font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin:20px 0 8px}}
.tier{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}}
.l1{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px}}
.l1 h3{{margin:0 0 6px;font-size:13px}}
.cap{{border-radius:6px;padding:6px 8px;margin:4px 0;color:#000;font-size:12px}}
.cap b{{display:block}} .ai{{font-size:11px;opacity:.85}}
.legend span{{display:inline-block;padding:2px 8px;border-radius:4px;margin-right:6px;color:#000;font-size:12px}}
</style></head><body><h1>{title}</h1><div class="legend">"""]
    parts += [f'<span style="background:{col}">{a}</span>' for a, col in ACTION_STYLE.items()]
    parts.append("</div>")
    for t in tiers:
        if t not in by:
            continue
        parts.append(f"<h2>{html.escape(t or 'other')}</h2><div class='tier'>")
        for l1, caps in by[t].items():
            parts.append(f"<div class='l1'><h3>{html.escape(l1)}</h3>")
            for c in caps:
                col = ACTION_STYLE.get(c["action"], "#e0e0e0")
                ai = c["ai"]
                ai_txt = f"<span class='ai'>AI: {ai['position']} (v {ai['value']}, f {ai['feasibility']})</span>" if ai else ""
                flag = " ⚠ risk" if c["flags"] else ""
                parts.append(f"<div class='cap' style='background:{col}'><b>{html.escape(c['name'] or '')}</b>"
                             f"{html.escape(c['action'] or 'not scored')}{flag}"
                             f"{' · provisional' if c['provisional'] else ''}<br>{ai_txt}</div>")
            parts.append("</div>")
        parts.append("</div>")
    parts.append("</body></html>")
    return "\n".join(parts)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", nargs="?")
    p.add_argument("--json", action="store_true", help="emit JSON")
    p.add_argument("--html", help="write an HTML capability heat map to this path")
    p.add_argument("--example", action="store_true", help="print an example input and exit")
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
    if a.html:
        with open(a.html, "w", encoding="utf-8") as fh:
            fh.write(render_html(r))
        print(f"Wrote {a.html}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
