# Reference photo: File:Rooster portrait, France.jpg by Clément Bardot (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Rooster_portrait,_France.jpg
from lib import *
# Quiz picture for paris-q04 (Story 5.2, D1/D3): the Gallic rooster. A head-and-neck portrait facing left, traced
# from the photo (photo x,y -> 0.66x-79, 0.66y-3, about 83 % of a tight fit): the five-pointed single comb, the
# curved beak, the eye, the long hanging wattle, the dark ear patch and red ear lobe, and the neck of long hackles.
# The hackles hang like roof tiles along curved flow lines that fan out from behind the head and sweep right lower
# down: each shows a lance-shaped pointed tip and a dark tapered shaft streak (sparse and light on the lit front-left,
# bolder with a few barbs toward the shaded back and shoulder). The wattle's rolled front rim, hollow and crease are traced. The comb, face, ear lobe and
# wattle are stippled (a medium, fleshy tone apart from the feathers' lines) with a few small bumps, and get
# 45-degree shade only along their shadow edges. Behind: a low hedge and a thin post-and-rail
# fence of a farmyard, kept quieter than the bird. Light from the upper left.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(5)
K,OX,OY=0.66,-79,-3
def T(pts):
    """Photo coordinates -> canvas coordinates (a third value marks a sharp corner and is kept)."""
    return [(K*p[0]+OX,K*p[1]+OY)+tuple(p[2:]) for p in pts]

# ---------- helpers (as in quiz-copenhagen-deer.py) ----------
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
    if out: d.path("".join(out),w)
def bumps(clip, box, gap, prob, rmin=1.3, rmax=2.1, seed=1):
    """Fine pebbly skin (comb, face, wattle): little open rings, open toward the light (upper left).
    prob(x,y) gives how many of the grid places get one (more on the shadow side)."""
    r=random.Random(seed); x0,y0,x1,y1=box; out=[]; y=y0; row=0
    while y<y1:
        x=x0+(gap/2 if row%2 else 0)
        while x<x1:
            px=x+r.uniform(-gap*0.3,gap*0.3); py=y+r.uniform(-gap*0.3,gap*0.3)
            if clip(px,py) and r.random()<prob(px,py):
                rr=round(r.uniform(rmin,rmax)*2)/2
                out.append(f"M{px-rr:.0f} {py:.0f}a{rr:g} {rr:g} 0 1 0 {rr:g} {-rr:g}")
            x+=gap
        y+=gap*0.87; row+=1
    if out: d.path("".join(out),W4)
def stipple(clip, box, gap, prob, w=W3, seed=1):
    """Stippled tone for the red flesh: dots on a jittered grid, prob(x,y) of the places get one."""
    r=random.Random(seed); x0,y0,x1,y1=box; out=[]; y=y0; row=0
    while y<y1:
        x=x0+(gap/2 if row%2 else 0)
        while x<x1:
            px=x+r.uniform(-gap*0.4,gap*0.4); py=y+r.uniform(-gap*0.4,gap*0.4)
            if clip(px,py) and r.random()<prob(px,py): out.append((round(px),round(py)))
            x+=gap
        y+=gap*0.87; row+=1
    if out: d.path(f"M{out[0][0]} {out[0][1]}h0"+"".join(f"m{b[0]-a[0]} {b[1]-a[1]}h0" for a,b in zip(out,out[1:])),w)
def stream(x,y,L,n=4):
    """Follow the hackle flow from (x,y) for length L; returns the points."""
    pts=[(x,y)]
    for _ in range(n):
        dx,dy=flow(x,y); x+=dx*L/n; y+=dy*L/n; pts.append((x,y))
    return pts
