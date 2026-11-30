"""Shared, offline parsers for `hotl -X` expansions of AssetBash HDAs.

Used by extract_networks.py (writes networks/<Tool>.md) and check_procedural.py
(flags hand edits). Pure Python - no Houdini, no licence, never touches a running
session and never writes to U:/Git/AssetBashTools.

What a `hotl -X` expansion looks like (Houdini 22.0.368):

    <defdir>/                       one per operator definition, e.g. AB_8_8Sop_1SignPlate_8_81.0
        Sections.list               TAB separated: <disk filename>\t<real section name>
        DialogScript                the parameter interface
        PythonModule, OnCreated...  HDA python sections (when present)
        Contents.dir/
            .OPdummydefs            DialogScripts of the stock HDA-based ops used inside
            hdaroot.*               the asset's own root
            hdaroot/<node>.init     type = <optype>, matchesdef = 0|1
            hdaroot/<node>.def      inputs, flags, comment, position, colour
            hdaroot/<node>.parm     every parameter value (channel refs as [ chname default ])
            hdaroot/<node>.chn      channel segments: expressions and keyframes
            hdaroot/<node>.spareparmdef   spare parameter DialogScript fragment
            hdaroot/<node>.order    child order of a sub-network
            hdaroot/<node>/...      children of a sub-network, recursively
"""
import json
import os
import re

HFS = r"C:/Program Files/Side Effects Software/Houdini 22.0.368"
HOTL = HFS + "/bin/hotl.exe"
LIB = "U:/Git/AssetBashTools"
STUDY = "U:/AB_Standardization/modeling_study"
SKIP_DIRS = ("/backup/", "/OLD/", "/old/", "/_Archive/", "/.git", "/_bak", "/Dev/", "/IconDev/",
             "/TextureDevelopment/")

# --------------------------------------------------------------------------
# Long paths: hotl expansions nest deep. Every filesystem call goes through L().
# --------------------------------------------------------------------------


def L(p):
    p = os.path.abspath(p)
    if os.name == "nt" and not p.startswith("\\\\?\\"):
        return "\\\\?\\" + p.replace("/", "\\")
    return p


def read_text(p):
    with open(L(p), "rb") as f:
        return f.read().decode("utf-8", "replace")


# --------------------------------------------------------------------------
# Generic brace/quote tokenizer used for DialogScript, .parm and .chn
# --------------------------------------------------------------------------

def tokenize(text, newlines=True):
    """Yield tokens. Quoted strings come back as ('S', value) with escapes undone,
    bare words as ('W', value), braces/brackets/parens as ('P', ch), newlines as ('N', None)."""
    i, n = 0, len(text)
    out = []
    while i < n:
        c = text[i]
        if c == "\n":
            if newlines:
                out.append(("N", None))
            i += 1
        elif c in " \t\r":
            i += 1
        elif c == '"':
            j = i + 1
            buf = []
            while j < n and text[j] != '"':
                if text[j] == "\\" and j + 1 < n:
                    nx = text[j + 1]
                    buf.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nx, "\\" + nx))
                    j += 2
                else:
                    buf.append(text[j])
                    j += 1
            out.append(("S", "".join(buf)))
            i = j + 1
        elif c in "{}[]()":
            out.append(("P", c))
            i += 1
        else:
            j = i
            while j < n and text[j] not in " \t\r\n{}[]()\"":
                j += 1
            out.append(("W", text[i:j]))
            i = j
    return out


# --------------------------------------------------------------------------
# DialogScript -> nested statements
# --------------------------------------------------------------------------

def _parse_block(toks, i):
    """Return (statements, i). A statement is a list of items; an item is a str or
    a nested list of statements (a {...} block)."""
    stmts, cur = [], []
    while i < len(toks):
        k, v = toks[i]
        if k == "N":
            if cur:
                stmts.append(cur)
                cur = []
            i += 1
        elif k == "P" and v == "{":
            sub, i = _parse_block(toks, i + 1)
            cur.append(sub)
        elif k == "P" and v == "}":
            if cur:
                stmts.append(cur)
            return stmts, i + 1
        else:
            cur.append(v)
            i += 1
    if cur:
        stmts.append(cur)
    return stmts, i


