# ManhattenDistance 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Panels/AB.ManhattenDistance.2.0.hda`
- extracted: `C:/abtmp/mx/ManhattenDistance_2.0/AB_8_8Sop_1ManhattenDistance_8_82.0`
- operator: `AB::ManhattenDistance::2.0` label "AB Manhatten Distance"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 61
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ScatterPoints` "Scatter Points" integer · default `40` · range `1 100000`
- `GF_signGraphic` "Gf Signgraphic" ramp_rgb · default `5` · range `1! 10`
- `divsu` "Line Div" integer · default `4` · range `2! 20`
- `FinalSize` "Final Size" float · default `512` · range `1! 4096`

## Node type census

`attribwrangle` 8, `block_begin` 5, `delete` 4, `attribdelete` 3, `block_end` 3, `convert` 3, `output` 3, `groupdelete` 3, `null` 2, `polyextrude::2.0` 2, `merge` 2, `groupcreate` 2, `connectivity` 2, `carve` 2, `xform` 2, `texture` 2, `grid` 1, `scatter::2.0` 1, `fuse::2.0` 1, `divide` 1, `refine` 1, `switch` 1, `attribcreate::2.0` 1, `timeshift` 1, `grouprange` 1, `normal` 1, `name` 1, `ends` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (60 nodes, context Sop)

- dots: __dot1 ← attribwrangle13 0 1

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 20 · `cols` = 20

#### `/scatter1` — `scatter::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../ScatterPoints")` · `usedensityattrib` = "off" · `seed` = 1 · `relaxiterations` = 0 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/Manhattan_Dist` — `attribwrangle`
- inputs: 0 ← `grid1`; 1 ← `scatter1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/Point_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `Manhattan_Dist`
- parms: `snippet` = "@Cd = rand(@val);" · `bindings` = 0 · `groupbindings` = 0

#### `/create_egdes` — `attribwrangle`
- inputs: 0 ← `Point_rand_Cd_on_val`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/fill_triangle` — `attribwrangle`
- inputs: 0 ← `create_egdes`
- parms: `group` = triangle · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `fill_triangle`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = Cd

#### `/Prim_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `Prim_rand_Cd_on_val`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/divide1` — `divide`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.09 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/null1` — `null`
- inputs: 0 ← `refine1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/convert4` — `convert`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `convert4`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = val · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `polyextrude1`
- parms: `ptdel` = "dist val" · `primdel` = "nvals val vts Cd"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = triangle

#### `/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `groupdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_GF_signGraphic` = 1 · `GF_signGraphic` = ƒ`ch("../GF_signGraphic")` · `GF_signGraphic1pos` = ƒ`ch("../GF_signGraphic1pos")` · `GF_signGraphic1c` = ƒ`ch("../GF_signGraphic1cr")` ƒ`ch("../GF_signGraphic1cg")` ƒ`ch("../GF_signGraphic1cb")` · `GF_signGraphic1interp` = ƒ`ch("../GF_signGraphic1interp")` · `GF_signGraphic2pos` = ƒ`ch("../GF_signGraphic2pos")` · `GF_signGraphic2c` = ƒ`ch("../GF_signGraphic2cr")` ƒ`ch("../GF_signGraphic2cg")` ƒ`ch("../GF_signGraphic2cb")` · `GF_signGraphic2interp` = ƒ`ch("../GF_signGraphic2interp")` · `GF_signGraphic3pos` = ƒ`ch("../GF_signGraphic3pos")` · `GF_signGraphic3c` = ƒ`ch("../GF_signGraphic3cr")` ƒ`ch("../GF_signGraphic3cg")` ƒ`ch("../GF_signGraphic3cb")` · `GF_signGraphic3interp` = ƒ`ch("../GF_signGraphic3interp")` · `GF_signGraphic4pos` = ƒ`ch("../GF_signGraphic4pos")` · `GF_signGraphic4c` = ƒ`ch("../GF_signGraphic4cr")` ƒ`ch("../GF_signGraphic4cg")` ƒ`ch("../GF_signGraphic4cb")` · `GF_signGraphic4interp` = ƒ`ch("../GF_signGraphic4interp")` · `GF_signGraphic5pos` = ƒ`ch("../GF_signGraphic5pos")` · `GF_signGraphic5c` = ƒ`ch("../GF_signGraphic5cr")` ƒ`ch("../GF_signGraphic5cg")` ƒ`ch("../GF_signGraphic5cb")` · `GF_signGraphic5interp` = ƒ`ch("../GF_signGraphic5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_GF_signGraphic`, `GF_signGraphic`, `vex_strictvariables`

#### `/delete2` — `delete`
- inputs: 0 ← `attribwrangle13`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/connectivity2` — `connectivity`
- inputs: 0 ← `groupdelete2`

#### `/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/convert5` — `convert`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/carve3` — `carve` [bypass]
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../divsu")` · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/delete7` — `delete`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3347)]: `group` = `(chs("../carve3/divsu")-1)` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvtexture3` — `texture`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/foreach_end5` — `block_end`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end5`

