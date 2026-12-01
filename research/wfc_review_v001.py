"""wfc_review_v001.py -- adversarial checks on wfc_toy_v001.py (imports it UNMODIFIED). Stdlib only.

Run:  python wfc_review_v001.py            (all experiments, several minutes)
      python wfc_review_v001.py A C        (selected experiments)

A  fairness of the reachability metric (vacuous roofs, deck counted as walkable, 2-wide path)
B  loose WFC against the doc's own metric 8.0 (free path at least 2 cells = 2 m wide)
C  path tileset + a DeBroglie-style connectivity constraint (articulation forcing, restart only)
D  multi-cell frequency bias: min-entropy vs scanline vs random cell order; weight calibration
E  rejection-sampling packing baseline vs loose WFC on the doc's metrics
F  thin rings around a tower (setback terraces), depth 3..7 cells
"""
import importlib.util, sys, math, random, time
from collections import Counter

spec = importlib.util.spec_from_file_location("toy", r"U:/AB_Standardization/research/wfc_toy_v001.py")
toy = importlib.util.module_from_spec(spec); spec.loader.exec_module(toy)
DIRS = toy.DIRS
SIZE = {"RTU": (2, 2), "Mech": (3, 2), "MechR": (2, 3), "Tank": (2, 2), "Bulk": (2, 2)}
UNITS = [("Vent", 1, 1, 1.0), ("Skylight", 1, 1, 0.7), ("Cond", 1, 1, 1.2), ("Solar", 1, 1, 1.5),
         ("RTU", 2, 2, 1.0), ("Mech", 3, 2, 0.8), ("MechR", 2, 3, 0.8), ("Tank", 2, 2, 0.5)]
WEIGHT = {u[0]: u[3] for u in UNITS}
SIZEA = {u[0]: u[1] * u[2] for u in UNITS}
BANK = {"Cond", "Solar"}
SMALL = ("Vent", "Skylight", "Cond", "Solar")
BIG = ("RTU", "Tank", "Mech", "MechR")


# ---------------------------------------------------------------- shared: label grid + metrics
def labels_from_wfc(R, out):
    """-> lab (per cell: 0 free/walkable, -1 parapet/void/wall, else unit id), utype{id: type}, ucells{id: [cells]}"""
    W, nm = R.W, [R.name[t] for t in out]
    lab, utype, ucells, nid = [0] * len(out), {}, {}, 1
    for c, n in enumerate(nm):
        if n in ("P", "X", "Q"): lab[c] = -1
        elif n == "G" or (n[0] == "W" and n[1:].isdigit()): lab[c] = 0
        elif "_" in n:
            if n.endswith("_00"):
                k = n[:-3]; w, h = SIZE[k]
                cells = [c + j * W + i for j in range(h) for i in range(w)]
                for q in cells: lab[q] = nid
                utype[nid], ucells[nid] = k, cells; nid += 1
        else:
            lab[c] = nid; utype[nid], ucells[nid] = n, [c]; nid += 1
    return lab, utype, ucells


def nbr(W, H, c, d):
    x, y = c % W + DIRS[d][0], c // W + DIRS[d][1]
    return y * W + x if 0 <= x < W and 0 <= y < H else -1


def clearance_violations(W, H, lab, utype):
    """Independent checker: a unit cell 4-adjacent to anything but free deck or itself (banks E-W allowed)."""
    v = 0
    for c, u in enumerate(lab):
        if u <= 0 or utype.get(u) == "Bulk": continue
        for d in range(4):
            n = nbr(W, H, c, d)
            if n < 0: v += 1; continue
            m = lab[n]
            if m == 0 or m == u: continue
            if d in (1, 3) and utype[u] in BANK and utype.get(m) == utype[u]: continue
            v += 1
    return v


