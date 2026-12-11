# Reference photo: File:Sulphur-crested cockatoo (Cacatua galerita galerita) Sydney.jpg by Charles J. Sharp (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Sulphur-crested_cockatoo_(Cacatua_galerita_galerita)_Sydney.jpg
from lib import *
# Quiz picture for sydney-q02 (Story 5.2, variant B): a wild sulphur-crested cockatoo in a tree. The bird is traced
# from the photo (photo x,y -> 0.55x-4, 0.55y+32), about 56 % of the frame height, in profile facing left: the
# curled sulphur crest, the hooked dark bill, the bare ring round the eye, the folded wing with a few rows of
# coverts and long primaries, and both feet gripping. It is a WHITE bird, so the lit back, head and breast stay
# white; 45-degree shade only along the underside, under the wing and on the far leg. The bill is crosshatched
# dark and the crest has fine strokes along its length for its yellow tone. The tree is the photo's needle-leaved
# shrub, simplified: a trunk at the right, a bough under the feet, a twig for the left foot, and loose masses of
# leaves drawn as small fans of narrow needle strokes (no crown outline), crowding and getting a little ragged
# 45-degree shade on their lower right. A white halo keeps the leaves off the bird's outline. Light from the upper left.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(7)
K,OX,OY=0.55,-4,32
def T(pts):
    """Photo coordinates -> canvas coordinates (a third value marks a sharp corner and is kept)."""
    return [(K*p[0]+OX,K*p[1]+OY)+tuple(p[2:]) for p in pts]

# ---------- helpers (as in quiz-paris-rooster.py) ----------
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
    s=_cr(pts,closed); g=lambda v: f"{v:.0f}"
    out=f"M{g(s[0][0][0])} {g(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{g(b[0])} {g(b[1])} {g(c[0])} {g(c[1])} {g(e[0])} {g(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=True, k=4):
    """The spline as a polyline (for occluders and for clipping)."""
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p): d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p[::2])+"Z")
def shape(pts, w=W2, hide=True):
    """Closed outline that also hides what lies behind it. Returns the polyline."""
    curve(pts,w,True); p=dense(pts)
    if hide: occ(p)
    return p
