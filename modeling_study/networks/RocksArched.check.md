# RocksArched — no-hand-edits check

Source: `C:/abtmp/mx/RocksArched_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 16 |
| REVIEW | R1 | 2 |
| REVIEW | R14 | 6 |
| REVIEW | R4 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (10)

- **R1** `/transform2` (`xform`): hand-typed transform: ty=0.4577680975198746
- **R14** _[dead branch]_ `/_HR` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R14** _[dead branch]_ `/_LOD0` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R1** `/transform4` (`xform`): hand-typed transform: scale=10
- **R14** _[dead branch]_ `/_LOD1` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R14** _[dead branch]_ `/_LOD2` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R14** _[dead branch]_ `/_LOD3` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R14** _[dead branch]_ `/_LOD4` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/`chs("../MasterOutputName")`/`chs("../MasterOutputName")`$OS.fbx`
- **R6** _[dead branch]_ `/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R4** `/subnet1/material1` (`material`): absolute node path in `shop_materialpath1`: `/mat/DS_RockArch_01`

## INFO (16)

- **I1** `/object_merge1` (`object_merge`): object merge from `../HR_OUT`
- **I1** _[dead branch]_ `/object_merge7` (`object_merge`): object merge from `../HR_OUT`
- **I1** _[dead branch]_ `/in_lod0` (`object_merge`): object merge from `../LOD0`
- **I1** _[dead branch]_ `/in_lod2` (`object_merge`): object merge from `../LOD2`
- **I1** _[dead branch]_ `/in_lod3` (`object_merge`): object merge from `../LOD3`
- **I1** _[dead branch]_ `/in_lod4` (`object_merge`): object merge from `../LOD4`
- **I1** _[dead branch]_ `/in_lod1` (`object_merge`): object merge from `../LOD1`
- **I1** _[dead branch]_ `/file1` (`file`): File SOP reads ``chs("../MasterOutputName")``
- **I1** `/object_merge8` (`object_merge`): object merge from `../HR_OUT`
- **I1** `/object_merge9` (`object_merge`): object merge from `../LOD0`
- **I1** `/object_merge10` (`object_merge`): object merge from `../ARCH_CURVE_OUT`
- **I1** `/subnet1/object_merge2` (`object_merge`): object merge from `../../LOD0`
- **I1** `/subnet1/object_merge3` (`object_merge`): object merge from `../../LOD1`
- **I1** `/subnet1/object_merge4` (`object_merge`): object merge from `../../LOD2`
- **I1** `/subnet1/object_merge5` (`object_merge`): object merge from `../../LOD3`
- **I1** `/subnet1/object_merge6` (`object_merge`): object merge from `../../LOD4`
