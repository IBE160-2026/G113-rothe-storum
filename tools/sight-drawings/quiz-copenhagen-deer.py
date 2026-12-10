from lib import *
# Reference photo: File:Fallow Deer Buck - Margam Deer Park - geograph.org.uk - 2631547.jpg by Mick Lobb (CC BY-SA 2.0), https://commons.wikimedia.org/wiki/File:Fallow_Deer_Buck_-_Margam_Deer_Park_-_geograph.org.uk_-_2631547.jpg
# Quiz picture for copenhagen-q05 (Story 5.2, D1/D3): the deer of Dyrehaven. One fallow buck side-on, walking right
# through the grass, traced from the photo (scaled 0.7, so photo x,y -> 0.7x-7, 0.7y+22): his outline, the legs in
# mid-stride, the raised neck and head, both ears and the young antlers that broaden into small palms at the top.
# The coat tells the species: rows of white spots, the dark line along the back, the pale belly, and the white rump
# with the black-edged tail. Shading is sparse and follows the form (under the belly and neck, the far legs).
# The traced buck is then drawn at 83 % for room around him. Behind him, kept light: the meadow edge at his belly,
# a low tree line and an old oak, as in the deer park; in front, tall grass clumps hide his hooves. Light from the upper left.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(7)


# ---------- helpers ----------
def _cr(pts, closed):
    """Catmull-Rom spline as cubic Bezier segments. A point (x,y,1) is a sharp corner."""
    P=[(p[0],p[1]) for p in pts]; C=[len(p)>2 for p in pts]; n=len(P); segs=[]
    for i in (range(n) if closed else range(n-1)):
        i0,i2,i3=(i-1)%n,(i+1)%n,(i+2)%n
        if not closed: i0=max(i-1,0); i3=min(i+2,n-1)
        p0,p1,p2,p3=P[i0],P[i],P[i2],P[i3]
        t1=(0,0) if C[i] else ((p2[0]-p0[0])/6,(p2[1]-p0[1])/6)
        t2=(0,0) if C[i2] else ((p3[0]-p1[0])/6,(p3[1]-p1[1])/6)
        segs.append((p1,(p1[0]+t1[0],p1[1]+t1[1]),(p2[0]-t2[0],p2[1]-t2[1]),p2))
    return segs
def curve(pts, w=W2, closed=False):
    s=_cr(pts,closed); g=lambda v: f"{v:.0f}"     # whole pixels are enough and keep the file small
    out=f"M{g(s[0][0][0])} {g(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{g(b[0])} {g(b[1])} {g(c[0])} {g(c[1])} {g(e[0])} {g(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=True, k=4):
    """The spline as a polyline (for occluders and for clipping the hatching)."""
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p):
    """Hide what lies behind polygon p (whole-pixel coordinates keep the masks small)."""
    d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p[::2])+"Z")
def shape(pts, w=W2, occ=True):
    """Closed outline that also hides what lies behind it. Returns the polyline."""
    curve(pts,w,True); p=dense(pts)
    if occ: globals()['occ'](p)
    return p
