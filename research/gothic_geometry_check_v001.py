"""gothic_geometry_check_v001.py -- re-derives the figures quoted in reading_notes_2026-12-01_gothic_geometry.md.

    python gothic_geometry_check_v001.py        (standard library only; exit 0 = every check passed)

Each check prints what the paper states and what the geometry gives. A check marked NOTE is a place where the paper's
own numbers do not reconcile; those are reported, not failed.
"""
import math, sys
from math import sin, cos, tan, sqrt, pi, radians, gcd
fails = 0
def check(ok, msg):
    global fails
    print(("PASS " if ok else "FAIL ") + msg); fails += not ok
def note(msg): print("NOTE " + msg)

print("-- Bork 2014a: Ulm tower plan (unit = centre to buttress axis)")
check(abs(2 * sin(radians(22.5)) - 0.765) < 5e-4, f"inner octagon 0.765 = 2 sin 22.5 = {2 * sin(radians(22.5)):.4f}")
r = 1.0 + 0.2                                           # buttress salience 1/10 of the 2-unit interval beyond the axis
check(abs(r * cos(radians(45)) - 0.849) < 5e-4 and abs(r * cos(radians(22.5)) - 1.109) < 5e-4,
      f"second-storey buttress edges 0.849 / 1.109 = 1.2 cos 45 / 1.2 cos 22.5 = {r * cos(radians(45)):.4f} / {r * cos(radians(22.5)):.4f}")
check(abs((r * cos(radians(45)) + r * cos(radians(22.5))) / 2 - 0.979) < 5e-4, "their centreline 0.979 (the 'pinch' inward from 1.000)")
check(abs(0.8 - (1 - 0.2)) < 1e-12, "modular octagon 0.800 = axis minus the 0.2 salience (Lechler's one-tenth rule)")

print("-- Bork 2014a: Freiburg tower base")
h30 = 2 * tan(radians(30))                              # 30-degree line from the trumeau base at the outer buttress face x = 2
x = 2 / (1 + tan(radians(30)))                          # meets the 45-degree line falling from (1, 1) to (2, 0)
check(abs(h30 - 1.15) < 6e-3, f"30-degree line reaches the outer buttress face at height 1.15 = 2 tan 30 = {h30:.4f}")
check(abs(x - 1.268) < 5e-4, f"corner flange at 1.268 = 2 / (1 + tan 30) = {x:.4f}")
check(abs(x * sqrt(2) - 1.793) < 5e-4, f"first setback 1.793 = 1.268 x sqrt 2 = {x * sqrt(2):.4f}")
U = 6.19                                                # metres: centre line to the axis of a forward-facing buttress
check(abs(2 * U - 12.39) < 0.02 and abs(2 * x * U - 15.71) < 0.02,
      f"survey: buttress outer face at 2 units = {2 * U:.2f} m (text 12.39); box width = 2 x 1.268 units = {2 * x * U:.2f} m (text 15.71)")
note("the text calls 12.39 m 'the span across the outer faces' and 6.19 m 'the span between the axes'. The numbers only work if "
     "both are measured FROM THE CENTRE LINE and 15.71 m is the full box width. That is my reading, not the paper's wording.")
check(abs((1.15 + 2 * x) - 3.68) < 0.02, f"drawing 16.869 mouldings 2.42 / 3.68 = 1.15 + 1.268, + 2 x 1.268 = {1.15 + x:.2f} / {1.15 + 2 * x:.2f}")
check(all(abs(9.07 + k * x - v) < 0.012 for k, v in ((3, 12.87), (4, 14.14), (5, 15.41))),
      f"spire roundels 12.87 / 14.14 / 15.41 = 9.07 + 3, 4, 5 squares of 1.268 = {9.07 + 3 * x:.2f} / {9.07 + 4 * x:.2f} / {9.07 + 5 * x:.2f}")
note(f"the belfry is said to be a square 'twice the 1.268 dimension' ({2 * x:.3f}) but is given as heights 5.48 to 9.07 = "
     f"{9.07 - 5.48:.2f}, which is twice 1.793 ({2 * x * sqrt(2):.3f}). Read the figure before using either.")
check(abs(19.21 * U - 118.91) < 0.01, f"spire tip in drawing 16.869: 19.21 units x 6.19 m = {19.21 * U:.2f} m (text 118.91)")

