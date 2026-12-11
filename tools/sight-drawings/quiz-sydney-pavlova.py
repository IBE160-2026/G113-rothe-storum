# Reference photo: File:Pavlova garnished with cream and strawberries.jpg by brett jordan (CC BY 2.0), https://commons.wikimedia.org/wiki/File:Pavlova_garnished_with_cream_and_strawberries.jpg
# Quiz picture for sydney-q07 (Story 5.2, D1/D3). One pavlova on a round plate on a round cafe table, zoomed out so it
# takes about 40 % of the width, a set with rome-maritozzo and new-york-cheesecake (same wall, table and plate language).
# Proportions from the photo (meringue about three quarters of the plate's width, as high as a third of its own width),
# seen a little lower than the photo so the three layers read from the side: the crisp meringue base with its
# flared, cracked rim, a thick billowy band of whipped cream bulging over the rim, and eight whole strawberries.
# The raspberries, the icing sugar, the gingham cloth and the placemats of the photo are left out.
# Light from the upper left: shade is 45-degree hatching, denser in deeper shade.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
def rel(pts):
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
def occ(pts): d.occlude(rel(thin(list(pts)+[pts[0]],6))+"z")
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
        (x0,y0),(x1,y1)=poly[i-1],poly[i]; s0=y0-c; s1=y1-c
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
def hatchA(ins,outs=(),gap=5,w=W4,ang=45,minlen=2.5):
    """Parallel hatching at angle ang (45 = lower left to upper right) inside the union of ins, outside outs."""
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a)
    def rot(q): return [(x*ca-y*sa, x*sa+y*ca) for x,y in q]   # rotate so the hatch lines become horizontal
    def back(x,y): return (x*ca+y*sa, -x*sa+y*ca)
    R=[rot(q) for q in ins]; O=[rot(q) for q in outs]
    ys=[p[1] for q in R for p in q]; c=math.ceil(min(ys)/gap)*gap+0.5; o=""; cur=None
    while c<max(ys):
        A=union([v for q in R for v in ivs(q,c)]); B=union([v for q in O for v in ivs(q,c)])
        for x0,x1 in minus(A,B):
            if x1-x0>minlen:
                p=back(x0,c); q=back(x1,c); X0,Y0,X1,Y1=int(round(p[0])),int(round(p[1])),int(round(q[0])),int(round(q[1]))
                if (X0,Y0)==(X1,Y1): continue
                o+=(f"M{X0} {Y0}" if cur is None else f"m{X0-cur[0]} {Y0-cur[1]}")+f"l{X1-X0} {Y1-Y0}"; cur=(X1,Y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)
def hatch45(ins,outs=(),gap=5,w=W4): hatchA(ins,outs,gap,w,45)
def band(a,b): return a+b[::-1]
BOX=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def lumpy(poly,amp,l0,l1,seed,free=lambda x,y:True):
    """Let a closed outline out into soft, uneven lobes (outward = to the left of the direction of travel)."""
    r=random.Random(seed); out=[]; tacc=0; lam=r.uniform(l0,l1)
    for j,(x,y) in enumerate(poly):
        a,b=poly[j-1],poly[(j+1)%len(poly)]; tx,ty=b[0]-a[0],b[1]-a[1]; m=math.hypot(tx,ty) or 1
        if j: tacc+=math.hypot(x-poly[j-1][0],y-poly[j-1][1])
        if tacc>lam: tacc-=lam; lam=r.uniform(l0,l1)
        bump=amp*math.sin(math.pi*min(1,tacc/lam)) if free(x,y) else 0
        out.append((x+ty/m*bump,y-tx/m*bump))
    return out
