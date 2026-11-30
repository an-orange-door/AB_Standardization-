# MaterialLibrary 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.MaterialLibrary.1.0.hda`
- extracted: `C:/abtmp/mx/MaterialLibrary_1.0/AB_8_8Sop_1MaterialLibrary_8_81.0`
- operator: `AB::MaterialLibrary::1.0` label "AB MaterialLibrary"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Comment`, `Version`, `Tools.shelf`, `Help`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 4
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Standard** (`standardfolder`)
  - `label1` "Input #1 Label" string · default `Sub-Network Input #1`
  - `label2` "Input #2 Label" string · default `Sub-Network Input #2`
  - `label3` "Input #3 Label" string · default `Sub-Network Input #3`
  - `label4` "Input #4 Label" string · default `Sub-Network Input #4`
- **[group] Spare** (`standardfolder_1`)
  - `bindings_file` "Material Bindings" file · default `$ASSETBASH/config/material_bindings.json`
  - `texture_root` "Texture Root" file · default `U:/Textures/PolyHaven_Derived` · help: CC0 texture library. Override per site; $AB_TEXTURES if you define one.
  - `zone_attrib` "Zone Attribute" string · default `ab_zone`
  - `rebuild` "Rebuild From Scratch" toggle · default `0` · help: Delete existing shaders before building.
  - `build` "Build Shaders" button · default `0` · callback `
import hou, json, os, re
node    = kwargs['node']
matnet  = node.node('Shaders')
cfg     = hou.text.expandString(node.evalParm('bindings_file'))
texroot = hou.text.expandString(node.evalParm('texture_root'))

if not os.path.isfile(cfg):
    raise hou.NodeError('Bindings file not found: %s' % cfg)
binds = json.load(open(cfg, encoding='utf-8')).get('bindings', {})

if node.evalParm('rebuild'):
    for c in matnet.children():
        c.destroy()

def safe(zone):
    # node names cannot contain / \ . or spaces. Zone names still do until the
    # source tools are fixed, and one bad name must not abort the whole build.
    return 'AB_' + re.sub(r'[^A-Za-z0-9_]', '_', zone)

built = skipped = 0
failed = []
for zone in sorted(binds):
    b   = binds[zone]
    mat = b.get('material') or ''
    if not mat:
        skipped += 1
        continue
    name = safe(zone)
    if matnet.node(name):
        continue
    img = os.path.join(texroot, mat, 'Images').replace('\\', '/')

    def tex(suffix):
        p = '%s/%s%s' % (img, mat, suffix)
        return p if os.path.isfile(p) else ''

    base = tex('_BaseColor_4k.png')
    if not base:
        skipped += 1
        continue
    ruf = tex('_Rough_4k.png')
    nor = tex('_nor_gl_4k.png') or tex('_NormalDX_4k.png')

    try:
        sh = matnet.createNode('principledshader::2.0', name)
        sh.parm('basecolor_useTexture').set(1)
        sh.parm('basecolor_texture').set(base)
        if ruf:
            sh.parm('rough_useTexture').set(1)
            sh.parm('rough_texture').set(ruf)
        if nor:
            sh.parm('baseBumpAndNormal_enable').set(1)
            sh.parm('baseBumpAndNormal_type').set('normal')
            sh.parm('baseNormal_texture').set(nor)
        sh.setComment('zone: %s\nmaterial: %s (%s, %s)'
                      % (zone, mat, b.get('source', '?'), b.get('license', '?')))
        built += 1
    except Exception as e:
        failed.append('%s: %s' % (zone, str(e)[:60]))

matnet.layoutChildren()
msg = 'AB MaterialLibrary: built %d, skipped %d (no CC0 material)' % (built, skipped)
if failed:
    msg += ', FAILED %d: %s' % (len(failed), '; '.join(failed[:3]))
hou.ui.setStatusMessage(msg, hou.severityType.Warning if failed else hou.severityType.ImportantMessage)
` · help: Construct a Principled shader per bound zone from the CC0 texture set.

## Node type census

`matnet` 1, `python` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (3 nodes, context Sop)


#### `/Shaders` — `matnet`

#### `/AssignMaterials` — `python`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=6)]: `python` = <code below> · `maintainstate` = "off"

#### `/OUT` — `output` [display, render]
- inputs: 0 ← `AssignMaterials`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/AssignMaterials` · `python` (python)
```python

node = hou.pwd()
geo  = node.geometry()
HOST = node.parent()

def opt(nm, d=None):
    try: return HOST.evalParm(nm)
    except Exception: return d

ZONE = (opt("zone_attrib", "ab_zone") or "ab_zone").strip()

if geo.findPrimAttrib(ZONE) is None:
    try: node.addWarning("No prim attribute '%s'. Run AB::MaterialBinding upstream." % ZONE)
    except Exception: pass
else:
    matnet = HOST.node("Shaders")
    built  = {c.name(): c.path() for c in matnet.children()} if matnet else {}

    # BULK: two array operations instead of one Python call per primitive.
    # The per-prim form took minutes on a 30k-prim building and blocked the
    # main thread; this is the same work in a fraction of a second.
    import re
    def safe(z):
        return "AB_" + re.sub(r"[^A-Za-z0-9_]", "_", z)

    zones = geo.primStringAttribValues(ZONE)
    lut   = {}
    for z in set(zones):
        lut[z] = built.get(safe(z), "") if z else ""
    paths = [lut[z] for z in zones]

    if geo.findPrimAttrib("shop_materialpath") is None:
        geo.addAttrib(hou.attribType.Prim, "shop_materialpath", "")
    geo.setPrimStringAttribValues("shop_materialpath", paths)

    missing = sorted({z for z in set(zones) if z and not lut[z]})
    if missing:
        try: node.addWarning("No shader for %d zone(s): %s. Press Build Shaders, or the zone "
                             "has no CC0 material yet." % (len(missing), ", ".join(missing[:6])))
        except Exception: pass
```
