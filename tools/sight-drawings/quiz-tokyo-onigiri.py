from lib import *
# Reference photo: File:Onigiri 002.jpg by Ocdp (CC0), https://commons.wikimedia.org/wiki/File:Onigiri_002.jpg
# Quiz picture for tokyo-q01 (Story 5.2, D1/D3). Two onigiri with a band of nori on a long ceramic plate on a wooden table.
# The shapes are traced from the photo scaled to 800x600 (photo pixels x 0.625), then zoomed out to 0.8 round the
# middle so the whole plate fits with some table round it. The nearer rice ball is on the left, the other further back.
# Light from the upper left: shade is 45-degree hatching, denser in deeper shade. The rice is drawn as small grains,
# few on the lit faces and many on the side away from the light; the nori is the darkest value, close cross-hatching.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
ZS=0.8
def Z(p): return (400+ZS*(p[0]-405),300+ZS*(p[1]-292))
def rel(pts):
    """Path data for a polyline in relative steps between rounded points: much shorter than absolute pairs."""
    q=[(int(round(x)),int(round(y))) for x,y in pts]; o=f"M{q[0][0]} {q[0][1]}l"
    for (x0,y0),(x1,y1) in zip(q,q[1:]):
        if (x1,y1)!=(x0,y0): o+=(f"{x1-x0}" if o[-1]=="l" or x1-x0<0 else f" {x1-x0}")+(f"{y1-y0}" if y1-y0<0 else f" {y1-y0}")
    return o
def thin(pts,step=3.5):
    out=[pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>=step: out.append(p)
    out.append(pts[-1]); return out
def pl(pts,w,close=False):
    if len(pts)>1: d.path(rel(thin(pts,2.5))+("z" if close else ""),w)
def occ(pts): d.occlude(rel(thin(list(pts)+[pts[0]],6))+"z")
def shift(poly,dx,dy): return [(x+dx,y+dy) for x,y in poly]
def catmull(pts,n=6,closed=False):
    m=len(pts); out=[]
    for i in range(m if closed else m-1):
        if closed: p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%m],pts[(i+2)%m]
        else: p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(m-1,i+2)]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    if not closed: out.append(pts[-1])
    return out
def T(pts,n=6,closed=False): return catmull([Z(p) for p in pts],n,closed)   # traced photo points -> smooth canvas curve
def inside(poly):
    def f_(x,y):
        c=False; n=len(poly)
        for i in range(n):
            x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1+1e-9)+x1: c=not c
        return c
    return f_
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
def inter(A,B):
    out=[]
    for a,b in A:
        for c,e in B:
            lo,hi=max(a,c),min(b,e)
            if hi>lo: out.append((lo,hi))
    return out
def hatch(ins,outs=(),gap=5,w=W4,ang=45,minlen=2.5,jit=0.0,seed=1,clip=None,phase=None):
    """Parallel hatching at `ang` degrees (45 = lower left to upper right) inside the union of polygons `ins`,
    outside those in `outs`. jit varies the gap a little, as a hand-drawn hatch does."""
    a=math.radians(ang); dx,dy=math.cos(a),-math.sin(a); nx,ny=-dy,dx
    def ivs(poly,c):
        xs=[]
        for i in range(len(poly)):
            (x0,y0),(x1,y1)=poly[i-1],poly[i]; s0=x0*nx+y0*ny-c; s1=x1*nx+y1*ny-c
            if (s0>0)!=(s1>0):
                u=s0/(s0-s1); xs.append((x0+(x1-x0)*u)*dx+(y0+(y1-y0)*u)*dy)
        xs.sort(); return [(xs[k],xs[k+1]) for k in range(0,len(xs)-1,2)]
    pts=[p for q in ins for p in q]
    if not pts: return
    c0=min(x*nx+y*ny for x,y in pts); c1=max(x*nx+y*ny for x,y in pts); r=random.Random(seed); c=c0+gap*0.5 if phase is None else math.floor(c0/gap)*gap+phase; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)]); B=union([v for q in outs for v in ivs(q,c)])
        if clip: A=inter(A,union([v for q in clip for v in ivs(q,c)]))
        for t0,t1 in minus(A,B):
            if t1-t0>minlen:
                x0,y0=int(round(t0*dx+c*nx)),int(round(t0*dy+c*ny)); x1,y1=int(round(t1*dx+c*nx)),int(round(t1*dy+c*ny))
                if (x0,y0)==(x1,y1): continue
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap*(1+r.uniform(-jit,jit))
    if o: d.path(o.replace(" -","-"),w)
