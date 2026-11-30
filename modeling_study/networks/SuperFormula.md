# SuperFormula 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.SuperFormula.1.0.hda`
- extracted: `C:/abtmp/mx/SuperFormula_1.0/AB_8_8Sop_1SuperFormula_8_81.0`
- operator: `AB::SuperFormula::1.0` label "AB Super Formula"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 3
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `n1` "N1" float · default `1` · range `0 1`
- `n2` "N2" float · default `10` · range `0 1`
- `n3` "N3" float · default `10` · range `0 1`

## Node type census

`attribwrangle` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/super_form` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `super_form`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "detail" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `n1` = ƒ`ch("../n1")` · `n2` = ƒ`ch("../n2")` · `n3` = ƒ`ch("../n3")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `n1`, `n2`, `n3`, `vex_precision`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int segments = 10000;
float step = 6.28318 / segments;
float a = 1;
float b = 1;
float m = 3; 
float n1 = chf("n1");
float n2 = chf("n2");
float n3 = chf("n3");


float phi = 0;

vector pos = {0,0,0};

for (float o=0.0; o<0.5; o+=0.01 ) {
        for (int i = 0; i < segments; i++) {

        //Superformula
                float c = pow(abs(cos((m * phi)/4) / a), n2);  
                float s = pow(abs(sin((m * phi)/4) / b), n3);  
                float r = pow((c + s), -(1/n1));

                //Polar to cartesian transformation
                pos.x = r * cos(phi);
                pos.y = r * sin(phi); 

                addpoint(geoself(), pos);
                phi += step;
        }

        a += o;
        b += o + 0.1;
}
```
