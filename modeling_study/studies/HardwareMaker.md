# Study: AB::HardwareMaker::2.0 (library component)

Source `Sops/Parts/AB.HardwareMaker.2.0.hda`, 501 nodes, no nested HDAs. Description
`networks/HardwareMaker.md`; check `networks/HardwareMaker.check.md`: FAIL 232 (live 226 - six are in the
two parked `cross_metal_001`/`CROSS_METAL_001` copies), REVIEW 109, INFO 16. **Nested 27 times in 17
tools** (instance counts from `networks/*.md`): Arch 1, Balcony 1, CommercialSign 3, Door 2, DoorHardware 2,
ElectronicComponent 1, FireHydrant 3, HighwaySign 3, PipeCreator 1, PipesAndEnds 1, RoofTopSign 1,
Skylight 1, StreetLight 2, StreetSign 2, UtilityPole 1, Vent 1, WaterTank 1. Root `ZoneNames_Locks` is a
2026-11-30 release-prep addition, not Jordan's.

## 1. What it makes
Small fasteners and fittings in four styles (`HardwareStyle`): **0 Bolts Nuts Washers**
(`CreateNutsBoltsWashers`), **1 Rivets** (`CreateRivets`: `Rivet_001` domed, `Rivet_002` star/flower
head, `Rivet_003` fancy, `cross_metal_001` cross-plate; picked by `RivetSwitch` 0-3), **2 Locks**
(`CreateLocks/Lock_001`, a padlock), **3 Hinges** (`Hinges/HingeFancy_001` strap hinge with rivets,
`HingeFancy_002` simpler hinge; `HingeSwitch`). Each style subnet → `*Out` null (`NutsBoltsWashersOut`,
`RivetsOut`, `LockOuts`, `HingesOut`) → root `object_merge1..4` → `switch1` (`HardwareStyle`) →
`switch3` (`ToolModeOn`: input 1 = `switch2`, hard-set to 0 = bolts) → `transform1` → `output0`. Root also
holds two unwired copies of the cross-plate (`cross_metal_001`, `CROSS_METAL_001`) - C5 parked
prototypes.

## 2. Interface
`HardwareStyle`, `ForwardAxis` (X/Y/Z, default Z), `FinalScale` "Uniform Scale" 0.4, `ToolModeOn`, then
`hidewhen`-gated blocks per style (PascalCase): bolt (`BoltHeight` 0.5, `BoltResolution` 12, `AddWasher`,
`WasherThickness` 0.04, `WasherResolution` 24, support plate W/H/D/bevel/shape/divs), colours (`ColorBolt`,
`ColorMetalPlate`, `ColorNut`, `ColorWasher`), `RivetSwitch` (integer 0-10 although only 0-3 exist),
`HingeSwitch` + hinge colours/`HingeFancy1AddRivets`. Locks have a label and nothing else.
- `SupportPlateDivisions` `disablewhen { filletshape == none }` - no `filletshape` parm here (should be
  `SupportPlateShape`).
- `ToolModeOn` does not mean "simplified view" as in the sign tools: it forces the bolt style (inferred
  from `switch2 input 0` → `object_merge1`). FireHydrant sets `ToolModeOn = "on"` on one (dead) instance,
  `/Parts/subnet5/HardwareMaker2`.

