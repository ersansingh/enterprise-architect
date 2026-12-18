#!/usr/bin/env python3
"""Transformation planner: R per app, plateau sequencing, change impact/ADKAR, M&A strategy, maturity.

Standard library only.

Usage:
    python scripts/transform_plan.py --example > transform-input.json
    python scripts/transform_plan.py transform-input.json          # markdown report
    python scripts/transform_plan.py transform-input.json --json   # machine-readable

Each section runs only when its key is present: applications, work_packages,
change_impact, mna, maturity. Rules mirror references/*.md; outputs are drafts
for stakeholder discussion, not decisions.
"""
import argparse
import json
import sys

LMH = {"L": 1, "M": 2, "H": 3, "LOW": 1, "MEDIUM": 2, "HIGH": 3}
DIMS = ["process", "systems", "roles_skills", "structure", "behaviour"]
ADKAR = ["awareness", "desire", "knowledge", "ability", "reinforcement"]
ADKAR_FIX = {
    "awareness": "explain why: business case and target-state story",
    "desire": "leaders and champions; answer 'what's in it for me' (for AI: address job fears, co-design)",
    "knowledge": "role-based training, playbooks, sandbox (for AI: literacy track, verifying outputs)",
    "ability": "coaching, floor-walkers, hypercare (for AI: supervised practice with HITL)",
    "reinforcement": "adoption KPIs, recognition, switch off the old tools",
}
MATURITY_Q = ["Agreed target state tied to strategy", "Transitions with exit criteria and KPIs",
              "An R decision for every legacy app", "Roadmap reviewed at least quarterly",
              "Architects working inside delivery teams", "Change impact assessed before each wave",
              "Benefits measured after go-live"]

EXAMPLE = {
    "organisation": {"name": "Meridian Freight Group (fictional)"},
    "applications": [
        {"name": "Legacy TMS (mainframe)", "needed": True, "saas_fit": False, "need_speed": False,
         "platform_changes_add_value": False, "ready": True, "run_cost": 2_400_000},
        {"name": "Regional depot tracker (x3)", "needed": False, "run_cost": 180_000},
        {"name": "HR system (NordLink)", "needed": True, "saas_fit": True, "run_cost": 220_000},
        {"name": "Billing engine", "needed": True, "saas_fit": False, "need_speed": True, "run_cost": 400_000},
        {"name": "Customer portal", "needed": True, "saas_fit": False, "need_speed": False,
         "platform_changes_add_value": True, "run_cost": 300_000},
        {"name": "Warehouse control (NordLink)", "needed": True, "ready": False, "run_cost": 500_000},
        {"name": "Route-planning GenAI pilot", "needed": True, "saas_fit": False, "need_speed": False,
         "platform_changes_add_value": True, "ai": True, "direct_model_calls": True, "run_cost": 60_000},
    ],
    "work_packages": {
        "plateaus": 3, "capacity_per_plateau": 4, "max_concurrent_per_unit": 2,
        "items": [
            {"id": "WP1", "name": "Integration / event streaming layer", "value": 4, "cost": 3, "risk": 2,
             "unit": "IT", "strategic": True},
            {"id": "WP2", "name": "Retire duplicate apps", "value": 4, "cost": 1, "risk": 1, "unit": "IT"},
            {"id": "WP3", "name": "Shipment data product + MDM", "value": 4, "cost": 3, "risk": 2, "unit": "Data",
             "depends_on": ["WP1"]},
            {"id": "WP4", "name": "Cloud TMS (refactor)", "value": 5, "cost": 5, "risk": 4, "unit": "Operations",
             "depends_on": ["WP1", "WP3"], "strategic": True},
            {"id": "WP5", "name": "AI ETA prediction (L1 advisory)", "value": 4, "cost": 2, "risk": 2,
             "unit": "Operations", "depends_on": ["WP3", "WP7"], "ai": True},
            {"id": "WP6", "name": "One customer portal", "value": 5, "cost": 3, "risk": 3, "unit": "Commercial",
             "depends_on": ["WP1"]},
            {"id": "WP7", "name": "AI platform (gateway, eval, observability)", "value": 3, "cost": 2, "risk": 2,
             "unit": "IT", "strategic": True},
            {"id": "WP8", "name": "AI exception rerouting (L2)", "value": 4, "cost": 3, "risk": 4,
             "unit": "Operations", "depends_on": ["WP5", "WP4"], "ai": True},
        ],
    },
    "change_impact": [
        {"group": "Customer service agents", "size": 900, "process": "H", "systems": "H", "roles_skills": "M",
         "structure": "L", "behaviour": "M",
         "adkar": {"awareness": 4, "desire": 3, "knowledge": 2, "ability": 2, "reinforcement": 2}},
        {"group": "Transport planners", "size": 400, "process": "H", "systems": "H", "roles_skills": "H",
         "structure": "M", "behaviour": "H", "ai_decision_authority": "H",
         "adkar": {"awareness": 4, "desire": 2, "knowledge": 3, "ability": 2, "reinforcement": 2}},
        {"group": "Finance", "size": 150, "process": "M", "systems": "M", "roles_skills": "L", "structure": "L",
         "behaviour": "L",
         "adkar": {"awareness": 4, "desire": 4, "knowledge": 4, "ability": 4, "reinforcement": 3}},
    ],
    "mna": {"deal_type": "horizontal", "capabilities": [
        {"capability": "Finance / ERP", "acquirer": 5, "target": 2, "synergy_needed": True},
        {"capability": "HR", "acquirer": 4, "target": 2, "synergy_needed": True},
        {"capability": "Warehousing", "acquirer": 3, "target": 4, "synergy_needed": True},
        {"capability": "Route optimisation (AI)", "acquirer": 2, "target": 4, "synergy_needed": False,
         "target_differentiator": True},
        {"capability": "Customer portal", "acquirer": 2, "target": 2, "synergy_needed": True},
    ]},
    "maturity": [3, 2, 2, 2, 3, 1, 2],
}