def reach(W, H, lab, ucells, utype, door, width):
    """(units, units reached): non-bulkhead units with a free face connected to the door through free cells.
    width 2 = every step of the route lies in a fully free 2x2 block (the doc's metric 8.0 at 1 m cells)."""
    free = lambda c: c >= 0 and lab[c] == 0
    if width == 1:
        seen, todo = set(), [door] if free(door) else []
        while todo:
            c = todo.pop()
            if c in seen: continue
            seen.add(c)
            for d in range(4):
                n = nbr(W, H, c, d)
                if free(n): todo.append(n)
        ok_cells = seen
    else:
        blk = lambda x, y: 0 <= x < W - 1 and 0 <= y < H - 1 and all(free((y + j) * W + x + i) for i in (0, 1) for j in (0, 1))
        dx, dy = door % W, door // W
        seen, todo = set(), [(x, y) for x in (dx - 1, dx) for y in (dy - 1, dy) if blk(x, y)]
        while todo:
            b = todo.pop()
            if b in seen: continue
            seen.add(b)
            for ox, oy in DIRS:
                q = (b[0] + ox, b[1] + oy)
                if q not in seen and blk(*q): todo.append(q)
        ok_cells = {(y + j) * W + x + i for (x, y) in seen for i in (0, 1) for j in (0, 1)}
    need = ok = 0
    for u, cells in ucells.items():
        if utype[u] == "Bulk": continue
        need += 1
        ok += any(nbr(W, H, c, d) in ok_cells for c in cells for d in range(4))
    return need, ok


def door_cell(R):
    bx, by = R.W // 3, R.H // 2
    return (by + 2) * R.W + bx


# ---------------------------------------------------------------- A: fairness of the reachability number
def exp_A(seeds=200):
    print("\n== A. Path tileset: what the toy's reachability number measures (%d seeds) ==" % seeds)
    print("grid   | toy: units reached / roofs full | roofs w/ 0 serviced units | reached units per roof, of total "
          "| deck+walkway walkable w1: units, roofs | same, path >= 2 cells: units, roofs")
    for (W, H) in ((10, 8), (16, 12), (24, 16), (32, 24)):
        R = toy.Roof(W, H, 1)
        need = ok = full = zero = so = sn = 0
        n1 = o1 = f1 = n2 = o2 = f2 = 0
        for s in range(seeds):
            out, k = R.solve(s)
            u, n, o = R.measure(out, 1)
            need += n; ok += o; full += n == o; zero += n == 0; so += o; sn += n
            lab, ut, uc = labels_from_wfc(R, out)
            a, b = reach(W, H, lab, uc, ut, door_cell(R), 1); n1 += a; o1 += b; f1 += a == b
            a, b = reach(W, H, lab, uc, ut, door_cell(R), 2); n2 += a; o2 += b; f2 += a == b
        print("%2dx%-3d | %5.1f%% / %5.1f%%                 | %5.1f%%                    | %.2f of %.2f"
              "                       | %5.1f%%, %5.1f%%                         | %5.1f%%, %5.1f%%"
              % (W, H, 100.0 * ok / need, 100.0 * full / seeds, 100.0 * zero / seeds, so / float(seeds), sn / float(seeds),
                 100.0 * o1 / n1, 100.0 * f1 / seeds, 100.0 * o2 / n2, 100.0 * f2 / seeds))


# ---------------------------------------------------------------- B: loose WFC vs 2-wide path
def exp_B(seeds=200):
    print("\n== B. Loose tileset (deck is the walking surface): reachability at path width 1 and 2 cells ==")
    for (W, H, L) in ((10, 8, 0), (16, 12, 0), (24, 16, 0), (32, 24, 0), (24, 16, 1)):
        R = toy.Roof(W, H, 0, L)
        n1 = o1 = f1 = n2 = o2 = f2 = viol = 0
        for s in range(seeds):
            out, k = R.solve(s)
            lab, ut, uc = labels_from_wfc(R, out)
            viol += clearance_violations(W, H, lab, ut)
            a, b = reach(W, H, lab, uc, ut, door_cell(R), 1); n1 += a; o1 += b; f1 += a == b
            a, b = reach(W, H, lab, uc, ut, door_cell(R), 2); n2 += a; o2 += b; f2 += a == b
        print("%2dx%-2d %s | clearance violations %d | width1: units %5.1f%% roofs %5.1f%% | width2: units %5.1f%% roofs %5.1f%%"
              % (W, H, "L   " if L else "rect", viol, 100.0 * o1 / n1, 100.0 * f1 / seeds, 100.0 * o2 / n2, 100.0 * f2 / seeds))


