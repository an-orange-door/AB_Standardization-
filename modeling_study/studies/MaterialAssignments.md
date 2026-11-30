# Study (short): AB::MaterialAssignments::1.0 ("Material Assignments") — older material utility

Source `Sops/Utilities/AB.MaterialAssignments.1.0.hda` (12 nodes). Network `networks/MaterialAssignments.md`;
check 1 REVIEW (R9, real). Pass 2, group D. **Nested by RoadSimpleGenerator ×2** (`/CreateCityRail/
material_assignments`, `/TrainTracks/material_assignments`). Pre-campaign predecessor of MaterialBinding (not
campaign-built).

**What it does.** Assigns road materials by `s@name` on input 0: Principled branch — `material1` with 2 slots,
slot 1 group `@name=RoadBottom @name=RoadSides` → `../mats/Road_Concrete` (internal matnet, plus `Road_Asphalt`);
Unreal branch — `attribcreate` `unreal_material` per name group: `@name=RoadMain` →
`/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Road...'`,
`@name=RoadConcrete RoadMainEnds SideSupportPost SupportBeam SupportColumn` → `MI_FreewayConcrete_Under`,
`@name=RoadSides` → `MI_FreewayAsphalt_Shoulder` → `switch1` → `null2` → `output0`.

**Procedural? / fragility.** **R9 `switch1 input = ch("../../../MaterialStyle")` — real by design but fragile**: the
asset reads `MaterialStyle` from **two levels above its own parent**, i.e. from the nesting tool (RoadSimpleGenerator's
`MaterialStyle`), so it only works when nested at exactly that depth; standalone it evaluates 0 (Principled). **No
promoted parameters.** The zone→material table is hard-coded in attribcreate groups and Unreal asset paths
(project-specific `/Game/Material/...`).

**Contract.** Consumes prim `s@name` values `RoadBottom`, `RoadSides`, `RoadMain`, `RoadConcrete`, `RoadMainEnds`,
`SideSupportPost`, `SupportBeam`, `SupportColumn` (exact strings). Emits prim `shop_materialpath` (internal
`../mats/...`) or `s@unreal_material` (Unreal paths). This is the per-tool, hard-coded predecessor of the
JSON-driven MaterialBinding contract.
