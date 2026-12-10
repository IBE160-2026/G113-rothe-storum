from lib import *
# Reference photo: File:Nyctereutes procyonoides viverrinus - juvenile - Miyajima, Japan - 20071002-03.jpg by Micha L. Rieser (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Nyctereutes_procyonoides_viverrinus_-_juvenile_-_Miyajima,_Japan_-_20071002-03.jpg
# Quiz picture for tokyo-q04 (Story 5.2, D1/D3). A young tanuki on the palace lawn, seen from a little above, nose to the grass.
# The animal is traced from the photo (photo x,y -> 1.1x-361, 1.1y-234; the head drawn 8 % larger about the nape so it reads
# at small sizes): the shaggy rounded rump, the back seen from above and to the left, the near hind leg, the far hind leg in the
# shade behind the belly, the near foreleg under the chest, the lowered head with both ears. The coat is a dark grizzled brown:
# one kind of short curved fur stroke, laid evenly in rows, follows the hair (back from the head, down the flanks and legs), sparser on the lit upper left of
# the back, densest on the shoulders, legs, paws and the black eye mask. The pale brows, cheeks and ear openings stay light.
# The paving of the photo is left out: the tanuki stands on a lawn seen from above (smaller, sparser marks further off),
# fading out toward the top of the frame, with a fallen zelkova leaf by its paws. Light from the upper left; the cast shadow is 45-degree hatching.
import random, re
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(11)

# ---------- helpers (as in quiz-copenhagen-deer.py) ----------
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
    """The spline as a polyline (for occluders and for clipping the hatching)."""
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p):
    d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p[::2])+"Z")
def shape(pts, w=W2, hide=True):
    curve(pts,w,True); p=dense(pts)
    if hide: occ(p)
    return p
def lerp(table, x):
    if x<=table[0][0]: return table[0][1]
    for (x0,v0),(x1,v1) in zip(table,table[1:]):
        if x<=x1: return v0+(v1-v0)*(x-x0)/(x1-x0)
    return table[-1][1]
def thatch(clip, tone, box, gap=3.0, ang=45, w=W4, seed=1, deep=True, off=0.5):
    """Tonal hatching: parallel lines `gap` apart; tone(x,y) picks how many of them show there.
    tone >= 0.5: every 4th line, >= 1: every 2nd, >= 2: all of them; deep=True adds the lines in between for tone 3-4."""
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
                if math.dist(seg,last)>2.5: out.append(f"M{seg[0]:.0f} {seg[1]:.0f}l{round(last[0])-round(seg[0])} {round(last[1])-round(seg[1])}")
                seg=None
            t+=1.5
        c+=gap; i+=1
    if out: d.path("".join(out),w)
    if deep and gap>=2.0:
        thatch(clip,lambda x,y: tone(x,y)-1,box,gap,ang,w,seed+99,False,1.0)
def bbox(p, m=1): xs=[q[0] for q in p]; ys=[q[1] for q in p]; return (min(xs)-m,min(ys)-m,max(xs)+m,max(ys)+m)

def clump(x, y, n, h, r, out, spread=1.8):
    """One grass clump: n blades fanning up from a small base, the middle ones tallest."""
    pts=[]
    for i in range(n):
        t=(i+0.5)/n-0.5; bx=x+t*n*spread+r.uniform(-1,1); bh=h*(1-abs(t)*0.9)*r.uniform(0.7,1.15)
        lean=(t*0.9+r.uniform(-0.25,0.25))*bh; ex,ey=bx+lean,y-bh
        out.append(f"M{bx:.0f} {y:.0f}q{lean*0.15:.0f} {-bh*0.6:.0f} {lean:.0f} {-bh:.0f}"); pts.append((ex,ey))
    return pts
