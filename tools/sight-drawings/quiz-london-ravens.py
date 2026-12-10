from lib import *
# Reference photo: File:Jubilee and Munin, Ravens, Tower of London 2016-04-30.jpg by Colin (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Jubilee_and_Munin,_Ravens,_Tower_of_London_2016-04-30.jpg
# Quiz picture for london-q09 (Story 5.2, D1/D3): the ravens of the Tower of London. Two ravens perch side by side
# on a black iron railing; behind them the White Tower's lead onion dome with its weather vane, and stone walls.
# Traced from the square photo, scaled 0.56 into the 4:3 frame (photo x,y -> 0.56x+60, 0.56y-38), so the birds fill
# about 80 % of a tight fit, then scaled to 89 % about the bottom centre (variant B, chosen by Christian 2026-12-10) to make room for a larger turret. Left raven: facing us, head turned right, bill wide open. Right raven: head turned
# toward it, its far wing half raised, tail sticking out to the right. The birds are shaded with short curved strokes
# that follow the feathers (back from the bill on the head, down and round the breast, along the wings and tail),
# denser toward the lower right, with near-black crosshatching only in the deepest shadows and white highlight
# edges on the heads, shoulders and wing tops (light from the upper left). Heavy dark bills with a white ridge,
# bristles over their base, lance-shaped throat hackles, eyes with a catch-light, scaly toes gripping the bar.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(5)
S,OX,OY=0.56,60,-38
def T(p): return (S*p[0]+OX,S*p[1]+OY)+tuple(p[2:])
def TL(pts): return [T(p) for p in pts]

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
def rail_top(px): return 1080-0.028*px             # top of the railing bar, photo coordinates
def ph(x,y): return ((x-OX)/S,(y-OY)/S)             # canvas back to photo coordinates (for the tone fields)
def free(x,y): return (int(x),int(y)) not in HALO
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
                    outs[W3 if t0>2.0+r.uniform(-0.2,0.2) else W4].append(seg)
            x+=grid
        y+=grid
    for w_,o in outs.items():
        if o: d.path("".join(o),w_)
def cross(clip, tone, box, seed):
    """Near-black crosshatching for the deepest shadows only (tone above 2.8): 45 and 135 degrees."""
    thatch(lambda x,y: clip(x,y), lambda x,y: 2 if tone(x,y)>2.6 else 0, box, gap=3.4, ang=135, seed=seed, deep=False)
    thatch(lambda x,y: clip(x,y), lambda x,y: 2 if tone(x,y)>3.05 else 0, box, gap=3.4, seed=seed+1, deep=False)
def unit(x,y): L=math.hypot(x,y) or 1; return (x/L,y/L)
def lancets(spec, seed, w=W4):
    """Throat hackles: lance-shaped pointed feathers hanging down, drawn as outlines with white insides.
    spec: photo (x,y) of each feather's root; length and lean vary."""
    r=random.Random(seed); out=[]
    for x,y,ln in spec:
        x0,y0=T((x,y)); l=ln*r.uniform(0.8,1.2); lean=r.uniform(-0.4,0.1)*l; hw=r.uniform(3,4.2)
        tx,ty=x0+lean,y0+l
        e1=qp(x0-hw,y0,x0-hw*0.9+lean*0.45,y0+l*0.6,tx,ty); e2=qp(x0+hw,y0,x0+hw*0.9+lean*0.55,y0+l*0.55,tx,ty)
        poly=e1+e2[::-1]; ins=inside(poly)
        for X in range(int(x0-hw-3),int(x0+hw+abs(lean)+4)):
            for Y in range(int(y0-2),int(ty+3)):
                if ins(X+0.5,Y+0.5): HALO.add((X,Y))
        mark(poly,1.3)
        out.append(f"M{x0-hw:.0f} {y0:.0f}Q{x0-hw*0.9+lean*0.45:.0f} {y0+l*0.6:.0f} {tx:.0f} {ty:.0f}Q{x0+hw*0.9+lean*0.55:.0f} {y0+l*0.55:.0f} {x0+hw:.0f} {y0:.0f}")
        out.append(f"M{x0+lean*0.3:.0f} {y0+l*0.35:.0f}l{lean*0.4:.0f} {l*0.4:.0f}")     # shaft
    d.path("".join(out),w)
