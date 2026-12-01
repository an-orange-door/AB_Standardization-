"""Numeric checks for architecture_rules_v001.md.

Every figure marked [derived] in the document is reproduced here.
Pure Python, no dependencies. Run:  python architecture_rules_check_v001.py
A line ending in FAIL means the document's arithmetic is wrong; a line ending
in MISMATCH means the SOURCE's own numbers do not close (reported, not fixed).
"""
from fractions import Fraction as F
import math

failures = 0


def hdr(s):
    print("\n=== " + s + " ===")


def check(label, got, want, tol=1e-9):
    global failures
    ok = abs(float(got) - float(want)) <= tol
    if not ok:
        failures += 1
    print(f"  {label:<58} {float(got):>10.4f}  want {float(want):>10.4f}  {'OK' if ok else 'FAIL'}")


def compare(label, got, stated):
    """Source-consistency check: report, never counted as a failure."""
    same = abs(float(got) - float(stated)) < 1e-9
    print(f"  {label:<58} {float(got):>10.4f}  text {float(stated):>10.4f}  {'agrees' if same else 'MISMATCH'}")


# ------------------------------------------------------------------ §1.1
hdr("§1.1 Vitruvius Doric front division (module = triglyph width)")
tri, met = F(1), F(3, 2)
pitch = tri + met                       # 2.5 modules
col = F(2)                              # column = 2 modules
side_dia, centre_dia = 3 * pitch, 4 * pitch   # 2 triglyphs per side bay, 3 in centre
compare("diastyle tetrastyle front (modules)", side_dia * 2 + centre_dia + col, 27)
compare("diastyle hexastyle front (modules)", side_dia * 4 + centre_dia + col, 42)
side_sys, centre_sys = 2 * pitch, 3 * pitch   # 1 triglyph per side bay; centre 3 tri + 3 met
compare("systyle tetrastyle front (modules)", side_sys * 2 + centre_sys + col, 23)
compare("systyle hexastyle front (modules), text implies 35", side_sys * 4 + centre_sys + col, 35)

# ------------------------------------------------------------------ §1.2
hdr("§1.2 entablature weight, Vignola vs Palladio, 10 D Corinthian")
vig, pal = F(10) / 4, F(10) / 5
check("Vignola entablature (D)", vig, 2.5)
check("Palladio entablature (D)", pal, 2.0)
check("Vignola heavier by (fraction)", vig / pal - 1, 0.25)

hdr("§1.2 Palladio Doric: parts vs headline 1/4 (module = D/2)")
parts = F(1) + F(3, 2) + F(7, 6)        # architrave + frieze + cornice
check("sum of parts (modules)", parts, F(11, 3))
compare("1/4 of 17 1/3-module pilaster column", F(52, 3) / 4, parts)
compare("1/4 of 15-module free column (7.5 D)", F(15) / 4, parts)
compare("1/4 of 16-module free column (8 D)", F(16) / 4, parts)

hdr("§1.2 Vignola 19-part rule")
c = F(12)
check("pedestal = column/3", c / 3, 4)
check("entablature = column/4", c / 4, 3)
check("total parts", c / 3 + c + c / 4, 19)
check("no pedestal: column 4 + entablature 1 = 5", F(4) + F(4) / 4, 5)
for name, hd in [("Tuscan", 7), ("Doric", 8), ("Ionic", 9), ("Corinthian", 10), ("Composite", 10)]:
    tot = F(hd) * F(19, 12)
    print(f"  order height with pedestal, {name:<11} {float(tot):6.3f} D  (column {hd} D)")

hdr("§1.2 diminution bands: Vitruvius III.3.12 vs Palladio I.13 (top/bottom diameter)")
vit = [("<=15 ft", F(5, 6)), ("15-20", F(11, 13)), ("20-30", F(6, 7)), ("30-40", F(13, 15)), ("40-50", F(7, 8))]
pal = [("15 ft", F(11, 13)), ("15-20", F(13, 14)), ("20-30", F(7, 8))]
for (b, r) in vit:
    print(f"  Vitruvius {b:<8} top = {float(r):.4f} D")
