# Reference photo: File:Sacred area in Largo di Torre Argentina 06.jpg by John Samuel (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Sacred_area_in_Largo_di_Torre_Argentina_06.jpg
# Reference photo: File:Largo di Torre Argentina cat 11.jpg by Wknight94 (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Largo_di_Torre_Argentina_cat_11.jpg
# Quiz picture for rome-q07 (Story 5.2, D1/D3): the cats of Largo di Torre Argentina. Zoomed out, the ruins are the
# motif: the row of six weathered tufa columns of the temple, traced from photo 1 (scaled 0.55, photo x,y ->
# 0.55x+75, 0.55y+70), with their drums, flutes and Attic bases, the ancient rubble wall behind them, the brick
# retaining wall with its arches, grass and fallen blocks. The modern apartment houses above the wall are left out,
# so the columns stand free against the sky with only clouds and birds.
# The cat walking in front is traced from photo 2 (black and white, side-on, walking right) and drawn small:
# a clean outline, its black coat as close hatching, the white bib and socks left open. A second, even smaller
# tabby sits on the fallen brickwork at the right, to say "sanctuary". Light from the upper left.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(5)
def _line(x1,y1,x2,y2,w=W2): d.path(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}",w)
d.line=_line      # whole pixels are enough for hatching and texture, and keep the file small
# the six columns, traced: shaft left/right at the bottom, top, shaft bottom
COLS=[(129,175,168,497),(211,253,104,488),(306,349,100,482),(413,455,88,480),(521,564,189,482),(625,670,80,485)]
def free(x,y):
    """False where a column stands in front (no need to draw hatching that it hides)."""
    return not any(xl-1<x<xr+1 and y>top+6 for xl,xr,top,sb in COLS)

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
def g(v): return f"{v:.0f}"     # whole pixels: enough at this size, and they keep the file small
def curve(pts, w=W2, closed=False, fine=False):
    h=(lambda v: f"{v:.1f}".rstrip("0").rstrip(".")) if fine else g      # the small cats need tenths
    s=_cr(pts,closed); out=f"M{h(s[0][0][0])} {h(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{h(b[0])} {h(b[1])} {h(c[0])} {h(c[1])} {h(e[0])} {h(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=True, k=4):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p): d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p)+"Z")
def pl(pts, w=W2, close=False):
    d.path("M"+"L".join(f"{g(x)} {g(y)}" for x,y in pts)+("Z" if close else ""),w)
def rough(x0,y0,x1,y1,amp=1.0,step=9,r=rnd):
    """A weathered edge: a straight run with small random dents."""
    n=max(2,int(math.hypot(x1-x0,y1-y0)/step)); pts=[(x0,y0)]
    for i in range(1,n):
        t=i/n; pts.append((x0+(x1-x0)*t+r.uniform(-amp,amp), y0+(y1-y0)*t+r.uniform(-amp*0.4,amp*0.4)))
    pts.append((x1,y1)); return pts
def hatchp(poly, gap=4, w=W4, angle=45): d.hatch(*bbox(poly),gap=gap,w=w,angle=angle,clip=inside(poly))
def bbox(p):
    xs=[q[0] for q in p]; ys=[q[1] for q in p]; return min(xs),min(ys),max(xs),max(ys)

# ================= SKY: clouds and birds =================
d.layer='back'
d.cloud(250,58,0.9); d.cloud(470,40,0.75); d.bird(540,120,1.0); d.bird(566,108,0.8); d.bird(150,96,0.7)
# ================= THE RETAINING WALL of the sunken square (brick, arches; no railing) =================
d.new_layer('wall')
WT=292
pl([(0,WT),(800,WT)],W2); pl([(0,WT+8),(800,WT+8)],W3)          # coping
pl([(0,326),(800,326)],W3); pl([(0,331),(800,331)],W4)          # string course
d.occ_poly([(0,WT-2),(800,WT-2),(800,505),(0,505)])
# brick courses, only as a light texture in places
r2=random.Random(11)
# brick courses show only in patches where the facing has weathered off
for (px,py,prx,pry) in ((40,320,40,14),(300,318,60,10),(560,322,50,12),(760,330,40,16)):
    for y in range(int(py-pry),int(py+pry),5):
        x=px-prx+r2.uniform(0,8)
        while x<px+prx:
            ln=r2.uniform(10,15); t=((x-px)/prx)**2+((y-py)/pry)**2
            if t<1 and r2.random()>t*0.8 and y>WT+12: d.line(x,y,x+ln,y,W4)
            x+=ln+2.5