def dashes(pts,r,w=W4,on=(10,26),off=(3,8)):
    seg=[]; left=r.uniform(*on); gap=False
    for i in range(1,len(pts)):
        (x0,y0),(x1,y1)=pts[i-1],pts[i]
        if not gap: seg.append((x0,y0))
        left-=math.hypot(x1-x0,y1-y0)
        if left<0:
            if not gap: seg.append((x1,y1)); pl(seg,w)
            seg=[]; gap=not gap; left=r.uniform(*(off if gap else on))
    if not gap and seg: seg.append(pts[-1]); pl(seg,w)
def resample(pts,step):
    out=[pts[0]]; acc=0
    for i in range(1,len(pts)):
        (x0,y0),(x1,y1)=pts[i-1],pts[i]; L=math.hypot(x1-x0,y1-y0); t=0
        while acc+L-t>=step:
            t+=step-acc; acc=0; out.append((x0+(x1-x0)*t/L,y0+(y1-y0)*t/L))
        acc+=L-t
    return out

# ======================================================================== the plate, in perspective
# The rim's top edge is a rounded rectangle on the plate's plane: a homography maps the unit square (u along the
# plate, v from the back to the front) onto the four corners read from the photo (the ends lie outside the photo).
CORN=[Z(p) for p in ((-32,211),(846,133),(866,389),(-56,520))]   # back left, back right, front right, front left
def homog(c):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=c
    sx=x0-x1+x2-x3; sy=y0-y1+y2-y3; dx1=x1-x2; dx2=x3-x2; dy1=y1-y2; dy2=y3-y2
    den=dx1*dy2-dx2*dy1; g=(sx*dy2-dx2*sy)/den; h=(dx1*sy-sx*dy1)/den
    a=x1-x0+g*x1; b=x3-x0+h*x3; c_=x0; dd=y1-y0+g*y1; e=y3-y0+h*y3; ff=y0
    def P(u,v,lift=0.0):
        wq=g*u+h*v+1; return ((a*u+b*v+c_)/wq,(dd*u+e*v+ff)/wq-lift/wq)
    return P
P=homog(CORN)
def rrect(i_u,i_v,ru,rv,lift=0.0,n=10):
    """Rounded rectangle on the plate: inset i_u / i_v from the outer edge, corner radii ru / rv (in u and v)."""
    pts=[]
    for cu,cv,a0 in ((1-i_u-ru,i_v+rv,-90),(1-i_u-ru,1-i_v-rv,0),(i_u+ru,1-i_v-rv,90),(i_u+ru,i_v+rv,180)):
        for k in range(n+1):
            t=math.radians(a0+90*k/n); pts.append(P(cu+ru*math.cos(t),cv+rv*math.sin(t),lift))
    return pts
RU,RV=0.028,0.095
TOP=rrect(0,0,RU,RV)                        # top of the rim
FOOT=rrect(0.004,0.015,RU,RV,-24)           # where the plate stands on the table (lower, a little tucked in)
LIP=rrect(0.022,0.075,RU,RV*0.85)           # the inner edge of the rim, where it slopes down to the flat bottom
FLOOR=rrect(0.034,0.12,RU*0.8,RV*0.7)       # the foot of that slope

# ======================================================================== the table: quiet wood grain
# Long grain lines parallel to the plate's long edges, so they run to the same vanishing point far off to the right;
# two plank seams. Light W4, a few more lines close to the plate.
rg=random.Random(5)
d.layer='back'
VX,VY=Z((5017,-239))                        # where the plate's long edges meet
def gline(y0): return lambda x: y0+(VY-y0)*x/VX
def grain(y0,seed,seam=False):
    r=random.Random(seed); g=gline(y0); ph=r.uniform(0,6); pts=[]
    for x in range(-30,860,26):
        y=g(x)+2.2*math.sin(x/140+ph)+0.8*math.sin(x/37+ph*2)
        pts.append((x,y))
    if seam: pl(pts,W3); return
    dashes(pts,r,W4,on=(160,520),off=(6,22))
ys=[]; y=-40; k=0
while y<660:
    ys.append(y); y+=rg.uniform(13,24)*(1+y/900)
SEAMS=(170,500)
for i,y0 in enumerate(ys):
    if any(abs(y0-sm)<6 for sm in SEAMS): continue
    if rg.random()<(0.85 if 380<y0<560 else 0.5): grain(y0,i)
