# Study: AB::DoorsCreateCopies::1.2

Source `Sops/BuildingHelpers/AB.DoorsCreateCopies.1.2.hda`, label "AB Doors Create Copies". 135 nodes. Nested
`AB::DoorGenerator::4.0` ×1 (locked, latest). Description `networks/DoorsCreateCopies.md`; check
`networks/DoorsCreateCopies.check.md`: FAIL 0, REVIEW 6 (all R1 `scale 0`), INFO 7.
**Nested by**: DowntownBuilding (1.2), DestructionBuilding (1.2), **SkyscraperGenerator (1.1 ×2 — stale)**,
ApartmentRow (1.0 — stale), VictorianHouses (1.0 — stale) (from the `Nested HDA types` lists in `networks/`).

## 1. What it does
Turns wall module faces (input 0) into **door bays**: each module is rebuilt as a wall with a knifed door opening,
the opening is split into 1–4 leaves, and a nested DoorGenerator is cooked per leaf, sized to it. Second output:
attach points beside / above each door (used by DowntownBuilding for wall lights).

## 2. Construction (root chain)
1. `foreach_begin3` per input face → `magic` wrangle: width/height of a 4-point quad from its three
   corner-to-corner distances and the `Up` spare (`{0,1,0}`) — the **shared `magic` measuring wrangle** that appears
   verbatim in WindowsCreateCopies, DowntownBuilding and RooftopProcessor; groups `square/horizontal/vertical`.
2. `attribpromote2 height width` → point; collapse each face to its centroid (`transform4 scale 0` about `$CE*`,
   `fuse4`) with `N` (B4).
3. Per point (`foreach_DoorPlaneCreate`): `grid2` sized `point(..., "width")` × `point(..., "height")`, `ry 180`,
   grounded `-$YMIN` → `CreateDoorWallDivs` → `-$CEY` → `copytopoints4` onto the point (orientation from `N`).
4. `CreateDoorWallDivs` (frame-and-panel by knife lines, A9): `knife4/5` at `bbox(D_XMAX/XMIN) ∓ WinWallSides`
   (jambs → `DoorWallSideL/R`), `knife1` at `DoorHeight` (head → `WinWallTop`), opening `DoorPlaneGeo`; optional
   recess `polyextrude1 dist = -InsetDoorDepth` (`DoorInsetSides`) behind `switch1` (`AddDoorInset`, C3), the
   up-facing recess floor removed (`group1` normal `0 1 0`, `delete1`); **attach points** = jamb and head pieces
   collapsed to centroids (`transform1/5/6 scale 0`) grouped `DoorLeftAtatchPt1`, `DoorRightAtatchPt1`,
   `DoorAboveAtatchPt1` (C4, misspelt).
5. Split: `DoorPlaneGeo` → `DoorPlanes`; the rest → `DoorWalls` → attach points split off (`delete1/2`) → walls
   named **`WindowWalls`** (`CreateNameAttr1`), up-facing faces deleted, `uvunwrap2`, typed colour → `WallsOut`.
6. Leaves: `DoorPlanes` → `magic2` w/h → centroid points → `CreateDoorPlanes` (grids with `cols` 2/3/4/5 by
   `door_bank_sytle`, sized to the opening) copied per point → `DoorPlanes1` → `magic1` → one point per leaf →
   `foreach_CreateWindows`: `DoorGenerator1` with `RS_/CM_DoorWidth = point("../foreach_CreateWindows", 0, "width",
   0)`, `…Height…` (E1 + E2) → `copytopoints5` → `asign_instance_id` (`id`, `colorid`, `bld_id` from iteration).
7. Door filter: `delete4 " @name=DoorGlass"` keep and `delete5 "@name=Backplate @name=DoorFrame
   @name=DoorFrameMetal @name=PullBar"` keep, each recoloured by `rand(@id*chi("Seed_RampColor"))` + `chramp`
   (B14, spares never promoted), merged, **`switch1 input = 1`** (constant) → `DoorsOut`. Output 0 = `DoorsOut` +
   `WallsOut`; output 1 (`output2`, idx 1) = `AttatchPointsOut`.

## 3. Placement and proportions
Opening = module width − 2·`WinWallSides` (default 0.5) × `DoorHeight` (2.134 = 7 ft, the US commercial door) from
the module base; leaves divide the opening equally. Everything measured from the module; jamb and head sizes are
absolutes in metres. No randomness except the colour ramp. A module narrower than 2·`WinWallSides` gives a
negative opening *(inferred)*.