#### `/RoadLines1` — `groupcreate`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines1`

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/carve2` — `carve`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = KEYFRAMED(2 seg) bezier(); bezier() · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Timeshift · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(fit01(rand(detail("../foreach_begin4_metadata1", "iteration", 0)) ,1.0, 100))` 0 0 0 · `string1` = ""

#### `/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribcreate1`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/LinesOut` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/timeshift1` — `timeshift`
- inputs: 0 ← `LinesOut`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F-ch("Shift")` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND` · `Shift` = ƒ`point("../LinesOut", 0, "Timeshift", 0)`
- spare parms: `method`, `frame`, `integerframe`, `time`, `rangeclamp`, `frange`, `trange`, `Shift`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPoints · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/RoadLines` — `groupcreate`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines`

#### `/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge2`; 2 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../FinalSize")`

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `transform2`
- parms: `ptdel` = "Timeshift bld_id colorid Cd id" · `vtxdel` = uv · `primdel` = "class name" · `dtldel` = xform

#### `/name2` — `name`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Block · `name1` = Block

#### `/groupdelete3` — `groupdelete` [template]
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/delete5` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvtexture2` — `texture`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/normal1` — `normal`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/delete6` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/polyextrude2` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/output2` — `output`
- inputs: 0 ← `polyextrude2`
- parms: `outputidx` = 2

## Code (wrangles, Python, multi-line strings) in full

### `/Manhattan_Dist` · `snippet` (attribwrangle)
```c
float mindist = 999999.9;
int index = -1;
for(int i=0; i<npoints(1); i++){
    vector pos = point(1, "P", i);
    
    float dist = abs(pos.x - @P.x) + abs(pos.z - @P.z);
    
    if(mindist > dist){
        mindist = dist;
        index = i;
    }
}

i@val = index;
f@dist = mindist;
```

### `/create_egdes` · `snippet` (attribwrangle)
```c
int vts[] = primvertices(0, @primnum);
i[]@vts = vts;

int vt0 = vts[0];
int pt0 = vertexpoint(0, vt0);
int val0 = point(0, "val", pt0);

int offset = -1;
int vals[] = array();
for(int i=0; i<len(vts); i++){
    int vt = vts[i];
    int pt = vertexpoint(0, vt);
    int val = point(0, "val", pt);
    
    int vt2 = vts[(i+1) % len(vts)];
    int pt2 = vertexpoint(0, vt2);
    int val2 = point(0, "val", pt2);
    
    if(offset == -1 && val != val2){
        offset = i;
    }
    
    append(vals, val);
}



vals = sort(vals);
int nvals[] = array(vals[0]);
for(int i=0; i < len(vals)-1; i++){
    int val1 = vals[i];
    int val2 = vals[i+1];
    
    if(val1 != val2){
        append(nvals, val2);
    }
}

i[]@nvals = nvals;
int poly = -1;

if(len(nvals) == 1){
    setprimattrib(0, "val", @primnum, nvals[0]);
    //removeprim(0, @primnum, 1);   
}else{
    removeprim(0, @primnum, 1);   
    int vtcount = 0;
    for(int i=offset; i<=len(vts) + offset; i++){
        int vt1 = vts[i % len(vts)];
        int vt2 = vts[(i+1) % len(vts)];
        
        int pt1 = vertexpoint(0, vt1);
        int pt2 = vertexpoint(0, vt2);
        
        vector pos1 = point(0, "P", pt1);
        vector pos2 = point(0, "P", pt2);
        
        vector cd1 = point(0, "Cd", pt1);
        vector cd2 = point(0, "Cd", pt2);
        
        int val1 = point(0, "val", pt1);
        int val2 = point(0, "val", pt2);
        
        if(val1 != val2){
        
           int mpt = addpoint(0, (pos1 + pos2) * 0.5);
           
           if(poly < 0){
             poly = addprim(0, "poly");
             addvertex(0, poly, mpt);
             setprimattrib(0, "val", poly, val2);
             vtcount = 1;
           }else{
             addvertex(0, poly, mpt);
             vtcount ++;
             
             if(len(nvals) >= 3 && vtcount == 3){
                setprimgroup(0, "triangle", poly, 1);
             }
             
             poly = addprim(0, "poly");
             setprimattrib(0, "val", poly, val2);
             addvertex(0, poly, mpt);
             vtcount = 1;
           }
        }
        
        if(poly >= 0){
            addvertex(0, poly, pt2);
            vtcount++;
        }
    }
}
```

### `/fill_triangle` · `snippet` (attribwrangle)
```c
vector cen = getbbox_center(0, itoa(@primnum));

int pts[] = primpoints(0, @primnum);

int newtri = addprim(0, "poly");
for(int i=0; i<len(pts); i++){
    int pt = pts[i];
    vector pos = point(0, "P", pt);
    matrix mat = ident();
    rotate(mat, $PI, set(0, 1, 0));
    
    pos -= cen;
    pos *= mat;
    pos += cen;
    
    int npt = addpoint(0, pos);
    addvertex(0, newtri, npt);
}
setprimattrib(0, "val", newtri, i@val);
```

### `/Prim_rand_Cd_on_val` · `snippet` (attribwrangle)
```c
@Cd = rand(@val);
```

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/attribwrangle13` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_GF_signGraphic"));
v@Cd=vector(chramp('GF_signGraphic', r));
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```