def piping(pts,seed,ln=(9,15),sag=2.2,w=W3):
    """A row of cream lobes: a run of short, overlapping soft arcs, each bowing down a little."""
    r=random.Random(seed); c=catmull(pts,8); L=[0]
    for i in range(1,len(c)): L.append(L[-1]+math.hypot(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1]))
    def at(t):
        for i in range(1,len(c)):
            if L[i]>=t: u=(t-L[i-1])/((L[i]-L[i-1]) or 1); return (c[i-1][0]+(c[i][0]-c[i-1][0])*u,c[i-1][1]+(c[i][1]-c[i-1][1])*u)
        return c[-1]
    t=0
    while t<L[-1]-4:
        l=r.uniform(*ln); (x0,y0),(x1,y1)=at(t),at(min(L[-1],t+l))
        d.path(f"M{x0:.1f} {y0-0.8:.1f}Q{(x0+x1)/2:.1f} {(y0+y1)/2+sag*r.uniform(0.7,1.3):.1f} {x1:.1f} {y1:.1f}",w)
        t+=l-r.uniform(1,3)

def berry_shape(cx,cy,L,Wd,ang):
    """A strawberry outline: wide rounded shoulders and a blunt tip. ang = direction of the tip, degrees."""
    a=math.radians(ang); ux,uy=math.cos(a),math.sin(a); vx,vy=-uy,ux
    loc=[(0,-0.46),(0.28,-0.52),(0.48,-0.36),(0.5,-0.08),(0.42,0.2),(0.26,0.42),(0.08,0.54),(0,0.56),
         (-0.08,0.54),(-0.26,0.42),(-0.42,0.2),(-0.5,-0.08),(-0.48,-0.36),(-0.28,-0.52)]
    pts=[(cx+ux*L*t+vx*Wd*s, cy+uy*L*t+vy*Wd*s) for s,t in loc]
    return ccat(pts,6),(ux,uy,vx,vy)
def leaf(x0,y0,dx,dy,wd):
    L=math.hypot(dx,dy); px,py=-dy/L*wd,dx/L*wd
    m=(x0+dx*0.5,y0+dy*0.5)
    a=catmull([(x0,y0),(m[0]+px,m[1]+py),(x0+dx,y0+dy)],5); b=catmull([(x0+dx,y0+dy),(m[0]-px,m[1]-py),(x0,y0)],5)
    return a+b[1:]
def berry(cx,cy,L,Wd,ang,seed=1,cap=True):
    out,(ux,uy,vx,vy)=berry_shape(cx,cy,L,Wd,ang)
    d.new_layer(f'b{seed}')
    hatch45([shift(out,4,5)],[out],gap=3.4)                             # the berry's shadow
    occ(out); pl(out,W2,True)
    r=random.Random(seed)
    def at(s,t): return (cx+ux*L*t+vx*Wd*s, cy+uy*L*t+vy*Wd*s)
    hl=ell(cx-Wd*0.16,cy-Wd*0.18,Wd*0.2,Wd*0.12,24)
    seeds=[]
    for i,t in enumerate([-0.3,-0.12,0.06,0.24,0.4]):
        n=[3,4,4,3,2][i]
        for k in range(n):
            s=(k-(n-1)/2)*0.21+(0.05 if i%2 else -0.03)
            x,y=at(s,t)
            if inside(out)(x,y): seeds.append((x,y))
    leaves=[]
    if cap:
        T=at(0,-0.44)
        for k in (-2,-1,0,1,2):
            aa=math.radians(ang)+k*0.7
            leaves.append(leaf(T[0],T[1],math.cos(aa)*L*0.36*(1 if k else 0.6),math.sin(aa)*L*0.36*(1 if k else 0.6),L*0.08))
        leaves=[[(x-ux*L*0,y) for x,y in q] for q in leaves]
    outs=[ell(x,y,1.8,1.8,8) for x,y in seeds]+leaves
    hatch45([out],outs+[hl],gap=3.2)
    hatch45([out],outs+[shift(out,-Wd*0.3,-Wd*0.3)],gap=1.6)
    for x,y in seeds: d.path(f"M{x:.1f} {y:.1f}l.8 .8",W4)
    if cap:
        T=at(0,-0.44)
        for q in leaves: pl(q,W3,True)
        hatchA(leaves,[],gap=3,ang=-45)
        d.path(f"M{T[0]:.0f} {T[1]:.0f}l{-ux*L*0.12:.0f} {-uy*L*0.12-2:.0f}",W2)    # the little stem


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