# arches: the low one at the left of column 2, the big one right of column 6, and one more at the left edge
for (ax,aw,top) in ((178,34,358),(672,58,366),(18,50,362)):
    r=aw/2
    d.path(f"M{ax} 500V{top+r}A{r} {r} 0 0 1 {ax+aw} {top+r}V500",W2)
    d.path(f"M{ax-6} {top+r}A{r+6} {r+6} 0 0 1 {ax+aw+6} {top+r}",W3)      # voussoir ring
    for k in range(1,9):
        a=math.pi*k/9; d.line(ax+r-r*math.cos(a),top+r-r*math.sin(a),ax+r-(r+6)*math.cos(a),top+r-(r+6)*math.sin(a),W4)
    # deep shade inside the opening
    d.hatch(ax,top,ax+aw,500,gap=3,w=W4,clip=lambda x,y,ax=ax,aw=aw,top=top,r=r: (y>top+r or (x-ax-r)**2+(y-top-r)**2<r*r))
    d.hatch(ax,top,ax+aw,500,gap=6,w=W4,angle=-45,clip=lambda x,y,ax=ax,aw=aw,top=top,r=r: (y>top+r or (x-ax-r)**2+(y-top-r)**2<r*r))
# shade under the coping
d.hatch(0,WT+8,800,WT+14,gap=5,w=W4,clip=free)

# ================= THE ANCIENT RUBBLE WALL behind the columns =================
d.new_layer('ruin')
RW=[(176,398),(196,388),(214,376),(236,350),(258,334),(282,329),(300,333),(330,330),(356,333),(380,329),(410,334),
    (436,346),(456,372),(480,383),(510,380),(540,385),(566,377),(588,378),(598,392),(600,440),(596,495),(176,495)]
pl(RW[:-1],W2); d.occ_poly(RW)
pl([(p[0]+1,p[1]+4) for p in RW[3:12]],W4)               # the broken top has some thickness
r3=random.Random(3); rc=inside(RW)
def joints(clip, n, box, seed):
    """A few irregular stone joints in the rubble core: short broken strokes, no full stones."""
    r=random.Random(seed); x0,y0,x1,y1=box; k=0
    while k<n:
        x=r.uniform(x0,x1); y=r.uniform(y0,y1)
        if not (clip(x,y) and free(x,y)): continue
        if r.random()<0.6: d.path(f"M{x:.0f} {y:.0f}l{r.uniform(4,8):.0f} {r.uniform(-2,2):.0f}l{r.uniform(1,3):.0f} {r.uniform(3,6):.0f}",W4)
        else: d.path(f"M{x:.0f} {y:.0f}l{r.uniform(2,4):.0f} {r.uniform(4,7):.0f}l{r.uniform(5,9):.0f} {r.uniform(0,2):.0f}",W4)
        k+=1
joints(rc,30,(180,335,600,490),21)
# shade: the wall stands in the shadow of the street, darker low down
# the columns cast their shadows on the wall behind them, to the right (light from the upper left)
for (xl,xr,top,sb) in COLS:
    x0=xr+7; x1=xr+21
    d.hatch(x0,330,x1,495,gap=3.5,w=W4,angle=-45,clip=lambda x,y,x0=x0,x1=x1: rc(x,y) and x0<x<x1-(0 if y>360 else (360-y)*0.2))
# the wall itself lies in the shade of the sunken square: a light even tone, so the lit columns stand out
d.hatch(176,330,600,495,gap=6,w=W4,clip=lambda x,y: rc(x,y) and free(x,y))
# the low ruin at the far left, behind column 1
LR=[(60,500),(62,410),(80,398),(98,392),(120,386),(132,388),(132,500)]
pl(LR[:-1],W2); d.occ_poly(LR); lc=inside(LR)
joints(lc,5,(64,400,130,495),9)
d.hatch(60,392,132,500,gap=6,w=W4,clip=lambda x,y: lc(x,y))

