# Study (short): AB::UnrealTerrainWrite::1.0 ("AB Terrain Write")

Source `Sops/Utilities/AB.UnrealTerrainWrite.1.0.hda` (2 nodes). Network `networks/UnrealTerrainWrite.md`; check
clean. Pass 2, group D.

**What it does.** A one-ROP wrapper: `rop_geometry1` ← input `(0)`, `execute` promoted as "Save to Disk",
`sopoutput` default `$JOB/bgeo/$OS.$F.bgeo.sc`. Despite the name it writes Houdini `.bgeo.sc`, not an Unreal
heightmap/landscape format; nothing converts heightfields (no `heightfield_output` etc.). Inferred purpose: cache a
terrain for a Houdini Engine/Unreal pipeline step that reads bgeo.

**Procedural?** Clean; `$JOB` path variable (H6-compliant). No validation of the input (memory
`houdini-unreal-landscape-export`: Unreal landscape sizes must be 8129/4033/2017/1009/505 — this tool does not check).

**Interface.** `execute`, `sopoutput`. Missing: frame range, format choice, landscape-size check.

**Contract.** Consumes any geometry. Emits a file; the node's own output is empty (ROP SOP passes nothing — inferred).
