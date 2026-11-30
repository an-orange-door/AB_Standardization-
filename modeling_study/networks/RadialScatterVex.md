# RadialScatterVex 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Scatters/AB.RadialScatterVex.1.0.hda`
- extracted: `C:/abtmp/mx/RadialScatterVex_1.0/AB_8_8Sop_1RadialScatterVex_8_81.0`
- operator: `AB::RadialScatterVex::1.0` label "AB Radial Scatter Vex"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `npts` "Number Of Points" integer · default `10000` · range `0! 10000`
- `exponent` "Exponent" float · default `0.065` · range `0 1`
- `seed` "Seed" integer · default `10` · range `0 10`
- `vex_precision` "VEX Precision" string · default `auto` · menu: 0 `auto` Auto, 1 `32` 32 Bit, 2 `64` 64 Bit (Experimental)

## Node type census

`attribwrangle` 1, `pointgenerate` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/pointgenerate1` — `pointgenerate`
- parms [defaults: consensus(n=3)]: `group` = "" · `keep` = "off" · `ptsperpt` = "off" · `npts` = ƒ`ch("../npts")` · `nptsperpt` = 10 · `doattrib` = "off" · `attrib` = "" · `seed` = 0 · `dogroup` = "off" · `ggroup` = generated · `dopointnum` = "off" · `spointnum` = pointnum · `dopointidx` = "off" · `spointidx` = pointidx · `docopyattribs` = "off" · `attribstocopy` = *

#### `/attribwrangle3` — `attribwrangle` [display, render]
- inputs: 0 ← `pointgenerate1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = ƒ`chs("../vex_precision")` · `exponent` = ƒ`ch("../exponent")` · `seed` = ƒ`ch("../seed")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `exponent`, `seed`, `vex_precision`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
#include <voplib.h>

float seed = chi("seed");
float exp = chf("exponent");

@Cd = rand(@ptnum * seed);
float radial = @Cd.r * M_PI * 2;
float radius = pow(@Cd.b, exp);

@P = vop_frompolar(0, radial, radius);
@Cd.g = @Cd.r;
```
