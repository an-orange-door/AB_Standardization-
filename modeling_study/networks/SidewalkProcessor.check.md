# SidewalkProcessor — no-hand-edits check

Source: `C:/abtmp/mx/SidewalkProcessor_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| REVIEW | R1 | 4 |
| REVIEW | R14 | 3 |

## REVIEW (7)

- **R14** _[dead branch]_ `/TB_FireHydrants_02` (`rop_alembic`): $JOB path in `filename`: `$JOB/abc/PCB/$OS.pbc`
- **R1** _[dead branch]_ `/transform54` (`xform`): hand-typed transform: scale=100
- **R14** _[dead branch]_ `/TB_PBC_StreetLights` (`rop_alembic`): $JOB path in `filename`: `$JOB/abc/PCB/$OS.pbc`
- **R1** _[dead branch]_ `/transform2` (`xform`): hand-typed transform: scale=100
- **R1** _[dead branch]_ `/transform4` (`xform`): hand-typed transform: sy=10
- **R14** _[dead branch]_ `/TB_PBC_StreetWeeds` (`rop_alembic`): $JOB path in `filename`: `$JOB/abc/PCB/$OS.pbc`
- **R1** _[dead branch]_ `/transform6` (`xform`): hand-typed transform: scale=100

## INFO (3)

- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `chsop("../objpath1")`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../../SidewalksOut`
- **I1** _[dead branch]_ `/HeroAreasIn3` (`object_merge`): object merge from `../../HeroAreas`
