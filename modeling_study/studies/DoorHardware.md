# Study: AB::DoorHardware::2.0

Source `Sops/Parts/AB.DoorHardware.2.0.hda`, 1002 nodes, nests `AB::HardwareMaker::2.0` x2 (both in dead
branches). Nested by DoorGenerator (`/Residential/DoorHardware2`, `/Commercial/DoorSingleLight/
DoorHardware2`). Description `networks/DoorHardware.md`; check `.check.md`: FAIL 574 but **only 47 live**
(all in `Parts/DoorHandles`), REVIEW 198, INFO 31.

## 1. What it makes
Door handles: **Residential** (`Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001` knob,
`_002` lever, `_003` fancy knob, `_004` antique lever → `RS_DoorHandleOut_00n` nulls) and **Pull Bars**
(`PullBars/PullBar_001`, `_002` → `PB_OUT_01/02`). Assembly subnets `Handles/AssembleResidential`
(object-merges the four `RS_DoorHandleOut_*`, `switch_HandleType` by `RS_HandleStyle`) and
`Handles/AssemblePullBars` (`HW_PullBarStyle`) → `Handles/switch_HandleType` (`HW_DoorHandleStyle`).
Root `switch2` is **hard-set to 0** (`Handles`), so the whole `Hardware` subnet (door plates, knockers,
locks, hinges - with `Parts/DoorPlates`, `DoorLocks`, `DoorKnockers`) never cooks: 527 of the 574 FAILs
are dead (that branch, plus 6 in unused DoorHandles nodes). Real sizes: knob stem 0.04 m, lever 0.15 m, pull bar 0.4 m long, 0.015 m tube radius - metre
scale, not normalised.

## 2. Interface
Prefix-namespaced parms (F): `HW_*` selectors, `RS_01_*` (knob), `ResHandle02*` (lever), `ResHandle03Scale`,
`ResHandle04Scale`, `PB_01_*` (pull bars), with `hidewhen` per style. Problems:
- **Dead:** `RS_HandlePos` (Left/Right) - never referenced, although DoorGenerator sets it to `"1"`.
- `HW_PullBarStyle` menu tokens `0`,`1`,`3` labelled `01`,`02`,`02` (duplicate label, skipped token) over
  a two-input switch; DoorGenerator sets `"3"`.
- `divisions` has `disablewhen { filletshape == none }` - no `filletshape` parm (copied).
- `color2` labelled "RS_03"; `ResHandle4color` vs `ResHandle02Color` naming drift.

## 3. Order of construction
`RS_DoorHandle_001` (knob): `add1` profile with every point parm-driven (`pt0 x =
RS_01_StemWidth*0.5`, `pt1 = ch("pt0x")`...; A4) → corner bevels on points `3` and `2`
(`RS_01_FrontBevelSize/Shape`, `RS_01_BackBevelSize/Shape`; D2 bevel on the profile) → `revolve1`
(44 div) → fill/fuse → backplate by inset `RS_01_BackplateBevel` + extrude → groups `DoorKnob`,
`BackPlate` → `switch_AddBackplate` → normals, unwrap, layout → colours → `name1` (name from groups) →
cleanup. **A clean, fully procedural turned part** - candidate new A-pattern "A4 profile → revolve" (the
lathe counterpart of A3). `RS_DoorHandle_002` (lever): sub-subnets `CreateBackplate`, `CreateHandleStem`,
`CreateHandle` driven by `ResHandle02*` (length, stem radius, thickness, front scale, roundness, cusp).
`RS_DoorHandle_003/004`: hand-modelled (edits + 10+ polysplits in `_004/subnet1/subnet4`, `curve1`
data in `_003`) scaled by `ResHandle03Scale`/`ResHandle04Scale` (`XForm_FinalAdj`). `PullBar_001`: `add1`
path → bevel (`switch_AddBevels`) → `switch_Orientation` → `sweep1` with `circle1` (`PB_01_MainTubeRad`)
= A1; backplate from `bound1` of the bar → extrude `PB_01_PlateDepth`, scale adjust X/Y → D1 `EdgeBev1`.

## 4. Hard-surface technique
A4 profile + revolve (knob), A1 sweep (pull bar), measured backplate from the bar's bound (B1), D2
profile-corner bevels, D1 angle-group bevels, per-part UV unwrap/layout.