def parse_dialogscript(text):
    """Return the top-level statement list of the outer { } of a DialogScript."""
    text = "\n".join(l for l in text.split("\n") if not l.lstrip().startswith("#"))
    toks = tokenize(text)
    stmts, _ = _parse_block(toks, 0)
    for s in stmts:
        if s and isinstance(s[0], list):
            return s[0]
    return stmts


def _flat(block):
    """Flatten a {...} block's scalar contents into a list of strings."""
    out = []
    for st in block:
        for it in st:
            if isinstance(it, list):
                out.extend(_flat(it))
            else:
                out.append(it)
    return out


FOLDER_KEYS = ("group", "groupsimple", "groupcollapsible", "groupradio")


def ds_items(stmts):
    """Turn DialogScript statements into a tree of folders/parms/multiparms."""
    items = []
    for st in stmts:
        if not st:
            continue
        key = st[0]
        if key in ("parm", "multiparm") + FOLDER_KEYS and len(st) > 1 and isinstance(st[1], list):
            body = st[1]
            d = {"kind": "folder" if key in FOLDER_KEYS else key, "folderkind": key,
                 "props": {}, "children": []}
            for sub in body:
                if not sub:
                    continue
                k2 = sub[0]
                if k2 in ("parm", "multiparm") + FOLDER_KEYS and len(sub) > 1 and isinstance(sub[1], list):
                    d["children"].extend(ds_items([sub]))
                    continue
                rest = sub[1:]
                if k2 in ("menu", "menutoggle", "menureplace", "menumini"):
                    d["props"]["menukind"] = k2
                    vals = _flat(rest[0]) if rest and isinstance(rest[0], list) else rest
                    if "[" in vals:          # scripted menu
                        d["props"]["menuscript"] = " ".join(v for v in vals if v not in "[]")
                    else:
                        d["props"]["menu"] = [(vals[k], vals[k + 1]) for k in range(0, len(vals) - 1, 2)]
                elif k2 == "parmtag":
                    tv = _flat(rest[0]) if rest and isinstance(rest[0], list) else rest
                    if len(tv) >= 2:
                        d["props"].setdefault("tags", {})[tv[0]] = tv[1]
                else:
                    flat = []
                    for r in rest:
                        flat.extend(_flat(r) if isinstance(r, list) else [r])
                    if k2 in d["props"]:
                        if not isinstance(d["props"][k2], list) or k2 not in ("default",):
                            d["props"][k2] = (d["props"][k2] if isinstance(d["props"][k2], list) else [d["props"][k2]]) + flat
                    else:
                        d["props"][k2] = flat if k2 in ("default", "range", "size") else (" ".join(flat) if flat else True)
            items.append(d)
    return items


def ds_header(stmts):
    h = {}
    for st in stmts:
        if st and isinstance(st[0], str) and st[0] in ("name", "script", "label", "inputlabel",
                                                         "outputlabel", "icon"):
            vals = [x for x in st[1:] if isinstance(x, str)]
            h.setdefault(st[0], []).append(" ".join(vals))
    return h


def ds_defaults(items, out=None):
    """{parmname: [default components]} for every parm in a DialogScript tree."""
    if out is None:
        out = {}
    for it in items:
        if it["kind"] == "parm":
            nm = it["props"].get("name")
            if nm:
                out[nm] = it["props"].get("default", [])
        out = ds_defaults(it["children"], out)
    return out


def dialogscripts_in_blob(data):
    """Pull every '# Dialog script for X' block out of an OTL/HDA blob (bytes)."""
    res = {}
    for m in re.finditer(rb"# Dialog script for (\S+) automatically generated", data):
        start = data.find(b"{", m.end())
        depth, j, inq = 0, start, False
        while j < len(data):
            c = data[j:j + 1]
            if inq:
                if c == b"\\":
                    j += 2
                    continue
                if c == b'"':
                    inq = False
            elif c == b'"':
                inq = True
            elif c == b"{":
                depth += 1
            elif c == b"}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        txt = data[m.start():j + 1].decode("utf-8", "replace")
        stmts = parse_dialogscript(txt)
        hdr = ds_header(stmts)
        name = (hdr.get("name") or [m.group(1).decode()])[0]
        res[name] = ds_defaults(ds_items(stmts))
    return res


# --------------------------------------------------------------------------
# .parm / .chn / .def / .init
# --------------------------------------------------------------------------

