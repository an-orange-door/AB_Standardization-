"""hython_build_and_test.py -- Phase A1, HEADLESS. Never touches the GUI session.

    hython U:/AB_Standardization/phase_a/hython_build_and_test.py

1. builds AB::OutlineClassify::1.0 (build_outline_classify_hda.py), timing each step;
2. tests a FRESH instance of the installed HDA with test_outline_classify.py (TARGET set);
3. writes phase_a/hython_build_and_test.log.
"""
import hou, time, sys, re

ROOT = "U:/AB_Standardization/phase_a/"
log = []
def say(s):
    log.append(s); print(s); sys.stdout.flush()

t0 = time.time()
g = {"__name__": "build"}
src = open(ROOT + "build_outline_classify_hda.py", encoding="utf-8").read()
src = src.replace("_result = build()", "")          # we call build() ourselves
exec(src, g)

# --- build, step by step (the GUI hang was in this sequence; time every step) -------------------------
import hou
obj = hou.node("/obj")
work = obj.createNode("geo", "PhaseA_HDA")
sub = work.createNode("subnet", "OutlineClassify")
ptg = hou.ParmTemplateGroup()
ptg.append(hou.FloatParmTemplate("QuantiseStep", "Quantise Step", 1, (1e-4,), min=0.0, max=0.01))
ptg.append(hou.ToggleParmTemplate("DissolveCollinear", "Dissolve Collinear", True))
ptg.append(hou.FloatParmTemplate("CollinearAngle", "Collinear Angle", 1, (0.01,), min=0.0, max=5.0))
ptg.append(hou.FloatParmTemplate("FrontDirection", "Front Direction", 3, (0.0, 0.0, 1.0),
                                 naming_scheme=hou.parmNamingScheme.XYZW))
ptg.append(hou.ToggleParmTemplate("DeriveStreetFromFront", "Derive Street From Front", False))
sub.setParmTemplateGroup(ptg)
w = sub.createNode("attribwrangle", "classify")
w.parm("class").set(0)
w.parm("snippet").set(g["VEX"])
w.setInput(0, sub.indirectInputs()[0])
o = sub.createNode("output", "output0"); o.setInput(0, w); o.setDisplayFlag(True)
sub.layoutChildren()
say(f"[{time.time()-t0:6.2f}s] subnet built")

hda_node = sub.createDigitalAsset(name=g["TYPE"], hda_file_name=g["HDA"], description="AB Outline Classify",
                                  min_num_inputs=1, max_num_inputs=1, ignore_external_references=True)
say(f"[{time.time()-t0:6.2f}s] createDigitalAsset done")
d = hda_node.type().definition()
d.setParmTemplateGroup(ptg)
say(f"[{time.time()-t0:6.2f}s] parm template group set on the definition")
d.addSection("Tools.shelf", g["shelf_xml"]())
d.addSection("Help", g["HELP"])
say(f"[{time.time()-t0:6.2f}s] Tools.shelf + Help sections added")
d.updateFromNode(hda_node)
d.save(g["HDA"], hda_node)
say(f"[{time.time()-t0:6.2f}s] saved {g['HDA']}")

# --- fresh instance check --------------------------------------------------------------------------
hou.hda.reloadFile(g["HDA"])
fresh = work.createNode(g["TYPE"], "fresh_instance")
parms = [p.name() for p in fresh.parms()]
d2 = fresh.type().definition()
sub_menu = re.findall(r"<toolSubmenu>(.*?)</toolSubmenu>", d2.sections()["Tools.shelf"].contents())
say(f"[{time.time()-t0:6.2f}s] fresh instance parms: {parms}")
say(f"           submenu {sub_menu}; sections {sorted(d2.sections())}; description '{d2.description()}'")
need = {"QuantiseStep", "DissolveCollinear", "CollinearAngle", "FrontDirectionx", "FrontDirectiony",
        "FrontDirectionz", "DeriveStreetFromFront"}
ok_parms = need.issubset(parms)
say(("PASS" if ok_parms else "FAIL") + " fresh instance carries the full parm interface")
fresh.destroy()

# --- gate against the HDA ----------------------------------------------------------------------------
tg = {"__name__": "test", "TARGET": g["TYPE"]}
tsrc = open(ROOT + "test_outline_classify.py", encoding="utf-8").read()
tsrc = tsrc.replace('LOG = ROOT + "/phase_a/test_outline_classify.log"',
                    'LOG = ROOT + "/phase_a/test_outline_classify_hda.log"')
exec(tsrc, tg)
say(tg["_result"])
say(f"[{time.time()-t0:6.2f}s] done")
open(ROOT + "hython_build_and_test.log", "w").write("\n".join(log) + "\n")