# ================= THE COLUMNS =================
d.new_layer('cols')
def column(xl, xr, top, sb, joints, flutes, base, seed, cap=None):
    """One weathered tufa column. xl,xr shaft at the bottom (sb), broken top at `top`, drum joints,
    flute bands [(y0,y1)], base = [(half-width, height), ...] rings from top to bottom (last is the plinth)."""
    r=random.Random(seed); cx=(xl+xr)/2; R=(xr-xl)/2; Rt=R*0.92
    def ex(y, s):    # shaft edge at height y, s=-1 left, +1 right
        t=(sb-y)/(sb-top); return cx+s*(R+(Rt-R)*t)
    # weathered silhouette: each drum sits a little in or out, small dents everywhere, a few deeper chips
    edges=[top]+sorted(joints)+[sb]
    def side(s):
        offs=[r.uniform(-1.6,1.6) for _ in edges]; chips=[]
        for _ in range(3): c0=r.uniform(top+10,sb-20); chips.append((c0,c0+r.uniform(8,16),r.uniform(2,3.5)))
        pts=[]; y=top
        while y<=sb:
            k=sum(1 for e in edges[1:-1] if e<=y); o=offs[k]+r.uniform(-0.8,0.8)
            for c0,c1,dp in chips:
                if c0<y<c1: o-=dp*math.sin(math.pi*(y-c0)/(c1-c0))
            pts.append((ex(y,s)+s*o,y)); y+=9
        pts[-1]=(ex(sb,s),sb); return pts
    # broken top: irregular crest
    L=side(-1); Rr=side(1)
    n=6; crest=[L[0]]
    for i in range(1,n): crest.append((L[0][0]+(Rr[0][0]-L[0][0])*i/n, top-r.uniform(-2,4)))
    crest.append(Rr[0])
    if cap:   # the abacus-like block of column 6
        cx0,cy0,cx1,cy1=cap; pl([(cx0,cy1),(cx0,cy0),(cx1,cy0),(cx1,cy1)],W1); pl([(cx0+2,cy1),(cx1-2,cy1)],W3)
        crest=[L[0],Rr[0]]
        d.hatch(cx0,cy0,cx1,cy1,gap=3,w=W4,clip=lambda x,y: x>cx0+(cx1-cx0)*0.62)
    outline=L[::-1]+crest[1:]+Rr
    pl(list(reversed(L)),W2); pl(Rr,W1); pl(crest,W2 if not cap else W3)
    # the occluder can be the plain shaft: the mask's 6 px stroke reaches out to the weathered outline
    occ([(ex(top,-1)+1.5,top+2),(ex(top,1)-1.5,top+2),(ex(sb,1)-1.5,sb),(ex(sb,-1)+1.5,sb)])
    # drum joints: shallow arcs (we look slightly down on them)
    for jy in joints:
        a,b=ex(jy,-1),ex(jy,1)
        d.path(f"M{g(a)} {g(jy)}Q{g((a+b)/2)} {g(jy+3)} {g(b)} {g(jy)}",W3)
        # a chipped edge here and there
        if r.random()<0.5: d.path(f"M{g(b-1)} {g(jy-1)}l-4 2l-1 4",W4)
    # flutes: vertical grooves spaced like a cylinder seen side-on, broken by weathering
    for (y0,y1) in flutes:
        for k in range(1,9):
            th=-math.pi/2+math.pi*k/9; u=math.sin(th)
            y=y0+r.uniform(0,6)
            while y<y1-3:
                ln=r.uniform(14,40); ye=min(y1-2,y+ln)
                xa=cx+u*R*0.94; d.line(xa,y,xa,ye,W4 if abs(u)<0.85 else W4)
                y=ye+r.uniform(3,14)
    # weathering on the lit side, sparse
    for _ in range(int((sb-top)/45)):
        py=r.uniform(top+12,sb-20); px=cx+r.uniform(-R*0.7,R*0.1)
        d.path(f"M{px:.0f} {py:.0f}v{r.uniform(5,12):.0f}",W4)      # the tufa wears into vertical grooves
    # shade on the right: 45 degree hatching, denser toward the edge
    oi=inside(outline+[(ex(sb,1),sb),(ex(sb,-1),sb)])
    def clipR(x,y,k):
        if not (top+3<y<sb) or not oi(x-1,y): return False
        e=ex(y,1); return e-R*k<x<e
    d.hatch(cx,top,xr+3,sb,gap=4.8,w=W4,clip=lambda x,y: clipR(x,y,0.85))
    d.hatch(cx,top,xr+3,sb,gap=4.8,w=W4,angle=-45,clip=lambda x,y: clipR(x,y,0.3))
    # Attic base: rings, then the plinth
    y=sb
    for i,(hw,h) in enumerate(base):
        x0,x1=cx-hw,cx+hw
        if i<len(base)-1:     # torus ring: bulging sides
            d.path(f"M{g(x0+2)} {g(y)}Q{g(x0-2)} {g(y+h/2)} {g(x0+1)} {g(y+h)}",W2)
            d.path(f"M{g(x1-2)} {g(y)}Q{g(x1+2)} {g(y+h/2)} {g(x1-1)} {g(y+h)}",W1)
            d.path(f"M{g(x0+1)} {g(y+h)}Q{g(cx)} {g(y+h+3)} {g(x1-1)} {g(y+h)}",W3)
            occ([(x0-2,y),(x1+2,y),(x1+2,y+h),(x0-2,y+h)])
            d.hatch(cx,y,x1+1,y+h,gap=3.4,w=W4,clip=lambda px,py,x1=x1,hw=hw: px>x1-hw*0.45)
        else:                 # plinth: a block with a top face
            pl([(x0,y),(x0,y+h),(x1,y+h),(x1,y)],W1); pl([(x0,y),(x1,y)],W3)
            occ([(x0-1,y),(x1+1,y),(x1+1,y+h+1),(x0-1,y+h+1)])
            d.hatch(x0,y,x1,y+h,gap=3.4,w=W4,clip=lambda px,py,x1=x1,hw=hw: px>x1-hw*0.3)
            r_=r.uniform(0.3,0.7); d.path(f"M{g(x0+hw*r_)} {g(y+2)}l3 {g(h*0.5)}",W4)   # a crack
        y+=h
    return y
