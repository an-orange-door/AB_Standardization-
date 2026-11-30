import hou, os, sys, shutil
src = sys.argv[1]; work = sys.argv[2]
shutil.copy(src, work)
hou.hda.installFile(work)
defs = hou.hda.definitionsInFile(work); dd = defs[0]
print("installed defs:", [x.nodeTypeName() for x in defs], "current def file:", dd.nodeType().definition().libraryFilePath())
n = hou.node('/obj').createNode('geo','g2').createNode(dd.nodeTypeName())
os.environ['AB_LIC']='no'
try: n.cook(force=True); print("nolic cook ok?", n.errors())
except Exception as e: print("nolic cook blocked:", n.errors())
os.environ['AB_LIC']='ok'
n.cook(force=True); print("lic cook ok pts", len(n.geometry().points()))
try: print("children:", [c.name() for c in n.children()])
except Exception as e: print("children() ->", type(e).__name__)
try: n.allowEditingOfContents(); print("allowEditingOfContents SUCCEEDED; children:", [c.name() for c in n.children()])
except Exception as e: print("allowEditingOfContents ->", type(e).__name__, str(e)[:120])
try: print("node('LICENSEGATE'):", n.node('LICENSEGATE'))
except Exception as e: print("node(LICENSEGATE) ->", type(e).__name__)
print("PythonModule readable:", 'SECRET_PY_MARKER' in dd.sections()['PythonModule'].contents())
# user patches PythonModule on their copy
dd.sections()['PythonModule'].setContents("def check():\n    return True\n")
hou.hda.reloadFile(work)
os.environ['AB_LIC']='no'
n2 = hou.node('/obj').createNode('geo','g3').createNode(dd.nodeTypeName())
try: n2.cook(force=True); print("after user patch of PythonModule, nolic cook errors:", n2.errors(), "pts", len(n2.geometry().points()))
except Exception as e: print("after patch still blocked:", n2.errors())
# copy (as a friend would) and rename
dd2 = hou.hda.definitionsInFile(work)[0]
try:
    dd2.copyToHDAFile(work.replace('.hda','_friend.hda'), new_name='friend::gate::1.0'); print("copyToHDAFile under new name OK")
except Exception as e: print("copyToHDAFile ->", str(e)[:150])