def accent(p, w=W1, k=0.25, closed=True):
    """Thick-thin contour: go over the edges that face away from the light (upper left) with a heavier line."""
    n=len(p); area=sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n))
    sg=1 if area>0 else -1; runs=[]; cur=[]
    for i in range(n if closed else n-1):
        a=p[i]; b=p[(i+1)%n]; ex,ey=b[0]-a[0],b[1]-a[1]; L=math.hypot(ex,ey) or 1
        nx,ny=(ey/L*sg,-ex/L*sg)
        if nx*0.707+ny*0.707>k:
            if not cur: cur=[a]
            cur.append(b)
        elif cur: runs.append(cur); cur=[]
    if cur: runs.append(cur)
    out="".join("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in r) for r in runs if len(r)>2)
    if out: d.path(out,w)
def thatch(clip, box, gap=3.0, w=W4, ang=45):
    """45-degree hatching inside clip(x,y); ends follow the clip, short bits are dropped."""
    a=math.radians(ang); ux,uy=math.cos(a),-math.sin(a); nx,ny=-uy,ux
    x0,y0,x1,y1=box; cs=[x*nx+y*ny for x,y in ((x0,y0),(x1,y0),(x0,y1),(x1,y1))]
    ts=[x*ux+y*uy for x,y in ((x0,y0),(x1,y0),(x0,y1),(x1,y1))]; c=min(cs)+gap/2; out=[]
    while c<max(cs):
        t=min(ts); seg=None; last=None
        while t<=max(ts)+1:
            x=c*nx+t*ux; y=c*ny+t*uy
            if x0<=x<=x1 and y0<=y<=y1 and clip(x,y):
                if seg is None: seg=(x,y)
                last=(x,y)
            elif seg is not None:
                if math.dist(seg,last)>2.5: out.append(f"M{seg[0]:.0f} {seg[1]:.0f}L{last[0]:.0f} {last[1]:.0f}")
                seg=None
            t+=1.2
        c+=gap
    if out: d.path(out and "".join(out),w)
def bbox(p, m=2): return (min(q[0] for q in p)-m,min(q[1] for q in p)-m,max(q[0] for q in p)+m,max(q[1] for q in p)+m)
def R(v): return f"{v:.0f}"

# ---------- the needle-leaved tree ----------
def needle(x, y, b, L, r, bendmax=12):
    """One narrow leaf from (x,y) at angle b (radians, 0 = right, up positive), slightly curved."""
    cb=b+math.radians(r.uniform(-bendmax,bendmax))
    ex,ey=x+math.cos(b)*L,y-math.sin(b)*L; cx,cy=x+math.cos(cb)*L*0.55,y-math.sin(cb)*L*0.55
    return f"M{R(x)} {R(y)}Q{R(cx)} {R(cy)} {R(ex)} {R(ey)}"
def spray(x, y, ang, ln, seed, w=W4, hide=False, nl=1.0, fan=48, n=None):
    """One spray of narrow needle leaves as in the photo: a short curved twig from (x,y) in direction ang
    (degrees, 0 = right, 90 = up), a few leaves along it and a loose fan of long leaves from its tip.
    With hide the leaves also cut a thin white gap in what lies behind them."""
    r=random.Random(seed); a=math.radians(ang); bend=math.radians(r.uniform(-14,14))
    tx,ty=x+math.cos(a)*ln,y-math.sin(a)*ln
    cx,cy=x+math.cos(a+bend)*ln*0.5,y-math.sin(a+bend)*ln*0.5
    stem=f"M{R(x)} {R(y)}Q{R(cx)} {R(cy)} {R(tx)} {R(ty)}"; out=[]
    for t in (0.35,0.6,0.8):
        if r.random()<0.7:
            px,py=x+(tx-x)*t,y+(ty-y)*t; sg=r.choice((1,-1))
            out.append(needle(px,py,a+sg*math.radians(r.uniform(25,45)),r.uniform(16,26)*nl,r))
    for k in range(n or r.randint(6,9)):
        b=a+math.radians(r.uniform(-fan,fan)); out.append(needle(tx,ty,b,r.uniform(20,38)*nl,r))
    d.path(stem,w); d.path("".join(out),w)
    if hide: d.occlude(stem+"".join(out))
def ragged(clip, box, gap, rag, seed, w=W4):
    """45-degree shade inside clip whose line ends are cut off at random lengths: the shade deep in the bush
    has no hard edge of its own, it frays out between the leaves."""
    r=random.Random(seed); x0,y0,x1,y1=box; out=[]; c=x0+y0
    while c<x1+y1:
        seg=None; t=0
        pts=[(c-yy,yy) for yy in range(int(y0),int(y1)+1,2)]
        run=[]
        for x,y in pts+[(None,None)]:
            if x is not None and x0<=x<=x1 and clip(x,y): run.append((x,y)); continue
            if len(run)>2:
                n=len(run); i0=int(r.uniform(0,rag)*n); i1=n-1-int(r.uniform(0,rag)*n)
                if i1-i0>2: out.append(f"M{R(run[i0][0])} {R(run[i0][1])}L{R(run[i1][0])} {R(run[i1][1])}")
            run=[]
        c+=gap
    if out: d.path("".join(out),w)
def blob(cx, cy, rx, ry, seed):
    """An irregular soft region (for the shade inside the bush)."""
    r=random.Random(seed); n=14; pts=[]
    for i in range(n):
        t=2*math.pi*i/n; k=1+r.uniform(-0.25,0.2); pts.append((cx+rx*k*math.cos(t),cy+ry*k*math.sin(t)))
    return pts

# ================= the bird's outline, in photo coordinates =================
BODY=[(298,362),(290,340),(293,318),(305,300),(325,287),(352,278),(385,272),(415,268),(445,268),(468,282),
      (485,300),(502,318),(528,332),(580,337),(660,344),(730,355),(780,368),(830,388),(870,410),(936,452),
      (1000,485),(1050,508),(1100,526),(1176,540,1),(1134,562),(1098,569),(1056,561),(1002,557),(936,555),
      (900,558),(840,577),(780,594),(740,601),(680,604),(620,601),(585,598),(555,594),(522,570),(492,542),
      (456,505),(425,474),(398,450),(372,428),(340,402),(312,380)]
WING=[(512,372),(506,410),(516,452),(545,488),(600,515),(680,532),(780,542),(880,546),(980,550),(1080,550),(1150,546)]
BILL=[(318,368),(303,375),(297,392),(299,412),(308,428),(321,440),(337,450,1),(338,440),(341,430),(348,421),
      (358,414),(369,410,1),(367,396),(359,382),(345,372)]
LOWER=[(344,436),(352,424),(364,416),(378,414),(388,420),(386,433),(376,443),(360,448),(346,447)]
CREST=[(410,278),(440,266),(468,250),(489,229),(500,206),(501,185),(494,170),(476,159,1),(481,180),(484,202),
       (478,223),(464,241),(446,255),(424,268)]
CREST2=[(440,272),(468,262),(492,246),(508,226,1),(494,252),(470,272)]
EYE=(370,347)
LEGR=[(704,600),(708,640),(716,676),(724,706),(732,722),(748,724),(762,712),(763,676),(758,636),(756,600)]
LEGL=[(556,596),(560,620),(572,636),(592,638),(608,622),(614,599)]
BODY,WING,BILL,LOWER,CREST,CREST2,LEGR,LEGL=(T(x) for x in (BODY,WING,BILL,LOWER,CREST,CREST2,LEGR,LEGL))
EX,EY=T([EYE])[0]
bodyp=dense(BODY); inB=inside(bodyp)

def offset(p, k):
    """The closed polyline p pushed outward by k (for a white halo round the bird)."""
    n=len(p); area=sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n)); sg=1 if area>0 else -1; out=[]
    for i in range(n):
        a=p[i-1]; b=p[(i+1)%n]; ex,ey=b[0]-a[0],b[1]-a[1]; L=math.hypot(ex,ey) or 1
        out.append((p[i][0]+ey/L*sg*k, p[i][1]-ex/L*sg*k))
    return out
