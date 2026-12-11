# Reference photo: File:Falco peregrinus -perching on building-8.jpg by slagheap from Canada (CC BY 2.0), https://commons.wikimedia.org/wiki/File:Falco_peregrinus_-perching_on_building-8.jpg
# Quiz picture for new-york-q05 (Story 5.2, D1/D3): a peregrine falcon, the fastest animal on Earth, perched on a
# stone cornice high above the city. Traced from the portrait photo (540x720), scaled 0.62 into the 4:3 frame
# (photo x,y -> 0.62x+210, 0.62y+140), so the bird fills about 63 % of the frame height. The falcon faces us, the body
# turned to the right, the long folded wings and tail hanging down over the cornice's front edge.
# Dark hood and "moustache", large dark eyes with a thin bare ring, a small yellow cere and a closed hooked bill with a
# dark tip and its tomial tooth. The throat and upper breast stay clean; fine teardrop spots turn into thin cross-bars
# lower down, and the flank and undertail are barred. The slate wing is shaded
# with short curved strokes that follow the feathers, with rows of pale-edged coverts; crosshatching only in the
# deepest shade (head, primaries). Light from the upper left. Deliberate change from the photo (main-session review,
# round 16): the photo's railing, which ran toward the viewer, is replaced by a horizontal stone cornice seen from
# slightly above, with both feet's talons hooked over its front edge. Behind: a light, distant skyline and one nearer
# tower edge on the right.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
S,OX,OY=0.62,210,140
def T(p): return (S*p[0]+OX,S*p[1]+OY)+tuple(p[2:])
def TL(pts): return [T(p) for p in pts]

# ---------- helpers (as in quiz-london-ravens.py) ----------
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
    """Smooth line through canvas points."""
    s=_cr(pts,closed); g=lambda v: f"{v:.0f}"
    out=f"M{g(s[0][0][0])} {g(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{g(b[0])} {g(b[1])} {g(c[0])} {g(c[1])} {g(e[0])} {g(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def pc(pts, w=W2, closed=False): curve(TL(pts),w,closed)     # the same through photo points
def dense(pts, closed=True, k=4):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p): d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p[::3])+"Z")
def shape(pts, w=W2, hide=True):
    """Closed outline through photo points; hides what lies behind it. Returns the canvas polyline."""
    c=TL(pts); curve(c,w,True); p=dense(c)
    if hide: occ(p)
    return p
def accent(p, w=W1, k=0.25):
    """Go over the contour edges that face away from the light (upper left) with a heavier line."""
    area=sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
    sg=1 if area>0 else -1; runs=[]; cur=[]
    for i in range(len(p)):
        a=p[i]; b=p[(i+1)%len(p)]; ex,ey=b[0]-a[0],b[1]-a[1]; L=math.hypot(ex,ey) or 1
        nx,ny=(ey/L*sg, -ex/L*sg)
        if nx*0.707+ny*0.707>k:
            if not cur: cur=[a]
            cur.append(b)
        elif cur: runs.append(cur); cur=[]
    if cur: runs.append(cur)
    out="".join("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in r) for r in runs if len(r)>2)
    if out: d.path(out,w)
HALO=set()
def mark(pts, r=2.0):
    """Keep the hatching off these points (a white halo around feather marks and glossy streaks)."""
    ri=int(math.ceil(r))
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[-1:]):
        n=max(1,int(math.dist((x0,y0),(x1,y1))))
        for j in range(n):
            x=x0+(x1-x0)*j/n; y=y0+(y1-y0)*j/n
            for dx in range(-ri,ri+1):
                for dy in range(-ri,ri+1):
                    if dx*dx+dy*dy<=r*r: HALO.add((int(x+dx),int(y+dy)))
