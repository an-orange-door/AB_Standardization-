#!/usr/bin/env python3
"""
roof_build_plan_review_v001.py -- adversarial checks on roof_build_plan_v001.md
and roof_reference_v001.py.  Standard library only.  Does NOT modify either file.

Sections
  A  independent re-derivation of gate values (own code; nothing imported from the reference)
  B  the August independent L face table vs the L-inf oracle over the whole L
  C  brute-force kinetic straight skeleton vs the L-inf closed form (unequal L, narrow U, T, hole, notches)
  D  weights {0, w}: the plan rule "leave stationary edges out of the minimum"
  E  region difference on an L podium: collinear Perimeter/Abutment runs
  F  audit of the reference checks (a disjunct that cannot fail)
  G  U5 fallback offset formula vs the real collapse height
  H  winding / outward normal / Houdini face normal
Run:  python roof_build_plan_review_v001.py
"""
import math, random, importlib.util

TAN30 = math.tan(math.radians(30)); COS30 = math.cos(math.radians(30))
OUT = []
def rep(tag, ok, msg):
    s = "[%s] %s %s" % (tag, "OK  " if ok else "FAIL", msg)
    OUT.append(s); print(s)

def shoelace(P):
    return sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))

def inside(p, loops):
    x, z = p; c = False
    for Lp in loops:
        for i in range(len(Lp)):
            (x1,z1),(x2,z2) = Lp[i], Lp[(i+1)%len(Lp)]
            if (z1 > z) != (z2 > z) and x < x1 + (z-z1)*(x2-x1)/(z2-z1):
                c = not c
    return c

def seg_linf(p, a, b):
    if a[1] == b[1]:
        lo, hi = sorted((a[0], b[0])); along = max(0, lo-p[0], p[0]-hi); return max(along, abs(p[1]-a[1]))
    lo, hi = sorted((a[1], b[1])); along = max(0, lo-p[1], p[1]-hi); return max(along, abs(p[0]-a[0]))

def segs(loops):
    return [(Lp[i], Lp[(i+1)%len(Lp)]) for Lp in loops for i in range(len(Lp))]

def linf_t(p, S):
    return min(seg_linf(p, a, b) for a, b in S)

def area3(pts):
    cx = cy = cz = 0.0; o = pts[0]
    for i in range(1, len(pts)-1):
        u = [pts[i][k]-o[k] for k in range(3)]; v = [pts[i+1][k]-o[k] for k in range(3)]
        cx += u[1]*v[2]-u[2]*v[1]; cy += u[2]*v[0]-u[0]*v[2]; cz += u[0]*v[1]-u[1]*v[0]
    return 0.5*math.sqrt(cx*cx+cy*cy+cz*cz)

# ================================================================ A
print("\n=== A. independent re-derivation of gate values (pitch 30 deg unless stated) ===")
RECT = [(0,0),(12,0),(12,8),(0,8)]
L    = [(0,0),(32,0),(32,20),(16,20),(16,44),(0,44)]
U    = [(0,0),(30,0),(30,20),(20,20),(20,8),(10,8),(10,20),(0,20)]
T    = [(0,0),(24,0),(24,8),(16,8),(16,26),(8,26),(8,8),(0,8)]
QUAD = [(0,0),(14,0),(12,9),(1,7)]

best = max(min(x, 12-x, z, 8-z) for x in [i*0.01 for i in range(1201)] for z in [j*0.01 for j in range(801)])
rep("A1", abs(best*TAN30-2.309401) < 1e-6, "RECT 12x8 hip ridge Y (grid max of min edge distance, convex) = %.6f (plan 2.309401)" % (best*TAN30))

h = 4*TAN30
facets = [[(0,0,0),(12,0,0),(8,h,4),(4,h,4)], [(12,0,8),(0,0,8),(4,h,4),(8,h,4)],
          [(0,0,0),(4,h,4),(0,0,8)], [(12,0,0),(12,0,8),(8,h,4)]]
a = sum(area3(f) for f in facets)
rep("A2", abs(a-110.851252) < 1e-5, "RECT hip roof area from explicit 3D facets = %.6f (plan 110.851252)" % a)
gw = area3([(0,0,0),(0,0,8),(0,h,4)])
rep("A2b", abs(gw-9.237604) < 1e-5, "RECT gable wall triangle area (3D) = %.6f (plan 9.237604)" % gw)