def foliage(cx, cy, rx, ry, ox, oy, seed, dens=1.0, w=W4, step=20):
    """A mass of needle leaves: small fans of 4-6 narrow leaves on a jittered grid, each fan pointing away from
    the twig base (ox,oy), as the leaves grow in the photo. No outline: the fans thin out toward a ragged
    edge, and they crowd together (plus a little ragged 45-degree shade) on the lower right, away from the light."""
    r=random.Random(seed); out=[]; edge=[r.uniform(0.75,1.1) for _ in range(12)]
    def lim(x,y):
        t=(math.atan2((y-cy)/ry,(x-cx)/rx)/(2*math.pi)*12)%12; i=int(t); f_=t-i
        return edge[i]*(1-f_)+edge[(i+1)%12]*f_
    y=cy-ry*1.15; row=0
    while y<cy+ry*1.15:
        x=cx-rx*1.15+(step/2 if row%2 else 0)
        while x<cx+rx*1.15:
            px=x+r.uniform(-step*0.4,step*0.4); py=y+r.uniform(-step*0.4,step*0.4)
            q=math.hypot((px-cx)/rx,(py-cy)/ry)/lim(px,py)
            sh=max(0,min(1,0.5+0.5*((px-cx)/rx+(py-cy)/ry)))
            if q<1 and r.random()<dens*(0.45+0.55*sh)*(1-0.5*q*q):
                a0=math.atan2(-(py-oy),px-ox)+math.radians(r.uniform(-25,25)); sp=math.radians(r.uniform(30,50))
                f=f"M{px:.0f} {py:.0f}"; k=r.randint(4,6)
                for j in range(k):
                    a=a0+sp*(j/(k-1)-0.5)*2+math.radians(r.uniform(-6,6)); L=r.uniform(9,16)*(1+0.4*q)
                    ca=a+math.radians(r.uniform(-12,12)); ex,ey=math.cos(a)*L,-math.sin(a)*L
                    f+=f"q{math.cos(ca)*L*0.55:.0f} {-math.sin(ca)*L*0.55:.0f} {ex:.0f} {ey:.0f}m{-ex:.0f} {-ey:.0f}"
                out.append(f)
            x+=step
        y+=step*0.8; row+=1
    d.path("".join(out),w)
    bp=blob(cx+rx*0.25,cy+ry*0.3,rx*0.5,ry*0.45,seed); ragged(inside(bp),bbox(bp),4.5,0.35,seed)
    return lim
