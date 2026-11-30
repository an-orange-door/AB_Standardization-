# Study: AB::DoorGenerator::4.0

Source `Sops/BuildingProps/AB.DoorGenerator.4.0.hda`, label "AB Door Generator". 1071 nodes (incl. 9 material
builders copied from other tools). Nested: `AB::DoorHardware::2.0` ×3, `AB::HardwareMaker::2.0` ×2,
`AB::FancyCurves::2.0` ×1. Nested **by** StairwayTops (`CreateDoor/DoorGenerator1`). Description
`networks/DoorGenerator.md`; check `networks/DoorGenerator.check.md`: FAIL 189 (live 167 by the checker),
REVIEW 50, INFO 34. **186 of the 189 FAILs sit in one variant, `Speciality/Speciality_02`.**

## 1. What it makes
Exterior doors in five families, root `switch3` by `MasterDoorStyle` (C2), each a subnet → zone-naming Name
SOP → `*DoorOut` null → `*DoorIn` merge (C1):
- `Residential` (`RS_DoorWidth` 0.914 × `RS_DoorHeight` 2.032 × `RS_DoorDepth` 0.1 m — 3 ft × 6 ft 8 in, the
  US standard door; stiles 0.15, rails 0.15/0.4) with interior Single Light / Multi Light / Paneled and handle.
- `Commercial` (`CM_*`, 0.914 × 2.134 m = 3 ft × 7 ft) aluminium storefront door with pull bar.
- `Industrial` (`IN_*`, 0.914 × 2.134) single-light steel door.
- `RollUp` (`RU_*` 4 × 4 m, `rows` 41 slats) roll-up shutter with a head box.
- `Speciality` → `Speciality_01` (procedural round-top plank door: arch, planks, optional window, trim,
  hinges) / `Speciality_02` (gothic arched door, hand-modelled LR and HR variants).
Then `createDoorBanks` makes **Single / Double / Triple / Quad** banks by mirror-and-merge
(`door_right`/`door_left` groups, `mirror1/2`, `transform5/6 -$XMIN/-$XMAX`, `switch5` by `door_bank_sytle`) — A6 used
as a counting device — then optional UV layout, UV vis, vertex colour, **ID colours from `name`** (`color1
colortype 4, rampattribute name` → promote).

## 2. Interface
Global block (`MasterDoorStyle`, `handle_side`, `door_bank_sytle` [sic], `uv_layout_on`, `lightmaps_on`,
`vis_U_uv`, `ColorOn`, `CreateMatIDColors`), then one `label`-headed section per family gated by
`hidewhen { MasterDoorStyle != n }` with **prefix namespacing** (`RS_`, `CM_`, `IN_`, `RU_`, `Speciality*`) — the
F convention, and the reason StairwayTops can drive it by the same `CM_*` names. Problems:
- **`RS_DoorStyle` tokens `0, 1, 3`** for labels Single Light / Multi Light / **Paneled**: "Paneled" selects
  `switch_DoorStyle` input 3 = `CreatePaneled1` → `PaneledWindow`, **a bare 5×4 grid stub**; the real
  `CreatePaneled` (input 2) is unreachable from the menu.
- `IN_DoorStyle` (4 entries, tokens 0,1,3,4): `/Industrial` has one node (`DoorSingleLight`) and no switch —
  **menu does nothing**. `CM_DoorStyle` has one entry.
- `RS_HandleStyle` 4th entry "Lever Antique" has an **empty token**; `HW_PullBarStyle` tokens 0,1,3 labelled
  "01, 02, 02".
- `lightmaps_on` has no reader (dead). `color` (Speciality, label "Color") is read only by the trim colour
  (`Speciality_01` colour node beside `DoorTrim`) — an unlabelled purpose.
- `Speciality_02` reads only `SpecialityDoorColor`; it **ignores** `SpecialityDoorWidth/Height/Depth`
  (grep of its subtree) and is normalised to 3 m tall (`transform3 s = (sy, 1/$SIZEY, sy)`, `transform4 scale 3`).