def accent(p, w=W1, k=0.25):
    """Thick-thin contour: go over the edges that face away from the light (upper left) with a heavier line."""
    area=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
    sg=1 if area>0 else -1; runs=[]; cur=[]
    for i in range(len(p)):
        a=p[i]; b=p[(i+1)%len(p)]; ex,ey=b[0]-a[0],b[1]-a[1]; L=math.hypot(ex,ey) or 1
        nx,ny=(ey/L*sg, -ex/L*sg)                 # outward normal
        if nx*0.707+ny*0.707>k:
            if not cur: cur=[a]
            cur.append(b)
        elif cur: runs.append(cur); cur=[]
    if cur: runs.append(cur)
    out="".join("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in r) for r in runs if len(r)>2)
    if out: d.path(out,w)
def lerp(table, x):
    """Piecewise-linear lookup in [(x,v),...]."""
    if x<=table[0][0]: return table[0][1]
    for (x0,v0),(x1,v1) in zip(table,table[1:]):
        if x<=x1: return v0+(v1-v0)*(x-x0)/(x1-x0)
    return table[-1][1]
def thatch(clip, tone, box, gap=3.0, ang=45, w=W4, seed=1, deep=True, off=0.5):
    """Tonal hatching: parallel lines `gap` apart; tone(x,y) picks how many of them show there.
    tone >= 0.5: every 4th line, >= 1: every 2nd, >= 2: all of them, >= 3 and 4: lines in between as well.
    Ends are staggered a little."""
    r=random.Random(seed); a=math.radians(ang); ux,uy=math.cos(a),-math.sin(a); nx,ny=-uy,ux
    x0,y0,x1,y1=box; cor=((x0,y0),(x1,y0),(x0,y1),(x1,y1))
    cs=[x*nx+y*ny for x,y in cor]; ts=[x*ux+y*uy for x,y in cor]
    c=min(cs)+gap*off; i=0; out=[]
    while c<max(cs):
        need=0.5 if i%4==0 else 1 if i%2==0 else 2
        need+=r.uniform(-0.3,0.3); t=min(ts); seg=None; last=None
        while t<=max(ts)+1.5:
            x=c*nx+t*ux; y=c*ny+t*uy
            ok=x0<=x<=x1 and y0<=y<=y1 and clip(x,y) and tone(x,y)>=need
            if ok:
                if seg is None: seg=(x,y)
                last=(x,y)
            elif seg is not None:
                if math.dist(seg,last)>2.5: out.append(f"M{seg[0]:.0f} {seg[1]:.0f}L{last[0]:.0f} {last[1]:.0f}")
                seg=None
            t+=1.5
        c+=gap; i+=1
    if out: d.path("".join(out),w)
    if deep and gap>=2.5:
        thatch(clip,lambda x,y: tone(x,y)-1,box,gap,ang,w,seed+99,False,1.0)
def leg(cl, ground, hw):
    """Outline points of one leg of a buck facing right, from its centreline [(x,y,width)] (top to the top of
    the hoof). Goes down the front (+x) edge, along the hoof from toe to heel, and up the back edge.
    A centreline point listed in HOCKS gets a sharp point on the back edge (the point of the hock)."""
    back=[]; front=[]
    for i,(x,y,w) in enumerate(cl):
        j0=max(i-1,0); j1=min(i+1,len(cl)-1)
        tx=cl[j1][0]-cl[j0][0]; ty=cl[j1][1]-cl[j0][1]; L=math.hypot(tx,ty)
        nx,ny=ty/L,-tx/L
        back.append((x+nx*w/2,y+ny*w/2)); front.append((x-nx*w/2,y-ny*w/2)+((1,) if (x,y,w) in HOCKS else ()))
    back[-1]+= (1,); front[-1]+= (1,)
    hx=cl[-1][0]
    hoofp=[(hx+hw*1.05,ground,1),(hx-hw*0.4,ground,1)]
    return back+hoofp+list(reversed(front)), back, front
HOCKS=set()
def hoof_marks(lg, ground):
    """Coronet line and the cleft between the two toes (the grass in front hides the ground shadow)."""
    pts,back,front=lg; b=back[-1]; fr=front[-1]
    d.line(b[0],b[1],fr[0],fr[1],W4)
    mx=(b[0]+fr[0])/2+1
    d.line(mx,b[1]+1,mx+1,ground-1,W4)
LIGHT=(0.45,0.89)   # shade falls on edges whose outward normal points this way (light from the upper left)
def leg_lines(lg, fracs=(0.25,), start=1):
    """Hatching that runs down the leg (hair direction), between the shaded front edge (0) and the back edge (1)."""
    pts,back,front=lg
    for k,a in enumerate(fracs):
        pl=[(b[0]*(1-a)+fr[0]*a,b[1]*(1-a)+fr[1]*a) for b,fr in zip(back,front)][start+k%2:-1]
        if len(pl)>1: curve(pl,W4)
def form_hatch(p, ok, Lmax, step=2.3, thr=0.1, seed=1):
    """Shade that hugs the form: short strokes from the contour inward wherever the contour turns away
    from the light; longer where it turns further. Strokes lean backward a little, like the hair."""
    r=random.Random(seed); n=len(p); ins=inside(p)
    area=sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n)); sg=1 if area>0 else -1
    out=[]; acc=0
    for i in range(n):
        a=p[i-1]; b=p[(i+1)%n]; acc+=math.dist(p[i],b)
        if acc<step: continue
        acc=0; x,y=p[i]
        tx,ty=b[0]-a[0],b[1]-a[1]; L=math.hypot(tx,ty) or 1; tx/=L; ty/=L
        nx,ny=ty*sg,-tx*sg
        fc=nx*LIGHT[0]+ny*LIGHT[1]
        if fc<thr or not ok(x,y): continue
        ln=Lmax*min(1,(fc-thr)/0.5)*r.choice((r.uniform(0.35,0.6),r.uniform(0.75,1.15)))
        if ln<2.5: continue
        hx,hy=(tx,ty) if tx>0 else (-tx,-ty)          # hair runs toward the tail
        ex,ey=x-nx*ln+hx*ln*0.2, y-ny*ln+hy*ln*0.2
        while ln>2.5 and not ins(ex,ey): ln*=0.8; ex,ey=x-nx*ln+hx*ln*0.2, y-ny*ln+hy*ln*0.2
        sx,sy=x-nx*1.2,y-ny*1.2
        out.append(f"M{sx:.0f} {sy:.0f}Q{(sx+ex)/2+hx*ln*0.12:.0f} {(sy+ey)/2+hy*ln*0.12:.0f} {ex:.0f} {ey:.0f}")
    if out: d.path("".join(out),W4)