def disposition(app):
    if app.get("ready") is False:
        r, why = "Retain", "not ready yet; revisit next cycle"
    elif app.get("needed") is False:
        r, why = "Retire", "no longer needed; archive the data"
    elif app.get("saas_fit"):
        r, why = "Repurchase", "SaaS meets the need; migrate the data"
    elif app.get("need_speed"):
        r, why = "Rehost", "speed with minimal change"
    elif app.get("platform_changes_add_value"):
        r, why = "Replatform", "small platform changes add value"
    else:
        r, why = "Refactor", "re-architect to cloud-native"
    notes = []
    if app.get("ai"):
        if app.get("direct_model_calls"):
            notes.append("move model calls behind the LLM gateway; add evaluation and guardrails")
        if r == "Retire":
            notes.append("delete provider-held data, prompts and indexes")
        notes.append("register in AI register; define production and kill criteria")
    if r == "Refactor":
        notes.append("consider AI-assisted code comprehension with characterisation tests")
    return {"name": app.get("name"), "r": r, "why": why, "notes": notes, "run_cost": app.get("run_cost")}


def sequence(wp):
    items = {w["id"]: w for w in wp.get("items", [])}
    n_plat = wp.get("plateaus", 3)
    cap = wp.get("capacity_per_plateau", 99)
    unit_cap = wp.get("max_concurrent_per_unit", 99)
    errors = []
    for w in items.values():
        for d in w.get("depends_on", []):
            if d not in items:
                errors.append(f"{w['id']} depends on unknown {d}")
    # cycle detection
    state = {}

    def visit(i, stack):
        if state.get(i) == 1:
            errors.append("dependency cycle: " + " -> ".join(stack + [i]))
            return
        if state.get(i) == 2:
            return
        state[i] = 1
        for d in items[i].get("depends_on", []):
            if d in items:
                visit(d, stack + [i])
        state[i] = 2

    for i in items:
        visit(i, [])
    if errors:
        return {"errors": sorted(set(errors))}

    def score(w):
        return w.get("value", 3) * 2 - w.get("cost", 3) - w.get("risk", 3) + (2 if w.get("strategic") else 0)

    placed, plan = {}, {p: [] for p in range(1, n_plat + 1)}
    overflow = []
    remaining = sorted(items.values(), key=lambda w: -score(w))
    while remaining:
        progressed = False
        for w in list(remaining):
            deps = w.get("depends_on", [])
            if any(d not in placed for d in deps):
                continue
            earliest = max([placed[d] + 1 for d in deps], default=1)
            p = earliest
            while p <= n_plat and (len(plan[p]) >= cap or
                                   sum(1 for x in plan[p] if x.get("unit") == w.get("unit")) >= unit_cap):
                p += 1
            if p > n_plat:
                overflow.append(w["id"])
                placed[w["id"]] = n_plat + 1
            else:
                plan[p].append(w)
                placed[w["id"]] = p
            remaining.remove(w)
            progressed = True
        if not progressed:
            break
    warnings = []
    if not 3 <= n_plat <= 4:
        warnings.append(f"{n_plat} plateaus - keep 3-4")
    for p, ws in plan.items():
        if not ws:
            warnings.append(f"Plateau {p} is empty - merge or rebalance")
        elif not any(w.get("value", 0) >= 4 for w in ws):
            warnings.append(f"Plateau {p} has no high-value work package - each plateau should deliver value")
    for w in items.values():
        if w.get("ai") and not w.get("depends_on"):
            warnings.append(f"{w['id']} is an AI work package with no declared data/platform dependencies")
    return {"plateaus": {p: [{"id": w["id"], "name": w["name"], "score": score(w), "unit": w.get("unit"),
                               "ai": bool(w.get("ai"))} for w in ws] for p, ws in plan.items()},
            "overflow": overflow, "warnings": warnings}


