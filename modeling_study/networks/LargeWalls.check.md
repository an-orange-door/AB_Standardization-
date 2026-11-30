# LargeWalls — no-hand-edits check

Source: `C:/abtmp/mx/LargeWalls_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 29 |
| FAIL | H2 | 3 |
| FAIL | H3 | 38 |
| INFO | R1 | 5 |
| REVIEW | R1 | 19 |
| REVIEW | R2 | 1 |
| REVIEW | R7 | 6 |
| REVIEW | R9 | 78 |

## FAIL (70)

- **H3** `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast17` (`blast`): literal component list in `group` = `0 2-4`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H3** `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast21` (`blast`): literal component list in `group` = `3 5-6 8`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit9` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit9` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit12` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit12` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit12` (`edit`): literal component list in `group` = `13-14`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit13` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit13` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit13` (`edit`): literal component list in `group` = `13-14`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit14` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit14` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit14` (`edit`): literal component list in `group` = `0-37`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/edit12` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/edit12` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallBase/CreateWallBase/subnet1/edit12` (`edit`): literal component list in `group` = `11-13 16 26-28 31`
- **H3** `/CreateWallBase/CreateWallBase/subnet1/polyextrude21` (`polyextrude::2.0`): literal component list in `group` = `p34-35 p19-30 p33-20 p4-15 p18-5 p0-1`
- **H1** `/CreateWallBase/CreateWallBase/subnet1/edit13` (`edit`): hand-edit node type
- **H1** `/CreateWallBase/CreateWallBase/subnet1/edit13` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H2** `/CreateWallBase/CreateWallBase/subnet1/edit13` (`edit`): saved data files: edit13.data
- **H3** `/CreateWallBase/CreateWallBase/subnet1/edit13` (`edit`): literal component list in `group` = `10-11 16`
- **H3** `/CreateWallBase/blast16` (`blast`): literal component list in `group` = `14-15`
- **H3** `/CreateWallBase/blast17` (`blast`): literal component list in `group` = `14-15`
- **H3** `/CreateWallBase/blast24` (`blast`): literal component list in `group` = `14-15`
- **H2** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3` (`subnet`): saved data files: subnet3.data
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit7` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit7` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit7` (`edit`): literal component list in `group` = `20-29`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit8` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit8` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit8` (`edit`): literal component list in `group` = `30-39`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast14` (`blast`): literal component list in `group` = `15-16`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit7` (`polysplit::2.0`): hand-edit node type
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast15` (`blast`): literal component list in `group` = `2 4 6 8-14 25 27-33 35 37`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit9` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit9` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit9` (`edit`): literal component list in `group` = `30-31`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polybridge4` (`polybridge`): literal component list in `srcgroup` = `p12-11-29-28-27-20-19`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polybridge4` (`polybridge`): literal component list in `dstgroup` = `p13-10-24-25-26-17-18`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/edit6` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/edit6` (`edit`): literal component list in `group` = `p23-30`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/polybridge4` (`polybridge`): literal component list in `srcgroup` = `p23-30`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/polybridge4` (`polybridge`): literal component list in `dstgroup` = `p31-16`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/blast10` (`blast`): literal component list in `group` = `0-4 15-24 35-39`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p22-23-24-25`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p9-10 p8-9 p7-8`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polyextrude19` (`polyextrude::2.0`): literal component list in `group` = `p31-32 p30-31 p29-30 p0-1-2-3`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit5` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit5` (`edit`): literal component list in `group` = `44-47`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polyextrude20` (`polyextrude::2.0`): literal component list in `group` = `p48-3-4-5-6-7-25-26-27-28-29-47`
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit6` (`edit`): hand-edit node type
- **H1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit6` (`edit`): literal component list in `group` = `29e2 30e2 31e2 32e2 33e2 34e2 35e2 36e2 37e2 38e2 39e2`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge3` (`polybridge`): literal component list in `srcgroup` = `p22-33`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge3` (`polybridge`): literal component list in `dstgroup` = `p21-10`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p0-11`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p107-96`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge3` (`polybridge`): literal component list in `srcgroup` = `p64-75`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge3` (`polybridge`): literal component list in `dstgroup` = `p166-155`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge4` (`polybridge`): literal component list in `srcgroup` = `p123-134`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge4` (`polybridge`): literal component list in `dstgroup` = `p225-214`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `p32-59 p239-182`
- **H3** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p57-56-55-54-58 p121-120-119-118-122 p180-179-178-177-181`
- **H2** `/CreateCorbels/CurveLocked/curve3` (`curve`): saved data files: curve3.data

## REVIEW (104)

