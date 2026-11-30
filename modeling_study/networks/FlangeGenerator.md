# FlangeGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.FlangeGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/FlangeGenerator_2.0/AB_8_8Sop_1FlangeGenerator_8_82.0`
- operator: `AB::FlangeGenerator::2.0` label "AB Flange Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 20
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `wedge_opt2` "Wedge Option" label · default `` · range `0 1`
- `flange_height` "Flange Height" float · default `1` · range `0.001 10`
- `flange_width` "Flange Width" float · default `1` · range `0.001 10`
- `flange_thick` "Flange Thickness" float · default `0.1` · range `0.001 10`
- `flange_depth` "Flange Depth" float · default `1` · range `0.001 10`
- `sepparm` "Separator" separator · default `` · range `0 1`
- `flange_opt` "Flange Options" label · default `` · range `0 1`
- `add_wedge` "Add Wedge" toggle · default `1` · range `0 1`
- `uv_shade` "UV Quickshade" toggle · default `1` · range `0 1`
- `wedge_front_height` "Wedge Front Height" float · default `0.2` · range `0.001 10`
- `wedge_height` "Wedge Height" float · default `0.5` · range `0.001 10`
- `wedge_thick` "Wedge Thickness" float · default `0.5` · range `0.001 10`
- **[group] Bevel Options** (`Bevel_Options`)
- `group` "Group" string · default `` · range `0 1` · scripted menutoggle: `opmenu -l polybevel1 group`
- `beveltype` "Bevel Type" ordinal · default `highround` · range `0 1` · menu: 0 `flat` Flat, 1 `lowround` Low Density Round, 2 `highround` High Density Round, 3 `corner` Corner
- `entitytype` "polybevel1 Default Entity" ordinal · default `edges` · range `0 1` · menu: 0 `points` All Points, 1 `edges` All Edges
- **[groupradio] Relative** (`setinset`)
  - `relinset` "Relative Inset" float · default `0.1` · range `0 10`
- **[groupradio] Absolute** (`setinset_1`)
  - `absinset` "Absolute Inset" float · default `0.01` · range `0 1`
- `repetitions` "Repetitions" integer · default `0` · range `0 10`
- `updatenmls` "Recompute Point Normals" toggle · default `on` · range `0 1`

## Node type census

`add` 4, `xform` 4, `polyextrude` 2, `switch` 2, `merge` 1, `null` 1, `fuse` 1, `polybevel` 1, `texture` 1, `uvquickshade` 1, `vertex` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (19 nodes, context Sop)


#### `/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../flange_height")` 0 · `pt2` = ƒ`ch("../flange_width")` ƒ`ch("pt1y")` 0 · `pt3` = ƒ`ch("pt2x")` ƒ`ch("pt1y")-ch("../flange_thick")` 0 · `pt4` = ƒ`ch("../flange_thick")` ƒ`ch("pt3y")` 0 · `pt5` = ƒ`ch("pt4x")` 0 0

#### `/add3` — `add`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt4x")` ƒ`ch("../add2/pt4y")` ƒ`ch("../add2/pt4z")` · `pt1` = 0.90000000000000002 ƒ`ch("pt0y")` 0 · `pt2` = ƒ`ch("pt1x")` ƒ`ch("pt1y")-ch("../wedge_front_height")` 0 · `pt3` = 0.5 ƒ`ch("pt4y")` 0 · `pt4` = ƒ`ch("pt0x")` ƒ`ch("pt0y")-ch("../wedge_height")` 0

#### `/add5` — `add`
- inputs: 0 ← `add4`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "on" · `usept0` = "off"

#### `/polyextrude1` — `polyextrude`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 ƒ`ch("../flange_depth")` · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = 0 · `localsym` = "symmnone" · `keepshared` = "average" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "on" · `outputside` = "on" · `delzeroareasides` = "on" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.9999997473787516e-06 · `newg` = "off" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/polyextrude2` — `polyextrude`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=9)]: `group` = "" · `lrst` = "srt" · `lxyz` = "xyz" · `lt` = 0 0 ƒ`ch("../wedge_thick")` · `lr` = 0 0 0 · `ls` = 1 1 · `inset` = 0 · `localsym` = "symmnone" · `keepshared` = "off" · `grst` = "srt" · `gxyz` = "xyz" · `gt` = 0 0 0 · `gr` = 0 0 0 · `gs` = 1 1 1 · `gshear` = 0 0 0 · `divs` = 2 · `outputfront` = "on" · `outputback` = "on" · `outputside` = "on" · `delzeroareasides` = "on" · `delsharedsides` = "on" · `orientedge` = "on" · `consolidate` = "allperpoint" · `tolerance` = 9.9999997473787516e-06 · `newg` = "off" · `frontgrp` = extrudeFront · `backgrp` = extrudeBack · `sidegrp` = extrudeSide · `preservegroups` = "on"

#### `/xform10` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform11` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/merge8` — `merge`
- inputs: 0 ← `xform10`; 1 ← `xform11`

#### `/switch1` — `switch`
- inputs: 0 ← `xform10`; 1 ← `merge8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_wedge")`

#### `/xform2` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/fuse1` — `fuse`
- inputs: 0 ← `xform2`

#### `/polybevel1` — `polybevel`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=6)]: `group` = ƒ`chs("../polybevel1_group")` · `beveltype` = ƒ`ch("../beveltype")` · `entitytype` = ƒ`ch("../entitytype")` · `setinset` = 1 1 · `relinset` = ƒ`ch("../relinset")` · `absinset` = ƒ`ch("../absinset")` · `repetitions` = ƒ`ch("../repetitions")` · `updatenmls` = ƒ`ch("../updatenmls")`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "face" · `axis` = "y" · `coord` = "natural" · `s` = 1 1 1

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `uvtexture1`
- parms: `texture` = UVcolor.rat · `g0` = 0

#### `/switch2` — `switch`
- inputs: 0 ← `uvtexture1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uv_shade")`

#### `/vertex1` — `vertex`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1)]: `group` = "" · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "off" · `alpha` = ƒ`$CA` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `docrease` = "off" · `crease` = ƒ`$CREASE` · `donormal` = "cusp" · `normal` = ƒ`$NX` ƒ`$NY` ƒ`$NZ` · `angle` = 20

#### `/FLANGE_OUT` — `null` [display, render]
- inputs: 0 ← `vertex1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/xform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../wedge_front_height")` 0 0 · `r` = ƒ`ch("../wedge_height")` 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

## Code (wrangles, Python, multi-line strings) in full
