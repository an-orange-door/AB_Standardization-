# ZoneAudit 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.ZoneAudit.1.0.hda`
- extracted: `C:/abtmp/mx/ZoneAudit_1.0/AB_8_8Sop_1ZoneAudit_8_81.0`
- operator: `AB::ZoneAudit::1.0` label "AB ZoneAudit"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Comment`, `Version`, `Tools.shelf`, `Help`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `warn_empty` "Warn On Unnamed Prims" toggle · default `1` · help: Primitives with an empty s@name cannot be material-bound in any target.
- `warn_synonym` "Warn On Non-Canonical Names" toggle · default `1` · help: Zone names that have a canonical equivalent in the AB synonym map.
- `warn_state` "Warn On State In Name" toggle · default `1` · help: Names ending Lit/Unlit/On/Off. State belongs in per-instance data, not the zone name.
- `warn_case` "Warn On Non-PascalCase" toggle · default `1` · help: Every underscore-separated segment should start capitalised.

## Node type census

`python` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/AuditZones` — `python`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/OUT` — `output` [display, render]
- inputs: 0 ← `AuditZones`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/AuditZones` · `python` (python)
```python

node = hou.pwd()
geo  = node.geometry()
from collections import Counter

# ---- canonical vocabulary -------------------------------------------------
# One name per concept. State (Lit/Unlit/variant) must NEVER live in a zone
# name -- it belongs in per-instance data, or you need one material per state
# and cannot vary within a single building.
SYNONYMS = {
    "RoofPlane":"Roof", "BuildingRoof":"Roof",
    "RoofParapet":"Parapet",
    "BuildingWalls":"Walls",
    "WindowWall":"WindowWalls",
    "GuardRail":"Railing", "FrontFence":"Railing",
    "WinCasement":"WindowCasement",
    "WindowsLit":"WindowGlass", "WindowsUnlit":"WindowGlass",
    "WindowGlassLit":"WindowGlass", "WindowPlanes":"WindowGlass",
}
STATE_SUFFIX = ("Lit", "Unlit", "On", "Off")

def collect(g, into):
    if g.findPrimAttrib("name"):
        for p in g.prims():
            into[p.attribValue("name")] += 1
    for p in g.prims():
        try: emb = p.getEmbeddedGeometry()
        except Exception: emb = None
        if emb is not None: collect(emb, into)

counts = Counter()
collect(geo, counts)

empties  = counts.get("", 0)
synonyms = {z: SYNONYMS[z] for z in counts if z in SYNONYMS}
stateful = [z for z in counts if z and any(z.endswith(s) for s in STATE_SUFFIX) and z not in SYNONYMS]
badcase  = [z for z in counts if z and not all(
                s[:1].isupper() for s in z.split("_") if s and not s.isdigit())]

lines = ["zones %d   prims %d" % (len([z for z in counts if z]), sum(counts.values()))]
for z, c in sorted(counts.items(), key=lambda kv: -kv[1]):
    tag = ""
    if   z == "":          tag = "   UNNAMED"
    elif z in SYNONYMS:    tag = "   -> %s" % SYNONYMS[z]
    elif z in stateful:    tag = "   state-in-name"
    elif z in badcase:     tag = "   not-PascalCase"
    lines.append("  %-24s %8d%s" % (z or "(empty)", c, tag))
report = "\n".join(lines)

geo.addAttrib(hou.attribType.Global, "zone_report", "")
geo.setGlobalAttribValue("zone_report", report)
geo.addAttrib(hou.attribType.Global, "zone_count", 0)
geo.setGlobalAttribValue("zone_count", len([z for z in counts if z]))

HOST = node.parent()          # toggles live on the asset, not the inner SOP
def opt(nm):
    try: return HOST.evalParm(nm)
    except Exception: return 1

def warn(m):
    try: node.addWarning(m)
    except Exception: pass

if empties  and opt("warn_empty"):
    warn("%d primitives have an EMPTY name - they cannot be material-bound." % empties)
if synonyms and opt("warn_synonym"):
    warn("Non-canonical zones: " + ", ".join("%s->%s" % kv for kv in sorted(synonyms.items())))
if stateful and opt("warn_state"):
    warn("State encoded in zone name (%s) - use per-instance data." % ", ".join(sorted(stateful)))
if badcase  and opt("warn_case"):
    warn("Not PascalCase: " + ", ".join(sorted(badcase)))
```