# ======================================================================== the plate, with the brown band of the photo's plate
d.new_layer('plate')
PCX,PCY,PRX,PRY=400,440,196,50
RIM=ell(PCX,PCY,PRX,PRY,128); NEAR=ell(PCX,PCY+6,PRX,PRY,64,0,math.pi)
hatch45([shift(RIM,18,9)],[RIM,shift(RIM,0,6)],gap=3)             # its shadow on the table, lower right
occ(RIM); occ(shift(RIM,0,6))
pl(RIM,W2,True); pl(NEAR,W2); pl([NEAR[0],RIM[0]],W2); pl([NEAR[-1],RIM[64]],W2)
B1=ell(PCX,PCY+1,PRX*0.9,PRY*0.86,120); B2=ell(PCX,PCY+2,PRX*0.84,PRY*0.8,120)
pl(B1,W3,True); pl(B2,W4,True)
hatch45([B1],[B2],gap=3.2)

# ======================================================================== the meringue base
MX,MBY,MBRX,MBRY=400,434,146,32                                     # base ellipse (on the plate)
MTY,MTRX,MTRY=362,156,36                                            # top rim ellipse: a little wider, the flared lip
SIDE_L=catmull([(MX-MTRX,MTY),(MX-MTRX+5,MTY+12),(MX-151,MTY+36),(MX-MBRX-3,MBY-12),(MX-MBRX,MBY)],6)
MER0=SIDE_L+ell(MX,MBY,MBRX,MBRY,60,math.pi,0)[1:-1]+[(2*MX-x,y) for x,y in SIDE_L[::-1]]+ell(MX,MTY,MTRX,MTRY,60,0,-math.pi)[1:-1]
MER=lumpy(MER0,3.6,36,64,7)
d.new_layer('meringue')
hatch45([ell(MX+16,MBY+6,MBRX+6,MBRY*0.8,60)],[MER],gap=2.4)       # its shadow on the plate
occ(MER); pl(MER,W1,True)
RIMF=lumpy(ell(MX,MTY,MTRX,MTRY,60,math.pi,0),3.2,12,26,9)[::-1]   # front edge of the rim, crisp and uneven
pl(RIMF,W2)
LIP=[(x,y+6+2.5*math.sin(x*0.07)+1.5*math.sin(x*0.19)) for x,y in RIMF]
pl([p for p in LIP if MX+10<p[0]<MX+150],W4)                        # the underside of the flared lip, on the shaded side
hatch45([band(RIMF,LIP)],[BOX(0,0,MX-70,600)],gap=2.2)              # shade under the lip, away from the light
hatch45([MER],[BOX(0,0,MX+40,600),band(RIMF[::-1][::-1],LIP)],gap=4.4)   # the side turning away from the light
hatch45([MER],[BOX(0,0,MX+105,600)],gap=2.2)
hatch45([MER],[shift(MER,0,-10)],gap=2.2)                          # tucked in toward the plate
# pale matt crust: sparse fine cracks, a few soft ripples, a light stipple
okM=inside(MER)
rc=random.Random(5)
for (x,y) in [(300,392),(340,418),(372,404),(430,424),(468,400),(512,418),(282,420),(538,396),(404,388),(456,442)]:
    pts=[(x,y)]; ang=rc.uniform(-0.6,0.6)+(0 if rc.random()<0.6 else math.pi/2)
    for _ in range(rc.randint(2,4)):
        ang+=rc.uniform(-0.7,0.7); x+=6*math.cos(ang); y+=4*math.sin(ang)
        if not okM(x,y): break
        pts.append((x,y))
    if len(pts)>2:
        d.path(rel(pts),W4)
        bx,by=pts[1]; d.path(f"M{bx:.0f} {by:.0f}l{rc.choice((-1,1))*rc.uniform(2,4):.0f} {rc.uniform(2,4):.0f}",W4)