def curve_hatch(pts, side, Lmax, step=3.0, seed=1, lean=0.25, minl=2.5):
    """Shade beside an inner form line (behind the shoulder, in front of the haunch): strokes on one side
    of the line, longest in its middle."""
    r=random.Random(seed); A=dense(pts,False,10); out=[]; acc=0; tot=sum(math.dist(A[i],A[i+1]) for i in range(len(A)-1)); s=0
    for i in range(1,len(A)-1):
        dd=math.dist(A[i],A[i+1]); s+=dd; acc+=dd
        if acc<step: continue
        acc=0; a=A[i-1]; b=A[i+1]; tx,ty=b[0]-a[0],b[1]-a[1]; L=math.hypot(tx,ty); tx/=L; ty/=L
        nx,ny=ty*side,-tx*side; ln=Lmax*math.sin(math.pi*s/tot)*r.uniform(0.7,1.1)
        if ln<2.5: continue
        x,y=A[i]; ex,ey=x+nx*ln+tx*ln*lean,y+ny*ln+ty*ln*lean
        out.append(f"M{x+nx*1.5:.0f} {y+ny*1.5:.0f}Q{(x+ex)/2+tx*ln*0.1:.0f} {(y+ey)/2+ty*ln*0.1:.0f} {ex:.0f} {ey:.0f}")
    if out: d.path("".join(out),W4)
def dark(pts, gap=1.4, w=W4):
    """A small solid-dark area (eye, tail): outline and close hatching."""
    p=shape(pts,W4 if w==W4 else W3,occ=False); xs=[q[0] for q in p]; ys=[q[1] for q in p]
    thatch(inside(p),lambda x,y:2,(min(xs)-1,min(ys)-1,max(xs)+1,max(ys)+1),gap=gap,w=w,deep=False)

# ================= BACK: a few trees in the mist, the far snow =================

# ================= BACK: the meadow edge and old oaks of the deer park =================
d.layer='back'
def treeline(x0, x1, base, seed):
    """A faint, low line of distant woodland on the horizon: small rounded crowns, a little shade under them."""
    r=random.Random(seed); x=x0; seg=f"M{x0} {base}"
    while x<x1:
        w=r.uniform(14,30); h=base-r.uniform(10,22)
        seg+=f"Q{x+w*0.05:.0f} {h:.0f} {x+w/2:.0f} {h:.0f}T{x+w:.0f} {base-r.uniform(4,9):.0f}"; x+=w
        if r.random()<0.35: d.path(f"M{x-w/2-4:.0f} {base-3:.0f}h8",W4)
    d.path(seg,W4)
