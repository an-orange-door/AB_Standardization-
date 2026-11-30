# MaterialLibrary — no-hand-edits check

Source: `C:/abtmp/mx/MaterialLibrary_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H6 | 1 |
| INFO | I2 | 1 |

## FAIL (1)

- **H6** `(interface)` (`DialogScript`): absolute path default `U:/Textures/PolyHaven_Derived`

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: label1, label2, label3, label4
