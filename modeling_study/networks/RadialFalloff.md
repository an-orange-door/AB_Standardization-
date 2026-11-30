# RadialFalloff 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.RadialFalloff.1.0.hda`
- extracted: `C:/abtmp/mx/RadialFalloff_1.0/AB_8_8Sop_1RadialFalloff_8_81.0`
- operator: `AB::RadialFalloff::1.0` label "AB Radial Falloff"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 2
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `min_dist` "Min Dist" float · default `1.91` · range `0 10`
- `max_dist` "Max Dist" float · default `30` · range `0 10`

## Node type census

`attribwrangle` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (1 nodes, context Sop)


#### `/basic_falloff` — `attribwrangle` [display, render]
- inputs: 0 ← `(0)`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `min_dist` = ƒ`ch("../min_dist")` · `max_dist` = ƒ`ch("../max_dist")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `min_dist`, `max_dist`, `vex_precision`

## Code (wrangles, Python, multi-line strings) in full

### `/basic_falloff` · `snippet` (attribwrangle)
```c
float min_dist = ch("min_dist");
float max_dist = ch("max_dist");

vector lookup_pt = {0,0,0};
vector lookup_vec = lookup_pt - @P;
float distance = length(lookup_vec);
vector lookup_dir = normalize(lookup_vec);


float range = max_dist - min_dist;
float norm_dist = (clamp(distance, min_dist, max_dist) - min_dist) / range;


//Now we can do complement and falloff powers

@Cd.r = norm_dist;
@Cd.g = 0;
@Cd.b = 0;
```
