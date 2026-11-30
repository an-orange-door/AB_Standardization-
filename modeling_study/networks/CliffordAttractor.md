# CliffordAttractor 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Scatters/AB.CliffordAttractor.1.0.hda`
- extracted: `C:/abtmp/mx/CliffordAttractor_1.0/AB_8_8Sop_1CliffordAttractor_8_81.0`
- operator: `AB::CliffordAttractor::1.0` label "AB Clifford Attractor"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 44
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `a` "a" float · default `-2.538` · range `-3 3`
- `b` "b" float · default `-0.42` · range `-3 3`
- `c` "c" float · default `0.1` · range `-3 3`
- `d` "d" float · default `-1` · range `-3 3`
- `e` "e" float · default `-1.053` · range `-3 3`
- `f` "b" float · default `1` · range `-3 3`

## Node type census

`multiply` 9, `parameter` 6, `trig` 6, `add` 3, `constant` 3, `inttofloat` 2, `vopsop` 1, `global` 1, `output` 1, `while` 1, `suboutput` 1, `subinput` 1, `compare` 1, `addconst` 1, `vectofloat` 1, `floattovec` 1, `addattrib` 1, `divide` 1, `importattrib` 1, `pointgenerate` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (2 nodes, context Sop)


#### `/pointgenerate1` — `pointgenerate`
- parms [defaults: consensus(n=3)]: `group` = "" · `keep` = "off" · `ptsperpt` = "off" · `npts` = 5000 · `nptsperpt` = 10 · `doattrib` = "off" · `attrib` = "" · `seed` = 0 · `dogroup` = "off" · `ggroup` = generated · `dopointnum` = "off" · `spointnum` = pointnum · `dopointidx` = "off" · `spointidx` = pointidx · `docopyattribs` = "off" · `attribstocopy` = *

#### `/clifford_attractor` — `vopsop` [display, render]
- inputs: 0 ← `pointgenerate1`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `a` = ƒ`ch("../a")` · `b` = ƒ`ch("../b")` · `c` = ƒ`ch("../c")` · `d` = ƒ`ch("../d")` · `e` = ƒ`ch("../e")` · `f` = ƒ`ch("../f")`
- spare parms: `a`, `b`, `c`, `d`, `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `e`, `f`

### Network `/clifford_attractor` (11 nodes, context Vop)


#### `/clifford_attractor/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/clifford_attractor/constant1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 1 · `constname` = constant · `constlabel` = Constant

#### `/clifford_attractor/constant2` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = previous_ptnum · `constlabel` = evio

#### `/clifford_attractor/ptnum` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/clifford_attractor/initial_value` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 0

#### `/clifford_attractor/while1` — `while`
- inputs: 0 ← `constant1`; 1 ← `global1` (out 8); 2 ← `constant2`; 3 ← `initial_value` (out 1)
- parms [defaults: consensus(n=1)]: `condition` = "true"

