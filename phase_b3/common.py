"""common.py -- shared by the Phase B3 scripts (hython only)."""
import hou, os, hashlib, time
LIB = "U:/Git/AssetBashTools/Sops"
OLD_FILE, OLD = LIB + "/Buildings/AB.DowntownBuilding.3.6.hda", "AB::DowntownBuilding::3.6"
LIVE_FILE, NEW = LIB + "/Buildings/AB.DowntownBuilding.3.7.hda", "AB::DowntownBuilding::3.7"
# Build and test in STAGING. The library copy is replaced only by publish_37.py, which refuses while Houdini is open:
# on 2026-12-01 the library file was overwritten under Jordan's live session and Houdini crashed 2.5 minutes later.
NEW_FILE = "U:/AB_Standardization/phase_b3/staging/AB.DowntownBuilding.3.7.hda"
SKIP = ("/backup/", "/OLD/", "/_Archive/")

def install_library():
    n = 0
    for root, dirs, files in os.walk(LIB):
        r = root.replace("\\", "/") + "/"
        if any(s in r for s in SKIP): continue
        for f in sorted(files):
            if f.lower().endswith(".hda") and os.path.join(root, f).replace("\\", "/") != LIVE_FILE:      # 3.7 comes from staging
                try: hou.hda.installFile(os.path.join(root, f).replace("\\", "/")); n += 1
                except Exception: pass
    if os.path.exists(NEW_FILE): hou.hda.installFile(NEW_FILE)
    return n

def signature(geo):
    """counts, bounds, per-zone prim counts, attribute names, position checksum"""
    if geo is None:                      # an output with nothing wired to it for this parameter set
        return {"none": True, "pts": 0}
    names = {}
    if geo.findPrimAttrib("name"):
        for v in geo.primStringAttribValues("name"): names[v] = names.get(v, 0) + 1
    P = geo.pointFloatAttribValues("P")
    h = hashlib.md5()
    for t in sorted((round(P[i], 3), round(P[i + 1], 3), round(P[i + 2], 3)) for i in range(0, len(P), 3)): h.update(repr(t).encode())
    bb = geo.boundingBox() if len(P) else None
    return {"pts": len(P) // 3, "prims": geo.intrinsicValue("primitivecount"),
            "bbox": [round(x, 3) for x in (list(bb.minvec()) + list(bb.maxvec()))] if bb else None,
            "zones": dict(sorted(names.items())), "hash": h.hexdigest(),
            "attrs": [sorted(a.name() for a in geo.pointAttribs()), sorted(a.name() for a in geo.primAttribs()),
                      sorted(a.name() for a in geo.vertexAttribs()), sorted(g.name() for g in geo.primGroups())]}