for i,sm in enumerate(SEAMS): grain(sm,100+i,True); grain(sm+4,110+i,True)
hatch([shift(FOOT,16,10),FOOT],[TOP,FOOT],gap=4.4)   # its shadow on the table, lower right

# ======================================================================== the plate
d.new_layer('plate'); occ(TOP); occ(FOOT)
pl(TOP,W2,True)
# the outer side of the rim shows along the front and round the right end: draw the foot only where it lies below the top
ok=inside(TOP)
seg=[]
for p in FOOT+FOOT[:1]:
    if not ok(p[0],p[1]-2): seg.append(p)
    elif len(seg)>1: pl(seg,W1); seg=[]
    else: seg=[]
if len(seg)>1: pl(seg,W1)
# the outer face of the rim: in light along the front, in shade round the right end (it faces away from the light)
hatch([FOOT],[TOP],gap=5)
hatch([FOOT],[TOP,[(0,0),(690,0),(690,600),(0,600)]],gap=2.4)
pl(LIP,W3,True); pl(FLOOR,W4,True)
# the inner slope of the rim at the back and on the left end faces away from the light
hatch([LIP],[FLOOR,shift(LIP,10,7)],gap=4)

# ======================================================================== the rice balls
def scallop(pts,r,rr=(3.2,5.2)):
    """Bumpy outline of packed rice: small arcs bulging outward between points spaced like grains."""
    q=[(round(x),round(y)) for x,y in resample(pts,r.uniform(*rr))]; o=f"M{q[0][0]} {q[0][1]}"
    for (x0,y0),(x1,y1) in zip(q,q[1:]):
        L=math.hypot(x1-x0,y1-y0)
        if L<1: continue
        rad=round(L*r.uniform(0.55,0.8)); o+=f"a{rad} {rad} 0 0 1 {x1-x0} {y1-y0}"
    return o
