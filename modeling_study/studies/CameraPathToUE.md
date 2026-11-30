# Study (short): AB::Object/CameraPathToUE::1.0 ("AB Camera to Unreal")

Source `Obj/Utilities/AB.CameraPathToUE.1.0.hda` (34 nodes). Network `networks/CameraPathToUE.md`; check 0 FAIL, 5
R8 (all marked dead). Pass 2, group D.

**What it does.** Animates a camera along a user curve and exports it to Unreal as FBX. `CurveInput` (oppath,
default `../../../DS_Road/MainRoadCurveOut1` — a road-curve null from a specific scene) is object-merged into
`CameraCurve/CamPath`; `cameraAnim/cam1` follows it through a CHOP constraint network
(`constraints/getworldspace` → `path`), `cameraExport/chopnet1` (`object1` → `vopchop1` multiply by constant `100`
— m→cm for Unreal → `export1` to `camExport` `t[xyz] r[xyz]`), and `rop/_CamPath` (`filmboxfbx`) writes
`$JOB/UnrealData/$OS.fbx` when `execute` is pressed. Interface: stock object Transform/Subnet folders plus
`CurveInput`, `startnode` (default `/obj/UT_CameraPathToUE1/cameraExport/camExport` — absolute, tied to an instance
name), `execute`, `trange`, `f`, `take`, `sopoutput`.

**Procedural?** No hand edits. R8 ×5 stored `.chop` payloads — cooked caches of procedural CHOPs, and **false-dead**:
the export chain is driven by the ROP and CHOP export, not by SOP output wiring (same checker gap as HudMaker and
LightningMaker). Real issues: the two path defaults (`CurveInput` scene-specific; `startnode` absolute instance
path — R4-class, not flagged because it is in the DialogScript default).

**Contract.** Consumes a curve object by path (any polyline/NURBS). Emits an FBX camera file; no geometry contract.
Unit conversion to centimetres happens in CHOPs (×100), consistent with RocksArched/Crystal doing it at export.

**Lesson.** Put the m→cm conversion only at the export edge (here it is) and default paths to relative/empty.