def deck_raster(P, t=0.3, step=0.1):
    S = segs([P]); xs=[p[0] for p in P]; zs=[p[1] for p in P]; n=0
    for i in range(int(round((max(xs)-min(xs))/step))):
        for j in range(int(round((max(zs)-min(zs))/step))):
            q = (min(xs)+(i+.5)*step, min(zs)+(j+.5)*step)
            if inside(q,[P]) and linf_t(q,S) >= t: n += 1
    return n*step*step
for name, P, want in (("RECT",RECT,84.36),("L",L,978.76),("U",U,443.16),("T",T,306.36)):
    d = deck_raster(P)
    rep("A3", abs(d-want) < 1e-6, "%s deck (raster of 0.1 m cells with clearance >= 0.3) = %.6f (plan %s)" % (name, d, want))

def clip(poly, f):
    out=[]
    for i in range(len(poly)):
        p,q=poly[i],poly[(i+1)%len(poly)]; fp,fq=f(p),f(q)
        if fp>=0: out.append(p)
        if (fp>=0)!=(fq>=0):
            s=fp/(fp-fq); out.append((p[0]+s*(q[0]-p[0]),p[1]+s*(q[1]-p[1])))
    return out
Q = QUAD if shoelace(QUAD) > 0 else QUAD[::-1]
poly = [(-100,-100),(100,-100),(100,100),(-100,100)]
lines=[]
for i in range(4):
    a_,b_=Q[i],Q[(i+1)%4]; dx,dz=b_[0]-a_[0],b_[1]-a_[1]; Lg=math.hypot(dx,dz); n_=(-dz/Lg,dx/Lg)
    lines.append((a_,n_))
    poly = clip(poly, lambda p,a_=a_,n_=n_: (p[0]-a_[0])*n_[0]+(p[1]-a_[1])*n_[1]-0.3)
qd = abs(shoelace(poly))/2
rep("A4", abs(qd-88.426122) < 1e-6, "QUAD deck (big box clipped by 4 shifted half-planes) = %.6f (plan 88.426122)" % qd)

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
bestr=-1; bp=None
for i in range(4):
    for j in range(i+1,4):
        for k in range(j+1,4):
            M=[]; Rr=[]
            for (a_,n_) in (lines[i],lines[j],lines[k]):
                M.append([n_[0],n_[1],-1.0]); Rr.append(n_[0]*a_[0]+n_[1]*a_[1])
            D=det3(M)
            if abs(D)<1e-12: continue
            sol=[]
            for c in range(3):
                Mc=[row[:] for row in M]
                for r_ in range(3): Mc[r_][c]=Rr[r_]
                sol.append(det3(Mc)/D)
            px,pz,r=sol
            if all((px-a_[0])*n_[0]+(pz-a_[1])*n_[1] >= r-1e-9 for a_,n_ in lines) and r>bestr:
                bestr,bp=r,(px,pz)
rep("A5", abs(bestr*TAN30-2.410153)<1e-6 and abs(bp[0]-8.79599)<1e-5 and abs(bp[1]-4.17451)<1e-5,
    "QUAD apex (Chebyshev centre by edge triples) Y = %.6f at (%.5f, %.5f) (plan 2.410153 at (8.79599, 4.17451))" % (bestr*TAN30, bp[0], bp[1]))

r1 = 3/math.tan(math.radians(70)); Wi, Di = 12-2*r1, 8-2*r1
h2 = (Di/2)*math.tan(math.radians(20)); top = 3+h2
lo = [(0,0,0),(12,0,0),(12,0,8),(0,0,8)]; cu = [(r1,3,r1),(12-r1,3,r1),(12-r1,3,8-r1),(r1,3,8-r1)]
fac = [[lo[i],lo[(i+1)%4],cu[(i+1)%4],cu[i]] for i in range(4)]
rx0, rx1, rz = r1+Di/2, 12-r1-Di/2, 4.0
fac += [[cu[0],cu[1],(rx1,top,rz),(rx0,top,rz)], [cu[2],cu[3],(rx0,top,rz),(rx1,top,rz)],
        [cu[3],cu[0],(rx0,top,rz)], [cu[1],cu[2],(rx1,top,rz)]]