def _read_quoted(text, i):
    """text[i] == '"'. Return (value, index after closing quote)."""
    j, n, buf = i + 1, len(text), []
    while j < n and text[j] != '"':
        if text[j] == "\\" and j + 1 < n:
            nx = text[j + 1]
            buf.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nx, "\\" + nx))
            j += 2
        else:
            buf.append(text[j])
            j += 1
    return "".join(buf), j + 1


def parse_parm_file(text):
    """{name: [comp...]} where comp is ('lit', str, quoted) or ('ch', chname, default).

    Line format:  name<TAB>[ flags<TAB>locks=N ]<TAB>(<TAB>v1<TAB>v2 ...<TAB>)
    Values are whitespace separated; a bare value may itself contain ( ) such as
    `opname(\".\")` - so only a lone ')' closes the list."""
    res = {}
    i, n = 0, len(text)
    line_re = re.compile(r"(?m)^([A-Za-z_][\w#]*)[ \t]+\[[^\]\n]*\][ \t]+\(")
    pos = 0
    while True:
        m = line_re.search(text, pos)
        if not m:
            break
        name = m.group(1)
        j = m.end()
        vals = []
        while j < n:
            c = text[j]
            if c in " \t\r\n":
                j += 1
                continue
            if c == ")":
                j += 1
                break
            if c == '"':
                v, j = _read_quoted(text, j)
                vals.append(("lit", v, True))
            elif c == "[":
                k = text.index("]", j)
                inner = text[j + 1:k].split()
                vals.append(("ch", inner[0] if inner else "", inner[1] if len(inner) > 1 else ""))
                j = k + 1
            else:
                k = j
                while k < n and text[k] not in " \t\r\n":
                    k += 1
                vals.append(("lit", text[j:k].replace('\\"', '"'), False))
                j = k
        res[name] = vals
        pos = j
    return res


def parse_chn_file(text):
    """{chname: {'exprs': [...], 'segments': n, 'lengths': [...], 'values': [...], 'lang': ...}}"""
    res = {}
    for m in re.finditer(r"channel\s+(\S+)\s*\{", text):
        name = m.group(1)
        # find matching brace
        depth, j, inq = 1, m.end(), False
        while j < len(text) and depth:
            c = text[j]
            if c == "\\":          # escapes occur inside AND outside quotes (bare expr = ch(\"x\"))
                j += 2
                continue
            if inq:
                if c == '"':
                    inq = False
            elif c == '"':
                inq = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        body = text[m.end():j - 1]
        segs = re.findall(r"segment\s*\{", body)
        exprs = []
        for em in re.finditer(r'expr\s*=\s*("(?:[^"\\]|\\.)*"|\S+)', body):
            e = em.group(1)
            if e.startswith('"'):
                e = e[1:-1]
            e = e.replace('\\"', '"').replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", "\\")
            exprs.append(e)
        lengths = re.findall(r"length\s*=\s*(\S+)", body)
        values = re.findall(r"\bvalue\s*=\s*([^\n}]+)", body)
        lang = "python" if re.search(r"\blanguage\s*=\s*python|\bpython\b", body.split("segment")[0]) else "hscript"
        if re.search(r"options\s*=\s*\{[^}]*\bpython\b", body):
            lang = "python"
        res[name] = {"exprs": exprs, "segments": len(segs), "lengths": lengths,
                     "values": [v.strip() for v in values], "lang": lang}
    return res


def parse_def_file(text):
    d = {"inputs": [], "flags": {}, "comment": "", "position": None, "color": None}
    m = re.search(r"^comment\s+(.*)$", text, re.M)
    if m:
        c = m.group(1).strip()
        if c.startswith('"'):
            t = tokenize(c, newlines=False)
            c = t[0][1] if t else ""
        d["comment"] = c
    m = re.search(r"^position\s+(\S+)\s+(\S+)", text, re.M)
    if m:
        d["position"] = (m.group(1), m.group(2))
    m = re.search(r"^flags\s*=\s*(.*)$", text, re.M)
    if m:
        toks = m.group(1).split()
        for k in range(0, len(toks) - 1, 2):
            d["flags"][toks[k]] = toks[k + 1]
    m = re.search(r"^color\s+UT_Color\s+RGB\s+(\S+)\s+(\S+)\s+(\S+)", text, re.M)
    if m:
        d["color"] = tuple(m.group(i) for i in (1, 2, 3))
    m = re.search(r"^inputs\s*\n\{\n(.*?)\n\}", text, re.M | re.S)
    if m:
        for line in m.group(1).split("\n"):
            p = line.split()
            if len(p) >= 2 and p[0].isdigit() and p[1] not in ('""', "''"):
                d["inputs"].append({"index": int(p[0]), "src": p[1],
                                    "out": p[2] if len(p) > 2 else "0"})
    return d