def bristles(x0,y0,x1,y1,n,dirx,diry,seed):
    """Nasal bristles over the bill's base: dense short strokes pointing toward the tip (photo box)."""
    r=random.Random(seed); out=[]
    for _ in range(n):
        x,y=T((r.uniform(x0,x1),r.uniform(y0,y1))); l=r.uniform(5,9)
        out.append(f"M{x:.0f} {y:.0f}l{dirx*l+r.uniform(-1,1):.0f} {diry*l+r.uniform(-1,1):.0f}")
    d.path("".join(out),W4)
def bill(pts, ridge, seed, dark=2.4):
    """A heavy raven bill: outline, dark fill, and a white highlight along its ridge (photo points)."""
    p=dense(TL(pts)); occ(p); curve(TL(pts),W2,True)
    rp_=dense(TL(ridge),False,8); band=set()
    for (xa,ya),(xb,yb) in zip(rp_,rp_[1:]):
        for j in range(4):
            x=xa+(xb-xa)*j/4; y=ya+(yb-ya)*j/4
            for dx in range(-3,4):
                for dy in range(-3,4):
                    if dx*dx+dy*dy<=4: band.add((int(x+dx),int(y+dy)))
    ins=inside(p)
    thatch(lambda x,y: ins(x,y) and (int(x),int(y)) not in band, lambda x,y: dark, bbox(p), gap=2.2, seed=seed, deep=True, halo=False)
    return p
def halo_poly(p, r=2.5): mark(p+p[:1], r)

# ================= BACK: sky, the White Tower turret, the walls left and right =================
d.layer='back'
def cumulus(x, y, w, h, seed):
    """A cloud seen as its sunlit top edge: a chain of rounded heaps, the flat base only hinted."""
    r=random.Random(seed); n=max(3,int(w/26)); out=f"M{x:.0f} {y:.0f}"; px=x
    for i in range(n):
        nx_=x+w*(i+1)/n; t=(i+0.5)/n; hh=h*(0.5+0.5*math.sin(math.pi*t))*r.uniform(0.75,1.1)
        out+=f"C{px:.0f} {y-hh:.0f} {nx_:.0f} {y-hh:.0f} {nx_:.0f} {y-hh*0.25 if i<n-1 else y:.0f}"; px=nx_
    d.path(out,W4); d.path(f"M{x+w*0.15:.0f} {y+1:.0f}h{w*0.3:.0f}M{x+w*0.55:.0f} {y+1:.0f}h{w*0.2:.0f}",W4)
cumulus(450,64,100,20,1); cumulus(600,40,80,16,2)
cumulus(560,206,130,30,4)
d.bird(500,100,0.9); d.bird(526,88,0.7); d.bird(262,74,0.7)

# --- the turret: lead roof over the stone tower, the onion dome with ribs, ball, rod and vane.
# Traced like the rest and drawn 25 % larger about the vane's tip, which stays just below the top edge.
import re
KS,KX,KY,DY=1.25,391,9,-4
_CMD={'M':2,'L':2,'T':2,'H':1,'V':1,'C':6,'S':4,'Q':4,'A':7}
def xf(path):
    """Scale an SVG path about (KX,KY): absolute coordinates move, relative ones and radii only scale."""
    out=[]; toks=re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?",path); i=0; cmd=None
    while i<len(toks):
        if toks[i].isalpha(): cmd=toks[i]; out.append(cmd); i+=1; continue
        U=cmd.upper(); n=_CMD[U]; v=[float(t) for t in toks[i:i+n]]; i+=n; ab=cmd.isupper()
        if U=='A': v=[v[0]*KS,v[1]*KS,v[2],v[3],v[4]]+([KX+(v[5]-KX)*KS,KY+(v[6]-KY)*KS] if ab else [v[5]*KS,v[6]*KS])
        if U=='A' and ab: v[6]+=DY
        elif U=='H': v=[KX+(v[0]-KX)*KS if ab else v[0]*KS]
        elif U=='V': v=[KY+(v[0]-KY)*KS+DY if ab else v[0]*KS]
        else: v=[(KX+(c-KX)*KS if j%2==0 else KY+(c-KY)*KS+DY) if ab else c*KS for j,c in enumerate(v)]
        out.append(" ".join(f"{c:.0f}" for c in v))
    return "".join(o if o.isalpha() else (" "+o if k and not out[k-1].isalpha() else o) for k,o in enumerate(out))
