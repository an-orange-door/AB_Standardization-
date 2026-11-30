# EngineAttributes 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.EngineAttributes.1.0.hda`
- extracted: `C:/abtmp/mx/EngineAttributes_1.0/AB_8_8Sop_1EngineAttributes_8_81.0`
- operator: `AB::EngineAttributes::1.0` label "AB EngineAttributes"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Comment`, `Version`, `Tools.shelf`, `Help`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Standard** (`standardfolder`)
  - `label1` "Input #1 Label" string · default `Sub-Network Input #1`
  - `label2` "Input #2 Label" string · default `Sub-Network Input #2`
  - `label3` "Input #3 Label" string · default `Sub-Network Input #3`
  - `label4` "Input #4 Label" string · default `Sub-Network Input #4`
- **[group] Spare** (`standardfolder_1`)
  - `backend` "Backend" ordinal · default `2` · menu: 0 `vertexcolor` Vertex Color, 1 `principled` Principled, 2 `unreal` Unreal, 3 `usd` MaterialX / USD
  - `material_attrib` "Material Attribute" string · default `ab_material` · help: Backend-neutral material attribute written by AB::MaterialBinding.
  - `output_name_attrib` "Output Name Attribute" string · default `name` · help: Drives unreal_output_name. Zone names become Unreal component names.
  - `nanite` "Enable Nanite" toggle · default `1`
  - `strip_foreign` "Strip Other Backend Attributes" toggle · default `1` · help: USD stages should not carry unreal_* primvars, and vice versa.

## Node type census

`python` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/WriteEngineAttribs` — `python`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/OUT` — `output` [display, render]
- inputs: 0 ← `WriteEngineAttribs`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/WriteEngineAttribs` · `python` (python)
```python

node = hou.pwd()
geo  = node.geometry()
HOST = node.parent()

def opt(nm, dflt=None):
    try: return HOST.evalParm(nm)
    except Exception: return dflt

backend   = opt("backend", 2)        # 0 vertexcolor 1 principled 2 unreal 3 usd
src_mat   = (opt("material_attrib", "ab_material") or "ab_material").strip()
src_name  = (opt("output_name_attrib", "name") or "name").strip()
do_nanite = opt("nanite", 1)
strip     = opt("strip_foreign", 1)

UNREAL_PREFIX = "unreal_"
USD_ONLY = ("usd_", "primvars:")


def ensure(kind, nm, dflt):
    a = geo.findPrimAttrib(nm) if kind == "prim" else None
    if a is None:
        a = geo.addAttrib(hou.attribType.Prim, nm, dflt)
    return a

def drop(a):
    try: a.destroy()
    except Exception: pass

def prim_str(p, a, dflt=""):
    return p.attribValue(a) if geo.findPrimAttrib(a) else dflt

# ---------------------------------------------------------------- UNREAL ----
if backend == 2:
    if geo.findPrimAttrib(src_mat):
        ensure("prim", "unreal_material", "")
        for p in geo.prims():
            v = p.attribValue(src_mat)
            if v: p.setAttribValue("unreal_material", v)
    if geo.findPrimAttrib(src_name):
        ensure("prim", "unreal_output_name", "")
        for p in geo.prims():
            v = p.attribValue(src_name)
            if v: p.setAttribValue("unreal_output_name", v)
    if do_nanite:
        ensure("prim", "unreal_nanite_enabled", 0)
        for p in geo.prims():
            p.setAttribValue("unreal_nanite_enabled", 1)
    if strip:
        for a in list(geo.primAttribs()):
            if any(a.name().startswith(x) for x in USD_ONLY):
                drop(a)

# ------------------------------------------------------------------- USD ----
elif backend == 3:
    # Unreal attributes become meaningless primvars on a USD stage -- strip them.
    if strip:
        removed = []
        for a in list(geo.primAttribs()):
            if a.name().startswith(UNREAL_PREFIX):
                removed.append(a.name()); drop(a)
        if removed:
            try: node.addWarning("Stripped %d unreal_* attribs for USD: %s"
                                 % (len(removed), ", ".join(sorted(removed)[:6])))
            except Exception: pass

# ------------------------------------------- vertex colour / principled -----
else:
    if strip:
        for a in list(geo.primAttribs()):
            if a.name().startswith(UNREAL_PREFIX) or any(a.name().startswith(x) for x in USD_ONLY):
                drop(a)

# report what is unbound regardless of backend
if geo.findPrimAttrib(src_mat):
    n_unbound = sum(1 for p in geo.prims() if not p.attribValue(src_mat))
    if n_unbound:
        try: node.addWarning("%d prims have no %s - they will render with the default material."
                             % (n_unbound, src_mat))
        except Exception: pass
```