for (b, r) in pal:
    print(f"  Palladio  {b:<8} top = {float(r):.4f} D")
compare("Palladio at 15 ft equals Vitruvius 15-20 band", F(11, 13), F(11, 13))
# Same-height comparison: Palladio 15 ft vs Vitruvius <=15; 15-20 vs 15-20; 20-30 vs 20-30
same_h = [(pal[0][1], vit[0][1]), (pal[1][1], vit[1][1]), (pal[2][1], vit[2][1])]
print("  -> at the same height Palladio tapers less (larger top ratio): "
      + str(all(pp >= vv for pp, vv in same_h)))
mono_v = all(vit[i][1] <= vit[i + 1][1] for i in range(len(vit) - 1))
mono_p = all(pal[i][1] <= pal[i + 1][1] for i in range(len(pal) - 1))
print(f"  -> Vitruvius table monotonic (taller = less taper): {mono_v}")
print(f"  -> Palladio table (as printed in Ware) monotonic: {mono_p}"
      + ("" if mono_p else "   MISMATCH: 15-20 ft band 6.5/7 = 0.929 > 20-30 ft band 7/8 = 0.875"))
print(f"     if the 15-20 band read 6.5/7.5 (= Vitruvius 30-40) = {float(F(13, 15)):.4f}, monotonic: "
      + str(F(11, 13) <= F(13, 15) <= F(7, 8)))

# ------------------------------------------------------------------ §1.3
hdr("§1.3 Vitruvius eustyle fronts (columns 1 D, side bays 2.25, centre 3)")
for n, stated in [(4, F(23, 2)), (6, 18), (8, F(49, 2))]:
    front = n * 1 + (n - 2) * F(9, 4) + 3
    compare(f"{n}-column front (D)", front, stated)

hdr("§1.3 Ware: frieze pitch quantises the bay")
pitch_d = {"Doric": F(5, 4), "Ionic": F(1, 6), "Corinthian": F(2, 3), "Composite(Vignola)": F(1, 4)}
check("monotriglyph on centres = 2 pitches", 2 * pitch_d["Doric"], 2.5)
check("monotriglyph clear", 2 * pitch_d["Doric"] - 1, 1.5)
check("ditriglyph on centres = 3 pitches", 3 * pitch_d["Doric"], 3.75)
check("ditriglyph clear", 3 * pitch_d["Doric"] - 1, 2.75)
check("modern eustyle 3 1/3 D = 20 dentils", F(10, 3) / pitch_d["Ionic"], 20)
check("modern eustyle 3 1/3 D = 5 modillions", F(10, 3) / pitch_d["Corinthian"], 5)
check("coupled 1.5 D = 9 dentils", F(3, 2) / pitch_d["Ionic"], 9)


def quantise(target, p):
    return p * math.ceil(target / p)


for o, p in pitch_d.items():
    print(f"  bay for 6.0 D target, {o:<20} -> {float(quantise(F(6), p)):.4f} D")

# ------------------------------------------------------------------ §1.4
hdr("§1.4 superposition, scale 5/6 per storey")
s = F(5, 6)
for k, (name, hd) in enumerate([("Tuscan", 7), ("Doric", 8), ("Ionic", 9), ("Corinthian", 10), ("Composite", 10)]):
    print(f"  storey {k} {name:<11} scale {float(s**k):.4f}  relative height {float(hd * s**k):.3f}")
check("eustyle 3 1/3 on centres x 6/5 = diastyle 4", F(10, 3) * F(6, 5), 4)
check("monotriglyph 2.5 x 6/5 = systyle 3", F(5, 2) * F(6, 5), 3)
check("coupled 4/3 x 6/5 (Ware: 1 3/5)", F(4, 3) * F(6, 5), F(8, 5))