def leaf(x, y, ang, s, kind):
    """A fallen leaf lying flat: a ginkgo fan or an oval zelkova leaf with its midrib."""
    ca,sa=math.cos(ang),math.sin(ang)
    R=lambda u,v:(x+u*ca-v*sa, y+u*sa+v*ca)
    if kind=='g':
        P_=lambda u,v: "{:.0f} {:.0f}".format(*R(u*s,v*s))
        d.path(f"M{P_(0,5)}L{P_(0,0)}L{P_(-8,-6)}Q{P_(-6,-12)} {P_(-1,-11.5)}L{P_(0,-9)}L{P_(1,-11.5)}Q{P_(6,-12)} {P_(8,-6)}Z",W3)
        d.path(f"M{P_(0,0)}L{P_(-4,-9)}M{P_(0,0)}L{P_(4,-9)}",W4)   # the fine veins of the fan
        pts=[R(0,0),R(-8*s,-6*s),R(-5*s,-11.5*s),R(5*s,-11.5*s),R(8*s,-6*s)]
    else:
        tip=R(0,-10*s); l=R(-3.5*s,-5*s); rr=R(3.5*s,-5*s); st=R(0,3*s)
        d.path(f"M{x:.0f} {y:.0f}Q{l[0]:.0f} {l[1]:.0f} {tip[0]:.0f} {tip[1]:.0f}Q{rr[0]:.0f} {rr[1]:.0f} {x:.0f} {y:.0f}Z",W3)
        d.path(f"M{st[0]:.0f} {st[1]:.0f}L{R(0,-8*s)[0]:.0f} {R(0,-8*s)[1]:.0f}",W4)
        pts=[R(0,0),l,tip,rr]
    d.occ_poly(pts)


def lawn_view(y0, y1, n, seed):
    """The lawn seen from above, receding: small sparse marks far off, bigger and closer together toward the viewer."""
    r=random.Random(seed); out=[]
    for _ in range(n):
        y=y0+(y1-y0)*r.random()**0.75; k=(y-y0)/(y1-y0)       # more marks toward the bottom
        x=r.uniform(-5,805); h=2+14*k*r.uniform(0.7,1.2)
        if k<0.25: out.append(f"M{x:.0f} {y:.0f}l{r.choice((-1,1)):.0f} {-h:.0f}m3 {h:.0f}l1 {-h*0.8:.0f}")
        else: clump(x,y,r.randint(2,3+int(3*k)),h,r,out)
    d.path("".join(out),W4)

# ================= the lawn under the animal, the cast shadow, the far hind leg =================
d.new_layer('lawn')
lawn_view(60,600,240,40)
for x,y,a,s,k in ((500,566,-0.5,1.7,'z'),):
    leaf(x,y,a,s,k)                                       # a few fallen leaves by the paws

