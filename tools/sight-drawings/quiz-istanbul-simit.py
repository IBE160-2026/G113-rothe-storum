# Reference photo: File:Simit-2x.JPG by Barbarossa (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Simit-2x.JPG
# Quiz picture for istanbul-q09 (Story 5.2, D1/D3). Two simits, the sesame-covered twisted bread rings of Istanbul's
# street carts, lying one on the other on their crumpled wrapping paper on a wooden table, zoomed out so the rings
# take about 40 % of the width. Traced from the photo: two strands twisted into a rope, seven pale seams round the
# ring where the strands part and the white crumb shows, a large hole, and a dense coat of sesame seeds.
# Each ring is modelled as a twisted solid (a torus with two grooves spiralling round the tube). Its outlines are
# where the surface turns away from the eye, hidden parts are removed with a depth buffer, and the seeds are short
# strokes lying along the strands, sparser where the light falls. Light from the upper left: shade and cast shadows
# are 45-degree hatching, denser in deeper shade.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()

# ------------------------------------------------------------------ camera (orthographic, one eye angle for all)
E=math.radians(50); SE,CE=math.sin(E),math.cos(E)
CX,CY=414.0,318.0                        # where the world origin (on the paper) lands
def proj(X,Y,Z): return (CX+X, CY-Y*SE-Z*CE)
def depth(X,Y,Z): return -Y*CE+Z*SE      # larger = nearer the eye
VV=(0.0,-CE,SE)
def nrm(v):
    l=math.sqrt(v[0]**2+v[1]**2+v[2]**2) or 1; return (v[0]/l,v[1]/l,v[2]/l)
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
LL=nrm((-0.55,0.38,0.86))                # toward the light: upper left, a little behind

# ------------------------------------------------------------------ the two rings
class Ring:
    def __init__(s,ox,oy,oz,R,r,n,ph,flat=0.86,g=0.27):
        s.o=(ox,oy,oz); s.R,s.r,s.n,s.ph,s.flat,s.g=R,r,n,ph,flat,g
    def dt(s,u,v,k=0):
        t=v-(s.n*u+s.ph)
        return ((t+math.pi/2)%math.pi)-math.pi/2                    # distance in v to the nearer of the two grooves
    def wob(s,u): return 1+0.05*math.sin(3*u+0.7)+0.03*math.sin(7*u+2)   # a hand-made ring, not a machine part
    def P(s,u,v):
        t=s.dt(u,v); rr=s.r*s.wob(u)*(1-s.g*math.exp(-(t/0.34)**2))
        q=s.R+rr*math.cos(v)
        return (s.o[0]+q*math.cos(u), s.o[1]+q*math.sin(u)*1.0, s.o[2]+rr*math.sin(v)*s.flat)
    def N(s,u,v):
        e=1e-3; a=s.P(u+e,v); b=s.P(u-e,v); c=s.P(u,v+e); d_=s.P(u,v-e)
        du=(a[0]-b[0],a[1]-b[1],a[2]-b[2]); dv=(c[0]-d_[0],c[1]-d_[1],c[2]-d_[2])
        return nrm(cross(du,dv))
TOPR=Ring(16,26,0,128,28,3.5,0.4)
BOTR=Ring(-26,-32,0,126,27,3.5,1.9)
BOTR.o=(BOTR.o[0],BOTR.o[1],BOTR.r*BOTR.flat)                        # resting on the paper
TOPR.o=(TOPR.o[0],TOPR.o[1],BOTR.o[2]+1.45*BOTR.r*BOTR.flat)         # resting on the lower ring
RINGS=[TOPR,BOTR]
# make the normals point outward (checked on the outer equator)
for rg in RINGS:
    nn=rg.N(0,0)
    rg.sgn=1 if nn[0]>0 else -1
def normal(rg,u,v):
    n=rg.N(u,v); return (n[0]*rg.sgn,n[1]*rg.sgn,n[2]*rg.sgn)

