# Study: AB::RooftopProcessor::1.0

Source `Sops/BuildingHelpers/AB.RooftopProcessor.1.0.hda`, label "RooftopProcessor". 109 nodes. Nested
`AB::AntennaGenerator::3.0` ×1 and `AB::WaterTankGenerator::2.0` ×1 (both locked, latest, **no parms driven**).
**No parameters at all.** Nested by no extracted tool. Description `networks/RooftopProcessor.md`; check
`networks/RooftopProcessor.check.md`: FAIL 0, REVIEW 4 (R3 ×3, R1 ×1), INFO 6.

## 1. What it does
Takes a finished building (input 0), keeps its roof field (`delete1 @name=RoofPlane`), carves the field into
rectangular zones, classifies them by area, and copies antennas onto a sparse subset of the smallest zones and a
water tank onto every large zone. Output 0 = the props only (not the building).

## 2. Construction
1. **Field → zones.** `transform1` centres the roof (`-$CE*`, `addattrib on` writes the inverse `transform`
   attribute) → `polyextrude3 inset 3` (clearance from the parapet, typed) → `divide1 brick on, size 3 5` (typed
   bricks) → `clean1` → `group9 border` (unshared edges) → promoted to prims → `Border` → `blast48` drops the border
   strip → `divide2` (size 1) → `facet2` → `divide_DefineLargeSize` (size 10) → `Ngons` (`@numvtx>4`) removed →
   `foreach` + **`magic`** (the shared quad-measuring wrangle; `e 0.1` here vs 0.01 elsewhere) → `Square` →
   `delete6 square` keep → `RoofForProcessingOut`.
2. **Classify** (`ProcessPoints`): `xformbyattrib` restores world position (candidate idiom **"centre to
   process, restore by the transform attribute"**) → `SubDiv = int(rand($PT)*3)` (unseeded) → per piece
   `subdivide iterations = prim(…,"SubDiv")` → `magic1` → per piece `Width = bbox(D_XSIZE)`, `Depth =
   bbox(D_ZSIZE)` → `measure area` → `attribwrangle2`: **`s@name` = `small` (1–9 m²) / `medium` (9–39) / `large`
   (≥40) / `unassigned`**, `Cd` red/green/blue (G "area thresholds → class groups") → `sort1 primsort seed` +
   `SmallGrps` grouprange 1-of-3 offset 3 → those subdivided once more → `ExtraSmall`; others `Small`; `Medium`,
   `Large` → collapse every piece to its centroid (`transform11 scale 0`, `fuse10`) → class attributes deleted
   (`name`, `area`, `SubDiv`, `Cd`) → `sort2 ptsort seed` → four outputs: 0 ExtraSmall, 1 Small, 2 Medium, 3 Large.
3. **Pick and place.** Root `grouprange1` on output 0: **1 of 7, offset 4** → `attribrandomize1 pscale` (min 0.3,
   `seed 2761`) → for each point `copytopoints1` ← `AntennaGenerator1`; output 3 (Large) → every point
   `copytopoints2` ← `WaterTankGenerator1`. Merge → `attribdelete height width` → `groupdelete *` → `output0`.

## 3. Placement and proportions
Measured: zone sizes (`Width`, `Depth`, `area`), centroids. Typed: inset 3 m, brick 3 × 5 m, divides 1 and 10 m,
class thresholds (on the wrangle's spares), 1-of-7 / 1-of-3 picks, pscale 0.3–1. Randomness: `rand($PT)` unseeded,
`sort … seed 0`, `attribrandomize seed 2761` — none promoted (B14 counter). Props are **not sized to their zone**:
`Width`/`Depth` are computed and then deleted; the nested generators run at their defaults (E2 not applied).
No orientation: copies use the default frame (point `N` from `normal1` is up) — props are never turned to face an
edge or aligned to the roof's long axis.

## 4. Fragility
- R3 `divide1` (3, 5), `divide2` (1), `divide_DefineLargeSize` (10) — **real**: the zoning grid is typed in metres.
- R1 `ProcessPoints/transform11 scale 0` — false positive (collapse).
- Dead (checker agrees): `BorderIn1`, `BorderIn3`, `object_merge1`, `object_merge2`, `merge4 → color1 →
  transformbyattrib2 → RoofRemainsOut` (remains computed, never output); `ProcessPoints` outputs 1 (Small) and 2
  (Medium) are unused.
- `groupdelete1 *` at the end deletes AntennaGenerator's **only zone handles** (`RoofAntennaMetal`,
  `RoofAntennaGlow` are groups, not names — `studies/AntennaGenerator.md` §6): antennas leave with no zone.
- Depends on one exact name `RoofPlane` from the building; a building whose roof is named otherwise yields nothing.
- `magic` assumes quads; `Ngons` are removed before it, good.

## 5. Interface
None. Everything a user would set — clearance, zone sizes, thresholds, pick ratio, seed, which prop per class,
prop scale — is typed in the network.

## 6. Limits
Two prop types (antenna, water tank) hard-wired by nested HDA; Small and Medium zones unused; no rooftop
mechanicals, stair bulkheads, vents, skylights, signs or solar panels although the library has them
(RooftopMechanicals, StairwayTops, RoofVent, Skylight, SolarPanel, RoofTopSign); no exclusion masks (other props,
stair tops), no orientation, no per-zone sizing, no instancing output (geometry copies, no `unreal_instance`).

## 7. Cross-tool contract
(a) `AntennaGenerator1` (`AB::AntennaGenerator::3.0`) — no parms; `WaterTankGenerator1`
(`AB::WaterTankGenerator::2.0`) — no parms (`sepparm` only).
(b) Consumes `@name=RoofPlane` (stamped by DowntownBuilding and DestructionBuilding
`Classical/ProcessRoofs/attribcreate5`; `RoofPlane` also appears in SkyscraperGenerator, FuturisticBuildings,
ApartmentRow, VictorianHouses, CityGenerator networks); own `@name=small|medium|large`, groups `square`, `border`,
`Ngons`, `SmallGrps`, `ExtraSmall`, `Small`, `Medium`, `Large`; attributes `transform`, `SubDiv`, `area`, `Width`,
`Depth`, `width`, `height`.
(c) Emits WaterTank's `s@name` zones (`WatertankRoof`, `WatertankBody`, `WatertankBodySeams`, `Ladder`,
`MainWaterPipe` for Style One — `studies/WaterTankGenerator.md`), antennas with **no zone**, `pscale` on antenna
geometry *(inferred: copied point attrib)*.
(d) Renaming `RoofPlane` → `Roof` (the zone standard) in the buildings empties this tool unless `delete1` changes in
step. DowntownBuilding's `ProcessRoofs` contains a copy of steps 1–2 (`divide1` 3 × 5, `magic`, `SubDiv`,
`attribwrangle2` with the same 1/9/39/40 thresholds) and publishes the class points as its output 1 — two copies of
one recipe (A7 counter).

