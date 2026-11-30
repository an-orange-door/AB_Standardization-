# PlanterGenerator — no-hand-edits check

Source: `C:/abtmp/mx/PlanterGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| FAIL | H3 | 4 |
| INFO | I2 | 1 |
| REVIEW | R1 | 2 |
| REVIEW | R7 | 4 |

## FAIL (8)

- **H1** `/UP_ConcretePlanter_001/edit1` (`edit`): hand-edit node type
- **H1** `/UP_ConcretePlanter_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/UP_ConcretePlanter_001/Seam1` (`groupcreate`): literal component list in `basegroup` = `p303-302-301-300-299-298-297-296-295-294-293-292-291-290-289-288-287-286-285-284-283-282-281-280-279-278-277-276-275-273-274-363-362-361-360-359-358-357-356-355-354-353-352-351-350-349-348-347-346-345`
- **H3** `/UP_ConcretePlanter_001/EdgeBev1` (`groupcreate`): literal component list in `basegroup` = `p151-152-181-180-179-178-177-176-175-174-173-172-171-170-169-168-120-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-91-92-119-149-148-147-146-145-144-`
- **H3** `/UP_ConcretePlanter_001/Seam2` (`groupcreate`): literal component list in `basegroup` = `p106-107-108-109-110-111-112-113-114-115-116-117-118-119-120-121-122-123-124-125-126-127-128-129-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146-147-148-149-150-151-152-153-154-155`
- **H3** `/UP_ConcretePlanter_001/EdgeBev2` (`groupcreate`): literal component list in `basegroup` = `p4-3-2-1-0-90-89-88-87-86-85-84-83-82-81-80-79-78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-41-40-39-38-37-36-35-34-33-32-31-30-29-28-`
- **H1** `/UP_ConcretePlanter_001/edit2` (`edit`): hand-edit node type
- **H1** `/UP_ConcretePlanter_001/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (6)

- **R1** `/UP_ConcretePlanter_001/transform1` (`xform`): hand-typed transform: tx=2, tz=1, scale=1.3999999999999999
- **R1** `/UP_ConcretePlanter_001/transform2` (`xform`): hand-typed transform: tz=2, scale=1.3999999999999999
- **R7** `/UP_ConcretePlanter_001/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/UP_ConcretePlanter_001/polyextrude2` (`polyextrude::2.0`): small literal index selection `group` = `91` (holds only while upstream topology is fixed)
- **R7** `/UP_ConcretePlanter_001/edit1` (`edit`): small literal index selection `group` = `0 5` (holds only while upstream topology is fixed)
- **R7** `/UP_ConcretePlanter_001/edit2` (`edit`): small literal index selection `group` = `115` (holds only while upstream topology is fixed)

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: uv_layout_on, lightmaps_on, tool_mode_on