# ------------------------------------------------------------------ depth buffer and light buffer
WD,HT=800,600
ZB={}                                    # pixel -> (depth, ring index, u, v)
LB={}                                    # light-space cell -> nearest-to-light value
LA=nrm(cross(LL,(0,0,1))); LBV=cross(LL,LA)
for k,rg in enumerate(RINGS):
    NU,NV=1500,260
    for i in range(NU):
        u=2*math.pi*i/NU
        for j in range(NV):
            v=2*math.pi*j/NV; X=rg.P(u,v); sx,sy=proj(*X); dp=depth(*X)
            for px in ((int(sx),int(sy)),(int(sx)+1,int(sy)),(int(sx),int(sy)+1)):
                cur=ZB.get(px)
                if cur is None or dp>cur[0]: ZB[px]=(dp,k,u,v)
            lk=(int(dot(X,LA)),int(dot(X,LBV))); ld=dot(X,LL)
            if LB.get(lk,-1e9)<ld: LB[lk]=ld
def shadowed(X,tol=2.5):
    lk=(int(dot(X,LA)),int(dot(X,LBV))); ld=dot(X,LL)
    m=max(LB.get((lk[0]+i,lk[1]+j),-1e9) for i in (-1,0,1) for j in (-1,0,1))
    return m>ld+tol
def visible(X,tol=3.0):
    sx,sy=proj(*X); dp=depth(*X); x,y=int(round(sx)),int(round(sy))
    m=1e9
    for i in (-1,0,1):
        for j in (-1,0,1):
            c=ZB.get((x+i,y+j)); m=min(m,c[0] if c else -1e9)
    return dp>=m-tol

# per-pixel description of the visible bread
INFO={}
def info(x,y):
    if (x,y) in INFO: return INFO[(x,y)]
    c=ZB.get((x,y)); r_=None
    if c:
        dp,k,u,v=c; rg=RINGS[k]; X=rg.P(u,v); n=normal(rg,u,v)
        lum=max(0.0,dot(n,LL)); sh=shadowed(X)
        seam=abs(rg.dt(u,v))<seamw(rg,u)
        r_=(k,u,v,lum*(0.35 if sh else 1),seam,sh)
    INFO[(x,y)]=r_; return r_
def seamw(rg,u): return 0.40+0.09*math.sin(5*u+1.3)

# ------------------------------------------------------------------ path writing
def enc(polys,dec=0):
    out=[]; cur=None
    for pl in polys:
        q=[(round(x,dec),round(y,dec)) for x,y in pl]
        if len(q)<2: continue
        fx=(lambda a: f"{a:.{dec}f}" if dec else f"{int(a)}")
        s=(f"M{fx(q[0][0])} {fx(q[0][1])}" if cur is None else f"m{fx(q[0][0]-cur[0])} {fx(q[0][1]-cur[1])}")+"l"
        st=[]
        for (x0,y0),(x1,y1) in zip(q,q[1:]):
            if (x1,y1)!=(x0,y0): st.append(f"{fx(x1-x0)} {fx(y1-y0)}")
        if not st: continue
        out.append((s+" ".join(st)).replace(" -","-")); cur=q[-1]
    return "".join(out)
