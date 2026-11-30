# Study (short): AB::VisTools::1.0 ("AB Vis Tools")

Source `Sops/Utilities/AB.VisTools.1.0.hda` (17 nodes). Network `networks/VisTools.md`; check 4 FAIL live, 1 REVIEW.
Pass 2, group D.

**What it does.** Builds a coloured axis **gnomon** for viewport visualisation: a unit `box1` with faces `4-5`
extruded 3 (`polyextrude1`), coloured green, then faces `0-3` extruded by the same distance (`polyextrude2`,
elements) → face groups `group1` (`10 12 14-17 22-25`, blue) and `group2` (`11 13 18-21 26-29`, red) → `switch1`
**constant 0** (an alternative `tube1` cone is unused) → unit-normalise (`1/max(bbox)`) → `fuse1` → `uvunwrap1` →
`normal1` → `transform2 scale 3.4` → `GNOMON_OUT` (display flag; no `output0`).

**Procedural?** **H3 ×4 — real but contained**: every axis is selected by literal face numbers of a fixed box; they
hold only while `box1`'s topology (default `divrate 4`) never changes. A derived version would group by normal
direction (`groupnormal` with `dir` = X/Y/Z), which is how Jordan picks faces elsewhere (D1-style). R1 `scale 3.4`
typed.

**Interface.** **No promoted parameters** (size, colours, arm length).

**Contract.** Consumes nothing. Emits a polygon gnomon with prim `Cd` (R/G/B arms), `uv`, `N`, groups `group1`,
`group2` (not deleted); no `s@name`. Possibly the source of HudMaker's gnomons (inference).