# ---------------------------------------------------------------- C: connectivity constraint
class ConnRoof(toy.Roof):
    """Path tileset + a global connectivity constraint in the style of DeBroglie's ConnectedConstraint:
    after every propagation, (1) every cell that must be walkway has to be connected to the door through
    cells that may still be walkway (socket-aware), else contradiction; (2) any cell whose removal would cut
    a must-be-walkway cell off from the door is forced to walkway (articulation points), then propagate.
    Restart on contradiction, exactly as the toy. No backtracking."""

    def __init__(self, W, H, lshape=False):
        toy.Roof.__init__(self, W, H, 1, lshape)
        self.Wm = sum(1 << i for i, n in enumerate(self.name) if n[0] == "W" and n[1:].isdigit())
        self.side = [sum(1 << i for i, t in enumerate(self.T) if (self.Wm >> i & 1) and t[1][d] == "w") for d in range(4)]
        self.door = door_cell(self)

    def edges(self, dom, c):
        out = []
        for d in range(4):
            n = self.nb(c, d)
            if n >= 0 and dom[c] & self.side[d] and dom[n] & self.side[(d + 2) % 4]: out.append(n)
        return out

    def enforce(self, dom):
        while True:
            if not (dom[self.door] & self.Wm): return False
            req = [c for c, m in enumerate(dom) if m & self.Wm and not m & ~self.Wm]
            isreq = set(req); force = set(); root = self.door
            disc, low, cnt = {root: 0}, {root: 0}, {root: 1}
            order, stack = 1, [(root, -1, iter(self.edges(dom, root)))]
            while stack:
                u, p, it = stack[-1]
                v = next(it, None)
                if v is None:
                    stack.pop()
                    if p >= 0:
                        low[p] = min(low[p], low[u]); cnt[p] += cnt[u]
                        if low[u] >= disc[p] and cnt[u] > 0 and p != root and p not in isreq: force.add(p)
                    continue
                if v not in disc:
                    disc[v] = low[v] = order; order += 1; cnt[v] = 1 if v in isreq else 0
                    stack.append((v, u, iter(self.edges(dom, v))))
                elif v != p:
                    low[u] = min(low[u], disc[v])
            if any(c not in disc for c in req): return False
            st = []
            for c in force:
                new = dom[c] & self.Wm
                if new != dom[c]: dom[c] = new; st.append(c)
            if not st: return True
            if not self.propagate(dom, st): return False

    def attempt(self, rng):
        dom = list(self.init)
        if not self.propagate(dom, list(range(len(dom)))) or not self.enforce(dom): return None
        while True:
            best, bc = 1e9, -1
            for c, m in enumerate(dom):
                if m & (m - 1):
                    if m not in self.ent:
                        ws = [self.wt[i] for i in range(len(self.wt)) if m >> i & 1]
                        s = sum(ws); self.ent[m] = math.log(s) - sum(w * math.log(w) for w in ws) / s
                    e = self.ent[m] + 1e-6 * rng.random()
                    if e < best: best, bc = e, c
            if bc < 0: return [m.bit_length() - 1 for m in dom]
            ids = [i for i in range(len(self.wt)) if dom[bc] >> i & 1]
            dom[bc] = 1 << rng.choices(ids, [self.wt[i] for i in ids])[0]
            if not self.propagate(dom, [bc]) or not self.enforce(dom): return None