def impact(groups):
    out = []
    for g in groups:
        dims = {d: LMH.get(str(g.get(d, "L")).upper(), 1) for d in DIMS}
        total = sum(dims.values())
        level = "High" if total >= 11 else "Medium" if total >= 8 else "Low"
        ad = g.get("adkar") or {}
        barrier = next((k for k in ADKAR if (ad.get(k) or 0) < 3), None) if ad else None
        avg = round(sum(ad.get(k, 0) for k in ADKAR) / 5, 1) if ad else None
        ready = bool(ad) and barrier is None and avg >= 3.5
        out.append({"group": g.get("group"), "size": g.get("size"), "dims": dims, "total": total, "level": level,
                    "ai_decision_authority": g.get("ai_decision_authority"), "adkar_avg": avg,
                    "barrier": barrier, "fix": ADKAR_FIX.get(barrier), "go_live_ready": ready})
    return sorted(out, key=lambda x: (-x["total"], -(x["size"] or 0)))


def mna_strategy(c, deal_type):
    a, t = c.get("acquirer", 3), c.get("target", 3)
    syn = c.get("synergy_needed", True)
    if (c.get("target_differentiator") and not syn) or deal_type == "diversified":
        return "Preservation", "target capability is a differentiator / diversified deal; link reporting only"
    if a >= 4 and a >= t + 1:
        return "Absorption", "acquirer platform is mature; retire target app for cost synergy"
    if a <= 2 and t <= 2:
        return "Best-of-breed / transformation", "both estates dated; design a new combined platform"
    if a >= 3 and t >= 3 and syn:
        return "Symbiosis", "both strong; link via API layer, shared identity and MDM"
    winner = "target" if t > a else "acquirer"
    return "Best-of-breed", f"select per capability on agreed criteria ({winner} scores higher)"


def maturity(scores):
    s = [max(1, min(5, int(x))) for x in scores[:7]]
    if len(s) < 7:
        return {"error": f"need 7 scores, got {len(s)}"}
    total = sum(s)
    band = "Level 1-2 (Ad hoc / Defined)" if total <= 14 else "Level 3 (Managed)" if total <= 25 \
        else "Level 4-5 (Integrated / Adaptive)"
    weakest = sorted(zip(MATURITY_Q, s), key=lambda x: x[1])[:3]
    return {"total": total, "band": band, "weakest": weakest}


