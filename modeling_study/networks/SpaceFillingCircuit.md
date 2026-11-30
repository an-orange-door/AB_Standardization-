# SpaceFillingCircuit 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.SpaceFillingCircuit.1.0.hda`
- extracted: `C:/abtmp/mx/SpaceFillingCircuit_1.0/AB_8_8Sop_1SpaceFillingCircuit_8_81.0`
- operator: `AB::SpaceFillingCircuit::1.0` label "AB Space Filling Circuit"
- inputlabel 1 Init Geo
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `Version`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 24
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `startpts` "Start Points" string · default `0-3` · scripted menutoggle: `opmenu -l -a findshortestpath1 startpts`
- `resimulate` "Reset Simulation" button · default `0` · range `0 1`
- `speed` "Speed" float · default `0.1` · range `0.1 1`
- `rotate_chance` "Rotate Chance" float · default `0.25` · range `0.05 1`
- `steps_between_bends` "Steps Between Bends" integer · default `3` · range `4 10`
- `seed` "Seed" float · default `0.422` · range `0.1234 1`
- `WireColor` "Wire Color" ramp_rgb · default `2` · range `1! 10`

## Node type census

`attribwrangle` 4, `block_begin` 3, `block_end` 2, `convert` 2, `solver` 1, `add` 1, `findshortestpath` 1, `output` 1, `connectivity` 1, `fuse::2.0` 1, `refine` 1, `texture` 1, `line` 1, `sweep::2.0` 1, `xform` 1, `switch` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (23 nodes, context Sop)


#### `/add1` — `add`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/initial_conditions` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/solver1` — `solver`
- inputs: 0 ← `initial_conditions`
- parms: `resimulate` = ƒ`ch("../resimulate")` · `useinitialsop` = "off" · `initialsop` = "" · `startframe` = 1 · `substep` = 1 · `cacheenabled` = "on" · `cachetodisk` = "off" · `cachemaxsize` = 5000 · `sepparm` =  · `speed` = ƒ`ch("../speed")` · `rotate_chance` = ƒ`ch("../rotate_chance")` · `steps_between_bends` = ƒ`ch("../steps_between_bends")` · `seed` = ƒ`ch("../seed")`
- spare parms: `resimulate`, `useinitialsop`, `initialsop`, `startframe`, `substep`, `cacheenabled`, `cachetodisk`, `cachemaxsize`, `sepparm`, `speed`, `rotate_chance`, `steps_between_bends`, `seed`

#### `/group_ends` — `attribwrangle`
- inputs: 0 ← `solver1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/findshortestpath1` — `findshortestpath`
- inputs: 0 ← `group_ends`
- parms [defaults: consensus(n=2)]: `startpts` = ƒ`chs("../startpts")` · `endpts` = ends · `enableadjattrib` = "off" · `adjattrib` = neighbours · `outputpaths` = "on" · `multiplicity` = "anytoeach" · `keep` = "off" · `enableoutputcost` = "on" · `outputcost` = cost · `enableoutputprevptnum` = "off" · `outputprevptnum` = prevpt · `enableoutputptnum` = "on" · `outputptnum` = origpt · `enablepathsgroup` = "off" · `pathsgroup` = paths · `enableoutputstartpt` = "off" · `outputstartpt` = startpt · `enableoutputendpt` = "off" · `outputendpt` = endpt · `enableoutputpathcost` = "off" · `outputpathcost` = pathcost · `enablemaxcost` = "off" · `maxcost` = 10 · `enablecost` = "off" · `cost` = "" · `enableprimcost` = "off" · `primcost` = "" · `omitdistance` = "off" · `considerturning` = "off" · `enableangularcost` = "off" · `angularcost` = "" · `enablecustomcost` = "off" · `customcost` = 0 · `enableprimcustomcost` = "off" · `overrideheuristic` = "off" · `heuristic` = 0 · `enableprimgroup` = "off" · `primgroup` = "" · `enabledirectedprims` = "off" · `directedprims` = "" · `enableavoidedges` = "off" · `avoidedges` = ""

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `findshortestpath1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/convert1` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `convert1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/refine1` — `refine`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.01 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `refine1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../WireColor")` · `Ramp_Color1pos` = ƒ`ch("../WireColor1pos")` · `Ramp_Color1c` = ƒ`ch("../WireColor1cr")` ƒ`ch("../WireColor1cg")` ƒ`ch("../WireColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../WireColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../WireColor2pos")` · `Ramp_Color2c` = ƒ`ch("../WireColor2cr")` ƒ`ch("../WireColor2cg")` ƒ`ch("../WireColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../WireColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 0.1 · `points` = 2 · `order` = 4

#### `/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 1 1 1 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "y" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/foreach_end2` — `block_end` [template]
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/switch1` — `switch`
- inputs: 0 ← `uvtexture1`; 1 ← `foreach_end2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/convert2` — `convert`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/output0` — `output` [display, render]
- inputs: 0 ← `convert2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/initial_conditions` · `snippet` (attribwrangle)
```c
v@v = normalize(@P);
@Cd = {1,0,0};

// i@straight resets to zero any time a change of direction occurs.
// lines won't branch or turn if i@straight < threshold.
i@straight = 0;
```

### `/group_ends` · `snippet` (attribwrangle)
```c
// group endpoints
if(neighbourcount(0,@ptnum) < 2) {
    @group_ends = 1;
}
```

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