def qp(x,y,cx,cy,ex,ey,n=6): return [((1-t)**2*x+2*(1-t)*t*cx+t*t*ex,(1-t)**2*y+2*(1-t)*t*cy+t*t*ey) for t in (i/n for i in range(n+1))]
def thatch(clip, tone, box, gap=3.0, ang=45, w=W4, seed=1, deep=True, off=0.5, dash=None, halo=True, deepw=None):
    """Tonal 45-degree hatching: tone(x,y) picks how many of the parallel lines show there
    (>=0.5 every 4th, >=1 every 2nd, >=2 all; >=3 adds lines in between). It stays off the halos;
    dash=(a,b) breaks the lines into strokes a..b long, so a dark plumage reads as feathers, not as stripes."""
    r=random.Random(seed); a=math.radians(ang); ux,uy=math.cos(a),-math.sin(a); nx,ny=-uy,ux
    x0,y0,x1,y1=box; cor=((x0,y0),(x1,y0),(x0,y1),(x1,y1))
    cs=[x*nx+y*ny for x,y in cor]; ts=[x*ux+y*uy for x,y in cor]
    c=min(cs)+gap*off; i=0; out=[]
    while c<max(cs):
        need=0.5 if i%4==0 else 1 if i%2==0 else 2
        need+=r.uniform(-0.3,0.3); t=min(ts)+(r.uniform(0,6) if dash else 0); seg=None; last=None; lim=r.uniform(*dash) if dash else 1e9; skip=0
        while t<=max(ts)+1.5:
            x=c*nx+t*ux; y=c*ny+t*uy
            ok=x0<=x<=x1 and y0<=y<=y1 and clip(x,y) and tone(x,y)>=need and (not halo or (int(x),int(y)) not in HALO) and skip<=0
            skip-=1.5
            if ok:
                if seg is None: seg=(x,y)
                last=(x,y)
                if math.dist(seg,last)>lim: ok=False; skip=r.uniform(1.5,4); lim=r.uniform(*dash)
            if not ok and seg is not None:
                if math.dist(seg,last)>2.5: sx,sy=round(seg[0]),round(seg[1]); out.append(f"M{sx} {sy}l{round(last[0])-sx} {round(last[1])-sy}")
                seg=None
            t+=1.5
        c+=gap; i+=1
    if out: d.path("".join(out),w)
    if deep and gap>=2.5: thatch(clip,lambda x,y: tone(x,y)-1,box,gap,ang,deepw or w,seed+99,False,1.0,dash,halo)
def bbox(p): xs=[q[0] for q in p]; ys=[q[1] for q in p]; return (min(xs)-1,min(ys)-1,max(xs)+1,max(ys)+1)
def fill_dark(p, tone=2, gap=1.6, w=W4, clip=None):
    ins=inside(p); thatch((lambda x,y: ins(x,y) and clip(x,y)) if clip else ins,lambda x,y:tone,bbox(p),gap=gap,w=w,deep=False,halo=False)
def strokes(lst, w=W4, halo=1.8):
    """Short feather strokes given as canvas (x,y,dx,dy,bend); each keeps a thin white halo."""
    out=[]
    for x,y,dx,dy,b in lst:
        cx,cy=x+dx/2-dy*b,y+dy/2+dx*b
        out.append(f"M{x:.0f} {y:.0f}Q{cx:.0f} {cy:.0f} {x+dx:.0f} {y+dy:.0f}"); mark(qp(x,y,cx,cy,x+dx,y+dy),halo)
    if out: d.path("".join(out),w)
def gloss(pts, r=2.6):
    """A glossy highlight: a white streak (photo points) that the hatching leaves open."""
    mark(dense(TL(pts),False,8),r)
def fline(pts, w=W4, halo=1.8):
    """A feather line through photo points (primaries, tail feathers, wing edges) with its halo."""
    c=TL(pts); curve(c,w); mark(dense(c,False,8),halo)
def eye_halo(cx,cy,r):
    """Keep the hatching clear of the eye (call before the tone)."""
    c=T((cx,cy)); rr=r*S
    for x in range(int(c[0]-rr-4),int(c[0]+rr+5)):
        for y in range(int(c[1]-rr-4),int(c[1]+rr+5)):
            if math.hypot(x-c[0],y-c[1])<rr+3: HALO.add((x,y))
def eye(cx,cy,r):
    """Eye: ring, dark iris, white catch-light at the upper left."""
    c=T((cx,cy)); rr=r*S
    d.circle(c[0],c[1],rr,W3)
    fill_dark([(c[0]+rr*0.95*math.cos(a/8*math.pi),c[1]+rr*0.95*math.sin(a/8*math.pi)) for a in range(16)],3,0.9,W4,
              clip=lambda x,y: math.hypot(x-(c[0]-rr*0.3),y-(c[1]-rr*0.32))>rr*0.3)
def coverts(pts, size, bulge=0.45, w=W4):
    """One row of overlapping wing-covert edges along photo points: arcs bulging down (toward the feather tips)."""
    c=dense(TL(pts),False,12); q=[c[0]]; acc=0
    for a,b in zip(c,c[1:]):
        acc+=math.dist(a,b)
        if acc>=size: q.append(b); acc=0
    out=[]
    for a,b in zip(q,q[1:]):
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; tx,ty=b[0]-a[0],b[1]-a[1]; L=math.hypot(tx,ty) or 1; nx,ny=-ty/L,tx/L
        if ny<0: nx,ny=-nx,-ny
        cx,cy=mx+nx*L*bulge,my+ny*L*bulge
        out.append(f"M{a[0]:.0f} {a[1]:.0f}Q{cx:.0f} {cy:.0f} {b[0]:.0f} {b[1]:.0f}"); mark(qp(a[0],a[1],cx,cy,b[0],b[1]),1.8)
    if out: d.path("".join(out),w)