def oak(x, base, seed):
    """One big old oak at the left edge, cropped by the frame: a flaring trunk with bark and roots, limbs, and a
    leafy crown of clumps with leaf clusters inside and 45-degree shade on its lower right (as in the sight drawings)."""
    r=random.Random(seed)
    d.new_layer('oaktrunk')   # trunk, limbs and roots; the crown in the next layer covers the limbs' ends
    T=[(x-30,base+2),(x-18,base-10),(x-14,base-50),(x-17,base-100),(x-26,base-128)]
    U=[(x+34,base+2),(x+19,base-10),(x+15,base-48),(x+18,base-96),(x+30,base-124)]
    curve(T,W2); curve(U,W1); occ(dense(T,False)+dense(list(reversed(U)),False))
    curve([(x-17,base-100),(x-40,base-122),(x-62,base-128)],W3); curve([(x+18,base-96),(x+44,base-118),(x+64,base-124)],W3)
    curve([(x-36,base+3),(x-22,base-2),(x-16,base-8)],W3); curve([(x+40,base+4),(x+24,base-2)],W3)        # roots
    for k in range(7):                                       # bark: short wavy vertical ridges
        bx=x-10+k*4+r.uniform(-1.5,1.5); by=base-r.uniform(8,90)
        d.path(f"M{bx:.0f} {by:.0f}q{r.uniform(-2,2):.0f} -8 0 -{r.uniform(10,20):.0f}",W4)
    tr=inside(dense(T,False)+dense(list(reversed(U)),False))
    d.hatch(x,base-128,x+34,base+2,gap=3.5,w=W4,clip=lambda px,py: tr(px,py) and px>x+4)
    d.new_layer('oakcrown')
    # crown: lumpy outline of small arcs, leaf clusters inside, shade on the lower right
    cx,cy,rx,ry=x+20,base-178,130,78; n=34; pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k_=1+r.uniform(-0.08,0.1); pts.append((cx+rx*k_*math.cos(a), cy+ry*k_*math.sin(a)))
    seg=f"M{pts[0][0]:.0f} {pts[0][1]:.0f}"
    for p in pts[1:]+pts[:1]: seg+=f"A{rx*0.13:.0f} {rx*0.13:.0f} 0 0 1 {p[0]:.0f} {p[1]:.0f}"
    d.path(seg,W2); d.occ_poly(pts)
    for _ in range(26):
        a=r.uniform(0,2*math.pi); t=r.uniform(0.2,0.8); px=cx+rx*t*math.cos(a); py=cy+ry*t*math.sin(a)
        d.path(f"M{px-5:.0f} {py:.0f}a5 4 0 0 1 10 0",W4)
    d.hatch(cx-rx,cy-ry,cx+rx,cy+ry,gap=5,w=W4,clip=lambda px,py: ((px-cx)/rx)**2+((py-cy)/ry)**2<0.8 and (px-cx)/rx*0.6+(py-cy)/ry>0.35)
d.layer='back'
treeline(0,800,382,8)
oak(4,384,5)
curve([(0,384),(120,380),(260,383),(420,379),(600,384),(800,380)],W3)       # the meadow edge, at the buck's belly as in the photo
d.new_layer('far0')
def clump(x, y, n, h, r, out):
    """One grass clump: n blades fanning up from a small base, the middle ones tallest."""
    pts=[]
    for i in range(n):
        t=(i+0.5)/n-0.5; bx=x+t*n*1.8+r.uniform(-1,1); bh=h*(1-abs(t)*0.9)*r.uniform(0.7,1.15)
        lean=(t*0.9+r.uniform(-0.25,0.25))*bh; ex,ey=bx+lean,y-bh
        out.append(f"M{bx:.0f} {y:.0f}q{lean*0.15:.0f} {-bh*0.6:.0f} {lean:.0f} {-bh:.0f}"); pts.append((ex,ey))
    return pts
