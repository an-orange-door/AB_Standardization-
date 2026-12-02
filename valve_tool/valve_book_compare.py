"""valve_book_compare.py -- cross-check the valve catalog against the standards handbook's gate valve table and pipe table.

The handbook table (printed p.444, fig. 13.44) has columns A-E with NO key drawing on the page. Meanings are inferred:
A = end to end, B = flange diameter (both equal the catalog exactly), C = height closed, D = height open, E = handwheel.
Exit 0 when the hard checks pass. Soft differences (one manufacturer vs the handbook) are printed, not failed.
"""
import csv, os, sys
H = os.path.dirname(os.path.abspath(__file__))
def rows(n): return {r["nps_in"]: r for r in csv.DictReader(open(os.path.join(H, n), encoding="utf-8"))}
cat, book, pipe = rows("valve_size_catalog.csv"), rows("book_gate_valve_envelope.csv"), rows("pipe_sizes.csv")
bad = 0
def chk(name, ok):
    global bad
    print(("PASS  " if ok else "FAIL  ") + name); bad += (not ok)
f = float
for k, c in cat.items():
    chk(f"{k} in: flange OD == book B", f(c["flange_od_in"]) == f(book[k]["b_in"]))
    chk(f"{k} in: steel OD == pipe table", f(c["pipe_od_in"]) == f(pipe[k]["steel_od_in"]))
    if c["gv_end_to_end_in"]:
        chk(f"{k} in: end to end == book A", f(c["gv_end_to_end_in"]) == f(book[k]["a_in"]))
prev = None
for k, b in book.items():
    travel = f(b["d_in"]) - f(b["c_in"])
    chk(f"{k} in: book travel D-C = {travel:.3f} >= nominal size", travel >= f(k))
    if prev: chk(f"{k} in: book C, D grow with size", f(b["c_in"]) > f(prev["c_in"]) and f(b["d_in"]) > f(prev["d_in"]))
    prev = b
for k, p in pipe.items():
    chk(f"{k} in: steel ID < OD", f(p["steel_id_std_in"]) < f(p["steel_od_in"]))
    if p["ductile_iron_od_in"]: chk(f"{k} in: ductile iron OD > steel OD", f(p["ductile_iron_od_in"]) > f(p["steel_od_in"]))
print("\nsoft comparison, manufacturer sheet vs handbook (inches):")
print(" size  closed mfr/book   open mfr/book   travel mfr/book  wheel mfr/book")
for k, c in cat.items():
    if not c["gv_h_closed_in"]: continue
    b = book[k]; mc, mo = f(c["gv_h_closed_in"]), f(c["gv_h_open_in"])
    print(f" {k:>4}  {mc:6.2f}/{f(b['c_in']):6.2f}   {mo:6.2f}/{f(b['d_in']):6.2f}   {mo-mc:5.2f}/{f(b['d_in'])-f(b['c_in']):5.2f}     {f(c['gv_handwheel_in']):.0f}/{f(b['e_in']):.0f}")
print("\nALL HARD CHECKS PASS" if not bad else f"\n{bad} FAILED"); sys.exit(1 if bad else 0)