column(129,175,168,497,[232,270,325,346,396,456],[(346,456)],[(26,6),(30,8),(42,16)],1)
column(211,253,104,488,[156,186,228,330,400],[(330,400),(404,470)],[(26,6),(30,8),(33,10)],2)
column(306,349,100,482,[176,250,330,420],[(420,478)],[(27,6),(31,8),(34,9)],3)
column(413,455,88,480,[175,270,350,390],[(350,376),(410,476)],[(26,5),(29,7),(32,8)],4)
column(521,564,189,482,[255,282,330,376],[(282,300),(376,478)],[(26,5),(29,7),(32,8)],5)
column(625,670,80,485,[132,186,236,266,326,400],[(84,326),(402,480)],[(28,5),(31,7),(35,8)],6,cap=(626,70,671,80))

# ================= GROUND: grass, a low foundation, fallen brickwork =================
d.new_layer('ground')
# ground line behind the bases
pl([(0,503),(60,503)],W3); pl([(132,503),(800,503)],W4)
r4=random.Random(8)
def tuft(x,y,h=6,w=W4):
    d.path(f"M{g(x-3)} {g(y)}q1 {g(-h*0.6)} -2 {g(-h)}M{g(x)} {g(y)}q0 {g(-h*0.7)} 1 {g(-h*1.2)}M{g(x+3)} {g(y)}q0 {g(-h*0.5)} 3 {g(-h*0.9)}",w)
# the low foundation in front of columns 4 and 5: a broken course of rubble, barely above the grass
FT=[(392,536),(396,527,1),(408,525),(420,528,1),(426,524),(446,522),(452,526,1),(470,527),(488,523,1),(494,527),
    (520,525),(530,529,1),(546,526),(560,528),(566,536)]
