# UnrealTerrainWrite 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.UnrealTerrainWrite.1.0.hda`
- extracted: `C:/abtmp/mx/UnrealTerrainWrite_1.0/AB_8_8Sop_1UnrealTerrainWrite_8_81.0`
- operator: `AB::UnrealTerrainWrite::1.0` label "AB Terrain Write"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 2
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `execute` "Save to Disk" button · default `0`
- `sopoutput` "Output File" file · default `$JOB/bgeo/$OS.$F.bgeo.sc` · scripted menureplace: `opmenu -l -a rop_geometry1 sopoutput`

## Node type census

`rop_geometry` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (1 nodes, context Sop)


#### `/rop_geometry1` — `rop_geometry`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=13)]: `execute` = ƒ`ch("../execute")` · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge3 · `sopoutput` = ƒ`chs("../sopoutput")` · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

## Code (wrangles, Python, multi-line strings) in full