def feather(pts, w=W4):
    """A long flight or tail feather: its edge through photo points, ending in a pointed tip that turns back."""
    c=TL(pts); curve(c,w); mark(dense(c,False,8),1.8)
    (x0,y0),(x1,y1)=c[-2][:2],c[-1][:2]; L=math.dist((x0,y0),(x1,y1)) or 1; tx,ty=(x1-x0)/L,(y1-y0)/L
    hx,hy=x1-tx*7+ty*4,y1-ty*7-tx*4
    d.path(f"M{x1:.0f} {y1:.0f}L{hx:.0f} {hy:.0f}",w); mark([(x1,y1),(hx,hy)],1.6)
def ph(x,y): return ((x-OX)/S,(y-OY)/S)             # canvas back to photo coordinates (for the tone fields)
def free(x,y): return (int(x),int(y)) not in HALO
HEAVY=2.0
def flow(clip, field, tone, box, seed, grid=7.75, steps=(3,7), st=8.5, steps_at=None):
    """Form-following shade: short curved polylines that run along the feather direction field(x,y) -> unit
    vector, so the hatching rounds over the breast and runs lengthwise on wings and tail. Each line gets a random
    threshold and stops where tone(x,y) drops below it, at the white halos, or at the outline. Lines that start
    in deep shade (tone above 2.3) are drawn heavier, so the shadow side goes near black."""
    r=random.Random(seed); x0,y0,x1,y1=box; outs={W4:[],W3:[]}
    y=y0
    while y<y1:
        x=x0
        while x<x1:
            px,py=x+r.uniform(0,grid),y+r.uniform(0,grid); need=r.uniform(0.45,2.0)
            t0=tone(px,py) if clip(px,py) and free(px,py) else 0
            if t0>=need:
                pts=[(round(px),round(py))]; cx_,cy_=px,py
                for _ in range(r.randint(*(steps_at(px,py) if steps_at else steps))):
                    ux,uy=field(cx_,cy_); nx_,ny_=cx_+ux*st,cy_+uy*st
                    if not (clip(nx_,ny_) and free(nx_,ny_) and tone(nx_,ny_)>=need-0.3): break
                    cx_,cy_=nx_,ny_; pts.append((round(cx_),round(cy_)))
                if len(pts)>1:
                    seg=f"M{pts[0][0]} {pts[0][1]}l"
                    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
                        dx,dy=bx-ax,by-ay; seg+=(f"{dx}" if seg[-1]=="l" or dx<0 else f" {dx}")+(f"{dy}" if dy<0 else f" {dy}")
                    outs[W3 if t0>HEAVY+r.uniform(-0.2,0.2) else W4].append(seg)
            x+=grid
        y+=grid
    for w_,o in outs.items():
        if o: d.path("".join(o),w_)
def cross(clip, tone, box, seed):
    """Near-black crosshatching for the deepest shadows only (tone above 2.8): 45 and 135 degrees."""
    thatch(lambda x,y: clip(x,y), lambda x,y: 2 if tone(x,y)>2.6 else 0, box, gap=3.4, ang=135, seed=seed, deep=False)
    thatch(lambda x,y: clip(x,y), lambda x,y: 2 if tone(x,y)>3.05 else 0, box, gap=3.4, seed=seed+1, deep=False)
def unit(x,y): L=math.hypot(x,y) or 1; return (x/L,y/L)
def ph(x,y): return ((x-OX)/S,(y-OY)/S)             # canvas back to photo coordinates (for the tone fields)
def halo_poly(p, r=2.5): mark(p+p[:1], r)
def pin(pts): return inside(dense(TL(pts)))           # point-in-shape test (canvas) for a photo outline
def cumulus(x, y, w, h, seed):
    """A cloud seen as its sunlit top edge: a chain of rounded heaps, the flat base only hinted."""
    r=random.Random(seed); n=max(3,int(w/26)); out=f"M{x:.0f} {y:.0f}"; px=x
    for i in range(n):
        nx_=x+w*(i+1)/n; t=(i+0.5)/n; hh=h*(0.5+0.5*math.sin(math.pi*t))*r.uniform(0.75,1.1)
        out+=f"C{px:.0f} {y-hh:.0f} {nx_:.0f} {y-hh:.0f} {nx_:.0f} {y-hh*0.25 if i<n-1 else y:.0f}"; px=nx_
    d.path(out,W4); d.path(f"M{x+w*0.15:.0f} {y+1:.0f}h{w*0.3:.0f}M{x+w*0.55:.0f} {y+1:.0f}h{w*0.2:.0f}",W4)
