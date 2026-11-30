# Study: AB::GraphicSigns::2.0

Source `Sops/Signs/AB.GraphicSigns.2.0.hda`, 143 nodes; root 19 with stage subnets `create_sign_base` (9),
`create_graphics_base` (22), `create_streetlight_base` (22), `assemble_sign` (8 + nested
`create_info_graphics`/`create_street_light` and their `top_info_create*` subnets), `write_fbx`, `write_abc`.
Description `networks/GraphicSigns.md`; check `networks/GraphicSigns.check.md`: FAIL 0, REVIEW 3 (all
dead), INFO 7. Pass 2, group C.

## 1. What it makes
A flat wayfinding / info-graphic panel: a rectangle of `main_sign_width*` x `main_sign_height*` (per type),
extruded `main_sign_depth1` (0.05 m), with an inset frame border and horizontal colour bands (top header,
top info, mid header, mid info, footer), plus "info lines" — rows of thin raised bars in the top and mid
bands. Four `sign_type`s: Info Graphics (1 x 3 m), Street Light (1 x 0.5 m), Roof (1 x 2 m), Store Front
(10 x 1 m; menu token is the empty string `""`).

## 2. Interface
`sign_type` selects one of four grids (`switch1` over `grid2..5`, each sized by its own
`main_sign_widthN`/`heightN` pair shown by `hidewhen`) — **variant parms by suffix number** rather than one
width/height pair. Then depth, `bev_corners`, `add_frame_border`, `frame_border_thickness`, `frame_color`,
`final_scale_adjust`; folder "Info Graphics Options" with `info_graphic_style` (Lines/Shapes/Custom) and Lines
margins, line count/size, corner rounding (`offset`/`filletshape`/`divisions` — bare Houdini names), five
band colours. **Dead parms** (no reader in the network): `info_graphic_style`, `add_info_graphics`, the
whole "Shapes" and "Custom" folders (`newparameter`, `newparameter2` images), and the empty "Street Light
Sign" folder. `sign_type` 2 and 3 have no own graphics branch: `assemble_sign/switch6` has two inputs, so
types 2–3 clamp to input 1 (inference from Switch semantics).

## 3. Order of construction
`switch1` (grid by type) → `create_sign_base`: `null1` → optional `polybevel1` (corner points, 0.253,
round, 20 div, `bev_corners`, C3) → `transform1 ry 180` → `polyextrude4` (`main_sign_depth1`, front/back/side
groups) → optional `polyextrude6` (inset `frame_border_thickness` on `extrudeFront`, C3) → `polyextrude5`
(`dist -0.02` recess) → `SIGN_BASE_OUT`.
`create_graphics_base`: `object_merge1` (`../../SIGN_BASE_OUT`) → keep `extrudeFront` → **knife bands**:
`knife1` above y 1.2 → `sign_top_header`; `knife2/3` 0.3..1.2 → `sign_top_info`; `knife6/7` 0..0.3 →
`sign_mid_header`; `knife8/9` −1.2..0 → `sign_mid_infro` (sic); `knife10` below −1.2 → `sign_footer`; each
group named by `opname` (C4) and coloured by its colour parm → `merge6` → `SIGN_GRAPHICS_BASE`.
`assemble_sign`: base minus `extrudeFront` (frame/sides, `color10` = `frame_color`) + `switch6` (by
`sign_type`) of `create_info_graphics` / `create_street_light`: each object-merges `SIGN_GRAPHICS_BASE`,
keeps `sign_top_info` (and `sign_mid_infro`) and runs `top_info_create`: `convert1` to NURBS surface →
`carve1` with the four margin parms as **u/v domain fractions** (B3 in 2D) → `convert2` (`divu =
num_of_lines_top - 1`) → `facet1` → `primitive1` (scale Y `top_line_size` about centroid — segment-and-shrink
in 2D) → optional `polybevel2` → `polyextrude1` (0.01) → `color1`. Optional top/bottom via `switch4/5`.
Root: `transform1` (`scale = final_scale_adjust`) → `output0` → `OUT`.

## 4. Hard-surface technique
Panel = grid → extrude → inset → recess (A3 without normalisation). Bands = **knife pair per band** (the
knife-band pattern, see HayBale) with each band a named group. Info lines = **carve a surface by domain
fractions → convert with divisions → shrink each strip about its centroid** — candidate pattern "parametric
rows by carve + convert divisions + shrink".

## 5. How it stays procedural / findings
No hand edits. Checker items are all dead: R1 `transform5 scale 100` and R9 `RFX_city_sign__execute*` on
`write_fbx`/`write_abc` (a cache-out side branch of `../OUT`; node names `RFX_water_tank_` copied from
another tool) — real clutter, harmless to the output. Not flagged but real: **knife origins are absolute**
(`1.2`, `0.3`, `0`, `-1.2`) on a sign whose height is a parm — band boundaries fall outside a 1 m or 0.5 m
sign, so the bands are only right for the 3 m Info Graphics default (inference from the values). They should
be fractions of `bbox(D_YSIZE)` (B1/B7). `knife6 origin` reads `ch("../knife3/originy")9999999999999999`
(looks like an extractor concatenation artefact, as in SmallBridge).
The street-light branch duplicates the info branch verbatim (both read `SIGN_GRAPHICS_BASE`);
`create_streetlight_base` (22 nodes) is an unconsumed copy of `create_graphics_base`.

## 6. Output contract
Vertex/prim `Cd` per band (`color` `class 3`), groups `sign_top_header`, `sign_top_info`, `sign_mid_header`,
`sign_mid_infro`, `sign_footer`, `extrudeFront` etc. survive (no `groupdelete`). **No `s@name`, no
material, no UVs** (no uv node in the census). `final_scale_adjust` scales the whole result.

## 7. Idioms
**Stage subnets with `*_OUT`/`SIGN_*` nulls + relative object merges (C1)** · **knife-pair bands as named
groups** · **carve-by-margins + convert divisions = rows** · **toggle switch-arounds (C3)** · **cache-out ROP
subnets beside the output**.

## 8. Weak spots
Typed band heights; four width/height pairs instead of one; half the menu entries do nothing; duplicate
street-light branches; Cd-only look (no zones, no UVs — cannot take SignLibrary artwork).

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes only its own groups (`extrudeFront`, `sign_top_info`, `sign_mid_infro`).
(c) Emits mesh with `Cd` and band groups; no `s@name`. Not nested by RoadSimpleGenerator or CityGenerator
(no `AB::GraphicSigns` instance found in their nested-type lists — see those studies).

## 10. Lessons for a new tool in Jordan's style
- Express band boundaries as fractions of the measured panel height (B1/B7), not absolute knife origins.
- One width/height pair plus a preset menu beats one pair per type; menus must not list unbuilt types.
- Name band zones with `s@name` (`SignFront`, `SignFrame`...) and let `AB::SignPlate`'s UV window take art.
- Keep the carve-margins-then-divide trick for any "rows of lines" detail (text placeholders, louvres).
