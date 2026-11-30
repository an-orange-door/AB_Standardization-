# ModulesSkyscrapers — no-hand-edits check

Source: `C:/abtmp/mx/ModulesSkyscrapers_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 30 |
| FAIL | H3 | 16 |
| REVIEW | R1 | 3 |
| REVIEW | R7 | 1 |

## FAIL (46)

- **H1** `/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit1` (`edit`): literal component list in `group` = `p15-16 p17-15 p18-17 p19-18`
- **H1** `/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit4` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** `/edit2` (`edit`): hand-edit node type
- **H1** `/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit2` (`edit`): literal component list in `group` = `p8-38 p13-8 p38-33-18-23-28-3`
- **H1** `/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H1** `/edit3` (`edit`): hand-edit node type
- **H1** `/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit3` (`edit`): literal component list in `group` = `p11-6-35-30-15-20-25-1`
- **H1** `/polysplit7` (`polysplit::2.0`): hand-edit node type
- **H1** `/edit4` (`edit`): hand-edit node type
- **H1** `/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit4` (`edit`): literal component list in `group` = `0-1 14-15 28-29`
- **H3** `/blast1` (`blast`): literal component list in `group` = `0-1 14-15 28-29`
- **H1** `/edit5` (`edit`): hand-edit node type
- **H1** `/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit5` (`edit`): literal component list in `group` = `p19-39-18-17-15-46-16`
- **H1** `/edit6` (`edit`): hand-edit node type
- **H1** `/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit6` (`edit`): literal component list in `group` = `p24-40-23-22-20-47-21`
- **H1** `/polysplit8` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit9` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit10` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit11` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit12` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit13` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit14` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit15` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit16` (`polysplit::2.0`): hand-edit node type
- **H1** `/polysplit17` (`polysplit::2.0`): hand-edit node type
- **H3** `/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p130-131-132-133-134-135-136-137-138-139-140 p141-130 p142-141 p107-106-117-130-105-104-103-102-101-99-100 p116-115-128-141-114-113-112-111-110-108-109 p98-97-120-133-96-95-94-93-92-90-91 p89-88-121-1`
- **H3** `/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `24-48 50 52`
- **H3** `/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `2-7 9-10`
- **H3** `/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `7 9 120 124`
- **H3** `/blast6` (`blast`): literal component list in `group` = `51 61 67 77 87 97 120 125 127-128 131 134-135 139`
- **H1** `/polysplit19` (`polysplit::2.0`): hand-edit node type
- **H3** `/dissolve3` (`dissolve::2.0`): literal component list in `group` = `p134-133-29-67-70-24-130-129-9-97-98-14-19-117-118-2`
- **H3** `/blast8` (`blast`): literal component list in `group` = `66-69 134-135`
- **H3** `/blast9` (`blast`): literal component list in `group` = `66-69 134-135`
- **H3** _[dead branch]_ `/dissolve4` (`dissolve::2.0`): literal component list in `group` = `p673-679 p659-653 p259-253 p459-453 p479-473 p43-44 p47-40 p23-16 p19-20 p91-92 p95-88 p67-68 p71-64 p139-140 p143-136 p115-116 p119-112 p187-188 p191-184 p163-164 p167-160 p235-236 p239-232 p211-212 `

## REVIEW (4)

- **R1** `/transform1` (`xform`): hand-typed transform: ty=0.49999997019767761
- **R7** `/blast3` (`blast`): small literal index selection `group` = `142 150` (holds only while upstream topology is fixed)
- **R1** `/copy1` (`copyxform`): hand-typed transform: ty=1
- **R1** `/copy2` (`copyxform`): hand-typed transform: tx=1
