# SubdivideLots — no-hand-edits check

Source: `C:/abtmp/mx/SubdivideLots_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 3 |
| REVIEW | R7 | 1 |

## FAIL (3)

- **H5** `/BRUTE_FORCE_REMOVE_SHARED_EDGES/sop_delete_small_parts2` (`labs::delete_small_parts`): non-AB namespaced type (labs)
- **H5** _[dead branch]_ `/sop_color_gradient1` (`labs::color_gradient`): non-AB namespaced type (labs)
- **H5** _[dead branch]_ `/sop_color_adjustment1` (`labs::color_adjustment`): non-AB namespaced type (labs)

## REVIEW (1)

- **R7** `/BRUTE_FORCE_REMOVE_SHARED_EDGES/cap_it` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
