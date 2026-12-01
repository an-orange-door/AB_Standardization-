#!/usr/bin/env python3
"""
roof_build_plan_review_v001.py -- adversarial checks on roof_build_plan_v001.md
and roof_reference_v001.py.  Standard library only.  Does NOT modify either file.

Sections
  A  independent re-derivation of gate values (own code; nothing imported from the reference)
  B  the August independent L face table vs the L-inf oracle over the whole L
  C  uniform-weight counter-example search (unequal L, narrow U, unequal T, off-centre hole, notch)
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
print("\n=== C. uniform weights: drainage test of the L-inf surface on harder plans ===")
def drain_ok(p, loops, S):
    """Skeleton-face property: p lies on the plane of an edge whose perpendicular foot is ON that
    edge, and walking to the foot the arrival time falls at exactly unit rate."""
    t=linf_t(p,S)
    for a,b in S:
        if a[1]==b[1]:
            nrm=(0, 1 if inside(((a[0]+b[0])/2, a[1]+1e-6),loops) else -1); perp=(p[1]-a[1])*nrm[1]
            lo_,hi_=sorted((a[0],b[0])); on = lo_-1e-9<=p[0]<=hi_+1e-9
        else:
            nrm=(1 if inside((a[0]+1e-6,(a[1]+b[1])/2),loops) else -1, 0); perp=(p[0]-a[0])*nrm[0]
            lo_,hi_=sorted((a[1],b[1])); on = lo_-1e-9<=p[1]<=hi_+1e-9
        if not on or abs(perp-t)>1e-9: continue
        if all(abs(linf_t((p[0]-nrm[0]*s*t, p[1]-nrm[1]*s*t),S)-(1-s)*t)<1e-9 for s in (0.25,0.5,0.75,0.999)):
            return True
    return False
def naive_planes(p, loops, S):
    v=[]
    for a,b in S:
        if a[1]==b[1]: nz=1 if inside(((a[0]+b[0])/2,a[1]+1e-6),loops) else -1; v.append((p[1]-a[1])*nz)
        else: nx=1 if inside((a[0]+1e-6,(a[1]+b[1])/2),loops) else -1; v.append((p[0]-a[0])*nx)
    return min(v)
plans = {
 "L unequal arms (main 40x10, wing 6 wide x 30)": [[(0,0),(40,0),(40,10),(6,10),(6,40),(0,40)]],
 "U narrow arms (base 30x14, arms 4 wide x 12)":  [[(0,0),(30,0),(30,26),(26,26),(26,14),(4,14),(4,26),(0,26)]],
 "T unequal (bar 30x10, stem 6 wide x 20)":       [[(0,0),(30,0),(30,10),(18,10),(18,30),(12,30),(12,10),(0,10)]],
 "rect 30x20, off-centre hole 4..12 x 3..9, all edges moving": [[(0,0),(30,0),(30,20),(0,20)], [(4,3),(4,9),(12,9),(12,3)]],
 "rect 20x12 with a 2 m wide, 6 m deep notch (< half-span 6)": [[(0,0),(20,0),(20,12),(11,12),(11,6),(9,6),(9,12),(0,12)]],
}
random.seed(7)
for name, loops in plans.items():
    S=segs(loops); bad=0; tot_=0; diff=0
    xs=[p[0] for Lp in loops for p in Lp]; zs=[p[1] for Lp in loops for p in Lp]
    for _ in range(4000):
        p=(round(random.uniform(min(xs),max(xs)),3), round(random.uniform(min(zs),max(zs)),3))
        if not inside(p,loops): continue
        tot_+=1
        if not drain_ok(p,loops,S): bad+=1
        if abs(naive_planes(p,loops,S)-linf_t(p,S))>1e-6: diff+=1
    rep("C", bad==0, "%s: %d pts, drainage violations %d; naive min-of-planes differs at %d pts" % (name, tot_, bad, diff))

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
