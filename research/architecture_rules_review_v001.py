"""Adversarial checks for architecture_rules_v001.md (review v001, 2026-11-30).

Pure Python, no dependencies.  Run:  python -I architecture_rules_review_v001.py
Unlike architecture_rules_check_v001.py, the source values below were re-read
from the PRIMARY texts by the reviewer (URL + OCR line given), not copied from
the document under review.  'REFUTES' = the reviewed claim does not survive;
'CONFIRMS' = the reviewed document is right.
"""
import ast, math, os, sys
from fractions import Fraction as F

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def say(s=""):
    print(s)


def verdict(label, ok_for_doc):
    say(f"  -> {label}: {'CONFIRMS document' if ok_for_doc else 'REFUTES document'}")


# --------------------------------------------------------------------------
say("=== R1  Vitruvius IV.3.7, systyle monotriglyph front (modules) ===")
# Latin, LacusCurtius penelope.uchicago.edu/Thayer/L/Roman/Texts/Vitruvius/4*.html :
#   'si tetrastylos erit, dividatur in partes XVIIII S, si hexastylos ... XXVIIII S'
# Morgan 1914, archive.org vitruviustenbook00vitruoft, OCR lines 4611-4613:
#   'if tetrastyle, be divided into nineteen and a half parts; if hexastyle,
#    into twenty-nine and a half parts'
# Gwilt (LacusCurtius E text, IV.3.7): 'twenty-three parts ... thirty-five'
pitch, col = F(5, 2), F(2)
tetra = 2 * (2 * pitch) + 3 * pitch + col
hexa = 4 * (2 * pitch) + 3 * pitch + col
latin = (F(39, 2), F(59, 2))
morgan = latin
gwilt = (F(23), F(35))
say(f"  reconstruction tetra {float(tetra)}  hexa {float(hexa)}")
say(f"  Latin  XVIIII S / XXVIIII S = {float(latin[0])} / {float(latin[1])}")
say(f"  Morgan 1914                  = {float(morgan[0])} / {float(morgan[1])}")
say(f"  Gwilt                        = {float(gwilt[0])} / {float(gwilt[1])}")
verdict("'the systyle case does not close' (a source inconsistency)",
        not (tetra == latin[0] and hexa == latin[1]))
say("     The Latin and Morgan close exactly; 23/35 is an error of the Gwilt translation.")

# --------------------------------------------------------------------------
say("")
say("=== R2  Palladio I.13 diminution table: transcription error or Palladio? ===")
# 1570 Venice ed., archive.org qvattrolibridel00pall OCR lines 763-767:
#   'fino a quindeci piedi ... sei parti e meza, e di v. e meza ... Se da xv. a xx.
#    ... in parti vij. e vj. e mezo ... da xx. fino a trenta ... in parti viij. e vij.'
# Ware 1738, archive.org gri_33125011569684 OCR lines 2151-2157: identical figures.
it = [F(11, 13), F(13, 14), F(7, 8)]
mono = all(it[i] <= it[i + 1] for i in range(2))
say(f"  1570 Italian top/bottom ratios: {[round(float(x), 4) for x in it]}  monotonic={mono}")
verdict("non-monotonic table is a real feature of the source", not mono)
say("     The suspected translator's transcription error is refuted: the 1570 Italian")
say("     has the same numbers. The oddity is Palladio's own.")

# --------------------------------------------------------------------------
say("")
say("=== R3  Palladio I.15 Doric entablature: parts vs 'a fourth part' ===")
# Ware OCR 2548-2577: architrave 1 module, frieze 1 1/2, cornice 1 1/6, then
# 'Therefore the height of the architrave, frize and cornice is a fourth part of
#  the altitude of the column.  These are the dimensions of the cornice, according
#  to Vitruvius; from which I have deviated ... making them somewhat larger.'
parts = F(1) + F(3, 2) + F(7, 6)
for lab, h in [("Vitruvius 14 mod (7 D)", F(14)), ("free 15 mod (7.5 D)", F(15)),
               ("free 16 mod (8 D)", F(16)), ("pilaster 17 1/3 mod", F(52, 3))]:
    q = h / 4
    say(f"  {lab:<24} 1/4 = {float(q):.3f}   parts {float(parts):.3f}   gap {float((parts - q) / q) * 100:+5.1f} %")
say("  Gap is -2 % to -8 % for the free-standing column the chapter opens with, and")
say("  the stated cornice is explicitly Vitruvius's, which Palladio says he enlarged.")
verdict("'his part-by-part figures give a lighter entablature than his headline'", False)

# --------------------------------------------------------------------------
say("")
say("=== R4  Palladio I.17 Corinthian height: OCR error? ===")
# Ware body OCR 2864: 'five modules and a half'
# Ware 1738 printed ERRATA (OCR line 1176): 'P. 21. l. 6. r. nine modules and an half.'
# 1570 Italian OCR line 1573: 'moduli noue e mezo'
say("  Ware body 5 1/2 ; Ware's own errata 9 1/2 ; 1570 Italian 9 1/2")
say("  -> 9 1/2 CONFIRMED; cause misdiagnosed (printer's error corrected in the book's")
say("     own errata, not OCR). Needs no new edition.")

# --------------------------------------------------------------------------
say("")
say("=== R5  Modulor recomputed from 113 cm, 226 cm and phi only ===")
phi = (1 + 5 ** 0.5) / 2
red = {k: 113 * phi ** k for k in range(-6, 5)}
blue = {k: 226 * phi ** k for k in range(-7, 4)}
# Only values the document SOURCED from Modulor 2 (upper terms, H'=8, the facade 86/140/33)
sourced_blue = {3: 958, 2: 592, 1: 366, 0: 226, -1: 140, -2: 86, -4: 33, -7: 8}
for k, v in sorted(sourced_blue.items(), reverse=True):
    near = round(blue[k]) == v
    dbl = (2 * round(red[k]) == v) if k in red else None
    say(f"  blue k={k:>2} pub {v:>4} exact {blue[k]:8.2f}  nearest-cm={str(near):<5} 2x-rounded-red={dbl}")
