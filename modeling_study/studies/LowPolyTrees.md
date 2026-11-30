# Study: AB::LowPolyTrees::2.0 ("AB Low Poly Trees")

Source `Sops/Natural/AB.LowPolyTrees.2.0.hda` (136 nodes, root 38). Description `networks/LowPolyTrees.md`;
check `networks/LowPolyTrees.check.md` (1 FAIL live — Labs; 7 REVIEW). Pass 2, group D.

## 1. What it makes
A stylised low-poly tree (conifer-like stacked canopy) of about 7–8 m: a skinned trunk and a canopy skinned
through a stack of noised rings, vertex-coloured by ramps, with optional baked ambient occlusion into `Cd`.

## 2. Construction (A2 — section stacking + skin, applied to an organic form)
- **Section:** one NURBS `circle1` (radius 0.4, `divs = main_div`).
- **Trunk:** `transform9` (`scale`) → `pointvop3` noise (Noise 01: `ns_1_mult*`, freq/offset/amp/rough) and
  `transform1` (`ty 4`, `scale2`) → `pointvop4` noise (Noise 02) → `merge1` → `skin2` → poly (`divu 2 divv 5`)
  → UV → `pointvop5` colour from `trck_clr` ramp over `uv`.
- **Canopy:** the top trunk ring is reused: `transform2` (`scale3`) → `grouprange1` every other point →
  `transform3` scales that group 1.24 (star-shaped ring) → `pointvop1` noise (Noise 03) → `null1` → stacked copies
  `transform4` (`ty 3.4`, `scale4`), `transform5` (`ty 0.3`, `scale5`) + `pointvop2` noise, `transform6`
  (`ty 3.6`, `scale6`), `transform7` (`ty 0.4`, `scale 2.48`) + `pointvop7`, `transform8` (`ty 7`, `scale 0` —
  the tip collapses to a point) → `merge9` (7 sections) → `skin4` → poly → `pointvop6` colour from `tree_clr`.
- **Finish:** `merge5` → `attribvop2` colour noise → `uvunwrap1` → `normal1` (cusp 0, faceted look) → optional
  `sop_calculate_occlusion1` (**`labs::calculate_occlusion`**) multiplied into colour (`ao_on`) → `TREE_OUT`
  (display flag; no `output0`).

## 3. Placement, proportions, randomness
Ring heights are **absolute** (`ty 4, 3.4, 0.3, 3.6, 0.4, 7`) while ring sizes are parms (`scale..scale6`) — the
silhouette's vertical rhythm cannot change, only its widths. Each ring's chained transform makes heights
cumulative (inferred: total height ≈ 4 + 3.4 + 0.3 + 3.6 + 0.4 + 7 from the stack). Noise offsets act as seeds; no
seed parm.

## 4. Procedural? (checker judged)
- **H5 `labs::calculate_occlusion` — real release blocker** (live when `ao_on`; Labs dependency on the path even
  when off, since the node must load).
- R1 ×7 typed heights and `scale 1.24`, `2.48`, `scale 0` — **real** for the `ty` values (should be a height parm
  with ratios, B7); `scale 0` on the tip is an idiom (collapse to apex) — acceptable.
- **Dead parms:** `amount`, `lBound`, `hBound` (read nowhere; inferred leftovers of a removed bend).
- No hand edits.

## 5. Interface
Folders Creation / Noises / Colors. Six parms all labelled **"Uniform Scale"** (`scale`..`scale6`) — the user
cannot tell which ring each controls. Noise parms well namespaced (`ns_1_*`, `ns_2_*`, `ns_3_*`) — a good prefix
habit (F). Ramps `trck_clr` (typo for trunk), `tree_clr`; `ao_on`.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** polygon tree with point `Cd`, `uv`, vertex `N`. **No `s@name`** (trunk and canopy are not named
  zones), no material. Not nested by any extracted tool.

## 7. Lessons for building a new tool in Jordan's style
1. A2 section stacking works for organic stylised forms: one ring, transformed and noised per level, skinned.
2. Put levels in a list (height ratio + width per level, or a ramp over normalised height) instead of six
   unnamed `scale` parms and typed `ty`s.
3. Name the zones (`Trunk`, `Canopy`) before colour so material tools can bind them.
4. Replace Labs occlusion with stock `mask by feature`/ray-based AO or drop it.
