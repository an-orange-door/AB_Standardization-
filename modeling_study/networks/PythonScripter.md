# PythonScripter 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.PythonScripter.1.0.hda`
- extracted: `C:/abtmp/mx/PythonScripter_1.0/AB_8_8Sop_1PythonScripter_8_81.0`
- operator: `AB::PythonScripter::1.0` label "AB Python Scripter"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 2
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `parm` "Label" string · default ``
- `parm2` "Run" button · default `0` · callback `exec(kwargs['node'].parm('parm').eval())`

## Node type census

`null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (1 nodes, context Sop)


#### `/null1` — `null` [display, render]
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
