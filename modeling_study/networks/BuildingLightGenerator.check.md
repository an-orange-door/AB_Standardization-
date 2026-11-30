# BuildingLightGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BuildingLightGenerator_2.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 6 |
| INFO | R1 | 1 |
| REVIEW | R1 | 20 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 7 |

## FAIL (6)

- **H3** `/Industrial/LightIndustrialMounted_001/polybevel5` (`polybevel::3.0`): literal component list in `group` = `p16-3 p32-35 p0-31 p63-62`
- **H3** `/Industrial/LightIndustrialMounted_001/Seam1` (`groupcreate`): literal component list in `basegroup` = `p88-87-86-85-84-83-82-81-80-159-158-157-156-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-119-118-117-`
- **H3** `/Industrial/LightIndustrialMounted_001/Seam2` (`groupcreate`): literal component list in `basegroup` = `p119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122`
- **H3** `/Industrial/LightIndustrialMounted_001/Seam3` (`groupcreate`): literal component list in `basegroup` = `p620-619-618-617-616-615-614-613-612-611-610-609-608-607-606-605-604-603-602-601-600-599-598-597-596-595-594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-623`
- **H3** `/Industrial/LightIndustrialMounted_001/Seam4` (`groupcreate`): literal component list in `basegroup` = `p65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69-68-67-66-65 p33-32-31-30-29-28-27-26-25-24-47-46-45-44-43-42-41-40-39-38-37-36-35-34-33 p12-62-35 p50-0 p50-47`
- **H3** `/Industrial/LightIndustrialMounted_001/Seam5` (`groupcreate`): literal component list in `basegroup` = `p52-51-50-49-48-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52 p18-92-53 p101-100-99-98-97-96-119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101 p141-140-139-138-`

## REVIEW (29)

- **R7** `/Modern/Style_01/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Modern/Style_01/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/ArtDeco/ArtDecoLight_01/transform1` (`xform`): hand-typed transform: ty=0.025
- **R7** `/ArtDeco/ArtDecoLight_01/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/ArtDeco/ArtDecoLight_01/transform2` (`xform`): hand-typed transform: scale=0.98
- **R2** `/Industrial/WallHanging_01/add3` (`add`): family `pt` part-expression, part-literal: pt6[1]=-0.1
- **R7** `/Industrial/WallHanging_01/transform1` (`xform`): small literal index selection `group` = `3 4` (holds only while upstream topology is fixed)
- **R7** `/Industrial/WallHanging_01/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Industrial/WallHanging_01/delete3` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/Industrial/WallHanging_01/transform3` (`xform`): hand-typed transform: scale=7.2
- **R1** `/Industrial/WallHanging_01/transform4` (`xform`): hand-typed transform: tz=-0.011820286512374878
- **R1** `/Industrial/WallHanging_01/transform5` (`xform`): hand-typed transform: tz=-0.011820286512374878
- **R1** `/Industrial/WallHanging_01/transform6` (`xform`): hand-typed transform: scale=3
- **R1** `/Industrial/WallHanging_01/transform7` (`xform`): hand-typed transform: ty=-0.04, scale=1.2
- **R1** `/Industrial/WallHanging_01/transform8` (`xform`): hand-typed transform: scale=3.63
- **R1** `/Industrial/WallHanging_01/transform9` (`xform`): hand-typed transform: ty=-0.12281962990760803, scale=1.1
- **R1** `/Industrial/WallHanging_01/transform10` (`xform`): hand-typed transform: ty=-0.01, scale=1.1
- **R1** `/Industrial/WallHanging_01/transform11` (`xform`): hand-typed transform: ty=-0.01, sy=0
- **R1** `/Industrial/WallHanging_01/transform12` (`xform`): hand-typed transform: scale=1.55
- **R1** `/Industrial/WallHanging_01/transform13` (`xform`): hand-typed transform: ty=-0.042734477669000626
- **R1** `/Industrial/WallHanging_01/transform14` (`xform`): hand-typed transform: ty=-0.02, scale=2.11
- **R1** `/Industrial/WallHanging_01/transform15` (`xform`): hand-typed transform: scale=0
- **R1** `/Industrial/WallHanging_01/transform16` (`xform`): hand-typed transform: ty=-0.06623192876577377, scale=0.74
- **R1** `/Industrial/WallHanging_01/transform18` (`xform`): hand-typed transform: ty=0.01, scale=0.9
- **R3** `/Industrial/LightIndustrialMounted_001/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** `/Industrial/LightIndustrialMounted_001/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/Industrial/LightIndustrialMounted_001/transform5` (`xform`): hand-typed transform: ty=0.04999995231628418, tz=-0.9166361689567566
- **R1** `/Industrial/LightIndustrialMounted_001/XFormBody` (`xform`): hand-typed transform: py=3.352800130844116, pz=-1.2192000150680542
- **R1** `/Industrial/LightIndustrialMounted_001/transform8` (`xform`): hand-typed transform: tz=1.2192000150680542, pz=-1.2192000150680542

## INFO (1)

- **R1** `/ArtDeco/ArtDecoLight_01/copy1` (`copyxform`): orientation constant: rz=90
