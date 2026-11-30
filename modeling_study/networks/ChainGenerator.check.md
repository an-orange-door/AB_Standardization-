# ChainGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ChainGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| INFO | I1 | 1 |
| REVIEW | R1 | 2 |

## FAIL (1)

- **H1** `/link_01/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (2)

- **R1** `/transform4` (`xform`): hand-typed transform: scale=1.5800000000000001
- **R1** `/link_01/transform2` (`xform`): hand-typed transform: tx=1.1000000000000001

## INFO (1)

- **I1** `/chain_piece_in` (`object_merge`): object merge from `../link_01/LINK_OUT`
