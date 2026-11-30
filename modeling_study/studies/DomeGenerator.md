# Study: AB::DomeGenerator::1.0

Source `Sops/BuildingProps/AB.DomeGenerator.1.0.hda`, label "AB Domes". 543 nodes (includes the contents of an
**unlocked** nested `AB::FancyCurves::2.0`). Nested: `AB::FancyCurves::2.0` ×2. Description
`networks/DomeGenerator.md`; check `networks/DomeGenerator.check.md`: FAIL 4, REVIEW 55, INFO 48.

## 1. What it makes
A rooftop dome in three built styles, root `switch1` by `DomeStyle` (C2): input 0 `Renaissance` (menu label
"Venetian": ribbed dome on a drum, vertical rib trims, top trim ring, lantern cap), 1 `MiddleEastern` (bulbous
dome with stacked finial orbs/bands, optional colour pattern), 2 `OnionDome` (onion with optional 180°
twist and finial). Everything then passes `NormalizeTransform`: `transform1 s = (1/$SIZEX, ch("sx"),
1/$SIZEX)` → `transform2 scale = DomeBaseSize` (default 30 m, range 1–100) — **the finished dome is
normalised to unit width and scaled by one size parm**.

## 2. Interface
`DomeStyle` (Venetian / Middle Eastern / Onion / **Classical**), `DomeBaseSize`, Middle-East block
(`WidthAdjustment1`, `HeightAdjustment`, `AddDomePatterns`, `selectamount1/selecttotal1/selectoffset1` — a
grouprange "N of M" exposed directly, colours), Onion `TwistOn`. Venetian has only a label, no parms.
- **"Classical" (token 3) has no switch input** → clamps to Onion. Dead menu entry.
- No MaterialStyle / UV / pack block at all (older interface than the rest of BuildingProps).

## 3. Order of construction
- **Renaissance/CreateDomeWalls:** `circle1` (6-div NURBS, r = `DomeBaseSize*0.5`) → section stack
  `transform2..6` (ty 4, 4, 6, 10; scale 0.95, 0.2) → `skin1` = dome surface (`DomeNurbsUpperOut`, A2) and
  `skin2` = drum (`DomeLowerNurbsOut`). Drum panels: `facet1` → `primitive1` scale 0.7 per face → for-each
  piece inset/extrude chain (0.6, 0.2…) → `DomeWallLowerTrim`.
- **CreateVerticalDomeTrim:** the NURBS surfaces are carved **at breakpoints** (`carve1/2 onlybreakpoints`)
  to extract the isoparm ribs → `polyframe` → for-each piece **`sweep1`** with the FancyCurves profile
  (A1 with an A7 nested profile) → `VerticalTrimUpper`; drum ribs swept with `circle2` → `VerticalTrimLower`.
  **Candidate pattern "ribs = isoparms of the skinned surface"** — rib count follows the section circle's
  `divs` automatically.
- **CreateDomeTopTrim:** `carve3` v=1 (top isoparm) → sweep `FancyCurves1` (CurveStyle 3) → `DomeTopTrim`.
- **CreateDomeCapDetail:** `circle3 rad = bbox(DomeTopTrimOut, D_XSIZE)*.35`, `ty = bbox(..., D_YMAX)` (B1)
  → extrude chain → `DomeCapDetail`. `AssembleDome` merges the four `*Out` nulls (C1).
- **MiddleEastern:** `circle1` 66 divs → stack (`10`, `10+HeightAdjustment`, scale `1.6+WidthAdjustment1`,
  0.09) → skin → `Dome`; finial = more stacks (`transform7..26`, ratios 2.21/0.4/1.29/0.79) skinned into
  `TopDetailOrb_0n`/`TopDetailBand_0n` nulls → `DomeTopDetail`.
- **OnionDome:** `circle1` (r 20, 44 divs) with `grouprange1` every 3rd point scaled 0.85 (fluting) → stack →
  `skin1` → optional `twist1` (`bend` twist 180, `length = bbox(BaseDomeOut, D_YSIZE)`) → `carve1` top
  ring → finial centred at `centroid(TopCurveOut)` scaled `bbox(TopCurveOut, D_XSIZE)*0.46` (B1).

## 4. Hard-surface technique
Section stacking + skin everywhere (A2); ribs/trims as sweeps of nested moulding profiles along isoparms
(A1+A7); `texture rowcol` UVs on NURBS before convert; per-part `uvunwrap`/`uvflatten`, two `uvlayout`s in
`AssembleDome`. No bevels.