FL=FT+[(392,537)]
curve(FT,W2); d.occ_poly([p[:2] for p in FL]); fi=inside([p[:2] for p in FL])
for x in (412,447,489,528):                                   # breaks between the blocks
    d.path(f"M{x:.0f} {r4.uniform(527,530):.0f}l{r4.uniform(-2,2):.0f} {r4.uniform(5,8):.0f}",W4)
d.hatch(392,522,566,538,gap=3.4,w=W4,clip=lambda x,y: fi(x,y) and y>530)
# the fallen brickwork at the right, a block of masonry on the grass
BR=[(686,545),(690,492),(706,480),(736,476),(764,482),(800,478),(800,548)]
pl(BR[:-1],W1); d.occ_poly(BR); bc=inside(BR)
pl([(692,500),(800,496)],W3)
for y in range(504,546,6):
    x=694+r4.uniform(0,8)
    while x<800:
        ln=r4.uniform(9,16)
        if bc(x,y) and bc(x+ln,y): d.line(x,y,x+ln,y,W4)
        if bc(x+ln+1,y) and bc(x+ln+1,y+5): d.line(x+ln+1,y,x+ln+1,y+5,W4)
        x+=ln+2.5
d.hatch(690,500,800,548,gap=5,w=W4,clip=lambda x,y: bc(x,y) and x>740)
# a fallen drum lying in the grass at the left, and a few loose blocks
# a fallen column drum lying in the grass: its round end face toward us, the fluted body behind
d.path("M44 536L86 533M44 566L88 562",W2); d.path("M86 533A7 14.5 0 0 1 88 562",W2)
d.path("M44 536A10 15 0 0 0 44 566A10 15 0 0 0 44 536Z",W1); d.occ_poly([(34,551),(38,537),(86,532),(96,548),(88,563),(44,567)])
d.path("M42 545q3 -3 5 0M40 556q4 2 7 -1",W4)
for k in range(4): d.line(54,540+k*6,84,538+k*6,W4)
dc=inside([(46,536),(86,533),(94,548),(88,562),(46,566)]); d.hatch(46,533,95,566,gap=3.2,w=W4,clip=lambda x,y: dc(x,y) and y>552)
d.hatch(34,536,54,566,gap=3,w=W4,clip=lambda x,y: ((x-44)/10)**2+((y-551)/15)**2<0.9 and x>46)
pl([(600,560),(602,544),(634,542),(638,558)],W2); pl([(602,548),(634,546)],W4)
d.hatch(600,544,638,560,gap=4,w=W4,clip=lambda x,y: y>552)
# grass: tufts, denser in front
for _ in range(16):                                   # pebbles and bare soil
    x=r4.uniform(0,800); y=r4.uniform(512,598)
    if 240<x<360 and 540<y<590: continue
    if r4.random()<0.5: d.path(f"M{x:.0f} {y:.0f}a{r4.uniform(2,4):.0f} 2 0 0 1 {r4.uniform(5,8):.0f} 0",W4)
    else: d.line(x,y,x+r4.uniform(8,22),y,W4)
def clump(x,y,n,h):
    for _ in range(n):
        tuft(x+r4.uniform(-n*2.2,n*2.2),y+r4.uniform(-2,2),h*r4.uniform(0.7,1.2))
for x in (8,98,196,270,286,368,392,500,588,602,686):        # along the foot of the bases and walls
    clump(x+r4.uniform(-5,5),505+r4.uniform(0,6),3,5)
for (x,y,n) in ((40,580,5),(120,560,4),(160,592,5),(222,540,3),(415,566,5),(470,590,4),(540,555,4),
                (650,585,5),(700,560,4),(770,590,5),(372,596,3),(90,598,3),(100,545,3),(212,580,3),(590,596,4),
                (440,540,3),(735,598,4),(10,594,4),(404,537,4),(462,537,5),(512,536,3),(556,537,4)):
    clump(x,y,n,5+(y-500)*0.1)

