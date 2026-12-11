# Reference photo: File:New York Cheesecake - 12387181333.jpg by Thriving Vegetarian (CC BY 2.0), https://commons.wikimedia.org/wiki/File:New_York_Cheesecake_-_12387181333.jpg
# Quiz picture for new-york-q10 (Story 5.2, D1/D3). One slice of New York cheesecake on a plate on a round cafe table,
# zoomed out so the slice takes about 36 % of the width, a pair with rome-maritozzo (same wall, table and plate).
# The wedge is built in 3D (plan x right, y away from the viewer, z up) and projected, so its straight edges and the
# plate ellipse share one perspective. Proportions are traced from the photo: tip to the right, the cut face towards the
# viewer, the rounded outer edge on the left, height about 0.3 of the length, a thin crumb crust. The wedge is turned
# 15 degrees so the cut face and the top both read. A fork lies on the table beside the plate.
# Light from the upper left: shade is 45-degree hatching, denser in deeper shade.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
CX0,CY0,KK=360,446,0.30                                              # plate centre on screen; depth foreshortening (plate ellipse 0.30)
PLR=186                                                              # plate radius
SR,SH,SCR=300,96,13                                                  # slice: tip-to-rim length, height (0.32 of it, as in the photo), crust
TIPX,TIPY=150,-56                                                    # the tip, in plan, from the plate centre
AF,AB=180,138                                                        # front and back cut faces (degrees): the photo's angle, cut face to the viewer
FORKX,FORKY,FORKA=280,-188,72                                        # fork: handle end in plan, direction
FS=1.45                                                              # fork scale
def rel(pts):
    """Path data for a polyline in relative steps between rounded points."""
    q=[(int(round(x)),int(round(y))) for x,y in pts]; o=f"M{q[0][0]} {q[0][1]}l"; out=[]
    for (x0,y0),(x1,y1) in zip(q,q[1:]):
        if (x1,y1)!=(x0,y0): out.append(f"{x1-x0} {y1-y0}")
    return (o+" ".join(out)).replace(" -","-")
def thin(pts,step=3.5):
    out=[pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>=step: out.append(p)
    out.append(pts[-1]); return out
def pl(pts,w,close=False):
    if len(pts)>1: d.path(rel(thin(pts,2.5))+("z" if close else ""),w)
def occ(pts): d.occlude(rel(thin(list(pts)+[pts[0]],5))+"z")
def shift(poly,dx,dy): return [(x+dx,y+dy) for x,y in poly]
def catmull(pts,n=6):
    out=[]
    for i in range(len(pts)-1):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out
def ccat(pts,n=6):
    m=len(pts); out=[]
    for i in range(m):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%m],pts[(i+2)%m]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    return out
def ell(cx,cy,rx,ry,n=96,a0=0,a1=2*math.pi): return [(cx+rx*math.cos(a0+(a1-a0)*k/n),cy+ry*math.sin(a0+(a1-a0)*k/n)) for k in range(n+(0 if a1-a0>=2*math.pi-1e-9 else 1))]
def ivs(poly,c):
    xs=[]
    for i in range(len(poly)):
        (x0,y0),(x1,y1)=poly[i-1],poly[i]; s0=x0+y0-c; s1=x1+y1-c
        if (s0>0)!=(s1>0): xs.append(x0+(x1-x0)*s0/(s0-s1))
    xs.sort(); return [(xs[k],xs[k+1]) for k in range(0,len(xs)-1,2)]
def union(iv):
    out=[]
    for a,b in sorted(iv):
        if out and a<=out[-1][1]: out[-1]=(out[-1][0],max(out[-1][1],b))
        else: out.append((a,b))
    return out
def minus(A,B):
    out=[]
    for a,b in A:
        cur=a
        for c,e in B:
            if e<=cur or c>=b: continue
            if c>cur: out.append((cur,c))
            cur=max(cur,e)
        if cur<b: out.append((cur,b))
    return out
def hatch45(ins,outs=(),gap=5,w=W4,minlen=2.5):
    """45-degree hatching (lower left to upper right) inside the union of polygons ins, outside those in outs."""
    pts=[p for q in ins for p in q]; c0=min(x+y for x,y in pts); c1=max(x+y for x,y in pts); c=c0+gap*0.5; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)]); B=union([v for q in outs for v in ivs(q,c)])
        for a,b in minus(A,B):
            if b-a>minlen/1.41:
                x0,y0,x1,y1=int(round(a)),int(round(c-a)),int(round(b)),int(round(c-b))
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)
def band(a,b):
    """Closed polygon between two open polylines a (top) and b (bottom), both running left to right."""
    return a+b[::-1]

