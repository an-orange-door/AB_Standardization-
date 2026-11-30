# CreateLODs 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.CreateLODs.2.0.hda`
- extracted: `C:/abtmp/mx/CreateLODs_2.0/AB_8_8Sop_1CreateLODs_8_82.0`
- operator: `AB::CreateLODs::2.0` label "AB Lod"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 47
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `object_name` "Object Name" string · default ``

## Node type census

`null` 6, `polyreduce::2.0` 5, `uvunwrap` 5, `uvlayout::3.0` 5, `rop_geometry` 5, `rop_fbx` 5, `attribdelete` 5, `normal` 5, `object_merge` 5

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (46 nodes, context Sop)


#### `/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyreduce1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/polyreduce2` — `polyreduce::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 25 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/polyreduce3` — `polyreduce::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 12.5 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/polyreduce4` — `polyreduce::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 6.25 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/polyreduce5` — `polyreduce::2.0`
- inputs: 0 ← `polyreduce4`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 50 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polyreduce2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `polyreduce3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `polyreduce4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `polyreduce5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/uvlayout7` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MR_01

#### `/_MR_01` — `rop_geometry`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge1 · `sopoutput` = $JOB/bgeo/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LR_01

#### `/_LR_01_BAKE` — `rop_fbx`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/bgeo/$OS.fbx

#### `/_LR_01` — `rop_geometry`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge2 · `sopoutput` = $JOB/bgeo/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LR_02

#### `/_LR_02` — `rop_geometry`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge3 · `sopoutput` = $JOB/bgeo/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LR_03

#### `/_001_LR_03` — `rop_geometry`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge4 · `sopoutput` = $JOB/bgeo/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/object_merge5` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../LR_03

#### `/_001_LR_04` — `rop_geometry`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../object_merge5 · `sopoutput` = $JOB/bgeo/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/_LR_02_BAKE` — `rop_fbx`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/bgeo/$OS.fbx

#### `/_LR_03_BAKE` — `rop_fbx`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/bgeo/$OS.fbx

#### `/_LR_04_BAKE` — `rop_fbx`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/bgeo/$OS.fbx

#### `/_MR_01_BAKE` — `rop_fbx`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/bgeo/$OS.fbx

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout7`
- parms: `dtldel` = "coverage numnonpacked"

#### `/normal1` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 180 · `origifzero` = "off"

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `uvlayout3`
- parms: `dtldel` = "coverage numnonpacked"

#### `/normal3` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 120 · `origifzero` = "off"

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `uvlayout4`
- parms: `dtldel` = "coverage numnonpacked"

#### `/normal4` — `normal`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 180 · `origifzero` = "off"

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `uvlayout5`
- parms: `dtldel` = "coverage numnonpacked"

#### `/normal5` — `normal`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 180 · `origifzero` = "off"

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `uvlayout6`
- parms: `dtldel` = "coverage numnonpacked"

#### `/normal6` — `normal`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 120 · `origifzero` = "off"

#### `/MR_01` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LR_01` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LR_02` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LR_03` — `null`
- inputs: 0 ← `normal5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/LR_04` — `null`
- inputs: 0 ← `normal6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