# ------------------------------------------------------------------ §1.5
hdr("§1.5 Roman arch pier axes vs frieze pitch (Ware / Chambers)")
cases = [
    ("Doric, no pedestal 6 1/4 D", F(25, 4), "Doric", 5),
    ("Ionic, no pedestal 6 1/2 D", F(13, 2), "Ionic", 39),
    ("Corinthian, no pedestal 6 2/3 D", F(20, 3), "Corinthian", 10),
    ("Doric, pedestal 7 1/2 D", F(15, 2), "Doric", 6),
    ("Ionic, pedestal 8 D", F(8), "Ionic", 48),
    ("Corinthian, pedestal 8 2/3 D", F(26, 3), "Corinthian", 13),
]
for label, axes, order, n in cases:
    check(label + " / pitch", axes / pitch_d[order], n)
check("Doric arch opening = axes - pier 2 D", F(25, 4) - 2, F(17, 4))
check("superposed Doric 6 1/4 = 5/6 x 7 1/2", F(5, 6) * F(15, 2), F(25, 4))
check("Ionic 6 2/3 = 5/6 x 8", F(5, 6) * 8, F(20, 3))
check("Corinthian 8 D = 12 modillions", F(8) / pitch_d["Corinthian"], 12)
check("Ionic Palladian motive 9 = 6/5 x 7 1/2", F(6, 5) * F(15, 2), 9)

# ------------------------------------------------------------------ §1.6
hdr("§1.6 Palladio's window rule, worked example (room 18 x 30 ft)")
B, L = F(18), F(30)
check("room ratio 'two thirds more' = 5:3", L / B, F(5, 3))
w = B / F(9, 2)
h = 2 * w + w / 6
check("window width (ft)", w, 4)
check("window height (ft)", h, F(26, 3))
check("H/W", h / w, F(13, 6))
print(f"  width within [B/5, B/4] = [{float(B/5)}, {float(B/4)}]: {B/5 <= w <= B/4}")
check("2nd storey window height (ft) = 5/6", h * F(5, 6), F(65, 9))
check("3rd storey window height (ft) = (5/6)^2", h * F(25, 36), F(325, 54))

# ------------------------------------------------------------------ §1.11
hdr("§1.11 Palladio vault heights: three means (his example 9 x 4 ft)")
a, b = 9.0, 4.0
A, G, H = (a + b) / 2, math.sqrt(a * b), 2 * a * b / (a + b)
check("geometric mean (Palladio: 6 ft)", G, 6)
print(f"  arithmetic {A:.3f}  geometric {G:.3f}  harmonic {H:.3f}  ordered H<=G<=A: {H <= G <= A}")

# ------------------------------------------------------------------ §2.4
hdr("§2.4 Modulor: exact terms vs Le Corbusier's rounded values (cm)")
phi = (1 + 5 ** 0.5) / 2
# Published values: 183/113 and 226 from Modulor 2; upper terms 296, 479, 775 and
# 366, 592, 958 from the Chandigarh letter table (given there in metres);
# lower ends 6 (red) and 8 (blue) per Jeanneret ("A 183 ... H = 6", "A' 226 ... H' = 8").
# The intermediate values are the commonly printed ones and are CHECKED here
# against the exact series, not assumed.
red_pub = [(775, 4), (479, 3), (296, 2), (183, 1), (113, 0), (70, -1), (43, -2),
           (27, -3), (16, -4), (10, -5), (6, -6)]
blue_pub = [(958, 3), (592, 2), (366, 1), (226, 0), (140, -1), (86, -2), (53, -3),
            (33, -4), (20, -5), (12, -6), (8, -7)]
red_round = {}
print("  red series = 113 * phi^k:")
for pub, k in red_pub:
    exact = 113 * phi ** k
    red_round[k] = pub
    tag = "nearest-cm" if round(exact) == pub else "NOT nearest-cm"
    print(f"    k={k:>2}  published {pub:>4}   exact {exact:8.2f}   diff {pub - exact:+6.2f}   {tag}")