## 3. Order of construction
**Bolts (the style most instances use):** `tube1` (6-sided, rad 1, capped) → `fuse1` → `polybevel1`
(flat, on points = chamfered hex corners) → hang below origin (`-$YMAX`) → `polybevel2` = nut `HW_Nut`;
`tube2` (rad `tube1/rad1*.5`, height `BoltHeight`, cols `BoltResolution`) → sit on origin → `polybevel3`
on the cap (`group1` = prim 0 by `group` pattern) → `HW_Bolt`; `tube3` (rad `tube1/rad1*1.5`, height
`WasherThickness`) = `HW_Washer` via `switchAddWasher` → `transform3` **normalise to unit width**
(`s = 1/$SIZEX`, `sy = sz = ch("sx")`) → ground → `XformEstablishFinalSize` (`scale = FinalScale`) →
optional `box1` support plate (`r 45`, bevel by parms) = `HW_MetalPlate` → `uvunwrap1` (spacing 0.1) →
`uvlayout2` → `null1` → `switchFacingAxis` (`transform4 rz 90` / as-is / `xform8 rx 90`) → `normal1`
(33) → `name1` (**name from groups `*`**, raw parm `donamefromgroup "on"`) → `groupdelete2 *` → colour
by `@name=HW_Bolt`, `@name=HW_MetalPlate`, `@name=HW_Nut`, `@name=HW_Washer` → `attribdelete1`.
**Rivets:** `Rivet_001` = A2 section stack (NURBS circle copies scaled 0.94/0.91/0.84/0.52 and pushed
0.2/-0.1/0.07, skinned, filled, back face deleted by `switchDeleteBack input 1`) → `FinalScale` → layout →
`attribdelete dtldel *` → `name = "Rivet_001"` → `transform8` normalise. `Rivet_002`: circle with every
4th point pulled in (`grouprange`) plus `edit2` on points `2 6 10 14 18 22` → extruded. `Rivet_003`:
skinned stack of dragged transforms (`2.707905080173423`, `0.32777805626392365`) → extrudes and bevel on
literal lists `p1806-...`, `1800-1889`, `p2073-...`.
**Hinges:** `HingeFancy_001` = a stored geometry (`CreateHinge/subnet3/subnet1/subnet2.data`) cut by
**94 `polysplit` nodes** with literal split locations (`17963v448 17963v18`, ...), plus `edit` nodes; its
rivets are ~55 hand-placed transforms (`t -0.1485312432050705 -0.49666664004325867 0`, `rz
17.102835764487782`, ...) copying `../../../../CreateRivets/RivetOut_002`. `HingeFancy_002` = a drawn
`curve1` (`.data`) + `edit1/edit3` → sweep, mirrored, with a box plate extruded on literal prims.
**Lock:** `Lock_001` box + knife + blasts on prims `3 6 8 11`, `polybridge` on literal edges, bevels on
edge lists (`p8-9 p7-6 ...`), a **drawn `curve::2.0` shackle** (`mode BUTTONS_curve_mode_draw`,
`savedstashgeo` payload) swept with a 0.015 circle → normalise → `scale 0.1` → `divide3`.
Root: `transform1` (`t z = -$ZMIN`, `scale = FinalScale` about `$CEX $CEY $ZMIN`) - the back face sits
on z=0 (mount plane).

## 4. Hard-surface technique
Bolts: primitives (hex tube, shaft tube, washer tube) with relative radii (0.5x, 1.5x of the nut), bevels
on everything, normalised then scaled - clean and parametric. Rivet_001: A2 stack + skin. Everything else
is poly modelling recorded as nodes (polysplit chains, edits, literal-list extrudes/bevels).

## 5. How it stays procedural
Two halves. **Bolts (style 0) and Rivet_001 are procedural**; the only findings there are R3
`tube1.rad = 1 ch("rad1")` (false positive - y radius tied to x, the uniform-radius idiom) and INFO axis
rotations. **Hinges, Lock, Rivet_002/003 are hand-built**: of the 226 live FAILs, `HingeFancy_001` holds
199 (100 H1 polysplit/edit, 94 H3, 5 H2 stored `.data`), `HingeFancy_002` 10, `Lock_001` 11 H3,
`Rivet_002` 3, `Rivet_003` 3, `CreateRivets/cross_metal_001` 2. These are real: polysplit locations like
`17963v448` bind to one specific imported mesh. Judgement: acceptable only as **frozen library assets**
(they never need to vary - they are normalised and scaled), but then they should be stored once as
geometry (H2 is honest) rather than as 94 fragile ops, or rebuilt procedurally.
- **Checker gaps found here:** `Lock_001/curve1` (`curve::2.0`, draw mode, base64 `savedstashgeo` whose
  header is stamped `2026-11-30 11:44:59`, i.e. re-saved today) is a hand-drawn stored curve and is not
  flagged H1/H2 (the legacy `HingeFancy_002/curve1` is). `HingeFancy_001` `.gdelta` files - 5 empty, 1
  non-empty (empty deltas on Edit SOPs still carry parm transforms; they are real edits).