def thin(pts,step=4.0):
    if len(pts)<3: return pts
    out=[pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>=step: out.append(p)
    out.append(pts[-1]); return out
STROKES={W1:[],W2:[],W3:[],W4:[]}
def rdp(pts,eps=0.45):
    """Drop points that lie (almost) on the line between their neighbours."""
    if len(pts)<3: return pts
    (x0,y0),(x1,y1)=pts[0],pts[-1]; L=math.hypot(x1-x0,y1-y0) or 1e-9; best,bi=-1,0
    for i in range(1,len(pts)-1):
        dd=abs((x1-x0)*(y0-pts[i][1])-(x0-pts[i][0])*(y1-y0))/L
        if dd>best: best,bi=dd,i
    if best<=eps: return [pts[0],pts[-1]]
    return rdp(pts[:bi+1],eps)[:-1]+rdp(pts[bi:],eps)
def add(pl,w):
    if len(pl)>1: STROKES[w].append(rdp(thin(pl,2.0)))
def ringmask(x,y,pad=2):
    for i in range(-pad,pad+1):
        for j in range(-pad,pad+1):
            if (int(x)+i,int(y)+j) in ZB: return True
    return False
def clipped(pts,w,pad=2):
    """A line broken where the bread lies in front of it."""
    seg=[]
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; n=max(1,int(math.hypot(x1-x0,y1-y0)/1.5))
        for k in range(n+(1 if i==len(pts)-2 else 0)):
            x=x0+(x1-x0)*k/n; y=y0+(y1-y0)*k/n
            if ringmask(x,y,pad): add(seg,w); seg=[]
            else: seg.append((x,y))
    add(seg,w)
def catmull(pts,n=6):
    out=[]
    for i in range(len(pts)-1):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out

def hatch(cond,gap,off=0.0,w=W4,minlen=3,c0=0,c1=1400):
    """45-degree hatching (lower left to upper right) over every pixel where cond(x,y) holds."""
    c=c0+off
    while c<c1:
        run=None
        for x in range(max(0,int(c)-599),min(799,int(c))+1):
            y=int(c)-x
            if cond(x,y):
                if run is None: run=[x,y]
                last=(x,y)
            elif run is not None:
                if last[0]-run[0]>=minlen/1.41: add([(run[0],run[1]),last],w)
                run=None
        if run is not None and last[0]-run[0]>=minlen/1.41: add([(run[0],run[1]),last],w)
        c+=gap

# ================================================================== the table and the wall behind
TBACK=96
d.layer='back'
for x in range(12,800,46): add([(x,0),(x,TBACK-8)],W4)               # wall boards
add([(0,TBACK-8),(800,TBACK-8)],W4)
add([(0,TBACK),(800,TBACK)],W2)                                      # the far edge of the table
PL=[TBACK]; y=TBACK; h=34
while y<560: y+=h; h*=1.16; PL.append(y)                             # plank seams, wider toward the viewer
rw=random.Random(3)
# the wrapping paper: a square sheet of thin paper, turned a little, its edges soft and crinkled
ROT=math.radians(-11); HS=232
def wp(a,b): return proj(a*math.cos(ROT)-b*math.sin(ROT)-6, a*math.sin(ROT)+b*math.cos(ROT)-8, 0)
CORN=[(-HS,HS),(HS,HS),(HS,-HS),(-HS,-HS)]
rp=random.Random(5); PAPER=[]; EDGES=[]
for c in range(4):
    (a0,b0),(a1,b1)=CORN[c],CORN[(c+1)%4]; ed=[]
    n=22
    for k in range(n):
        t=k/n; a=a0+(a1-a0)*t; b=b0+(b1-b0)*t
        # outward normal in sheet units; soft waves plus small crinkles
        na,nb=(b1-b0)/(2*HS),-(a1-a0)/(2*HS)
        off=(6*math.sin(t*math.pi*3+c)+rp.uniform(-2.5,2.5))*math.sin(math.pi*t)**0.5
        ed.append(wp(a+na*off,b+nb*off))
    EDGES.append(ed); PAPER+=ed
def inpaper(x,y): return inside(PAPER)(x,y)
for yy in PL[1:]:
    if yy<590:
        cur=[]
        for x in range(0,801,4):
            if inpaper(x,yy) or ringmask(x,yy,3): add(cur,W3); cur=[]
            else: cur.append((x,yy))
        add(cur,W3)
for _ in range(34):                                                  # wood grain
    yy=rw.uniform(TBACK+6,590); x=rw.uniform(0,760); ln=rw.uniform(18,60)
    if any(abs(yy-p)<5 for p in PL): continue
    pts=[(x+t,yy+0.0) for t in range(0,int(ln),3)]
    if all(not inpaper(px,py) for px,py in pts): add(pts,W4)
clipped(PAPER,W2,2)
for ed in EDGES: clipped(ed+[ed[-1]],W2,2)
clipped([EDGES[0][-1],EDGES[1][0]],W2,2); clipped([EDGES[1][-1],EDGES[2][0]],W2,2)
clipped([EDGES[2][-1],EDGES[3][0]],W2,2); clipped([EDGES[3][-1],EDGES[0][0]],W2,2)
# the printed border stripe of the paper: two fine lines just inside the edge (no lettering)
for inset in (16,21):
    q=HS-inset
    for (a0,b0),(a1,b1) in (((-q,q),(q,q)),((q,q),(q,-q)),((q,-q),(-q,-q)),((-q,-q),(-q,q))):
        pts=[]; 
        for k in range(41):
            t=k/40; a=a0+(a1-a0)*t; b=b0+(b1-b0)*t; pts.append(wp(a,b))
        # broken where the paper is creased
        run=[]
        for k,pt_ in enumerate(pts):
            if (k+inset)%19==0: clipped(run,W4,3); run=[]
            run.append(pt_)
        clipped(run,W4,3)
# crinkles: a few soft creases running in from the edges and fading out
for (a,b,da,db,bend) in ((-232,110,80,-24,10),(-120,232,22,-84,-8),(60,232,-16,-70,9),(232,150,-74,-12,-9),
                         (232,-60,-86,16,8),(140,-232,-10,74,-10),(-60,-232,24,64,8),(-232,-150,70,30,-7)):
    pts=[]
    for k in range(13):
        t=k/12; ca=a+da*t+bend*math.sin(math.pi*t)*(-db)/math.hypot(da,db); cb=b+db*t+bend*math.sin(math.pi*t)*da/math.hypot(da,db)
        pts.append(wp(ca,cb))
    clipped(pts[:9],W4,3)                                            # the last stretch is left out, so the crease fades
# table front edge
add([(0,572),(800,572)],W1); add([(0,580),(800,580)],W2)
hatch(lambda x,y:572<y<=580,3.2); hatch(lambda x,y:y>582,6)

# ================================================================== shadows on the paper and table
def floor_sh(x,y):
    if (x,y) in ZB or y<TBACK+2 or y>570: return False
    X=x-CX; Y=-(y-CY)/SE; return shadowed((X,Y,0),tol=1.5)
hatch(lambda x,y:floor_sh(x,y),3.6,c0=300,c1=1300)
hatch(lambda x,y:floor_sh(x,y) and floor_sh(x-5,y-4) and floor_sh(x+5,y+3),3.6,off=1.8,c0=300,c1=1300)

# ================================================================== the rings: outlines from the silhouette
for k,rg in enumerate(RINGS):
    NU,NV=900,180
    F=[[dot(normal(rg,2*math.pi*i/NU,2*math.pi*j/NV),VV) for j in range(NV)] for i in range(NU)]
    def pt(i,j,i2,j2):
        f0,f1=F[i%NU][j%NV],F[i2%NU][j2%NV]; t=f0/(f0-f1)
        return (2*math.pi*(i+(i2-i)*t)/NU, 2*math.pi*(j+(j2-j)*t)/NV)
    segs=[]
    for i in range(NU):
        for j in range(NV):
            c=[F[i][j],F[(i+1)%NU][j],F[(i+1)%NU][(j+1)%NV],F[i][(j+1)%NV]]
            ed=[((i,j),(i+1,j)),((i+1,j),(i+1,j+1)),((i,j+1),(i+1,j+1)),((i,j),(i,j+1))]
            cr=[e for e,(a,b) in zip(ed,[(0,1),(1,2),(3,2),(0,3)]) if (c[a]>0)!=(c[b]>0)]
            if len(cr)>=2:
                for m in range(0,len(cr)-1,2): segs.append((cr[m],cr[m+1]))
    key=lambda e:((e[0][0]%NU,e[0][1]%NV),(e[1][0]%NU,e[1][1]%NV))
    adj={}
    for a,b in segs:
        adj.setdefault(key(a),[]).append(b); adj.setdefault(key(b),[]).append(a)
    used=set();
    def uv(e): return pt(e[0][0],e[0][1],e[1][0],e[1][1])
    for a,b in segs:
        if (key(a),key(b)) in used: continue
        chain=[a,b]; used.add((key(a),key(b))); used.add((key(b),key(a)))
        while True:
            nx=[e for e in adj[key(chain[-1])] if (key(chain[-1]),key(e)) not in used]
            if not nx: break
            used.add((key(chain[-1]),key(nx[0]))); used.add((key(nx[0]),key(chain[-1]))); chain.append(nx[0])
        run=[]; rw_=None
        for e in chain:
            u,v=uv(e); X=rg.P(u,v); vis=visible(X,4)
            w=W1 if math.cos(v)>-0.2 else W2               # outer rim heavy, hole edge lighter
            if vis and (rw_ is None or w==rw_): run.append(proj(*X)); rw_=w
            else:
                add(run,rw_ or W2); run=[proj(*X)] if vis else []; rw_=w if vis else None
        add(run,rw_ or W2)

# ================================================================== the seams: where the two strands part
for k,rg in enumerate(RINGS):
    for gk in (0,1):
        for side in (-1,1):
            run=[]
            for i in range(2400):
                u=2*math.pi*i/2400; v=rg.n*u+rg.ph+gk*math.pi+side*seamw(rg,u)
                X=rg.P(u,v); n=normal(rg,u,v)
                if dot(n,VV)>0.12 and visible(X): run.append(proj(*X))
                else: add(run,W3); run=[]
            add(run,W3)
        # a fine crease down the middle of the seam, broken
        run=[]; rr=random.Random(10+gk+3*k)
        for i in range(2400):
            u=2*math.pi*i/2400; v=rg.n*u+rg.ph+gk*math.pi+0.04*math.sin(9*u)
            X=rg.P(u,v); n=normal(rg,u,v)
            on=math.sin(23*u+gk)>-0.2
            if on and dot(n,VV)>0.25 and visible(X): run.append(proj(*X))
            else: add(run,W4); run=[]
        add(run,W4)

# ================================================================== the sesame seeds
SEEDS=[]; taken=set(); rs=random.Random(21)
for k,rg in enumerate(RINGS):
    for _ in range(26000):
        u=rs.uniform(0,2*math.pi); v=rs.uniform(0,2*math.pi)
        if rs.random()>(rg.R+rg.r*math.cos(v))/(rg.R+rg.r): continue
        t=rg.dt(u,v)
        if abs(t)<seamw(rg,u)+0.05: continue
        X=rg.P(u,v); n=normal(rg,u,v); fv=dot(n,VV)
        if fv<0.18 or not visible(X): continue
        lum=max(0,dot(n,LL))*(0.35 if shadowed(X) else 1)
        if rs.random()>0.38+0.75*(1-lum): continue
        sx,sy=proj(*X); cell=(int(sx/4.5),int(sy/4.5))
        if cell in taken: continue
        taken.add(cell)
        # lying along the strand, turned a little at random
        e=1e-3; A=rg.P(u+e,v+rg.n*e); B=rg.P(u-e,v-rg.n*e); t1=nrm((A[0]-B[0],A[1]-B[1],A[2]-B[2])); t2=cross(n,t1)
        a=rs.uniform(-0.7,0.7); L=rs.uniform(1.8,2.5)
        dv=[L*(math.cos(a)*t1[m]+math.sin(a)*t2[m]) for m in range(3)]
        dx=dv[0]; dy=-dv[1]*SE-dv[2]*CE
        SEEDS.append((sx-dx/2,sy-dy/2,dx,dy,lum))
SEEDS.sort(key=lambda s:(int(s[1]/12),s[0]))
SEEDPIX=set()
for x,y,dx,dy,lum in SEEDS:
    for t in (0,0.5,1):
        px,py=int(round(x+dx*t)),int(round(y+dy*t))
        for i in (-1,0,1):
            for j in (-1,0,1): SEEDPIX.add((px+i,py+j))

# ================================================================== shade on the bread
def tone(x,y):
    c=info(x,y)
    if c is None: return 0
    k,u,v,lum,seam,sh=c
    if seam: return 2 if lum<0.18 else 0
    return 2 if lum<0.30 else 1 if lum<0.62 else 0
hatch(lambda x,y:tone(x,y)>=1 and (x,y) not in SEEDPIX,5.0,c0=300,c1=1200)
hatch(lambda x,y:tone(x,y)>=2 and (x,y) not in SEEDPIX,5.0,off=2.5,c0=300,c1=1200)

# ------------------------------------------------------------------ write
for w in (W1,W2,W3,W4):
    if STROKES[w]: d.path(enc(STROKES[w]),w)
def num(v):
    t=f"{v:.1f}".rstrip("0").rstrip(".")
    t=t.replace("0.",".",1) if t.startswith("0.") else t.replace("-0.","-.",1)
    return "0" if t in ("","-0","-") else t
def pair(a_,b_):
    A,B=num(a_),num(b_); return A+(B if B.startswith("-") or ("." in A and B.startswith(".")) else " "+B)
sd=[]; cur=None
for x,y,dx,dy,lum in SEEDS:
    x,y=round(x),round(y); dx,dy=round(dx,1),round(dy,1)
    sd.append((f"M{x} {y}" if cur is None else "m"+pair(x-cur[0],y-cur[1]))+"l"+pair(dx,dy))
    cur=(x+dx,y+dy)
d.path("".join(sd),W3)
save(d,"istanbul-simit",QUIZ)