ma = sum(area3(f) for f in fac)
rep("A6", abs(ma-174.514214)<1e-5 and abs(top-4.058458)<1e-6 and abs(r1-1.091911)<1e-6,
    "RECT mansard 70deg/3m then 20deg: run %.6f, ridge %.6f, area from 8 explicit 3D facets %.6f (plan 1.091911 / 4.058458 / 174.514214)" % (r1, top, ma))

R = 4.0; br, by = R-R/math.sqrt(2), R/math.sqrt(2)
prof = [(0,0),(br,by),(4,4),(8-br,by),(8,0)]
ga = sum(area3([(0,prof[i][1],prof[i][0]),(12,prof[i][1],prof[i][0]),(12,prof[i+1][1],prof[i+1][0]),(0,prof[i+1][1],prof[i+1][0])]) for i in range(4))
rep("A7", abs(ga-146.950438)<1e-5 and abs(br-1.171573)<1e-6 and abs(by-2.828427)<1e-6,
    "gambrel (demi-octagon, span 8, length 12): break (%.6f, %.6f), ridge 4.0, area from 3D facets %.6f (plan 146.950438)" % (br, by, ga))

pod=(0,30,0,20); tow=(10,20,7,13)
def cell(i,j):
    return (pod[0]<=i<pod[1] and pod[2]<=j<pod[3]) and not (tow[0]<=i<tow[1] and tow[2]<=j<tow[3])
area=sum(1 for i in range(0,30) for j in range(0,20) if cell(i,j))
per=ab=0
for i in range(-1,31):
    for j in range(-1,21):
        if not cell(i,j): continue
        for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
            ni,nj=i+di,j+dj
            if cell(ni,nj): continue
            if tow[0]<=ni<tow[1] and tow[2]<=nj<tow[3]: ab+=1
            else: per+=1
rep("A8", (area,per,ab)==(540,100,32), "RING by 1 m raster: region %d m2, perimeter %d m, abutment %d m (plan 540 / 100 / 32)" % (area,per,ab))
rep("A9", abs((29.4*19.4-60)-510.36)<1e-9, "RING flat deck (30-0.6)(20-0.6)-60 = %.4f (plan 510.36)" % (29.4*19.4-60))
r=3/math.tan(math.radians(70)); dk=(30-2*r)*(20-2*r)-60; sk=(540-dk)/math.cos(math.radians(70))
rep("A9b", abs(dk-435.578006)<1e-5 and abs(sk-305.309487)<1e-5, "RING skirt deck %.6f, skirt area %.6f (plan 435.578006 / 305.309487)" % (dk, sk))
rep("A9c", abs(29.4*(3.048-0.3)-80.7912)<1e-9 and abs(29.4*(4.572-0.3)-125.5968)<1e-9, "STRIP10/15 decks 80.7912 / 125.5968")

aug_faces = {
 "AB":[(0,0),(32,0),(22,10),(10,10)], "BC":[(32,0),(32,20),(22,10)],
 "CD":[(32,20),(16,20),(8,12),(10,10),(22,10)], "DE":[(16,20),(16,44),(8,36),(8,12)],
 "EF":[(16,44),(0,44),(8,36)], "FA":[(0,44),(0,0),(10,10),(8,12),(8,36)]}
aug_line = {"AB":((0,0),(0,1)), "BC":((32,0),(-1,0)), "CD":((32,20),(0,-1)),
            "DE":((16,20),(-1,0)), "EF":((16,44),(0,-1)), "FA":((0,0),(1,0))}
tot = sum(abs(shoelace(f))/2 for f in aug_faces.values())
rep("A10", abs(tot/COS30-1182.413351)<1e-5, "L roof area from the six independent August faces / cos30 = %.6f (plan 1182.413351)" % (tot/COS30))
rep("A10b", abs(10*TAN30-5.773503)<1e-6 and abs(8*TAN30-4.618802)<1e-6, "L ridges: t = 10 and 8 (August s1.7) -> 5.773503 / 4.618802")

# ================================================================ B
print("\n=== B. L-inf oracle vs the August face-by-face roof over the whole L ===")
random.seed(1); SL=segs([L]); worst=0; n=0
for _ in range(20000):
    p=(random.uniform(0,32), random.uniform(0,44))
    if not inside(p,[L]): continue
    t_face=None
    for k,f in aug_faces.items():
        if inside(p,[f]):
            a_,nn=aug_line[k]; t_face=(p[0]-a_[0])*nn[0]+(p[1]-a_[1])*nn[1]; break
    if t_face is None: continue
    worst=max(worst,abs(t_face-linf_t(p,SL))); n+=1
