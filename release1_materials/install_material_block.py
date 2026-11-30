"""Install the shared MaterialStyle block into an AB generator (run inside Houdini).

Contract:  0 Principled -> shop_materialpath   1 Unreal -> unreal_material   2 USD -> zones (s@name) only

The block is plain nodes (no Python, no JSON at cook time) so it survives black-boxing:
    <source> -> AB_MatPrincipled (Material SOP, by @name=)        -> AB_MatSwitch -> AB_MatStrip -> output
             -> AB_UE_<Family> ... (attribcreate unreal_material) ->
             -> (source, untouched)                               ->
Principled shaders live in the matnet AB_mats, one per material family.
Unreal paths are promoted to an "Unreal Materials" folder so a user can retarget them.

Usage (node must be an unlocked instance of the HDA):
    install(node, families)        # then definition.updateFromNode(node) when approved
families = {
    'Galvanized': {'zones': ['HW_Bolt', 'HW_Nut'], 'unreal': "/Game/...", 'basecolor': (r, g, b),
                   'rough': 0.4, 'metallic': 1.0, 'emit': 0.0, 'textures': {'basecolor': path, 'rough': path, 'normal': path}},
}
"""
import hou

MENU = (('0', 'Principled'), ('1', 'Unreal'), ('2', 'USD'))
STRIP_EXPR = ('ifs(ch("../MaterialStyle") == 2, "shop_materialpath unreal_material", '
              'ifs(ch("../MaterialStyle") == 1, "shop_materialpath", "unreal_material"))')


def _group(zones):
    return ' '.join('@name=%s' % z for z in zones)


def ensure_interface(node, families):
    """Standard MaterialStyle menu + one string parm per Unreal material, on the DEFINITION."""
    d = node.type().definition()
    ptg = d.parmTemplateGroup()
    menu = hou.MenuParmTemplate('MaterialStyle', 'Material Style', [m[0] for m in MENU], [m[1] for m in MENU], default_value=0)
    menu.setHelp('Principled writes shop_materialpath. Unreal writes unreal_material. USD leaves only the zone names (s@name).')
    if ptg.find('MaterialStyle'):
        ptg.replace('MaterialStyle', menu)
    else:
        first = ptg.entries()[0]
        ptg.insertBefore(first, menu)
    folder = ptg.find('AB_UnrealMaterials')
    if folder:
        ptg.remove('AB_UnrealMaterials')
    folder = hou.FolderParmTemplate('AB_UnrealMaterials', 'Unreal Materials', folder_type=hou.folderType.Collapsible)
    folder.setConditional(hou.parmCondType.HideWhen, '{ MaterialStyle != 1 }')
    for fam in sorted(families):
        s = hou.StringParmTemplate('UE_MAT_' + fam, fam, 1, default_value=(families[fam].get('unreal', ''),))
        s.setHelp('Unreal material assigned to: ' + ', '.join(families[fam]['zones']))
        folder.addParmTemplate(s)
    ptg.append(folder)
    d.setParmTemplateGroup(ptg)