## 8. Compared with the decorating pattern (grammar F)
| F step | SidewalkProcessor / F | RooftopProcessor |
|---|---|---|
| 1 run/area → candidates | edges carved, length threshold, shrink 0.9, resample | **area**: inset clearance, brick-divide into zones, area classes — an *area-partition* variant F lacks |
| 2 facing | extrude run, keep ground row, `orient = lookat(N)` | **none** |
| 3 sparse pick | seeded sort + `grouprange` 1-of-N | `sort seed` + `grouprange` 1-of-7 (same idiom) + `attribrandomize pscale` |
| 4 area decoration | grid − boolean − mask → scatteralign | not used (zones replace scatter) |
| 5 asset choice as data | string array → `s@unreal_instance` | **nested HDA per class**, hard-wired; geometry copies |
| output | points (+ alembic caches) | geometry (props) only |

What RooftopProcessor adds to F: **partition an area into sized zones and map zone class → asset** (the right
model for roofs, plazas and courtyards, where size decides what fits). What it lacks that F has: orientation,
exposed spacing/seed, and asset choice as data. A generalised decorator (facade, roof, alley, plaza) would be:
surface → zones or runs → classes (size, orientation, adjacency) → per-class rule (asset list, density, clearance,
facing) → **points with `Width/Depth/orient/pscale` + `unreal_instance` and a Houdini instance path**, with the
building output untouched and the props as a second output.

## 9. Lessons
- Keep: zone-by-area classification and the centre/restore transform idiom.
- Expose clearance, zone sizes, thresholds, pick ratio and seed; author randomness with seeds (T6/B14).
- Size and orient each prop from its zone (`Width`/`Depth` are already there; drive the nested generator per point,
  E1/E2) and stop deleting the nested tools' zone groups.
- Emit points (instancing) as the primary product; consume the roof by a documented input contract (a group or the
  standard `Roof` zone) rather than one legacy name.