rep("B1", worst<1e-9, "%d random points in the L: max abs(August face plane - L-inf oracle) = %.2e" % (n, worst))

# ================================================================ C
print(chr(10) + "=== C. brute-force kinetic straight skeleton (event simulation, own code) vs the L-inf closed form ===")
# Exact wavefront simulator: loops of vertices moving at constant velocity between events; events = edge
# collapse and vertex-hits-edge (split, or merge with another loop). Weighted: an edge weight is the speed of
# its supporting line. Arrival time of a point = when it leaves every wavefront loop (bisection on t).
def _norm(a, b):
    dx, dz = b[0]-a[0], b[1]-a[1]; Lg = math.hypot(dx, dz)
    return (-dz/Lg, dx/Lg), (dx/Lg, dz/Lg)
def _vel(pin, p, pout, win, wout):
    n1, _ = _norm(pin, p); n2, _ = _norm(p, pout)
    det = n1[0]*n2[1]-n1[1]*n2[0]
    if abs(det) < 1e-12:
        if n1[0]*n2[0]+n1[1]*n2[1] > 0 and abs(win-wout) < 1e-12:
            return (n1[0]*win, n1[1]*win)
        raise ValueError("parallel adjacent edges with different weight or antiparallel: ill-posed")
    return ((win*n2[1]-wout*n1[1])/det, (n1[0]*wout-n2[0]*win)/det)
def _clean(loop):
    changed = True
    while changed and len(loop) >= 3:
        changed = False
        n = len(loop)
        for i in range(n):
            a, b, c = loop[i-1], loop[i], loop[(i+1) % n]
            if math.hypot(b[0]-a[0], b[1]-a[1]) < 1e-7:
                loop.pop(i); changed = True; break
            ux, uz = b[0]-a[0], b[1]-a[1]; vx, vz = c[0]-b[0], c[1]-b[1]
            cr = ux*vz-uz*vx; dt = ux*vx+uz*vz
            lu, lv = math.hypot(ux, uz), math.hypot(vx, vz)
            if lv < 1e-7: continue
            if abs(cr) < 1e-7*lu*lv and dt < 0:
                loop.pop(i); changed = True; break
            if abs(cr) < 1e-7*lu*lv and dt > 0 and abs(a[2]-b[2]) < 1e-12:
                loop.pop(i); changed = True; break
    return loop
def _area(loop):
    return sum(loop[i][0]*loop[(i+1) % len(loop)][1]-loop[(i+1) % len(loop)][0]*loop[i][1] for i in range(len(loop)))/2
