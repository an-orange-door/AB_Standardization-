# Study: AB::SignPlate::1.0 + AB::SignLibrary::1.0

Sources: `networks/SignPlate.md`, `networks/SignLibrary.md`, checks `networks/SignPlate.check.md`,
`networks/SignLibrary.check.md` (both 0 FAIL, 0 REVIEW). Files `Sops/Signs/AB.SignPlate.1.0.hda` (19 nodes),
`Sops/Signs/AB.SignLibrary.1.0.hda` (23 nodes incl. its matnet). Both rebuilt 2026-08-14 by the
standardization campaign (`scripts/build_signplate.py`, `build_signlibrary.py`), so they show the **target
style** the library is being moved toward, written with Jordan rather than by him alone. Treat them as the
reference implementation of the grammar, not as evidence of his older habits.

## 1. What it makes
A single road-sign plate: flat profile → extruded plate of `Thickness` (default 0.012; SignLibrary 0.004)
with a 0.001 rim chamfer and rounded corners. Size is **exactly `Width` × `Width/Aspect`**. SignLibrary picks
one of 1,383 signs by code from `$ASSETBASH/config/signs_library.csv` and drives SignPlate from that row:
width per **MUTCD size class** (`SizeClass` menu minimum / conventional / expressway / freeway / oversized
selects a `width_<class>` column — see `ReadLibrary` Python), aspect, shape and the UV content window.

## 2. Interface
- SignPlate: one folder `Sign Plate`; `Shape` menu (Rectangle, Circle, Ellipse, Diamond, Triangle, Octagon,
  Traced); `Width` 0.76 (range 0.05–6), `Aspect`, `Thickness`, `CornerRadius`, `CornerDivs`, `ChamferSize`;
  collapsible `UV Window` (UMin..VMax), `Identity` (SignCode, SignName, TexturePath, TracedFile, MatFront/Back)
  and **`Derived (driven by Shape)`**: `ProfileBranch`, `ShapeDivs`, `ShapeRotate` are interface parms whose
  **defaults are hscript expressions on `Shape`** (`if(ch("Shape")==3, 4, ...)`). Derived values are visible
  but not meant to be set.
- SignLibrary: filters `SetFilter`, `ShapeFilter`, `HideDecals`, `SizeClass`; `Sign` is a **scripted menu**
  (Python reads the CSV and filters); a collapsible `Resolved` folder echoes what was read (`InfoName`,
  `InfoWarning` …) via `details("./ReadLibrary", ...)` default expressions — a read-only status panel.
- PascalCase parm names throughout; labels with spaces.

## 3. Order of construction (SignPlate)
`NGonProfile` (circle, poly, divs = `ShapeDivs`, rz = `ShapeRotate`) → `ReverseNGon`; `RectProfile` (grid
`xy`, rows/cols 2); `TracedProfile` (File SOP, `chs("../TracedFile")`) → `SwitchProfile` (`ProfileBranch`)
→ **`NormaliseProfile`** (xform, `s = 1/bbox(D_XSIZE)`, `1/bbox(D_YSIZE)`) → `RoundCorners`
(polybevel points, offset = `CornerRadius/Width` because the profile is unit-size here) → `BevelSwitch`
(skips Circle/Ellipse/Octagon) → **`FitToAspect`** (xform, `s = Width/bbox`, `Width/Aspect/bbox`)
→ `ExtrudePlate` (polyextrude, `dist = -Thickness`, front/back/side groups with both toggles)
→ `EdgeBev1` (groupcreate **edges by dihedral angle 88–91°**) → `ChamferEdges` → `ChamferSwitch`
→ `UnwrapSides` → `SetFrontUVs` (vertex wrangle: `fit()` the front face bbox into the UV window)
→ `SetZoneNames` → `StampIdentity` → `OUT_SIGNPLATE` → `output0`.
Why this order: normalise to unit size *before* bevelling so one corner-radius ratio works for every shape;
fit to final size *after* bevelling so the bbox is exact (the downstream StreetSign height solve reads
it — `bbox("../SignIn", D_YSIZE)`).

## 4. Hard-surface technique
Profile → normalise → round corners → fit → extrude → micro-chamfer selected **by angle, not by number**.
Six shapes from one circle at different division counts. Front-face UVs by `fit()` to a measured window
of the untouched texture (no re-export). Extrusion distance negated so the front stays at z=0 facing +Z.

## 5. How it stays procedural
Every value is an interface parm or derived from one; the only literals are structural (grid 2×2, the
88–91° window, the 1e-6 division guards). The checker finds nothing. Traced profiles come from disk via a
File SOP, so the hand-authored part (a traced outline) lives **outside** the network as data.
SignLibrary carries the Traced fallback: a missing traced file switches to a Rectangle and says so in
`InfoWarning` rather than emitting nothing.

## 6. Output contract
`s@name` = `SignFront` (1 prim, artwork) / `SignBack` (everything else); `s@shop_materialpath` only when
`MatFront`/`MatBack` set; detail attribs `sign_code`, `sign_name`, `sign_shape`, `sign_texture`,
`sign_aspect`, `sign_width`; front normal +Z at z=0. Not packed. Groups `__front/__back/__side` and
`EdgeBev1` stay on the output (double-underscore = internal).

## 7. Idioms
**Normalise-then-fit** (xform with `1/bbox` then `Width/bbox`) · **derived parms with expression defaults** ·
**switch-out-below-zero** (`ch("../CornerRadius") > 0 && ...` as a Switch input) · **edge selection by
dihedral angle** · **group named after its node** (`opname(".")`) · **OUT_ null before output0** ·
**data row → detail attribs → `detail()` expressions** (SignLibrary `ReadLibrary` Python SOP).

## 8. Weak spots
- SignLibrary's `ReadLibrary` is a Python SOP doing file I/O on every cook; fine for one sign, untested at
  thousands of instances (inference).
- `SignBack` lumps back, sides and chamfer into one zone — deliberate (galvanised), but it means sides
  cannot be shaded separately.
- SignLibrary's matnet builds Mantra/Karma `principledshader::2.0` + a custom retro-reflective
  `materialbuilder` (`FacingDot → pow(retrofalloff) × luminance`) — not MaterialX; differs from the
  library-wide `MaterialStyle` contract (no `MaterialStyle` parm here).
