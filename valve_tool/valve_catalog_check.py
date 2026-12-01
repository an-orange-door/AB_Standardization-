"""valve_catalog_check.py -- cross-checks valve_size_catalog.csv. Standard library; exit 0 = all pass.

    python valve_catalog_check.py
"""
import csv, math, os, sys
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "valve_size_catalog.csv"))))
F = lambda r, k: float(r[k]) if r[k] else None
fails = 0
def check(ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + msg); fails += not ok
# as read from Architectural Graphic Standards fig. 13.44 (gate valve table): A = end to end, B = flange diameter
BOOK_A = {4: 9, 6: 10.5, 8: 11.5, 10: 13, 12: 14}
BOOK_B = {2: 6, 2.5: 7, 3: 7.5, 4: 9, 6: 11, 8: 13.5, 10: 16, 12: 19}
check(all(F(r, "flange_od_in") == BOOK_B[F(r, "nps_in")] for r in rows), "flange OD (flange standard, two web tables) == the book's gate valve column B at all 8 sizes")
check(all(F(r, "gv_end_to_end_in") == BOOK_A[F(r, "nps_in")] for r in rows if r["gv_end_to_end_in"]), "gate valve end to end (manufacturer) == the book's column A at 4, 6, 8, 10, 12")
for r in rows:
    n, od, fo, bc, cnt, bd, bh = (F(r, k) for k in ("nps_in", "pipe_od_in", "flange_od_in", "bolt_circle_in", "bolt_count", "bolt_dia_in", "bolt_hole_in"))
    edge = (fo - bc) / 2 - bh / 2                       # metal outside the bolt hole
    inner = (bc - od) / 2 - bh / 2                      # metal between the hole and the pipe wall
    chord = 2 * (bc / 2) * math.sin(math.pi / cnt)      # centre to centre between neighbouring bolts
    ok = od < bc < fo and edge > 0.2 and inner > 0.1 and chord > 2 * bd and bh > bd and cnt % 4 == 0
    check(ok, f"NPS {r['nps_in']:>4}: pipe {od} < bolt circle {bc} < flange {fo}; edge {edge:.2f}, inner {inner:.2f}, bolt spacing {chord:.2f} > 2 x {bd}; {int(cnt)} bolts (multiple of 4)")
    if r["gv_h_open_in"]:
        travel = F(r, "gv_h_open_in") - F(r, "gv_h_closed_in")
        # each height carries a +/- 1/4 in tolerance on the sheet, so the difference is good to +/- 1/2 in
        check(abs(travel - n) <= 0.5, f"          stem travel open - closed = {travel:.2f} in: the nominal bore ({n}) within the sheet's tolerance (the gate must clear the waterway)")
        check(F(r, "gv_handwheel_in") >= fo * 0.8 and F(r, "gv_h_closed_in") > 2 * fo, f"          handwheel {F(r, 'gv_handwheel_in')} vs flange {fo}; closed height {F(r, 'gv_h_closed_in')} > two flange diameters")
print(f"RESULT: {'PASS' if not fails else 'FAIL'} ({fails} failing)")
sys.exit(1 if fails else 0)