rr=random.Random(12)                                               # spoon ridges down the side, following its curve
for th in (0.13,0.22,0.33,0.47,0.58,0.71,0.8,0.9):
    th*=math.pi; c=math.cos(th); x=MX+150*c
    yt=MTY+MTRY*math.sin(th)+rr.uniform(8,18); yb=MBY+MBRY*math.sin(th)-rr.uniform(6,16)
    if yb-yt<14: continue
    w_=rr.uniform(-3,3)
    pl(catmull([(x,yt),(x+w_-2*c,(yt*2+yb)/3),(x-w_-4*c,(yt+2*yb)/3),(x-5*c,yb)],5),W4)
for k,x0 in enumerate((262,292,344,452,500,536)):                 # cracks running down from the crisp rim
    y0=MTY+MTRY*math.sqrt(max(0,1-((x0-MX)/MTRX)**2))+8
    d.path(f"M{x0} {y0:.0f}l{(-2,3,1,-2,2,-1)[k]} 6l{(2,-1,2,1,-2,2)[k]} 7l{(-1,2,-2,2,1,-1)[k]} 5",W4)
for _ in range(70):
    x,y=rc.uniform(256,520),rc.uniform(372,460)
    if okM(x,y) and okM(x+5,y+5): d.path(f"M{x:.0f} {y:.0f}l.6 .6",W4)

# ======================================================================== the cream: a thick billowy band, bulging over the rim
CR0=[(262,382),(257,358),(270,334),(300,314),(344,300),(400,294),(456,300),(498,314),(528,334),(543,358),
     (540,382),(518,398),(470,410),(400,414),(330,410),(284,398)]
CREAM=lumpy(ccat(CR0,10),5.5,30,48,11)
d.new_layer('cream')
hatch45([shift(CREAM,8,8)],[CREAM],gap=2.4)                         # the cream's shadow on the meringue
occ(CREAM)
seg=[]; lit0=None                                                   # thinner outline on the lit upper left
for x,y in CREAM+[CREAM[0]]:
    lit=x<380 and y<360
    if lit0 is not None and lit!=lit0: seg.append((x,y)); pl(seg,W3 if lit0 else W2); seg=[]
    seg.append((x,y)); lit0=lit
pl(seg,W3 if lit0 else W2)
okc=inside(CREAM)
# spooned on in soft dollops: the lower edge of each one where it bulges over the cream below, a little shade tucked
# under it on the side away from the light
DOL=[(304,370,40,20),(366,388,44,18),(434,390,42,18),(496,378,38,20),(282,344,28,18),(338,350,36,18),(468,352,40,18),
     (520,346,26,18),(400,364,34,16),(310,322,30,16),(500,322,30,16)]
for i,(cx,cy,rx,ry) in enumerate(DOL):
    arc=[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in [math.pi*(0.12+0.76*k/24) for k in range(25)]]
    arc=[q for q in arc if okc(q[0],q[1]-1) and okc(q[0]+2,q[1]+3)]
    if len(arc)>4:
        pl(arc,W4 if cx<330 and cy<360 else W3)
        if cx>340:
            lo=[(x_,y_+4) for x_,y_ in arc]
            hatch45([arc+lo[::-1]],[BOX(0,0,cx-rx*0.1,600)],gap=2.2)
hatch45([CREAM],[shift(CREAM,-22,-10)],gap=4.4)                     # shade only on the right and underneath
hatch45([CREAM],[shift(CREAM,-7,-4)],gap=2.2)

# ======================================================================== eight whole strawberries on top
BER=[(350,282,56,48,105),(414,274,58,50,82),(476,284,56,48,62),
     (306,306,56,48,125),(370,312,62,54,100),(436,310,62,54,78),(498,306,56,48,55),(404,290,54,46,90)]
BER=[BER[i] for i in (0,1,2,7,3,4,5,6)]                             # back row, the one on top, then the front row
for i,(x,y,L,Wd,a) in enumerate(BER): berry(x,y,L,Wd,a,seed=i+1)
save(d,"sydney-pavlova",QUIZ)
