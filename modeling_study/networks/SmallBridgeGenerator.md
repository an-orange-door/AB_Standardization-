# SmallBridgeGenerator 0.5 — network description

- source: `U:/Git/AssetBashTools/Sops/SetDressing/AB.SmallBridgeGenerator.0.5.hda`
- extracted: `C:/abtmp/mx/SmallBridgeGenerator_0.5/AB_8_8Sop_1SmallBridgeGenerator_8_81.0`
- operator: `AB::SmallBridgeGenerator::1.0` label "AB Small Bridges"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 48
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `dist` "Length" float · default `1` · range `0 10`
- `arc_height` "Arc Height" float · default `0` · range `-1! 1!`
- `segs` "Number of Planks" integer · default `22` · range `1! 50`
- `plank_length` "Plank Length" float · default `0.5` · range `0.001! 10`
- `plank_height` "Plank Height" float · default `0.01` · range `-1 1`
- `sepparm` "Separator" separator · default ``
- `bev_opt` "Bevel Options" label · default ``
- `add_bev` "Add Bevels" toggle · default `0`
- `offsetmode` "Offset" ordinal · default `fixeddist` · menu: 0 `fixeddist` Fixed Distance, 1 `fixedwidth` Fixed Width
- `bev_amt` "Bevel Amount" float · default `0` · range `0.0001! 10`

## Node type census

`delete` 6, `polyextrude::2.0` 4, `merge` 4, `groupcreate` 3, `xform` 3, `line` 2, `resample` 2, `null` 2, `connectivity` 2, `grouprange` 2, `convert` 1, `texture` 1, `primitive` 1, `fuse` 1, `carve` 1, `switch` 1, `polybevel::2.0` 1, `uvunwrap` 1, `uvlayout::3.0` 1, `normal` 1, `partition` 1, `add` 1, `block_end` 1, `block_begin` 1, `copytopoints` 1, `tube` 1, `mirror` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (47 nodes, context Sop)


#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../dist")` · `points` = 3 · `order` = 4

#### `/trans_pts` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform1` — `xform`
- inputs: 0 ← `trans_pts`
- parms [defaults: consensus(n=3618)]: `group` = trans_pts · `grouptype` = "points" · `t` = 0 ƒ`ch("../arc_height")0000000000000002` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 0.5

#### `/convert1` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtexture1` — `texture`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/resample1` — `resample`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../segs")`

#### `/fuse1` — `fuse`
- inputs: 0 ← `resample1`

#### `/carve1` — `carve`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/primitive1` — `primitive`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=73)]: `s` = 0.56999999999999995 0.56999999999999995 0.56999999999999995 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../plank_length")` 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../plank_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "on" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeBackSeam extrudeFrontSeam" · `grouptype` = 4 · `offsetmode` = ƒ`ch("../offsetmode")` · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/switch1` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_bev")`

#### `/transform2` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/null1` — `null`
- inputs: 0 ← `resample1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.10000000000000001 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.042000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `transform2`; 1 ← `polyextrude4`

#### `/merge3` — `merge`
- inputs: 0 ← `merge1`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res4"

#### `/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "prim" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.01 · `height` = 1 · `cols` = 12

#### `/transform3` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/delete1` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/group1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.5008319616317749 1.4514274001121521 5.2987393736839294 · `t` = 1.1697067022323608 0.22571370005607605 2.1437530778348446 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/add1` — `add`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=450)]: `points` = 1 · `add` = "group" · `closedall` = "off" · `usept0` = "off"

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=108)]: `connecttype` = "point" · `createvarmap` = "on" · `varname` = $CLASS

#### `/partition1` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = piece_$CLASS

#### `/connectivity2` — `connectivity`
- inputs: 0 ← `partition1`

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/resample2` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/ctr_pts` — `groupcreate`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `ctr_pts`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/delete3` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = ctr_pts · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/last_pts` — `grouprange`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/delete4` — `delete`
- inputs: 0 ← `last_pts`
- parms [defaults: consensus(n=3347)]: `group` = last_pts · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/delete5` — `delete`
- inputs: 0 ← `last_pts`
- parms [defaults: consensus(n=3347)]: `group` = last_pts · `negate` = "dele" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/delete6` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/merge2` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete6`

#### `/copytopoints1` — `copytopoints`
- inputs: 0 ← `transform3`; 1 ← `merge2`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/mirror1` — `mirror`
- inputs: 0 ← `copytopoints1`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/merge4` — `merge`
- inputs: 0 ← `normal1`; 1 ← `mirror1`

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = 1 · `points` = 2 · `order` = 4

## Code (wrangles, Python, multi-line strings) in full