- **R7** `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast19` (`blast`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform17` (`xform`): hand-typed transform: tx=2.1519780158996582
- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform18` (`xform`): hand-typed transform: tz=-20
- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform19` (`xform`): hand-typed transform: tz=-60
- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform21` (`xform`): hand-typed transform: tx=2.2000000476837158
- **R7** `/CreateWallBase/blast10` (`blast`): small literal index selection `group` = `14` (holds only while upstream topology is fixed)
- **R7** `/CreateWallBase/blast12` (`blast`): small literal index selection `group` = `14` (holds only while upstream topology is fixed)
- **R7** `/CreateWallBase/blast25` (`blast`): small literal index selection `group` = `16` (holds only while upstream topology is fixed)
- **R1** `/CreateWallBase/transform7` (`xform`): hand-typed transform: tx=60
- **R1** `/CreateUpperDetail/transform8` (`xform`): hand-typed transform: tx=30, ty=28.996791839599609
- **R1** `/CreateUpperDetail/copy1` (`copyxform`): hand-typed transform: tx=20
- **R1** `/CreateUpperDetail/CreateUpperDetail/copy5` (`copyxform`): hand-typed transform: tx=2.5
- **R7** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast13` (`blast`): small literal index selection `group` = `40` (holds only while upstream topology is fixed)
- **R7** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast16` (`blast`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/transform11` (`xform`): hand-typed transform: tz=2.5
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/copy4` (`copyxform`): hand-typed transform: tz=-5
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/copy1` (`copyxform`): hand-typed transform: tz=2.5
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/transform10` (`xform`): hand-typed transform: tx=2.75, tz=15, py=19, pz=15
- **R1** `/CreateUpperDetail/CreateUpperDetail/transform20` (`xform`): hand-typed transform: tx=-10
- **R1** `/CreateCorbels/transform23` (`xform`): hand-typed transform: tz=0.39999997615814209
- **R1** `/CreateCorbels/transform24` (`xform`): hand-typed transform: ty=0.40000000000000002, tz=0.39999997615814209
- **R1** `/CreateCorbels/transform25` (`xform`): hand-typed transform: ty=0.39999961853027344, tz=-1
- **R1** `/CreateCorbels/transform26` (`xform`): hand-typed transform: ty=-0.39999961853027344, tz=-1
- **R1** `/CreateCorbels/copy6` (`copyxform`): hand-typed transform: tx=20
- **R1** `/CreateCorbels/copy7` (`copyxform`): hand-typed transform: tx=20
- **R2** `/CreateCorbels/CurveLocked/curve3` (`curve`): hand-drawn Curve SOP coords `20,30.6,1 40,30.6,1 `
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `group` references `../../../uvtransform12/group`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `grouptype` references `../../../uvtransform12/grouptype`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `uvattrib` references `../../../uvtransform12/uvattrib`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `xOrd` references `../../../uvtransform12/xOrd`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `rOrd` references `../../../uvtransform12/rOrd`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tx`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `t` references `../../../uvtransform12/ty`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tz`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rx`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `r` references `../../../uvtransform12/ry`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rz`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sx`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sy`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sz`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear1`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear2`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear3`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `rad` references `../../../uvtransform12/rad`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `type` references `../../../uvtransform12/type`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/begintandeg`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/endtandeg`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `kernel` references `../../../uvtransform12/kernel`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `metric` references `../../../uvtransform12/metric`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `global` references `../../../uvtransform12/global`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `uvglobal` references `../../../uvtransform12/uvglobal`, which climbs above the asset root
- **R9** `/CreateUpperDetail/uvtransform20` (`uvtransform::2.0`): `visualizefalloff` references `../../../uvtransform12/visualizefalloff`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `group` references `../../../uvtransform12/group`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `grouptype` references `../../../uvtransform12/grouptype`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `uvattrib` references `../../../uvtransform12/uvattrib`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `xOrd` references `../../../uvtransform12/xOrd`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `rOrd` references `../../../uvtransform12/rOrd`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `t` references `../../../uvtransform12/ty`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `r` references `../../../uvtransform12/ry`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sy`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear1`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear2`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear3`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `rad` references `../../../uvtransform12/rad`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `type` references `../../../uvtransform12/type`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/begintandeg`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/endtandeg`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `kernel` references `../../../uvtransform12/kernel`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `metric` references `../../../uvtransform12/metric`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `global` references `../../../uvtransform12/global`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `uvglobal` references `../../../uvtransform12/uvglobal`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform23` (`uvtransform::2.0`): `visualizefalloff` references `../../../uvtransform12/visualizefalloff`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `group` references `../../../uvtransform12/group`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `grouptype` references `../../../uvtransform12/grouptype`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `uvattrib` references `../../../uvtransform12/uvattrib`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `xOrd` references `../../../uvtransform12/xOrd`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `rOrd` references `../../../uvtransform12/rOrd`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `t` references `../../../uvtransform12/ty`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `t` references `../../../uvtransform12/tz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `r` references `../../../uvtransform12/ry`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `r` references `../../../uvtransform12/rz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sx`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sy`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `s` references `../../../uvtransform12/sz`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear1`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear2`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `shear` references `../../../uvtransform12/shear3`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `rad` references `../../../uvtransform12/rad`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `type` references `../../../uvtransform12/type`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/begintandeg`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `tandeg` references `../../../uvtransform12/endtandeg`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `kernel` references `../../../uvtransform12/kernel`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `metric` references `../../../uvtransform12/metric`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `global` references `../../../uvtransform12/global`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `uvglobal` references `../../../uvtransform12/uvglobal`, which climbs above the asset root
- **R9** `/CreateCorbels/uvtransform24` (`uvtransform::2.0`): `visualizefalloff` references `../../../uvtransform12/visualizefalloff`, which climbs above the asset root

## INFO (5)

- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform20` (`xform`): orientation / collapse constant: sx=-0 (collapse/flatten)
- **R1** `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform27` (`xform`): orientation / collapse constant: ry=90
- **R1** `/CreateWallBase/transform26` (`xform`): orientation / collapse constant: ry=180
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/transform2` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/transform2` (`xform`): orientation / collapse constant: ry=-90