def edges(cx, cy, rx, ry, ox, oy, n, seed, w=W3, arc=(0,360)):
    """Longer sprays of needles poking out of a mass's edge (the shrub's character)."""
    r=random.Random(seed)
    for i in range(n):
        t=math.radians(r.uniform(*arc)); x=cx+rx*0.8*math.cos(t); y=cy+ry*0.8*math.sin(t)
        spray(x,y,math.degrees(math.atan2(-(y-oy),x-ox))+r.uniform(-20,20),r.uniform(10,18),seed*50+i,w,nl=1.1)

# the foliage masses: (centre, radii, twig base)
MASSES=[(640,125,165,115,712,200),(55,55,120,75,-20,110),(790,330,55,95,750,330),(50,350,75,80,-30,380),
        (150,560,150,45,170,480),(470,575,170,42,470,470),(690,560,90,50,740,470),(610,385,120,52,745,440)]
d.layer='back'
for i,(cx,cy,rx,ry,ox,oy) in enumerate(MASSES): foliage(cx,cy,rx,ry,ox,oy,i+1,(0.95,0.95,0.95,0.95,0.75,0.75,0.75,0.8)[i])
d.new_layer('wood')
# the trunk at the right, its upper limbs, a branch from the left, and the bough the bird stands on
TRL=[(722,605),(730,540),(736,470),(734,390),(726,300),(714,220),(704,140),(696,60),(690,-5)]
TRR=[(782,605),(770,540),(760,470),(752,390),(742,300),(728,220),(716,140),(706,60),(700,-5)]
tp=dense(TRL,False)+dense(TRR[::-1],False); occ(tp); curve(TRL,W2); curve(TRR,W2); accent(tp,W1,0.35)
thatch(lambda x,y: inside(tp)(x,y) and not inside(tp)(x+8,y),bbox(tp),gap=3)
d.path("M744 596q-4-30 0-60M756 520q3-26-2-50M745 420q-1-30-8-56M736 330q-2-22-8-40M724 250q-3-24-8-40M748 560q6-8 6-18",W4)   # bark
def limb(top, bot, w=W3):
    pp=dense(top,False)+dense(bot[::-1],False); occ(pp); curve(top,w); curve(bot,w)
    thatch(lambda x,y: inside(pp)(x,y) and not inside(pp)(x+2,y+4),bbox(pp),gap=2.4)