# ================= THE CATS =================
d.new_layer('cats')
# --- the walking cat, traced from photo 2 (photo x,y -> 0.2x+250, 0.2y+452) ---
S=0.2; OX,OY=250,452
T=lambda pts:[(OX+S*p[0],OY+S*p[1])+tuple(p[2:]) for p in pts]
CAT=T([(507,412),(500,388),(501,354,1),(486,364),(474,360),(462,328,1),(448,358),(420,395),(370,420),(300,422),
       (230,427),(170,445),(140,470),(122,500),(95,538),(62,566),(44,584),(48,598),(66,600),(102,570),(128,540),
       (146,518),(168,555),(184,590),(194,610),(212,632),(232,636),(262,632),(262,622),(242,608),(232,596),
       (244,560),(270,566),(300,566),(350,556),(364,566),(372,590),(370,606),(384,614),(408,612),(420,606),
       (412,590),(408,545),(422,500),(455,462),(470,434),(492,428)])
curve(CAT,W2,True,True); cp=dense(CAT); occ(dense(CAT,k=2)); ci=inside(cp)
# the white parts: bib and front leg, hind sock; the rest of the coat is black (close hatching)
BIB=T([(470,434),(452,440),(412,462),(392,486),(382,520),(372,545),(366,566),(372,590),(370,606),(420,606),(408,545),(422,500),(455,462)])
SOCK=T([(186,592),(194,610),(212,632),(262,632),(242,608),(232,596),(212,590)])
bib=inside(dense(BIB)); sock=inside(dense(SOCK))
curve(T([(470,434),(452,440),(412,462),(392,486),(382,520),(372,545),(366,566)]),W3,fine=True)
curve(T([(186,592),(212,590),(232,596)]),W3,fine=True)
coat=lambda x,y: ci(x,y) and not bib(x,y) and not sock(x,y)
d.hatch(OX,OY+60,OX+110,OY+132,gap=1.35,w=W4,angle=40,clip=coat)
d.hatch(OX,OY+60,OX+110,OY+132,gap=3.2,w=W4,angle=-50,clip=lambda x,y: coat(x,y) and y>OY+S*450)
for k in range(4): d.line(OX+S*150+k*3,OY+S*640+k*0.6,OX+S*420-k*6,OY+S*640+k*0.6,W4)   # its shadow on the grass
# eye and inner ear left white: a tiny eye slit and the ear line
ex_,ey_=OX+S*484,OY+S*398; d.path(f"M{g(ex_-1.5)} {g(ey_)}h3",W3)
# --- the second cat: a smaller tabby sitting on the fallen brickwork (about 48 px tall) ---
X0,B,K=736,481,1.35
U=lambda pts:[(X0+K*p[0],B+K*p[1])+tuple(p[2:]) for p in pts]
SC=U([(0,-24),(2,-29),(5,-36,1),(8,-31),(12,-35,1),(15,-28),(16,-23),(21,-17),(27,-9),(27,-2),(24,0,1),
      (1,0,1),(2,-3),(4,-10),(4,-15),(5,-19),(2,-21),(0,-23)])
curve(SC,W2,True,True); sp=dense(SC); occ(dense(SC,k=2)); si=inside(sp)
curve(U([(12,0),(14,-6),(19,-10),(23,-11)]),W3,fine=True)                         # haunch over the front leg
curve(U([(26,-2),(31,2),(33,10),(31,16),(28,17)]),W2,fine=True); curve(U([(25,1),(28,4),(29,10),(28,14),(28,17)]),W3,fine=True)  # tail down the block
occ([(p[0],p[1]) for p in U([(25,-2),(34,2),(34,18),(27,18),(28,4)])])
for a,b in (((17,-20),(19,-15)),((21,-15),(24,-11)),((22,-8),(25,-6)),((9,-30),(10,-27)),((11,-29),(12,-26))): curve(U([a,b]),W3,fine=True)   # tabby stripes
d.path(f"M{X0+3.5*K:.1f} {B-26*K:.1f}h2.5",W3)                                         # eye
d.hatch(X0+14*K,B-22*K,X0+28*K,B,gap=2.4,w=W4,clip=lambda x,y: si(x,y) and (x-X0)/K>15+((y-B)/K+22)*0.1 and (x-X0)/K>0.6*(y-B)/K+28)

save(d,"rome-cats",QUIZ)
