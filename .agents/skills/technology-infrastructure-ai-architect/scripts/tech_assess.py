#!/usr/bin/env python3
"""Technology architecture assessor: maturity, radar, 7R + waves, placement,
platform fit and LLM self-host vs API break-even.

Standard library only.

Usage:
    python scripts/tech_assess.py --example > input.json          # starter input
    python scripts/tech_assess.py input.json                      # markdown report
    python scripts/tech_assess.py input.json --json               # machine-readable
    python scripts/tech_assess.py input.json --svg radar.svg      # also draw the radar

Every section of the input is optional; the report covers what is supplied.
Values the script had to assume are labelled ASSUMED. Output is a reasoned
starting point for the architect to explain or override, not a verdict.
Exit code 1 if the input has errors.
"""
import argparse
import json
import math
import sys

# --------------------------------------------------------------------------
# Reference data (Module 4 + references/*.md)
# --------------------------------------------------------------------------

MATURITY_LEVELS = {
    1: ("Initial", "Manual builds and tickets; no standard platform."),
    2: ("Repeatable", "Scripts, templates and a first landing zone."),
    3: ("Defined", "IaC standard, approved platforms, radar published."),
    4: ("Managed", "GitOps and policy as code everywhere; cost per workload tracked."),
    5: ("Optimised", "Self-service platform, automated fleets; radar drives the roadmap."),
}

MATURITY_DIMENSIONS = {
    "placement": "Is there a written, followed cloud placement policy?",
    "automation": "What share of infrastructure changes go through code?",
    "platforms": "How many container platforms run, and is each justified?",
    "edge": "Can one Git commit safely update every site?",
    "governance": "Does the radar actually block Hold technologies?",
    "ai_platform": "Is there a governed path from model to production (gateway, serving, GPU quotas, eval gates, unit cost)?",
}

NEXT_STEP = {
    "placement": {1: "Write placement principles and get them approved by the design authority.",
                  2: "Enforce placement principles at design review; approve new providers only there.",
                  3: "Track exceptions; publish placement decisions per workload in the repository.",
                  4: "Automate placement checks as policy as code (allowed regions, providers)."},
    "automation": {1: "Pick an IaC standard and build the first landing zone in code.",
                   2: "Make production consoles read-only; import existing resources; module registry.",
                   3: "GitOps for clusters and policy as code before merge; drift detection.",
                   4: "Self-service golden paths; track environment lead time in hours."},
    "platforms": {1: "Inventory every container platform and justify or plan to retire each.",
                  2: "Standardise one platform per tier and one management plane.",
                  3: "Define tenancy, quotas and GPU pools; platform as a product.",
                  4: "Automated fleet management and upgrades across tiers."},
    "edge": {1: "Define site classes and a blueprint; stop hand-built sites.",
             2: "Zero-touch provisioning and a GitOps agent at each site.",
             3: "Fleet GitOps in rings with automatic halt on health regression.",
             4: "One commit safely updates every site, including AI models, with rollback."},
    "governance": {1: "Publish radar v1 with ring rules; name the design authority.",
                   2: "Link rings to rules: Adopt in golden paths, Hold needs a dispensation.",
                   3: "Hold items enforced as policy-as-code denies; quarterly radar cadence.",
                   4: "Radar drives the roadmap: Hold items get retirement work packages."},
    "ai_platform": {1: "Mandate an approved-provider list and one LLM gateway; register all AI use.",
                    2: "Standard model-serving service, model registry, GPU pool with quotas.",
                    3: "Promote models/prompts via GitOps with eval gates; AI observability; unit cost.",
                    4: "Self-service model platform; automated retraining/evaluation; capacity from demand."},
}

RADAR_WEIGHTS = {
    "business_value": 0.30,
    "architecture_fit": 0.20,
    "maturity": 0.20,
    "skills_cost": 0.15,
    "risk_exit": 0.15,
}
QUADRANTS = ["Techniques", "Tools", "Platforms", "Infrastructure"]
RINGS = ["Adopt", "Trial", "Assess", "Hold"]

SEVEN_R = ["Retire", "Retain", "Rehost", "Relocate", "Replatform", "Repurchase", "Refactor"]
MOVING_R = {"Rehost", "Relocate", "Replatform", "Repurchase", "Refactor"}
CRIT_WEIGHT = {"low": 1, "medium": 2, "high": 3}

AI_TYPES = {"ai_training", "ai_finetune", "ai_batch_inference", "ai_realtime_inference", "rag", "agent", "edge_ai"}

HOURS_PER_MONTH = 730


# --------------------------------------------------------------------------
# Example input
# --------------------------------------------------------------------------