_path,_occl=d.path,d.occlude
d.path=lambda p_,w=W2: _path(xf(p_),w)
d.occlude=lambda p_: _occl(xf(p_))
cx=591
pc([(490,452),(600,438),(715,470)],W2); pc([(494,466),(600,452),(712,484)],W3)   # the lead roof's eave
ev=inside(TL([(490,452),(600,438),(715,470),(712,484),(600,452),(494,466)]))
thatch(ev,lambda x,y: 1 if x<T((600,0))[0] else 2,(T((488,0))[0],T((0,436))[1],T((716,0))[0],T((0,486))[1]),gap=2.6,deep=False,seed=3)
# the tower wall below, seen between the two heads: courses, a round-headed window, shade on its right
wall=inside(TL([(540,480),(700,486),(700,760),(540,760)]))
for y in (520,566,612,690): pc([(546,y),(598,y-1)],W4)
for y in (543,589,650): pc([(570,y),(570,y+23)],W4)
p=T((574,640)); d.arch(p[0]-5,p[1],10,26,W3)
thatch(lambda x,y: True,lambda x,y:2.4,(p[0]-4,p[1]-21,p[0]+5,p[1]),gap=2.2,deep=False)
DOME=[(586,292),(580,315),(572,343),(554,371),(530,392),(512,410),(504,427),(502,440,1),(680,440,1),(680,427),
      (673,410),(660,392),(635,371),(614,346),(603,315),(597,292)]
pD=shape(DOME,W2)
pc([(498,440),(684,440)],W3)
for x0 in (520,546,572,610,636,662):                                # the lead ribs, converging on the neck
    pc([(cx+(x0-cx)*0.1,298),(cx+(x0-cx)*0.45,345),(cx+(x0-cx)*0.85,395),(x0,439)],W4)
inD=inside(pD)
thatch(inD,lambda x,y: 1 if x<T((600,0))[0] else (1.6 if x<T((640,0))[0] else 2.6),bbox(pD),gap=2.6,deep=True,seed=4)
dc=T((591,264)); d.path(f"M{dc[0]-11:.0f} {dc[1]:.0f}a11 9 0 1 0 22 0a11 9 0 1 0 -22 0",W2)   # ball
thatch(lambda x,y: math.hypot((x-dc[0])/11,(y-dc[1])/9)<0.95 and x+y>dc[0]+dc[1]-2,lambda x,y:2,(dc[0]-12,dc[1]-10,dc[0]+12,dc[1]+10),gap=2.2,deep=False)
pc([(584,278),(582,293)],W3); pc([(598,278),(600,293)],W3)
rt=T((591,85)); rb=T((591,248)); d.line(rt[0],rt[1],rb[0],rb[1],W3)
a1=T((560,191)); a2=T((628,191)); d.line(a1[0],a1[1],a2[0],a2[1],W3)
b1=T((572,165)); b2=T((612,165)); d.line(b1[0],b1[1],b2[0],b2[1],W4)
d.path(f"M{a2[0]:.0f} {a2[1]:.0f}l-5 -3m5 3l-5 3",W4)
vt=T((591,100)); d.path(f"M{vt[0]:.0f} {vt[1]:.0f}h16l-4 5l4 5h-16",W3)    # banner vane
d.path,d.occlude=_path,_occl

