"""Extract AssetBash HDAs offline and write a readable, faithful network description.

    python extract_networks.py HighwaySignGenerator SignPlate ...   latest version of each
    python extract_networks.py HighwaySignGenerator@4.9             a specific version
    python extract_networks.py U:/Git/AssetBashTools/.../AB.X.1.0.hda
    python extract_networks.py --all-latest                         every latest tool (no .md)
    python extract_networks.py --consensus                          rebuild native-default consensus
    options: --force (re-extract)   --no-md (extract only)

Writes
    modeling_study/extract/<Tool>_<ver>/      raw hotl -X output (copied from a short temp path)
    modeling_study/networks/<Tool>.md         the description

The description is a transcription, not a summary: the parameter interface from the
DialogScript, then every node (type, flags, inputs, non-default values, expressions),
every multi-line string parm (VEX, Python, OpenCL) in full, HDA Python sections in full,
and the nested HDA types used.

NON-DEFAULT VALUES - where the defaults come from, in priority order:
  1. tools/cache/node_defaults.json      exact, dumped by tools/dump_node_defaults.py under
                                         hython (only when Jordan's GUI is closed - a licence)
  2. the definition's .OPdummydefs and $HFS/houdini/otls/OPlib*.hda DialogScripts
                                         exact, for every stock op implemented as an HDA
  3. nested AB/AOD HDAs                  exact, from that asset's own DialogScript
  4. tools/cache/native_consensus.json   INFERRED for compiled (native) ops: the most common
                                         value of that parm across every node of that type in
                                         the whole latest library. Marked "(consensus)" in the
                                         output. A value Jordan sets identically on most nodes
                                         of a type is hidden by it - rare, but real.
Expressions/channel references are always listed, default or not.

Offline only: hotl -X, no Houdini session, no licence. Never writes to the repo.
⚠ MAX_PATH: hotl -X prints "Unable to create file" and STILL EXITS 0 past 260 chars, silently
dropping nodes. We expand under C:/abtmp/ms (short) and abort on that message, then copy with
\\\\?\\ long-path prefixes.
"""
import collections
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hdaparse as hp  # noqa: E402

TMP = "C:/abtmp/ms"
LOCAL = "C:/abtmp/mx"          # fast local working cache of expansions (whole library)
EXTRACT = hp.STUDY + "/extract"  # published copies of the tools actually studied
NETWORKS = hp.STUDY + "/networks"
CACHE = hp.STUDY + "/tools/cache"

# Folder/tab UI state parms carry no geometry and are omitted from node listings.
UI_ONLY = re.compile(r"^(folder\d*(_\d+)?|stdswitcher\d*|switcher\d*|parmgroup_\w+|\w+_folder_\d+|folder0)$")
CONSENSUS_MIN_N = 20
CONSENSUS_MIN_SHARE = 0.90
VOPNET_TYPES = {"attribvop", "volumevop", "pointvop", "vopsop", "vopnet", "matnet",
                "materialbuilder", "materiallibrary", "subnetconnector", "principledshader::2.0",
                "geometryvop", "pointwrangle"}
CTX_BY_TYPE = {"matnet": "Vop", "materiallibrary": "Vop", "attribvop": "Vop", "volumevop": "Vop",
               "pointvop": "Vop", "vopsop": "Vop", "cop2net": "Cop2", "copnet": "Cop",
               "cop": "Cop", "ropnet": "Driver", "dopnet": "Dop", "lopnet": "Lop",
               "chopnet": "Chop", "shopnet": "Shop", "topnet": "Top", "geo": "Sop", "sopnet": "Sop",
               "objnet": "Object", "obj": "Object"}


# --------------------------------------------------------------------------
# Library index
# --------------------------------------------------------------------------

def parse_filename(path):
    """AB.Tool.1.0.hda -> ('Tool', '1.0'). Tolerates AB..X and doubled versions."""
    b = os.path.basename(path)
    m = re.match(r"^AB\.+(.+?)\.(\d+(?:\.\d+)*)\.(?:hda|otl)$", b)
    if not m:
        return None, None
    tool, ver = m.group(1), m.group(2)
    return tool, ver


def hotl_types(path):
    r = subprocess.run([hp.HOTL, "-B", path], capture_output=True, text=True, timeout=120)
    return [l.strip() for l in r.stdout.splitlines() if l.strip() and not l.startswith("WARNING")]