def box_hatch(x0,y0,x1,y1,tone,gap=3.4,seed=1,w=W4):
    thatch(lambda x,y: True,lambda x,y: tone,(x0,y0,x1,y1),gap=gap,deep=False,seed=seed,w=w,halo=False)

# ================= BACK: sky and a light, distant skyline (its foot hidden behind the cornice) =================
d.layer='back'
cumulus(600,58,120,20,1); cumulus(690,104,70,12,2); cumulus(30,80,90,14,3)
d.bird(560,96,0.9); d.bird(586,82,0.7); d.bird(120,44,0.7)
def far_tower(x0,top,wd,seed,mast=False):
    d.path(f"M{x0} 442V{top}H{x0+wd}V442",W4)
    if mast: d.path(f"M{x0+5} {top}V{top-10}H{x0+wd-5}V{top}M{x0+wd/2:.0f} {top-10}V{top-30}",W4)
    for y in range(top+12,442,16): d.path(f"M{x0+4} {y}h{wd-10}",W4)
    box_hatch(x0+wd-5,top,x0+wd,442,1,gap=3,seed=seed)
for x0,top,wd,seed,m in ((4,318,30,4,False),(40,284,26,5,False),(72,306,36,6,False),(116,262,22,7,True),(146,322,40,8,False),(192,300,28,9,False),
                         (560,330,30,10,False),(596,296,24,11,True),(626,314,38,12,False),(670,340,30,13,False)):
    far_tower(x0,top+40,wd,seed,m)
# ================= MID: one nearer tower edge on the right, lightly hatched =================
d.new_layer('mid')
d.path("M716 442V190H800",W3); d.path("M716 198H800",W4)
d.occ_poly([(716,190),(800,190),(800,442),(716,442)])
for y in range(226,442,28): d.path(f"M716 {y}H800",W4)
box_hatch(716,198,730,442,1,gap=3,seed=14)

# ================= the stone cornice the falcon stands on (changed from the photo's railing, see the report) =================
d.new_layer('ledge')
YB,YF,YD,YM,YW=442,470,494,510,517          # back and front edge of the top, foot of the fascia, the moulding, the wall
d.path(f"M0 {YB}H800",W3); d.path(f"M0 {YF}H800",W2); d.path(f"M0 {YD}H800",W3); d.path(f"M0 {YD+4}H800",W4)
d.path(f"M0 {YM}H800",W2); d.path(f"M0 {YW}H800",W3)
d.occ_poly([(0,YB),(800,YB),(800,600),(0,600)])
def vx(x,y): return x+(400-x)*(YF-y)/820      # depth lines on the top converge on a point high above the centre
for x in (70,250,560,770):                     # slab joints over the top and down the fascia
    d.path(f"M{vx(x,YB):.0f} {YB}L{x} {YF}V{YD}",W4)
thatch(lambda x,y: True,lambda x,y:1,(0,YD+5,800,YM),gap=2.6,deep=False,seed=20,halo=False)        # the moulding, in shade
thatch(lambda x,y: True,lambda x,y:1,(0,YW,800,YW+14),gap=3,deep=False,seed=21,halo=False)   # the cornice's shadow on the wall
r=random.Random(22); out=""                    # two ashlar courses of the wall below, fading out
for k,y in enumerate((YW+40,YW+80)):
    out+=f"M0 {y}H800"; x=(k%2)*55+r.uniform(-8,8)
    while x<800: out+=f"M{x:.0f} {y-40}V{y}"; x+=110+r.uniform(-8,8)
d.path(out,W4)
# the falcon's shadow falls to the lower right across the top
SH=[(418,451),(452,451),(478,YF),(440,YF)]
thatch(inside(SH),lambda x,y:2,(416,449,479,YF),gap=2.6,deep=False,seed=23,halo=False)

# ================= the falcon =================
d.new_layer('bird')
OUT=[(150,27),(175,30),(198,38),(212,52),(221,72),(226,88),(236,99),(252,108),(272,116),(294,128),(312,147),(328,171),(342,199),
     (353,229),(363,260),(372,292),(381,325),(390,358),(400,392),(412,425),(428,456),(446,484),(466,516),(484,548),
     (500,580),(514,608),(523,632,1),(508,618),(494,604),(487,607),(479,620),(472,632,1),(458,623),(440,617),(422,620),
     (408,618),(397,616,1),(386,604),(378,585),(372,560),(367,530),(360,504),(330,499),(295,500),(260,501),(228,498),
     (210,494),(196,486),(184,462),(170,434),(159,398),(151,362),(138,331),(121,287),(106,236),(97,182),(90,132),
     (87,102),(90,76),(98,54),(118,35)]