# --- left: a round tower and the stone block in front of it, mostly left light
d.path("M137 0V96",W2); d.path("M0 4Q70 10 137 2",W3)                # the round tower, cropped by the frame
for y in (30,58): d.path(f"M0 {y+5}Q70 {y+11} 137 {y}",W4)
d.arch(78,64,10,24,W3); thatch(lambda x,y: True,lambda x,y:2.4,(79,45,87,64),gap=2.2,deep=False)
thatch(lambda x,y: y<x*0.94+30,lambda x,y:1.2,(116,0,137,100),gap=3.6,deep=False,seed=5)   # its shaded right side
ROOF=[(0,30),(215,193),(203,200),(0,52)]                                # the block's lead roof, sloping to the right
d.path("M0 30L215 193L203 200L0 52",W2)
thatch(inside(ROOF),lambda x,y:1.2,(0,28,216,201),gap=3.4,deep=False,seed=6)
d.path("M203 200V262",W2)
thatch(lambda x,y: True,lambda x,y:1.2,(190,197,203,262),gap=3,deep=False,seed=8)
d.path("M0 254L180 321",W2); d.path("M0 264L170 327",W3)              # string course
thatch(lambda x,y: y>x*0.37+266 and y<x*0.37+276,lambda x,y:1.2,(0,262,180,345),gap=3,deep=False,seed=9)
def courses(rows, seed):
    """A few clear ashlar courses: a joint line with broken ends and two or three vertical joints."""
    r=random.Random(seed); out=[]
    for x0,x1,y,sl in rows:
        x=x0
        while x<x1:
            ln=r.uniform(26,46); xe=min(x+ln,x1)
            out.append(f"M{x+2:.0f} {y+sl*x:.0f}L{xe-2:.0f} {y+sl*xe:.0f}")
            if xe<x1 and r.random()<0.8: out.append(f"M{xe:.0f} {y+sl*xe+2:.0f}v11")
            x=xe+r.uniform(4,14)
    d.path("".join(out),W4)
courses([(20,120,98,0),(10,150,206,0),(40,190,226,0),(10,90,300,0.03),(30,130,360,0.03),(20,110,440,0.03)],11)
# lower White Tower in the gap between the birds' bodies
courses([(336,410,494,0),(332,420,520,0)],12)

# --- right: the edge of the next building, reduced to a quiet strip with quoins
d.path("M716 98H800M716 98V111H800M724 111V600",W2); d.path("M736 111V600",W3)
thatch(lambda x,y: True,lambda x,y:1.2,(724,111,736,600),gap=4.2,deep=False,seed=10)
thatch(lambda x,y: True,lambda x,y:2,(716,111,800,121),gap=2.6,deep=False,seed=11)
courses([(742,800,170,0),(748,800,236,0),(740,800,318,0),(752,800,402,0),(744,800,470,0)],14)
thatch(lambda x,y: x<760,lambda x,y:0.6,(736,121,760,600),gap=3.6,deep=False,seed=15)

# ================= the left raven =================
KS,KX,KY,DY=0.89,400,600,0                       # variant B: birds and railing at 89 % about the bottom centre
d.path=lambda p_,w=W2: _path(xf(p_),w)
d.occlude=lambda p_: _occl(xf(p_))
d.new_layer('ravenA')
A_OUT=[(392,440),(418,436),(444,439),(483,451),(516,471),(535,492),(542,512),(543,537),(540,570),(535,602),(529,635),
       (527,667),(530,700),(538,740),(544,790),(545,840),(538,882),(524,916),(504,930),(494,960),(492,1000),(488,1036),
       (476,1046,1),(468,1032),(458,1048,1),(446,1030),(434,1046,1),(422,1030),(410,1044,1),(398,1030),(384,1036,1),
       (372,1018),(356,1026,1),(340,1014),(322,1024,1),(306,1008),(290,1016,1),(276,1004),(258,1012,1),(240,1002),
       (222,1014,1),(206,998),(188,1004,1),(170,996),(152,1004,1),(132,994),(114,1014,1),(104,990),(94,956,1),(100,936),
       (110,912),(122,884),(134,846,1),(118,830),(108,808),(105,770),(108,738),(116,712),(132,690),(156,668),(198,642),
       (232,622),(262,594),(280,575),(288,540),(298,511),(314,485),(340,459),(366,446)]
pA=shape(A_OUT,W2); accent(pA,W1)
inA=inside(pA)
WA=[(105,700),(132,688),(156,668),(198,642),(236,630),(214,668),(206,720),(204,780),(198,820),(160,836),(134,846),(110,826),(105,770)]
wA=inside(dense(TL(WA)))
UA=[(428,516),(446,507),(466,504),(482,506),(496,510),(506,516),(513,526),(516,540),(514,555),(509,567),(500,577,1),
    (503,560),(500,546),(493,535),(483,528),(469,524),(453,522),(438,524)]