def library_index():
    """{tool: [(ver, path), ...]} from file names (cached type names come from hotl -B)."""
    idx = collections.defaultdict(list)
    for f in hp.library_files():
        tool, ver = parse_filename(f)
        if tool:
            idx[tool].append((ver, f))
    for k in idx:
        idx[k].sort(key=lambda t: hp._vkey(t[0]))
    return idx


def resolve(spec, idx):
    if os.path.isfile(spec):
        tool, ver = parse_filename(spec)
        return tool or os.path.splitext(os.path.basename(spec))[0], ver or "x", spec.replace("\\", "/")
    ver = None
    if "@" in spec:
        spec, ver = spec.split("@", 1)
    if spec not in idx:
        raise SystemExit("unknown tool %s" % spec)
    cands = idx[spec]
    if ver:
        cands = [c for c in cands if c[0] == ver]
        if not cands:
            raise SystemExit("no %s version %s" % (spec, ver))
    v, p = cands[-1]
    return spec, v, p


# --------------------------------------------------------------------------
# Extraction
# --------------------------------------------------------------------------

def extract(tool, ver, path, force=False, publish=False):
    """Expand into the local cache (C:, fast); with publish=True also copy to extract/ on U:.
    U: is a network share - copying thousands of tiny files there costs about a minute per
    tool, so only studied tools are published."""
    loc = "%s/%s_%s" % (LOCAL, tool, ver)
    if not (os.path.isdir(hp.L(loc)) and hp.find_defdirs(loc)) or force:
        os.makedirs(TMP, exist_ok=True)
        os.makedirs(LOCAL, exist_ok=True)
        short = "%s/%s" % (TMP, re.sub(r"[^A-Za-z0-9]", "", tool)[:12] + ver.replace(".", ""))
        if os.path.isdir(short):
            shutil.rmtree(hp.L(short))
        r = subprocess.run([hp.HOTL, "-X", short, path], capture_output=True, text=True, timeout=900)
        log = (r.stdout or "") + (r.stderr or "")
        # whole-number match: a plain substring test also fired on "10 blocks", "20 blocks", ...
        if re.search(r"(?<!\d)0 blocks", log) and "Unable to create" not in log:
            # non-commercial Contents: hotl cannot expand it; unpack ourselves
            nfiles = expand_hounc(short, path)
            log = "HouNC unpacked %d files" % nfiles
        elif "Unable to create" in log or r.returncode != 0:
            raise RuntimeError("hotl -X failed or truncated for %s: %s" % (path, log[-2000:]))
        if os.path.isdir(hp.L(loc)):
            shutil.rmtree(hp.L(loc))
        os.rename(hp.L(short), hp.L(loc))
        with open(hp.L(loc + "/_source.txt"), "w", encoding="utf-8") as f:
            f.write("%s | version %s" % (path, ver))
    if publish:
        dst = "%s/%s_%s" % (EXTRACT, tool, ver)
        if force or not os.path.exists(hp.L(dst + "/_source.txt")):
            if os.path.isdir(hp.L(dst)):
                shutil.rmtree(hp.L(dst))
            shutil.copytree(hp.L(loc), hp.L(dst))
    return loc


def expand_hounc(short, path):
    """Fallback for non-commercial HDAs: hotl -x (sections only), gunzip Contents.gz, unpack."""
    import gzip
    if os.path.isdir(short):
        shutil.rmtree(hp.L(short))
    subprocess.run([hp.HOTL, "-x", short, path], capture_output=True, text=True, timeout=900)
    total = 0
    for dd in hp.find_defdirs(short):
        gz = os.path.join(dd, "Contents.gz")
        if not os.path.exists(gz):
            continue
        with gzip.open(gz, "rb") as f:
            data = f.read()
        if not hp.is_hounc(data):
            raise RuntimeError("Contents of %s is neither cpio nor HouNC" % path)
        cdir = os.path.join(dd, "Contents.dir")
        os.makedirs(cdir, exist_ok=True)
        total += hp.unpack_hounc(data, cdir)
        with open(os.path.join(dd, "NONCOMMERCIAL.txt"), "w") as f:
            f.write("Contents saved by a NON-COMMERCIAL Houdini session (HouNC). Unpacked by hdaparse.unpack_hounc.")
    return total


# --------------------------------------------------------------------------
# Defaults
# --------------------------------------------------------------------------

