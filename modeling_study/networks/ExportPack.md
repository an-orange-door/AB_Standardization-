# ExportPack 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.ExportPack.1.0.hda`
- extracted: `C:/abtmp/mx/ExportPack_1.0/AB_8_8Sop_1ExportPack_8_81.0`
- operator: `AB::ExportPack::1.0` label "AB ExportPack"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Comment`, `Version`, `Tools.shelf`, `Help`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 6
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Standard** (`standardfolder`)
  - `label1` "Input #1 Label" string · default `Sub-Network Input #1`
  - `label2` "Input #2 Label" string · default `Sub-Network Input #2`
  - `label3` "Input #3 Label" string · default `Sub-Network Input #3`
  - `label4` "Input #4 Label" string · default `Sub-Network Input #4`
- **[group] Spare** (`standardfolder_1`)
  - `granularity` "Output Granularity" ordinal · default `1` · menu: 0 `whole` Whole Asset (1 packed prim), 1 `zone` Per Material Zone, 2 `element` Per Element (by attribute) · help: Per Material Zone gives one packed prim per s@name. Per Element packs by the attribute below and is what produces instances -- the packed prims must SHARE source geometry for Houdini Engine to emit an ISM or USD to emit native instances.
  - `name_attribute` "Pack By Attribute" string · default `name` · disablewhen `{ granularity == whole }`
  - `transfer_attributes` "Transfer Attributes" string · default `*` · help: NEVER leave this empty. A packed primitive carries only the attributes named here; everything else is stripped at the output boundary, silently.
  - `packed_fragments` "Create Packed Fragments" toggle · default `0` · help: OFF for engine export. Fragments reference one shared detail plus a name filter (the RBD workflow); engine instancing wants standalone packed geometry.
  - `promote_payload` "Promote Per-Instance Payload" toggle · default `1` · help: Houdini Engine 3.0.7+ reads PerInstanceCustomData from PRIMITIVE attributes on the packed prims. CopyToPoints leaves the payload on points, so promote it.
  - `payload_pattern` "Payload Attributes" string · default `unreal_per_instance_custom_data* unreal_num_custom_floats` · disablewhen `{ promote_payload == 0 }`

## Node type census

`pack` 1, `attribpromote` 1, `switch` 1, `output` 1, `python` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/PackOutput` — `pack`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = ƒ`ch("../granularity") > 0` · `nameattribute` = ƒ`chs("../name_attribute")` · `packedfragments` = ƒ`ch("../packed_fragments")` · `transfer_attributes` = ƒ`chs("../transfer_attributes")` · `transfer_groups` = ""

#### `/PromotePayload` — `attribpromote`
- inputs: 0 ← `PackOutput`
- parms [defaults: consensus(n=179)]: `inname` = ƒ`chs("../payload_pattern")` · `inclass` = "point" · `outclass` = "primitive" · `method` = "first"

#### `/SwitchPromote` — `switch`
- inputs: 0 ← `PackOutput`; 1 ← `PromotePayload`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CheckContract` — `python`
- inputs: 0 ← `SwitchPromote`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/OUT` — `output` [display, render]
- inputs: 0 ← `CheckContract`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/CheckContract` · `python` (python)
```python

node = hou.pwd()
geo  = node.geometry()
HOST = node.parent()
def opt(nm, d=None):
    try: return HOST.evalParm(nm)
    except Exception: return d

if not (opt("transfer_attributes", "*") or "").strip():
    node.addError("Transfer Attributes is EMPTY. A packed primitive carries only the attributes "
                  "named there - every material assignment and per-instance value is being "
                  "silently discarded. Set it to * unless you have a specific reason.")

npacked = sum(1 for p in geo.prims() if p.type() == hou.primType.PackedGeometry)
if npacked and not geo.primAttribs():
    node.addWarning("Packed output carries NO primitive attributes.")
if opt("granularity", 1) == 2:
    ids = set()
    for p in geo.prims():
        try: ids.add(p.intrinsicValue("geometryid"))
        except Exception: pass
    if len(ids) > 1:
        node.addWarning("%d packed prims reference %d DIFFERENT geometries. Engine instancing "
                        "requires them to SHARE one prototype - Unreal will emit %d separate "
                        "meshes, not an ISM." % (npacked, len(ids), len(ids)))
```
