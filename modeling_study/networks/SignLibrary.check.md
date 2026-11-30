# SignLibrary — no-hand-edits check

Source: `C:/abtmp/mx/SignLibrary_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 6 interface parm(s) no node references: InfoName, InfoShape, InfoTexture, InfoSizeSource, InfoWarning, InfoAspect