## 5. How it stays procedural
Live: 47 FAILs, all in the two hand-modelled residential variants.
- **H1/H3 in `RS_DoorHandle_004` (18 + 22) and `_003` (4 + 1, H2 1)** - real: polysplit/edit chains and
  literal edge lists; acceptable only as frozen variants (they expose only a uniform scale).
- **H3 `PullBar_002` (1)** - real, single literal list.
- **R7** point picks `3`/`2` on `RS_DoorHandle_001/add1`-derived profile - acceptable: the Add SOP fixes
  point order (this is how A4 profiles are bevelled).
- **R1 `RS_DoorHandle_002` (11)** - mostly ratios inside the lever build; dragged values present.
- Not flagged: `RS_DoorHandle_002/CreateHandle/transform17.sx = ch("../transform16/sx")0000000000000001`
  (fused-literal expression; 17 such in the library); `RS_DoorHandle_001/color1.group = DorrKnob` - typo
  for the group `DoorKnob`, so the knob colour never applies (the knob still gets its name from the
  `DoorKnob` group).
- Dead: everything under `Hardware` (`switch2 input 0`), including two copies of HardwareMaker's
  `HingeFancy_001` (`Hardware/Hinges/Hinge_010` and `HINGE_010`, same nested `subnet3/subnet1/subnet2...`
  layout) and two HardwareMaker instances (`HardwareStyle "1"`, `FinalScale 0.067`, `RivetSwitch 1`).

## 6. Output contract
`s@name`: knob - from groups `DoorKnob` and `BackPlate` (raw `donamefromgroup "on"`, explicit map
`BackPlate → Backplate`); lever `"DoorHandle_02"`; `_003` `"DoorHandle_03"`; `_004` `"DoorHandle_04"`; pull
bars `"PullBar"` and `"Backplate"`. Inconsistencies: `BackPlate` vs `Backplate`; numbered names for whole
handles. `Cd`, `uv`, `N`. Origin: DoorGenerator follows each instance with `transform1 t z = -$ZMIN`, so
the handle's back is not guaranteed at z=0 inside this tool (inferred from the consumer fix-up).

## 7. Idioms
**A4 profile → revolve** (knob) · **sweep along an Add path with orientation switch** (pull bar) ·
**backplate sized from the handle's `bound`** · **prefix-namespaced parm families per variant** (F) ·
**assembly subnets that only object-merge variant `*Out` nulls and switch** (C1 + C2, split from the
`Parts` library subnet - a "Parts / Assemble" layout like ShippingContainers' stages).

## 8. Weak spots
- Half the asset is dead (`Hardware` behind constant switch) yet ships 527 dead FAIL findings.
- Two hand-modelled handles; typo'd colour group; fused-literal expression.
- `RS_HandlePos` promised but unimplemented; messy pull-bar menu.

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0` x2 (dead): `HardwareStyle "1"`, `FinalScale 0.067`, `RivetSwitch 1`.
(b) Consumes internally: node paths `../../../Parts/DoorHandles/.../RS_DoorHandleOut_00n`, `PB_OUT_01/02`;
groups `DoorKnob`, `BackPlate`, `patch`, `EdgeBev1`. (c) Emits `s@name` `DoorKnob`, `Backplate`,
`DoorHandle_02/03/04`, `PullBar`, (dead: `DoorKnocker_01`). **DoorGenerator consumes `@name=DoorHandle_04`**
(material slot 1 → `Metal_GalvanizedRusty_01`) and drives `RS_HandlePos "1"` (dead), `RS_HandleStyle`,
`HW_PullBarStyle "3"`, `HW_DoorHandleStyle "1"`, `PB_01_PullBarLength`, `PB_01_PullBarDepth` (by reference).
Only handle style 4 gets a material by name in DoorGenerator - the other handle zones are unbound there
(inference from that single `@name=` group).

## 10. Lessons for a new tool in Jordan's style
- Turned hardware: Add-SOP profile with parm-chained points, bevel profile corners, revolve.
- Delete parked branches before release, or move them to a separate WIP asset.
- Name zones by material (`HandleMetal`, `Backplate`), one spelling, not by variant number.
- Implement or remove any parm a consumer already drives (`RS_HandlePos`).