EXAMPLE = {
    "organisation": "Kestrel Logistics (example)",
    "maturity": {"placement": 1, "automation": 1, "platforms": 2, "edge": 1, "governance": 1, "ai_platform": 1},
    "radar": [
        {"name": "Managed Kubernetes", "quadrant": "Platforms", "trialled": True,
         "scores": {"business_value": 5, "architecture_fit": 4, "maturity": 5, "skills_cost": 4, "risk_exit": 4}},
        {"name": "Terraform / OpenTofu", "quadrant": "Tools", "trialled": True,
         "scores": {"business_value": 5, "architecture_fit": 5, "maturity": 5, "skills_cost": 4, "risk_exit": 4}},
        {"name": "Argo CD / Flux", "quadrant": "Tools",
         "scores": {"business_value": 4, "architecture_fit": 4, "maturity": 4, "skills_cost": 3, "risk_exit": 4}},
        {"name": "K3s edge fleets", "quadrant": "Infrastructure",
         "scores": {"business_value": 4, "architecture_fit": 4, "maturity": 3, "skills_cost": 3, "risk_exit": 4}},
        {"name": "Wasm at the edge", "quadrant": "Infrastructure",
         "scores": {"business_value": 2, "architecture_fit": 3, "maturity": 2, "skills_cost": 2, "risk_exit": 3}},
        {"name": "Hand-built VMs", "quadrant": "Infrastructure", "in_estate": True,
         "scores": {"business_value": 1, "architecture_fit": 1, "maturity": 4, "skills_cost": 2, "risk_exit": 2}},
        {"name": "LLM gateway", "quadrant": "Platforms",
         "scores": {"business_value": 4, "architecture_fit": 5, "maturity": 3, "skills_cost": 3, "risk_exit": 4}},
        {"name": "Direct provider API keys in apps", "quadrant": "Techniques", "in_estate": True,
         "scores": {"business_value": 2, "architecture_fit": 1, "maturity": 3, "skills_cost": 3, "risk_exit": 1}},
    ],
    "portfolio": {
        "deadline_months": 24,
        "wave_capacity": 4,
        "apps": [
            {"id": "A1", "name": "Legacy rate calculator", "active_users": 0, "hosting": "physical", "annual_run_cost": 42000},
            {"id": "A2", "name": "Old CRM", "active_users": 120, "duplicate_of": "A9", "hosting": "vmware", "annual_run_cost": 65000},
            {"id": "A3", "name": "Warehouse management", "active_users": 4000, "hosting": "vmware", "business_value": 5,
             "change_frequency": "high", "criticality": "high", "complexity": 5, "dependencies": ["A4"]},
            {"id": "A4", "name": "Inventory DB", "active_users": 50, "hosting": "physical", "os_or_db_eol": True,
             "criticality": "high", "complexity": 3},
            {"id": "A5", "name": "HR intranet", "active_users": 9000, "hosting": "vmware", "saas_alternative": True,
             "business_value": 2, "criticality": "low", "complexity": 2},
            {"id": "A6", "name": "Fleet telematics ingest", "active_users": 30, "hosting": "vmware", "criticality": "medium",
             "complexity": 2, "dependencies": ["A7"]},
            {"id": "A7", "name": "Telematics reporting", "active_users": 200, "hosting": "vmware", "criticality": "low",
             "complexity": 1},
            {"id": "A8", "name": "Billing (mainframe)", "active_users": 300, "hosting": "mainframe", "criticality": "high",
             "complexity": 5},
            {"id": "A9", "name": "SaaS CRM", "active_users": 500, "hosting": "cloud", "decision": "Retain"},
            {"id": "A10", "name": "Customer portal", "active_users": 20000, "hosting": "vmware", "business_value": 4,
             "needs_scale": True, "criticality": "high", "complexity": 4, "dependencies": ["A8"],
             "loose_dependencies": ["A3"]},
        ],
    },
    "placement": {
        "defaults": {"cloud_rtt_ms": 60, "hub_rtt_ms": 15},
        "workloads": [
            {"name": "Dock pallet vision", "type": "edge_ai", "latency_ms_required": 50, "raw_data_gb_per_day": 800,
             "uplink_mbps": 100, "must_run_offline": True, "data_must_stay_on_site": True, "sites": 160},
            {"name": "Shipment-status assistant (RAG)", "type": "rag", "residency_country": "UK", "spiky": True},
            {"name": "Demand forecast training", "type": "ai_training", "spiky": True},
            {"name": "Billing", "type": "app", "mainframe_coupled": True},
            {"name": "Route optimisation API", "type": "app", "latency_ms_required": 40, "sites": 160},
        ],
    },
    "platform": [
        {"tier": "cloud", "clouds": ["azure"], "platform_skills": "medium", "regulated": False},
        {"tier": "datacentre", "regulated": True, "vendor_support_required": True},
        {"tier": "edge", "sites": 160, "dc_standard": "openshift"},
    ],
    "ai_capacity": [
        {"name": "Shipment-status assistant",
         "monthly_input_tokens": 900000000, "monthly_output_tokens": 150000000,
         "api_price_in_per_m": 3.0, "api_price_out_per_m": 15.0,
         "gpu_hourly_cost": 4.0, "gpus_per_replica": 2, "replica_tokens_per_sec": 2500,
         "target_utilization": 0.5, "min_replicas": 2, "ops_monthly_cost": 8000,
         "note": "Prices and throughput are placeholders - verify current pricing and measure throughput."},
    ],
}


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def fmt_money(v):
    return f"{v:,.0f}"


# --------------------------------------------------------------------------
# Maturity
# --------------------------------------------------------------------------

