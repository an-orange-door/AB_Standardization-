"""wfc_toy_v001.py -- TOY tiled WFC for a rooftop. Standard library only.

A desk experiment for wfc_decoration_rooftops_v001.md. It measures restart rate, a global
property (walkway reachability) and tile-frequency drift for two hand-written socket tilesets.
It says NOTHING about VEX/Houdini performance and the tilesets are not AssetBash tools.

Model: simple tiled model, 4-neighbour sockets, AC-3 style propagation on bitmask domains,
min-Shannon-entropy observation, weighted choice, restart on contradiction (no backtracking).
Multi-cell units are split into one sub-tile per cell joined by private sockets.
Run:  python wfc_toy_v001.py
"""
import math, random, time, hashlib
from collections import Counter

DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))            # N E S W ; opposite = (d + 2) % 4
PAIRS = {frozenset(p) for p in (("g", "g"), ("g", "p"), ("g", "e"), ("g", "k"), ("g", "s"),
         ("p", "p"), ("p", "x"), ("x", "x"), ("k", "k"), ("s", "s"), ("w", "w"))}


def match(a, b):                                      # private sockets ("R:h0,0") match themselves only
    return a == b if ":" in a else frozenset((a, b)) in PAIRS


def big(name, w, h, weight, service=None):
    """Sub-tiles of a w x h unit. Outside faces 'e' (needs deck), service=(i, j, d) makes one face 'w'."""
    out = []
    for j in range(h):
        for i in range(w):
            s = ["e"] * 4
            if j > 0: s[0] = "%s:v%d,%d" % (name, i, j - 1)
            if j < h - 1: s[2] = "%s:v%d,%d" % (name, i, j)
            if i > 0: s[3] = "%s:h%d,%d" % (name, i - 1, j)
            if i < w - 1: s[1] = "%s:h%d,%d" % (name, i, j)
            if service and service[:2] == (i, j): s[service[2]] = "w"
            # any sub-tile may be the one that gets observed, so the unit's weight is shared between them
            out.append(("%s_%d%d" % (name, i, j), tuple(s), weight / float(w * h)))
    return out


def tileset(tight):
    """~10 unit types. tight=0 'loose': deck only. 1 'path': walkway tiles, every serviced unit must
    touch a walkway. 2 'pathNoT': the same without T and cross pieces (corridors and corners only)."""
    T = [("P", ("p",) * 4, 1.0), ("X", ("x",) * 4, 1.0), ("G", ("g",) * 4, 30.0)]
    sv = (lambda i, j, d: (i, j, d)) if tight else (lambda i, j, d: None)
    T += [("Vent", ("e",) * 4, 1.0), ("Skylight", ("e",) * 4, 0.7)]
    T += [("Cond", ("e", "k", "w" if tight else "e", "k"), 1.2)]         # condensers bank east-west
    T += [("Solar", ("e", "s", "e", "s"), 1.5)]                           # rows run east-west
    T += big("RTU", 2, 2, 1.0, sv(0, 1, 3)) + big("Mech", 3, 2, 0.8, sv(0, 1, 2))
    T += big("MechR", 2, 3, 0.8, sv(1, 2, 1)) + big("Tank", 2, 2, 0.5, sv(1, 1, 2))
    T += [(n, k, 0.0) for n, k, _ in big("Bulk", 2, 2, 0.0, (0, 1, 2) if tight else None)]   # fixed only
    if tight:                                                             # walkway pieces, no dead ends
        for m in range(16):
            n = bin(m).count("1")
            if n == 2 or (n > 2 and tight == 1):                        # tight == 2: no T or cross pieces
                T.append(("W%d" % m, tuple("w" if m >> d & 1 else "g" for d in range(4)), (0, 0, 1.0, 0.15, 0.05)[n]))
    return T