# ======================================================================== the wall behind: a dado rail and boards
d.layer='back'
d.line(0,96,800,96,W3); d.line(0,103,800,103,W4)
for x in range(18,800,46): d.line(x,107,x,330,W4)

# ======================================================================== the round cafe table
d.new_layer('table')
TCX,TCY,TRX,TRY=400,392,560,136
TOP=ell(TCX,TCY,TRX,TRY,240)
FAR=sorted(p for p in TOP if -10<p[0]<810 and p[1]<TCY); FRONT=sorted(p for p in TOP if -10<p[0]<810 and p[1]>TCY)
occ(FAR+[(820,FAR[-1][1]),(820,700),(-20,700),(-20,FAR[0][1])])
pl(FAR,W2); pl(FRONT,W1)
EDGE=[(x,y+15) for x,y in FRONT]; pl(EDGE,W2)                      # the thickness of the top
hatch45([band(FRONT,EDGE)],[],gap=4.5)
hatch45([EDGE+[(810,620),(-10,620)]],[],gap=11)                    # the shade under the table
PX=EDGE[len(EDGE)//2][1]
hatch45([[(384,PX),(416,PX),(416,600),(384,600)]],[],gap=5.5)     # the pedestal, deep in that shade
for x in (384,416): d.line(x,PX+1,x,600,W2)

# ======================================================================== projection
OX,OY,K,CZ=CX0,CY0,KK,0.97                                          # plan origin = the plate's centre
def V(x,y,z=0): return (OX+x,OY-y*K-z*CZ)
def VV(pts,z=0): return [V(x,y,z) for x,y in pts]

# ======================================================================== the fork, flat on the table beside the plate
d.new_layer('fork')
FX,FY,FA=FORKX,FORKY,math.radians(FORKA)                            # handle end (plan) and direction
def fk(u,v): u*=FS; v*=FS; return (FX+u*math.cos(FA)-v*math.sin(FA),FY+u*math.sin(FA)+v*math.cos(FA))
FO=[(10-10*math.sin(t),-7.5*math.cos(t)) for t in [k*math.pi/12 for k in range(13)]]        # (10,-7.5) round to (10,7.5)
FO+=[(60,6.4),(100,4),(120,3.1),(130,5),(138,9.5),(146,13.6)]
for k,(v0,v1) in enumerate(((13.9,9.5),(6.1,1.7),(-1.7,-6.1),(-9.5,-13.9))):   # four tines, slots between
    if k: FO.append((150,v0))
    FO+=[(193,v0),(195,(v0+v1)/2),(193,v1)]
    if k<3: FO.append((150,v1))
FO+=[(146,-13.6),(138,-9.5),(130,-5),(120,-3.1),(100,-4),(60,-6.4)]
FORK=[V(*fk(u,v)) for u,v in FO]
hatch45([shift(FORK,6,3)],[FORK],gap=2.4)                           # its shadow on the table, lower right
occ(FORK); pl(FORK,W3,True)
pl([V(*fk(u,v)) for u,v in ((16,0),(90,0))],W4)                     # the ridge of the handle catching the light
hatch45([[V(*fk(u,v)) for u,v in ((20,-5.5),(96,-3.6),(96,-1.3),(20,-2.6))]],[],gap=2.4)  # the far half of the handle in shade

# ======================================================================== the plate
d.new_layer('plate')
PRX=PLR; PRY=PLR*K
RIM=ell(OX,OY,PRX,PRY); NEAR=ell(OX,OY+6,PRX,PRY,64,0,math.pi)
hatch45([shift(RIM,16,9)],[RIM,shift(RIM,0,6)],gap=3)             # its shadow on the table, lower right
occ(RIM); occ(shift(RIM,0,6))
pl(RIM,W2,True); pl(NEAR,W2)
pl([NEAR[0],RIM[0]],W2); pl([NEAR[-1],RIM[len(RIM)//2]],W2)
WELL=ell(OX,OY+3,PRX-30,PRY-11)
pl(WELL,W3,True)
hatch45([WELL],[shift(WELL,10,6)],gap=4.5)                         # far inner slope of the rim, in shade

# ======================================================================== the slice
R,H,CR=SR,SH,SCR                                                     # radius (tip to rim), height, crust
TX,TY=TIPX,TIPY
A1,A2=math.radians(AF),math.radians(AB)                              # front cut face, back cut face
def arc(a,k=1.0): return (TX+R*k*math.cos(a),TY+R*k*math.sin(a))
def arcs(a0,a1,n=40,k=1.0): return [arc(a0+(a1-a0)*i/n,k) for i in range(n+1)]
FOOT=[(TX,TY)]+arcs(A2,A1)
def soft(p):
    """A soft cake, not a ruler-straight block: every point of the slice nudged by one smooth, gentle wobble."""
    x,y=p; return (x+0.6*math.sin(x*0.06+y*0.09+0.7)+0.25*math.sin(x*0.19-y*0.05),
                   y+0.7*math.sin(x*0.07-y*0.05+2.1)+0.25*math.sin(x*0.21+y*0.13))
def S_(pts): return [soft(p) for p in pts]
def Vs(x,y,z=0): return soft(V(x,y,z))
def round_corner(pts,i,r0,r1,n=6):
    """Replace vertex i of a polyline by a short curve: a softly rounded edge."""
    p,a,b=pts[i],pts[i-1],pts[i+1]
    def towards(q,dist):
        m=math.hypot(q[0]-p[0],q[1]-p[1]) or 1; return (p[0]+(q[0]-p[0])*dist/m,p[1]+(q[1]-p[1])*dist/m)
    s,e=towards(a,r0),towards(b,r1)
    c=[((1-t)**2*s[0]+2*t*(1-t)*p[0]+t*t*e[0],(1-t)**2*s[1]+2*t*(1-t)*p[1]+t*t*e[1]) for t in [k/n for k in range(n+1)]]
    return pts[:i]+c+pts[i+1:]
def dense(a,b,n): return [(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
# its shadow on the plate: the top outline cast down and to the lower right
SHD=[V(x+H*0.55,y-H*0.18) for x,y in FOOT]
hatch45([SHD],[VV(FOOT)],gap=2.4)
d.new_layer('slice')
T0,T1=V(TX,TY,0),V(TX,TY,H)
F0,F1=V(*arc(A1),0),V(*arc(A1),H)
# outline: tip, the back cut edge, the curved rim, a rounded front-left corner, down to the plate, back to the tip
TOPRIM=VV(arcs(A2,A1),H)
SILR=dense(T0,T1,12)+dense(T1,TOPRIM[0],40)[1:-1]+TOPRIM+dense(F1,F0,12)[1:]+dense(F0,T0,40)[1:-1]
iF1=12+39+len(TOPRIM)-1
SILR=round_corner(SILR,iF1,9,7)
SIL=S_(SILR)
occ(SIL); pl(SIL,W1,True)
FRONTTOP=S_(round_corner([F0]+dense(F1,T1,40),1,0.01,9)[2:])   # the top edge of the cut face, from the rounded corner
pl(FRONTTOP,W2)
LEN=T0[0]-F0[0]
def along(t,up): return (F0[0]+LEN*t,F0[1]+(T0[1]-F0[1])*t-up)
rc=random.Random(3)

# ---- the top: baked golden-brown, an even light tone, darker towards the curved rim, a highlight at the front left
TOP=S_(VV(FOOT,H))
def top_tone(gap=6):
    """The even golden tone; each stroke stops short of a soft, ragged highlight at the front left."""
    r=random.Random(6); xs=[x+y for x,y in TOP]; c=min(xs)+gap*0.5; o=""; hx,hy=F1[0]+34,F1[1]-9
    while c<max(xs):
        for a,b in ivs(TOP,c):
            k=r.uniform(0.7,1.15); segs=[]; x=a; inside_=False; start=a
            for i in range(int((b-a)/1.5)+2):
                xx=min(b,a+i*1.5); hit=((xx-hx)/(44*k))**2+((c-xx-hy)/(13*k))**2<1
                if hit and not inside_: segs.append((start,xx)); inside_=True
                if not hit and inside_: start=xx; inside_=False
            if not inside_: segs.append((start,b))
            for u,v in segs:
                if v-u>2: o+=f"M{u:.1f} {c-u:.1f}L{v:.1f} {c-v:.1f}"
        c+=gap
    if o: d.path(o,W4)
top_tone()
def band_hatch(k0,gap,off_seed):
    """Hatching between the rim and the arc at k0 of the radius, set between the existing strokes."""
    poly=S_(VV(arcs(A2,A1)+arcs(A1,A2,40,k0),H))
    xs=[x+y for x,y in poly]; c=min(xs)+off_seed; o=""
    while c<max(xs):
        for a,b in ivs(poly,c):
            if b-a>2: o+=f"M{a:.1f} {c-a:.1f}L{b:.1f} {c-b:.1f}"
        c+=gap
    if o: d.path(o,W4)
band_hatch(0.84,6,3)                                                  # towards the rim: twice as dense
band_hatch(0.93,3,1.5)                                               # the rim itself, well browned
pl(S_(VV(arcs(A2+0.04,A1-0.12,40,0.95),H)),W4)                       # the soft roll of the rim's edge
for _ in range(9):                                                   # a few tiny baked flecks on the top
    u=rc.uniform(0.3,0.8); a=rc.uniform(A2+0.08,A1-0.06); x,y=Vs(*arc(a,u),H)
    d.path(f"M{x:.1f} {y:.1f}l1.4 0.3",W3)

# ---- the browned top edge of the cut face: a thin band of tone
BTOP=[(x,y+6) for x,y in FRONTTOP]
hatch45([FRONTTOP+BTOP[::-1]],[],gap=2.2)

# ---- the graham-cracker crust: about 13 % of the height, dark, a crumbly upper edge
n=48
CRT=catmull([soft(along(k/n,CR*CZ+rc.uniform(-2.4,2.4)+(2.2 if rc.random()<0.25 else 0))) for k in range(n+1)],3)
CRB=S_(dense(F0,T0,40))
CRUST=CRT+CRB[::-1]
pl(CRT,W3)
hatch45([CRUST],[],gap=1.7)                                          # dark biscuit
for _ in range(70):                                                  # crumbs, light specks in the dark
    t=rc.random(); x,y=along(t,rc.uniform(2.5,CR*CZ-2))
    d.path(f"M{x:.1f} {y:.1f}a1.1 0.9 0 1 0 2.2 0a1.1 0.9 0 1 0-2.2 0",W4)
for _ in range(6):                                                   # loose crumbs on the plate at its foot
    t=rc.uniform(0.05,1.0); x,y=along(t,-rc.uniform(3,9)); d.path(f"M{x:.1f} {y:.1f}l1.5 0.3",W3)

# ---- the filling: creamy and dense; short soft strokes, white on the lit left, light shade towards the tip
FILL=CRT[::-1]+BTOP                                                  # from the crust's top edge up to the browned band
ok=inside(FILL)
def dashes(t0,t1,gap,seed,off=0):
    """Short broken 45-degree strokes; each line starts at its own point between t0 and t1 of the length."""
    r=random.Random(seed); xs=[x+y for x,y in FILL]; c=min(xs)+gap*0.5+off; o=""
    while c<max(xs):
        for a,b in ivs(FILL,c):
            a=max(a+1.5,F0[0]+LEN*r.uniform(t0,t1)); b-=1.5; x=a
            while x<b:
                ln=r.uniform(5,7.5); e=min(b,x+ln)
                if e-x>2.5: o+=f"M{x:.1f} {c-x:.1f}L{e:.1f} {c-e:.1f}"
                x=e+r.uniform(3,4.5)
        c+=gap
    if o: d.path(o,W4)
dashes(0.30,0.55,7,1)
dashes(0.70,0.90,7,2,off=3.5)                                        # set between: denser by the tip
for _ in range(14):                                                  # small air pores
    t=rc.uniform(0.06,0.94); x,y=along(t,CR*CZ+rc.uniform(8,H*CZ-CR*CZ-14))
    rr=rc.uniform(0.9,1.6)
    if ok(x,y): d.path(f"M{x-rr:.1f} {y:.1f}a{rr:.1f} {rr*0.8:.1f} 0 1 0 {2*rr:.1f} 0a{rr:.1f} {rr*0.8:.1f} 0 1 0 {-2*rr:.1f} 0",W4)
save(d,"new-york-cheesecake",QUIZ)