mixed_a = round(blue[3]) != 958 and 2 * round(red[3]) == 958
mixed_b = round(blue[-4]) == 33 and 2 * round(red[-4]) != 33
verdict("'blue ladder mixes two rounding rules' (on sourced values 958 and 33 alone)", mixed_a and mixed_b)

# --------------------------------------------------------------------------
say("")
say("=== R6  Audit of architecture_rules_check_v001.py ===")
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "architecture_rules_check_v001.py"), encoding="utf-8").read()
tree = ast.parse(src)
calls = [n for n in ast.walk(tree)
         if isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("check", "compare")]
n_check = sum(1 for c in calls if c.func.id == "check")
n_cmp = sum(1 for c in calls if c.func.id == "compare")
say(f"  call sites: check={n_check} (can fail)  compare={n_cmp} (can never fail by design)")
for c in calls:
    if c.func.id == "compare" and len(c.args) == 3 and ast.dump(c.args[1]) == ast.dump(c.args[2]):
        say(f"  SELF-COMPARISON, printed 'agrees': {ast.get_source_segment(src, c)}")
say("  Every source value in compare() was typed by the author from the author's own")
say("  reading, so the script cannot detect a mis-read source (R1): it reported the")
say("  Gwilt 23 as Vitruvius's own inconsistency.")
q = F(10, 3) / F(2, 3)
say(f"  Ware Pt I p.43 'every alternate one just under a Modillion' vs (10/3)/(2/3) = {q}:")
say("  with a modillion on one axis EVERY column is under one. The script prints OK for")
say("  arithmetic that contradicts the sentence it is quoted beside.")

# --------------------------------------------------------------------------
say("")
say("=== R7  860-880 A-B-B-A pane formula (doc sec. 3.3) ===")
# NHL Crown Hall nomination, quoting Spaeth: mullions at 5 ft 3 in 'mounted on top of
# plates covering the columns'. A mullion ON the cover overlaps it: obstruction max(t,c)/2.
p, t = 63.0, 4.0
for c in (8.0, 12.0, 16.0):
    doc_A = p - t - c / 2
    geo_A = p - t / 2 - max(t, c) / 2
    say(f"  c={c:4.1f} t={t}  doc pane_A={doc_A:5.1f} in   geometric pane_A={geo_A:5.1f} in   doc error {doc_A - geo_A:+.1f} in")
verdict("'the rule is exact'", False)

# --------------------------------------------------------------------------
say("")
say("=== R8  'superposition batter is millimetre-scale' (doc sec. 1.4) ===")
# Palladio I.11 (Ware OCR line 2078): second-storey walls 'half a brick thinner'.
# The document's own T1 (London Building Act 1774): 2 1/2 bricks >= 1 ft 9 1/2 in.
brick_in = 21.5 / 2.5
half_mm = brick_in / 2 * 25.4
say(f"  1 brick (wall measure) ~ {brick_in:.2f} in  ->  half a brick ~ {half_mm:.0f} mm per storey")
say(f"  over three upper storeys ~ {3 * half_mm / 1000:.2f} m cumulative")
verdict("'millimetre-scale, not a setback'", half_mm < 20)

# --------------------------------------------------------------------------
say("")
say("=== R9  OP-SLACK feasibility (doc sec. 1.8; table rule 2) ===")


def slack_solutions(L, m, smin, smax):
    sols = []
    for n in range(0, int(L // m) + 1):
        s = L - n * m
        if smin <= s <= smax:
            sols.append((n, round(s, 3)))
    return sols


for L, m, smin, smax in [(20.5, 3.0, 1.0, 2.0), (21.2, 3.0, 1.0, 2.0), (23.0, 3.0, 1.0, 2.0)]:
    sol = slack_solutions(L, m, smin, smax)
    say(f"  run {L} m, module {m}, slack in [{smin},{smax}] -> {sol if sol else 'NO bay count works'}")
say("  'if violated, change the bay count' can have no solution for some run lengths whenever slack_max - slack_min < m.")
say("  One slack element per run also breaks the palindrome the document requires;")
say("  every precedent it cites uses TWO (860-880 A..A; Serliana side lights left and right).")

# --------------------------------------------------------------------------
say("")
say("=== R10  Table rule 1 vs modeling grammar J2 (module width is a maximum, equalised) ===")
maxW = 3.0
for L in (23.0, 17.0, 11.0):
    n = math.ceil(L / maxW)
    say(f"  run {L:5.1f} m -> {n} modules of {L / n:.4f} m")
say("  J2 yields a different float module on every run, so 'bay never an independent")
say("  float' and Palladio's 'all windows in one storey equal' both fail once J6 sizes")
say("  each window from its own opening.")

# --------------------------------------------------------------------------
say("")
say("=== R11  Meier pivot rule vs the document's own table (sec. 4.2) ===")
angles = {"Frankfurt": 3.5, "Atheneum": 5.0, "High entry ramp (circulation)": 45.0,
          "High auditorium (NOT circulation)": 15.0}
bad = [k for k, a in angles.items() if "NOT" in k and not (3 <= a <= 5)]
say(f"  operator: parts |theta| in [3,5] deg, 45 only for circulation. Violators in its own table: {bad}")
verdict("'45 deg reserved for circulation; building parts 3.5-5 deg'", not bad)
