# MaterialBinding 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.MaterialBinding.1.0.hda`
- extracted: `C:/abtmp/mx/MaterialBinding_1.0/AB_8_8Sop_1MaterialBinding_8_81.0`
- operator: `AB::MaterialBinding::1.0` label "AB MaterialBinding"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Comment`, `Version`, `Tools.shelf`, `Help`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `vocabulary_file` "Zone Vocabulary" file · default `$ASSETBASH/config/zone_vocabulary.json` · help: Governed zone vocabulary: canonical names, aliases, packing-key patterns. Version-controlled JSON, not compiled into this asset.
- `bindings_file` "Material Bindings" file · default `$ASSETBASH/config/material_bindings.json` · help: Zone -> material target per backend. Paths may use $POLYHAVEN_DERIVED etc.
- `backend` "Backend" ordinal · default `2` · menu: 0 `vertexcolor` Vertex Color, 1 `principled` Principled, 2 `unreal` Unreal, 3 `usd` MaterialX / USD
- `source_attrib` "Read Zone From" string · default `name` · help: Source attribute. This node NEVER modifies it.
- `zone_attrib` "Write Zone To" string · default `ab_zone` · help: Governed shading zone. Separate from s@name, which stays a free-form packing key.
- `strict_unbound` "Error On Unbound Zone" toggle · default `1` · help: An unbound zone should be a red node, not a placeholder string in a shipped export.

## Node type census

`python` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/ResolveBindings` — `python`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/OUT` — `output` [display, render]
- inputs: 0 ← `ResolveBindings`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/ResolveBindings` · `python` (python)
```python

node = hou.pwd()
geo  = node.geometry()
HOST = node.parent()
import json, os, re

def opt(nm, d=None):
    try: return HOST.evalParm(nm)
    except Exception: return d

def err(m):
    try: node.addError(m)
    except Exception: pass

def warn(m):
    try: node.addWarning(m)
    except Exception: pass

# ---- INTERLOCK: never touch volume geometry -------------------------------
# On a VDB, s@name IS the field name (density, temperature, vel). Renaming it
# detaches the field from every consumer and the volume goes silently empty.
vol = 0
for p in geo.prims():
    t = p.type()
    if t in (hou.primType.Volume, hou.primType.VDB):
        vol += 1
ABORT = False
if vol:
    err("Input contains %d volume/VDB primitives. On a volume, s@name is the FIELD name - "
        "canonicalising it would detach the field and empty the volume. This node refuses to "
        "run on volume geometry." % vol)
    ABORT = True

# ---- load governed config -------------------------------------------------
def load(parmname, fallback):
    p = (opt(parmname, "") or "").strip()
    p = hou.text.expandString(p) if p else ""
    if p and os.path.isfile(p):
        try:
            return json.load(open(p, encoding="utf-8")), p
        except Exception as e:
            err("Could not parse %s: %s" % (p, e))
    elif p:
        err("Config not found: %s" % p)
    return fallback, ""

vocab, vpath = load("vocabulary_file", {})
binds, bpath = load("bindings_file", {})

ALIASES  = vocab.get("aliases", {})
IGNORE   = [re.compile(x) for x in vocab.get("ignore_patterns", [])]
CANON    = set(vocab.get("canonical", []))
BINDINGS = binds.get("bindings", {})

SRC     = (opt("source_attrib", "name") or "name").strip()
ZONE    = (opt("zone_attrib", "ab_zone") or "ab_zone").strip()
backend = opt("backend", 2)
strict  = opt("strict_unbound", 1)
ILLEGAL = ("/", chr(92), " ")

def sanitise(z):
    for ch in ILLEGAL:
        z = z.replace(ch, "_")
    return z.strip("_")

if not ABORT and geo.findPrimAttrib(SRC) is None:
    warn("No prim attribute '%s' on the input - nothing to bind." % SRC)
    ABORT = True

# ---- write ab_zone. s@name is NEVER modified. -----------------------------
if geo.findPrimAttrib(ZONE) is None:
    geo.addAttrib(hou.attribType.Prim, ZONE, "")
if geo.findPrimAttrib("ab_material") is None:
    geo.addAttrib(hou.attribType.Prim, "ab_material", "")

BACKEND_KEY = {0: "houdini", 1: "houdini", 2: "unreal", 3: "usd"}.get(backend, "unreal")
import collections
skipped, fixed, folded, unbound, bound = collections.Counter(), collections.Counter(), \
                                         collections.Counter(), collections.Counter(), 0

for p in ([] if ABORT else geo.prims()):
    raw = p.attribValue(SRC)
    if not raw:
        continue
    if any(rx.match(raw) for rx in IGNORE):
        skipped[raw] += 1                      # packing key, not a shading zone
        continue
    z = sanitise(raw)
    if z != raw:
        fixed[raw] += 1
    if z in ALIASES:
        folded[z] += 1
        z = ALIASES[z]
    p.setAttribValue(ZONE, z)

    entry = BINDINGS.get(z)
    tgt = (entry or {}).get(BACKEND_KEY, "")
    if tgt:
        p.setAttribValue("ab_material", hou.text.expandString(tgt))
        bound += 1
    elif entry is None or not entry.get("note"):
        unbound[z] += 1

if vpath and not ABORT: warn("vocabulary: %s (%d canonical, %d aliases)" % (vpath, len(CANON), len(ALIASES)))
if skipped: warn("Skipped %d prims whose %s is a packing key, not a zone (%s)"
                 % (sum(skipped.values()), SRC, ", ".join(sorted(skipped)[:4])))
if fixed:   warn("Sanitised illegal characters: " + ", ".join(sorted(fixed)))
if folded:  warn("Alias-folded: " + ", ".join("%s->%s" % (k, ALIASES[k]) for k in sorted(folded)))
if unbound:
    msg = "No %s binding for zone(s): %s" % (BACKEND_KEY,
          ", ".join("%s(%d)" % kv for kv in sorted(unbound.items())[:8]))
    (err if strict else warn)(msg)
```
