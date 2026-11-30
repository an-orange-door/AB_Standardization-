# Study (short): AB::PhylotaxisScatter::1.0 ("AB Phylotaxis Scatter")

Source `Sops/Scatters/AB..PhylotaxisScatter.1.0.hda` (**double dot in the file name**; 3 nodes). Network
`networks/PhylotaxisScatter.md`; check clean. Pass 2, group D.

**What it does.** A Detail wrangle (`attribwrangle1`, input from an unwired `in_geo` null — the HDA input is not
used) that writes `count` points in a sunflower spiral on the XZ plane: `radius = bound * pow(n/count, rad_fall)`
with `bound = 10` typed, `theta += golden_angle`. Points only (`addpoint`).

**Bugs (read from the code).**
- `float tau = 2.0 * 6.28318530718; // 2.0 * pi` — the value is **4π**, not 2π as the comment says.
- `float phi = (1.0 * sqrt(5.0)) / 2.0;` — gives 1.118; the golden ratio is `(1.0 + sqrt(5.0)) / 2.0` = 1.618.
- Together `golden_angle = (2 - phi) * tau` = 0.882 × 4π ≈ 11.08 rad instead of ≈ 2.40 rad (137.5°). The output is
  still a spiral but not true phyllotaxis (arithmetic from the code, not cooked). FlowerDesigner/FlowerGenerator use
  the correct 137.5° constant.

**Interface.** `rad_fall` (0.34), `count` (2652). Missing: radius (`bound`), plane, seed is not needed.

**Contract.** Consumes nothing (input ignored). Emits points (`P` only); no `s@name`. Not nested.