## 5. How it stays procedural
- **H1 `FancyCurves2/crown/crown_create_01/edit1` (Edit SOP with `.gdelta`) and H3 `cornice_01_create/BevPts1`
  — effectively dead here**: `FancyCurves2.CurveStyle = "1"` selects `ColumnsOut` only. They live inside the
  unlocked library copy, so they ship with the asset and would go live if `CurveStyle` changed.
- **H3 `col_curve_create1/subnet2/dissolve1 "p17-18 p35-36 p53-54"` — real and live** (CurveStyle 1 →
  `colStyle` default → `col_curve_create1`): edges dissolved by number on a 270-div circle.
- **R5 `FancyCurves2` unlocked (matchesdef=0) — real**: a library HDA edited in place; it no longer tracks
  `AB::FancyCurves` fixes. `FancyCurves1` is locked.
- R1 ×39 (Onion ty 10/20/26.54, MiddleEastern ty 0.2029/0.7526…, Renaissance ty 4/6/10) — **acceptable as
  a class for Onion/MiddleEastern**: the global normalise makes every typed value a proportion of the
  dome. **Not for Renaissance**: its radius is `DomeBaseSize*0.5` while the heights are absolute, so after
  normalising, a bigger `DomeBaseSize` gives a flatter dome (inferred from the expressions; not cooked).
- R2 hand-drawn Curve SOP coords (`crown_create_01/curve1..3`, `base_molding_create_2/curve1`) — dead here (not
  the selected CurveStyle), but they are frozen profiles.
- R7 `transform11/12 group 1/2`, `BevPts2 "1 2"`, `copytopoints targetgroup 2/5` — inside the dead FancyCurves
  branches. R9 `fuse2 tol3d` → missing parm (dead branch).
- **Malformed expressions:** `CreateDomeWalls/primitive1 s[2] = ch("sx")0000000000000002` and
  `FancyCurves2/cornice/cornice_01_create/transform12 tx = ch("../../../MainCurveAjust2")0000000000000001` (dead branch) — a value pasted onto an
  expression (inferred: expression error or wrong value; not cooked).

## 6. Output contract
`s@name`: Renaissance **`DomeWallLower`, `DomeWallUpper`, `DomeWallLowerTrim`, `VerticalTrimLower`,
`VerticalTrimUpper`, `DomeTopTrim`, `DomeCapDetail`**; MiddleEastern **`Dome`, `DomeTopDetail`**; **OnionDome
stamps no `s@name`** (grep of `/OnionDome`). `Cd` only in MiddleEastern (`@name=Dome`/`@name=DomeTopDetail`
colours; pattern prims `0 0.5 1`). No material, no pack, no groups cleanup at root.

## 7. Idioms
**Normalise the finished asset, then scale by one parm** · **ribs from surface isoparms (carve at
breakpoints)** · **sweep a nested moulding profile along ribs** · **finial sized by bbox of the ring it sits on**
· **every-Nth-point scale for fluting** · **bend-twist length from bbox**.

## 8. Weak spots
Dead "Classical" entry; unlocked FancyCurves with an Edit SOP and drawn curves; Onion unnamed; Renaissance
proportions drift with size; malformed expressions; no material/UV/pack interface.

## 9. Cross-tool contract
(a) Nested: `FancyCurves2` (UNLOCKED) — drives `CurveStyle "1"`, `planeSet "0"`, `divs5 100`, `scale6 2`
(all typed); `FancyCurves1` (locked) — `CurveStyle "3"`, `planeSet "2"`, `LowerFaceDepth 1.9`. No top-level parm
reaches either. (b) Consumes: `@name=Dome`, `@name=DomeTopDetail` (MiddleEastern color/delete), group names
`piece0..piece13` (FancyCurves `col_curve_create1/delete3..10`, from an upstream split — inferred), `extrudeFront`,
`grouprange1`. (c) Emits the 9 `s@name` above; `Cd`; none of them in the zone standard's Group A except
`DomeCapDetail` (ruled SHADING).

## 10. Lessons for a new tool in Jordan's style
- Sketch in any convenient units, then normalise once and scale by a single real-world parm — but only if
  every dimension is inside the normalised space (Renaissance mixes a parm radius with typed heights).
- Take ribs and trims from the surface's own isoparms so counts follow the profile divisions.
- Nest library profiles locked; if a variant is needed, add a parm to the library, do not unlock it.
- Every style must stamp `s@name`.