limb([(716,226),(676,196),(630,172),(590,162),(560,163)],[(722,250),(682,214),(634,186),(592,172),(560,167)])
limb([(708,170),(730,140),(760,118),(778,110)],[(712,190),(738,152),(764,124),(778,114)])
limb([(-5,112),(40,114),(80,96),(112,82)],[(-5,124),(44,124),(84,104),(112,86)])
BOUGH_T=[(736,440),(700,437),(650,437),(580,438),(500,440),(430,441),(370,445),(300,455),(220,470),(130,490),(50,510),(-5,522)]
BOUGH_B=[(736,478),(712,465),(660,459),(580,458),(500,457),(430,457),(370,460),(300,468),(220,481),(130,499),(50,518),(-5,529)]
bp=dense(BOUGH_T,False)+dense(BOUGH_B[::-1],False); occ(bp); inBo=inside(bp)
curve(BOUGH_T,W2); curve(BOUGH_B,W2); accent(bp,W1,0.3)
thatch(lambda x,y: inBo(x,y) and not inBo(x+3,y+7),bbox(bp),gap=2.6)
d.path("M700 446q-22 1-44 0M620 446q-18-2-34 0M520 447q-22-1-38 1M330 458q-20 4-36 8M180 482q-20 5-38 10M90 500l-30 9",W4)   # bark
d.path("M612 444a5 3 0 1 0 10 0a5 3 0 1 0-10 0M262 466a5 3-10 1 0 10-2",W4)   # knots
TWIG=[(352,444),(330,422),(300,392),(280,372),(250,346),(212,322)]
tw=dense(TWIG,False); tl=[(x-3.6,y+3.6) for x,y in tw]; tr=[(x+3.6,y-3.6) for x,y in tw]
d.path("M"+"L".join(f"{R(x)} {R(y)}" for x,y in tl[::2]),W3); d.path("M"+"L".join(f"{R(x)} {R(y)}" for x,y in tr[::2]),W3)
occ(tl+tr[::-1])
d.new_layer('leaves')   # long sprays at the masses' edges and the twig ends, in front of the wood
for i,(cx,cy,rx,ry,ox,oy) in enumerate(MASSES[:4]): edges(cx,cy,rx,ry,ox,oy,2,i+11,W4)
spray(212,322,165,22,301,W3,nl=1.1); spray(240,340,210,16,302,W3)

# ================= the cockatoo =================
d.new_layer('legs')
for L_ in (LEGR,LEGL):
    p=shape(L_,W2)
    thatch(lambda x,y,p=p: inside(p)(x,y) and not inside(p)(x+6,y),bbox(p),gap=3.2)
d.new_layer('bird')
halo=offset(bodyp,6); occ(halo); curve(BODY,W2,True); accent(bodyp,W1,0.2)
# wing: leading edge, coverts in a few broken rows of rounded tips, long primaries out to the tail tip
curve(WING,W2)
def scallops(pts, h, w=W4, skip=()):
    """A line of overlapping feather tips: broad rounded arcs between the given photo points, joined at
    small cusps (a few long contour strokes rather than texture)."""
    c=T(pts); out=[]
    for i,((x0,y0),(x1,y1)) in enumerate(zip(c,c[1:])):
        if i in skip: continue
        out.append(f"M{x0:.1f} {y0:.1f}C{x0+(x1-x0)*0.15:.1f} {y0+h:.1f} {x1-(x1-x0)*0.3:.1f} {y1+h:.1f} {x1:.1f} {y1:.1f}")
    d.path("".join(out),w)
curve(T([(520,372),(560,366),(610,366),(660,372)]),W4)                            # lesser coverts, upper edge
scallops([(526,410),(566,404),(606,402),(646,404),(690,410)],5,W4,skip=(3,))       # median coverts
scallops([(540,462),(585,454),(630,450),(675,448),(720,448),(762,452)],6,W3)      # greater coverts
curve(T([(760,452),(830,474),(900,502),(990,528),(1080,544),(1150,546)]),W3)   # edge of the tertials and primaries
for a,b in (((800,490),(1110,541)),((720,508),(1050,550)),((870,480),(1130,538))):
    curve(T([a,((a[0]+b[0])/2,(a[1]+b[1])/2-5),b]),W4)
curve(T([(940,556),(1040,563),(1110,564)]),W4)   # a tail feather below the wing
# shade: along the lower body edge, on the flank under the wing, under the chin; denser close to the edge
def band(t):
    return lambda x,y: inB(x,y) and not inB(x+t*0.6,y+t*0.8)
under=dense(T([(516,452),(545,488),(600,515),(680,532),(780,542),(880,546),(980,550),(1080,550)]),False)
def belowwing(x,y,t):
    for qx,qy in under:
        if abs(x-qx)<2.5: return qy<y<qy+t
    return False