def simulate(loops_in, weights_in, tmax=1e3):
    """loops_in: outer loop with positive (x,z) area, holes negative. weights_in: per loop, per edge."""
    loops = [[[p[0], p[1], w] for p, w in zip(Lp, W)] for Lp, W in zip(loops_in, weights_in)]
    t = 0.0; snaps = []
    for _it in range(500):
        loops = [_clean(Lp) for Lp in loops]
        loops = [Lp for Lp in loops if len(Lp) >= 3 and abs(_area(Lp)) > 1e-9]
        if not loops:
            snaps.append((t, [], []))
            break
        vel = []
        for Lp in loops:
            n = len(Lp); vel.append([_vel(Lp[i-1], Lp[i], Lp[(i+1) % n], Lp[i-1][2], Lp[i][2]) for i in range(n)])
        snaps.append((t, [[tuple(p) for p in Lp] for Lp in loops], vel))
        best = (tmax, None)
        for li, Lp in enumerate(loops):
            n = len(Lp)
            for i in range(n):
                a, b = Lp[i], Lp[(i+1) % n]; _, d = _norm(a, b)
                rate = (vel[li][(i+1) % n][0]-vel[li][i][0])*d[0]+(vel[li][(i+1) % n][1]-vel[li][i][1])*d[1]
                if rate < -1e-12:
                    tc = -math.hypot(b[0]-a[0], b[1]-a[1])/rate
                    if tc < best[0]: best = (tc, ("edge", li, i))
        for lj, Lv in enumerate(loops):
            for j in range(len(Lv)):
                V = Lv[j]; vj = vel[lj][j]
                for li, Lp in enumerate(loops):
                    n = len(Lp)
                    for i in range(n):
                        if li == lj and (i == j or (i+1) % n == j): continue
                        A, B = Lp[i], Lp[(i+1) % n]; nrm, d = _norm(A, B); we = A[2]
                        s0 = nrm[0]*(V[0]-A[0])+nrm[1]*(V[1]-A[1]); rate = nrm[0]*vj[0]+nrm[1]*vj[1]-we
                        if s0 <= 1e-9 or rate >= -1e-12: continue
                        tc = -s0/rate
                        if tc >= best[0]: continue
                        At = (A[0]+vel[li][i][0]*tc, A[1]+vel[li][i][1]*tc)
                        Bt = (B[0]+vel[li][(i+1) % n][0]*tc, B[1]+vel[li][(i+1) % n][1]*tc)
                        Vt = (V[0]+vj[0]*tc, V[1]+vj[1]*tc)
                        Lt = math.hypot(Bt[0]-At[0], Bt[1]-At[1])
                        if Lt < 1e-9: continue
                        u = ((Vt[0]-At[0])*(Bt[0]-At[0])+(Vt[1]-At[1])*(Bt[1]-At[1]))/(Lt*Lt)
                        if 1e-9 < u < 1-1e-9:
                            best = (tc, ("split", lj, j, li, i))
        dt, ev = best
        if ev is None:
            break
        for li, Lp in enumerate(loops):
            for i in range(len(Lp)):
                Lp[i][0] += vel[li][i][0]*dt; Lp[i][1] += vel[li][i][1]*dt
        t += dt
        if ev[0] == "edge":
            _, li, i = ev; Lp = loops[li]; n = len(Lp)
            a, b = Lp[i], Lp[(i+1) % n]
            b[0], b[1] = a[0], a[1]
        else:
            _, lj, j, li, i = ev
            Lv = loops[lj]; V = Lv[j]
            X = [V[0], V[1], V[2]]
            if li == lj:
                Lp = loops[li]; n = len(Lp)
                A = Lp[i]; Xb = [V[0], V[1], A[2]]
                seq = Lp[j:]+Lp[:j]
                k = (i - j) % n
                loop1 = [X] + [list(p) for p in seq[1:k+1]]
                loop2 = [Xb] + [list(p) for p in seq[k+1:]]
                loops = [Lp_ for idx, Lp_ in enumerate(loops) if idx != li] + [loop1, loop2]
            else:
                Lp = loops[li]; n = len(Lp); A = Lp[i]
                Xb = [V[0], V[1], A[2]]
                seqv = Lv[j:]+Lv[:j]; seqe = Lp[(i+1) % n:]+Lp[:(i+1) % n]
                merged = [X] + [list(p) for p in seqv[1:]] + [Xb] + [list(p) for p in seqe]
                loops = [Lp_ for idx, Lp_ in enumerate(loops) if idx not in (li, lj)] + [merged]
    return snaps
def wavefront_at(snaps, t):
    k = max(i for i in range(len(snaps)) if snaps[i][0] <= t+1e-15)
    t0, L0, V0 = snaps[k]
    return [[(p[0]+v[0]*(t-t0), p[1]+v[1]*(t-t0)) for p, v in zip(Lp, Vl)] for Lp, Vl in zip(L0, V0)]
def arrival(snaps, p, hi=200.0):
    lo_ = 0.0
    for _ in range(45):
        mid = (lo_+hi)/2
        if inside(p, wavefront_at(snaps, mid)): lo_ = mid
        else: hi = mid
    return lo_
def pos(loop):
    return loop if shoelace(loop) > 0 else loop[::-1]
def neg(loop):
    return loop if shoelace(loop) < 0 else loop[::-1]

snapsL = simulate([pos(L)], [[1.0]*6])
random.seed(3); worst = 0
for _ in range(400):
    p = (random.uniform(0, 32), random.uniform(0, 44))
    if not inside(p, [L]): continue
    worst = max(worst, abs(arrival(snapsL, p)-linf_t(p, segs([L]))))
rep("C0", worst < 1e-6, "simulator vs the August-verified L: max abs difference %.2e over random points" % worst)