class Roof:
    def __init__(self, W, H, tight, lshape=False):
        self.W, self.H, self.T = W, H, tileset(tight)
        self.name = [t[0] for t in self.T]
        self.idx = {n: i for i, n in enumerate(self.name)}
        self.wt = [t[2] for t in self.T]
        n = len(self.T)
        self.allow = [[sum(1 << b for b in range(n) if match(self.T[a][1][d], self.T[b][1][(d + 2) % 4]))
                       for a in range(n)] for d in range(4)]
        void = lambda x, y: not (0 <= x < W and 0 <= y < H) or (lshape and x >= W * 0.6 and y < H * 0.4)
        self.init, bit = [], lambda *names: sum(1 << self.idx[k] for k in names)
        free = sum(1 << i for i in range(n) if self.wt[i] > 0 and self.name[i] not in ("P", "X"))
        for y in range(H):
            for x in range(W):
                if void(x, y): self.init.append(bit("X"))                 # outside the outline
                elif any(void(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)): self.init.append(bit("P"))
                else: self.init.append(free)                               # border ring = parapet
        bx, by = W // 3, H // 2                                           # fixed stair bulkhead
        for j in range(2):
            for i in range(2): self.init[(by + j) * W + bx + i] = bit("Bulk_%d%d" % (i, j))
        self.memo, self.ent = {}, {}

    def nb(self, c, d):
        x, y = c % self.W + DIRS[d][0], c // self.W + DIRS[d][1]
        return y * self.W + x if 0 <= x < self.W and 0 <= y < self.H else -1

    def propagate(self, dom, stack):
        while stack:
            c = stack.pop()
            for d in range(4):
                n = self.nb(c, d)
                if n < 0: continue
                key = (d, dom[c])
                if key not in self.memo:
                    m, a, i = dom[c], 0, 0
                    while m:
                        if m & 1: a |= self.allow[d][i]
                        m >>= 1; i += 1
                    self.memo[key] = a
                new = dom[n] & self.memo[key]
                if new != dom[n]:
                    if not new: return False                              # contradiction
                    dom[n] = new; stack.append(n)
        return True

    def attempt(self, rng):
        dom = list(self.init)
        if not self.propagate(dom, list(range(len(dom)))): return None
        while True:
            best, bc = 1e9, -1
            for c, m in enumerate(dom):                                   # min Shannon entropy + noise
                if m & (m - 1):
                    if m not in self.ent:
                        ws = [self.wt[i] for i in range(len(self.wt)) if m >> i & 1]
                        s = sum(ws); self.ent[m] = math.log(s) - sum(w * math.log(w) for w in ws) / s
                    e = self.ent[m] + 1e-6 * rng.random()
                    if e < best: best, bc = e, c
            if bc < 0: return [m.bit_length() - 1 for m in dom]
            ids = [i for i in range(len(self.wt)) if dom[bc] >> i & 1]
            dom[bc] = 1 << rng.choices(ids, [self.wt[i] for i in ids])[0]
            if not self.propagate(dom, [bc]): return None

    def solve(self, seed, max_tries=50):
        for k in range(max_tries):                                        # restart = new derived seed
            out = self.attempt(random.Random(seed * 1000 + k))
            if out: return out, k
        return None, max_tries

    def measure(self, out, tight):
        """Returns (unit counts, serviced units, serviced units a walkway/deck path links to the door)."""
        nm, W = [self.name[t] for t in out], self.W
        units = Counter(n.split("_")[0] for n in nm if n.endswith("_00") or n in ("Vent", "Skylight", "Cond", "Solar"))
        for c, n in enumerate(nm):                                        # integrity of multi-cell units
            if n.endswith("_00") and not n.startswith("Bulk"):
                w, h = {"RTU": (2, 2), "Mech": (3, 2), "MechR": (2, 3), "Tank": (2, 2)}[n[:-3]]
                assert all(nm[c + j * W + i] == "%s_%d%d" % (n[:-3], i, j) for j in range(h) for i in range(w))
        door = nm.index("Bulk_01") + W                                    # cell south of the door
        walk = (lambda c: nm[c][0] == "W") if tight else (lambda c: nm[c] == "G")
        seen, todo = set(), [door] if walk(door) else []
        while todo:
            c = todo.pop()
            if c in seen: continue
            seen.add(c)
            for d in range(4):
                n = self.nb(c, d)
                if n >= 0 and walk(n) and (not tight or self.T[out[c]][1][d] == "w"): todo.append(n)
        need = ok = 0
        for c, t in enumerate(out):
            if nm[c][0] in "WGPXB" or nm[c] in ("Vent", "Skylight", "Solar"): continue
            sides = [d for d in range(4) if self.T[t][1][d] == ("w" if tight else "e")]
            if tight and sides:
                need += 1; ok += self.nb(c, sides[0]) in seen
            elif not tight and nm[c].endswith(("_00", "Cond")):
                need += 1; ok += any(self.nb(c, d) in seen for d in sides)
        return units, need, ok