pB=shape(OUT,W2); accent(pB,W1)
inB=inside(pB)
HEAD=[(87,102),(90,76),(98,54),(118,35),(150,27),(175,30),(198,38),(212,52),(221,72),(226,88),(218,96),(206,94),
      (199,90),(186,98),(176,104),(160,96),(147,98),(146,125),(142,150),(134,163,1),(122,150),(110,132),(104,114),(96,104)]
inH=pin(HEAD)
FLUFF=[(238,252),(262,244),(290,246),(318,256),(340,268),(358,290),(362,312),(345,316),(322,312),(300,318),(276,320),(256,312),(242,296)]
FLANK=[(242,296),(256,312),(276,320),(300,318),(322,312),(345,316),(362,312),(372,336),(382,375),(390,415),(393,455),(380,480),
       (362,497),(330,499),(295,500),(266,494),(252,462),(243,420),(238,380),(237,340)]
UNDERT=[(368,470),(386,468),(398,480),(404,520),(407,560),(405,598),(397,616,1),(386,604),(378,585),(372,560),(367,530),(364,500)]
BELLY=[(170,434),(196,446),(226,450),(252,462),(266,494),(228,498),(210,494),(196,486),(184,462)]
PRIM=[(392,420),(400,392),(412,425),(428,456),(446,484),(466,516),(484,548),(500,580),(514,608),(523,632,1),(508,618),(494,604),
      (487,607),(479,620),(472,632,1),(458,623),(440,617),(422,620),(408,618),(406,560),(402,505),(396,470)]
WINGL=[(199,60),(199,90),(203,115),(209,140),(217,170),(227,200),(235,228),(240,252)]          # where the folded wing meets the breast
inFl,inFk,inU,inBe,inP=pin(FLUFF),pin(FLANK),pin(UNDERT),pin(BELLY),pin(PRIM)
def wingx(py):                                       # photo x of the wing's leading edge at height py
    for (x0,y0),(x1,y1) in zip(WINGL,WINGL[1:]):
        if y0<=py<=y1: return x0+(x1-x0)*(py-y0)/(y1-y0)
    return 240
def zone(x,y):
    px,py=ph(x,y)
    if not inB(x,y): return None
    if inU(x,y): return 'U'
    if inFl(x,y): return 'F'
    if inFk(x,y): return 'K'
    if inBe(x,y): return 'L'
    if inP(x,y): return 'P'
    if inH(x,y): return 'H'
    if px>wingx(py) and py<470: return 'W'
    return 'B'

# --- structure lines with white halos: the wing's leading edge, the fluffy flank, the undertail, the primaries
fline([(199,92),(203,115),(209,140),(217,170),(227,200),(235,228),(240,252)],W3,2.0)   # the hood's clean edge down the side of the neck, then the wing's
FL=[(240,296),(238,252),(262,244),(290,246),(318,256),(340,268),(358,290),(362,312)]
fline(FL,W3,2.0)
fline([(362,312),(372,336),(382,375),(390,415),(393,455),(386,470)],W3,2.2)
fline([(364,500),(368,470),(386,468),(398,480),(404,520),(407,560),(405,598),(397,616)],W3,2.0)
fline([(186,450),(212,452),(240,462)],W4,1.8)
for pts in (((400,392),(420,460),(452,530),(486,590),(510,622)),((397,430),(412,490),(440,560),(470,612),(480,628)),
            ((396,470),(404,520),(424,580),(452,620))):
    feather(list(pts))
for k,(a,b) in enumerate((((410,470),(500,600)),((420,452),(512,612)))):
    fline([a,((a[0]+b[0])/2+4,(a[1]+b[1])/2),b],W4,1.6)
for pts in (((300,230),(330,290),(352,330)),((330,214),(350,270),(366,318))):   # long tertial edges
    fline(list(pts),W4,1.6)
COV=[]  # wing coverts: rows of pale-edged feathers lying down and back over the folded wing
for pts,sz in ((((222,118),(250,126),(278,134),(302,148),(320,170)),13),(((226,158),(256,166),(286,176),(312,190),(332,212)),14),
               (((232,200),(262,208),(292,220),(318,236),(344,256)),15),(((236,236),(266,246)),15),
               (((352,262),(360,292),(370,320)),15),(((272,148),(298,168),(320,196),(338,228)),16)):
    COV.append((pts,sz))
gloss(((240,101),(256,109),(274,116),(296,129),(314,150)),3.0)                   # light on the shoulder
gloss(((97,60),(112,42),(132,31),(155,28)),3.0)                                  # and on the crown