## 4. Hand-edit / fragility findings
- R1 `scale 0` ×6 (`transform4/7/8`, `CreateDoorWallDivs/transform1/5/6`) — **false positives** (collapse idiom).
- **The door keep-list is a real selector.** Because `switch1 = 1` takes only `merge3`, any DoorGenerator zone not
  in `delete4`/`delete5` is **deleted**: Residential `DoorPanel`, `Glass`, `Mullions` and its knob/lever names;
  RollUp `RollUpDoor` (the whole roll-up door); Speciality `DoorWood`, `DoorTrim`, `DoorFancyRivets` *(inferred from
  DoorGenerator's emitted names, `studies/DoorGenerator.md` §6)*. Only Commercial and Industrial survive intact.
  `DoorFrameMetal` was added today (2026-11-30) for that reason.
- **Typed door parms that defeat sizing**: `DoorGenerator1` drives only `RS_` and `CM_` width/height from the leaf;
  `IN_DoorWidth 1`, `IN_DoorHeight 2.5`, `SpecialityDoorWidth 1`, `SpecialityDoorHeight 2.5` are typed and RollUp's
  `RU_*` are not set — Industrial, Specialty and Roll-Up doors do not fit their opening.
- `RS_DoorStyle "3"` typed — per the DoorGenerator study, token 3 is "Paneled", which selects the **bare grid stub**
  `CreatePaneled1`; Residential doors here are always the stub (and then lose `DoorPanel` to the keep-list).
- `handle_side` applies to every leaf — double/quad banks get same-side handles (no mirroring) *(inferred)*.
- Colour parms `CM_DoorFrameColor`/`CM_DoorGlassColor` are relayed and then overwritten by the ramp *(inferred)*.
- Menus: `HW_PullBarStyle` tokens `0,1,3` labelled `01, 02, 02` (copied from DoorGenerator); `CM_DoorStyle` has one
  entry; `door_bank_sytle` [sic] 4 entries = 4 switch inputs (OK).
- No T1, no climbing references, every subnet has an Output.

## 5. Interface
16 parms, all read: `door_bank_sytle`, `AddDoorInset`, `InsetDoorDepth`, `WinWallSides` (label "Door Wall Sides"),
`DoorHeight`, `MasterDoorStyle` (5 families), `handle_side`, and a Commercial block namespaced `CM_`/`HW_`/`PB_`
copied from DoorGenerator (E4) — so the parent can drive the nested door by the same names.
`InsetDoorDepth` default 1 m (DowntownBuilding overrides from `InsetDoorDepth2` 0.5). `DoorHeight` range 0.0001–2
below its default 2.134.

## 6. Limits
One door design per call; leaves equal; no transom, sidelights, canopy, steps or threshold; the head is a flat
band; door style families other than Commercial/Industrial are broken by the keep-list and typed sizes.

## 7. Cross-tool contract
(a) Nested `DoorGenerator1` (`AB::DoorGenerator::4.0`, locked): `MasterDoorStyle`, `handle_side`, `CM_DoorStyle`,
`CM_DoorDepth`, `CM_doorStileWidth`, `CM_DoorBottomRail`, `CM_DoorTopRail`, `HW_PullBarStyle`,
`PB_01_PullBarLength/Depth`, `CM_DoorFrameColor`, `CM_DoorGlassColor` ← own parms; `RS_DoorWidth/Height`,
`CM_DoorWidth/Height` ← leaf point attribs; `RS_DoorStyle "3"`, `IN_DoorWidth 1`, `IN_DoorHeight 2.5`,
`SpecialityDoorWidth 1`, `SpecialityDoorHeight 2.5` typed.
(b) Consumes: `@name=DoorGlass`, `@name=Backplate`, `@name=DoorFrame`, `@name=DoorFrameMetal`, `@name=PullBar`
(DoorGenerator / DoorHardware); own groups `DoorPlaneGeo`, `DoorWallSideL/R`, `WinWallTop`, `Door*AtatchPt1`,
`group1`; point attribs `width`, `height`, `N`; loop metadata `iteration`.
(c) Emits, output 0: `WindowWalls` (the wall around the door — **a window name on a door wall**), `DoorGlass`,
`DoorFrame`/`DoorFrameMetal`, `Backplate`, `PullBar`; `Cd`; `uv` on walls. Output 1: points in groups
`DoorLeftAtatchPt1`, `DoorRightAtatchPt1`, `DoorAboveAtatchPt1` with `N` (consumed by DowntownBuilding
`AttachPointsSwitches/delete12/14/15` and `CreateDoorWalls/groupdelete1`).
(d) A DoorGenerator rename of any of the five kept zones deletes that part from every building door; a rename of
the attach-point groups breaks DowntownBuilding's wall lights; renaming `WindowWalls` here breaks the parents'
wall list (`DowntownBuilding/.../delete1`).

## 8. Lessons
- The module → opening → leaf-point → nested generator chain is clean and fully measured; keep it.
- Never filter a nested tool's output with a keep-list: pass everything through and delete only named
  placeholders, or every new zone in the nested tool silently disappears.
- Drive every family's width/height (or give DoorGenerator one family-independent `DoorWidth/Height` pair).
- Bump SkyscraperGenerator, ApartmentRow, VictorianHouses to 1.2.