def parse_init(text):
    d = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            d[k.strip()] = v.strip()
    return d


# --------------------------------------------------------------------------
# Network walk
# --------------------------------------------------------------------------

KNOWN_EXT = {"def", "init", "parm", "chn", "userdata", "order", "net", "inp", "spareparmdef",
             "networkdotinit", "netboxinit", "postitinit", "netbox", "multiparm", "postitdef",
             "outputinfos", "alias"}
# Remaining sibling files are payload: .gdelta = stored geometry delta of an Edit/Paint/Sculpt
# style node (a hand edit); .data / .chop / .cop2 = locked or stashed cooked data.


def _child_names(dirpath, base):
    """Children of a sub-network, in saved order when an .order file exists."""
    order = os.path.join(dirpath, base + ".order")
    names = []
    if os.path.exists(L(order)):
        lines = read_text(order).splitlines()
        names = [l.strip() for l in lines[1:] if l.strip()]
    sub = os.path.join(dirpath, base)
    if os.path.isdir(L(sub)):
        on_disk = sorted({f.rsplit(".", 1)[0] for f in os.listdir(L(sub))
                          if f.endswith(".init")})
        for nm in on_disk:
            if nm not in names:
                names.append(nm)
    return names


def load_node(dirpath, name, relpath):
    base = os.path.join(dirpath, name)
    node = {"name": name, "path": relpath, "children": [], "extra_files": [], "dots": [],
            "netboxes": [], "stickies": [], "dir": dirpath}
    init = parse_init(read_text(base + ".init")) if os.path.exists(L(base + ".init")) else {}
    node["type"] = init.get("type", "?")
    node["matchesdef"] = init.get("matchesdef")
    node["def"] = parse_def_file(read_text(base + ".def")) if os.path.exists(L(base + ".def")) else parse_def_file("")
    node["parms"] = parse_parm_file(read_text(base + ".parm")) if os.path.exists(L(base + ".parm")) else {}
    node["chn"] = parse_chn_file(read_text(base + ".chn")) if os.path.exists(L(base + ".chn")) else {}
    sp = base + ".spareparmdef"
    if os.path.exists(L(sp)):
        txt = read_text(sp)
        node["spare_raw"] = txt
        node["spare_items"] = ds_items(parse_dialogscript("{\n" + txt + "\n}"))
    # extra sibling files for this node (locked geometry .data, .bgeo, etc.)
    for f in os.listdir(L(dirpath)):
        if f.startswith(name + ".") and os.path.isfile(L(os.path.join(dirpath, f))):
            ext = f[len(name) + 1:]
            if ext not in KNOWN_EXT:
                node["extra_files"].append(f)
    subdir = os.path.join(dirpath, name)
    if os.path.isdir(L(subdir)):
        for cn in _child_names(dirpath, name):
            if os.path.exists(L(os.path.join(subdir, cn + ".init"))):
                node["children"].append(load_node(subdir, cn, relpath + "/" + cn))
        for f in sorted(os.listdir(L(subdir))):
            fp = os.path.join(subdir, f)
            if f.endswith(".networkdotinit"):
                try:
                    node["dots"].append((f[:-len(".networkdotinit")], json.loads(read_text(fp))))
                except Exception:
                    pass
            elif f.endswith(".postitinit") or f.endswith(".netboxinit"):
                node["stickies" if f.endswith(".postitinit") else "netboxes"].append(
                    (f.rsplit(".", 1)[0], read_text(fp)))
    return node


def walk(node):
    yield node
    for c in node["children"]:
        yield from walk(c)


