# Jordan Halsey's procedural modeling grammar — v001 (2026-11-23)

Synthesised from seven exemplar studies (`studies/`): HighwaySignGenerator 5.0, BillboardGenerator 2.1,
SignPlate 1.0 + SignLibrary 1.0, StreetSignGenerator 3.0, PoleGenerator 1.0, CommercialSignGenerator 4.8,
MetalExtrusionMaker 2.0. Evidence = tool + node path in `networks/<Tool>.md`. **Caveat:** SignPlate,
SignLibrary, StreetSign 3.0's sign half and MetalExtrusion's `ProfileVEX` were built in the 2026-08
standardization campaign with Jordan; they show the target style, not his unaided habits. Where those and
his older networks disagree, both are recorded.

Core rule (Jordan): *"99% of the time I try to model only using nodes that require no human intervention."*

---

## A. Construction patterns (how a part is made)

**A1 Skeleton curve → sweep a profile.** Tubes, gantries, welds and steel members are curves with a
cross-section swept along them. Highway `CreateMainTube` (`line1` + quarter `circle1` elbow → `join` →
`sweep2` with `circleMaster`); Billboard `sweep4` (weld bead, `surfaceshape tube`); MetalExtrusion supplies
the profile for I-beam/channel members (Highway ×3, Billboard ×2).

**A2 Section stacking + skin.** Turned/flanged parts (pole caps, column bases) are a stack of copies of one
section, each scaled/translated about its own centroid (`p = $CEX $CEY $CEZ`), merged and `skin`ned.
PoleGenerator `CreateRoundPole` (`transform1..4` → `merge2` → `skin1`); Billboard `skin1..10`;
StreetSign/CommercialSign `CreatePoles` (same recipe).

**A3 2D profile → normalise → treat → fit → extrude.** Flat parts start as a 2D outline, are normalised to
unit size, corner-treated, fitted to final size, then `polyextrude`d. SignPlate (`NormaliseProfile`,
`RoundCorners`, `FitToAspect`, `ExtrudePlate`); CommercialSign casings (67 polyextrudes).

**A4 Profile by explicit points driven by parms.** Steel sections as Add-SOP point lists where each
coordinate is an expression of width/height/thickness, chained point-to-point (`pt3y = ch("pt2y") -
ch("../thick")`) — MetalExtrusion 2.0 `add1..9`; replaced 2026-08 by one Detail wrangle (`ProfileVEX`).

**A5 Text → skeleton → wire.** Neon from a Font SOP, centre-lines by straight skeleton, `polywire` with
radius/divisions from parms, bevel offset = wire radius. CommercialSign `CreateNeonText`.

**A6 Mirror by transform + join.** Symmetric structures: build one side, copy with `t = Width`, `ry = 180`,
`join`. Highway `XformCreateSignWidth` → `join2`; Billboard `MirrorOperation`, `AddDoubleBillboard`.

**A7 Nested library HDA for a recurring part.** Bolts/washers (`AB::HardwareMaker`), steel sections
(`AB::MetalExtrusionMaker`), sign plates (`AB::SignLibrary` → `AB::SignPlate`). Highway, StreetSign,
Billboard, CommercialSign. **Contradiction:** the pole recipe is *copied* into PoleGenerator, StreetSign and
CommercialSign instead of nested; `CurveTypes` and `Parts/LightSign_001` are copied between Highway and
CommercialSign.

## B. Placement patterns (what drives positions and counts)

**B1 Measure, don't type.** Positions and lengths come from other geometry: `bbox()`, `centroid()`, `$XMIN`,
`$YMIN`, `$CEX`. Highway `line2.origin.y = bbox("../MainSupportCurveOut", D_YMAX)`; StreetSign
`line1.dist = pole_hgt - (bbox("../SignIn", D_YSIZE)*0.5 + 0.1)`; Billboard
`line2.dist = bbox("../BB_BackOut", D_XSIZE) - BaseWidth`.

