# PhylotaxisScatter 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Scatters/AB..PhylotaxisScatter.1.0.hda`
- extracted: `C:/abtmp/mx/PhylotaxisScatter_1.0/AB_8_8Sop_1PhylotaxisScatter_8_81.0`
- operator: `AB::PhylotaxisScatter::1.0` label "AB Phylotaxis Scatter"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `rad_fall` "Radius Falloff" float · default `0.34` · range `0.001 10`
- `count` "Number of Points" integer · default `2652` · range `0 10000`

## Node type census

`attribwrangle` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/in_geo` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `in_geo`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "detail" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `rad_fall` = ƒ`ch("../rad_fall")` · `count` = ƒ`ch("../count")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `rad_fall`, `count`, `vex_precision`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int count = ch("count");
float bound = 10.0;
float tau = 2.0 * 6.28318530718; // 2.0 * pi

vector polar_to_cartesian(float theta; float radius;) {
        return set(cos(theta)*radius, 0, sin(theta)*radius);//Formula for Polar Coordinate transformation
        }

float phi = (1.0 * sqrt(5.0)) /2.0;
float golden_angle = (2.0 - phi) * tau;
float radius = 1.0;
float theta = 0.0;
vector pos = {0.0,0.0,0.0};

for (int n = 0; n < count; n++) {//Loop by variable count

        //radius = bound * sqrt((float(n) / float(count)));
        radius = bound * pow((float(n) / float(count)), chf("rad_fall"));
        theta += golden_angle;
                
        pos = polar_to_cartesian( theta, radius);
        addpoint(geoself(), pos);
}   
```