def exp_C(seeds=60):
    print("\n== C. Path tileset + connectivity constraint (restart only, max 50 tries) vs the plain toy path set, %d seeds ==" % seeds)
    for (W, H, L) in ((10, 8, 0), (16, 12, 0), (24, 16, 0), (32, 24, 0), (24, 16, 1)):
        for plain in (1, 0):
            R = toy.Roof(W, H, 1, L) if plain else ConnRoof(W, H, L)
            t0 = time.perf_counter(); need = ok = full = fail = first = rs = 0; cnt = Counter(); cov = 0.0
            for s in range(seeds):
                out, k = R.solve(s)
                rs += k; first += k > 0
                if out is None: fail += 1; continue
                u, n, o = R.measure(out, 1); need += n; ok += o; full += n == o; cnt.update(u)
                cov += sum(1 for t in out if R.name[t][0] not in "WGPXB") / float(sum(1 for m in R.init if m & (m - 1)))
            dn = max(seeds - fail, 1); ms = (time.perf_counter() - t0) / seeds * 1000
            print("%2dx%-2d %s %-5s | first-try contra %5.1f%% restarts/seed %5.2f unsolved %2d | %7.1f ms/seed | reached %5.1f%%"
                  " roofs full %5.1f%% | serviced/roof %.2f | cover %4.1f%% | RTU %.2f Tank %.2f Mech %.2f MechR %.2f Cond %.2f"
                  % (W, H, "L   " if L else "rect", "plain" if plain else "+conn", 100.0 * first / seeds, rs / float(seeds), fail, ms,
                     100.0 * ok / max(need, 1), 100.0 * full / dn, need / float(dn), 100 * cov / dn,
                     cnt["RTU"] / dn, cnt["Tank"] / dn, cnt["Mech"] / dn, cnt["MechR"] / dn, cnt["Cond"] / dn))
    R = ConnRoof(24, 16); out, k = R.solve(7)
    if out: print("   seed 7, 24x16, +conn (restarts %d):" % k); toy.show(R, out)


# ---------------------------------------------------------------- D: frequency bias
class OrderRoof(toy.Roof):
    def __init__(self, W, H, tight, mode, mult=None):
        toy.Roof.__init__(self, W, H, tight)
        self.mode = mode
        if mult: self.wt = [w * mult.get(n.split("_")[0], 1.0) for n, w in zip(self.name, self.wt)]

    def attempt(self, rng):
        if self.mode == "entropy": return toy.Roof.attempt(self, rng)
        dom = list(self.init)
        if not self.propagate(dom, list(range(len(dom)))): return None
        while True:
            open_ = [c for c, m in enumerate(dom) if m & (m - 1)]
            if not open_: return [m.bit_length() - 1 for m in dom]
            bc = open_[0] if self.mode == "scan" else rng.choice(open_)
            ids = [i for i in range(len(self.wt)) if dom[bc] >> i & 1]
            dom[bc] = 1 << rng.choices(ids, [self.wt[i] for i in ids])[0]
            if not self.propagate(dom, [bc]): return None


def rel_rates(cnt):
    small = sum(cnt[k] for k in SMALL) / sum(WEIGHT[k] for k in SMALL)
    return {k: (cnt[k] / WEIGHT[k]) / small if small else 0.0 for k in BIG}


def rates(R, seeds, tight=0):
    cnt = Counter(); done = 0
    for s in range(seeds):
        out, k = R.solve(s)
        if out is None: continue
        done += 1; cnt.update(R.measure(out, tight)[0])
    return rel_rates(cnt), cnt, done


def exp_D(seeds=100):
    print("\n== D. Count per unit weight relative to the 1x1 units (1.00 = weights are frequencies), 24x16, %d seeds ==" % seeds)
    for tight in (0, 1):
        for mode in ("entropy", "scan", "random"):
            r, cnt, done = rates(OrderRoof(24, 16, tight, mode), seeds, tight)
            print("%-5s %-7s | " % (("loose", "path")[tight], mode) + "  ".join("%s %.2f" % kv for kv in r.items())
                  + " | i.e. " + "  ".join("%s %.1fx rarer" % (k, 1 / v if v else float("inf")) for k, v in r.items())
                  + " | unsolved %d" % (seeds - done))
    mult = {k: 1.0 for k in BIG}
    for it in range(3):
        r, _, _ = rates(OrderRoof(24, 16, 0, "entropy", mult), seeds)
        mult = {k: mult[k] / max(r[k], 0.02) for k in mult}
    print("calibrated weight multipliers (3 fixed-point steps at 24x16, loose, entropy): " + "  ".join("%s x%.1f" % kv for kv in mult.items()))
    for (W, H) in ((10, 8), (16, 12), (24, 16), (32, 24)):
        r, cnt, done = rates(OrderRoof(W, H, 0, "entropy", mult), seeds)
        print("   calibrated, applied at %2dx%-2d: " % (W, H) + "  ".join("%s %.2f" % kv for kv in r.items()))