# --- the face: eyes with their bare yellow rings (a white ring left in the dark hood), the cere and the hooked bill
EYE=(127,74); EYE2=(193,65)
eye_halo(EYE[0],EYE[1],9.1); eye_halo(EYE2[0],EYE2[1],5.4)
CERE=[(156,72),(162,65),(171,62),(179,64),(184,71),(183,77),(171,76),(160,78)]
BILL=[(160,78),(171,76),(183,77),(188,85),(187,96),(181,110,1),(177,102),(174,98,1),(175,94,1),(169,90),(163,84)]
pC=dense(TL(CERE)); pK=dense(TL(BILL)); halo_poly(pC,2.4); halo_poly(pK,2.4)
inC,inK=inside(pC),inside(pK)
for X in range(int(T((140,0))[0]),int(T((196,0))[0])):
    for Y in range(int(T((0,56))[1]),int(T((0,114))[1])):
        if inC(X,Y) or inK(X,Y): HALO.add((X,Y))

# --- tone: light from the upper left. Head darkest, the wing slate, the primaries near black, the breast pale
def tone(x,y):
    z=zone(x,y); px,py=ph(x,y)
    if z is None: return 0
    if z=='H':
        if 146<px<205 and py>88: return 0.3 if px<196 else 1.5            # pale throat under the bill
        if px<104 and py>100: return 0.6                                   # pale cheek patch
        if 104<=px<=147 and py>80: return 3.5                              # the moustache
        if px>197: return 3.4                                              # the far side of the face
        return min(3.5,2.9+0.7*((px-90)/110)+0.3*max(0,(py-60)/40))
    if z=='W':
        return min(3.1,2.0+0.7*(py-110)/300+0.9*max(0,px-wingx(py)-50)/100+0.9*max(0,(165-py)/75))
    if z=='P': return 3.2+0.3*(px>440)
    if z=='U': return 1.3+0.6*(px>392)
    if z=='K': return 0.8+1.1*(px-240)/150+0.6*(py-300)/200
    if z=='F': return 1.1*(px>326)+0.6*(py>300)
    if z=='L': return 3.1
    # breast: white on the lit left, half shade toward the wing, under the chin and low down
    t=max(0,(px-(wingx(min(py,252))-60))/50)*1.3*(0.2 if py<170 else 1)
    if py>370: t+=0.9*(py-370)/80
    return min(2.0,t)
def field(x,y):
    px,py=ph(x,y); z=zone(x,y)
    if z=='H':
        if 104<=px<=147 and py>80: return unit(0.1,1)
        return unit(px-172,py-90)                                          # head feathers lie back from the bill
    if z=='W': return unit(0.3+0.5*max(0,(190-py)/90),1)
    if z=='P': return unit(0.42,1)
    if z in ('U','K'): return unit(0.18,1)
    return unit(0.3*(px-165)/80,1)
# the breast marks, drawn first so the shading keeps clear of them: small dark drops high up, arrow bars lower down
r=random.Random(41)
def wave(px,py,ln,sag,w=W3):
    """A thin cross-bar (photo centre and length) in one gentle S-curve, bending with the body."""
    a=T((px-ln/2,py+r.uniform(-0.6,0.6))); m=T((px,py+sag)); b=T((px+ln/2,py+r.uniform(-0.6,0.6)))
    k=r.uniform(-0.35,0.35)*min(1,ln/12); c=((a[0]+m[0])/2,(a[1]+m[1])/2+k)
    d.path(f"M{a[0]:.0f} {a[1]:.0f}Q{c[0]:.0f} {c[1]:.0f} {m[0]:.0f} {m[1]:.0f}T{b[0]:.0f} {b[1]:.0f}",w)
    mark(qp(a[0],a[1],c[0],c[1],m[0],m[1],4)+[b],2.0)
def drop(px,py,ln):
    """A fine teardrop spot: pointed top, round bottom (canvas length ln)."""
    a=T((px,py)); d.path(f"M{a[0]:.0f} {a[1]:.0f}q-1.4 {ln*0.9:.1f} 0 {ln:.1f}q1.4 {-ln*0.1:.1f} 0 {-ln:.1f}",W3); mark([a,(a[0],a[1]+ln)],2.0)
# the throat and upper breast stay clean; fine spots start below them and turn into thin wavy bars lower down,
# in loose rows that rise toward the sides with the body's curve
py=196
while py<450:
    cx=150+(py-170)*0.22; hw=70
    px=98+(py-170)*0.24+r.uniform(0,12)
    while px<252:
        yy=py-6*((px-cx)/hw)**2+r.uniform(-2.5,2.5); c=T((px,yy))
        ok=zone(*c)=='B' and tone(*c)<1.5 and inB(*T((px-8,yy))) and inB(*T((px+8,yy))) and zone(*T((px,yy-7)))=='B'
        edge=min(1,max(0.5,1-abs(px-cx)/(hw*1.6)))
        p_skip=0.55 if py<225 else 0.3 if py<262 else 0.18
        if ok and r.random()>p_skip:
            if py<262: drop(px,yy,(r.uniform(2.6,4.2)+(py-196)/40)*edge*S/0.8)
            else: wave(px,yy,r.uniform(6,15)*edge,1+1.4*(px-cx)/hw, W2 if r.random()<0.25 and py>330 else W3)
        px+=r.uniform(11,20) if py<262 else r.uniform(14,24)
    py+=r.uniform(9,13) if py<262 else r.uniform(10,15)