box=bbox(bodyp)
thatch(lambda x,y: band(16)(x,y) or (inB(x,y) and belowwing(x,y,9)),box,gap=4.2)
thatch(lambda x,y: band(6)(x,y) and x>EX+60,box,gap=4.2,ang=-45)
CX,CY=T([(400,448)])[0]
thatch(lambda x,y: inB(x,y) and math.hypot((x-CX)/16,(y-CY)/9)<1 and not inB(x-6,y-8),box,gap=3.6)
# a few long contour strokes: the cheek, the breast, the belly feathers
curve(T([(404,362),(414,384),(420,404),(432,424)]),W4)
curve(T([(470,470),(515,500),(552,540)]),W4)
curve(T([(600,560),(655,578),(715,586)]),W4)
curve(T([(510,330),(520,350),(518,372)]),W4)
# eye: the bare ring, the dark iris, a catch-light
d.circle(EX,EY,7.6,W3); d.circle(EX,EY,1.4,W1)
d.new_layer('crest')
shape(CREST2,W3); shape(CREST,W2)
for a,b,c in (((420,270),(472,236),(492,194)),((434,264),(482,230),(494,186)),((410,276),(460,246),(486,205))):
    curve(T([a,b,c]),W4)
d.new_layer('lower')
lp=dense(LOWER); occ(lp); curve(LOWER[2:]+LOWER[:1],W2)
thatch(inside(lp),bbox(lp),gap=1.8)
d.new_layer('bill')
bl=shape(BILL,W2); accent(bl,W1,0.1); inBl=inside(bl)
thatch(lambda x,y: inBl(x,y) and inBl(x-4,y-4) and inBl(x-2,y-6),bbox(bl),gap=2.2)
thatch(lambda x,y: inBl(x,y) and not inBl(x+5,y+5),bbox(bl),gap=2.3,ang=-45)
# feet: short dark scaly legs and thick dark toes wrapping the bough and the twig
d.new_layer('feet')
def toe(pts, wd=4.6, taper=0.55, claw=True, rings=0):
    """A toe (or, with claw False, the bare leg): a tapered tube along pts (photo coordinates go in canvas
    already), outlined, shaded dark grey with 45-degree lines, a few scale rings, a small hooked claw."""
    c=dense(pts,False); n=len(c); L=[]; Rr=[]
    for i,(x,y) in enumerate(c):
        a=c[max(i-1,0)]; b=c[min(i+1,n-1)]; ex,ey=b[0]-a[0],b[1]-a[1]; l=math.hypot(ex,ey) or 1
        k=wd/2*(1-taper*i/(n-1)); L.append((x-ey/l*k,y+ex/l*k)); Rr.append((x+ey/l*k,y-ex/l*k))
    poly=L+Rr[::-1]; occ(poly)
    d.path("M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in poly)+"Z",W3)
    thatch(inside(poly),bbox(poly),gap=1.9)
    for j in range(1,rings+1):
        i=int(j*(n-1)/(rings+1)); d.line(*L[i],*Rr[i],W4)
    if claw:
        (x1,y1),(x2,y2)=c[-2],c[-1]; dx,dy=x2-x1,y2-y1; l=math.hypot(dx,dy) or 1; ux,uy=dx/l,dy/l
        d.path(f"M{x2:.1f} {y2:.1f}q{ux*3:.1f} {uy*3:.1f} {ux*2.5-uy*3.5:.1f} {uy*2.5+ux*3.5:.1f}",W2)
# right foot on the bough (its top at y 443 here): the front toe wraps over the near face, the back toe behind it
toe([(402,425),(402,431),(402,436)],7,0.1,False,1)
toe([(403,437),(404,446),(403,454)],4.8,0.4,False)                       # the inner front toe, half hidden
toe([(399,433),(392,439),(389,448),(390,457)],6.4,0.45,True,2)
toe([(405,433),(411,439),(413,448),(411,456)],6.0,0.45,True,2)
# left foot round the twig
toe([(310,383),(303,380),(297,378)],6.4,0.1,False,1)
toe([(297,375),(287,371),(279,376),(279,385)],6.0,0.5,True,2)
toe([(299,379),(305,386),(303,395)],5.6,0.5,True,1)
d.new_layer('fore')   # a few sprays in front, low down
spray(20,600,70,30,61,W3); spray(330,610,95,30,62,W3); spray(560,610,60,26,63,W3); spray(790,600,110,30,64,W3)
save(d,"sydney-cockatoo",QUIZ)