def meadow(y0, y1, count, hmin, hmax, seed, x0=0, x1=800, hide=False):
    """Irregular meadow grass: clumps gathered in loose patches (not an even spread), taller toward the viewer.
    hide=True: each clump also hides what lies behind it (the lower legs and hooves)."""
    r=random.Random(seed); out=[]
    patches=[(r.uniform(x0,x1),r.uniform(y0,y1)) for _ in range(count//6+1)]
    for _ in range(count):
        if r.random()<0.75: px,py=r.choice(patches); x=px+r.gauss(0,26); y=py+r.gauss(0,6)
        else: x=r.uniform(x0,x1); y=r.uniform(y0,y1)
        if not (x0-10<x<x1+10 and y0<=y<=y1+8): continue
        k=(y-y0)/max(1,y1-y0); h=hmin+(hmax-hmin)*k*r.uniform(0.6,1.1)
        tips=clump(x,y,r.randint(3,6) if not hide else r.randint(5,8),h,r,out)
        if hide: d.occlude("M"+"L".join(f"{px:.0f} {py:.0f}" for px,py in [(x-6,y+2)]+tips+[(x+6,y+2)])+"Z")
    d.path("".join(out),W4)
meadow(386,450,34,3,8,40); meadow(440,546,62,6,16,41)    # behind the buck
# ================= the buck, drawn at 83 % about a point on the ground below him =================
import re
SC,PX,PY,DY=0.83,400,548,-14   # scale, pivot, then a small lift
_CMD={'M':2,'L':2,'T':2,'H':1,'V':1,'C':6,'S':4,'Q':4,'A':7}
def xf(path):
    """Scale an SVG path about (PX,PY): absolute coordinates move, relative ones and radii only scale."""
    out=[]; toks=re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?",path); i=0; cmd=None
    while i<len(toks):
        if toks[i].isalpha(): cmd=toks[i]; out.append(cmd); i+=1; continue
        U=cmd.upper(); n=_CMD[U]; v=[float(t) for t in toks[i:i+n]]; i+=n; ab=cmd.isupper()
        if U=='A': v=[v[0]*SC,v[1]*SC,v[2],v[3],v[4]]+([PX+(v[5]-PX)*SC,PY+DY+(v[6]-PY)*SC] if ab else [v[5]*SC,v[6]*SC])
        elif U=='H': v=[PX+(v[0]-PX)*SC if ab else v[0]*SC]
        elif U=='V': v=[PY+DY+(v[0]-PY)*SC if ab else v[0]*SC]
        else: v=[(PX+(c-PX)*SC if j%2==0 else PY+DY+(c-PY)*SC) if ab else c*SC for j,c in enumerate(v)]
        out.append(" ".join(f"{c:.0f}" for c in v))   # whole pixels keep the file small
    return "".join(o if o.isalpha() else (" "+o if out and not out[k-1].isalpha() else o) for k,o in enumerate(out))
_path,_occl=d.path,d.occlude
d.path=lambda p,w=W2: _path(xf(p),w)
d.occlude=lambda p: _occl(xf(p))
# ---- far legs and far antler
HOCKS.add((162,437,17))
FH=leg([(216,366,30),(214,385,30),(196,410,24),(176,426,19),(162,437,17),(161,460,13),(160,482,12),(160,505,13),(160,522,10)],534,10)
FF=leg([(480,425,20),(482,450,17),(486,472,14),(491,496,13),(495,518,11),(498,532,12),(500,540,9)],548,10)
for lg in (FH,FF):   # far legs: outline, a light 45-degree tone and lines running down the leg
    p=shape(lg[0],W2); xs=[q[0] for q in p]; ys=[q[1] for q in p]
    thatch(inside(p),lambda x,y:1,(min(xs),min(ys),max(xs),max(ys)),gap=3.6,deep=False,seed=8)
    leg_lines(lg,(0.3,),0); hoof_marks(lg,lg[0][len(lg[1])][1])
# far antler (the buck's left): an upright beam, a small palm with points on its rear edge, brow and trez tines
AR=[(606,220),(612,205),(616,190),(617,170),(613,152),(604,138,1),(610,132),(607,118),(596,101,1),(607,98),(609,85),(597,70,1),
    (611,70),(614,59),(616,50,1),(622,60),(624,82),(626,110),(628,140),(630,160),(632,172),(646,163),(663,153,1),(651,172),
    (636,184),(634,200),(646,204),(653,198),(661,185,1),(658,203),(648,213),(624,222)]
pAR=shape(AR,W2); accent(pAR,W1,0.5)
ARC=[(50,616),(110,618),(160,624),(200,622),(222,615)]   # centre of the far beam (y, x): its right half is in shade
thatch(inside(pAR),lambda x,y: 1.5 if x>lerp(ARC,y)+1 else 0,(594,48,666,224),gap=3,deep=False,seed=9)
curve([(621,200),(624,160),(620,110),(617,72)],W4)
# far ear, behind the antler bases
EF=[(588,222),(580,205),(572,195,1),(586,203),(597,216)]; shape(EF,W3)

# ================= the buck =================
d.new_layer('buck')
HOCKS.add((215,457,15))
NH=leg([(262,390,40),(258,420,32),(246,441,24),(230,458,20),(232,480,15),(236,500,14),(240,520,14),(242,532,10)],542,11)
NF=leg([(462,408,36),(461,440,29),(460,465,26),(460,490,20),(459,510,15),(458,530,15),(458,538,11)],548,11)
BODY=[(198,272),(222,256),(262,245),(312,251),(360,261),(404,271),(455,281),(490,291),(510,289),(527,276),(542,256),(555,240),
      (566,227),(578,219),(590,220),(603,228),(616,240),(630,258),(642,275),(652,286),(659,291),(663,296),(661,302),(654,305),
      (644,307),(628,306),(610,310),(600,318),(595,329),(587,343),(575,358),(560,370),(544,379),(526,388),(510,396),(497,404)]+\
     NF[0]+[(430,408),(400,409),(370,406),(340,401),(318,395),(300,387),(288,384)]+NH[0]+[(224,386),(217,371),(207,356),
      (198,336),(192,312),(190,290)]
pB=shape(BODY,W2); accent(pB,W1)
form_hatch(pB,lambda x,y: ((y<408 and not (x<300 and y>380)) or x>560) and not (x>600 and y<316),12,seed=3)
# a light 45-degree tone in the shaded zones: under the neck, the lower third of the barrel, the haunch shadow
NECK=[(496,332),(530,312),(560,289),(590,272),(606,290)]     # the middle of the neck; below it is in shade
BOT=[(290,384),(320,395),(360,404),(400,409),(440,408),(480,406),(500,402)]
def tone(x,y):
    if x>600 and y<318: return 0                              # the head stays clean
    if x>496: return 0 if y<lerp(NECK,x)+4*math.sin(x*0.2) else 1+(1 if y>lerp(NECK,x)+26 else 0)
    if 300<x<=496 and y>lerp(BOT,x)-34+5*math.sin(x*0.09): return 1+(1 if y>lerp(BOT,x)-14 and x<470 else 0)
    if 238<x<=300 and y>352: return 1                         # shade under the haunch
    return 0
inB0=inside(pB)
thatch(lambda x,y: inB0(x,y) and y<412,tone,(230,260,620,414),gap=3.6,deep=False,seed=11)
for _ in range(26):   # a few hair strokes on the neck and chest, running down and back
    x=rnd.uniform(505,598); y=rnd.uniform(lerp(NECK,x)-26,lerp(NECK,x)+40)
    if inB0(x,y) and inB0(x-3,y+8) and not (x>600 and y<318):
        d.path(f"M{x:.0f} {y:.0f}q{rnd.uniform(-1,0):.0f} 3 {rnd.uniform(-3,-1.5):.0f} {rnd.uniform(5,8):.0f}",W4)
for lg in (NH,NF): leg_lines(lg,(0.18,0.36)); hoof_marks(lg,lg[0][len(lg[1])][1])
# coat: the dark line along the back, the white flank line, rows of spots, the pale belly
BACK=[(204,272),(224,262),(262,252),(312,258),(360,268),(404,278),(452,288),(486,296)]
x=214
while x<482:   # the dark stripe along the spine: close short hair strokes, set in from the outline
    y=lerp([(p[0],p[1]) for p in BACK],x)+4
    d.path(f"M{x:.0f} {y:.0f}l{rnd.uniform(2.5,3.5):.0f} {rnd.uniform(2,3.5):.0f}",W3 if 240<x<460 else W4); x+=rnd.uniform(3,4.5)
x=300   # the white line low on the flank: spots that run together into short dashes
while x<472:
    ln=rnd.uniform(5,11); y=lerp([(300,352),(340,360),(390,366),(440,368),(478,366)],x)
    d.path(f"M{x:.0f} {y:.0f}h{ln:.0f}",W4); x+=ln+rnd.uniform(3,7)
def spot(x,y,r):
    """A small white spot, a little irregular."""
    rx=r*rnd.uniform(0.9,1.4); ry=r*rnd.uniform(0.6,0.85)
    d.path(f"M{x-rx:.1f} {y:.1f}a{rx:.1f} {ry:.1f} 0 1 0 {2*rx:.1f} 0a{rx:.1f} {ry:.1f} 0 1 0 {-2*rx:.1f} 0",W4)
inB=inside(pB)
for row,(y0,y1,x0,x1,gap,rad) in enumerate(((262,286,222,470,13,2.3),(280,304,232,450,16,2.4),(300,330,236,300,15,3.0),
                                            (318,338,310,440,19,2.4))):
    x=x0+rnd.uniform(0,gap/2)
    while x<x1:
        t=(x-x0)/(x1-x0); y=y0+(y1-y0)*t+rnd.uniform(-3,3)
        if row<2: y=lerp([(222,256),(262,245),(312,251),(360,261),(404,271),(455,281),(490,291)],x)+(16 if row==0 else 32)+rnd.uniform(-2,2)
        if inB(x,y) and inB(x,y+8): spot(x,y,rad*rnd.uniform(0.8,1.2))
        x+=gap*rnd.uniform(0.75,1.25)
curve([(318,391),(360,397),(410,400),(446,398)],W4)                  # edge of the pale belly
# the white rump patch with its black edge, and the tail: black above, white below
curve([(202,276),(205,300),(210,324),(218,346),(227,361)],W2)
TAIL=[(197,273),(186,276),(170,288),(156,306),(146,326),(142,346,1),(152,342),(164,322),(178,304),(192,292),(200,290)]
pT=shape(TAIL,W2)
dark([(195,275),(184,279),(168,291),(155,309),(146,328),(143,344,1),(150,332),(162,312),(176,295),(190,284)],1.3,W3)
# body form: shoulder and haunch
curve([(492,298),(486,330),(482,362),(470,392)],W3)
curve_hatch([(490,312),(486,336),(482,362),(474,386)],-1,6,step=4,seed=4)   # just behind the shoulder
curve([(306,318),(293,350),(291,386)],W3)                     # front of the haunch (stifle fold)
# neck: the thick rut neck, a little shade under it; the head
curve([(520,300),(540,330),(550,360)],W4)
curve_hatch([(598,320),(588,343),(576,358),(560,370),(544,379)],-1,10,seed=5)
dark([(594,254),(600,249),(609,250),(614,254),(604,257)],1.1,W3)   # eye
d.path("M594 254q-6 2 -9 8",W4)                                      # tear gland
dark([(653,293),(658,291),(661,296),(656,299)],1.0,W3)             # nostril and nose
d.path("M655 305q-6 3 -14 2",W3); d.path("M452 503q8 3 15 0",W4); curve([(606,262),(618,286),(624,305)],W4)   # mouth, cheek and jaw
d.new_layer('antler')
# near antler (the buck's right): the beam sweeps back and up into a small palm with points on its rear edge
AL=[(600,218),(584,206),(563,192),(549,183),(551,166,1),(541,175),(531,158),(524,136),(516,110),(515,86),(516,66),(525,50,1),
    (511,69),(490,58,1),(488,72),(483,85,1),(490,90),(484,99,1),(492,106),(489,122,1),(500,124),(507,142),(517,160),(533,180),
    (553,197),(575,212),(590,224)]
pAL=shape(AL,W2); accent(pAL,W1,0.5)
ALC=[(56,506),(80,502),(110,507),(140,517),(170,534),(192,558),(212,588)]   # centre of the near beam (y, x)
thatch(inside(pAL),lambda x,y: 1.5 if x>lerp(ALC,y)+1 else 0,(480,46,602,226),gap=3,deep=False,seed=10)
curve([(503,100),(510,136),(526,166),(556,192),(582,210)],W4)
# near ear, large, held back and out, in front of the antler beam
d.new_layer('ear')
EN=[(582,236),(563,223),(547,208),(536,191,1),(557,196),(577,209),(594,224)]
shape(EN,W2); curve([(578,227),(560,211),(546,199)],W4)

d.path,d.occlude=_path,_occl   # back to plain coordinates
# ================= FOREGROUND: the meadow in front, taller grass that hides the hooves =================
d.new_layer('grass')
for hx,hy in ((201,523),(269,529),(448,534),(483,533)):   # a clump at each hoof
    r_=random.Random(hx); gr=[]
    for dx,n,h in ((-5,11,17),(7,12,21)):                    # two overlapping clumps; they hide the hoof behind them
        tips=clump(hx+dx,hy+6,n,h,r_,gr)
        d.occlude("M"+"L".join(f"{px:.0f} {py+3:.0f}" for px,py in [(hx+dx-8,hy+4)]+tips+[(hx+dx+8,hy+4)])+"Z")
    d.path("".join(gr),W4)
meadow(548,600,90,14,40,42,hide=True)

save(d,"copenhagen-deer",QUIZ)