def assess_maturity(m, rep):
    scores = {}
    for dim, val in m.items():
        if dim not in MATURITY_DIMENSIONS:
            rep.err(f"maturity: unknown dimension '{dim}' (allowed: {', '.join(MATURITY_DIMENSIONS)})")
            continue
        if val is None or (isinstance(val, str) and val.lower() in ("n/a", "na")):
            continue
        if not _num(val) or not 1 <= val <= 5:
            rep.err(f"maturity: '{dim}' must be 1-5 or 'n/a', got {val!r}")
            continue
        scores[dim] = val
    if not scores:
        return None
    core = {k: v for k, v in scores.items() if k != "ai_platform"}
    avg = sum(core.values()) / len(core) if core else None
    level = max(1, min(5, int(math.floor(avg)))) if avg is not None else None
    ordered = sorted(scores.items(), key=lambda kv: (kv[1], kv[0]))
    lowest_val = ordered[0][1]
    priorities = [k for k, v in ordered if v == lowest_val]
    steps = []
    for dim, val in ordered:
        if val < 5:
            steps.append({"dimension": dim, "score": val,
                          "next": NEXT_STEP[dim].get(int(math.floor(val)), "Sustain and harvest patterns.")})
    result = {
        "scores": scores,
        "average_core": round(avg, 2) if avg is not None else None,
        "level": level,
        "level_name": MATURITY_LEVELS[level][0] if level else None,
        "target_12m": round(min(5, avg + 1), 1) if avg is not None else None,
        "priority_dimensions": priorities,
        "next_steps": steps,
    }
    if "ai_platform" in scores and avg is not None and scores["ai_platform"] < avg:
        result["ai_note"] = ("AI platform readiness is below core technology maturity: put the LLM gateway, "
                             "standard serving and eval gates early in the roadmap.")
    return result


# --------------------------------------------------------------------------
# Radar
# --------------------------------------------------------------------------

def assess_radar(blips, rep):
    out = []
    for i, b in enumerate(blips, 1):
        name = b.get("name") or f"blip-{i}"
        q = b.get("quadrant")
        if q not in QUADRANTS:
            rep.err(f"radar: '{name}' quadrant must be one of {QUADRANTS}, got {q!r}")
            continue
        sc = b.get("scores", {})
        missing = [c for c in RADAR_WEIGHTS if c not in sc]
        bad = [c for c in RADAR_WEIGHTS if c in sc and (not _num(sc[c]) or not 1 <= sc[c] <= 5)]
        if missing or bad:
            rep.err(f"radar: '{name}' needs scores 1-5 for {', '.join(missing + bad)}")
            continue
        score = round(sum(sc[c] * w for c, w in RADAR_WEIGHTS.items()), 2)
        if score >= 4.0:
            ring = "Adopt" if b.get("trialled") else "Trial"
            rule = "Adopt (trial completed)" if b.get("trialled") else ">= 4.0 but not yet trialled here: Trial first, then Adopt"
        elif score >= 3.0:
            ring, rule = "Trial", "3.0-3.9: Trial with a named team and exit criteria"
        else:
            if b.get("in_estate"):
                ring, rule = "Hold", "< 3.0 and already in the estate: Hold (block new use, plan retirement)"
            else:
                ring, rule = "Assess", "< 3.0 and new: Assess (time-boxed exploration only)"
        flags = []
        if sc["risk_exit"] <= 2 and ring != "Hold":
            flags.append("low risk/exit score: document the exit path before any use")
        cur = b.get("current_ring")
        if cur and cur in RINGS and cur != ring:
            flags.append(f"moves from {cur} to {ring}")
        out.append({"id": len(out) + 1, "name": name, "quadrant": q, "score": score, "ring": ring,
                    "rule": rule, "flags": flags})
    return out