## 3. Order of construction (Residential, the reference variant)
1. `CreateDoorParts`: `grid1` (`RS_DoorWidth × RS_DoorHeight`, 2×2) → **knives at parm-derived lines**
   (`knife1/8 x = ±(sizex*.5 − RS_doorStileWidth)`, `knife4 y = sizey*.5 − RS_DoorTopRail`, `knife6 y =
   −sizey*.5 + RS_DoorBottomRail`) cut the sheet into stiles, rails and the inner panel (**candidate pattern
   "frame-and-panel by knife lines"** — the sheet is never modelled piece by piece) → each region extruded
   `RS_DoorDepth` + bevel 0.002 behind constant `switch1 = 1`; the other three regions use **paste-relative
   reference copies** (`polyextrude3/4/5`, `polybevel3/4/5`, `switch2/3/4` "Referenced from …", 27 such nodes in
   the file) → role groups `DoorStileLeft`, `DoorStileRight`, `DoorTopRail`, `DoorRailBottom` (C4) →
   `DoorFrame` name; inner region → `OUT_DOOR_INSIDE`.
2. `CreateInterior`: `switch_DoorStyle` → `CreateSingleLight` (inner panel → `DoorGlass`), `CreateMultiLight`
   (NURBS grid sized/centred by `bbox/centroid("../../SingleLight")`, carved into `RS_MultiLiteVertDivs+2` /
   `Horiz` isoparms → mullions; groups renamed `RS_Glass→Glass`, `RS_Mullions→Mullions` → Name SOP), Paneled.
3. `CreateAttatchPoint`: the handle-side stile (`switch_LeftOrRight` by `handle_side`) → its front face →
   collapse to centroid (scale 0, B4) → group `AttatchPt`; `DoorHardware2` (handle) is copied onto it.