**B2 Stack by bbox.** Variable-size parts stacked by half-heights plus spacing: Highway `transform3`
`-(bbox(sign0).y/2 + bbox(sign1).y/2 + SignSpacing)`.

**B3 Carve fractions as placement.** Spans along a curve are chosen as relative domain fractions (`carve`
0.41–0.59, 0.2–0.75) so they scale with the curve. Highway `CreateMainTube/carve1..3`; Billboard
`carve1..12`. (Typed, but proportional — see R-rules.)

**B4 Attach points as data.** Parts publish attachment points as geometry with `@N`, often as a second subnet
output (`output1`) or `*AttachPtOut` null, and consumers `copytopoints` onto them. Highway
`MainTubeAttachPtsOut`; PoleGenerator pole-top (`group1` faces up → `transform5 scale 0` about centroid →
`fuse` → `@N={0,1,0}`); CommercialSign `PoleAttachPtOut`.

**B5 Count + 1 on a centred line.** Even distributions: `line` with `points = N+1`, `origin = -dist*0.5`.
Billboard `line1` (planks).

**B6 Ground and centre at the end.** `ty = -$YMIN` (Highway root `transform1`), `-$CEX/-$CEZ`
(MetalExtrusion `SwitchAxis`, Highway `transform1`).

**B7 Proportional constants.** Where a value is typed, it is usually a *ratio* applied to a parm-driven size
(cap scales 1.2/0.8, bolt `radscale*1.5`, `circle3 = RadScale*0.9`). Absolute typed offsets next to them
(`ty 0.2`, `0.01`, `0.04`, `0.1` clearance) are the inconsistency (R1 review findings).

## C. Network structure

**C1 Part subnet → `*Out` null → relative `object_merge`.** Every part is a subnet ending in a named null;
assemblies pull it with `../PartOut` (never absolute). Highway (`MainTubeOut`, `SupportBracketsOut`,
`FooterOut`, `SignsOut`); Billboard (35 object merges, `BB_BackOut`); CommercialSign (`PoleOut`,
`SideMountOut`). **Contradiction:** Billboard keeps 438 nodes flat at root; Highway is subnet-per-part.

**C2 Mode/variant switch at the top.** A menu parm selects whole sub-assets via a Switch:
`SignStyle` (Highway), `CreateType` (CommercialSign), `ext_type` (MetalExtrusion old), `st_pole_shape`.

**C3 Optional stages as switch-around.** Every optional step is `node → Switch(bypass, node)` driven by a
toggle: `AddUVLayout`, `VisUVs`, `AddNameAndPack`, `add_bevels`, `CornerRadius > 0`.