LA=[(403,536),(416,532),(426,551),(433,574),(437,600),(437,624),(434,643,1),(428,630),(421,608),(414,585),(408,563),(404,548)]
MOUTH=[(436,527),(455,523),(470,525),(484,529),(494,537),(500,548),(503,562),(500,578),(488,592),(474,606),(460,620),(446,632),(436,640),(436,600),(428,552)]
pM=dense(TL(MOUTH))
halo_poly(dense(TL(UA)),2.6); halo_poly(dense(TL(LA)),2.6); halo_poly(pM,2)
# structure lines (each keeps a white halo), then the highlights, then the form shading
fline([(236,630),(214,668),(206,720),(204,780),(198,820)],W3,2.2)                    # front edge of the folded near wing
fline([(110,826),(134,846),(160,836),(198,820)],W3,2.2)                              # lower edge of its rounded lobe
fline([(198,820),(188,880),(176,940),(166,1000)],W3,2.2)                             # inner edge of the flight feathers
for off,sz in ((16,12),(36,12),(58,11)):                                            # covert rows following the shoulder
    coverts([(116+off*0.9,720+off*0.35),(134+off*0.6,694+off*0.6),(162+off*0.3,672+off*0.8),(204-off*0.2,652+off*0.9)],sz)
for x0,y0,x1,y1 in ((186,850,162,992),(170,852,142,982),(154,852,124,962),(140,850,108,934)):   # flight feathers
    feather([(x0,y0),(x0-(x0-x1)*0.45,y0+(y1-y0)*0.5),(x1,y1)])
fline([(482,700),(488,780),(492,860),(502,922)],W3,2.2)                              # far wing, on the right
feather([(500,760),(512,840),(522,904)])
r_=random.Random(21)
lancets([(x,y,r_.uniform(15,23)) for x,y in ((346,612),(362,644),(380,668),(404,686),(432,694),(462,690),(492,676),(516,650),
         (526,620),(392,640),(476,650),(330,580),(310,600),(504,710),(420,716),(360,700))],22)
eye_halo(431,488,12)
for yy,sz in ((880,15),(930,14),(978,13)):                                          # the belly's feathers lie in layers
    coverts([(214,yy+12),(270,yy),(330,yy-4),(400,yy),(470,yy+14)],sz,0.5)
for g,rr in ((((300,525),(312,494),(336,464),(370,446),(410,440)),4),(((236,634),(190,652),(150,674),(122,700),(110,740)),4),
          (((214,680),(208,740)),3),(((120,760),(118,800)),3),(((520,490),(534,520),(537,560)),3),(((270,640),(250,700),(240,760)),3)):
    gloss(g,rr)
def fieldA(x,y):
    px,py=ph(x,y)
    if py<565: return unit(px-450,py-520)                              # head feathers lie back from the bill
    if wA(x,y): return unit(-0.45,1)
    if px<200 and py>820: return unit(-0.3,1)
    return unit((0.9+max(0,py-860)/120)*(px-330)/200,1)                # breast and belly: down, rounding outward lower down
def toneA(x,y):
    """Light from the upper left: darker toward the lower right; the wing in its own tone."""
    px,py=ph(x,y)
    if px>484 and py>690: return 3.3                                   # far wing, in shade
    if wA(x,y): return 2.2+1.0*max(0,(py-690)/140)+(0.4 if px>185 else 0)
    if px<200 and py>820: return 2.5+(py-830)/200                     # flight feathers
    if py<570 and math.dist((px,py),(440,522))<40: return 0           # bristles and bill: no feather strokes
    if py<600: return max(2.4,min(3.4,2.8+1.0*(px-400)/140))          # head: the darkest part, glossy only at the back edge
    t=2.3+1.1*(0.55*(px-360)/180+0.85*(py-640)/260)
    return max(1.8,min(3.4,t))
flow(inA,fieldA,lambda x,y: toneA(x,y)-max(0,(590-ph(x,y)[1])/12),bbox(pA),12,steps_at=lambda x,y: (2,3) if ph(x,y)[1]>870 else (3,6))
cross(inA,toneA,bbox(pA),13)
thatch(inA,lambda x,y: toneA(x,y)-max(0,(ph(x,y)[1]-550)/14),bbox(dense(TL([p for p in A_OUT if p[1]<620]))),gap=2.8,seed=17,deepw=W3)   # the head: fine 45-degree shade fading into the plumage            # the head: fine 45-degree shade

