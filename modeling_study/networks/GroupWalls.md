# GroupWalls 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingHelpers/AB.GroupWalls.2.0.hda`
- extracted: `C:/abtmp/mx/GroupWalls_2.0/AB_8_8Sop_1GroupWalls_8_82.0`
- operator: `AB::GroupWalls::2.0` label "AB Group Walls"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 8
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`groupcreate` 6, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/x1` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/x2` — `groupcreate`
- inputs: 0 ← `x1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/z1` — `groupcreate`
- inputs: 0 ← `x2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/z2` — `groupcreate`
- inputs: 0 ← `z1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/y1` — `groupcreate`
- inputs: 0 ← `z2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/y2` — `groupcreate` [display, render]
- inputs: 0 ← `y1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/OUT` — `null`
- inputs: 0 ← `y2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