def radar_svg(blips, title="Technology radar"):
    W, H = 980, 720
    cx, cy = 320, 370
    radii = [110, 180, 240, 290]  # outer radius of Adopt, Trial, Assess, Hold
    # quadrant angle ranges (degrees, SVG y-down): Techniques TL, Tools TR, Platforms BL, Infrastructure BR
    qang = {"Techniques": (180, 270), "Tools": (270, 360), "Platforms": (90, 180), "Infrastructure": (0, 90)}
    colors = {"Adopt": "#1b7f3b", "Trial": "#1f5fbf", "Assess": "#b7791f", "Hold": "#b03a2e"}
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
             'font-family="Segoe UI, Helvetica, Arial, sans-serif">',
             f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
             f'<text x="20" y="30" font-size="20" font-weight="bold" fill="#222">{_esc(title)}</text>']
    for i in range(len(radii) - 1, -1, -1):
        shade = ["#eef5ee", "#f2f5fa", "#faf6ee", "#faf0ef"][i]
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{radii[i]}" fill="{shade}" stroke="#bbb"/>')
    parts.append(f'<line x1="{cx - radii[-1]}" y1="{cy}" x2="{cx + radii[-1]}" y2="{cy}" stroke="#999"/>')
    parts.append(f'<line x1="{cx}" y1="{cy - radii[-1]}" x2="{cx}" y2="{cy + radii[-1]}" stroke="#999"/>')
    inner = [0] + radii[:-1]
    for i, ring in enumerate(RINGS):
        y = cy - (inner[i] + radii[i]) / 2
        parts.append(f'<text x="{cx + 4}" y="{y:.0f}" font-size="11" fill="#666">{ring}</text>')
    top, bot = cy - radii[-1] - 8, cy + radii[-1] + 20
    for label, x, anchor, y in (("Techniques", cx - radii[-1], "start", top), ("Tools", cx + radii[-1], "end", top),
                                ("Platforms", cx - radii[-1], "start", bot),
                                ("Infrastructure", cx + radii[-1], "end", bot)):
        parts.append(f'<text x="{x}" y="{y}" font-size="14" font-weight="bold" text-anchor="{anchor}" '
                     f'fill="#444">{label}</text>')
    # place blips: spread evenly by angle within quadrant+ring bucket
    buckets = {}
    for b in blips:
        buckets.setdefault((b["quadrant"], b["ring"]), []).append(b)
    for (q, ring), items in buckets.items():
        a0, a1 = qang[q]
        ri = RINGS.index(ring)
        r_in, r_out = inner[ri], radii[ri]
        n = len(items)
        for k, b in enumerate(items):
            ang = math.radians(a0 + (a1 - a0) * (k + 1) / (n + 1))
            rr = r_in + (r_out - r_in) * (0.35 + 0.3 * ((k % 3) / 2))
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{colors[ring]}"/>')
            parts.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="11" text-anchor="middle" fill="#fff" '
                         f'font-weight="bold">{b["id"]}</text>')
    # legend
    lx, ly = 650, 70
    parts.append(f'<text x="{lx}" y="{ly}" font-size="14" font-weight="bold" fill="#222">Blips (score, ring)</text>')
    for j, b in enumerate(blips):
        yy = ly + 22 + j * 20
        parts.append(f'<circle cx="{lx + 8}" cy="{yy - 4}" r="8" fill="{colors[b["ring"]]}"/>')
        parts.append(f'<text x="{lx + 8}" y="{yy}" font-size="9" text-anchor="middle" fill="#fff">{b["id"]}</text>')
        parts.append(f'<text x="{lx + 22}" y="{yy}" font-size="12" fill="#222">{_esc(b["name"])} '
                     f'({b["score"]:.2f}, {b["ring"]})</text>')
    parts.append(f'<text x="20" y="{H - 14}" font-size="11" fill="#666">Score = 30% value + 20% fit + 20% maturity + '
                 '15% skills/cost + 15% risk/exit. &gt;= 4.0 Adopt after a trial; 3.0-3.9 Trial; &lt; 3.0 Assess or Hold.</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --------------------------------------------------------------------------
# Portfolio: 7R + move groups + waves
# --------------------------------------------------------------------------

def suggest_r(app, deadline_months):
    if app.get("decision"):
        d = app["decision"]
        return d, "Decision given in input", "GIVEN"
    if app.get("active_users") == 0:
        return "Retire", "No active users: switch it off (pure saving)", "DERIVED"
    if app.get("duplicate_of"):
        return "Retire", f"Duplicate of {app['duplicate_of']}: consolidate onto it", "DERIVED"
    if app.get("recently_invested"):
        return "Retain", "Recently invested: revisit later", "DERIVED"
    if app.get("not_ready"):
        return "Retain", "Not ready to move: revisit later", "DERIVED"
    if app.get("hosting") == "mainframe" and not app.get("modernisation_plan"):
        return "Retain", "Mainframe with no modernisation plan: retain and plan separately", "DERIVED"
    bv = app.get("business_value")
    if app.get("saas_alternative") and (bv is None or bv <= 3):
        return "Repurchase", "Commodity capability with a SaaS alternative", "DERIVED"
    if bv is not None and bv >= 4 and (app.get("needs_scale") or app.get("change_frequency") == "high"):
        return "Refactor", "High business value and needs scale or frequent change", "DERIVED"
    if app.get("hosting") == "vmware" and deadline_months is not None and deadline_months <= 12:
        return "Relocate", "VMware estate under a hard deadline: move unchanged to cloud VMware", "DERIVED"
    if app.get("os_or_db_eol") or app.get("managed_db_candidate"):
        return "Replatform", "OS/DB end-of-life or managed-database candidate", "DERIVED"
    return "Rehost", "No stronger driver: lift and shift, then right-size", "DERIVED"


def assess_portfolio(p, rep):
    apps = p.get("apps", [])
    deadline = p.get("deadline_months")
    capacity = p.get("wave_capacity", 10)
    pilot_max = p.get("pilot_max_apps", 5)
    if "wave_capacity" not in p:
        rep.warn("portfolio: wave_capacity not given; ASSUMED 10 apps per wave")
    ids = {}
    for a in apps:
        if "id" not in a:
            rep.err(f"portfolio: app without id: {a.get('name', a)}")
            continue
        if a["id"] in ids:
            rep.err(f"portfolio: duplicate app id {a['id']}")
        ids[a["id"]] = a
    register = []
    decision = {}
    for aid, a in ids.items():
        r, why, label = suggest_r(a, deadline)
        if r not in SEVEN_R:
            rep.err(f"portfolio: {aid} decision '{r}' is not one of {SEVEN_R}")
            continue
        crit = a.get("criticality", "medium")
        if crit not in CRIT_WEIGHT:
            rep.err(f"portfolio: {aid} criticality must be low/medium/high")
            crit = "medium"
        decision[aid] = r
        register.append({"id": aid, "name": a.get("name", aid), "r": r, "reason": why, "label": label,
                         "criticality": crit, "complexity": a.get("complexity", 3),
                         "annual_run_cost": a.get("annual_run_cost")})
    # dependency checks
    for aid, a in ids.items():
        for kind in ("dependencies", "loose_dependencies"):
            for d in a.get(kind, []):
                if d not in ids:
                    rep.err(f"portfolio: {aid} {kind} references unknown app '{d}'")
                    continue
                if aid in decision and decision.get(d) == "Retire" and decision[aid] != "Retire":
                    rep.warn(f"portfolio: {aid} depends on {d}, which is to be retired: remove or replace the dependency first")
                if (kind == "dependencies" and decision.get(aid) in MOVING_R
                        and decision.get(d) == "Retain"):
                    rep.warn(f"portfolio: {aid} moves ({decision[aid]}) but has a tight dependency on retained {d}: "
                             "plan hybrid connectivity and latency testing, or revisit one decision")
    # move groups (union-find over tight deps among moving apps)
    parent = {aid: aid for aid in decision if decision[aid] in MOVING_R}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for aid in list(parent):
        for d in ids[aid].get("dependencies", []):
            if d in parent:
                ra, rb = find(aid), find(d)
                if ra != rb:
                    parent[ra] = rb
    groups = {}
    for aid in parent:
        groups.setdefault(find(aid), []).append(aid)
    reg_by_id = {r["id"]: r for r in register}

    def risk(members):
        cw = max(CRIT_WEIGHT[reg_by_id[m]["criticality"]] for m in members)
        cx = sum(reg_by_id[m]["complexity"] for m in members) / len(members)
        return cw * 2 + cx + 0.1 * len(members)

    glist = [sorted(g) for g in groups.values()]
    glist.sort(key=lambda g: (risk(g), g))
    waves = []
    retire_ids = sorted(aid for aid, r in decision.items() if r == "Retire")
    if retire_ids:
        waves.append({"wave": 0, "purpose": "Retire first (decommission, archive data per retention)", "apps": retire_ids})
    pilot = None
    factory_r = {"Rehost", "Relocate", "Replatform"}
    for prefer_factory in (True, False):
        for g in glist:
            if prefer_factory and not all(decision[m] in factory_r for m in g):
                continue
            if len(g) <= pilot_max and max(CRIT_WEIGHT[reg_by_id[m]["criticality"]] for m in g) < 3:
                pilot = g
                break
        if pilot:
            break
    if pilot is None and glist:
        pilot = glist[0]
        rep.warn("portfolio: no low/medium-criticality move group small enough for a pilot; lowest-risk group used")
    rest = [g for g in glist if g is not pilot]
    if pilot:
        waves.append({"wave": 1, "purpose": "Pilot: learn, refine runbooks and the factory", "apps": pilot,
                      "move_groups": [pilot]})
    current = None
    for g in rest:
        if current is None or len(current["apps"]) + len(g) > capacity:
            if current:
                waves.append(current)
            current = {"wave": len([w for w in waves if w["wave"] > 0]) + 1, "purpose": "Migration factory",
                       "apps": [], "move_groups": []}
        current["apps"].extend(g)
        current["move_groups"].append(g)
        if len(g) > capacity:
            rep.warn(f"portfolio: move group {g} exceeds wave capacity {capacity}; it gets its own wave")
    if current:
        waves.append(current)
    counts = {r: sum(1 for x in register if x["r"] == r) for r in SEVEN_R}
    retire_saving = sum((x["annual_run_cost"] or 0) for x in register if x["r"] == "Retire")
    retire_costs_known = all(x["annual_run_cost"] is not None for x in register if x["r"] == "Retire")
    retained = [x["id"] for x in register
                if x["r"] == "Retain" and ids[x["id"]].get("hosting") not in ("cloud", "saas")]
    if retained and deadline is not None:
        rep.warn(f"portfolio: retained apps {retained} still need a destination and date if the facility closes "
                 f"within {deadline} months")
    return {"register": register, "counts": counts, "waves": waves,
            "retire_annual_saving": retire_saving, "retire_saving_complete": retire_costs_known,
            "move_groups": glist}


# --------------------------------------------------------------------------
# Placement
# --------------------------------------------------------------------------

def assess_placement(pl, rep):
    defaults = pl.get("defaults", {})
    out = []
    for w in pl.get("workloads", []):
        name = w.get("name", "workload")
        wtype = w.get("type", "app")
        assumed = []
        cloud_rtt = w.get("cloud_rtt_ms", defaults.get("cloud_rtt_ms"))
        if cloud_rtt is None:
            cloud_rtt = 60
            assumed.append("cloud round trip 60 ms")
        hub_rtt = w.get("hub_rtt_ms", defaults.get("hub_rtt_ms"))
        if hub_rtt is None:
            hub_rtt = 15
            assumed.append("regional hub round trip 15 ms")
        reasons, edge_tests = [], []
        lat = w.get("latency_ms_required")
        if _num(lat) and lat < cloud_rtt:
            edge_tests.append("latency")
            reasons.append(f"needs {lat} ms; cloud round trip ~{cloud_rtt} ms is too slow")
        raw, up = w.get("raw_data_gb_per_day"), w.get("uplink_mbps")
        if _num(raw) and _num(up) and up > 0:
            cap = up * 10.8  # GB/day at full line rate
            if raw > 0.5 * cap:
                edge_tests.append("bandwidth")
                reasons.append(f"raw data {raw} GB/day exceeds 50% of uplink capacity (~{cap:.0f} GB/day)")
        if w.get("data_must_stay_on_site"):
            edge_tests.append("on-site data")
            reasons.append("data must stay on site")
        if w.get("must_run_offline"):
            edge_tests.append("offline")
            reasons.append("must keep running when the link fails")
        notes = []
        residency = w.get("residency_country")
        region_txt = f" (region in {residency})" if residency else ""
        if wtype in ("ai_training", "ai_finetune"):
            if edge_tests:
                notes.append("Training does not belong at the edge; if data cannot leave sites consider federated "
                             "learning, otherwise train centrally on filtered/anonymised data.")
            if (w.get("sovereign") or w.get("regulated")) and w.get("steady_high_utilization"):
                loc = "Private DC / colocation GPU pool" + region_txt
                reasons.append("sovereign/regulated data with steady high GPU utilization")
            else:
                loc = "Public cloud (primary) GPU region" + region_txt
                reasons.append("bursty GPU demand; use spot/pre-emptible with checkpointing where possible")
            notes.append("Confirm GPU type and quota in the chosen region (verify availability).")
        elif edge_tests:
            only_latency = set(edge_tests) <= {"latency", "bandwidth"} and "latency" in edge_tests
            sites = w.get("sites", 1)
            if only_latency and _num(lat) and hub_rtt < lat and sites >= 2 and "bandwidth" not in edge_tests:
                loc = "Regional hub (colocation / telco near-edge)"
                reasons.append(f"hub round trip ~{hub_rtt} ms meets the latency need and serves {sites} sites")
                notes.append("Run hub clusters under the common control plane; size for the sites served and "
                             "plan failover between hubs.")
            else:
                loc = "Edge site (on-site node)"
                notes.append("Run with fleet GitOps in rings, zero-touch provisioning and store-and-forward.")
            if wtype in AI_TYPES:
                notes.append("Edge AI: train centrally, ship signed quantized models via GitOps, shadow-mode canary "
                             "sites, on-device rollback, send sampled inputs upstream for drift.")
        elif w.get("mainframe_coupled"):
            loc = "Private DC / colocation"
            reasons.append("tightly coupled to the mainframe")
        elif w.get("steady_high_utilization") and (w.get("sovereign") or w.get("regulated")):
            loc = "Private DC / colocation" + region_txt
            reasons.append("steady high utilization with sovereign/regulated data")
        else:
            loc = "Public cloud (primary)" + region_txt
            if w.get("spiky"):
                reasons.append("spiky/elastic demand suits cloud")
            if not reasons:
                reasons.append("no edge test met; default to primary cloud managed services (placement principle P1)")
        if residency:
            reasons.append(f"data residency: {residency}")
            if wtype in AI_TYPES:
                notes.append(f"Check the model/managed AI service is offered in {residency}; prompts, context, "
                             "outputs and logs must stay there too.")
        if wtype == "rag":
            notes.append("Co-locate vector search with the source data; propagate access controls to retrieval.")
        if wtype == "agent":
            notes.append("Place near the systems it acts on; sandbox execution, egress allow-list, approvals for "
                         "state-changing tools.")
        if wtype in ("ai_realtime_inference", "rag", "agent"):
            notes.append("Real-time AI: same region as callers, min 2 replicas across zones, through the LLM gateway.")
        if assumed:
            rep.warn(f"placement: '{name}' ASSUMED {', '.join(assumed)}")
        out.append({"name": name, "type": wtype, "placement": loc, "edge_tests_met": edge_tests,
                    "reasons": reasons, "notes": notes, "assumed": assumed})
    return out


# --------------------------------------------------------------------------
# Platform fit
# --------------------------------------------------------------------------

def assess_platform(tiers, rep):
    out = []
    distros = set()
    for t in tiers:
        tier = t.get("tier")
        if tier not in ("cloud", "datacentre", "edge"):
            rep.err(f"platform: tier must be cloud, datacentre or edge, got {tier!r}")
            continue
        skills = t.get("platform_skills", "medium")
        reg = t.get("regulated") or t.get("vendor_support_required")
        if tier == "edge":
            sites = t.get("sites", 1)
            if sites >= 20:
                if t.get("dc_standard") == "openshift":
                    choice = "MicroShift (single-vendor with OpenShift DC tier) or K3s managed by Rancher"
                    distros.add("openshift")
                else:
                    choice = "K3s / RKE2 managed by Rancher (fleet)"
                    distros.add("rancher")
                why = f"{sites} sites: light footprint and fleet management matter most"
            else:
                choice = "Same distribution as the data-centre tier"
                why = f"only {sites} site(s): avoid an extra platform"
        elif tier == "datacentre":
            if reg:
                choice, why = "Red Hat OpenShift", "regulated / vendor support required: supported platform, secure defaults"
                distros.add("openshift")
            elif skills == "high":
                choice, why = "Upstream Kubernetes / RKE2 managed by Rancher", "strong skills and cost-sensitive"
                distros.add("rancher")
            else:
                choice, why = "Red Hat OpenShift", "limited platform skills: integrated, supported platform"
                distros.add("openshift")
        else:
            clouds = t.get("clouds", [])
            if reg and t.get("same_platform_everywhere"):
                choice, why = "Managed OpenShift on the cloud", "regulated hybrid wanting one platform everywhere"
                distros.add("openshift")
            elif len(clouds) <= 1 and skills in ("medium", "high"):
                svc = {"aws": "EKS", "azure": "AKS", "gcp": "GKE"}.get(clouds[0] if clouds else "", "managed Kubernetes")
                choice, why = f"{svc} (managed Kubernetes)", "cloud-first, one cloud, adequate platform skills"
                distros.add("managed-" + (clouds[0] if clouds else "k8s"))
            elif len(clouds) > 1:
                choice, why = "Each cloud's managed Kubernetes + a common policy/GitOps layer", "several clouds"
                distros.update("managed-" + c for c in clouds)
            else:
                choice, why = "Managed Kubernetes with a platform partner, or managed OpenShift", "low platform skills"
                distros.add("managed-k8s")
        out.append({"tier": tier, "recommendation": choice, "why": why})
    if out:
        if len(distros) > 1 and not distros <= {"openshift"}:
            mp = "Neutral management plane (e.g. Rancher) or the primary cloud's fleet tooling (e.g. Arc / GKE Enterprise)"
        elif distros <= {"openshift"}:
            mp = "OpenShift multi-cluster management"
        else:
            mp = "The platform's own fleet management"
        out.append({"tier": "management plane", "recommendation": mp,
                    "why": "rule of thumb: one platform per tier, one management plane above them all"})
    return out


# --------------------------------------------------------------------------
# AI capacity: self-host vs API break-even
# --------------------------------------------------------------------------

def _selfhost_cost(tokens, s):
    tps = s["replica_tokens_per_sec"] * 3600 * HOURS_PER_MONTH * s["target_utilization"]
    replicas = max(s["min_replicas"], math.ceil(tokens / tps)) if tps > 0 else s["min_replicas"]
    cost = replicas * s["gpus_per_replica"] * s["gpu_hourly_cost"] * HOURS_PER_MONTH + s["ops_monthly_cost"]
    return cost, replicas


def assess_ai_capacity(scen, rep):
    out = []
    for s in scen:
        name = s.get("name", "scenario")
        req = ["monthly_input_tokens", "monthly_output_tokens", "api_price_in_per_m", "api_price_out_per_m",
               "gpu_hourly_cost", "gpus_per_replica", "replica_tokens_per_sec"]
        missing = [k for k in req if not _num(s.get(k))]
        if missing:
            rep.err(f"ai_capacity: '{name}' missing numeric {', '.join(missing)} (prices are never assumed)")
            continue
        assumed = []
        for k, dv in (("target_utilization", 0.5), ("min_replicas", 2), ("ops_monthly_cost", 0)):
            if not _num(s.get(k)):
                s = dict(s, **{k: dv})
                assumed.append(f"{k}={dv}")
        if assumed:
            rep.warn(f"ai_capacity: '{name}' ASSUMED {', '.join(assumed)}")
        if s["ops_monthly_cost"] == 0:
            rep.warn(f"ai_capacity: '{name}' has no operations cost for self-hosting; add engineering/on-call cost")
        tin, tout = s["monthly_input_tokens"], s["monthly_output_tokens"]
        total = tin + tout
        api = tin / 1e6 * s["api_price_in_per_m"] + tout / 1e6 * s["api_price_out_per_m"]
        sh, replicas = _selfhost_cost(total, s)
        # break-even: scale volume by k, find smallest k where self-host <= API
        be = None
        k = 0.001
        while k <= 10000:
            a = api * k
            c, _ = _selfhost_cost(total * k, s)
            if c <= a:
                be = total * k
                break
            k *= 1.01
        out.append({
            "name": name,
            "monthly_tokens": total,
            "api_monthly_cost": round(api, 2),
            "selfhost_monthly_cost": round(sh, 2),
            "selfhost_replicas": replicas,
            "cheaper": "API" if api < sh else "Self-host",
            "breakeven_monthly_tokens": round(be) if be else None,
            "assumed": assumed,
            "caveat": "Inputs are estimates: verify current pricing, measure throughput with your model, hardware "
                      "and prompt mix, and compare quality on the golden set before deciding.",
        })
    return out


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def render_md(data, res, rep):
    L = [f"# Technology assessment: {data.get('organisation', 'organisation')}", ""]
    m = res.get("maturity")
    if m:
        L += ["## Technology maturity", "", "| Dimension | Score | Question |", "|---|---|---|"]
        for d, v in m["scores"].items():
            L.append(f"| {d} | {v} | {MATURITY_DIMENSIONS[d]} |")
        if m["average_core"] is not None:
            L += ["", f"**Average (core dimensions): {m['average_core']} → Level {m['level']} {m['level_name']}.** "
                      f"12-month target ≈ {m['target_12m']}. Lowest dimension first: {', '.join(m['priority_dimensions'])}."]
        if m.get("ai_note"):
            L += ["", f"_{m['ai_note']}_"]
        L += ["", "| Dimension | Score | Next step |", "|---|---|---|"]
        for s in m["next_steps"]:
            L.append(f"| {s['dimension']} | {s['score']} | {s['next']} |")
        L.append("")
    r = res.get("radar")
    if r:
        L += ["## Technology radar", "", "| # | Blip | Quadrant | Score | Ring | Rule | Flags |", "|---|---|---|---|---|---|---|"]
        for b in r:
            L.append(f"| {b['id']} | {b['name']} | {b['quadrant']} | {b['score']:.2f} | **{b['ring']}** | {b['rule']} | "
                     f"{'; '.join(b['flags'])} |")
        L.append("")
    p = res.get("portfolio")
    if p:
        L += ["## Portfolio: 7R and waves", "", "| R | Count |", "|---|---|"]
        for k, v in p["counts"].items():
            if v:
                L.append(f"| {k} | {v} |")
        sav = fmt_money(p["retire_annual_saving"])
        L += ["", f"Annual run cost removed by retirements: **{sav}**"
                  + ("" if p["retire_saving_complete"] else " (incomplete: some retired apps have no cost given)"), "",
              "| App | Name | R | Reason | Label |", "|---|---|---|---|---|"]
        for x in p["register"]:
            L.append(f"| {x['id']} | {x['name']} | {x['r']} | {x['reason']} | {x['label']} |")
        L += ["", "| Wave | Purpose | Apps (move groups) |", "|---|---|---|"]
        for w in p["waves"]:
            grp = " ; ".join("[" + ", ".join(g) + "]" for g in w.get("move_groups", [])) or ", ".join(w["apps"])
            L.append(f"| {w['wave']} | {w['purpose']} | {grp} |")
        L.append("")
    pl = res.get("placement")
    if pl:
        L += ["## Workload placement", "", "| Workload | Type | Placement | Reasons | Notes |", "|---|---|---|---|---|"]
        for w in pl:
            L.append(f"| {w['name']} | {w['type']} | **{w['placement']}** | {'; '.join(w['reasons'])} | "
                     f"{' '.join(w['notes'])} |")
        L.append("")
    pf = res.get("platform")
    if pf:
        L += ["## Platform fit", "", "| Tier | Recommendation | Why |", "|---|---|---|"]
        for t in pf:
            L.append(f"| {t['tier']} | {t['recommendation']} | {t['why']} |")
        L.append("")
    ai = res.get("ai_capacity")
    if ai:
        L += ["## AI capacity: self-host vs API", "",
              "| Scenario | Tokens/month | API /month | Self-host /month (replicas) | Cheaper now | Break-even tokens/month |",
              "|---|---|---|---|---|---|"]
        for a in ai:
            be = f"{a['breakeven_monthly_tokens']:,}" if a["breakeven_monthly_tokens"] else "not within 10,000×"
            L.append(f"| {a['name']} | {a['monthly_tokens']:,} | {fmt_money(a['api_monthly_cost'])} | "
                     f"{fmt_money(a['selfhost_monthly_cost'])} ({a['selfhost_replicas']}) | {a['cheaper']} | {be} |")
        L += ["", f"_{ai[0]['caveat']}_", ""]
    if rep.errors:
        L += ["## Errors", ""] + [f"- ERROR: {e}" for e in rep.errors] + [""]
    if rep.warnings:
        L += ["## Warnings", ""] + [f"- {w}" for w in rep.warnings] + [""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", nargs="?", help="JSON input file")
    ap.add_argument("--example", action="store_true", help="print an example input and exit")
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--svg", help="write the radar as SVG to this path")
    args = ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if not args.input:
        ap.error("input file required (or --example)")
    with open(args.input, encoding="utf-8") as f:
        data = json.load(f)
    rep = Report()
    res = {}
    if "maturity" in data:
        res["maturity"] = assess_maturity(data["maturity"], rep)
    if "radar" in data:
        res["radar"] = assess_radar(data["radar"], rep)
    if "portfolio" in data:
        res["portfolio"] = assess_portfolio(data["portfolio"], rep)
    if "placement" in data:
        res["placement"] = assess_placement(data["placement"], rep)
    if "platform" in data:
        res["platform"] = assess_platform(data["platform"], rep)
    if "ai_capacity" in data:
        res["ai_capacity"] = assess_ai_capacity(data["ai_capacity"], rep)
    if args.svg:
        if res.get("radar"):
            with open(args.svg, "w", encoding="utf-8") as f:
                f.write(radar_svg(res["radar"], f"Technology radar - {data.get('organisation', '')}".strip(" -")))
        else:
            rep.warn("--svg given but no valid radar blips; no SVG written")
    if args.json:
        res["errors"], res["warnings"] = rep.errors, rep.warnings
        print(json.dumps(res, indent=2))
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(render_md(data, res, rep))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