def load_definition(defdir):
    """Load one operator definition expanded by hotl -X."""
    d = {"defdir": defdir, "sections": [], "root": None}
    sl = os.path.join(defdir, "Sections.list")
    if os.path.exists(L(sl)):
        for line in read_text(sl).splitlines():
            if "\t" in line:
                disk, sec = line.split("\t", 1)
                d["sections"].append((disk, sec))
    ds = os.path.join(defdir, "DialogScript")
    d["dialogscript_raw"] = read_text(ds) if os.path.exists(L(ds)) else ""
    stmts = parse_dialogscript(d["dialogscript_raw"]) if d["dialogscript_raw"] else []
    d["header"] = ds_header(stmts)
    d["items"] = ds_items(stmts)
    cdir = os.path.join(defdir, "Contents.dir")
    if os.path.isdir(L(cdir)):
        d["root"] = load_node(cdir, "hdaroot", "")
        dd = os.path.join(cdir, ".OPdummydefs")
        d["dummydefs"] = {}
        for nm in (".OPdummydefs", ".OPdummydefs_nc"):
            dd = os.path.join(cdir, nm)
            if os.path.exists(L(dd)):
                with open(L(dd), "rb") as f:
                    d["dummydefs"].update(dialogscripts_in_blob(f.read()))
        d["noncommercial"] = os.path.exists(L(os.path.join(cdir, ".OPdummydefs_nc")))
    return d


def find_defdirs(extract_dir):
    out = []
    for f in sorted(os.listdir(L(extract_dir))):
        p = os.path.join(extract_dir, f)
        if os.path.isdir(L(p)) and os.path.exists(L(os.path.join(p, "Sections.list"))):
            out.append(p)
    return out


# --------------------------------------------------------------------------
# Library index (latest version per tool)
# --------------------------------------------------------------------------

def _vkey(v):
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.]", v))


def library_files():
    files = []
    for dp, dn, fn in os.walk(LIB):
        dpn = dp.replace("\\", "/") + "/"
        if any(s.lower() in dpn.lower() for s in SKIP_DIRS):
            continue
        dn[:] = [x for x in dn if not x.lower().startswith(("backup", "_bak", "_archive", "old"))]
        for f in fn:
            if f.lower().endswith((".hda", ".otl")):
                files.append(dpn + f)
    return files


def stock_type_names():
    """Every op type Houdini 22.0.368 ships, from $HFS/houdini/config/Dialogs/<CAT>/ filenames
    (e.g. polybevel-3.0 -> polybevel::3.0) plus OPlib*.hda DialogScripts."""
    names = set()
    root = HFS + "/houdini/config/Dialogs"
    for cat in os.listdir(root):
        for f in os.listdir(os.path.join(root, cat)):
            base = re.sub(r"\.\d+$", "", f)
            m = re.match(r"^(.*?)-(\d+(?:\.\d+)*)$", base)
            names.add(m.group(1) + "::" + m.group(2) if m else base)
    return names


# --------------------------------------------------------------------------
# Non-commercial (HouNC) Contents - hotl -X cannot expand these ("ERROR?? 0 blocks")
# --------------------------------------------------------------------------

def is_hounc(contents_bytes):
    return contents_bytes[4:10] == b"HouNC\x1a" or contents_bytes[:6] == b"HouNC\x1a"


def unpack_hounc(contents_bytes, contents_dir):
    """Unpack a gunzipped HouNC Contents stream into the same <name> files hotl -X writes.

    Layout observed on AB.CommercialSignGenerator.4.8.hda (saved 2026-09-14, uncommitted):
      4-byte little-endian length, then entries  b"HouNC\x1a" + 28 hex chars + name + NUL + data,
      data running to the next b"HouNC\x1a". Stock DialogScripts appear under the anonymous name
      NON_COMMERCIAL_FILE!!! - they are written to .OPdummydefs_nc (text) instead.
    Returns the number of files written."""
    b = contents_bytes
    marks = [m.start() for m in re.finditer(rb"HouNC\x1a", b)]
    n, nc_ds = 0, []
    for k, i in enumerate(marks):
        nend = b.index(b"\0", i + 34)
        name = b[i + 34:nend].decode("utf-8", "replace")
        end = marks[k + 1] if k + 1 < len(marks) else len(b)
        data = b[nend + 1:end]
        if name == "NON_COMMERCIAL_FILE!!!":
            nc_ds.append(data)
            continue
        p = os.path.join(contents_dir, name)
        os.makedirs(L(os.path.dirname(p)), exist_ok=True)
        with open(L(p), "wb") as f:
            f.write(data)
        n += 1
    if nc_ds:
        with open(L(os.path.join(contents_dir, ".OPdummydefs_nc")), "wb") as f:
            f.write(b"\n".join(nc_ds))
    return n