def show(R, out):
    sym = {"G": ".", "P": "#", "X": " ", "Vent": "v", "Skylight": "k", "Cond": "c", "Solar": "s"}
    for y in range(R.H):
        print("      " + "".join(sym.get(R.name[t], "+" if R.name[t][0] == "W" else R.name[t][0])
                                 for t in out[y * R.W:(y + 1) * R.W]))


def run(W, H, tight, lshape, seeds=200):
    R = Roof(W, H, tight, lshape)
    t0, restarts, failed, need, ok, full, cnt, cov, first = time.perf_counter(), 0, 0, 0, 0, 0, Counter(), 0.0, 0
    for s in range(seeds):
        out, k = R.solve(s)
        restarts += k; first += k > 0
        if out is None: failed += 1; continue
        u, n, o = R.measure(out, tight)
        cnt.update(u); need += n; ok += o; full += (n == o)
        cov += sum(1 for t in out if R.name[t][0] not in "WGPX") / float(sum(1 for m in R.init if m & (m - 1)) or 1)
    dt, done = (time.perf_counter() - t0) / seeds * 1000, max(seeds - failed, 1)
    a, b = R.solve(7)[0], R.solve(7)[0]                                   # determinism: same seed twice
    h = hashlib.md5(repr(a).encode()).hexdigest()[:8] if a == b and a else "MISMATCH/none"
    print("%-7s %-4s %2dx%-2d tiles=%2d | first-try contradiction %5.1f%%  restarts/seed %5.2f  unsolved(50 tries) %3d"
          " | %7.1f ms/seed | equip cover %4.1f%% | units reached %5.1f%%  roofs fully reached %5.1f%% | seed7 %s"
          % (("loose", "path", "pathNoT")[tight], "L" if lshape else "rect", W, H, len(R.T),
             100.0 * first / seeds, restarts / float(seeds),
             failed, dt, 100 * cov / done, 100.0 * ok / max(need, 1), 100.0 * full / done, h))
    if (W, H) == (24, 16) and a: show(R, a)
    return cnt, done


if __name__ == "__main__":
    print("TOY RESULTS -- pure Python, 200 seeds per row; not a statement about VEX or Houdini.")
    for tight in (0, 1, 2):
        for (W, H, L) in ((10, 8, False), (16, 12, False), (24, 16, False), (32, 24, False), (24, 16, True)):
            cnt, done = run(W, H, tight, L)
            if (W, H, L) == (24, 16, False):
                tot = float(sum(cnt.values()) - cnt["Bulk"])
                print("      mean units per 24x16 roof: " + "  ".join("%s %.2f" % (k, v / float(done))
                      for k, v in sorted(cnt.items()) if k != "Bulk") + "   (total %.1f)" % (tot / done))
    print("nominal weights: Cond 1.2  Mech 0.8  MechR 0.8  RTU 1.0  Skylight 0.7  Solar 1.5  Tank 0.5  Vent 1.0")