def _load_json(p):
    try:
        with open(hp.L(p), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def stock_hda_defaults():
    """{'<Ctx>/<type>': {parm: [default...]}} from $HFS/houdini/otls/OPlib*.hda (cached)."""
    cp = CACHE + "/stock_hda_defaults.json"
    d = _load_json(cp)
    if d is not None:
        return d
    d = {}
    od = hp.HFS + "/houdini/otls"
    for f in sorted(os.listdir(od)):
        if not f.endswith(".hda"):
            continue
        ctx = f[len("OPlib"):-4] if f.startswith("OPlib") else "Any"
        with open(os.path.join(od, f), "rb") as fh:
            for name, defs in hp.dialogscripts_in_blob(fh.read()).items():
                d.setdefault(ctx + "/" + name, defs)
                d.setdefault("Any/" + name, defs)
    os.makedirs(CACHE, exist_ok=True)
    with open(hp.L(cp), "w", encoding="utf-8") as f:
        json.dump(d, f)
    return d


_AB_DS = {}


def ab_defaults(optype, idx):
    """Defaults of a nested AB::/AOD:: HDA from its own DialogScript."""
    if optype in _AB_DS:
        return _AB_DS[optype]
    res = None
    parts = optype.split("::")
    if len(parts) >= 2:
        tool = parts[-2] if re.match(r"^\d", parts[-1]) else parts[-1]
        ver = parts[-1] if re.match(r"^\d", parts[-1]) else None
        for v, p in idx.get(tool, []):
            types = hotl_types(p)
            want = [t for t in types if t.replace("/" + tool, "").replace("Sop", "").strip(":") or True]
            if any(t.endswith(tool + ("::" + ver if ver else "")) for t in types):
                try:
                    ex = extract(tool, v, p)
                    for dd in hp.find_defdirs(ex):
                        defn = hp.load_definition(dd)
                        res = hp.ds_defaults(defn["items"])
                except Exception:
                    res = None
                break
    _AB_DS[optype] = res
    return res


def node_context(parent_ctx, parent_type):
    if parent_type in CTX_BY_TYPE:
        return CTX_BY_TYPE[parent_type]
    return parent_ctx


def iter_with_ctx(node, ctx="Sop", parent_type=None):
    yield node, ctx
    cctx = node_context(ctx, node["type"]) if node["path"] else ctx
    for c in node["children"]:
        yield from iter_with_ctx(c, cctx, node["type"])


def comp_str(c):
    return c[1] if c[0] == "lit" else c[2]


def build_consensus():
    """Most common literal value per (ctx/type, parm) across every extracted definition."""
    counts = collections.defaultdict(collections.Counter)
    ntypes = collections.Counter()
    for ex in sorted(os.listdir(hp.L(LOCAL))):
        for dd in hp.find_defdirs(LOCAL + "/" + ex):
            try:
                defn = hp.load_definition(dd)
            except Exception as e:
                print("  skip", dd, e)
                continue
            if not defn["root"]:
                continue
            for n, ctx in iter_with_ctx(defn["root"]):
                key = ctx + "/" + n["type"]
                ntypes[key] += 1
                for pn, vals in n["parms"].items():
                    counts[key + "|" + pn][tuple(norm(comp_str(c)) for c in vals)] += 1
    out = {}
    for k, cnt in counts.items():
        val, num = cnt.most_common(1)[0]
        key, pn = k.split("|", 1)
        out.setdefault(key, {"_n": ntypes[key]})[pn] = {"v": list(val), "share": num / float(sum(cnt.values()))}
    os.makedirs(CACHE, exist_ok=True)
    with open(hp.L(CACHE + "/native_consensus.json"), "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("consensus over %d node types" % len(out))
    return out


def norm(s):
    s = (s or "").strip()
    if s in ("on", "off"):
        return "1" if s == "on" else "0"
    try:
        f = float(s)
        return repr(round(f, 9)).rstrip("0").rstrip(".") if "." in repr(round(f, 9)) else repr(round(f, 9))
    except ValueError:
        return s


class Defaults:
    def __init__(self, idx):
        self.idx = idx
        self.exact = _load_json(CACHE + "/node_defaults.json") or {}
        self.stock = stock_hda_defaults()
        self.consensus = _load_json(CACHE + "/native_consensus.json") or {}

    def lookup(self, ntype, ctx, dummydefs):
        """Return (defaults dict or None, source label)."""
        for key in (ctx + "/" + ntype, ntype):
            if key in self.exact:
                return self.exact[key], "exact"
        base = ntype
        if base in dummydefs:
            return dummydefs[base], "dialogscript"
        for key in (ctx + "/" + ntype, "Any/" + ntype):
            if key in self.stock:
                return self.stock[key], "dialogscript"
        if "::" in ntype and not re.match(r"^[a-z0-9_]+::\d", ntype):
            d = ab_defaults(ntype, self.idx)
            if d is not None:
                return d, "dialogscript"
        key = ctx + "/" + ntype
        if key in self.consensus:
            c = self.consensus[key]
            # Only trust a consensus value as "the default" when it is overwhelming: >= 90% of
            # >= 20 instances. Otherwise the parm is listed. (Measured trap: grid orient "xy" and
            # rows/cols 2 are the library MAJORITY but not Houdini's defaults.)
            trusted = {pn: e["v"] for pn, e in c.items()
                       if pn != "_n" and c["_n"] >= CONSENSUS_MIN_N and e["share"] >= CONSENSUS_MIN_SHARE}
            return trusted, "consensus(n=%d)" % c.get("_n", 0)
        return None, "unknown"


def is_default(vals, dflt):
    if dflt is None:
        return False
    a = [norm(comp_str(c)) for c in vals]
    b = [norm(x) for x in dflt]
    if len(b) == 1 and len(a) > 1:
        b = b * len(a)
    return a == b


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def md_code(s, lang=""):
    fence = "```"
    while fence in s:
        fence += "`"
    return "%s%s\n%s\n%s" % (fence, lang, s.rstrip("\n"), fence)


def guess_lang(pname, ntype, text):
    if pname in ("python", "pythoncode") or ntype == "python" or "import hou" in text or "hou." in text:
        return "python"
    if pname in ("kernelcode", "kernel"):
        return "c"
    if pname in ("snippet", "code", "vexsrc", "vexcode", "outercode") or "@" in text or ";" in text:
        return "c"
    return ""


def render_items(items, depth, out):
    for it in items:
        p = it["props"]
        if it["kind"] == "folder":
            out.append("%s- **[%s] %s** (`%s`)%s" % ("  " * depth, it["folderkind"], p.get("label", ""),
                                                   p.get("name", ""), fmt_conds(p)))
            render_items(it["children"], depth + 1, out)
        else:
            line = "%s- `%s` \"%s\" %s" % ("  " * depth, p.get("name", "?"), p.get("label", ""),
                                          p.get("type", "multiparm" if it["kind"] == "multiparm" else ""))
            if p.get("size") and p["size"] not in (["1"],):
                line += " size %s" % " ".join(p["size"])
            if "default" in p:
                line += " · default `%s`" % " ".join(p["default"])
            if "range" in p:
                line += " · range `%s`" % " ".join(p["range"])
            if p.get("joinnext"):
                line += " · joinnext"
            line += fmt_conds(p)
            if "menu" in p:
                line += " · %s: %s" % (p.get("menukind", "menu"),
                                      ", ".join("%d `%s` %s" % (k, a, b) for k, (a, b) in enumerate(p["menu"])))
            if "menuscript" in p:
                line += " · scripted %s: `%s`" % (p.get("menukind", "menu"), p["menuscript"][:400])
            tags = p.get("tags", {})
            if "script_callback" in tags:
                line += " · callback `%s`" % tags["script_callback"]
            if p.get("help") and p["help"] is not True:
                line += " · help: %s" % p["help"]
            out.append(line)
            if it["kind"] == "multiparm":
                render_items(it["children"], depth + 1, out)


def fmt_conds(p):
    s = ""
    for k in ("disablewhen", "hidewhen", "invisible"):
        if k in p:
            s += " · %s `%s`" % (k, p[k] if p[k] is not True else "yes")
    return s


def fmt_value(n, pn, vals):
    parts = []
    for c in vals:
        if c[0] == "ch":
            ch = n["chn"].get(c[1])
            if ch:
                if ch["segments"] > 1 or (ch["values"] and not ch["exprs"]):
                    parts.append("KEYFRAMED(%d seg) %s" % (ch["segments"],
                                                            "; ".join(ch["exprs"] or ch["values"])[:300]))
                else:
                    e = ch["exprs"][0] if ch["exprs"] else c[2]
                    parts.append("ƒ`%s`%s" % (e.replace("`", "'") if "\n" not in e else e.split("\n")[0] + " …",
                                              " (py)" if ch["lang"] == "python" else ""))
            else:
                parts.append("ch:%s" % c[1])
        else:
            v = c[1]
            parts.append(("\"%s\"" % v) if (c[2] and "\n" not in v) else v)
    return " ".join(parts)


def render_node(n, ctx, defs, dummydefs, out, codeblocks, nested):
    d = n["def"]
    flags = [k for k in ("display", "render", "bypass", "lock", "template") if d["flags"].get(k) == "on"]
    head = "#### `%s` — `%s`" % (n["path"] or "/", n["type"])
    if flags:
        head += " [%s]" % ", ".join(flags)
    out.append(head)
    if n["type"].count("::") and not re.match(r"^[a-z0-9_]+::\d", n["type"]):
        nested[n["type"]] += 1
        out.append("- nested HDA instance, %s" % ("locked (matches definition)" if n["matchesdef"] == "1"
                                                    else "**UNLOCKED / edited (matchesdef=0)**"))
    if d["inputs"]:
        out.append("- inputs: " + "; ".join("%d ← `%s`%s" % (i["index"], i["src"],
                                                               "" if i["out"] in ("0",) else " (out %s)" % i["out"])
                                           for i in sorted(d["inputs"], key=lambda x: x["index"])))
    if d["comment"]:
        out.append("- comment: %s" % d["comment"].replace("\n", " / "))
    if n["extra_files"]:
        out.append("- extra files (locked/stashed data?): %s" % ", ".join(n["extra_files"]))
    dflt, src = defs.lookup(n["type"], ctx, dummydefs)
    spare_defaults = hp.ds_defaults(n.get("spare_items", [])) if n.get("spare_items") else {}
    rows = []
    for pn, vals in n["parms"].items():
        if UI_ONLY.match(pn):
            continue
        has_ch = any(c[0] == "ch" for c in vals)
        is_code = any(c[0] == "lit" and "\n" in c[1] for c in vals)
        if is_code:
            txt = "\n".join(c[1] for c in vals if c[0] == "lit")
            codeblocks.append((n["path"], pn, n["type"], txt))
            rows.append("`%s` = <code below>" % pn)
            continue
        if has_ch:
            rows.append("`%s` = %s" % (pn, fmt_value(n, pn, vals)))
            # multi-line expressions get a block too
            for c in vals:
                if c[0] == "ch" and c[1] in n["chn"]:
                    for e in n["chn"][c[1]]["exprs"]:
                        if "\n" in e:
                            codeblocks.append((n["path"], pn + " (expression)", n["type"], e))
            continue
        if pn in spare_defaults:
            if is_default(vals, spare_defaults[pn]):
                continue
        elif dflt is not None and pn in dflt and is_default(vals, dflt[pn]):
            continue
        elif dflt is None and src == "unknown":
            pass  # no defaults known: list everything
        elif dflt is not None and pn not in dflt and src.startswith("consensus"):
            pass
        rows.append("`%s` = %s" % (pn, fmt_value(n, pn, vals)))
    if rows:
        out.append("- parms%s: %s" % ("" if src in ("exact", "dialogscript") else " [defaults: %s]" % src,
                                      " · ".join(rows)))
    if n.get("spare_items"):
        names = [it["props"].get("name") for it in walk_items(n["spare_items"]) if it["kind"] != "folder"]
        names = [x for x in names if x]
        if names:
            out.append("- spare parms: %s" % ", ".join("`%s`" % x for x in names))
    out.append("")


def walk_items(items):
    for it in items:
        yield it
        yield from walk_items(it["children"])


def render_network(node, ctx, defs, dummydefs, out, codeblocks, nested, depth=0):
    kids = node["children"]
    if not kids:
        return
    title = node["path"] or "/ (asset root)"
    out.append("%s Network `%s` (%d nodes, context %s)" % ("#" * min(3 + 0, 3), title, len(kids), ctx))
    out.append("")
    if node["dots"]:
        out.append("- dots: " + "; ".join("%s ← %s" % (nm, j.get("input", "")) for nm, j in node["dots"]))
    if node["stickies"]:
        for nm, txt in node["stickies"]:
            m = re.search(r'"text"\s*:\s*"((?:[^"\\]|\\.)*)"', txt)
            out.append("- sticky note `%s`: %s" % (nm, (m.group(1) if m else txt[:300]).replace("\\n", " / ")))
    if node["netboxes"]:
        out.append("- network boxes: " + ", ".join("`%s`" % nm for nm, _ in node["netboxes"]))
    out.append("")
    for c in topo(kids):
        render_node(c, ctx, defs, dummydefs, out, codeblocks, nested)
    for c in topo(kids):
        if c["children"]:
            cctx = node_context(ctx, c["type"])
            locked_hda = c["type"].count("::") and not re.match(r"^[a-z0-9_]+::\d", c["type"]) \
                and c["matchesdef"] == "1"
            if not locked_hda:
                render_network(c, cctx, defs, dummydefs, out, codeblocks, nested, depth + 1)


def topo(nodes):
    """Inputs before consumers; ties keep saved order."""
    by = {n["name"]: n for n in nodes}
    seen, order = set(), []

    def visit(n, stack=()):
        if n["name"] in seen or n["name"] in stack:
            return
        for i in sorted(n["def"]["inputs"], key=lambda x: x["index"]):
            if i["src"] in by:
                visit(by[i["src"]], stack + (n["name"],))
        seen.add(n["name"])
        order.append(n)
    for n in nodes:
        visit(n)
    return order


def describe(tool, ver, src, exdir, defs):
    out = []
    for dd in hp.find_defdirs(exdir):
        defn = hp.load_definition(dd)
        hdr = defn["header"]
        out.append("# %s %s — network description" % (tool, ver))
        out.append("")
        out.append("- source: `%s`" % src)
        out.append("- extracted: `%s`" % dd.replace("\\", "/"))
        out.append("- operator: `%s` label \"%s\"" % ((hdr.get("name") or ["?"])[0], (hdr.get("label") or [""])[0]))
        for k in ("inputlabel", "outputlabel"):
            for v in hdr.get(k, []):
                out.append("- %s %s" % (k, v))
        out.append("- sections: " + ", ".join("`%s`" % s for _, s in defn["sections"] if s))
        allnodes = list(iter_with_ctx(defn["root"])) if defn["root"] else []
        out.append("- node count (incl. root, excl. locked nested HDA contents): %d" % len(allnodes))
        out.append("- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks "
                   "native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).")
        out.append("")
        out.append("## Parameter interface (DialogScript)")
        out.append("")
        render_items(defn["items"], 0, out)
        out.append("")
        # HDA python sections
        py = []
        for disk, sec in defn["sections"]:
            if sec and (sec.startswith(("Python", "On")) or sec.endswith(".py") or sec in ("PythonModule",)):
                p = os.path.join(dd, disk)
                if os.path.exists(hp.L(p)):
                    py.append((sec, hp.read_text(p)))
        if py:
            out.append("## HDA Python sections")
            out.append("")
            for sec, txt in py:
                out.append("### %s" % sec)
                out.append(md_code(txt, "python"))
                out.append("")
        if not defn["root"]:
            out.append("_No Contents section expanded._")
            continue
        type_count = collections.Counter(n["type"] for n, _ in allnodes if n["path"])
        out.append("## Node type census")
        out.append("")
        out.append(", ".join("`%s` %d" % kv for kv in type_count.most_common()))
        out.append("")
        nested = collections.Counter()
        codeblocks = []
        body = []
        render_network(defn["root"], "Sop", defs, defn.get("dummydefs", {}), body, codeblocks, nested)
        out.append("## Nested HDA types used")
        out.append("")
        if nested:
            for t, c in nested.most_common():
                out.append("- `%s` ×%d" % (t, c))
        else:
            out.append("- none")
        out.append("")
        out.append("## Networks")
        out.append("")
        out.extend(body)
        out.append("## Code (wrangles, Python, multi-line strings) in full")
        out.append("")
        for path, pn, nt, txt in codeblocks:
            out.append("### `%s` · `%s` (%s)" % (path, pn, nt))
            out.append(md_code(txt, guess_lang(pn, nt, txt)))
            out.append("")
    os.makedirs(NETWORKS, exist_ok=True)
    p = "%s/%s.md" % (NETWORKS, tool)
    with open(hp.L(p), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return p


def main(argv):
    force = "--force" in argv
    nomd = "--no-md" in argv
    args = [a for a in argv if not a.startswith("--")]
    idx = library_index()
    if "--all-latest" in argv:
        for tool, vers in sorted(idx.items()):
            v, p = vers[-1]
            try:
                extract(tool, v, p, force)
                print("extracted", tool, v)
            except Exception as e:
                print("FAILED", tool, v, e)
    if "--consensus" in argv:
        build_consensus()
    if not args:
        return
    defs = Defaults(idx)
    for spec in args:
        tool, ver, path = resolve(spec, idx)
        ex = extract(tool, ver, path, force, publish=True)
        if not nomd:
            print("wrote", describe(tool, ver, path, ex, defs))


if __name__ == "__main__":
    main(sys.argv[1:])