def install(node, families, prefix='AB_'):
    ensure_interface(node, families)
    out = [c for c in node.children() if c.type().name() == 'output']
    if len(out) != 1:
        raise hou.Error('expected exactly one output node, found %d' % len(out))
    out = out[0]
    # remove a previous install, restoring the wire
    old = [c for c in node.children() if c.name().startswith(prefix + 'Mat') or c.name().startswith(prefix + 'UE_') or c.name() == prefix + 'mats']
    if old:
        strip = node.node(prefix + 'MatStrip')
        prin = node.node(prefix + 'MatPrincipled')
        if strip and prin and prin.inputs():
            out.setInput(0, prin.inputs()[0])
        for c in old:
            c.destroy()
    src = out.inputs()[0]
    x, y = src.position()

    mats = node.createNode('matnet', prefix + 'mats')
    mats.setPosition(hou.Vector2(x - 4, y - 2))
    for fam, spec in sorted(families.items()):
        sh = mats.createNode('principledshader::2.0', fam)
        sh.parmTuple('basecolor').set(spec.get('basecolor', (0.5, 0.5, 0.5)))
        sh.parm('rough').set(spec.get('rough', 0.5))
        sh.parm('metallic').set(spec.get('metallic', 0.0))
        if spec.get('emit'):
            sh.parmTuple('emitcolor').set(spec.get('basecolor', (1, 1, 1)))
            sh.parm('emitint').set(spec['emit'])
        tex = spec.get('textures', {})
        if tex.get('basecolor'):
            sh.parm('basecolor_useTexture').set(1)
            sh.parm('basecolor_texture').set(tex['basecolor'])
        if tex.get('rough'):
            sh.parm('rough_useTexture').set(1)
            sh.parm('rough_texture').set(tex['rough'])
        if tex.get('normal'):
            sh.parm('baseBumpAndNormal_enable').set(1)
            sh.parm('baseNormal_texture').set(tex['normal'])
    for i, c in enumerate(mats.children()):
        c.setPosition(hou.Vector2(0, -i))

    prin = node.createNode('material', prefix + 'MatPrincipled')
    prin.setInput(0, src)
    prin.setPosition(hou.Vector2(x - 2, y - 2))
    fams = sorted(families)
    prin.parm('num_materials').set(len(fams))
    for i, fam in enumerate(fams, 1):
        prin.parm('group%d' % i).set(_group(families[fam]['zones']))
        prin.parm('shop_materialpath%d' % i).set('../%smats/%s' % (prefix, fam))

    prev = src
    for i, fam in enumerate(fams):
        a = node.createNode('attribcreate::2.0', prefix + 'UE_' + fam)
        a.setInput(0, prev)
        a.setPosition(hou.Vector2(x + 2, y - 1 - i))
        a.parm('group').set(_group(families[fam]['zones']))
        a.parm('grouptype').set('prims')
        a.parm('name1').set('unreal_material')
        a.parm('class1').set('primitive')
        a.parm('type1').set('index')
        a.parm('string1').setExpression('chs("../UE_MAT_%s")' % fam, hou.exprLanguage.Hscript)
        prev = a
    depth = max(2, len(fams) + 1)

    sw = node.createNode('switch', prefix + 'MatSwitch')
    sw.setPosition(hou.Vector2(x, y - depth - 1))
    sw.setInput(0, prin)
    sw.setInput(1, prev)
    sw.setInput(2, src)
    sw.parm('input').setExpression('ch("../MaterialStyle")')

    strip = node.createNode('attribdelete', prefix + 'MatStrip')
    strip.setInput(0, sw)
    strip.setPosition(hou.Vector2(x, y - depth - 2))
    strip.parm('primdel').setExpression(STRIP_EXPR)
    strip.setComment('MaterialStyle contract: 0 shop_materialpath, 1 unreal_material, 2 zones only')
    strip.setGenericFlag(hou.nodeFlag.DisplayComment, True)

    out.setInput(0, strip)
    out.setPosition(hou.Vector2(x, y - depth - 3))
    return strip


def verify(node):
    """Cook every mode and report what is emitted. Use before and after an install."""
    res = {}
    p = node.parm('MaterialStyle')
    for i, lab in enumerate(p.menuLabels()):
        p.set(i)
        node.cook(force=True)
        geo = node.geometry()
        r = {'errors': len(node.errors())}
        names = geo.primStringAttribValues('name') if geo.findPrimAttrib('name') else []
        for an in ('shop_materialpath', 'unreal_material'):
            if geo.findPrimAttrib(an):
                v = geo.primStringAttribValues(an)
                missing = sorted(set(n for n, m in zip(names, v) if not m))
                r[an] = {'materials': len(set(v) - {''}), 'unassigned_prims': v.count(''), 'unassigned_zones': missing}
        res[lab] = r
    p.set(0)
    return res