plans = {
 "L unequal arms (main 40x10, wing 6 wide x 30)": [[(0,0),(40,0),(40,10),(6,10),(6,40),(0,40)]],
 "U narrow arms (base 30x14, arms 4 wide x 12)":  [[(0,0),(30,0),(30,26),(26,26),(26,14),(4,14),(4,26),(0,26)]],
 "T unequal (bar 30x10, stem 6 wide x 20)":       [[(0,0),(30,0),(30,10),(18,10),(18,30),(12,30),(12,10),(0,10)]],
 "rect 30x20, off-centre hole 4..12 x 3..9, all edges moving": [[(0,0),(30,0),(30,20),(0,20)], [(4,3),(4,9),(12,9),(12,3)]],
 "rect 20x12 with a 2 m wide, 6 m deep notch (narrower than half-span 6)": [[(0,0),(20,0),(20,12),(11,12),(11,6),(9,6),(9,12),(0,12)]],
 "rect 21x13 with a 3 m wide, 5 m deep off-centre notch":  [[(0,0),(21,0),(21,13),(9,13),(9,8),(6,8),(6,13),(0,13)]],
}
random.seed(7)
for name, loops in plans.items():
    lp = [pos(loops[0])] + [neg(hh) for hh in loops[1:]]
    snaps = simulate(lp, [[1.0]*len(x) for x in lp])
    S = segs(loops); worst = 0; npt = 0; wpt = None
    xs = [p[0] for Lp in loops for p in Lp]; zs = [p[1] for Lp in loops for p in Lp]
    for _ in range(600):
        p = (random.uniform(min(xs), max(xs)), random.uniform(min(zs), max(zs)))
        if not inside(p, loops): continue
        npt += 1; dlt = abs(arrival(snaps, p)-linf_t(p, S))
        if dlt > worst: worst, wpt = dlt, p
    tail = "" if worst < 1e-6 else " at (%.3f, %.3f)" % wpt
    rep("C", worst < 1e-6, "%s: %d pts, %d snapshots, max abs(simulated - L-inf) = %.2e%s" % (name, npt, len(snaps), worst, tail))

Lpos = pos(L)
wts = []
for i in range(6):
    ends = sorted([Lpos[i], Lpos[(i+1) % 6]])
    wts.append(0.0 if ends == [(16, 20), (32, 20)] else 1.0)
movingW = [s for s, w in zip(segs([Lpos]), wts) if w > 0]
try:
    snapsW = simulate([Lpos], [wts])
    for p in ((10.0, 19.9), (12.0, 18.0), (6.0, 19.0), (20.0, 10.0)):
        ts, tc = arrival(snapsW, p), linf_t(p, movingW)
        rep("C-w", abs(ts-tc) < 1e-6, "weighted L (Edge_04 w=0) at %s: simulated t = %.4f, plan closed form t = %.4f" % (p, ts, tc))
except ValueError as ex:
    print("[C-w] simulator stopped: %s" % ex)

# C2: the plan's OWN weighted test cases (gables at convex ends, shed on a rectangle): closed form vs simulator
def wcase(name, loop, zero_edges):
    Lp_ = pos(loop); n = len(Lp_)
    zs_ = [sorted(e) for e in zero_edges]
    w = [0.0 if sorted([Lp_[i], Lp_[(i+1) % n]]) in zs_ else 1.0 for i in range(n)]
    mv = [s for s, ww in zip(segs([Lp_]), w) if ww > 0]
    try:
        sn = simulate([Lp_], [w])
    except ValueError as ex:
        print("[C2] %s: simulator stopped (%s)" % (name, ex)); return
    random.seed(11); worst = 0; wp = None; npt = 0
    xs_ = [p[0] for p in loop]; zz_ = [p[1] for p in loop]
    for _ in range(500):
        p = (random.uniform(min(xs_), max(xs_)), random.uniform(min(zz_), max(zz_)))
        if not inside(p, [loop]): continue
        npt += 1; dlt = abs(arrival(sn, p)-linf_t(p, mv))
        if dlt > worst: worst, wp = dlt, p
    tail = "" if worst < 1e-6 else " at (%.3f, %.3f)" % wp
    rep("C2", worst < 1e-6, "%s: %d pts, max abs(simulated - closed form) = %.2e%s" % (name, npt, worst, tail))