# bill and mouth: the left bird calls with its bill wide open
occ(pM); curve(TL(MOUTH),W3,True)
fill_dark(pM,3,1.5)                                                     # the open mouth, black inside
mark(dense(TL([(462,556),(468,572),(466,590)]),False,6),2.2); d.path("M{:.0f} {:.0f}q5 6 2 15".format(*T((464,556))),W3)              # tongue
bill(UA,[(446,510),(470,508),(492,513),(506,524),(511,540)],14,1.4)   # the open bills catch the light, as in the photo
bill(LA,[(408,542),(414,566),(422,592)],15,1.4)
bristles(404,500,446,518,26,0.95,0.25,16)
eye(431,488,12)

# ================= the right raven (in front: a white gap where it meets the left one) =================
d.new_layer('ravenB')
B_OUT=[(598,515),(610,500),(650,490),(700,488),(750,495),(790,515),(812,545),(818,578),(822,594),(842,582),(870,574),
       (902,575),(937,588),(962,613),(974,634,1),(970,645),(984,666,1),(980,680),(990,702,1),(985,714),(993,732,1),
       (985,744),(978,760,1),(992,776,1),(972,790),(984,822),(990,846),
       (1004,862),(1050,866),(1098,884),(1134,902),(1172,926,1),(1136,936),(1094,928),(1050,914),(1030,906),(1016,912,1),
       (1004,926),(1020,964,1),(1004,958),(1010,1012,1),(988,980),(970,1016,1),(956,990),(946,1012,1),(930,984),
       (906,1008,1),(890,996),(870,1010,1),(850,994),(828,1012,1),(810,992),(790,1010,1),(770,1000),(748,1016,1),
       (728,1002),(706,1022,1),(688,1008),(668,1032,1),(650,1018),(640,990),(634,950),(632,928,1),(602,926),(576,914),
       (558,890),(548,850),(545,800),(549,760),(562,726),(578,706),(584,684),(590,664),(588,650),(574,648,1),
       (576,628),(582,608),(590,590),(598,570),(597,545)]
pB=shape(B_OUT,W2); accent(pB,W1)
inB=inside(pB)
WB=[(822,594),(842,582),(870,574),(902,575),(937,588),(962,613),(974,634),(984,666),(990,702),(993,732),(978,760),(940,744),
    (900,716),(868,680),(846,640),(830,612)]
wB=inside(dense(TL(WB)))
UB=[(690,562),(660,554),(632,551),(612,556),(600,568),(590,586),(582,604),(576,624),(573,650,1),(584,634),(597,618),
    (616,605),(640,596),(664,590),(690,586)]
LB=[(690,588),(664,592),(640,598),(616,608),(597,621),(584,637,1),(596,645),(620,638),(650,628),(690,616)]
halo_poly(dense(TL(UB)),2.6); halo_poly(dense(TL(LB)),2.6)
fline([(826,604),(846,640),(868,680),(900,716),(940,742),(978,758)],W3,2.2)           # lower edge of the raised wing
for off,sz in ((12,15),(30,14)):                                                    # covert rows behind the leading edge
    coverts([(836,594+off),(870,586+off),(904,588+off*0.95),(936,600+off*0.8),(958,622+off*0.55)],sz,0.4)
fline([(836,640),(870,650),(906,646),(936,636),(962,630)],W3,2)                       # end of the coverts
for (bx,by),(tx_,ty_) in (((852,660),(976,758)),((874,656),(992,732)),((898,652),(990,702)),((922,646),(984,668)),((944,640),(974,636))):
    feather([(bx,by),((bx+tx_)/2+2,(by+ty_)/2+5),(tx_-4,ty_-2)])                   # flight feathers fanning to separate tips
fline([(606,740),(598,800),(596,860),(612,912)],W3,2.2)                              # the folded near wing
feather([(580,800),(578,860),(590,912)]); feather([(592,820),(590,870),(600,918)])
feather([(1004,876),(1060,888),(1110,902),(1160,922)]); feather([(1016,896),(1076,910),(1132,930)])   # tail feathers
r_=random.Random(41)
lancets([(x,y,r_.uniform(15,23)) for x,y in ((590,668),(604,700),(624,724),(650,738),(680,744),(712,740),(742,728),(770,706),
         (790,680),(640,690),(700,704),(616,664),(752,690),(664,764),(726,764),(980,770),(978,806))],42)
eye_halo(700,565,12)
for yy,sz in ((880,15),(930,14),(978,13)):
    coverts([(640,yy+14),(720,yy),(800,yy-4),(880,yy+2),(950,yy+16)],sz,0.5)