# ---------------------------------------------------------------- E: packing baseline
class Packer:
    """Rejection-sampling rectangle placement on the toy roof itself (same parapet ring, same fixed bulkhead, same
    unit sizes, same per-object weights, same 1-cell deck clearance, E-W banks allowed for condensers/solar).
    Pick a type by weight, try up to 50 random positions, keep the first that fits. Optional access check:
    reject a placement that leaves any unit without a free face reachable from the door at path width 'access'."""

    def __init__(self, R, door):
        self.W, self.H, self.door = R.W, R.H, door
        bulk = {1 << R.idx[n] for n in R.name if n.startswith("Bulk")}
        wall = (1 << R.idx["Q"]) if "Q" in R.idx else -1
        self.base = [0 if m & (m - 1) else (-2 if m in bulk else (-3 if m == wall else -1)) for m in R.init]
        self.interior = [c for c, v in enumerate(self.base) if v == 0]

    def fits(self, lab, ut, k, w, h, x0, y0):
        W, H = self.W, self.H
        if x0 + w > W or y0 + h > H: return None
        cells = [(y0 + j) * W + x0 + i for j in range(h) for i in range(w)]
        if any(lab[c] != 0 for c in cells): return None
        cs = set(cells)
        for c in cells:
            for d in range(4):
                n = nbr(W, H, c, d)
                if n < 0: return None
                if n in cs or lab[n] == 0 or lab[n] == -3: continue   # -3 = tower wall: units may stand against it
                if d in (1, 3) and k in BANK and ut.get(lab[n]) == k: continue
                return None
        return cells

    def run(self, seed, cover, access=0, tries=50, counts=None):
        rng = random.Random(seed)
        lab = list(self.base); ut = {}; uc = {}
        BID = 10 ** 6; ut[BID] = "Bulk"; uc[BID] = [c for c, v in enumerate(lab) if v == -2]
        for c in uc[BID]: lab[c] = BID
        target, area, nid = cover * len(self.interior), 0, 1
        queue = [k for k, n in sorted(counts.items(), key=lambda kv: -SIZEA[kv[0]]) for _ in range(n)] if counts else None
        for step in range(1000):
            if queue is not None:
                if not queue: break
                k = queue.pop(0)
            else:
                if area >= target: break
                k = rng.choices([u[0] for u in UNITS], [u[3] for u in UNITS])[0]
            w, h = SIZE.get(k, (1, 1))
            for t in range(tries):
                c0 = rng.choice(self.interior)
                cells = self.fits(lab, ut, k, w, h, c0 % self.W, c0 // self.W)
                if not cells: continue
                for c in cells: lab[c] = nid
                ut[nid], uc[nid] = k, cells
                if access:
                    n, o = reach(self.W, self.H, lab, uc, ut, self.door, access)
                    if n != o:
                        for c in cells: lab[c] = 0
                        del ut[nid], uc[nid]; continue
                nid += 1; area += len(cells); break
        return lab, ut, uc


def score(W, H, res, door, ninterior):
    viol = cov = n1 = o1 = f1 = n2 = o2 = f2 = 0; cnt = Counter()
    for lab, ut, uc in res:
        viol += clearance_violations(W, H, lab, ut)
        cov += sum(len(c) for u, c in uc.items() if ut[u] != "Bulk") / float(ninterior)
        a, b = reach(W, H, lab, uc, ut, door, 1); n1 += a; o1 += b; f1 += a == b
        a, b = reach(W, H, lab, uc, ut, door, 2); n2 += a; o2 += b; f2 += a == b
        cnt.update(ut[u] for u in uc if ut[u] != "Bulk")
    S = float(len(res))
    return viol, cov / S, 100.0 * o1 / max(n1, 1), 100.0 * f1 / S, 100.0 * o2 / max(n2, 1), 100.0 * f2 / S, rel_rates(cnt), cnt


def exp_E(seeds=200):
    print("\n== E. Packing baseline vs loose WFC (same roof, units, weights, 1-cell clearance), %d seeds ==" % seeds)
    print("method            | ms/seed | clear. viol | cover  | reach w1 units/roofs | reach w2 units/roofs | per-weight rate vs 1x1: RTU Tank Mech MechR")
    for (W, H, L) in ((10, 8, 0), (16, 12, 0), (24, 16, 0), (32, 24, 0), (24, 16, 1)):
        R = toy.Roof(W, H, 0, L); door = door_cell(R); P = Packer(R, door)
        t0 = time.perf_counter(); res = [labels_from_wfc(R, R.solve(s)[0]) for s in range(seeds)]
        rows = [("WFC loose", (time.perf_counter() - t0) / seeds * 1000, res)]
        covw = score(W, H, res, door, len(P.interior))[1]
        for name, acc in (("pack", 0), ("pack + access w2", 2)):
            t0 = time.perf_counter(); res = [P.run(s, covw, access=acc) for s in range(seeds)]
            rows.append((name, (time.perf_counter() - t0) / seeds * 1000, res))
        print("-- %2dx%-2d %s (packer density target = WFC mean cover %.1f%%)" % (W, H, "L" if L else "rect", 100 * covw))
        for name, ms, res in rows:
            viol, cov, u1, r1, u2, r2, rel, cnt = score(W, H, res, door, len(P.interior))
            print("%-17s | %7.2f | %11d | %5.1f%% | %5.1f%% / %5.1f%%     | %5.1f%% / %5.1f%%     | %s"
                  % (name, ms, viol, 100 * cov, u1, r1, u2, r2, "  ".join("%.2f" % rel[k] for k in BIG)))
    req = {"Tank": 1, "RTU": 2, "Mech": 1, "MechR": 1, "Cond": 6, "Vent": 5, "Skylight": 3, "Solar": 7}
    R = toy.Roof(24, 16, 0); door = door_cell(R); P = Packer(R, door)
    err = 0; t0 = time.perf_counter(); full = 0; viol = 0
    for s in range(seeds):
        lab, ut, uc = P.run(s, 1.0, access=2, counts=req)
        got = Counter(ut[u] for u in uc if ut[u] != "Bulk")
        err += sum(abs(got[k] - req[k]) for k in req)
        n, o = reach(24, 16, lab, uc, ut, door, 2); full += n == o; viol += clearance_violations(24, 16, lab, ut)
    print("-- requested exact counts on 24x16, largest first, access w2 enforced: |count error| per roof %.3f, "
          "clearance violations %d, roofs fully reachable %.1f%%, %.1f ms/seed" % (err / float(seeds), viol, 100.0 * full / seeds,
                                                                                (time.perf_counter() - t0) / seeds * 1000))


# ---------------------------------------------------------------- F: thin rings
def match_q(a, b):
    return True if "q" in (a, b) else toy.match(a, b)


def ring_roof(OW, OH, depth, inner_wall):
    """Setback ring: OW x OH outline, tower void in the middle, ring 'depth' cells deep measured from the outline
    to the tower face. inner_wall=0: the toy convention (tower edge gets the parapet tile, units keep 1 cell away).
    inner_wall=1: tower edge is a wall tile that anything may touch (the doc's section 6.2 'wall border')."""
    R = toy.Roof.__new__(toy.Roof)
    R.W, R.H = OW, OH
    T = toy.tileset(0) + ([("Q", ("q",) * 4, 0.0)] if inner_wall else [])
    R.T = T; R.name = [t[0] for t in T]; R.idx = {n: i for i, n in enumerate(R.name)}; R.wt = [t[2] for t in T]
    n = len(T)
    R.allow = [[sum(1 << b for b in range(n) if match_q(T[a][1][d], T[b][1][(d + 2) % 4])) for a in range(n)] for d in range(4)]
    tower = lambda x, y: depth <= x < OW - depth and depth <= y < OH - depth
    outside = lambda x, y: not (0 <= x < OW and 0 <= y < OH)
    bit = lambda k: 1 << R.idx[k]
    free = sum(1 << i for i in range(n) if R.wt[i] > 0 and R.name[i] not in ("P", "X"))
    R.init = []
    for y in range(OH):
        for x in range(OW):
            if tower(x, y): R.init.append(bit("X"))
            elif any(outside(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)): R.init.append(bit("P"))
            elif any(tower(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)): R.init.append(bit("Q") if inner_wall else bit("P"))
            else: R.init.append(free)
    R.memo, R.ent = {}, {}
    return R


def exp_F(seeds=30):
    OW, OH = 30, 22
    print("\n== F. Setback rings around a tower, 1 m cells, outline %dx%d; depth = outline to tower face ==" % (OW, OH))
    for inner_wall in (0, 1):
        for depth in (3, 4, 5, 6, 7):
            R = ring_roof(OW, OH, depth, inner_wall)
            door = (OH - depth + 1) * OW + OW // 2
            P = Packer(R, door)
            inter = len(P.interior)
            wres = [];
            fail = 0
            for s in range(seeds):
                o, k = R.solve(s)
                if o is None: fail += 1; continue
                wres.append(labels_from_wfc(R, o))
            viol, cov, u1, r1, u2, r2, rel, cnt = score(OW, OH, wres, door, inter)
            pres = [P.run(s, 0.5, access=2, tries=20) for s in range(seeds)]
            pv, pcov, pu1, pr1, pu2, pr2, prel, pcnt = score(OW, OH, pres, door, inter)
            dn = float(max(len(wres), 1))
            print("depth %d, tower edge %-7s | free %3d cells (%d deep) | WFC: unsolved %d cover %4.1f%% big units/roof %.2f small %.2f,"
                  " reach w2 %5.1f%% | pack+access w2 (density cap 50%%, 20 tries/unit): cover %4.1f%% big %.2f small %.2f"
                  % (depth, "wall" if inner_wall else "parapet", inter, depth - 2, fail, 100 * cov,
                     sum(cnt[k] for k in BIG) / dn, sum(cnt[k] for k in SMALL) / dn, u2,
                     100 * pcov, sum(pcnt[k] for k in BIG) / float(seeds), sum(pcnt[k] for k in SMALL) / float(seeds)))
    print("   reserve-first arithmetic (doc 4.3 step 1 + 6.7) on a ring D m deep, 1 m cells: parapet cell 1, tower-face cell 1,"
          " clear path 2 (6 ft); RooftopProcessor inset 3 m from every edge")
    for D in (3, 4, 5, 6, 8, 10):
        left = D - 2 - 2
        print("   D=%2d m: free depth %d; after a 2-cell path %d (a unit also needs 1 deck cell on its far side -> deepest unit %d);"
              " IMC 10 ft edge rule leaves %s; RooftopProcessor inset-3 strip: %s"
              % (D, D - 2, max(left, 0), max(left - 1, 0), "%.1f m" % max(D - 2 * 3.05, 0) if D > 6.1 else "nothing (guard rail needed everywhere)",
                 "%d m" % (D - 6) if D > 6 else "EMPTY"))


if __name__ == "__main__":
    which = sys.argv[1:] or list("ABCDEF")
    print("wfc_review_v001 -- experiments %s" % " ".join(which))
    for w in which:
        t0 = time.perf_counter(); globals()["exp_" + w](); print("   [%s took %.0f s]" % (w, time.perf_counter() - t0))