SC,AX,AY=1.1,-361,-234
_CMD={'M':2,'L':2,'T':2,'H':1,'V':1,'C':6,'S':4,'Q':4,'A':7}
def xf(path):
    """Map an SVG path from photo to canvas coordinates: absolute ones move, relative ones and radii only scale."""
    out=[]; toks=re.findall(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?",path); i=0; cmd=None
    while i<len(toks):
        if toks[i].isalpha(): cmd=toks[i]; out.append(cmd); i+=1; continue
        U=cmd.upper(); n=_CMD[U]; v=[float(t) for t in toks[i:i+n]]; i+=n; ab=cmd.isupper()
        if U=='A': v=[v[0]*SC,v[1]*SC,v[2],v[3],v[4]]+([AX+v[5]*SC,AY+v[6]*SC] if ab else [v[5]*SC,v[6]*SC])
        elif U=='H': v=[AX+v[0]*SC if ab else v[0]*SC]
        elif U=='V': v=[AY+v[0]*SC if ab else v[0]*SC]
        else: v=[(AX+c*SC if j%2==0 else AY+c*SC) if ab else c*SC for j,c in enumerate(v)]
        out.append(" ".join(f"{c:.0f}" for c in v))
    return "".join(o if o.isalpha() else (" "+o if out and not out[k-1].isalpha() else o) for k,o in enumerate(out))
_path,_occl=d.path,d.occlude
d.path=lambda p,w=W2: _path(xf(p),w)
d.occlude=lambda p: _occl(xf(p))

LIGHT=(0.55,0.83)    # shade falls on edges whose outward normal points this way (light from the upper left)
def orient(p):
    n=len(p); area=sum(p[i][0]*p[(i+1)%n][1]-p[(i+1)%n][0]*p[i][1] for i in range(n)); return 1 if area>0 else -1
def normal_at(p, i, sg):
    n=len(p); a=p[(i-1)%n]; b=p[(i+1)%n]; tx,ty=b[0]-a[0],b[1]-a[1]; L=math.hypot(tx,ty) or 1
    return (ty/L*sg, -tx/L*sg)
def accent(p, w=W1, k=0.25, rng=None):
    """Thick-thin contour: go over the edges that face away from the light with a heavier line."""
    sg=orient(p); runs=[]; cur=[]; n=len(p)
    for i in (rng or range(n)):
        a=p[i%n]; b=p[(i+1)%n]; nx,ny=normal_at(p,i%n,sg)
        if nx*LIGHT[0]+ny*LIGHT[1]>k:
            if not cur: cur=[a]
            cur.append(b)
        elif cur: runs.append(cur); cur=[]
    if cur: runs.append(cur)
    out="".join("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in r) for r in runs if len(r)>2)
    if out: d.path(out,w)
# hair flow: back from the head along the spine and down the sides, away from the spine
SPINE=[(575,352),(620,334),(670,328),(720,342),(762,372),(795,420),(822,470),(842,520)]
def flow(x,y):
    best=None
    for (ax,ay),(bx,by) in zip(SPINE,SPINE[1:]):
        vx,vy=bx-ax,by-ay; L2=vx*vx+vy*vy; t=max(0,min(1,((x-ax)*vx+(y-ay)*vy)/L2))
        px,py=ax+vx*t,ay+vy*t; dd=math.hypot(x-px,y-py)
        if best is None or dd<best[0]: best=(dd,vx,vy,x-px,y-py)
    dd,vx,vy,ox,oy=best; L=math.hypot(vx,vy); tx,ty=-vx/L,-vy/L            # toward the tail
    s=min(1,dd/45); ox,oy=(ox/dd,oy/dd) if dd>0.5 else (0,0)
    fx,fy=tx*(1-0.4*s)+ox*0.6*s, ty*(1-0.4*s)+oy*0.6*s+0.2*s; L=math.hypot(fx,fy) or 1
    return fx/L,fy/L
def tufts(p, rng, amp=4, gap=(4,9), seed=1, w=W3, pin=None):
    """Shaggy guard hair on an edge: irregular short strokes that start on the outline and point out and back."""
    r=random.Random(seed); sg=orient(p); n=len(p); out=[]; acc=0; nxt=r.uniform(*gap)
    for i in rng:
        q=p[i%n]; acc+=math.dist(q,p[(i+1)%n])
        if acc<nxt: continue
        acc=0; nxt=r.uniform(*gap)
        if pin and not pin(*q): continue
        nx,ny=normal_at(p,i%n,sg); fx,fy=flow(*q); a=amp*r.choice((r.uniform(0.4,0.8),r.uniform(0.8,1.4)))
        ex,ey=q[0]+nx*a*0.8+fx*a, q[1]+ny*a*0.8+fy*a; sx,sy=q[0]-nx*1.5-fx*a*0.6,q[1]-ny*1.5-fy*a*0.6
        out.append(f"M{sx:.0f} {sy:.0f}Q{q[0]+nx*a*0.2:.0f} {q[1]+ny*a*0.2:.0f} {ex:.0f} {ey:.0f}")
    if out: d.path("".join(out),w)
def fur_contour(p, rng, w=W2, seed=1, out_=2.2, ln=(9,15)):
    """A shaggy outline: overlapping flicks that run along the edge and lift a little outward at their ends."""
    r=random.Random(seed); sg=orient(p); n=len(p); idx=list(rng); out=[]; j=0
    cum=[0]
    for a,b in zip(idx,idx[1:]): cum.append(cum[-1]+math.dist(p[a%n],p[b%n]))
    pos=0
    def at(t):
        k=0
        while k<len(cum)-2 and cum[k+1]<t: k+=1
        return idx[k]%n
    while pos<cum[-1]-3:
        L=r.uniform(*ln); e=min(cum[-1],pos+L)
        i0,i1,im=at(pos),at(e),at((pos+e)/2)
        n0=normal_at(p,i0,sg); n1=normal_at(p,i1,sg); nm=normal_at(p,im,sg)
        o=out_*r.uniform(0.6,1.4)
        a=(p[i0][0]-n0[0]*0.8,p[i0][1]-n0[1]*0.8); b=(p[i1][0]+n1[0]*o,p[i1][1]+n1[1]*o)
        m=(p[im][0]+nm[0]*o*0.35,p[im][1]+nm[1]*o*0.35)
        out.append(f"M{a[0]:.0f} {a[1]:.0f}q{2*m[0]-(a[0]+b[0])/2-a[0]:.0f} {2*m[1]-(a[1]+b[1])/2-a[1]:.0f} {b[0]-a[0]:.0f} {b[1]-a[1]:.0f}")
        pos=e-r.uniform(2,4.5)
    d.path("".join(out),w)
def open_curve(P, i0, i1, w=W2):
    """Part of a closed spline through the points P[i0..i1] (indices wrap), drawn on its own."""
    n=len(P); seg=_cr([P[i%n] for i in range(i0-1,i1+2)],False)[1:-1]
    out=f"M{seg[0][0][0]:.0f} {seg[0][0][1]:.0f}"
    for a,b,c,e in seg: out+=f"C{b[0]:.0f} {b[1]:.0f} {c[0]:.0f} {c[1]:.0f} {e[0]:.0f} {e[1]:.0f}"
    d.path(out,w)
def hair(clip, dens, box, n, ln=(5,9), seed=1, w=W4):
    """Short curved fur strokes along the hair flow, placed with a probability dens(x,y) (0..1)."""
    r=random.Random(seed); out=[]; x0,y0,x1,y1=box; tries=0
    while len(out)<n and tries<n*60:
        tries+=1; x=r.uniform(x0,x1); y=r.uniform(y0,y1)
        if not clip(x,y) or r.random()>dens(x,y): continue
        fx,fy=flow(x,y); L=r.uniform(*ln); ex,ey=x+fx*L,y+fy*L
        if not clip(ex,ey): continue
        b=r.uniform(-0.2,0.2)
        out.append(f"M{x:.0f} {y:.0f}q{fx*L/2-fy*L*b:.0f} {fy*L/2+fx*L*b:.0f} {ex-x:.0f} {ey-y:.0f}")
    if out: d.path("".join(out),w)
def edist(p):
    """Distance from a point to polyline p (for shade that hugs the outline)."""
    def f_(x,y):
        m=1e9
        for (ax,ay),(bx,by) in zip(p[::2],p[2::2]+p[:1]):
            vx,vy=bx-ax,by-ay; L2=vx*vx+vy*vy or 1; t=max(0,min(1,((x-ax)*vx+(y-ay)*vy)/L2))
            m=min(m,math.hypot(x-ax-vx*t,y-ay-vy*t))
        return m
    return f_

FARLEG=[lambda x,y: False]
PIV,HK=(806,552),1.08
def Hp(pts):
    """The head, drawn a little larger about the nape."""
    return [tuple([PIV[0]+(p[0]-PIV[0])*HK, PIV[1]+(p[1]-PIV[1])*HK]+list(p[2:])) for p in pts]
NOSEP=Hp([(857,704)])[0]
HEADP=Hp([(758,584),(764,548),(784,536),(806,540),(830,526),(856,528),(892,514),(882,562),(877,630),(870,686),(862,708),
          (846,710),(822,690),(794,656),(776,620),(760,606)])
inHead=inside(HEADP)
def flow2(x,y):
    """Hair direction: on the face away from the nose, on the legs down the leg, elsewhere back and down the body."""
    if inHead(x,y):
        vx,vy=x-NOSEP[0],y-NOSEP[1]; L=math.hypot(vx,vy) or 1; return vx/L,vy/L
    if y>505 and FARLEG[0](x,y): return 0.55,0.83
    if y>505 and x<616: return 0.12,0.99
    if 700<x<775 and y>560: return 0.2,0.98
    return flow(x,y)
def fur(clip, V, box, cell=10, ln=(8,13), seed=1, w=None, turn=0.0, per=(2,4)):
    """Coat texture in locks: each lock is 2-4 short curved strokes from one root, fanning a little along the hair.
    About V(x,y)*1.6 locks per cell (V: 0 white .. 1 black); dark places get the heavier pen (W3).
    turn rotates the strokes (for a crossing pass in the darkest places)."""
    r=random.Random(seed); outs={W3:[],W4:[]}; x0,y0,x1,y1=box; y=y0+r.uniform(0,cell/2)
    ct,st=math.cos(turn),math.sin(turn)
    while y<y1:
        x=x0+r.uniform(0,cell)
        while x<x1:
            for _ in range(3):
                px,py=x+r.uniform(-cell/2,cell/2),y+r.uniform(-cell/2,cell/2)
                if not clip(px,py): continue
                v=V(px,py); k=v*1.6/3
                if r.random()>k: continue
                fx,fy=flow2(px,py); fx,fy=fx*ct-fy*st,fx*st+fy*ct
                L=r.uniform(*ln)*(0.85+0.3*v); b=r.uniform(-0.2,0.2); n=r.randint(*per)
                sx,sy=px-fx*L/2,py-fy*L/2
                if not (clip(sx,sy) and clip(sx+fx*L,sy+fy*L)): continue
                seg=f"M{sx:.0f} {sy:.0f}"; cx,cy=sx,sy
                for j in range(n):
                    a=(j-(n-1)/2)*0.16+r.uniform(-0.05,0.05); gx,gy=fx*math.cos(a)-fy*math.sin(a),fx*math.sin(a)+fy*math.cos(a)
                    l=L*r.uniform(0.7,1.05); ox,oy=sx-fy*(j-(n-1)/2)*1.6+r.uniform(-1,1),sy+fx*(j-(n-1)/2)*1.6+r.uniform(-1,1)
                    if j: seg+=f"m{ox-cx:.0f} {oy-cy:.0f}"
                    seg+=f"q{gx*l/2-gy*l*b:.0f} {gy*l/2+gx*l*b:.0f} {gx*l:.0f} {gy*l:.0f}"; cx,cy=ox+gx*l,oy+gy*l
                outs[w or (W3 if v>0.62 else W4)].append(seg)
            x+=cell
        y+=cell
    for ww,o in outs.items():
        if o: d.path("".join(o),ww)
def fur_rows(clip, V, box, cell=6, ln=(8,11), seed=1, dark=0.72, jit=1.8, aj=0.18, bend=0.12):
    """Coat texture: one kind of short curved stroke laid evenly in rows along the hair; the tone V(x,y) (0..1) only
    sets how many cells get a stroke (an even low-discrepancy threshold, so no clumps). Darkest places use the heavier pen."""
    r=random.Random(seed); outs={W3:[],W4:[]}; x0,y0,x1,y1=box; j=0; y=y0
    while y<y1:
        i=0; x=x0+(cell/2 if j%2 else 0)
        while x<x1:
            px,py=x+r.uniform(-jit,jit),y+r.uniform(-jit,jit)
            if clip(px,py):
                v=V(px,py); th=(i*0.7548776662+j*0.5698402910+0.3)%1.0
                if v>th:
                    fx,fy=flow2(px,py); a=r.uniform(-aj,aj); fx,fy=fx*math.cos(a)-fy*math.sin(a),fx*math.sin(a)+fy*math.cos(a)
                    L=r.uniform(*ln); b=r.uniform(-0.12,0.12)+bend
                    sx,sy=px-fx*L/2,py-fy*L/2
                    if clip(sx,sy) and clip(sx+fx*L,sy+fy*L):
                        outs[W3 if v>dark else W4].append(f"M{sx:.0f} {sy:.0f}q{fx*L/2-fy*L*b:.0f} {fy*L/2+fx*L*b:.0f} {fx*L:.0f} {fy*L:.0f}")
            x+=cell; i+=1
        y+=cell*0.8; j+=1
    for ww,o in outs.items():
        if o: d.path("".join(o),ww)
def leg_lines(clip, box, top, gap=2.4, seed=1, w=W3, lean=0.12, pl=(9,18)):
    """Dark legs: lines that run down the leg in short overlapping pieces; their tops are ragged where the leg grows out of the coat."""
    r=random.Random(seed); x0,y0,x1,y1=box; out=[]; x=x0
    while x<x1:
        y=top(x)+r.uniform(-8,10)
        while y<y1:
            L=r.uniform(*pl); ex,ey=x+lean*L,y+L
            if clip(x,y) and clip(ex,ey): out.append(f"M{x:.0f} {y:.0f}l{lean*L:.0f} {L:.0f}")
            y+=L-r.uniform(-1,3)
        x+=gap*r.uniform(0.8,1.2)
    d.path("".join(out),w)

# the shadow the body casts on the lawn, toward the lower right
E_=lambda x,y: ((x-708)/118)**2+((y-648)/44)**2+0.12*math.sin(x*0.21+y*0.13)
thatch(lambda x,y: E_(x,y)<1 and y>lerp([(580,640),(640,600),(720,598),(800,630),(880,690)],x),
       lambda x,y: 2 if E_(x,y)<0.4 else 1 if E_(x,y)<0.8 else 0.5,(580,592,830,696),gap=2.8,seed=26,deep=False)

# ---- far hind leg, behind the belly and in its shadow: the darkest of the legs
d.new_layer('farleg')
FARH=[(608,488),(640,494),(652,512),(668,536),(684,552),(700,562),(708,574,1),(698,584),(680,586,1),(664,578),(646,562),(628,540),(612,516)]
pF=dense(FARH); occ(pF); inF=inside(pF)
open_curve(FARH,5,9,W2)
FARLEG[0]=inF
fur_rows(inF,lambda x,y:0.9,bbox(pF),cell=4.8,ln=(8,12),seed=5,dark=0.6)

# ---- the body: one silhouette with the near hind leg, the near foreleg and the lowered head
d.new_layer('tanuki')
BODY=[(600,333),(640,320),(680,320),(720,330),(752,350),(775,378),(792,405),(806,435),(822,467),(836,492),(846,514)]+\
     Hp([(854,532),(868,526),(890,517,1),(885,536),(880,562),(877,595),(875,630),(872,660),(869,684),(868,697),           # far ear, right side of the face
         (862,707),(850,709),(838,703),(821,693),(804,680),(790,662),(781,641),(775,624),(766,613)])+\
     [(758,612),(756,628),(758,650),(764,662),(772,672),(772,684,1),(758,690),(742,690),(726,686),(718,674,1),(722,648),(716,612),(708,582),(700,560),  # near foreleg
      (692,534),(672,516),(650,512),(626,510),                                                                        # belly
      (612,524),(604,552),(600,584),(600,620),(604,650),(611,670,1),(604,686),(586,692),(568,688),(558,676,1),(558,648), # near hind leg
      (559,610),(560,570),(556,530),(550,490),(547,450),(549,410),(558,376),(576,350)]                                 # haunch, rump
pB=dense(BODY); occ(pB); inB=inside(pB)
K=lambda i: i*4
N=len(BODY)
# outline: soft and shaggy round the coat and the face, firm on the ears, nose, legs and paws
fur_contour(pB,range(K(58),K(N)+K(4)),W2,seed=2,out_=2.4,ln=(10,16))
fur_contour(pB,range(K(4),K(11)),W2,seed=3,out_=3,ln=(12,18))
fur_contour(pB,range(K(14),K(20)),W2,seed=6,out_=1.8,ln=(8,13))
fur_contour(pB,range(K(22),K(31)),W2,seed=7,out_=2.2,ln=(8,13))
fur_contour(pB,range(K(42),K(47)+1),W2,seed=4,out_=3)
r_=random.Random(5); hang=[]
for k in range(16):                                            # belly fur hanging over the far hind leg
    x=630+k*4+r_.uniform(-1.5,1.5); y=lerp([(626,510),(650,512),(672,516),(692,534)],x)-1
    L=r_.uniform(6,12); hang.append(f"M{x:.0f} {y:.0f}q{-1+L*0.1:.0f} {L*0.5:.0f} {-2+L*0.2:.0f} {L:.0f}")
d.path("".join(hang),W3)
for i0,i1 in ((11,14),(20,22),(30,42),(47,58)): open_curve(BODY,i0,i1,W2); accent(pB,W1,0.35,range(K(i0),K(i1)))
# coat value: mid-brown overall, lighter toward the lit upper left of the back, dark on the shoulders, chest, underside and legs
SPN=lambda x: lerp([(560,372),(600,345),(660,335),(720,350),(770,395),(806,450),(836,505)],x)
def V(x,y):
    g=((x-600)*0.55+(y-350)*0.83)/160                         # 0 on the lit back, 1 where the barrel turns away
    v=0.22+0.3*max(0,g)
    if x>700 and abs(y-SPN(x))<24: v+=0.18                    # the dark band over the shoulders
    yb=lerp([(548,468),(600,482),(650,474),(700,478),(740,505)],x)
    if y>yb: v=max(v,0.6+(y-yb)/45)                           # the underside
    if y>520 and 700<x<770: v=max(v,0.75)                     # the chest above the foreleg
    if x>770 and y>480: v=max(v,0.72)                         # the neck behind the head
    return min(v,0.92)
LEGH=lambda x,y: inB(x,y) and x<616 and y>506
LEGF=lambda x,y: inB(x,y) and 698<x<776 and y>556 and not inHead(x,y)
COAT=lambda x,y: inB(x,y) and not inHead(x,y) and not LEGH(x,y) and not LEGF(x,y)
fur_rows(COAT,V,(544,316,860,560),cell=7.9,ln=(8,11),seed=7)
# legs: dark, the same strokes running down the leg, a lit strip on the left edge; the top blends into the coat
HL=lambda y: lerp([(490,550),(530,556),(570,560),(610,559),(650,558),(680,560)],y)
FL=lambda y: lerp([(560,702),(582,709),(612,717),(648,723),(672,720)],y)
LV=lambda edge,top: (lambda x,y: (0.45 if x<edge(y)+5 else 1.0)*min(1,0.75+(y-top)/60))
fur_rows(LEGH,LV(HL,506),(546,500,618,696),cell=5.8,ln=(8,12),seed=8,dark=0.6)
fur_rows(LEGF,LV(FL,556),(698,550,776,694),cell=5.8,ln=(8,12),seed=9,dark=0.6)
d.path("M570 678q2 6 1 12M582 680q1 6 0 12M594 678q0 6 -2 11M744 680q2 5 2 10M756 678q4 4 6 9M764 672q4 3 6 8",W3)   # the toes; the front paw turns forward
curve([(700,558),(706,546),(716,540)],W3)                     # the elbow, under the shoulder
# ---- the head
d.new_layer('head')
# forehead and cheeks: pale grey-brown, light strokes back from the nose; a darker line down the middle of the forehead
MASK=Hp([(788,622),(798,608),(814,602),(828,606),(838,620),(845,640),(851,662),(855,682),(852,694),(842,694),(830,684),(818,670),(806,656),(795,640)])
pM=dense(MASK); inM=inside(pM)
def FV(x,y):
    m=abs(x-lerp([(p[1],p[0]) for p in Hp([(828,540),(836,580),(844,610)])],y))
    v=0.22+(0.25 if m<6 else 0)
    dn=math.hypot(x-NOSEP[0],y-NOSEP[1])
    if dn<60: v=max(v,0.85-dn/90)                                                           # the muzzle darkens toward the nose
    if x<Hp([(806,0)])[0][0] or y<Hp([(0,604)])[0][1]-4 and x<Hp([(836,0)])[0][0]: v=min(v,0.1)   # the pale whisker cheek behind and above the mask
    return v
fur_rows(lambda x,y: inHead(x,y) and not inM(x,y),FV,bbox(HEADP),cell=6,ln=(6,9),seed=13,jit=2.6,aj=0.3,bend=0.22)
# the black mask: a band from round the eye down the cheek to the muzzle; the eye keeps a pale rim and a catch light
EYEC=Hp([(821,628)])[0]
MK=lambda x,y: inM(x,y) and inB(x,y) and math.hypot((x-EYEC[0])/9,(y-EYEC[1])/6)>1
bm=bbox(pM); leg_lines(MK,(bm[0]-40,0,bm[2],bm[3]),lambda x: bm[1]-(x-bm[0])*0.6,gap=2.0,seed=14,lean=0.62,pl=(5,10))
fur_contour(pM,range(0,len(pM)),W4,seed=15,out_=1.5,ln=(5,8))
EY=Hp([(808,630),(820,621),(832,626),(822,636)]); pY=shape(EY,W3,hide=False); inY=inside(pY)
thatch(lambda x,y: inY(x,y) and math.hypot(x-EYEC[0]-1,y-EYEC[1]+2)>2,lambda x,y:4,bbox(pY),gap=1.5,seed=16)
MASK2=Hp([(866,610),(876,606),(877,636),(872,664),(866,646)])  # the far side of the mask, on the edge of the face
pM2=dense(MASK2); bm=bbox(pM2); leg_lines(inside(pM2),(bm[0]-10,0,bm[2],bm[3]),lambda x: bm[1],gap=1.8,seed=17,lean=0.0,pl=(6,11))
NOSE=Hp([(845,694),(856,689),(868,694),(868,704),(857,710),(845,705)])
pN=shape(NOSE,W3,hide=False); inN=inside(pN); NC=Hp([(851,695)])[0]
thatch(lambda x,y: inN(x,y) and math.hypot(x-NC[0],y-NC[1])>2.2,lambda x,y:4,bbox(pN),gap=1.6,seed=19)
# the skull between the ears
curve(Hp([(803,553),(812,538),(828,530),(846,531),(856,540)]),W3)
fur_contour(dense(Hp([(803,553),(812,538),(828,530),(846,531),(856,540)]),False),range(0,16),W4,seed=33,out_=1.6,ln=(6,9))
# the ears stand on top of the head: short, rounded, dark-rimmed, pale fur in the opening
def ear(outer, inner, seed, lean):
    po=dense(outer,False); pi=dense(inner,False); poly=po+list(reversed(pi))
    occ(po+[po[-1],po[0]])
    curve(outer,W2); curve(inner,W4)
    b_=bbox(po); leg_lines(inside(poly),(b_[0]-12,0,b_[2]+12,b_[3]),lambda x: b_[1]-2,gap=1.6,seed=seed,lean=lean,pl=(3,6))
    ip=inside(pi+[pi[0]]); hb=b_[1]+(b_[3]-b_[1])*0.62                      # the shadowed base of the opening closes the ear
    leg_lines(lambda x,y: ip(x,y) and y>hb,(b_[0],0,b_[2],b_[3]),lambda x: hb,gap=2.4,seed=seed+5,lean=lean,pl=(3,6),w=W4)
ear(Hp([(764,586),(760,566),(766,550),(777,540),(790,537),(801,543),(807,557),(806,574),(801,588)]),
    Hp([(771,585),(769,568),(775,554),(786,548),(796,552),(800,565),(798,584)]),11,0.2)
ear(Hp([(853,542),(861,532),(874,524),(889,518),(888,532),(885,548),(881,562)]),
    Hp([(862,543),(872,534),(882,528),(881,545),(877,556)]),12,-0.3)
for a,b_ in (((780,584),(2,-9)),((787,582),(3,-10)),((793,580),(4,-8)),((870,550),(5,-8)),((875,554),(4,-9))):   # pale hair in the openings
    p=Hp([a])[0]; d.path(f"M{p[0]:.0f} {p[1]:.0f}q{b_[0]/2+1:.0f} {b_[1]/2:.0f} {b_[0]:.0f} {b_[1]:.0f}",W4)
# the pale cheek ruff hanging over the top of the foreleg
fur_contour(dense([(738,556),(752,566),(764,582),(770,600),(768,612),(756,610),(744,596),(736,576)]),range(0,24),W3,seed=22,out_=2)

d.path,d.occlude=_path,_occl
# ================= FOREGROUND: clumps of grass in front of the paws and the nose =================
d.new_layer('grass')
def T(x,y): return (x*SC+AX, y*SC+AY)
for px,py,n in ((566,692,3),(600,694,2),(724,692,3),(760,688,2),(692,588,2),(706,590,1),(826,716,1),(888,712,1)):
    x,y=T(px,py); r_=random.Random(int(px)); gr=[]
    for j in range(n):
        dx=r_.uniform(-12,12); hh=r_.uniform(13,20)
        tips=clump(x+dx,y+r_.uniform(2,6),r_.randint(6,8),hh,r_,gr)
        d.occlude("M"+"L".join(f"{a:.0f} {b:.0f}" for a,b in [(x+dx-9,y+6),tips[0],min(tips,key=lambda t:t[1]),tips[-1],(x+dx+9,y+6)])+"Z")
    d.path("".join(gr),W4)

save(d,"tokyo-tanuki",QUIZ)