def sliver(pts,wd):
    """One tapered ink stroke along pts (the dark shaft streak of a hackle): a thin lens, widest a third of the way down."""
    (x0,y0),(x1,y1)=pts[0],pts[-1]; m=pts[len(pts)//3]; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L*wd,dx/L*wd
    X0,Y0=round(x0),round(y0); X1,Y1=round(x1),round(y1)
    return (f"M{X0} {Y0}q{m[0]+nx-X0:.0f} {m[1]+ny-Y0:.0f} {X1-X0} {Y1-Y0}q{m[0]-nx-X1:.0f} {m[1]-ny-Y1:.0f} {X0-X1} {Y0-Y1}")

# ================= the bird's outline, in photo coordinates =================
COMB=[(452,392),(432,384),(421,362),(421,335),(428,305),(442,276),(462,251),(486,234),(512,220),(536,206),
      (549,192),(560,168),(571,160),(584,162),(593,182),(600,191,1),
      (612,165),(624,138),(633,113),(640,102),(648,118),(653,148),(658,175),(666,191,1),
      (682,180),(700,158),(722,122),(738,98),(746,89),(752,100),(746,130),(745,160),(752,186,1),
      (768,170),(790,148),(810,120),(825,97),(834,92),(837,110),(835,140),(836,170),(846,182,1),
      (870,170),(892,157),(908,155),(925,163),(936,180),(937,205),(929,232),(914,255),(893,274),(864,295),
      (828,313),(790,327),(760,333),(742,334,1),(712,318),(670,305),(620,300),(570,308),(526,328),(492,352),(466,378)]
BEAK=[(486,402),(462,392),(440,388),(418,392),(398,401),(380,413),(367,428),(359,445),(356,458,1),(368,451),(385,445),
      (408,440),(434,437),(462,439),(492,444),(522,450,1),(500,463),(476,466),(445,463),(412,460),(385,458),(372,458,1)]
WATTLE=[(452,462),(434,470),(425,490),(424,520),(430,560),(443,602),(460,638),(480,668),(503,692),(528,706),(549,705),
        (566,695),(582,678),(596,654),(608,624),(616,594),(621,562),(622,532),(614,508),(590,498),(560,482),(530,470),(495,465)]
LOBE=[(634,507),(660,497),(688,489),(716,481),(737,478),(751,490),(745,512),(722,537),(690,562),(656,585),(628,598),
      (621,572),(624,540)]
NECKB=[(742,334),(772,350),(800,375),(835,402),(867,433),(917,483),(945,516),(967,550),(1000,608),(1033,675),(1058,742),
       (1083,817),(1096,846),(1106,880),(1118,930)]     # back of the neck; past the photo's lower edge it runs on as it was going
NECKF=[(366,930),(386,885),(410,846),(417,833),(430,805),(450,767),(470,728),(492,700),(500,680)]   # front of the neck, upward
FACE=[(462,392),(500,348),(560,312),(640,300),(712,318),(702,342),(692,372),(688,410),(686,445),(690,480),(688,492),
      (640,505),(615,510),(560,482),(522,452),(492,444),(486,402)]
EARP=[(690,486,1),(689,462),(697,440),(716,428),(738,430),(750,445),(747,464),(731,475),(712,480)]
EYE=(631,408)
COMB,BEAK,WATTLE,LOBE,NECKB,NECKF,FACE,EARP=(T(x) for x in (COMB,BEAK,WATTLE,LOBE,NECKB,NECKF,FACE,EARP))
EX,EY=T([EYE])[0]

# ================= BACK: a low hedge and a post-and-rail fence of the farmyard =================
d.layer='back'
def hedge(y, x0=0, x1=800, seed=3):
    """A low hedge: an irregular leafy top (small clusters of different sizes), a few leaf marks, shade along its foot."""
    r=random.Random(seed); x=x0-10; seg=f"M{x:.0f} {y:.0f}"; yy=y
    while x<x1+10:
        w=r.uniform(6,16); yy=y+r.uniform(-5,5); x+=w
        seg+=f"A{w*0.6:.0f} {w*0.5:.0f} 0 0 1 {x:.0f} {yy:.0f}"
    d.path(seg,W3)
    out=[]
    for _ in range(22):
        lx=r.uniform(x0,x1); ly=r.uniform(y+8,y+30); k=r.uniform(3,5)
        out.append(f"M{lx-k:.0f} {ly:.0f}a{k:.0f} {k*0.7:.0f} 0 0 1 {2*k:.0f} 0")
    d.path("".join(out),W4)
    thatch(lambda px,py: y+12+4*math.sin(px*0.07)<py<y+25,(x0,y,x1,y+30),gap=8)   # shade at its foot, above the top rail
hedge(396)
d.new_layer('fence')
GROUND=478
RAILS=((426,433),(452,459))
for y0,y1 in RAILS:   # two rails, a little sagging; the posts stand in front of them
    for yy in (y0,y1): curve([(-5,yy),(200,yy+2),(400,yy),(600,yy+2),(805,yy)],W4)
    d.occ_poly([(-5,y0),(805,y0),(805,y1+2),(-5,y1+2)])
d.new_layer('posts')
def post(x, top, seed):
    """One weathered fence post: outline, a slanted cut top, a crack, 45-degree shade on its right side."""
    r=random.Random(seed); wd=12
    pts=[(x,GROUND+3),(x,top+3),(x+wd,top-1),(x+wd,GROUND+3)]
    d.poly(pts,W4); d.occ_poly(pts)
    d.path(f"M{x+4:.0f} {top+14:.0f}q{r.uniform(-2,2):.0f} 12 0 {r.uniform(18,28):.0f}",W4)
    thatch(lambda px,py: x+wd*0.6<px<x+wd-1 and top+2<py<GROUND+2,(x,top,x+wd,GROUND+3),gap=4.5)
for i,x in enumerate((30,146,604,752)): post(x,410,i)
d.new_layer('ground')
curve([(-5,GROUND+2),(200,GROUND),(420,GROUND+3),(620,GROUND),(805,GROUND+2)],W3)
d.occ_poly([(-5,GROUND+2),(805,GROUND+2),(805,600),(-5,600)])
def tufts(n, y0, y1, seed):
    r=random.Random(seed); out=[]
    for _ in range(n):
        x=r.uniform(0,800); y=r.uniform(y0,y1); h=4+(y-y0)/(y1-y0)*9
        for k in range(r.randint(3,5)):
            lean=r.uniform(-0.6,0.6)*h
            out.append(f"M{x+k*2:.0f} {y:.0f}q{lean*0.2:.0f} {-h*0.6:.0f} {lean:.0f} {-h*r.uniform(0.7,1.1):.0f}")
    d.path("".join(out),W4)
tufts(26,486,600,9)
d.path("M40 520h26M650 532h30M96 566h20M706 574h24M22 592h18",W4)   # a few loose strokes on the yard
for cx,cy,s_ in ((60,120,1.0),(610,74,0.8)): d.cloud(cx,cy,s_)
d.bird(688,150,1.0); d.bird(712,139,0.8)

# ================= the rooster =================
d.new_layer('neck')
neckp=dense(NECKB,False)+dense(NECKF,False)+T([(560,600),(640,470),(700,330)])
occ(neckp); inN=inside(neckp)
curve(NECKB,W2); curve(NECKF,W2)
accent(dense(NECKB,False),W1,0.2,closed=False)
# hackle streaks: tapered dark shafts that flow down and back from behind the head, longer lower down
FX,FY=T([(690,360)])[0]
def flow(x,y):
    dx,dy=x-FX,y-FY; L=math.hypot(dx,dy) or 1; dx,dy=dx/L+0.22*max(0,min(1,(y-330)/250)),dy/L+0.45; L=math.hypot(dx,dy); return dx/L,dy/L
inF=inside(dense(FACE)); inW=inside(dense(WATTLE)); inL=inside(dense(LOBE))
def hidden(x,y): return inF(x,y) or inW(x,y) or inL(x,y)
def shade(x,y):
    """0 on the lit front of the neck, up to 1 on its shaded back and low down."""
    return max(0,min(1,(x-330)/280*0.8+(y-330)/270*0.45))
TOPDARK=T([(700,320),(860,320),(880,470),(700,470)])
inTD=inside([(p[0],p[1]) for p in TOPDARK])
def streamline(x,y):
    """The hackle flow line through (x,y), down to where it leaves the neck."""
    pts=[(x,y)]
    while inN(x,y) and y<606 and len(pts)<200:
        dx,dy=flow(x,y); x+=dx*3; y+=dy*3; pts.append((x,y))
    return pts
out=[]; out2=[]; lines=[]; SP=9.5
for r0,a0,a1 in ((52,-60,215),(100,-40,200),(170,-10,200),(250,10,180),(330,20,170)):
    a=math.radians(a0)+(SP/2/r0 if r0>100 else 0)
    while a<math.radians(a1):
        x=FX+math.cos(a)*r0; y=FY+math.sin(a)*r0
        if inN(x,y) and not hidden(x,y) and all(min(math.dist((x,y),q) for q in ln[::2])>SP*0.75 for ln in lines):
            lines.append(streamline(x,y))
        a+=SP/r0
def side(ln, i, k):
    """Unit normal of flow line ln at index i, times k."""
    a=ln[max(i-1,0)]; b=ln[min(i+1,len(ln)-1)]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
    return -dy/L*k,dx/L*k
def at(ln,i,o): return ln[i][0]+o[0],ln[i][1]+o[1]
def R(v): return f"{v:.0f}"
# Along each flow line the hackles hang one below the other like roof tiles: each shows a pointed, lance-shaped tip
# (a curved outline), a dark shaft streak running into it from under the feather above, and in the shade a few barbs.
for k,ln in enumerate(lines):
    i=rnd.randint(0,4)
    while i<len(ln)-2:
        x,y=ln[i]; dist=math.hypot(x-FX,y-FY); P=(9+0.17*dist)*rnd.uniform(0.85,1.15); n=max(3,int(P/3))
        j=min(i+n,len(ln)-1); m=(i+j)//2; s=shade(x,y); td=inTD(x,y); hw=SP*0.62*rnd.uniform(0.85,1.05)
        if j-i>=2 and not hidden(*ln[m]) and not hidden(*ln[j]):
            tip=ln[j]; ol=side(ln,i,hw); om=side(ln,m,hw*0.8)
            A=at(ln,i,ol); B=at(ln,i,(-ol[0],-ol[1])); CA=at(ln,m,om); CB=at(ln,m,(-om[0],-om[1]))
            both=s>0.35 or td or rnd.random()<0.35
            if both or rnd.random()<0.8:    # the tip outline (on the lit side often only its lower edge)
                path=f"M{R(B[0])} {R(B[1])}Q{R(CB[0])} {R(CB[1])} {R(tip[0])} {R(tip[1])}"
                if both: path+=f"Q{R(CA[0])} {R(CA[1])} {R(A[0])} {R(A[1])}"
                out2.append(path)
            if rnd.random()<0.2+0.8*s or td:   # the dark shaft
                i0=max(0,i-n//2); out.append(sliver(ln[i0:j-1],0.35+1.6*s*rnd.uniform(0.7,1.2)+(0.6 if td else 0)))
            if s>0.55 and rnd.random()<s-0.2:  # a barb line beside the shaft
                for f_ in (rnd.choice((0.45,-0.45)),):
                    o1=side(ln,i,hw*f_); o2=side(ln,m,hw*f_*0.8); e=ln[max(m,j-1)]
                    out2.append(f"M{R(ln[i][0]+o1[0])} {R(ln[i][1]+o1[1])}Q{R(ln[m][0]+o2[0])} {R(ln[m][1]+o2[1])} {R(e[0])} {R(e[1])}")
        i=j
# the short dark feathers behind the head, in the shade of the comb: small close tips with heavy shafts
y=206; row=0
while y<300:
    x=378+(3 if row%2 else 0)
    while x<470:
        px=x+rnd.uniform(-1.5,1.5); py=y+rnd.uniform(-1.5,1.5)
        if inN(px,py) and inTD(px,py) and not hidden(px,py) and not hidden(px+6,py+6) and rnd.random()<0.85:
            ln=stream(px,py,rnd.uniform(9,14),3); t=ln[-1]; o=side(ln,0,3)
            out2.append(f"M{R(px-o[0])} {R(py-o[1])}Q{R(ln[2][0]-o[0]*0.6)} {R(ln[2][1]-o[1]*0.6)} {R(t[0])} {R(t[1])}")
            out.append(sliver(ln,rnd.uniform(0.8,1.2)))
        x+=6.5
    y+=8; row+=1
d.path("".join(out),W4); d.path("".join(out2),W4)

def edge(inP, t, ok=lambda x,y: True):
    """Clip for a band of shade along the edges that face away from the light (lower right), t wide."""
    return lambda x,y: inP(x,y) and not inP(x+t*0.707,y+t*0.707) and ok(x,y)
def bbox(p, m=2): return (min(q[0] for q in p)-m,min(q[1] for q in p)-m,max(q[0] for q in p)+m,max(q[1] for q in p)+m)

# ---- face: red pebbly skin, the feather edge behind it, ear patch, eye
d.new_layer('face')
pF=dense(FACE); occ(pF)
FE=FACE[4:11]     # where the face meets the short dark feathers behind the eye
curve(FE,W3)
stipple(lambda x,y: inF(x,y) and math.dist((x,y),(EX,EY))>19,(250,190,400,340),4.8,lambda x,y: 0.26+0.5*max(0,min(1,(x-EX)/60+(y-EY)/60)),seed=4)
# ear patch: short dark feathers, laid down and back
pE=dense(EARP); occ(pE); inE=inside(pE); out=[]
thatch(inE,(360,276,425,320),gap=2.4,ang=60)
y=279
while y<318:                              # close short dark feathers, laid down and back
    x=372+rnd.uniform(0,3)
    while x<420:
        if inE(x,y) and inE(x+5,y+3): out.append(sliver([(x,y),(x+4,y+2),(x+8,y+5)],0.9))
        x+=4.5
    y+=4
d.path("".join(out),W4); out=[]
curve(EARP[1:]+EARP[:1],W3)
out=[]
for k in range(9):                       # short feather strokes lying over its edge, down and back
    x,y=pE[int(k*len(pE)/9)]
    if not (x<EX+52 and y<EY+30): out.append(f"M{x-3:.0f} {y-2:.0f}q4 2 {rnd.uniform(6,9):.0f} {rnd.uniform(4,7):.0f}")
d.path("".join(out),W4)
# the eye: almond lids, iris ring, round pupil with a highlight
curve([(EX-19,EY+2),(EX-10,EY-14),(EX+6,EY-17),(EX+18,EY-8),(EX+19,EY+2)],W2)     # upper lid
curve([(EX-18,EY+4),(EX-8,EY+15),(EX+8,EY+16),(EX+18,EY+5)],W4)                  # lower lid
d.circle(EX,EY,12.5,W3)
thatch(lambda x,y: 8<math.dist((x,y),(EX,EY))<12 and x-EX+y-EY>4,(EX-13,EY-13,EX+13,EY+13),gap=2.4)   # iris, shaded lower right
d.circle(EX,EY,6,W4)
thatch(lambda x,y: math.dist((x,y),(EX,EY))<5.6 and math.dist((x,y),(EX-2.2,EY-2.4))>2.2,(EX-7,EY-7,EX+7,EY+7),gap=1.3,w=W3)
d.path(f"M{EX-24:.0f} {EY+6:.0f}q8 18 30 16",W4)          # fold under the eye

# ---- ear lobe
d.new_layer('lobe')
pL=shape(LOBE,W2); accent(pL,W1,0.4)
stipple(inside(pL),(240,300,420,400),4.6,lambda x,y:0.55+0.3*max(0,min(1,(y-330)/40)),seed=6)
inL3=inside(pL); thatch(edge(inL3,6),bbox(pL),gap=2.8)
curve(T([(652,522),(690,510),(728,496)]),W4)

# ---- wattle
d.new_layer('wattle')
pW=dense(WATTLE); occ(pW); curve(WATTLE[:19],W2); curve(WATTLE[18:]+WATTLE[:1],W4); accent(dense(WATTLE[:19],False),W1,0.3,closed=False)
# traced from the photo: the front flap's rolled left rim, the hollow behind it (deep under the jaw), and the
# crease where the lighter lower lobe folds forward
RIM=T([(464,482),(458,520),(460,560),(472,607),(493,665),(514,698)])
CREASE=T([(540,476),(556,516),(566,557),(560,606),(546,650),(530,682)])
curve(RIM,W3); curve([(p[0]-3,p[1]+1) for p in RIM[:4]],W4)          # the curl's thickness
curve(CREASE,W3)
curve(T([(470,476),(500,470),(535,474)]),W4)                          # top of the hollow under the jaw
rim=dense(RIM,False,8); cre=dense(CREASE,False,8)
def xat(pl,y): return min(pl,key=lambda p: abs(p[1]-y))[0]
hollow=lambda x,y: inW(x,y) and xat(rim,y)+1<x<xat(cre,y)-1 and y>RIM[0][1]
HX,HY=T([(515,482)])[0]
def hdeep(x,y): return y-HY-26+0.02*(x-HX)**2+2*math.sin(x*0.5)      # < 0: the deep top of the hollow (a rounded edge)
thatch(lambda x,y: hollow(x,y) and (hdeep(x,y)<0 or x<xat(rim,y)+6),bbox(pW),gap=2.6)          # deep top, and along the rim
thatch(lambda x,y: hollow(x,y) and 0<=hdeep(x,y)<18,bbox(pW),gap=5.2,ang=45)                    # fading lower down
thatch(lambda x,y: inW(x,y) and x<xat(rim,y)-2 and y>RIM[0][1]+6,bbox(pW),gap=3.4)         # the far flap's inside, left of the rim
stipple(lambda x,y: inW(x,y) and not hollow(x,y),(190,280,340,470),4.8,lambda x,y: 0.25+0.55*max(0,min(1,(x-240)/80)),seed=8)
stipple(hollow,(190,280,340,470),4.8,lambda x,y: 0.5,seed=14)
bumps(inW,(190,280,340,470),10,lambda x,y: 0.1+0.4*max(0,min(1,(x-250)/70)),1,1.6,seed=13)
thatch(edge(inW,9,lambda x,y: y>310 and x>xat(cre,y)),bbox(pW),gap=2.8)
thatch(lambda x,y: inW(x,y) and xat(cre,y)<x<xat(cre,y)+5 and y>330,bbox(pW),gap=2.8)   # under the crease

# ---- beak
d.new_layer('beak')
pB=shape(BEAK,W2); accent(pB,W1,0.3)
curve(T([(372,456),(410,452),(450,452),(500,455)]),W3)     # the line between the mandibles
d.path("M{:.0f} {:.0f}q5 -2 9 -1".format(*T([(434,400)])[0]),W3)  # nostril
curve(T([(404,410),(384,424),(370,444)]),W4)               # light on the ridge
inB=inside(pB); yb=T([(0,450)])[0][1]
thatch(lambda x,y: inB(x,y) and y>yb-(x-180)*0.06,(150,250,270,310),gap=2.2)
thatch(edge(inB,4,lambda x,y: y<yb-(x-180)*0.06-1),bbox(pB),gap=2.4)   # under the upper mandible

# ---- comb
d.new_layer('comb')
pC=dense(COMB); occ(pC); inC=inside(pC)
curve(COMB[:56],W2); accent(dense(COMB[:56],False),W1,0.35,closed=False)
BL=dense(COMB[55:]+COMB[:1],False,6)   # the base on the crown: a soft broken line, the comb grows out of the head
d.path("".join("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in BL[i:i+5]) for i in range(0,len(BL)-4,7)),W4)
BASE=dense(COMB[55:]+COMB[:1],False)
def base_y(x):
    best=min(BASE,key=lambda p: abs(p[0]-x)); return best[1]
def comb_tone(x,y):
    """0 near the lit upper-left of each part of the comb, toward 1 near its lower-right edges."""
    k=sum(1 for t in (5,10,16,24) if not inC(x+t*0.707,y+t*0.707) and y<base_y(x)-6)
    return 0.3+0.14*k+0.1*max(0,min(1,(x-250)/250))
stipple(inC,(190,50,545,225),4.4,lambda x,y: comb_tone(x,y)*(0.55 if y>base_y(x)-14 else 1),seed=10)
bumps(inC,(190,50,545,225),9,lambda x,y: 0.4*comb_tone(x,y),1,1.6,seed=12)
thatch(edge(inC,6,lambda x,y: y<base_y(x)-16),bbox(pC),gap=2.8)
# the crown's fine bristles, a small tuft over the comb's base above the eye (as in the photo)
out=[]
for k in range(14):
    x0,y0=T([(rnd.uniform(590,712),0)])[0]; y0=base_y(x0)+rnd.uniform(0,4)
    a=math.radians(rnd.uniform(-70,-25)); ln=rnd.uniform(5,10)
    out.append(f"M{x0:.0f} {y0:.0f}q{math.cos(a)*ln*0.4:.0f} {math.sin(a)*ln*0.6:.0f} {math.cos(a)*ln:.0f} {math.sin(a)*ln:.0f}")
d.path("".join(out),W4)

save(d,"paris-rooster",QUIZ)
