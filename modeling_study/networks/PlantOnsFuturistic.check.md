# PlantOnsFuturistic — no-hand-edits check

Source: `C:/abtmp/mx/PlantOnsFuturistic_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H2 | 47 |
| FAIL | H5 | 3 |
| FAIL | H6 | 24 |
| INFO | I1 | 24 |
| REVIEW | R12 | 1 |
| REVIEW | R6 | 24 |

## FAIL (74)

- **H2** `/Vertical/FUT_VerticalPlantsOns_0001/FUT_VerticalPlantsOns_0001` (`file`): saved data files: FUT_VerticalPlantsOns_0001.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0001/FUT_VerticalPlantsOns_0001` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0001/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0002/FUT_VerticalPlantsOns_0002` (`file`): saved data files: FUT_VerticalPlantsOns_0002.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0002/FUT_VerticalPlantsOns_0002` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0002/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0003/FUT_VerticalPlantsOns_0003` (`file`): saved data files: FUT_VerticalPlantsOns_0003.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0003/FUT_VerticalPlantsOns_0003` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0003/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0004/FUT_VerticalPlantsOns_0004` (`file`): saved data files: FUT_VerticalPlantsOns_0004.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0004/FUT_VerticalPlantsOns_0004` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0004/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0005/FUT_VerticalPlantsOns_0005` (`file`): saved data files: FUT_VerticalPlantsOns_0005.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0005/FUT_VerticalPlantsOns_0005` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0005/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0006/FUT_VerticalPlantsOns_0006` (`file`): saved data files: FUT_VerticalPlantsOns_0006.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0006/FUT_VerticalPlantsOns_0006` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0006/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0007/FUT_VerticalPlantsOns_0007` (`file`): saved data files: FUT_VerticalPlantsOns_0007.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0007/FUT_VerticalPlantsOns_0007` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0007/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0008/FUT_VerticalPlantsOns_0008` (`file`): saved data files: FUT_VerticalPlantsOns_0008.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0008/FUT_VerticalPlantsOns_0008` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/FUT_VerticalPlantsOns_0008.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0008/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0009/FUT_VerticalPlantsOns_0009` (`file`): saved data files: FUT_VerticalPlantsOns_0009.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0009/FUT_VerticalPlantsOns_0009` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0009/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0010/FUT_VerticalPlantsOns_0010` (`file`): saved data files: FUT_VerticalPlantsOns_0010.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0010/FUT_VerticalPlantsOns_0010` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0010/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0011/FUT_VerticalPlantsOns_0011` (`file`): saved data files: FUT_VerticalPlantsOns_0011.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0011/FUT_VerticalPlantsOns_0011` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0011/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0012/FUT_VerticalPlantsOns_0012` (`file`): saved data files: FUT_VerticalPlantsOns_0012.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0012/FUT_VerticalPlantsOns_0012` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0012/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0013/FUT_VerticalPlantsOns_0013` (`file`): saved data files: FUT_VerticalPlantsOns_0013.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0013/FUT_VerticalPlantsOns_0013` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0013/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0014/FUT_VerticalPlantsOns_0014` (`file`): saved data files: FUT_VerticalPlantsOns_0014.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0014/FUT_VerticalPlantsOns_0014` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0014/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0015/FUT_VerticalPlantsOns_0015` (`file`): saved data files: FUT_VerticalPlantsOns_0015.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0015/FUT_VerticalPlantsOns_0015` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0015/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0016/FUT_VerticalPlantsOns_0016` (`file`): saved data files: FUT_VerticalPlantsOns_0016.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0016/FUT_VerticalPlantsOns_0016` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0016/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0017/FUT_VerticalPlantsOns_0017` (`file`): saved data files: FUT_VerticalPlantsOns_0017.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0017/FUT_VerticalPlantsOns_0017` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0017/stash1` (`stash`): stash SOP (stored geometry)
- **H2** `/Vertical/FUT_VerticalPlantsOns_0018/FUT_VerticalPlantsOns_0018` (`file`): saved data files: FUT_VerticalPlantsOns_0018.data
- **H6** `/Vertical/FUT_VerticalPlantsOns_0018/FUT_VerticalPlantsOns_0018` (`file`): absolute file path in `file`: `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **H2** `/Vertical/FUT_VerticalPlantsOns_0018/stash1` (`stash`): stash SOP (stored geometry)
- **H5** `/Vertical/align_and_distribute1` (`labs::align_and_distribute`): non-AB namespaced type (labs)
- **H2** `/Architectural/ArchitecturalParts_001/file1` (`file`): saved data files: file1.data
- **H6** `/Architectural/ArchitecturalParts_001/file1` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/PlantOnsFuturistic_Parts_001.bgeo.sc`
- **H2** `/Architectural/ArchitecturalParts_001/stash1` (`stash`): stash SOP (stored geometry)
- **H5** `/Architectural/ArchitecturalParts_001/align_and_distribute1` (`labs::align_and_distribute`): non-AB namespaced type (labs)
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_001/file1` (`file`): saved data files: file1.data
- **H6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_001/file1` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_001.bgeo.sc`
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_001/stash1` (`stash`): stash SOP (stored geometry)
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_002/file2` (`file`): saved data files: file2.data
- **H6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_002/file2` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_002.bgeo.sc`
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_002/stash2` (`stash`): stash SOP (stored geometry)
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_003/file3` (`file`): saved data files: file3.data
- **H6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_003/file3` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_003.bgeo.sc`
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_003/stash3` (`stash`): stash SOP (stored geometry)
- **H6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_004/file4` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_004.bgeo.sc`
- **H2** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_004/stash4` (`stash`): stash SOP (stored geometry)
- **H5** _[dead branch]_ `/Architectural/ArchitecturalSkins/align_and_distribute1` (`labs::align_and_distribute`): non-AB namespaced type (labs)
- **H2** _[dead branch]_ `/Architectural/ArchitecturalRoofs/file1` (`file`): saved data files: file1.data
- **H6** _[dead branch]_ `/Architectural/ArchitecturalRoofs/file1` (`file`): absolute file path in `file`: `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Roofs/FT_Roof_001.bgeo.sc`
- **H2** _[dead branch]_ `/Architectural/ArchitecturalRoofs/stash1` (`stash`): stash SOP (stored geometry)