print("-- Bork 2014a: the great octagon in church sections (S = main vessel span between arcade axes = one facet)")
S = 1.0
low, eq, up, top = S / sqrt(2), S * (1 + sqrt(2)) / 2, S * (1 + 1 / sqrt(2)), S * (1 + sqrt(2))
check(abs(low - 0.707) < 5e-4, f"lower corners (arcade capitals, Altenberg) at 0.707 S = S / sqrt 2 = {low:.4f}")
check(abs(up - 1.707) < 5e-4, f"upper corners at 1.707 S (Prague capitals, in aisle-pair units) = {up:.4f}")
print(f"     equator (aisle tops, Reims / Clermont) {eq:.4f} S; top facet (planned keystones, Reims) {top:.4f} S")
check(abs(10.56 / sqrt(2) - 7.468) < 2e-3 and abs(9 * 0.83 - 7.47) < 1e-9, f"Altenberg: 10.56 / sqrt 2 = {10.56 / sqrt(2):.3f} m vs 9 column diameters = {9 * 0.83:.3f} m (pseudo-modular)")
rin = top / 2                                           # inscribed circle: centre at the equator, radius = half the height
hi_cap = eq + rin * sin(radians(22.5))                  # the ray to an upper side corner rises 22.5 degrees from the centre
check(abs(hi_cap - 1.669) < 5e-4, f"high-vault capitals (Altenberg) 1.669 S: ray to the corner cuts the inscribed circle at {hi_cap:.4f} S")
check(abs(7 / 5 - sqrt(2)) < 0.015, f"Lechler's mullions 5 : 7 approximate 1 : sqrt 2 (7/5 = 1.400 vs {sqrt(2):.4f}, 1.0 % low)")

print("-- Inglis & Kaplan 2012: rings of tangent circles")
for n in (3, 4, 6, 8, 12):
    th = pi / n; r = sin(th) / (1 + sin(th))
    d = 2 * (1 - r) * sin(th)                           # distance between neighbouring centres must be 2 r
    check(abs(d - 2 * r) < 1e-12, f"R({n}): r = sin(pi/n) / (1 + sin(pi/n)) = {r:.5f} makes neighbours tangent")
th = pi / 4; bad = 1 / (1 + sin(th))
note(f"the paper prints 'r = 1/(1 + sin theta)' (= {bad:.4f} for n = 4, larger than the half-radius): a misprint for sin theta / (1 + sin theta). "
     "Its own equation sin theta = r / (1 - r) gives the correct form; Ren's eq. (4) has it right.")
def mR(n): return 4 * n // gcd(n + 2, 2 * (n - 2))
def mC(n): return 4 * n // gcd(n + 2, n - 2)
tabR = lambda n: 4 * n if n % 2 else (2 * n if n % 8 in (0, 4) else (n if n % 8 == 2 else n // 2))
tabC = lambda n: 4 * n if n % 2 else (2 * n if n % 4 == 0 else n)
check(all(mR(n) == tabR(n) and mC(n) == tabC(n) for n in range(3, 200)), "tangency tables (2) and (4) equal 4n / gcd(...) for n = 3 .. 199")
check(mR(7) == 28 and mR(3) == 12 and mR(12) == 24 and mC(6) == 6, "worked examples: m_R(7) = 28; sequence 3 -> 12 -> 24; m_C(6) = 6")
r6 = sin(pi / 6) / (1 + sin(pi / 6))
check(abs((1 - 2 * r6) - r6) < 1e-12, f"R(6;1): the central circle (1 - 2r = {1 - 2 * r6:.4f}) equals the ring circles (r = {r6:.4f}): seven equal circles")

print("-- Ren 2026: pointed arch from two arcs (half-span a, arc radius R, centres on the springing line)")
for name, k, want in (("round", 1.0, 1.0), ("low pointed", 1.5, sqrt(2)), ("equilateral", 2.0, sqrt(3)), ("lancet", 3.0, sqrt(5))):
    a = 1.0; R = k * a; h = sqrt(2 * a * R - a * a)
    check(abs(h - want) < 1e-12, f"{name:12s} R = {k} a -> rise h = sqrt(2aR - a^2) = {h:.4f} a; rise / span = {h / 2:.4f}")
check(abs(sqrt(3) / 2 - 0.866) < 5e-4, "equilateral arch: rise = 0.866 of the span, apex angle 60 degrees")
print(f"RESULT: {'PASS' if not fails else 'FAIL'} ({fails} failing)")
sys.exit(1 if fails else 0)
