"""Reproduces Archi 5.7 'Validate Model' checks on a saved .archimate file using Archi's own rule tables."""
import sys, collections, xml.etree.ElementTree as ET
model_path, rules_dir = sys.argv[1], sys.argv[2]
XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"
keys = {k.get("char"): k.get("relationship") for k in ET.parse(rules_dir + "/relationships-keys.xml").getroot()}
allowed = {}
for s in ET.parse(rules_dir + "/relationships.xml").getroot():
    for t in s:
        allowed[(s.get("concept"), t.get("concept"))] = {keys[c] for c in t.get("relations", "")}
root = ET.parse(model_path).getroot()
els, rels, views = {}, {}, []
for e in root.iter("element"):
    ty = (e.get(XSI) or "").replace("archimate:", "")
    if ty == "ArchimateDiagramModel": views.append(e)
    elif ty.endswith("Relationship"): rels[e.get("id")] = (ty, e.get("source"), e.get("target"), e)
    elif ty: els[e.get("id")] = (ty, e.get("name"))
issues = collections.defaultdict(list)
# 1 invalid relationships (ArchiMate 3.2 rules as implemented by Archi)
for rid, (ty, s, t, e) in rels.items():
    st, tt = els[s][0] if s in els else None, els[t][0] if t in els else None
    if st is None or tt is None:
        continue  # relationship-to-relationship not used here
    if ty not in allowed.get((st, tt), set()):
        issues["Error: invalid relationship"].append(f"{ty} {els[s][1]} ({st}) -> {els[t][1]} ({tt})")
# 2 elements / relations not used in any view; 3 empty views
in_view, rel_in_view = set(), set()
for v in views:
    kids = list(v.iter("child"))
    if not kids: issues["Warning: empty view"].append(v.get("name"))
    for c in kids:
        if c.get("archimateElement"): in_view.add(c.get("archimateElement"))
    for sc in v.iter("sourceConnection"):
        if sc.get("archimateRelationship"): rel_in_view.add(sc.get("archimateRelationship"))
for i, (ty, n) in els.items():
    if i not in in_view: issues["Warning: element not used in any view"].append(f"{n} ({ty})")
for i, (ty, s, t, e) in rels.items():
    if i not in rel_in_view: issues["Warning: relationship not shown in any view"].append(f"{ty} {els.get(s,('','?'))[1]} -> {els.get(t,('','?'))[1]}")
# 4 duplicate elements (same type and name)
dup = collections.Counter((ty, n) for ty, n in els.values())
for (ty, n), k in dup.items():
    if k > 1: issues["Warning: duplicate element"].append(f"{n} ({ty}) x{k}")
# 5 unconnected elements
conn = collections.Counter()
for ty, s, t, e in rels.values(): conn[s] += 1; conn[t] += 1
for i, (ty, n) in els.items():
    if conn[i] == 0 and ty not in ("Grouping", "Location", "Junction"):
        issues["Warning: element has no relationships"].append(f"{n} ({ty})")
print(f"Elements {len(els)}, relationships {len(rels)}, views {len(views)}; rules: {len(allowed)} source-target pairs from Archi relationships.xml")
checks = ["Error: invalid relationship", "Warning: empty view", "Warning: element not used in any view",
          "Warning: relationship not shown in any view", "Warning: duplicate element", "Warning: element has no relationships"]
for c in checks:
    print(f"- {c}: {len(issues[c])}")
    for x in issues[c][:40]: print(f"    {x}")
sys.exit(1 if issues["Error: invalid relationship"] else 0)
