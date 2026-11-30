# SignPlate 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.SignPlate.1.0.hda`
- extracted: `C:/abtmp/mx/SignPlate_1.0/AB_8_8Sop_1SignPlate_8_81.0`
- operator: `AB::SignPlate::1.0` label "AB Sign Plate"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `Tools.shelf`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 20
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- **[group] Sign Plate** (`SignPlate`)
  - `Shape` "Shape" ordinal · default `0` · menu: 0 `Rectangle` Rectangle, 1 `Circle` Circle, 2 `Ellipse` Ellipse, 3 `Diamond` Diamond, 4 `Triangle` Triangle, 5 `Octagon` Octagon, 6 `Traced` Traced (cached profile)
  - `Width` "Width" float · default `0.76` · range `0.05 6`
  - `Aspect` "Aspect" float · default `1` · range `0.1 8`
  - `Thickness` "Thickness" float · default `0.012` · range `0.001 0.1`
  - `CornerRadius` "Corner Radius" float · default `0.02` · range `0 0.3`
  - `CornerDivs` "Corner Divisions" integer · default `8` · range `1 16`
  - `ChamferSize` "Edge Chamfer" float · default `0.001` · range `0 0.01`
  - **[groupcollapsible] UV Window** (`UVWindowFolder`)
    - `UMin` "U Min" float · default `0` · range `0 1`
    - `VMin` "V Min" float · default `0` · range `0 1`
    - `UMax` "U Max" float · default `1` · range `0 1`
    - `VMax` "V Max" float · default `1` · range `0 1`
  - **[groupcollapsible] Identity** (`Identity`)
    - `SignCode` "Sign Code" string · default ``
    - `SignName` "Sign Name" string · default ``
    - `SignShapeName` "Shape Name" string · default ``
    - `TexturePath` "Texture Path" file · default ``
    - `TracedFile` "Traced Profile File" file · default ``
    - `MatFront` "Material Front" string · default ``
    - `MatBack` "Material Back" string · default ``
  - **[groupcollapsible] Derived (driven by Shape)** (`Derived`)
    - `ProfileBranch` "Profile Branch" integer · default `[ if(ch("Shape")==0, 1, if(ch("Shape")==6, 2, 0)) hscript-expr ]` · range `0 10`
    - `ShapeDivs` "Shape Divisions" integer · default `[ if(ch("Shape")==3, 4, if(ch("Shape")==4, 3, if(ch("Shape")==5, 8, 64))) hscript-expr ]` · range `0 10`
    - `ShapeRotate` "Shape Rotate" float · default `[ if(ch("Shape")==4, -90, if(ch("Shape")==5, 22.5, 0)) hscript-expr ]` · range `0 10`

## Node type census

`switch` 3, `attribwrangle` 3, `xform` 2, `polybevel::3.0` 2, `circle` 1, `reverse` 1, `grid` 1, `file` 1, `polyextrude::2.0` 1, `groupcreate` 1, `uvunwrap` 1, `null` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (19 nodes, context Sop)


#### `/NGonProfile` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `reverse` = "on" · `t` = 0 0 0 · `r` = 0 0 ƒ`ch("../ShapeRotate")` · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../ShapeDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/ReverseNGon` — `reverse`
- inputs: 0 ← `NGonProfile`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/RectProfile` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/TracedProfile` — `file`
- parms [defaults: consensus(n=86)]: `file` = ƒ`chs("../TracedFile")` · `missingframe` = "empty" · `index` = ƒ`$FF-ch("f1")`

#### `/SwitchProfile` — `switch`
- inputs: 0 ← `ReverseNGon`; 1 ← `RectProfile`; 2 ← `TracedProfile`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ProfileBranch")`

#### `/NormaliseProfile` — `xform`
- inputs: 0 ← `SwitchProfile`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1.0 / max(bbox(opinputpath(".",0), D_XSIZE), 1e-6)` ƒ`1.0 / max(bbox(opinputpath(".",0), D_YSIZE), 1e-6)` 1 · `scale` = 1

#### `/RoundCorners` — `polybevel::3.0`
- inputs: 0 ← `NormaliseProfile`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../CornerRadius") / max(ch("../Width"), 1e-6)` · `filletshape` = "round" · `divisions` = ƒ`ch("../CornerDivs")`

#### `/BevelSwitch` — `switch`
- inputs: 0 ← `NormaliseProfile`; 1 ← `RoundCorners`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../CornerRadius") > 0 && ch("../Shape") != 1 && ch("../Shape") != 2 && ch("../Shape") != 5`

#### `/FitToAspect` — `xform`
- inputs: 0 ← `BevelSwitch`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("../Width") / max(bbox(opinputpath(".",0), D_XSIZE), 1e-6)` ƒ`ch("../Width") / ch("../Aspect") / max(bbox(opinputpath(".",0), D_YSIZE), 1e-6)` 1 · `scale` = 1

#### `/ExtrudePlate` — `polyextrude::2.0`
- inputs: 0 ← `FitToAspect`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-ch("../Thickness")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = __front · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = __back · `outputsidegrp` = "on" · `sidegrp` = __side

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `ExtrudePlate`
- parms [defaults: consensus(n=2338)]: `groupname` = ƒ`opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/ChamferEdges` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "edges" · `offset` = ƒ`ch("../ChamferSize")` · `filletshape` = "chamfer" · `divisions` = 1

#### `/ChamferSwitch` — `switch`
- inputs: 0 ← `ExtrudePlate`; 1 ← `ChamferEdges`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ChamferSize") > 0`

#### `/UnwrapSides` — `uvunwrap`
- inputs: 0 ← `ChamferSwitch`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/SetFrontUVs` — `attribwrangle`
- inputs: 0 ← `UnwrapSides`
- parms: `class` = "vertex" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/SetZoneNames` — `attribwrangle`
- inputs: 0 ← `SetFrontUVs`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/StampIdentity` — `attribwrangle`
- inputs: 0 ← `SetZoneNames`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/OUT_SIGNPLATE` — `null` [display, render]
- inputs: 0 ← `StampIdentity`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `OUT_SIGNPLATE`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/SetFrontUVs` · `snippet` (attribwrangle)
```c
// The front face reads the measured content window out of the untouched
// 2048 frame, so artwork lands centred with no crop and no re-export.
if (!inprimgroup(0, "__front", @primnum)) return;
vector bmin, bmax;
getbbox(0, bmin, bmax);
vector p = point(0, "P", @ptnum);
v@uv = set(fit(p.x, bmin.x, bmax.x, chf("../UMin"), chf("../UMax")),
           fit(p.y, bmin.y, bmax.y, chf("../VMin"), chf("../VMax")), 0);
```

### `/SetZoneNames` · `snippet` (attribwrangle)
```c
// Canonical zone names. SignFront carries the artwork; everything else is
// the galvanised plate, same material as the pole.
s@name = inprimgroup(0, "__front", @primnum) ? "SignFront" : "SignBack";
string mf = chs("../MatFront"), mb = chs("../MatBack");
if (s@name == "SignFront" && mf != "") s@shop_materialpath = mf;
if (s@name == "SignBack"  && mb != "") s@shop_materialpath = mb;
```

### `/StampIdentity` · `snippet` (attribwrangle)
```c
// Detail attributes so an exported plate says which sign it is.
s@sign_code    = chs("../SignCode");
s@sign_name    = chs("../SignName");
s@sign_shape   = chs("../SignShapeName");
s@sign_texture = chs("../TexturePath");
f@sign_aspect  = chf("../Aspect");
f@sign_width   = chf("../Width");
```
