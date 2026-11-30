"""No-hand-edits checker for extracted AssetBash networks (offline, hotl -X output).

    python check_procedural.py Tool [Tool ...]       latest extraction of each tool
    python check_procedural.py --all                 every expansion in the local cache
    python check_procedural.py <expanded dir>
    options: --quiet (summary line only)  --no-write

Writes networks/<Tool>.check.md and prints a one-line summary per tool.

Jordan's rule: "99% of the time I try to model only using nodes that require no human
intervention." Each rule below is a mechanical fingerprint of a hand edit. Severity:

  FAIL    a hand edit: the geometry depends on a human act that will not re-run when inputs change
  REVIEW  often legitimate, needs a human look (e.g. a typed transform that might be derived)
  INFO    worth knowing, not a fault

Rules (ids are stable; the grammar's rule list refers to them):
  H1 FAIL    stored .gdelta (geometry delta of an interactive edit), or hand-edit SOP types: edit, paint, attribpaint, sculpt, topobuild, drawcurve, comb,
             curvesculpt, polysplit (literal split locations), edgeflip/edgecollapse/dissolve
             with literal component lists are caught by H3
  H2 FAIL    frozen geometry: locked node (lock flag), node with saved geometry data files,
             stash SOP holding data
  H3 FAIL    literal point/prim/edge number lists in a group-type parm (blast/delete/group
             create/dissolve/polyextrude/...): "0 3 5-7", "p1-2", "12e13"
  H4 FAIL    Delete SOP in Pattern/Range mode with literal numbers
  H5 FAIL    non-AB, non-stock node types: Labs (labs::), qLib (*_ql, qLib::), AOD::, any
             namespace other than AB, or a bare type Houdini 22.0.368 does not ship
  H6 FAIL    absolute file paths in a value or expression (drive letter, UNC, /home, /Users,
             /mnt, /Volumes). $HIP/$JOB/$AB_TEX/$ASSETBASH/opdef:/oplib: are fine
  R1 REVIEW  transform (xform, copyxform, xformaxis) with hand-typed non-identity literal t/r/s/p/
             shear/scale. Rotations that are multiples of 90 are reported as INFO (orientation)
  R2 REVIEW  hand-placed geometry: Curve SOP with typed coords; Add SOP with literal point
             positions while sibling components are expressions (orphaned-literal fingerprint)
  R3 REVIEW  mixed literal/expression families on geometry-defining nodes (box/grid/tube/
             circle/line/add/divide/bound/sphere/platonic/torus): the MetalExtrusionMaker
             Square Tube bug fingerprint
  R4 REVIEW  absolute node paths (/obj/..., /out/..., /mat/..., /shop/..., /stage/..., /img/...)
  R5 REVIEW  nested HDA instance unlocked inside the asset (matchesdef=0) - edited in place
  R6 REVIEW  keyframed channel (more than one segment, or a key value) inside a modeling tool
  R7 REVIEW  one or two bare indices in a group parm ("0", "1 2"): deterministic only while the
             upstream topology is fixed (e.g. delete point 0 of a 2-point line). Longer lists,
             ranges and edge lists are H3
  R8 REVIEW  stored COP2/CHOP data inside the asset (cached raster/channel payload)
  R9 REVIEW  dangling channel reference: ch("../Parm") whose target parm does not exist on the
             asset interface or the referenced node - it silently evaluates to 0
  R10 REVIEW fused literal: digits glued to the end of an expression, e.g. ch("../x")0000000000000002
  R11 REVIEW sub-network with no Output node whose display flag is not on the end of its chain
             (the network returns the flagged node and bypasses whatever follows it)
  R12 REVIEW menu parm with more entries than the Switch it drives has inputs
  R14 REVIEW $JOB path (project-relative files do not ship with the asset)
  R15 REVIEW group by bounding box with typed size/centre (a hand selection in disguise)
  I1 INFO    Object Merge / File SOP sources (so the dependency web is visible)
  I2 INFO    interface parms that nothing in the network references

v002 (2026-11-30) changes, from the pass-2 study: reachability follows node references inside
expressions (bbox/centroid/point/detail/ch/chs/chsop/chop), backtick object-merge paths built from
opdigits/opname, and switches driven by ch() of another constant switch; empty 4-byte .gdelta files on
non-Edit nodes are ignored; kinefx:: and apex:: are stock SideFX; ramp keys named name_1pos resolve;
scale-0 collapse/flatten is INFO, not R1; Curve 2.0 nodes with stored stash geometry are H1; R9 also
covers chsop() and references to nodes that do not exist; R6 also covers $F/$T/@Frame/@Time.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hdaparse as hp  # noqa: E402

LOCAL = "C:/abtmp/mx"
EXTRACT = hp.STUDY + "/extract"
NETWORKS = hp.STUDY + "/networks"

HAND_TYPES = {"edit", "paint", "attribpaint", "sculpt", "topobuild", "drawcurve", "comb",
              "curvesculpt", "polysplit", "polysplit::2.0", "softpeak"}
GROUP_PARM = re.compile(r"^(group\d*|basegroup|srcgroup|dstgroup|pointgroup|primgroup|edgegroup|"
                        r"vertexgroup|targetgroup|sourcegroup|ingroup|inputgroup|groups|primgrp|"
                        r"ptgroup|splitgroup|bridgegroup|cuspgroup|extrudegroup|pointsgroup|"
                        r"primsgroup|groupa|groupb|agroup|bgroup|keepgroup|deletegroup|pattern|"
                        r"splitloc|edges|points|prims)$")
COMP_TOKEN = re.compile(r"^[!^]?(\d+(-\d+)?(:\d+)?|p\d+(-\d+)+|\d+e\d+|\d+v\d+|\d+\.\d+)$")
GEOM_DEF = {"box", "grid", "tube", "circle", "line", "add", "divide", "bound", "sphere", "platonic",
            "torus", "rectangle"}
XFORM_TYPES = {"xform", "copyxform", "xformaxis", "transform"}
XF_IDENT = {"t": 0, "r": 0, "s": 1, "shear": 0, "p": 0, "pr": 0, "scale": 1, "trans": 0, "rot": 0}
ABS_FILE = re.compile(r"(?<![\w$])([A-Za-z]:(?:/|\\(?![nt\"]))[^\s\"']+|\\\\[A-Za-z0-9_.-]+\\[^\s\"']*|"
                      r"(?<![\w.])/(home|Users|mnt|Volumes|net|tmp)/[^\s\"']*)")
ABS_NODE = re.compile(r"(?<![\w.$/])(/(obj|out|mat|shop|stage|img|ch|tasks)/[A-Za-z0-9_./-]*)")
STOCK = None
SIDEFX_NS = {"kinefx", "apex"}          # namespaced but shipped with Houdini
FUSED = re.compile(r"\)\d{6,}|\)\d+\s*$")
TIME_DEP = re.compile(r"(?<![\w$])\$(F|FF|T)(?![\w])|@Frame\b|@Time\b")
RELREF = re.compile(r'"((?:\.\./|\./)[^"`$]*)"')


def _nonempty(n, f):
    """A .gdelta of a few bytes ('[' ']') holds no edit."""
    try:
        return os.path.getsize(hp.L(os.path.join(n.get("dir", ""), f))) > 8
    except OSError:
        return True


def is_stock_versioned(t):
    return bool(re.match(r"^[a-z0-9_]+::\d", t))


def is_namespaced_hda(t):
    return "::" in t and not is_stock_versioned(t)


def comp_values(n, pn):
    """[(kind, text)] for a parm: literal text, or expression text."""
    out = []
    for c in n["parms"].get(pn, []):
        if c[0] == "lit":
            out.append(("lit", c[1]))
        else:
            ch = n["chn"].get(c[1])
            out.append(("expr", (ch["exprs"][0] if ch and ch["exprs"] else c[2]) or ""))
    return out


def fnum(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def check_node(n, findings, ctx_locked=False):
    t = n["type"]
    base = t.split("::")[0]
    path = n["path"] or "/"
    F = lambda sev, rule, msg: findings.append((sev, rule, path, t, msg))  # noqa: E731

    # H1
    if t in HAND_TYPES or base in HAND_TYPES:
        F("FAIL", "H1", "hand-edit node type")
    # H2
    flags = n["def"]["flags"]
    if flags.get("lock") == "on":
        F("FAIL", "H2", "lock flag ON - geometry frozen at save time")
    gd = [f for f in n["extra_files"] if f.endswith(".gdelta") and (_nonempty(n, f) or base in HAND_TYPES)]
    if base == "curve":
        st = comp_values(n, "savedstashgeo")
        if st and st[0][0] == "lit" and len(st[0][1]) > 20:
            F("FAIL", "H1", "hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)")
    if gd:
        F("FAIL", "H1", "stored geometry delta (.gdelta) - an interactive edit is baked into this node")
    cached = [f for f in n["extra_files"] if f.endswith((".cop2", ".chop"))]
    if cached:
        F("REVIEW", "R8", "stored COP/CHOP data: %s" % ", ".join(cached))
    data_files = [f for f in n["extra_files"] if not f.endswith((".svg", ".png", ".txt", ".gdelta", ".cop2",
                                                                    ".chop"))]
    if data_files:
        F("FAIL", "H2", "saved data files: %s" % ", ".join(data_files))
    if base == "stash":
        F("FAIL", "H2", "stash SOP (stored geometry)")
    # H5
    if is_namespaced_hda(t):
        ns = t.split("::")[0]
        if ns != "AB" and ns not in SIDEFX_NS:
            F("FAIL", "H5", "non-AB namespaced type (%s)" % ns)
    elif t.endswith("_ql") or t.startswith(("qLib", "labs::")):
        F("FAIL", "H5", "Labs/qLib type")
    elif STOCK is not None and t not in STOCK and base not in STOCK:
        F("FAIL", "H5", "type not shipped with Houdini 22.0.368 and not AB")
    # R5
    if is_namespaced_hda(t) and n["matchesdef"] == "0":
        F("REVIEW", "R5", "nested HDA instance is UNLOCKED (edited in place)")
    # parms
    for pn in n["parms"]:
        vals = comp_values(n, pn)
        lits = [v for k, v in vals if k == "lit"]
        exprs = [v for k, v in vals if k == "expr"]
        # H3 / H4
        if GROUP_PARM.match(pn) and lits and not exprs:
            s = " ".join(lits).strip()
            if s and "`" not in s and "@" not in s:
                toks = s.split()
                if toks and all(COMP_TOKEN.match(x) for x in toks):
                    if pn == "pattern" and base == "delete":
                        op = comp_values(n, "groupop")
                        if op and op[0][1] in ("pattern", "1"):
                            F("FAIL", "H4", "Delete by Pattern with literal numbers `%s`" % s)
                    elif pn in ("points", "prims", "edges") and base not in ("blast", "delete", "dissolve",
                                                                               "groupcreate", "polyextrude"):
                        pass
                    elif not (pn == "pattern" and base != "delete"):
                        small = len(toks) <= 2 and all(re.match(r"^\d+$", x) for x in toks)
                        if small:
                            F("REVIEW", "R7", "small literal index selection `%s` = `%s` (holds only while "
                              "upstream topology is fixed)" % (pn, s))
                        else:
                            F("FAIL", "H3", "literal component list in `%s` = `%s`" % (pn, s[:200]))
        # H6 / R4 on every string and expression
        for k, v in vals:
            if not v:
                continue
            for m in ABS_FILE.finditer(v):
                hit = m.group(1)
                if re.match(r"^[A-Za-z]:[/\\]?$", hit):
                    continue
                F("FAIL", "H6", "absolute file path in `%s`: `%s`" % (pn, hit[:160]))
            for m in ABS_NODE.finditer(v):
                F("REVIEW", "R4", "absolute node path in `%s`: `%s`" % (pn, m.group(1)[:160]))
            if "$JOB" in v:
                F("REVIEW", "R14", "$JOB path in `%s`: `%s`" % (pn, v[:120]))
            if k == "expr":
                if FUSED.search(v.strip()):
                    F("REVIEW", "R10", "fused literal in `%s`: `%s`" % (pn, v[-90:]))
                if TIME_DEP.search(v):
                    F("REVIEW", "R6", "time-dependent expression in `%s`: `%s`" % (pn, v[:90]))
            elif pn in ("snippet", "python", "kernelcode") and TIME_DEP.search(v):
                F("REVIEW", "R6", "time-dependent code in `%s` (@Frame/@Time/$F)" % pn)
        # R6
        for c in n["parms"][pn]:
            if c[0] == "ch":
                ch = n["chn"].get(c[1])
                if ch and (ch["segments"] > 1 or (ch["values"] and not ch["exprs"])):
                    F("REVIEW", "R6", "keyframed channel `%s` (%d segments)" % (c[1], ch["segments"]))
    # R1
    if base in XFORM_TYPES:
        hits, orient = [], []
        for pn, ident in XF_IDENT.items():
            vals = comp_values(n, pn)
            for i, (k, v) in enumerate(vals):
                f = fnum(v)
                if k == "lit" and f is not None and abs(f - ident) > 1e-9:
                    label = "%s%s=%s" % (pn, "xyz"[i] if len(vals) == 3 else "", v)
                    if pn in ("s", "scale") and abs(f) < 1e-12:
                        orient.append(label + " (collapse/flatten)")
                    elif pn in ("r", "rot", "pr") and abs(f) % 90 < 1e-9:
                        orient.append(label)
                    else:
                        hits.append(label)
        if hits:
            F("REVIEW", "R1", "hand-typed transform: %s" % ", ".join(hits))
        if orient:
            F("INFO", "R1", "orientation / collapse constant: %s" % ", ".join(orient))
    # R2 curve
    if base == "curve":
        c = comp_values(n, "coords")
        if c and c[0][0] == "lit" and c[0][1].strip():
            F("REVIEW", "R2", "hand-drawn Curve SOP coords `%s`" % c[0][1][:120])
    # R2/R3 families
    if base in GEOM_DEF:
        fam = collections.defaultdict(list)
        for pn in n["parms"]:
            vals = comp_values(n, pn)
            m = re.match(r"^(pt\d+|usept\d+|size|rad|radscale|t|r|s|div|divs|origin|dist|center|"
                         r"points|height|scale|cols|rows)$", pn)
            if not m:
                continue
            key = "pt" if pn.startswith("pt") else pn
            for i, (k, v) in enumerate(vals):
                fam[key].append((pn, i, k, v))
        for key, comps in fam.items():
            kinds = {k for _, _, k, _ in comps}
            # zeros on unused axes are normal; the bug fingerprint is a NON-ZERO typed literal
            # beside expressions in the same family (MetalExtrusionMaker add5: pt1y=1, pt2x=1)
            nz = [(pn, i, v) for pn, i, k, v in comps if k == "lit" and fnum(v) not in (None, 0.0)]
            if "expr" in kinds and nz:
                lits = ["%s[%d]=%s" % (pn, i, v) for pn, i, v in nz]
                rule = "R2" if base == "add" else "R3"
                F("REVIEW", rule, "family `%s` part-expression, part-literal: %s" % (key, ", ".join(lits[:8])))
    # R15
    if base in ("groupcreate", "group"):
        gb = comp_values(n, "groupbounding")
        bt = comp_values(n, "boundtype")
        if gb and gb[0][1] in ("1", "on") and bt and bt[0][1] in ("usebbox", "usebsphere"):
            sz = comp_values(n, "size") + comp_values(n, "t")
            default = [fnum(v) for _, v in sz] == [1, 1, 1, 0, 0, 0]
            if sz and all(k == "lit" for k, _ in sz) and not default:
                F("REVIEW", "R15", "group by bounding box with typed size/centre: %s" % " ".join(v for _, v in sz)[:80])
    # I1
    if base == "object_merge":
        srcs = [v for pn in n["parms"] if re.match(r"^objpath\d+$", pn) for k, v in comp_values(n, pn) if v]
        if srcs:
            F("INFO", "I1", "object merge from %s" % ", ".join("`%s`" % s for s in srcs))
    if base == "file":
        srcs = [v for k, v in comp_values(n, "file") if v]
        if srcs:
            F("INFO", "I1", "File SOP reads %s" % ", ".join("`%s`" % s for s in srcs))


# --------------------------------------------------------------------------
# Reachability: is a node actually cooked for the asset's output?
# --------------------------------------------------------------------------

def _subst(rel, name):
    """Evaluate the common backtick/variable idioms in a path: `opdigits(".")`, `opname(".")`, $OS."""
    digits = re.search(r"(\d+)$", name or "")
    # Jordan's saved form often has no closing backtick: `opdigits(".")
    rel = re.sub(r'`\s*opdigits\(\s*"\."\s*\)\s*`?', digits.group(1) if digits else "", rel)
    rel = re.sub(r'`\s*opname\(\s*"\."\s*\)\s*`?', name or "", rel)
    return rel.replace("$OS", name or "")


def _resolve(base_path, rel):
    """Resolve a relative node path ('../X', '../../Y/Z') against the path of the node holding it."""
    if not rel or rel.startswith("/") or "`" in rel or "$" in rel:
        return None
    parts = base_path.strip("/").split("/")
    for seg in rel.split("/"):
        if seg == "..":
            parts = parts[:-1]
        elif seg not in ("", "."):
            parts.append(seg)
    return "/" + "/".join(parts)


def live_paths(root):
    """Paths of every node the asset's output depends on. Follows wired inputs, dots, subnet
    outputs, Object Merge relative paths, and - for a Switch whose input is a typed literal -
    ONLY the selected input. A Switch driven by an expression keeps every input live."""
    index = {}
    for n in hp.walk(root):
        index[n["path"] or "/"] = n
    parent_of = {}
    for n in hp.walk(root):
        for c in n["children"]:
            parent_of[c["path"]] = n
    live = set()

    def outs(net):
        o = [c for c in net["children"] if c["type"] == "output"]
        if not o:
            o = [c for c in net["children"] if c["def"]["flags"].get("display") == "on"]
        return o

    def src_node(net, src, seen=()):
        if src.startswith("(") and src.endswith(")"):
            inner = src[1:-1]
            if inner.isdigit():
                return None                       # subnet's own input: live with the subnet
            for nm, j in net.get("dots", []):
                if nm == inner and inner not in seen:
                    tok = (j.get("input") or "").split()
                    if tok:
                        return src_node(net, tok[0], seen + (inner,))
            return None
        return index.get((net["path"] or "") + "/" + src)

    def const_input(sw, depth=0):
        """Index a Switch is hard-set to: a typed literal, or ch() of another Switch that is."""
        sel = comp_values(sw, "input")
        if not sel:
            return None
        if sel[0][0] == "lit":
            f = fnum(sel[0][1])
            return int(f) if f is not None else None
        m = re.match(r'^\s*ch\(\s*"([^"`$]+)/input"\s*\)\s*$', sel[0][1] or "")
        if m and depth < 4:
            tgt = _resolve(sw["path"], m.group(1))
            other = index.get(tgt) if tgt else None
            if other is not None and other["type"].split("::")[0] == "switch":
                return const_input(other, depth + 1)
        return None

    def expr_targets(n):
        """Nodes this node reads through an expression: bbox("../X"), ch("../X/parm"), point("../X", ...)."""
        found = []
        for pn in n["parms"]:
            for k_, v in comp_values(n, pn):
                if not v or '"' not in v or (k_ == "lit" and "`" not in v and pn != "snippet"):
                    continue
                for m in RELREF.finditer(v):
                    rel = m.group(1)
                    for cand in (rel, rel.rsplit("/", 1)[0] if "/" in rel else None):
                        tgt = _resolve(n["path"], cand) if cand else None
                        if tgt and tgt in index and tgt != (n["path"] or "/"):
                            found.append(index[tgt])
                            break
        return found

    stack = list(outs(root))
    while stack:
        n = stack.pop()
        if n["path"] in live:
            continue
        live.add(n["path"])
        net = parent_of.get(n["path"], root)
        ins = sorted(n["def"]["inputs"], key=lambda x: x["index"])
        if n["type"].split("::")[0] == "switch":
            k = const_input(n)
            if k is not None:
                ins = [i for i in ins if i["index"] == k]
        for i in ins:
            s_ = src_node(net, i["src"])
            if s_ is not None:
                stack.append(s_)
        if n["children"] and not (is_namespaced_hda(n["type"]) and n["matchesdef"] == "1"):
            stack.extend(outs(n))
        if n["type"].split("::")[0] == "object_merge":
            for pn in n["parms"]:
                if re.match(r"^objpath\d+$", pn):
                    for k_, v in comp_values(n, pn):
                        tgt = _resolve(n["path"], _subst(v, n["name"])) if v else None
                        if tgt and tgt in index:
                            stack.append(index[tgt])
        stack.extend(expr_targets(n))
    return live


CHREF = re.compile(r'\bch(?:s|f|i|sop|ramp)?\(\s*"([^"`$]+)"\s*[,)]')


NON_SOP_NETS = {"matnet", "materialbuilder", "materiallibrary", "vopnet", "attribvop", "shopnet", "cop2net",
                "copnet", "principledshader", "volumevop", "pointvop", "chopnet", "ropnet", "dopnet", "lopnet"}


def _iface_names(items, out=None):
    out = set() if out is None else out
    for it in items:
        nm = it["props"].get("name")
        if nm:
            out.add(nm)
        _iface_names(it["children"], out)
    return out


def _has_parm(names, pn):
    if pn in names:
        return True
    ramp = re.sub(r"\d+(pos|value|interp|c|cr|cg|cb|valuer|valueg|valueb)$", "", pn)
    if ramp != pn and (ramp in names or ramp.rstrip("_") in names):   # Color1pos, Color2cr, ramp2_1pos
        return True
    for k in (1, 2):                      # tx / MetalColorr / pt2y / uv components
        if len(pn) > k and pn[:-k] in names:
            return True
    return bool(re.match(r"^(\w+?)\d+$", pn) and re.sub(r"\d+$", "#", pn) in names)


def dangling_refs(defn, findings):
    """R9: ch("../Parm") style references whose target parm does not exist. They evaluate to 0
    with no error (the collapseIntoSubnet trap, and renamed interface parms)."""
    root = defn["root"]
    index = {n["path"]: n for n in hp.walk(root)}
    iface = _iface_names(defn["items"])
    skip_under = set()
    for n in hp.walk(root):
        if n["type"].split("::")[0] in NON_SOP_NETS or n["path"] in skip_under:
            for c in hp.walk(n):
                skip_under.add(c["path"])
    for n in hp.walk(root):
        if not n["path"] or n["path"] in skip_under:
            continue   # SOP networks only: stock shader/COP boilerplate expressions are not Jordan's
        texts = []
        for pn, vals in n["parms"].items():
            for k, v in comp_values(n, pn):
                if k == "expr" or ("ch(" in v and "`" in v):
                    texts.append((pn, v))
        for pn, t in texts:
            for m in CHREF.finditer(t):
                ref = m.group(1)
                if ref.startswith("/"):
                    continue
                segs = ref.split("/")
                parm = segs[-1]
                parts = n["path"].strip("/").split("/")
                ok_path = True
                for sg in segs[:-1]:
                    if sg == "..":
                        if not parts:
                            ok_path = False
                            break
                        parts = parts[:-1]
                    elif sg not in ("", "."):
                        parts.append(sg)
                if not ok_path:
                    findings.append(("REVIEW", "R9", n["path"], n["type"],
                                     "`%s` references `%s`, which climbs above the asset root" % (pn, ref)))
                    continue
                tgt = "/" + "/".join(parts) if parts else ""
                if tgt == "":
                    if not _has_parm(iface, parm):
                        findings.append(("REVIEW", "R9", n["path"], n["type"],
                                         "`%s` references asset parm `%s` (via `%s`) which is NOT on the interface - "
                                         "evaluates to 0" % (pn, parm, ref)))
                elif tgt in index:
                    names = set(index[tgt]["parms"])
                    if names and not _has_parm(names, parm):
                        findings.append(("REVIEW", "R9", n["path"], n["type"],
                                         "`%s` references `%s` on `%s`, which has no such parm - evaluates to 0"
                                         % (pn, parm, tgt)))
                else:
                    ppath = tgt.rsplit("/", 1)[0]
                    par = index.get(ppath) if ppath else root
                    if par is not None and par.get("children") and not (
                            is_namespaced_hda(par["type"]) and par["matchesdef"] == "1" and par["path"]):
                        findings.append(("REVIEW", "R9", n["path"], n["type"],
                                         "`%s` references node `%s`, which does not exist - evaluates to 0"
                                         % (pn, tgt)))


def structure_rules(defn, findings):
    """R11 (no Output node, display flag mid-chain), R12 (menu longer than its Switch), I2 (unread parms)."""
    root = defn["root"]
    skip = set()
    for n in hp.walk(root):
        base = n["type"].split("::")[0]
        locked = is_namespaced_hda(n["type"]) and n["matchesdef"] == "1" and n["path"]
        if base in NON_SOP_NETS or locked or n["path"] in skip:
            for c in hp.walk(n):
                if c is not n or base in NON_SOP_NETS:
                    skip.add(c["path"])
    menus = {}

    def collect(items):
        for it in items:
            pr = it["props"]
            if pr.get("name") and isinstance(pr.get("menu"), list):
                menus[pr["name"]] = len(pr["menu"])
            collect(it["children"])
    collect(defn["items"])
    for n in hp.walk(root):
        if n["path"] in skip:
            continue
        base = n["type"].split("::")[0]
        kids = n["children"]
        if kids and base not in NON_SOP_NETS:
            if not any(c["type"] == "output" for c in kids):
                disp = [c for c in kids if c["def"]["flags"].get("display") == "on"]
                if disp:
                    used = {i["src"] for c in kids for i in c["def"]["inputs"]}
                    if disp[0]["name"] in used:
                        findings.append(("REVIEW", "R11", n["path"] or "/", n["type"],
                                         "no Output node and the display flag is on `%s`, which feeds other nodes - "
                                         "the network returns it and bypasses what follows" % disp[0]["name"]))
        if base == "switch":
            sel = comp_values(n, "input")
            if sel and sel[0][0] == "expr":
                m = re.match(r'^\s*ch\(\s*"((?:\.\./)+)(\w+)"\s*\)\s*$', sel[0][1] or "")
                depth = len((n["path"] or "").strip("/").split("/"))
                if m and m.group(1).count("../") == depth and m.group(2) in menus:
                    nin = len(n["def"]["inputs"])
                    if menus[m.group(2)] > nin:
                        findings.append(("REVIEW", "R12", n["path"], n["type"],
                                         "menu `%s` has %d entries but this Switch has %d inputs"
                                         % (m.group(2), menus[m.group(2)], nin)))
    blob = []
    for n in hp.walk(root):
        for pn in n["parms"]:
            for k, v in comp_values(n, pn):
                if v and ("ch" in v or "`" in v or k == "expr" or pn in ("snippet", "python")):
                    blob.append(v)
    blob = "\n".join(blob)
    raw = defn.get("dialogscript_raw", "")
    names = []

    def parms(items):
        for it in items:
            if it["kind"] == "parm" and it["props"].get("name"):
                names.append((it["props"]["name"], it["props"]))
            parms(it["children"])
    parms(defn["items"])
    unread = []
    for nm, pr in names:
        t = str(pr.get("type", "")).lower()
        if t in ("label", "separator", "button") or nm.startswith(("sepparm", "labelparm", "folder")):
            continue
        if re.search(r"(?<![A-Za-z0-9_])%s[rgbxyzuvw1-4]?(?![A-Za-z0-9_])" % re.escape(nm), blob):
            continue
        if len(re.findall(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % re.escape(nm), raw)) > 1:
            continue      # used by a hidewhen/disablewhen or callback on the interface
        unread.append(nm)
    if unread:
        findings.append(("INFO", "I2", "(interface)", "DialogScript",
                         "%d interface parm(s) no node references: %s%s" % (
                             len(unread), ", ".join(unread[:40]), " ..." if len(unread) > 40 else "")))


def check_definition(defn):
    findings = []

    def rec(node):
        if node["path"]:
            check_node(node, findings)
        if is_namespaced_hda(node["type"]) and node["matchesdef"] == "1" and node["path"]:
            return
        for c in node["children"]:
            rec(c)
    if defn["root"]:
        rec(defn["root"])
        dangling_refs(defn, findings)
        structure_rules(defn, findings)
        live = live_paths(defn["root"])
        findings = [f + (("live" if (f[2] in live or f[2] == "/") else "dead") if f[2].startswith("/") else "live",)
                    for f in findings]
    # interface-level: absolute paths in DialogScript defaults
    for m in ABS_FILE.finditer(defn.get("dialogscript_raw", "")):
        findings.append(("FAIL", "H6", "(interface)", "DialogScript", "absolute path default `%s`" % m.group(1)[:160],
                         "live"))
    return findings


def locate(spec):
    if os.path.isdir(spec):
        return os.path.basename(spec.rstrip("/\\")), spec
    for root in (LOCAL, EXTRACT):
        if not os.path.isdir(root):
            continue
        cands = [d for d in os.listdir(root) if d.rsplit("_", 1)[0] == spec.split("@")[0]]
        if "@" in spec:
            cands = [d for d in cands if d.endswith("_" + spec.split("@")[1])]
        if cands:
            cands.sort(key=lambda d: hp._vkey(d.rsplit("_", 1)[1]))
            return cands[-1].rsplit("_", 1)[0], root + "/" + cands[-1]
    raise SystemExit("no extraction for %s - run extract_networks.py first" % spec)


def report(tool, exdir, write=True):
    allf = []
    for dd in hp.find_defdirs(exdir):
        allf.extend(check_definition(hp.load_definition(dd)))
    cnt = collections.Counter((s, r) for s, r, *_ in allf)
    sev = collections.Counter(s for s, *_ in allf)
    sev_live = collections.Counter(f[0] for f in allf if f[-1] == "live")
    if write:
        out = ["# %s — no-hand-edits check" % tool, "",
               "Source: `%s` · checker: `tools/check_procedural.py` (rule ids in its docstring)." % exdir, "",
               "Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a "
               "typed constant that does not select them) are marked _[dead branch]_.", "",
               "| severity | rule | count |", "|---|---|---|"]
        for (s, r), c in sorted(cnt.items()):
            out.append("| %s | %s | %d |" % (s, r, c))
        out.append("")
        for level in ("FAIL", "REVIEW", "INFO"):
            rows = [f for f in allf if f[0] == level]
            if not rows:
                continue
            out.append("## %s (%d)" % (level, len(rows)))
            out.append("")
            for s, r, path, t, msg, lv in rows:
                out.append("- **%s** %s`%s` (`%s`): %s" % (r, "" if lv == "live" else "_[dead branch]_ ",
                                                          path, t, msg))
            out.append("")
        os.makedirs(NETWORKS, exist_ok=True)
        with open(hp.L("%s/%s.check.md" % (NETWORKS, tool)), "w", encoding="utf-8") as f:
            f.write("\n".join(out))
    return sev, cnt, allf, sev_live


def main(argv):
    global STOCK
    STOCK = hp.stock_type_names()
    write = "--no-write" not in argv
    quiet = "--quiet" in argv
    specs = [a for a in argv if not a.startswith("--")]
    if "--all" in argv:
        specs = sorted({d.rsplit("_", 1)[0] for d in os.listdir(LOCAL)})
    for spec in specs:
        tool, exdir = locate(spec)
        sev, cnt, allf, sev_live = report(tool, exdir, write)
        print("%-30s FAIL %4d (live %4d)  REVIEW %4d (live %4d)  %s" % (
            tool, sev["FAIL"], sev_live["FAIL"], sev["REVIEW"], sev_live["REVIEW"],
            " ".join("%s:%d" % (r, c) for (s, r), c in sorted(cnt.items()) if s != "INFO")))
        if not quiet:
            for s, r, path, t, msg, lv in allf:
                if s == "FAIL":
                    print("    %s %s [%s] %s (%s): %s" % (s, r, lv, path, t, msg))


if __name__ == "__main__":
    main(sys.argv[1:])