def analyse(d):
    r = {"organisation": d.get("organisation", {})}
    if d.get("applications"):
        disp = [disposition(a) for a in d["applications"]]
        counts = {}
        for x in disp:
            counts[x["r"]] = counts.get(x["r"], 0) + 1
        retired_cost = sum(x["run_cost"] or 0 for x in disp if x["r"] == "Retire")
        r["dispositions"] = {"apps": disp, "counts": counts, "retire_run_cost": retired_cost}
    if d.get("work_packages"):
        r["roadmap"] = sequence(d["work_packages"])
    if d.get("change_impact"):
        r["change_impact"] = impact(d["change_impact"])
    if d.get("mna"):
        m = d["mna"]
        r["mna"] = [{"capability": c.get("capability"), "strategy": s, "why": w}
                    for c in m.get("capabilities", []) for s, w in [mna_strategy(c, m.get("deal_type"))]]
    if d.get("maturity"):
        r["maturity"] = maturity(d["maturity"])
    return r


def render_md(r):
    L = [f"# Transformation Plan: {r['organisation'].get('name', 'Organisation')}\n"]
    ds = r.get("dispositions")
    if ds:
        L.append("## Application disposition matrix (an R per app)")
        L.append("| Application | R | Why | Notes |\n|---|---|---|---|")
        L += [f"| {x['name']} | **{x['r']}** | {x['why']} | {'; '.join(x['notes']) or '-'} |" for x in ds["apps"]]
        L.append("\nCounts: " + ", ".join(f"{k} {v}" for k, v in ds["counts"].items())
                 + f". Run cost of retirements: {ds['retire_run_cost']:,}. Retire before you migrate.")
    rm = r.get("roadmap")
    if rm:
        L.append("\n## Plateau sequencing (draft)")
        if rm.get("errors"):
            L += [f"- **Error:** {e}" for e in rm["errors"]]
        else:
            for p, ws in rm["plateaus"].items():
                L.append(f"**Plateau {p}:** " + (", ".join(f"{w['id']} {w['name']}{' [AI]' if w['ai'] else ''} "
                                                         f"(score {w['score']})" for w in ws) or "-"))
            if rm["overflow"]:
                L.append(f"Beyond plateau horizon (capacity/dependencies): {', '.join(rm['overflow'])}")
            L += [f"- Warning: {w}" for w in rm["warnings"]]
    ci = r.get("change_impact")
    if ci:
        L.append("\n## Change impact and ADKAR")
        L.append("| Group | Size | P | S | R&S | Str | Beh | Impact | ADKAR avg | Barrier | Go-live ready | Next action |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for x in ci:
            dm = x["dims"]
            imp = x["level"] + (f" (+AI authority {x['ai_decision_authority']})" if x["ai_decision_authority"] else "")
            L.append(f"| {x['group']} | {x['size']} | {dm['process']} | {dm['systems']} | {dm['roles_skills']} | "
                     f"{dm['structure']} | {dm['behaviour']} | {imp} | {x['adkar_avg']} | {x['barrier'] or '-'} | "
                     f"{'yes' if x['go_live_ready'] else '**no**'} | {x['fix'] or 'reinforce and sustain'} |")
        L.append("\n_Barrier = first ADKAR element below 3; fix it before later elements. "
                 "Ready = no element below 3 and average >= 3.5._")
    mn = r.get("mna")
    if mn:
        L.append("\n## M&A integration strategy per capability")
        L.append("| Capability | Strategy | Why |\n|---|---|---|")
        L += [f"| {x['capability']} | **{x['strategy']}** | {x['why']} |" for x in mn]
    m = r.get("maturity")
    if m:
        L.append("\n## Transformation maturity")
        if "error" in m:
            L.append(m["error"])
        else:
            L.append(f"Total {m['total']} / 35 → **{m['band']}**")
            L.append("Weakest: " + "; ".join(f"{q} ({s})" for q, s in m["weakest"]))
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