**C4 Groups named after their node.** `groupcreate.groupname = `opname(".")`` everywhere (Highway, Pole,
SignPlate) and consumers glob them (`EdgeBev*`, `Seam*`). Note Jordan's saved value is
`` `opname(".") `` with no closing backtick in every tool seen. Downstream nodes reference the result by
name (Pole `polybevel1 group = EdgeBev1`), so it does evaluate to the node name (inference — not run
offline).

**C5 Hand prototype parked, procedural version live.** Hand-modelled variants stay in the file but off the
cook path: unwired subnet (CommercialSign `CommercialSigns/subnet1`) or behind a constant switch
(`CreateSideMount/switch1 input 0` → `CreateSideBracket_02`). The live branch is the procedural rebuild.
(Inference about intent; the structure is fact.)

**C6 `CONTROL` null.** A null with spare parms as an internal control panel (Highway, MetalExtrusion,
CommercialSign — same `metal_ext_thickness`/`chamfer_size` spares in all three, mostly unread).

## D. Hard-surface treatment

**D1 Edges chosen by angle, then bevelled.** `groupcreate` edge group by dihedral angle (SignPlate 88–91°,
`EdgeBev1` in Highway/Pole/CommercialSign) → `polybevel` with shape/size/divisions exposed or derived.
**D2 Bevel/fillet on the 2D profile** before extrusion/sweep (SignPlate `RoundCorners`, MetalExtrusion
`polybevel1`) so all downstream geometry inherits the edge.
**D3 Normals:** `normal` vertex normals with cusp angle (33–60) after assembly.
**D4 UVs per part** (`uvunwrap`, `uvflatten` SCP with seam groups by normal direction), optional global
`uvlayout`; front faces mapped by `fit()` into a measured texture window (SignPlate `SetFrontUVs`).

## E. Output contract (as practised)

`s@name` per part/zone (MainSupport, SignFront/SignBack, PoleMetalRound, NeonText); `MaterialStyle`
switch between Principled (`material` SOP / `shop_materialpath`), Unreal (`attribcreate unreal_material`)
and sometimes USD; `groupdelete *` and `attribdelete` cleanup before output; optional `pack` by name;
`OUT_*`/`*Out` null then `output0`. **Contradictions:** MaterialStyle menus differ (Principled/Unreal vs
+USD vs +Unity); toggle names differ (`AddUVLayout` vs `UVLayoutOn`, `AddNameAndPack` vs `PackOn`).

## F. Interface conventions

PascalCase parm names, labels with spaces (newer); snake_case in older pole parms and MetalExtrusion.
Flat pages sectioned by `label` + separator parms with `hidewhen` gating (Highway, Billboard, Commercial),
folders mainly for repeated groups (Primary/Secondary sign). Variant parms namespaced by prefix
(`Sign001*`, `CH_*`, `Rec_*`). Derived parms shown with expression defaults in a "Derived" folder
(SignPlate — new style). Menus append-only.

---

## No-hand-edits rule list (enforced by `tools/check_procedural.py`)

| id | sev | rule |
|---|---|---|
| H1 | FAIL | No Edit/Paint/Sculpt/TopoBuild/DrawCurve/Comb/PolySplit nodes; no stored `.gdelta` geometry deltas |
| H2 | FAIL | No frozen geometry: no lock flag, no saved `.data`, no Stash SOP payload |
| H3 | FAIL | No literal component lists (3+ indices, ranges, or any edge list like `p8-16`) in group parms |
| H4 | FAIL | No Delete-by-Pattern/Range with literal numbers |
| H5 | FAIL | Only AB:: and stock Houdini 22.0.368 node types — no Labs, qLib, AOD:: |
| H6 | FAIL | No absolute file paths; use `$ASSETBASH`, `$AB_TEX`, `$AB_SIGNS`, `$HIP` |
| R1 | REVIEW | Typed transforms: should be derived (B1) or proportional (B7); ±90° rotations are INFO |
| R2 | REVIEW | Curve SOP with typed coords; Add SOP with non-zero literal beside expressions |
| R3 | REVIEW | Geometry-defining node with a part-literal, part-expression parm family (Square-Tube fingerprint) |
| R4 | REVIEW | Absolute node paths — relative only (C1) |
| R5 | REVIEW | Nested HDA unlocked inside the asset |
| R6 | REVIEW | Keyframed channels inside a modeling tool |
| R7 | REVIEW | One or two bare indices in a group parm (deterministic only on fixed upstream topology) |
| R8 | REVIEW | Stored COP2/CHOP payload |
| R9 | REVIEW | Dangling `ch("../Parm")` — target parm missing, silently 0 |

Every finding is tagged live/dead by reachability from the output (wired inputs, dots, subnet outputs,
object-merge relative paths, constant-input Switches). **Live FAIL is the real defect count.**

Validation: R2 flags exactly MetalExtrusion `add5`/`add6` — the known Square Tube bug — and nothing else in
that tool.

## Open questions for Jordan
1. Is "prototype parked beside the procedural version" (C5) deliberate practice to keep, or clutter to strip
   at release?
2. Should the pole recipe become a nested HDA (PoleGenerator nested by StreetSign/CommercialSign)?
3. Absolute vs proportional offsets (B7): which typed absolutes are real-world standards (e.g. a fixed 0.1 m
   clearance) and which should scale?