## REVIEW (25)

- **R6** `/Vertical/FUT_VerticalPlantsOns_0001/FUT_VerticalPlantsOns_0001` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0002/FUT_VerticalPlantsOns_0002` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0003/FUT_VerticalPlantsOns_0003` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0004/FUT_VerticalPlantsOns_0004` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0005/FUT_VerticalPlantsOns_0005` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0006/FUT_VerticalPlantsOns_0006` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0007/FUT_VerticalPlantsOns_0007` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0008/FUT_VerticalPlantsOns_0008` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0009/FUT_VerticalPlantsOns_0009` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0010/FUT_VerticalPlantsOns_0010` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0011/FUT_VerticalPlantsOns_0011` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0012/FUT_VerticalPlantsOns_0012` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0013/FUT_VerticalPlantsOns_0013` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0014/FUT_VerticalPlantsOns_0014` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0015/FUT_VerticalPlantsOns_0015` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0016/FUT_VerticalPlantsOns_0016` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0017/FUT_VerticalPlantsOns_0017` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Vertical/FUT_VerticalPlantsOns_0018/FUT_VerticalPlantsOns_0018` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** `/Architectural/ArchitecturalParts_001/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_001/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_002/file2` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_003/file3` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_004/file4` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R6** _[dead branch]_ `/Architectural/ArchitecturalRoofs/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R12** `/switch1` (`switch`): menu `PlantOnType` has 4 entries but this Switch has 2 inputs

## INFO (24)

- **I1** `/Vertical/FUT_VerticalPlantsOns_0001/FUT_VerticalPlantsOns_0001` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0002/FUT_VerticalPlantsOns_0002` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0003/FUT_VerticalPlantsOns_0003` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0004/FUT_VerticalPlantsOns_0004` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0005/FUT_VerticalPlantsOns_0005` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0006/FUT_VerticalPlantsOns_0006` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0007/FUT_VerticalPlantsOns_0007` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0008/FUT_VerticalPlantsOns_0008` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/FUT_VerticalPlantsOns_0008.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0009/FUT_VerticalPlantsOns_0009` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0010/FUT_VerticalPlantsOns_0010` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0011/FUT_VerticalPlantsOns_0011` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0012/FUT_VerticalPlantsOns_0012` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0013/FUT_VerticalPlantsOns_0013` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0014/FUT_VerticalPlantsOns_0014` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0015/FUT_VerticalPlantsOns_0015` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0016/FUT_VerticalPlantsOns_0016` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0017/FUT_VerticalPlantsOns_0017` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Vertical/FUT_VerticalPlantsOns_0018/FUT_VerticalPlantsOns_0018` (`file`): File SOP reads `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/$OS.bgeo.sc`
- **I1** `/Architectural/ArchitecturalParts_001/file1` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/PlantOnsFuturistic_Parts_001.bgeo.sc`
- **I1** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_001/file1` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_001.bgeo.sc`
- **I1** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_002/file2` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_002.bgeo.sc`
- **I1** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_003/file3` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_003.bgeo.sc`
- **I1** _[dead branch]_ `/Architectural/ArchitecturalSkins/ArchitecuralSkin_004/file4` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Skins/FT_ArchitecturalSkin_004.bgeo.sc`
- **I1** _[dead branch]_ `/Architectural/ArchitecturalRoofs/file1` (`file`): File SOP reads `Z:/BGEO/Urban/Architecture/PlantOns/PlantOnsFuturistic/Roofs/FT_Roof_001.bgeo.sc`