print("  blue series = 226 * phi^k  (= 2 x red term of same k):")
for pub, k in blue_pub:
    exact = 226 * phi ** k
    near = round(exact) == pub
    dbl = (k in red_round) and (2 * red_round[k] == pub)
    tag = ("nearest-cm" if near else "NOT nearest-cm") + ("; = 2 x rounded red" if dbl else "")
    print(f"    k={k:>2}  published {pub:>4}   exact {exact:8.2f}   diff {pub - exact:+6.2f}   {tag}")
mx = max(max(abs(p - 113 * phi**k) for p, k in red_pub), max(abs(p - 226 * phi**k) for p, k in blue_pub))
print(f"  max |published - exact| over both series (cm): {mx:.2f}")
check("86 + 140 = 226 (Modulor 2 facade)", 86 + 140, 226)
check("226 + 33 floor = floor-to-floor 259", 226 + 33, 259)
check("Unite unit width 366 = 2 x 183", 2 * 183, 366)
check("red: 183 = 113 + 70", 113 + 70, 183)
check("blue: 226 = 140 + 86", 140 + 86, 226)

# ------------------------------------------------------------------ §3.1
hdr("§3.1 Mies: bay / module")
inch = lambda ft, i=0: ft * 12 + i
check("Seagram 27'-9\" / 4'-7.5\"", F(inch(27, 9)) / F(inch(4, 0) + F(15, 2)), 6)
check("860-880 21' / 5'-3\"", F(inch(21)) / F(inch(5, 3)), 4)
check("Crown Hall 220 = 3x60 + 2x20", 3 * 60 + 2 * 20, 220)
check("Crown Hall 120 ft / 10 ft module", 120 / 10, 12)
check("Crown Hall 60 ft bay / 10 ft module", 60 / 10, 6)
check("Farnsworth 3 bays x 6.60 m", 3 * 6.60, 19.80, 1e-9)
check("IIT interior height = half the 24 ft unit", 24 / 2, 12)

hdr("§3.3 860-880 A-B-B-A panes (symbolic; c and t UNVERIFIED)")
p = 63.0  # 5'-3" in inches
for c_in in (8.0, 12.0, 16.0):   # illustrative cover widths only
    t_in = 4.0                    # illustrative mullion flange width only
    print(f"  c={c_in:4.1f} in, t={t_in} in  ->  pane_B = {p - t_in:5.1f} in,"
          f"  pane_A = {p - t_in - c_in/2:5.1f} in  (A/B = {(p - t_in - c_in/2)/(p - t_in):.3f})")

# ------------------------------------------------------------------ §4.1
hdr("§4.1 Meier, Frankfurt module chain; Getty units")
check("4 x 17.60 m major grid", 4 * 17.60, 70.40, 1e-9)
check("17.60 / 16 = panel (m)", 17.60 / 16, 1.10, 1e-9)
check("half panel at the villa link (m)", 1.10 / 2, 0.55, 1e-9)
check("Getty 30 in in cm", 30 * 2.54, 76.2, 1e-9)
check("Getty 60 in in cm", 60 * 2.54, 152.4, 1e-9)

# ------------------------------------------------------------------ §2.3
hdr("§2.3 S5 regulating-line agreement, toy facade")
W, Hh = 12.0, 7.416                      # facade aspect ~ phi
a0 = W / Hh
rects = [(1.2, 0.742), (0.9, 1.456), (1.0, 2.0), (2.4, 1.483)]
eps = 0.03
hits = 0
for (rw, rh) in rects:
    ai = rw / rh
    d = min(abs(math.log(ai) - math.log(a0)), abs(math.log(ai) + math.log(a0)))
    hits += d < eps
    print(f"  rect {rw}x{rh}  a={ai:.3f}  dist={d:.4f}  {'regulated' if d < eps else '-'}")
print(f"  S5 = {hits}/{len(rects)} = {hits/len(rects):.2f}")

print("\nFAILURES:", failures)