# the bars on the fluffed flank feathers, the flank below it and the undertail
for py in range(262,312,14):
    px=252+r.uniform(0,10)
    while px<356:
        c=T((px,py))
        if zone(*c)=='F' and zone(*T((px+9,py)))=='F' and r.random()>0.35: wave(px,py,r.uniform(6,11),1)
        px+=r.uniform(18,28)
for py in range(330,496,11):
    px=246+r.uniform(0,14)
    while px<392:
        yy=py+r.uniform(-2,2); c=T((px,yy))
        if zone(*c)=='K' and zone(*T((px+8,yy)))=='K' and zone(*T((px-8,yy))) in ('K','B') and r.random()>0.12:
            wave(px,yy,r.uniform(9,17),2+1.5*(px-300)/90, W2 if r.random()<0.3 else W3)
        px+=r.uniform(15,24)
for py in range(484,606,11):
    c=T((386,py))
    if zone(*c)=='U': wave(387+r.uniform(-2,2),py,r.uniform(11,15) if py<590 else 9,3)
def covrow(pts, size, bulge=0.3):
    """One row of covert edges drawn over the shading: arcs bulging toward the feather tips."""
    c=dense(TL(pts),False,12); q=[c[0]]; acc=0
    for a_,b_ in zip(c,c[1:]):
        acc+=math.dist(a_,b_)
        if acc>=size: q.append(b_); acc=0
    out=""
    for a_,b_ in zip(q,q[1:]):
        tx,ty=b_[0]-a_[0],b_[1]-a_[1]; L=math.hypot(tx,ty) or 1; nx,ny=-ty/L,tx/L
        if ny<0: nx,ny=-nx,-ny
        cx_,cy_=a_[0]+tx/2+nx*L*bulge,a_[1]+ty/2+ny*L*bulge
        out+=f"M{a_[0]:.0f} {a_[1]:.0f}Q{cx_:.0f} {cy_:.0f} {b_[0]:.0f} {b_[1]:.0f}"; mark(qp(a_[0],a_[1],cx_,cy_,b_[0],b_[1]),1.3)
    d.path(out,W4)
for pts,sz in COV: covrow(list(pts),sz*S/0.8)
for zs,g,stp,st_,sd,hv in (('H',3.8,(2,4),4.5,51,1.9),('W',4.0,(3,6),5,52,2.75),('P',3.8,(4,8),6,53,2.5),('KUL',6.2,(2,5),6,54,2.6),('B',5.6,(2,4),6,55,3)):
    HEAVY=hv
    flow(lambda x,y,zs=zs: zone(x,y) in tuple(zs),field,tone,bbox(pB),sd,grid=g,st=st_,steps=stp)
cross(lambda x,y: zone(x,y) in ('H','P','L','W'),tone,bbox(pB),56)
thatch(lambda x,y: zone(x,y)=='F',lambda x,y: tone(x,y),bbox(dense(TL(FLUFF))),gap=3,deep=False,seed=58)

thatch(lambda x,y: zone(x,y)=='H',lambda x,y: tone(x,y)-0.2,bbox(dense(TL(HEAD))),gap=2.8,seed=55,deepw=W4)   # fine shade on the hood

pc([(96,104),(104,116),(111,133),(122,151),(133,164),(141,151),(146,126),(147,100)],W3)   # the moustache's clean teardrop edge
# face features on top of the shading
def deye(cx,cy,r):
    """A large, fully dark eye with one small catch-light, and the thin bare ring around it."""
    c=T((cx,cy)); rr=r*S
    disk=[(c[0]+rr*math.cos(k/10*math.pi),c[1]+rr*math.sin(k/10*math.pi)) for k in range(20)]; ins=inside(disk)
    cl=lambda x,y: ins(x,y) and math.hypot(x-(c[0]-rr*0.38),y-(c[1]-rr*0.38))>1.4
    for an in (45,135): thatch(cl,lambda x,y:3,bbox(disk),gap=1.1,ang=an,w=W3,deep=False,halo=False)
    d.circle(c[0],c[1],rr,W3)
