"""publish_37.py -- copy the staged AB.DowntownBuilding.3.7.hda into the library. Plain Python, no Houdini.

    python U:/AB_Standardization/phase_b3/publish_37.py

Refuses while a Houdini GUI is running: overwriting an asset file that a live session has loaded is unsafe.
"""
import shutil, subprocess, sys, hashlib
SRC = "U:/AB_Standardization/phase_b3/staging/AB.DowntownBuilding.3.7.hda"
DST = "U:/Git/AssetBashTools/Sops/Buildings/AB.DowntownBuilding.3.7.hda"
running = [l.split()[0] for l in subprocess.run(["tasklist"], capture_output=True, text=True).stdout.splitlines()
           if l.lower().startswith(("houdini", "hindie", "happrentice"))]
if running and "--force" not in sys.argv:
    sys.exit(f"REFUSED: Houdini is running ({sorted(set(running))}). Close it, then run this again.")
shutil.copyfile(SRC, DST)
print("published", DST, hashlib.md5(open(DST, "rb").read()).hexdigest())