#### `/clifford_attractor/addattrib1` — `addattrib`
- inputs: 1 ← `while1` (out 1)
- parms [defaults: consensus(n=4)]: `signature` = i · `attrib` = iterations · `localvar` = "" · `adata_f` = 0 · `adata_i` = 0 · `adata` = 0 0 0 · `adata_v4` = 0 0 0 0 · `adata_m3` = 1 0 0 0 1 0 0 0 1 · `adata_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `typemodifier` = ""

#### `/clifford_attractor/inttofloat1` — `inttofloat`
- inputs: 0 ← `addattrib1`
- parms [defaults: consensus(n=2)]: `ival` = 0

#### `/clifford_attractor/inttofloat2` — `inttofloat`
- inputs: 0 ← `global1` (out 11)
- parms [defaults: consensus(n=2)]: `ival` = 0

#### `/clifford_attractor/divide1` — `divide`
- inputs: 0 ← `inttofloat1`; 1 ← `inttofloat2`

#### `/clifford_attractor/output1` — `output`
- inputs: 0 ← `while1` (out 2); 8 ← `divide1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/clifford_attractor/while1` (30 nodes, context Vop)

- network boxes: `end_condition`, `term_for_x`, `term_for_z`, `term_for_z1`

#### `/clifford_attractor/while1/subinput1` — `subinput`

#### `/clifford_attractor/while1/prev_less_current` — `compare`
- inputs: 0 ← `subinput1` (out 2); 1 ← `subinput1` (out 1)
- parms: `cmp` = lt · `input2` = 0 · `input2_i` = 0 · `input2_s` = ""

#### `/clifford_attractor/while1/addconst1` — `addconst`
- inputs: 0 ← `subinput1` (out 2)
- parms [defaults: consensus(n=5)]: `signature` = default · `addconst` = 1

#### `/clifford_attractor/while1/xyz` — `vectofloat`
- inputs: 0 ← `subinput1` (out 3)

#### `/clifford_attractor/while1/control_variable_01` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = a · `parmlabel` = a · `parmtype` = "float" · `floatdef` = -1.39999998 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/clifford_attractor/while1/a_mult_z` — `multiply`
- inputs: 0 ← `xyz` (out 2); 1 ← `control_variable_01`

#### `/clifford_attractor/while1/sin_az` — `trig`
- inputs: 0 ← `a_mult_z`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_sin · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/control_variable_03` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = c · `parmlabel` = c · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/clifford_attractor/while1/a_mult_x` — `multiply`
- inputs: 0 ← `control_variable_01`; 1 ← `xyz`

#### `/clifford_attractor/while1/cos_ax` — `trig`
- inputs: 0 ← `a_mult_x`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_cos · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/c_mult_cos_ax` — `multiply`
- inputs: 0 ← `control_variable_03`; 1 ← `cos_ax`

#### `/clifford_attractor/while1/add1` — `add`
- inputs: 0 ← `sin_az`; 1 ← `c_mult_cos_ax`

#### `/clifford_attractor/while1/control_variable_02` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = b · `parmlabel` = b · `parmtype` = "float" · `floatdef` = 1.60000002 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/clifford_attractor/while1/b_mult_x1` — `multiply`
- inputs: 0 ← `control_variable_02`; 1 ← `xyz`

#### `/clifford_attractor/while1/sin_bx1` — `trig`
- inputs: 0 ← `b_mult_x1`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_sin · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/control_variable_05` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = e · `parmlabel` = d · `parmtype` = "float" · `floatdef` = 0.69999998799999996 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/clifford_attractor/while1/b_mult_y` — `multiply`
- inputs: 0 ← `control_variable_02`; 1 ← `xyz` (out 1)

#### `/clifford_attractor/while1/cos_bz1` — `trig`
- inputs: 0 ← `b_mult_y`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_cos · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/d_mult_cos_ax2` — `multiply`
- inputs: 0 ← `control_variable_05`; 1 ← `cos_bz1`

#### `/clifford_attractor/while1/add3` — `add`
- inputs: 0 ← `sin_bx1`; 1 ← `d_mult_cos_ax2`

#### `/clifford_attractor/while1/b_mult_x` — `multiply`
- inputs: 0 ← `control_variable_02`; 1 ← `xyz`

#### `/clifford_attractor/while1/sin_bx` — `trig`
- inputs: 0 ← `b_mult_x`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_sin · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/control_variable_04` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = d · `parmlabel` = d · `parmtype` = "float" · `floatdef` = 0.69999998799999996 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/clifford_attractor/while1/b_mult_z` — `multiply`
- inputs: 0 ← `control_variable_01`; 1 ← `xyz` (out 2)

#### `/clifford_attractor/while1/cos_bz` — `trig`
- inputs: 0 ← `b_mult_z`
- parms [defaults: consensus(n=6)]: `signature` = default · `func` = vop_cos · `rad` = 0 · `rad_u` = 0 0 · `rad_v` = 0 0 0 · `rad_p` = 0 0 0 · `rad_n` = 0 0 0 · `rad_c` = 0 0 0 · `rad_v4` = 0 0 0 0 · `rad_uf` = 0 · `rad_uv` = 0 0 0 · `rad_up` = 0 0 0 · `rad_un` = 0 0 0 · `rad_uc` = 0 0 0 · `freq` = 1 · `offset` = 0

#### `/clifford_attractor/while1/d_mult_cos_ax1` — `multiply`
- inputs: 0 ← `control_variable_04`; 1 ← `cos_bz`

#### `/clifford_attractor/while1/add2` — `add`
- inputs: 0 ← `sin_bx`; 1 ← `d_mult_cos_ax1`

#### `/clifford_attractor/while1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `add3`; 2 ← `add2`