deye(EYE[0],EYE[1],11); deye(EYE2[0],EYE2[1],7.2)
curve(TL(CERE),W3,True)
n=T((171,70)); d.path(f"M{n[0]-1.2:.1f} {n[1]-0.6:.1f}q1.4 1.6 2.6 0.4",W3)                       # the nostril, a small dark slit
thatch(inC,lambda x,y:0.6,bbox(pC),gap=2.4,deep=False,halo=False,seed=62)                       # the yellow cere, lightly toned
curve(TL(BILL),W2,True)
thatch(lambda x,y: inK(x,y) and x>T((165,0))[0]+(y-T((0,78))[1])*0.3,lambda x,y:2,bbox(pK),gap=1.7,deep=False,halo=False,seed=61)   # blue-grey bill, a highlight down its left side
fill_dark(dense(TL([(176,98),(185,95),(187,99),(181,110,1),(177,102)])),2,1.2)                   # the dark hooked tip
pc([(158,84),(165,91),(172,96)],W4)                                                             # the closed lower mandible at the gape

# --- the foot: yellow toes (left white, with scale rings) wrapped over the ledge's edge, hooked black talons
def toe(pts, wds):
    """A toe along photo points with canvas widths: one smooth outline that swells at each knuckle,
    scale rings across it, kept white (the toes are yellow) but for a thin shade down the right side."""
    c=TL(pts); L=[]; R=[]
    for i in range(len(c)):
        a=c[max(i-1,0)]; b=c[min(i+1,len(c)-1)]; tx,ty=b[0]-a[0],b[1]-a[1]; l=math.hypot(tx,ty) or 1; ux,uy=tx/l,ty/l
        w=wds[i]/2; L.append((c[i][0]-uy*w,c[i][1]+ux*w)); R.append((c[i][0]+uy*w,c[i][1]-ux*w))
        if i<len(c)-1:                                              # the narrower joint halfway to the next knuckle
            n=c[i+1]; mx,my=(c[i][0]+n[0])/2,(c[i][1]+n[1])/2; w2=(wds[i]+wds[i+1])/4*0.82
            L.append((mx-uy*w2,my+ux*w2)); R.append((mx+uy*w2,my-ux*w2))
    e=c[-1]; p=c[-2]; tip=(e[0]+(e[0]-p[0])*0.35,e[1]+(e[1]-p[1])*0.35)
    ol=L+[tip]+R[::-1]; curve(ol,W2,True); P=dense(ol); occ(P)
    for i in range(1,len(L)-1,2):
        d.path(f"M{L[i][0]:.0f} {L[i][1]:.0f}Q{(L[i][0]+R[i][0])/2+1:.0f} {(L[i][1]+R[i][1])/2+2.5:.0f} {R[i][0]:.0f} {R[i][1]:.0f}",W4)
    ins=inside(P); thatch(lambda x,y: ins(x,y) and min(math.dist((x,y),q) for q in R)<3.2,lambda x,y:2,bbox(P),gap=2.2,deep=False,halo=False,seed=71)
def talon(base, mid, tip, wd):
    """A hooked black talon: a crescent of strokes from the toe tip, solid dark."""
    b=T(base); m=T(mid); t=T(tip); nx,ny=(m[1]-b[1]),-(m[0]-b[0]); L=math.hypot(nx,ny) or 1; nx,ny=nx/L*wd/2,ny/L*wd/2
    P=qp(b[0]+nx,b[1]+ny,m[0]+nx*0.8,m[1]+ny*0.8,t[0],t[1],8)+qp(t[0],t[1],m[0]-nx*0.3,m[1]-ny*0.3,b[0]-nx,b[1]-ny,8)
    occ(P); curve(P,W3,True)
    for k in (-0.55,0,0.55):
        d.path(f"M{b[0]+nx*k:.1f} {b[1]+ny*k:.1f}Q{m[0]+nx*(0.25+k*0.5):.1f} {m[1]+ny*(0.25+k*0.5):.1f} {t[0]:.1f} {t[1]:.1f}",W2)
def P_(x,y): return ((x-OX)/S,(y-OY)/S)
# two feet on the cornice: the toes reach forward over the top, the talons hook over the front edge
for fx in (340,398):                        # two feet: three toes each, splayed forward over the top
    for dx,sp in ((-8,-0.5),(0,0),(8,0.5)):
        x0=fx+dx
        talon(P_(x0+sp*9,YF-1),P_(x0+sp*10,YF+4),P_(x0+sp*10-2,YF+8),3.4)
        toe([P_(fx+dx*0.5,447),P_(x0+sp*4,457),P_(x0+sp*9,YF-3)],[9.5,8.5,8])
save(d,"new-york-peregrine-falcon",QUIZ)
