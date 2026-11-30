"""Repair 'fused literal' expressions such as  ch("../x")0000000000000004  inside an AB HDA.

Run inside Houdini via exec() with FUSE_TYPE set (e.g. 'AB::MailBoxGenerator::2.0').
For every expression with 6+ digits glued after a closing parenthesis: evaluate, strip the digits, evaluate
again. The asset is saved only if every value is unchanged and the tool's polygon/point counts and bounds match.
Result in _result.
"""
import re, hou

RX = re.compile(r"\)(\d{6,})|\)(\d+)\s*$")  # long digit runs anywhere, or any digits glued to the end
g = hou.node('/obj/AB_CookTest')
t = FUSE_TYPE
short = t.split('::')[1]


def stats(n):
    try:
        n.cook(force=True)
    except Exception:
        return ('COOKFAIL', [e[:80] for e in n.errors()])
    geo = n.geometry()
    return (geo.intrinsicValue('primitivecount'), geo.intrinsicValue('pointcount'), [round(v, 5) for v in geo.boundingBox().sizevec()])


n = g.node('FUSE_' + short) or g.createNode(t, 'FUSE_' + short)
if n.type().minNumInputs() > 0 and not n.inputs():
    n.setInput(0, g.node('TEST_WallQuad'))
n.syncDelayedDefinition()
before = stats(n)
n.allowEditingOfContents()  # so isInsideLockedHDA() is true only for nested locked assets
found = []
for c in n.allSubChildren():
    if c.isInsideLockedHDA():
        continue
    for p in c.parms():
        try:
            if not p.keyframes():
                continue
            e = p.expression()
        except Exception:
            continue
        if RX.search(e):
            found.append((c, p, e))
res = {'tool': short, 'found': len(found), 'before': before, 'changes': [], 'saved': False}
if found:
    n.allowEditingOfContents()
    ok = True
    for c, p, e in found:
        try:
            a = p.eval()
        except Exception as ex:
            a = 'ERR ' + str(ex)[:40]
        new = RX.sub(")", e)
        lang = p.expressionLanguage()
        p.setExpression(new, lang)
        try:
            b = p.eval()
        except Exception as ex:
            b = 'ERR ' + str(ex)[:40]
        same = (a == b) or (isinstance(a, float) and isinstance(b, float) and abs(a - b) < 1e-9)
        ok = ok and same
        res['changes'].append((c.path().replace(n.path(), ''), p.name(), e[-60:], a, b, same))
    after = stats(n)
    res['after'] = after
    if ok and after == before:
        d = n.type().definition()
        d.updateFromNode(n)
        n.matchCurrentDefinition()
        res['saved'] = n.matchesCurrentDefinition()
n.destroy()
_result = res