wcase("RECT gable (ends x=0, x=12 at w=0)", RECT, [[(0,0),(0,8)], [(12,0),(12,8)]])
wcase("RECT shed (eave z=0, three edges w=0)", RECT, [[(12,0),(12,8)], [(12,8),(0,8)], [(0,8),(0,0)]])
wcase("L cross-gable (plan s4.4 gable ends)", L, [[(0,44),(16,44)], [(32,20),(32,0)]])
wcase("U gabled legs", U, [[(0,20),(10,20)], [(20,20),(30,20)]])
wcase("T cross-gable (three ends)", T, [[(0,0),(0,8)], [(24,0),(24,8)], [(8,26),(16,26)]])
wcase("L shed, eave Edge_06 (z=0): reflex edges w=0", L, [[(0,0),(0,44)], [(0,44),(16,44)], [(16,44),(16,20)], [(16,20),(32,20)], [(32,20),(32,0)]])
wcase("L shed, eave Edge_05 (x=32)", L, [[(0,0),(0,44)], [(0,44),(16,44)], [(16,44),(16,20)], [(16,20),(32,20)], [(32,0),(0,0)]])
wcase("L, gable on Edge_03 (16,44)->(16,20) only (reflex-adjacent)", L, [[(16,44),(16,20)]])

# ================================================================ D
print("\n=== D. weights {0, w}: leaving stationary edges out of the minimum ===")
def wavefront_L_edge04_fixed(t):
    # Edge_04 (16,20)->(32,20) does not move; every other edge moves in at unit speed.
    return [(t,t),(32-t,t),(32-t,20),(16-t,20),(16-t,44-t),(t,44-t)]
