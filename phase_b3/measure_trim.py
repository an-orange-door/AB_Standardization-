"""measure_trim.py -- per shape: do the mouldings face outward, and do they carry stray colour with Use Color off?"""
import hou, sys
sys.path.insert(0, "U:/AB_Standardization/phase_b3")
from common import *
install_library()
g = hou.node("/obj").createNode("geo", "m")
def inside(q, P):
    c = False
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        if (a[2] > q[2]) != (b[2] > q[2]) and a[0] + (q[2] - a[2]) * (b[0] - a[0]) / (b[2] - a[2]) > q[0]: c = not c
    return c
def facing(geo, zone, outline=None):
    """share of a zone's area whose normal points the way Houdini shades as the front: compare the stored winding normal
    with the direction away from the nearest wall. Uses N from the prim winding."""
    tot = out = 0.0
    bb = geo.boundingBox(); C = bb.center()
    for p in geo.prims():
        if p.attribValue("name") != zone: continue
        if hasattr(p, "normal"):
            c = hou.Vector3(0, 0, 0)
            for v in p.vertices(): c += v.point().position()
            samples = [(p.normal(), c / len(p.vertices()), p.intrinsicValue("measuredarea"))]
        else:                                     # a NURBS / mesh surface: sample it
            samples = [(p.normalAt(u / 16.0, v / 6.0), p.positionAt(u / 16.0, v / 6.0), 1.0) for u in range(1, 16) for v in range(1, 6)]
        for n, c, a in samples:
            if abs(n[1]) > 0.7: continue          # top / bottom faces of the moulding
            h = hou.Vector3(n[0], 0, n[2]).normalized()
            # a moulding hangs on the wall: step back to the wall side and forward to the street side of the face
            fwd, back = inside(c + h * 0.02, outline), inside(c - h * 0.02, outline)
            if fwd == back:                        # both sides the same: the face is not at the outline; use the nearer test
                fwd, back = inside(c + h * 2.0, outline), inside(c - h * 2.0, outline)
                if fwd == back: continue
            tot += a; out += a * (1 if (back and not fwd) else 0)
    return round(out / tot, 3) if tot else None
shapes = sys.argv[1:] or ["0", "1", "2", "3", "4"]
for shp in shapes:
    n = g.createNode(NEW); n.parm("BuildingShape").set(int(shp)); n.parm("NumOfFloor").set(1); n.parm("UseColor").set(0)
    for k in ("BuildingWidth", "BuildingDepth"): n.parm(k).set(30 if k == "BuildingWidth" else 24)
    try: geo = n.geometry()
    except Exception as e: print(shp, "EXC", str(e)[-200:]); continue
    if geo is None: print(shp, "no geometry", str(n.errors())[-300:]); continue
    tl = n.node("CreateBldBase/BuildingTrimLineOut").geometry()
    pts = [v.point().position() for v in tl.prims()[0].vertices()]
    a2 = sum(pts[i][0] * pts[(i + 1) % len(pts)][2] - pts[(i + 1) % len(pts)][0] * pts[i][2] for i in range(len(pts)))
    cds = {}
    for z in ("BuildingTrim", "TF_Cornice"):
        vals = set()
        for p in geo.prims():
            if p.attribValue("name") != z: continue
            v = p.vertices()[0]
            if geo.findVertexAttrib("Cd"): vals.add(("vtx",) + tuple(round(c, 2) for c in v.attribValue("Cd")))
            if geo.findPrimAttrib("Cd"): vals.add(("prim",) + tuple(round(c, 2) for c in p.attribValue("Cd")))
            if geo.findPointAttrib("Cd"): vals.add(("pt",) + tuple(round(c, 2) for c in v.point().attribValue("Cd")))
        cds[z] = sorted(vals)[:5]
    print(f"shape {shp} {n.parm('BuildingShape').menuLabels()[int(shp)]:13s} trim line: {tl.prims()[0].type().name()} {len(pts)} pts area2 {a2:+.0f} attrs {[a.name() for a in tl.pointAttribs()]}{[a.name() for a in tl.primAttribs()]}{[a.name() for a in tl.vertexAttribs()]}"
          f" | prim types {sorted({(p.attribValue('name'), p.type().name()) for p in geo.prims() if p.attribValue('name') in ('TF_Cornice', 'BuildingTrim')})} outward share: cornice {facing(geo, 'TF_Cornice', pts)} trim {facing(geo, 'BuildingTrim', pts)} | Cd classes {[c for c in ('point','prim','vertex') if getattr(geo, 'find' + c.capitalize() + 'Attrib')('Cd')]} cornice {cds['TF_Cornice']} trim {cds['BuildingTrim']}")
    n.destroy()
n = g.createNode(NEW); n.syncDelayedDefinition()
fr = n.node("CreateBldBase/FootprintRound")
for c in fr.children(): print("  FootprintRound:", c.name(), c.type().name(), [i.name() for i in c.inputs()])
for i in range(len(fr.outputConnectors())):
    try:
        gg = fr.geometry(i); print("  out", i, len(gg.points()), "pts", [(p.type().name(), len(p.vertices()), p.intrinsicValue("closed")) for p in gg.prims()][:4], [a.name() for a in gg.primAttribs()], [x.name() for x in gg.primGroups()])
    except Exception as e: print("  out", i, "ERR", str(e)[:80])
