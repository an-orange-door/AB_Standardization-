# Study (short): AB::CameraFrustrum::1.0 (Obj/Utilities)

Source `Obj/Utilities/AB.CameraFrustrum.1.0.hda` (96 nodes). Network `networks/CameraFrustrum.md`; check clean (0
findings). Pass 2, group D. **Authorship:** listed by the lead as mostly another author's; the stock object
render-parameter folders and generic subnet names support that.

**What it does.** An object-level geometry HDA that draws a camera's view frustum as coloured lines, for layout
(e.g. LED-volume / set-extension planning — inferred). Parms: the full stock Geometry-object interface (Transform,
Material, Render with Mantra `vm_*` options, Misc) plus two designed parms: `camera` (oppath, default `../../cam1`)
and `color` (default red).

**Construction.** `camera_point1` (one Add point moved to the camera with `vtorigin("", chsop("camera"))` and an
up-vector point) → `camera_focus_properties1` (lines of length `focal/1000` and `aperture*0.5*0.001` read from the
camera, copied to the camera transform; point groups `start`, `x_end`, `y_end`, `end`) → three `delete` isolations
→ `camera_frustrum` subnet (inputs labelled `camera_pt`, `x_end`, `y_end`) builds the pyramid edges → `ends1 open`
→ `color1` from `color` → `OUT`. Units: focal and aperture in mm converted to metres by `/1000` (derived, B1).

**Procedural?** Clean: all geometry derived from the referenced camera's parameters. Fragility: the default
`../../cam1` assumes a camera named `cam1` two levels up; there is no check when the path is empty (inferred).

**Interface / contract.** No inputs; reads a camera object by path. Emits open polyline prims with point `Cd`; no
`s@name`. Not nested anywhere.

**Style note.** Object-level asset that keeps the whole stock render interface instead of a designed one —
differs from Jordan's SOP tools; not grammar material. Pattern worth keeping: derive guides from camera
intrinsics (`focal`, `aperture`) rather than hand-placed planes.