def simple(P):
    n=len(P)
    def o(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    def X(a,b,c,d): return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
    return not any(X(P[i],P[(i+1)%n],P[j],P[(j+1)%n]) for i in range(n) for j in range(i+2,n) if not (i==0 and j==n-1))
p=(10.0,19.9)
moving=[((0,0),(0,44)),((0,44),(16,44)),((16,44),(16,20)),((32,20),(32,0)),((32,0),(0,0))]
tcf=linf_t(p,moving)
ok_simple=all(simple(wavefront_L_edge04_fixed(t)) and min(math.dist(*e) for e in segs([wavefront_L_edge04_fixed(t)]))>0 for t in (1,3,6,7.99))
still_in=all(inside(p,[wavefront_L_edge04_fixed(t)]) for t in (6.0,7.0,7.99))
rep("D1", not (still_in and ok_simple),
    "L with Edge_04 (16,20)->(32,20) stationary: closed form t%s = %.1f (Y %.3f). The true wavefront is a simple polygon "
    "of offset lines for t < 8 (checked) and still CONTAINS the point at t = 6, 7, 7.99, so the true t >= 8; after the "
    "t = 8 split the x = 0 front reaches it at t = 10. Height error %.3f m at 30 deg." % (p, tcf, tcf*TAN30, (10-tcf)*TAN30))
eave=[((32,20),(32,0))]
q=(14.0,43.0); tcf=linf_t(q,eave); plane=32-q[0]
rep("D2", abs(tcf-plane)<1e-9,
    "shed on the L, eave = Edge_05 (x=32), all else w=0: closed form t%s = %.1f, but the only moving edge plane gives %.1f "
    "-> a vertex on NO source plane" % (q, tcf, plane))
q2=(4.0,40.0); eave2=[((16,20),(32,20))]
rep("D2b", False,
    "shed on the L, eave = inner Edge_04 (moves toward -z): wing point %s is behind the only moving edge and is never swept; "
    "closed form still returns t = %.1f (the Edge_04 plane there = %.1f, below grade)" % (q2, linf_t(q2,eave2), 20-q2[1]))
podp=[(0,0),(30,0),(30,20),(0,20)]
per_s=segs([podp]); q3=(15.0,7.5)
print("[D3] info: podium 30x20, tower 10..20 x 1..7 (1 m front strip), SkirtOnAbutment: closed form t%s = %.1f, reached by "
      "the z=0 eave THROUGH the tower; the back eave would give %.1f. Which is right depends on how two adjacent parallel "
      "edges of different weight are resolved (ill-posed); the plan does not choose." % (q3, linf_t(q3,per_s), 20-q3[1]))

# ================================================================ E
print("\n=== E. region difference on an L podium whose wing rises as a tower ===")
spec=importlib.util.spec_from_file_location("ref", r"U:/AB_Standardization/research/roof_reference_v001.py")
ref=importlib.util.module_from_spec(spec); spec.loader.exec_module(ref)
regs=ref.region_difference(L,[[(0,20),(16,20),(16,44),(0,44)]])
for Rg in regs:
    E=Rg["outer"]
    for e in E: print("      %s -> %s %s" % (e[0], e[1], e[2]))
    mixed=[]
    for i in range(len(E)):
        e0,e1=E[i-1],E[i]
        cr=(e0[1][0]-e0[0][0])*(e1[1][1]-e1[0][1])-(e0[1][1]-e0[0][1])*(e1[1][0]-e1[0][0])
        if e0[2]!=e1[2] and abs(cr)<1e-12: mixed.append(e1[0])
    rep("E1", not mixed, "region area %.1f: collinear Perimeter/Abutment junction(s) at %s -- plan s3.2 refuses mixed-weight "
        "collinear runs; DissolveCollinear (default ON) would delete exactly this vertex" % (ref.region_area(Rg), mixed))
try:
    Pc,Vc,Ec=ref.classify([(0,0),(6,0),(12,0),(12,8),(0,8)]); ref.mitred_inset(Pc,Ec,0.3); rep("E2",True,"inset on collinear outline")
except ZeroDivisionError:
    rep("E2", False, "reference mitred_inset() raises ZeroDivisionError on a collinear vertex; no per-edge (t on Perimeter, 0 on "
        "Abutment) inset exists anywhere in the reference -- the S3 terrace-deck gate values are typed formulas")

# ================================================================ F
print("\n=== F. audit of the reference checks ===")
Pl,Vl,El=ref.classify(L); ge=ref.gable_ends_rectilinear(Pl,El,Vl)
first=sorted(map(tuple,(El[i-1]["a"] for i in ge)))
rep("F1", first==[(16.0,44.0),(32.0,0.0)],
    "reference line 470: first disjunct compares %s with [(16,44),(32,0)] -> False; the check passes only via "
    "the trailing  or len(ge) == 2  so WHICH edges are gable ends is never asserted (ge = %s)" % (first, ge))

# ================================================================ G
print("\n=== G. U5 fallback  offset = 1.01 x bbox diagonal x max weight  vs the real collapse height ===")
for name,(W_,D_) in (("RECT 12x8",(12,8)),("square 10x10",(10,10))):
    diag=math.hypot(W_,D_)
    for deg in (30,45,60,63,70):
        th=math.radians(deg); off=1.01*diag/math.tan(th); need=(min(W_,D_)/2)*math.tan(th)
        rep("G", off>=need, "%s at %d deg: offset %.3f vs ridge height %.3f" % (name, deg, off, need))

# ================================================================ H
print("\n=== H. winding: CCW from above, negative (x,z) shoelace, outward (-d.z, 0, d.x), Houdini normal ===")
sq=[(0,0),(0,8),(12,8),(12,0)]
scr=[(x,-z) for x,z in sq]   # Houdini Top view: +X right, +Z toward the bottom of the screen
ccw_screen = shoelace(scr) > 0
rep("H1", ccw_screen and shoelace(sq)<0, "plan worked rectangle: (x,z) shoelace %d < 0, and it runs CCW on screen seen from above = %s" % (shoelace(sq), ccw_screen))
ny=0.0; P3=[(x,0.0,z) for x,z in sq]
for i in range(4):
    a_,b_=P3[i],P3[(i+1)%4]; ny+=(a_[2]-b_[2])*(a_[0]+b_[0])
rep("H2", -ny<0, "right-hand (Newell) normal Y = %+.0f; the Houdini clockwise-front convention gives Y = %+.0f -> face normal DOWN, as measured live" % (ny, -ny))
d=(0,1); outn=(-d[1],d[0])
rep("H3", outn==(-1,0), "Edge_01 (0,0)->(0,8): d = (x 0, z 1), outward (-d.z, d.x) = %s = -X for the wall at x = 0" % (outn,))

print("\nSUMMARY: %d FAIL lines (A-C, H: a FAIL would mean the plan number or claim is wrong; D-G: FAIL = defect found)" % sum(1 for s in OUT if " FAIL " in s))
