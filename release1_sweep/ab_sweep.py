# Parameter / style sweep for AB tools. Run repeatedly via exec(); state lives in hou.session.
# Set SWEEP_TOOL (type name) and SWEEP_BUDGET (seconds) in globals before exec.
import time, json, math, hou

PT = hou.parmTemplateType
T0 = time.time()
g = hou.node('/obj/AB_CookTest')
if not hasattr(hou.session, 'sweep'):
    hou.session.sweep = {}
S = hou.session.sweep
tool = SWEEP_TOOL
budget = SWEEP_BUDGET
short = tool.split('::')[1]


def visible(p):
    try:
        return not (p.isHidden() or p.isDisabled())
    except Exception:
        return True


def scalar_parms(n):
    out = []
    for p in n.parms():
        t = p.parmTemplate()
        if t.isHidden() or t.numComponents() != 1:
            continue
        if t.type() in (PT.Menu, PT.Toggle, PT.Int, PT.Float):
            out.append(p)
    return out


def values_for(p):
    t = p.parmTemplate()
    if t.type() == PT.Menu:
        return list(range(len(t.menuItems())))
    if t.type() == PT.Toggle:
        return [0, 1]
    lo, hi = t.minValue(), t.maxValue()
    if lo == hi:
        return []
    if t.type() == PT.Int:
        hi = min(hi, 64)  # keep division counts sane
        if hi - lo <= 8:  # small ranges are usually type selectors: try every value
            return list(range(int(lo), int(hi) + 1))
        return [int(lo), int(hi)]
    return [float(lo), float(hi)]


def check(n):
    r = {}
    t = time.time()
    try:
        n.cook(force=True)
    except Exception as e:
        r['exc'] = str(e)[:80]
    r['sec'] = round(time.time() - t, 2)
    errs = n.errors()
    if errs:
        r['errors'] = [e[:160] for e in errs][:2]
    try:
        geo = n.geometry()
    except Exception:
        geo = None
    if geo is None:
        r['nogeo'] = True
        return r
    np_ = geo.intrinsicValue('primitivecount')
    r['prims'] = np_
    if np_ == 0:
        r['empty'] = True
        return r
    a = geo.findPrimAttrib('name')
    if a is None:
        r['noname'] = True
    else:
        vals = geo.primStringAttribValues('name')
        un = vals.count('')
        if un:
            r['unnamed'] = un
        bad = sorted(x for x in set(vals) if '/' in x or ' ' in x)
        if bad:
            r['badnames'] = bad[:4]
    bb = geo.boundingBox()
    sz = bb.sizevec()
    if any(math.isnan(v) or v > 200 for v in sz):
        r['hugebbox'] = [round(v, 1) for v in sz]
    return r


def is_fail(r):
    return any(k in r for k in ('exc', 'errors', 'nogeo', 'empty', 'noname', 'unnamed', 'badnames', 'hugebbox')) or r.get('sec', 0) > 8


st = S.get(tool)
node = g.node('SW_' + short)
if st is None or node is None:
    if node:
        node.destroy()
    node = g.createNode(tool, 'SW_' + short)
    if node.type().minNumInputs() > 0 or short in ('DoorsCreateCopies', 'WindowsCreateCopies'):
        node.setInput(0, g.node('TEST_WallQuad'))
    parms = scalar_parms(node)
    singles = []
    for p in parms:
        d = p.eval()
        for v in values_for(p):
            if v != d:
                singles.append(((p.name(), v),))
    menus = [p for p in parms if p.parmTemplate().type() == PT.Menu]
    pairs = []
    for a in menus:
        da = a.eval()
        for va in values_for(a):
            if va == da:
                continue
            for b in menus:
                if b.name() == a.name():
                    continue
                db = b.eval()
                for vb in values_for(b):
                    if vb != db:
                        pairs.append(((a.name(), va), (b.name(), vb)))
    st = {'queue': singles + pairs, 'i': 0, 'fails': [], 'ran': 0, 'skipped': 0, 'singles': len(singles), 'pairs': len(pairs), 'base': check(node), 'maxsec': 0.0}
    S[tool] = st

q = st['queue']
while st['i'] < len(q) and time.time() - T0 < budget:
    combo = q[st['i']]
    st['i'] += 1
    ok = True
    touched = []
    try:
        for name, v in combo:
            p = node.parm(name)
            if p is None or not visible(p):
                ok = False
                break
            p.set(v)
            touched.append(p)
        if ok:
            r = check(node)
            st['ran'] += 1
            st['maxsec'] = max(st['maxsec'], r.get('sec', 0))
            if is_fail(r):
                r['combo'] = [list(c) for c in combo]
                st['fails'].append(r)
        else:
            st['skipped'] += 1
    finally:
        for p in touched:
            p.revertToDefaults()

done = st['i'] >= len(q)
if done and node:
    node.destroy()
_result = {'tool': short, 'done': done, 'i': st['i'], 'total': len(q), 'singles': st['singles'], 'pairs': st['pairs'], 'ran': st['ran'], 'skipped': st['skipped'], 'fails': len(st['fails']), 'maxsec': st['maxsec'], 'base': {k: v for k, v in st['base'].items() if k != 'sec'}}
if done:
    with open(SWEEP_OUT, 'w') as f:
        json.dump({k: {kk: vv for kk, vv in v.items() if kk != 'queue'} for k, v in S.items()}, f, indent=1)