def grain_set(poly,r,sp=6.2):
    """Grain centres packed over the shape (dart throwing with a minimum spacing), each with an angle and a length."""
    ok=inside(poly); xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; cell={}; out=[]
    for _ in range(int((max(xs)-min(xs))*(max(ys)-min(ys))/sp/sp*6)):
        x=r.uniform(min(xs),max(xs)); y=r.uniform(min(ys),max(ys))
        if not ok(x,y): continue
        gx,gy=int(x//sp),int(y//sp)
        if any(math.hypot(x-q[0],y-q[1])<sp for i in (-1,0,1) for j in (-1,0,1) for q in cell.get((gx+i,gy+j),())): continue
        cell.setdefault((gx,gy),[]).append((x,y))
        a=r.uniform(-0.8,0.8)+(0 if r.random()<0.55 else math.pi/2); out.append((x,y,a,r.uniform(2.6,3.5)))
    return out
def grain_arc(g):
    """The half of a grain's outline away from the light (lower right), drawn tip to tip."""
    x,y,a,L=g; ex,ey=L*math.cos(a),L*math.sin(a)
    if ey<0 or (ey==0 and ex<0): ex,ey=-ex,-ey          # go so the sweep falls on the lower-right side
    sw=0 if ey-ex>0 else 1
    x0,y0=round(x-ex),round(y-ey); x1,y1=round(x+ex),round(y+ey)
    rc=round(1.25*math.hypot(x1-x0,y1-y0)/2)       # a circular arc with the same bulge as a half oval: shorter to write
    return f"M{x0} {y0}a{rc} {rc} 0 0 {sw} {x1-x0} {y1-y0}".replace(" -","-")
def grain_hole(g,pad=1.0):
    x,y,a,L=g; ca,sa=math.cos(a),math.sin(a)
    return [(x+(L+pad)*math.cos(t)*ca-(L*0.5+pad)*math.sin(t)*sa,y+(L+pad)*math.cos(t)*sa+(L*0.5+pad)*math.sin(t)*ca) for t in [k*math.pi/4 for k in range(8)]]
def dist_to(poly):
    def f_(x,y):
        best=1e9
        for (x0,y0),(x1,y1) in zip(poly,poly[1:]+poly[:1]):
            vx,vy=x1-x0,y1-y0; L=vx*vx+vy*vy or 1; t=max(0,min(1,((x-x0)*vx+(y-y0)*vy)/L))
            best=min(best,math.hypot(x-x0-t*vx,y-y0-t*vy))
        return best
    return f_

def bow(P,r):
    """Push the panel's left and right sides outward a little and let its lower edge sag with the rounded base."""
    cx=sum(p[0] for p in P)/len(P); xs=[p[0] for p in P]; ys=[p[1] for p in P]; w=max(xs)-min(xs); y0,y1=min(ys),max(ys)
    out=[]
    for x,y in P:
        t=(y-y0)/(y1-y0); u=(x-cx)/(w/2)
        side=math.sin(math.pi*t)*5*u*abs(u)**3                         # bulge at mid-height of the side edges
        sag=max(0,t-0.8)/0.2*4*(1-u*u)                                   # the bottom edge curves down in the middle
        out.append((x+side,y+sag))
    return out
def onigiri(name,sil,ridge,nori,back,seed):
    """sil: outline clockwise from the apex; ridge: the turn from the front face to the side face away from the light
    (apex down to the nori's right edge); nori: the band of seaweed; back: the nori showing over the far shoulder."""
    r=random.Random(seed)
    S=T(sil,5,True); R=T(ridge,5); N=T(nori,5,True)
    # its shadow on the plate, toward the lower right
    d.layer='plate'
    hatch([shift(S,26,12)],[S],gap=3.8,seed=seed,clip=[TOP])
    hatch([shift(S,9,5)],[S],gap=2.3,seed=seed,clip=[TOP])
    d.new_layer(name); occ(S)
    # the side face: between the ridge and the right-hand part of the outline
    jb=min(range(len(S)),key=lambda j:(S[j][0]-R[-1][0])**2+(S[j][1]-R[-1][1])**2)
    SIDE=S[:jb+1]+R[::-1]; FRONT=R+S[jb+1:]
    sd=dist_to(S); rd=dist_to(R+R[::-1]); okS=inside(SIDE)
    ytop=min(y for x,y in S); ybot=max(y for x,y in S)
    G=grain_set(S,r)
    shade=[]; o=""
    for g in G:
        x,y=g[0],g[1]; e=max(0,1-sd(x,y)/12); lo=(y-ytop)/(ybot-ytop)
        if okS(x,y) or rd(x,y)<5: shade.append(g); o+=grain_arc(g)   # every grain shows in the shade
        elif r.random()<0.15+0.35*e+0.15*max(0,lo-0.5): o+=grain_arc(g)   # few on the lit faces, more where they turn away
    d.path(o,W4)
    holes=[grain_hole(g) for g in shade]
    # shade on the side face, built up in layers: light near the soft ridge, darker toward the far edge and the bottom
    hatch([SIDE],holes,gap=6,seed=seed,phase=0)
    hatch([SIDE],holes+[shift(FRONT,12,4)],gap=6,seed=seed,phase=3)
    hatch([SIDE],holes+[shift(S,-12,-10)],gap=6,seed=seed,phase=1.5)
    hatch([S],holes+[shift(S,-7,-7),SIDE],gap=4,seed=seed+2)   # the front turning away along its lower right
    # outline: heavier on the shade side
    d.path(scallop(S[3:jb+1],r),W1); d.path(scallop(S[jb:]+S[:4],r),W2)
    # the nori over the far shoulder
    B=T(back,4,True); hatch([B],gap=1.6,ang=45); hatch([B],gap=2.0,ang=-45)
    # the band of nori: a front panel (traced) whose sides bow out with the rice, and a strip wrapping round onto the
    # side face, foreshortened, out to near the outline
    F=bow(T(nori,5,True),r)
    okF=inside(F); sdS=dist_to(S)
    jr=max(range(len(F)),key=lambda j:F[j][0]-0.3*F[j][1])            # the front panel's upper right corner
    jl=max(range(len(F)),key=lambda j:F[j][0]+0.5*F[j][1])            # its lower right corner
    fold=F[jr:jl+1] if jr<jl else F[jr:]+F[:jl+1]
    outer=[]
    for x,y in fold:                                                  # out toward the outline, about 55% of the way
        xe=x
        while inside(S)(xe+1,y) and xe<x+200: xe+=1
        outer.append((x+(xe-x-6)*0.6,y+((xe-x)*0.18)))
    outer[0]=(outer[0][0],outer[0][1]+6)                              # the top edge drops as it turns away
    WRAP=fold+outer[::-1]
    d.new_layer(name+'n'); occ(F); occ(WRAP)
    N=F
    xs=[p[0] for p in F]; ys=[p[1] for p in F]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    # crinkles: little ridges in the thin sheet, each a white crease with a dark wavy line on its shaded side
    creases=[]; dark=""
    for _ in range(36):
        x=r.uniform(x0,x1); y=r.uniform(y0,y1)
        if not okF(x,y): continue
        lit=1-((x-x0)/(x1-x0)*0.55+(y-y0)/(y1-y0)*0.45)
        a=r.uniform(-0.5,0.5)+(math.pi/2 if r.random()<0.3 else 0); L=r.uniform(7,16); ph=r.uniform(0,6)
        c=[(x+t*math.cos(a)-1.3*math.sin(t*0.7+ph)*math.sin(a),y+t*math.sin(a)+1.3*math.sin(t*0.7+ph)*math.cos(a)) for t in range(0,int(L),2)]
        if len(c)<3: continue
        if r.random()<0.35+0.6*lit: creases.append([(px,py-1.1) for px,py in c]+[(px,py+0.7) for px,py in c[::-1]])
        dark+=rel(shift(c,0.8,2.2))
    hatch([F,WRAP],creases,gap=3.2,ang=48,jit=0.15,seed=seed)        # the dark base of the sheet
    ph=r.uniform(0,6); edge=[]
    for k in range(13):
        t=k/12; edge.append((x0-4+(x1-x0)*0.6*t+5*math.sin(t*9+ph),y0+(y1-y0)*0.68*(1-t)-4+4*math.sin(t*13+ph*2)))
    hatch([F,WRAP],creases+[edge+[(x0-10,y0-10)]],gap=3.4,ang=-38,jit=0.25,seed=seed+3)   # darker away from the lit corner
    hatch([F],creases+[shift(F,-9,-3)],gap=3.4,ang=-38,jit=0.2,seed=seed+5,phase=1.7)     # darker toward the turn
    # the strip on the side face: close lines along the fold, foreshortened, the darkest part of the picture
    hatch([WRAP],creases,gap=3.0,ang=80,seed=seed+4)
    hatch([WRAP],[shift(WRAP,-7,0)],gap=3.0,ang=80,seed=seed+4,phase=1.5)
    d.path(dark,W4)
    rim=(F[jl:]+F[:jr+1]) if jr<jl else F[jl:jr+1]                   # the outline of the front panel minus the fold
    pl([fold[0]]+[outer[0]]+outer[1:]+[fold[-1]],W2)
    pl([(x+r.uniform(-0.8,0.8),y+r.uniform(-0.8,0.8)) for x,y in resample(rim,4)],W2)
    # a few short white creases along the lit top edge where the sheet lifts a little

LEFT=[(212,82),(240,85),(262,96),(285,115),(302,135),(322,150),(338,170),(348,190),(362,212),(375,235),(388,262),
      (398,292),(404,325),(402,360),(392,395),(375,415),(352,430),(300,436),(200,437),(110,433),(80,420),(58,402),
      (40,375),(32,340),(33,305),(40,272),(50,245),(64,222),(80,200),(100,178),(122,150),(145,118),(168,98),(190,86)]
LRID=[(212,82),(256,150),(296,205),(318,244),(332,300),(343,360),(352,430)]
LNORI=[(66,252),(100,257),(150,265),(200,272),(235,275),(255,270),(285,258),(318,244),(326,270),(332,295),(340,330),
       (345,370),(348,400),(351,430),(300,434),(250,434),(200,434),(150,433),(95,429),(88,410),(80,385),(70,355),(62,320),(60,290),(63,265)]
LBACK=[(299,133),(316,143),(332,158),(343,175),(348,190),(341,186),(330,170),(316,156),(301,142)]
RIGHT=[(625,24),(650,30),(672,45),(690,70),(705,95),(715,120),(728,150),(742,180),(752,210),(760,240),(763,275),
       (760,310),(750,345),(730,372),(705,388),(680,398),(652,401),(600,384),(550,364),(500,344),(450,322),(432,312),
       (418,300),(408,282),(406,262),(412,240),(424,215),(440,190),(458,165),(478,135),(500,105),(522,80),(548,55),(575,36),(600,26)]
RRID=[(625,24),(652,92),(670,150),(680,192),(676,240),(670,300),(662,360),(654,398)]
RNORI=[(462,155),(500,160),(540,166),(580,174),(620,182),(655,188),(680,192),(676,230),(672,270),(666,320),(660,360),
       (654,397),(620,388),(580,376),(540,362),(500,346),(465,331),(440,316),(432,300),(430,270),(434,240),(440,210),(450,180)]
RBACK=[(706,108),(714,122),(722,140),(727,150),(721,149),(714,133),(706,118)]
onigiri('far',RIGHT,RRID,RNORI,RBACK,11)
onigiri('near',LEFT,LRID,LNORI,LBACK,3)
save(d,"tokyo-onigiri",QUIZ)