- **Scale semantics differ per style (inferred from the transforms, not cooked):** bolts are scaled by
  `FinalScale` twice (`XformEstablishFinalSize` and root `transform1`) → width `FinalScale^2`; Rivet_001/
  002/003 are normalised after their internal `FinalScale` → width `FinalScale`; `CreateRivets/
  cross_metal_001` multiplies after normalising → `FinalScale^2`; the lock is `0.1 x FinalScale`; hinges
  `0.6 x` their modelled size `x FinalScale`. Also the bolt normalise uses total X size, so **turning
  `AddWasher` on shrinks the nut and shaft by 1/1.5** (washer radius 1.5 vs nut 1). Consumers' typed
  `FinalScale` values (0.067-0.571) are therefore eyeballed per style.

## 6. Output contract
`s@name` per part, stamped inside each style: bolts `"HW_Bolt"`, `"HW_Nut"`, `"HW_Washer"`,
`"HW_MetalPlate"` (Name SOP from groups); rivets `"Rivet_001"` (Rivet_002/003/cross: none written - the
string is absent in their subnets); hinges `"HingeFancy_01"`, `"HingeFancy1Rivets"`, `"HingeFancy_02"`;
locks `"HW_Lock"` (recent `ZoneNames_Locks`). Vertex `Cd` from colour parms; `uv` (unwrap + layout); vertex
N; groups deleted; `coverage numnonpacked` removed (bolts), all detail attribs removed (Rivet_001). Origin
contract: centred in X/Y, back on z=0, facing `ForwardAxis`.

## 7. Idioms
**Normalise-then-scale component** (`s = 1/$SIZEX`, `sy = sz = ch("sx")`, then one `FinalScale`) - the
library's way of making a part consumers size with a single number; candidate new B-pattern (also Valve,
Lock, Rivets) · **relative radii from one master primitive** (`tube1/rad1 * .5`, `* 1.5`) · **Name from
groups** (`donamefromgroup on`, mask `*`) so build groups become zones · **colour by `@name=`** · **style
subnet → `*Out` → object_merge → switch** (C1+C2) · **forward-axis switch** for consumers on different
mounting planes.

## 8. Weak spots
- Hand-built hinge/lock/rivet variants (199 FAILs in one hinge).
- `FinalScale` means different things per style; washer toggle changes bolt size.
- `ToolModeOn` overloaded; `RivetSwitch` range 0-10 for four variants; broken `disablewhen`.
- Parked duplicate `cross_metal_001`/`CROSS_METAL_001` at root.
- Inconsistent zone names: `HW_*` prefix for bolts/lock, numbered `Rivet_001`/`HingeFancy_01` (packing-key
  style by the zone standard), nothing for three rivet variants.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes internally: groups `HW_Nut`, `HW_Bolt`, `HW_Washer`, `HW_MetalPlate`,
`group1`, `patch`, `RivetBack`, `endcaps`, `copyGroup*`; node path `../../../../CreateRivets/RivetOut_002`
(hinge rivets reuse a rivet variant). (c) Emits the zone strings above. **Downstream consumers by name**
(grep of `networks/*.md`): `@name=HW_Bolt @name=HW_Nut @name=HW_Washer` are read by BalconyGenerator
(`unreal_material` group), CommercialSignGenerator (material + unreal), HighwaySignGenerator (delete/keep
filters, material 11-slot, unreal), RoofTopSignGenerator, RooftopMechanicals (`delete` keep/dele), Skylight
(unreal), StreetLightGenerator (material + unreal, both lights), FireHydrant (help text of
`UE_MAT_Galvanized`); `@name=Rivet_001` by SkylightGenerator (material slot 2). `HW_MetalPlate`,
`HW_Lock`, `HingeFancy_*` are consumed by nobody. HighwaySign also writes `s@name = "HW_Bolt"` itself and
colours `@name=HW_NutBolt` - a synonym that matches nothing HardwareMaker emits. **Renaming any `HW_*`
value breaks at least eight tools.** Parms driven by consumers: almost always only `FinalScale`
(typed); `HardwareStyle` + `RivetSwitch`/`HingeSwitch` by Door, DoorHardware, Arch, ElectronicComponent;
`ForwardAxis = "1"` by FireHydrant; full bolt block forwarded only by Highway and Balcony.

## 10. Lessons for a new tool in Jordan's style
- Make a nested component's size contract explicit and identical across styles (one normalise, one
  `FinalScale`, documented unit).
- Treat emitted `s@name` values of a shared component as a published API; never add a synonym downstream.
- Keep hand-made variants out of a shared procedural component, or freeze them as stored geometry with a
  clear label.
- Forward the nested component's key parms (bolt height, washer) through the consumer's interface, as
  Highway and Balcony do.
