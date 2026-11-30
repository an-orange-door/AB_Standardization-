# CreateRGBNoise — no-hand-edits check

Source: `C:/abtmp/mx/CreateRGBNoise_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R11 | 1 |

## REVIEW (1)

- **R11** `/` (`AB::CreateRGBNoise::1.0`): no Output node and the display flag is on `attribblur1`, which feeds other nodes - the network returns it and bypasses what follows