#### `/clifford_attractor/while1/suboutput1` — `suboutput` [display, render]
- inputs: 0 ← `prev_less_current`; 2 ← `addconst1`; 3 ← `floattovec1`
- parms [defaults: consensus(n=5)]: `name1` = "" · `label1` = "" · `name2` = "" · `label2` = "" · `name3` = "" · `label3` = "" · `name4` = "" · `label4` = "" · `name5` = "" · `label5` = "" · `name6` = "" · `label6` = "" · `name7` = "" · `label7` = "" · `name8` = "" · `label8` = "" · `name9` = "" · `label9` = "" · `name10` = "" · `label10` = "" · `name11` = "" · `label11` = "" · `name12` = "" · `label12` = "" · `name13` = "" · `label13` = "" · `name14` = "" · `label14` = "" · `name15` = "" · `label15` = "" · `name16` = "" · `label16` = "" · `name17` = "" · `label17` = "" · `name18` = "" · `label18` = "" · `name19` = "" · `label19` = "" · `name20` = "" · `label20` = "" · `name21` = "" · `label21` = "" · `name22` = "" · `label22` = "" · `name23` = "" · `label23` = "" · `name24` = "" · `label24` = "" · `name25` = "" · `label25` = "" · `name26` = "" · `label26` = "" · `name27` = "" · `label27` = "" · `name28` = "" · `label28` = "" · `name29` = "" · `label29` = "" · `name30` = "" · `label30` = "" · `name31` = "" · `label31` = "" · `name32` = "" · `label32` = "" · `name33` = "" · `label33` = "" · `name34` = "" · `label34` = "" · `name35` = "" · `label35` = "" · `name36` = "" · `label36` = "" · `name37` = "" · `label37` = "" · `name38` = "" · `label38` = "" · `name39` = "" · `label39` = "" · `name40` = "" · `label40` = "" · `name41` = "" · `label41` = "" · `name42` = "" · `label42` = "" · `name43` = "" · `label43` = "" · `name44` = "" · `label44` = "" · `name45` = "" · `label45` = "" · `name46` = "" · `label46` = "" · `name47` = "" · `label47` = "" · `name48` = "" · `label48` = "" · `name49` = "" · `label49` = "" · `name50` = "" · `label50` = "" · `name51` = "" · `label51` = "" · `name52` = "" · `label52` = "" · `name53` = "" · `label53` = "" · `name54` = "" · `label54` = "" · `name55` = "" · `label55` = "" · `name56` = "" · `label56` = "" · `name57` = "" · `label57` = "" · `name58` = "" · `label58` = "" · `name59` = "" · `label59` = "" · `name60` = "" · `label60` = "" · `name61` = "" · `label61` = "" · `name62` = "" · `label62` = "" · `name63` = "" · `label63` = "" · `name64` = "" · `label64` = ""

#### `/clifford_attractor/while1/control_variable_06` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = f · `parmlabel` = b · `parmtype` = "float" · `floatdef` = 1.60000002 · `float3def` = 0 0 0 · `rangeflt` = -3 3 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

## Code (wrangles, Python, multi-line strings) in full