for g,rr in ((((604,520),(630,500),(680,490),(730,494),(770,506)),4),(((840,590),(876,580),(916,584),(948,602),(968,626)),4),
          (((1010,868),(1070,878),(1130,898)),3),(((562,740),(552,800),(554,860)),3),(((640,780),(626,840)),3)):
    gloss(g,rr)
def fieldB(x,y):
    px,py=ph(x,y)
    if wB(x,y): return unit(0.6,0.8) if py>650 else unit(0.85,0.5)
    if px>995: return unit(1,0.4)                                       # tail
    if py<640: return unit(px-640,py-580)                              # head feathers lie back from the bill
    if px<606 and py>720: return unit(0.05,1)
    return unit((0.85+max(0,py-860)/120)*(px-780)/220,1)
def toneB(x,y):
    px,py=ph(x,y)
    if wB(x,y): return 1.9 if py<634+(px-836)*-0.08 else 2.6+0.8*max(0,(py-660)/90)   # raised wing: lit coverts, dark flight feathers
    if px<606 and py>740: return 3.0                                   # near wing, in shade
    if px>1000: return 2.6                                             # tail
    if px>820 and py<830: return 3.3                                   # under the raised wing
    if py<640 and math.dist((px,py),(650,585))<48: return 0
    if py<670: return max(2.4,min(3.4,2.8+1.0*(px-700)/120))
    t=2.3+1.1*(0.55*(px-660)/200+0.85*(py-640)/260)
    return max(1.8,min(3.4,t))
flow(lambda x,y: inB(x,y) and not wB(x,y),fieldB,lambda x,y: toneB(x,y)-max(0,(660-ph(x,y)[1])/12),bbox(pB),46,steps_at=lambda x,y: (2,3) if ph(x,y)[1]>870 else (3,6))
cross(lambda x,y: inB(x,y) and not wB(x,y),toneB,bbox(pB),47)
pWB=dense(TL(WB)); thatch(lambda x,y: wB(x,y) and inB(x,y),toneB,bbox(pWB),gap=2.8,seed=53)   # the raised wing: lit coverts, dark flight feathers
thatch(lambda x,y: inB(x,y) and not wB(x,y),lambda x,y: toneB(x,y)-max(0,(ph(x,y)[1]-620)/14),bbox(dense(TL([p for p in B_OUT if p[1]<690]))),gap=2.8,seed=52,deepw=W3)

bill(UB,[(668,556),(640,555),(616,560),(602,572),(591,590),(583,610)],48)
bill(LB,[(600,640),(624,634),(652,626)],49,2.8)
bristles(612,552,684,590,34,-0.9,0.35,50)
eye(700,565,12)

# ================= the railing (a solid black iron bar), then the feet gripping it =================
d.new_layer('rail')
def rp(px,dy=0): return T((px,rail_top(px)+dy))
top=[rp(x) for x in (-420,1700)]; hl=[rp(x,10) for x in (-420,1700)]; bot=[rp(x,46) for x in (-420,1700)]
d.line(*top[0],*top[1],W1); d.line(*bot[0],*bot[1],W1); d.line(*hl[0],*hl[1],W4)
RAIL=[top[0],top[1],bot[1],bot[0]]; occ(RAIL)
yat=lambda pts,x: pts[0][1]+(pts[1][1]-pts[0][1])*(x-pts[0][0])/(pts[1][0]-pts[0][0])
inBar=lambda x,y: yat(hl,x)+2<y<yat(bot,x)
thatch(inBar,lambda x,y: 2 if y>yat(hl,x)+5 else 0.6,(0,520,800,600),gap=3.4,w=W3,seed=50,deep=False)   # black iron: the top stays light
thatch(lambda x,y: yat(bot,x)-7<y<yat(bot,x),lambda x,y:2,(0,520,800,600),gap=3,ang=135,seed=51,deep=False)   # underside
for x0,x1 in ((140,210),(415,485),(705,775),(1020,1090)):              # posts down to the frame
    a=rp(x0,46); b=rp(x1,46)
    d.path(f"M{a[0]:.0f} {a[1]:.0f}V600M{b[0]:.0f} {b[1]:.0f}V600",W2)
    thatch(lambda x,y: True,lambda x,y: 2 if x>a[0]+(b[0]-a[0])*0.3 else 1,(a[0],a[1],b[0],600),gap=3,w=W3,deep=False,seed=int(x0))