4. Root `ZoneNames_Residential` names any unnamed prim `DoorPanel` (comment "Unnamed interior panels ->
   DoorPanel") — a 2026-08 standardisation addition (inferred from the comment style and the zone standard).
- `RollUp`: `grid1` rows = `rows` → inset/extrude slats; head box from a **typed Curve SOP** (`curve1` coords at
  x −2…−1.97, y 1.99 — tied to the default 4 m width) → `polyextrude3 dist −0.1793` → `blast1 "1-8"`,
  `blast2/3 "0"` → **`edit1` (Edit SOP)** → `polyextrude5 dist 3.98984` (typed ≈ `RU_DoorWidth`).
- `Speciality_01`: round top = `circle1 r = SpecialityDoorWidth*0.5` open 0–180° + Add-SOP sides whose points are
  expressions of width/height (A4); planks by knives in a for-each; window by boolean; trim = FancyCurves profile
  swept along the outline; hinges = `HardwareMaker1` (`HardwareStyle 3`, `HingeSwitch 1`) copied on a carved line.
- `Speciality_02`: `CreateArchLR/HR`, `CreateMainDoor/HR` — nested subnets of PolySplit / Edit / PolyBridge with
  numbered selections (the FAIL cluster); `switch2 = 1` (constant) picks HR, and `switch1 = ch("../switch2/input")`
  follows it, so the **LR branch is effectively dead** although the checker counts it live (the selector is an
  expression, not a typed constant).

## 4. Hard-surface technique
Knife-cut sheet → per-region extrude/bevel (frame-and-panel); isoparm mullions; handle on a derived attach point;
roll-up slats as an inset grid; FancyCurves profile sweep for trim; nested hardware for hinges, rivets, handles.

## 5. How it stays procedural
- Residential, Commercial, Industrial, Speciality_01 — procedural: every cut and size is a parm or bbox read.
  R7/R1 items there (`Commercial/DoorSingleLight` transform, `Speciality_01` R1×4/R7×2/R3) are minor offsets.
- **`RollUp/edit1` (H1) + `blast1 "1-8"` (H3) + typed `curve1` (R2) — real and live**: the head box is hand-built
  for a 4 m door and does not follow `RU_DoorWidth/Height` (inferred from the literals).
- **`Speciality_02` — H1 ×62, H2 ×10, H3 ×114: real**, a hand-modelled gothic door kept as node history (cf.
  LargeWalls). Live portion = HR branch; LR branch dead by channel reference. Its size parms are ignored.
- Constant switches without parms: `CreateDoorParts/switch1 = 1` (bevels always on), `Speciality_02/switch3 = 0`.

## 6. Output contract
`s@name` emitted: **`DoorFrame`, `DoorGlass`, `Glass`, `Mullions`, `DoorPanel`** (Residential; note `Glass` vs
`DoorGlass` — two names for door glazing, zone rule 1), **`DoorFrameMetal`, `DoorGlass`** (Commercial/Industrial via
`ZoneNames_*`), **`RollUpDoor`**, **`DoorWood`, `DoorTrim`, `DoorFancyRivets`** (Speciality) + DoorHardware names
(`DoorHandle_04` is bound in `Speciality_01/material1`; others inferred) + HardwareMaker (`HingeFancy_*`, `Rivet_001`,
`HW_*` per style). Groups `door_right`/`door_left` survive the bank stage (not deleted at root — inferred).
`Cd` = per-name ID colour when `CreateMatIDColors`. Only `Speciality_01` binds materials (`DoorHandle_04`,
`DoorWood`, Wood_01/Metal_GalvanizedRusty_01).

## 7. Idioms
**Frame-and-panel by knife lines** · **role-named groups → zone** · **attach point on the handle stile** ·
**mirror-and-merge banks** · **paste-relative reference copies keep parallel regions identical** · **Name SOP as
a zone safety net (`@name=""` → `DoorPanel`)** · **ID colour from `name` ramp** · **family prefix namespacing**.

## 8. Weak spots
Menus that select stubs or nothing (`RS_DoorStyle` Paneled, `IN_DoorStyle`, empty token); RollUp hand edits;
Speciality_02 hand model ignoring size parms; `Glass`/`DoorGlass` synonym; materials copied from StairwayTops
(`mats/StairtopWalls`, `Concrete_01`) unused by most variants.

## 9. Cross-tool contract
(a) Nested: `Residential/DoorHardware2` — `RS_HandlePos "1"`, `RS_HandleStyle ← RS_HandleStyle`, `HW_PullBarStyle
"3"`; `Commercial/DoorSingleLight/DoorHardware2` — `HW_DoorHandleStyle "1"`, `HW_PullBarStyle`, `PB_01_PullBarLength`,
`PB_01_PullBarDepth` relayed; `Speciality_01/DoorHardware1` — `RS_HandleStyle "3"`, `ResHandle4color`,
`ResHandle04Scale` relayed; `Speciality_02/AddCenterPanelDetail/HardwareMaker1` — `HardwareStyle "1"`,
`RivetSwitch 2`; `Speciality_01/HardwareMaker1` — `HardwareStyle "3"`, `HingeSwitch 1`; `Speciality_01/FancyCurves2`
— `MoldingStyle "1"`, `SecondReturnSize 0.04`. (b) Consumes `@name=DoorGlass`, `@name=DoorFrame`, `@name=""`,
`@name=DoorHandle_04`, `@name=DoorWood`; groups `DoorStileLeft/Right`, `AttatchPt`, `RS_Glass`, `RS_Mullions`,
`DoorFrame`, `DoorGlass`. (c) Emits the zones above. **Consumed by StairwayTops**, which drives `MasterDoorStyle
"1"` (Commercial), `handle_side`, `CM_DoorWidth/Height` (from measured `Width`/`Height` point attributes),
`CM_DoorDepth`, `CM_doorStileWidth`, `CM_DoorBottomRail`, `CM_DoorTopRail` — so the `CM_*` parm names are a
de-facto API; renaming them breaks StairwayTops.

## 10. Lessons for a new tool in Jordan's style
- Cut a door (or any frame-and-panel part) from one sheet with parm-driven knives; name each region for its role.
- Namespaced parm prefixes let a parent HDA drive one family without collisions — treat them as API.
- Every menu label must map to the switch input it names; test the last entries.
- A hand-modelled hero variant belongs in an asset library, not in the generator's switch.
- Put a zone safety net (`@name=""` → default zone) at each family's output, as the 2026-08 pass did.