d.new_layer('feet')
def toe(pts, wd, claw):
    """One scaly toe along photo points, ending in a hooked claw: outline, scale rings, dark claw."""
    c=TL(pts); L=[]; R=[]
    for i,(x,y) in enumerate(c):
        a=c[max(i-1,0)]; b=c[min(i+1,len(c)-1)]; tx,ty=b[0]-a[0],b[1]-a[1]; l=math.hypot(tx,ty) or 1
        w=wd*(1-0.3*i/(len(c)-1)); L.append((x-ty/l*w/2,y+tx/l*w/2)); R.append((x+ty/l*w/2,y-tx/l*w/2))
    tip=T(claw); ol=L+[(tip[0],tip[1],1)]+list(reversed(R))
    curve(ol,W2,True); p=dense(ol); occ(p)
    n=len(c)
    for i in range(1,n-1):
        for f_ in (0.0,):
            if i+f_<n-1:
                j=int(i+f_); t=f_
                lx=L[j][0]+(L[j+1][0]-L[j][0])*t; ly=L[j][1]+(L[j+1][1]-L[j][1])*t; rx=R[j][0]+(R[j+1][0]-R[j][0])*t; ry=R[j][1]+(R[j+1][1]-R[j][1])*t
                d.path(f"M{lx:.0f} {ly:.0f}Q{(lx+rx)/2+2:.0f} {(ly+ry)/2+2:.0f} {rx:.0f} {ry:.0f}",W4)
    ins=inside(p); thatch(ins,lambda x,y: 1.4 if math.dist((x,y),tip)>wd*1.4 else 3,bbox(p),gap=2,deep=True,halo=False)
def tarsus(a,b,wd):
    a=T(a); b=T(b); tx,ty=b[0]-a[0],b[1]-a[1]; l=math.hypot(tx,ty); nx,ny=-ty/l*wd/2,tx/l*wd/2
    p=[(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)]
    d.path(f"M{p[0][0]:.0f} {p[0][1]:.0f}L{p[1][0]:.0f} {p[1][1]:.0f}M{p[3][0]:.0f} {p[3][1]:.0f}L{p[2][0]:.0f} {p[2][1]:.0f}",W2); occ(p)
    for k in range(1,7):
        t=k/7; d.line(p[0][0]+(p[1][0]-p[0][0])*t,p[0][1]+(p[1][1]-p[0][1])*t,p[3][0]+(p[2][0]-p[3][0])*t,p[3][1]+(p[2][1]-p[3][1])*t,W4)
    thatch(inside(p),lambda x,y:1.6,bbox(p),gap=2.2,deep=False,halo=False)
# left raven, near foot: the long leg slants down to the bar; the toes wrap over its front
tarsus((188,990),(138,1058),12)
toe([(138,1064),(110,1072),(80,1082),(58,1092)],12,(42,1110))
toe([(132,1068),(112,1086),(94,1104),(82,1124)],12,(72,1146))
toe([(144,1068),(136,1084),(128,1098)],11,(118,1116))
toe([(148,1064),(162,1070),(174,1074)],9,(190,1080))
# left raven, far foot
tarsus((400,1034),(392,1062),12)
toe([(390,1066),(372,1074),(354,1084)],11,(336,1102))
toe([(394,1068),(384,1084),(374,1096)],11,(366,1112))
toe([(400,1066),(416,1070),(428,1072)],9,(444,1078))
# right raven, left foot: the toes reach forward along the bar and over its edge
tarsus((668,1030),(656,1056),12)
toe([(654,1060),(630,1062),(606,1064),(588,1068)],11,(566,1080))
toe([(652,1064),(636,1076),(622,1088)],11,(612,1104))
toe([(662,1062),(678,1062),(690,1062)],9,(706,1066))
# right raven, right foot
tarsus((902,1008),(896,1046),12)
toe([(894,1050),(878,1054),(866,1062)],11,(856,1078))
toe([(896,1054),(888,1070),(882,1082)],11,(878,1102))
toe([(902,1050),(924,1048),(944,1050)],9,(964,1056))

d.path,d.occlude=_path,_occl
save(d,"london-ravens",QUIZ)
