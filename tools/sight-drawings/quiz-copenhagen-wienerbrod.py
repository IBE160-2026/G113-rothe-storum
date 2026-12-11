from lib import *
# Reference photo: File:Spandauer med creme.JPG by Nillerdk (CC BY 3.0), https://commons.wikimedia.org/wiki/File:Spandauer_med_creme.JPG
# Quiz picture for copenhagen-q06 (Story 5.2, D1/D3). One Danish pastry, a spandauer, on an octagonal plate on a
# wooden table, seen from above at an angle as in the photo: laminated dough with its corners folded in, a mound of
# vanilla custard in the middle, a thick ribbon of white icing with drips over the edges, and chopped hazelnuts.
# The shapes are traced from the photo (photo pixels x 0.66, moved 5 left and 10 up, give canvas coordinates).
# Light from the upper left: shade is 45-degree hatching, denser in deeper shade.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
def i_(v): return str(int(round(v)))
def rel(pts):
    """Path data for a polyline in relative steps between rounded points: much shorter than absolute pairs."""
    q=[(int(round(x)),int(round(y))) for x,y in pts]; o=f"M{q[0][0]} {q[0][1]}l"
    for (x0,y0),(x1,y1) in zip(q,q[1:]):
        if (x1,y1)!=(x0,y0): o+=(f"{x1-x0}" if o[-1]=="l" or x1-x0<0 else f" {x1-x0}")+(f"{y1-y0}" if y1-y0<0 else f" {y1-y0}")
    return o
def pl(pts,w,close=False):
    if len(pts)<2: return
    d.path(rel(pts)+("z" if close else ""),w)
def thin(pts,step=3.5):
    """Drop points closer than step to the previous one (smaller paths, same look)."""
    out=[pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>=step: out.append(p)
    out.append(pts[-1]); return out
def occ(pts,step=8): d.occlude(rel(thin(list(pts)+[pts[0]],step))+"z")
def smooth(poly,n=2,closed=True):
    for _ in range(n):
        q=[] if closed else [poly[0]]
        m=len(poly) if closed else len(poly)-1
        for i in range(m):
            (x0,y0),(x1,y1)=poly[i],poly[(i+1)%len(poly)]
            q+=[(0.75*x0+0.25*x1,0.75*y0+0.25*y1),(0.25*x0+0.75*x1,0.25*y0+0.75*y1)]
        poly=q if closed else q+[poly[-1]]
    return poly
def shift(poly,dx,dy): return [(x+dx,y+dy) for x,y in poly]
def ivs(poly,c):
    """Stretches of the line x+y=c inside poly (even-odd); poly may be a tuple of loops (a ribbon between two)."""
    xs=[]
    for loop in (poly if isinstance(poly,tuple) else (poly,)):
      for i in range(len(loop)):
        (x0,y0),(x1,y1)=loop[i-1],loop[i]; s0=x0+y0-c; s1=x1+y1-c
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
def hatch45(ins,outs=(),gap=5,w=W4,minlen=2.5):
    """45-degree hatching (lower left to upper right) inside the union of polygons `ins`, outside those in `outs`."""
    pts=[p for q in ins for lp in (q if isinstance(q,tuple) else (q,)) for p in lp]
    if not pts: return
    c0=min(x+y for x,y in pts); c1=max(x+y for x,y in pts); c=c0+gap*0.5; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)]); B=union([v for q in outs for v in ivs(q,c)])
        for a,b in minus(A,B):
            if b-a>minlen/1.41:
                x0,y0,x1,y1=int(round(a)),int(round(c-a)),int(round(b)),int(round(c-b))
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)
def dashes(pts,r,w=W4,on=(10,26),off=(3,8)):
    """Broken line along a polyline: the flaky edge of one laminated layer."""
    seg=[]; left=r.uniform(*on); gap=False
    for i in range(1,len(pts)):
        (x0,y0),(x1,y1)=pts[i-1],pts[i]
        if not gap: seg.append((x0,y0))
        left-=math.hypot(x1-x0,y1-y0)
        if left<0:
            if not gap: seg.append((x1,y1)); pl(thin(seg,5),w)
            seg=[]; gap=not gap; left=r.uniform(*(off if gap else on))
    if not gap and seg: seg.append(pts[-1]); pl(thin(seg,5),w)
def catmull(pts,n=6):
    out=[]
    for i in range(len(pts)-1):
        p0,p1,p2,p3=pts[max(0,i-1)],pts[i],pts[i+1],pts[min(len(pts)-1,i+2)]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out
def ccat(pts,n=6):
    """Closed smooth curve through pts (Catmull-Rom)."""
    m=len(pts); out=[]
    for i in range(m):
        p0,p1,p2,p3=pts[i-1],pts[i],pts[(i+1)%m],pts[(i+2)%m]
        for k in range(n):
            t=k/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*(2*p1[j]+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    return out
def offset(pts,dist):
    """Open polyline moved sideways by dist (positive: to the right of the direction of travel)."""
    out=[]
    for j in range(len(pts)):
        a,b=pts[max(0,j-1)],pts[min(len(pts)-1,j+1)]; tx,ty=b[0]-a[0],b[1]-a[1]; m=math.hypot(tx,ty) or 1
        out.append((pts[j][0]-ty/m*dist,pts[j][1]+tx/m*dist))
    return out
def arc(pts,n=6): return catmull(pts,n)
rg=random.Random(7)
# Everything is traced in photo-based coordinates, then drawn a little smaller and centred (zoomed out to 0.87 round
# the middle of the plate), so the whole plate fits on the page with some table round it.
ZS=0.87
def Z(p): return (400+ZS*(p[0]-412),300+ZS*(p[1]-290))
def tz(q): return tuple([Z(p) for p in lp] for lp in q) if isinstance(q,tuple) else [Z(p) for p in q]
_pl,_hatch=pl,hatch45
def pl(pts,w,close=False): _pl([Z(p) for p in pts],w,close)
def occ(pts,step=8): d.occlude(rel(thin([Z(p) for p in pts]+[Z(pts[0])],step))+"z")
def hatch45(ins,outs=(),gap=5,w=W4): _hatch([tz(q) for q in ins],[tz(q) for q in outs],gap,w)

# ======================================================================== the table: a few quiet lines of wood grain
d.layer='back'
for k,y0 in enumerate((-20,-12,90,200,208,330,450,458,560,650)):
    pts=[(x,y0-0.11*x+4*math.sin(x/90+k*1.7)+2*math.sin(x/23+k)) for x in range(-60,880,12)]
    dashes(pts,rg,W4,on=(30,120),off=(60,200))

# ======================================================================== the plate
# A regular octagon (flat side at the back) seen at the photo's angle: depth is squashed to 0.71, so opposite sides
# stay parallel. The rim, its inner edge and the well are all centred on the same point.
PCX,PCY,PR,PSQ=412,290,412,0.71
def octo(R,cut=0.10,h=0):
    v=[(R*math.cos(math.radians(22.5+45*k)),R*math.sin(math.radians(22.5+45*k))) for k in range(8)]; out=[]
    for i in range(8):                       # cut each corner the same amount, then round it
        (x0,y0),(x1,y1),(x2,y2)=v[i-1],v[i],v[(i+1)%8]
        out+=[(x1+(x0-x1)*cut,y1+(y0-y1)*cut),(x1,y1),(x1+(x2-x1)*cut,y1+(y2-y1)*cut)]
    return [(PCX+x,PCY+PSQ*y+h) for x,y in smooth(out,3)]
plate=octo(PR); base=octo(PR,h=10)
hatch45([shift(base,12,12)],[plate,base],gap=4)              # its shadow on the table, lower right
d.new_layer('plate'); occ(plate); occ(base)
pl(thin(plate,3),W2,True)
near=[q[1]>PCY+40 for q in plate]; k0=next(i for i in range(len(near)) if near[i] and not near[i-1])
pl([base[(k0+j)%len(base)] for j in range(len(base)) if near[(k0+j)%len(base)]],W3)   # the plate's thickness along its near edges
lip=octo(PR-26,0.11)                                         # the inner edge of the flat rim
pl(thin(lip,3),W4,True)
WELL=[(PCX+300*math.cos(t),PCY+PSQ*300*math.sin(t)) for t in [k*math.pi/60 for k in range(120)]]
pl(thin(WELL,3),W3,True)
hatch45([WELL],[shift(WELL,12,13)],gap=6)                    # the inner slope of the rim on the far side is in shade
DPTS=[(170,250),(170,205),(177,170),(190,140),(210,115),(238,96),(270,82),(305,66),(340,55),(380,49),(415,48),
      (445,52),(470,62),(495,80),(518,96),(560,108),(585,115),(610,135),(628,165),(638,200),(640,240),(636,280),
      (625,315),(605,345),(575,372),(540,394),(500,413),(460,426),(420,432),(380,431),(345,424),(310,410),(280,395),
      (250,377),(225,356),(203,330),(186,302),(175,276)]
rb=random.Random(4)
def lumpy(pts,amp):
    """Push the outline in and out a little: puffed, uneven layers of dough."""
    cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts); out=[]
    for x,y in pts:
        k=1+rb.uniform(-amp,amp)/math.hypot(x-cx,y-cy); out.append((cx+(x-cx)*k,cy+(y-cy)*k))
    return out
# the four corners of the square of dough are folded in to the middle: deep creases between four puffed lobes
CREASES=[[(290,404),(288,376),(296,344),(318,310)],[(462,428),(472,396),(474,356),(466,316)],
         [(520,98),(512,112),(500,128),(488,142)],[(204,124),(236,134),(270,146),(312,164)]]
CX,CY=405,240
def pinch(pts):
    out=[]
    for x,y in pts:
        k=0
        for c_ in CREASES:
            dd=math.hypot(x-c_[0][0],y-c_[0][1]); k=max(k,max(0,1-dd/40))
        f_=1-8*k*k/math.hypot(x-CX,y-CY); out.append((CX+(x-CX)*f_,CY+(y-CY)*f_))
    return out
DOUGH=ccat(pinch(lumpy(DPTS,5)),5)
hatch45([shift(DOUGH,24,16)],[DOUGH],gap=4.5)                # the pastry's shadow on the plate
hatch45([shift(DOUGH,8,5)],[DOUGH],gap=2.4)

# ======================================================================== the dough
# the back corner that stands up, curling, behind the rest
d.new_layer('flap')
FLAP=ccat([(512,100),(520,82),(538,70),(562,66),(586,70),(596,80),(588,92),(580,108),(560,116),(530,112)],5)
occ(FLAP); pl(thin(FLAP,3),W2,True)
for k in (1,2):        # its layered edge
    pl(arc([(526+3*k,80+5*k),(548,70+5*k),(572,70+4*k),(588,80+3*k)]),W4)
hatch45([FLAP],[shift(FLAP,-6,-6)],gap=2.6)                  # browned, crisp edge
d.new_layer('dough'); occ(DOUGH); pl(thin(DOUGH,3),W1,True)
# laminated layers on the cut edges: many thin, uneven sheets following the edge, some peeling apart
n=len(DOUGH)
CREASE_PTS=[arc(c_) for c_ in CREASES]
def idx(x,y): return min(range(n),key=lambda j:(DOUGH[j][0]-x)**2+(DOUGH[j][1]-y)**2)
def part(x0,y0,x1,y1):
    i0,i1=idx(x0,y0),idx(x1,y1); return DOUGH[i0:i1+1] if i0<i1 else DOUGH[i0:]+DOUGH[:i1+1]
def face(lower,dx,dy,n_,seed):
    """Laminated layers across a whole face of the dough: lines between the cut edge (lower) and the same edge moved
    by (dx,dy), closer together toward the top of the face as it rounds away; long and unbroken near the edge,
    shorter and sparser higher up, each a little wavy, the way thin sheets of baked dough lie."""
    r=random.Random(seed); t=0.0
    for k in range(n_):
        t+=(0.9/n_)*r.uniform(0.6,1.4)*(1.6-1.1*k/n_)
        if t>0.95: break
        ph=r.uniform(0,6); f=r.uniform(0.25,0.5); a=r.uniform(0.6,1.5)
        line=[(x+dx*t+a*math.sin(j*f+ph)*0.3,y+dy*t+a*math.sin(j*f+ph)) for j,(x,y) in enumerate(lower)]
        piece=[]
        for p_ in line+[None]:      # the layers stop at the creases: each lobe has its own
            if p_ and min(math.hypot(p_[0]-q[0],p_[1]-q[1]) for c_ in CREASE_PTS for q in c_)>6: piece.append(p_); continue
            if len(piece)>2: dashes(piece,r,W4,on=(30-20*t,90-60*t),off=(3+10*t,10+25*t))
            piece=[]
dok=inside(shift(DOUGH,0,0))
def lobe(cx,cy,rx,ry,a0,a1,seed,n_=7):
    """One puffed lobe of folded dough: its layers show as nested, uneven arcs round the lobe, as at the end of a
    croissant, packed closer toward the outside where the dough is cut."""
    r=random.Random(seed); k=0.95
    for i in range(n_):
        ph=r.uniform(0,6); pts=[]
        for j in range(61):
            t=math.radians(a0+(a1-a0)*j/60); w=1+0.03*math.sin(j*0.4+ph)+r.uniform(-0.014,0.014)+0.02*math.sin(j*1.7+ph)
            x,y=cx+rx*k*w*math.cos(t),cy+ry*k*w*math.sin(t)
            if dok(x,y): pts.append((x,y))
            elif len(pts)>2: dashes(pts,r,W4,on=(8,30),off=(3,12)); pts=[]
            else: pts=[]
        if len(pts)>2: dashes(pts,r,W4,on=(8,30),off=(3,12))
        k-=r.uniform(0.03,0.10)*(0.6+0.8*i/n_)
lobe(228,300,62,88,60,240,1,14)           # left
lobe(372,345,92,84,10,175,2,16)           # front, left of the middle
lobe(540,328,98,82,0,160,3,16)            # front, right
lobe(586,222,56,104,-80,90,4,13)          # right
lobe(300,140,110,70,140,330,5,9)          # top left, under the icing
lobe(500,140,90,62,200,370,6,9)           # top right, behind the custard
face(part(452,52,520,98),-8,26,4,4)             # the crisp top edge
CUST=ccat([(300,225),(304,190),(318,160),(340,140),(370,128),(405,124),(445,127),(480,136),(505,152),(518,175),(522,205),
           (518,240),(505,268),(480,287),(445,298),(400,300),(360,293),(328,275),(308,252)],5)
rt=random.Random(12)
for k,dist in enumerate((6,12,19,27,36,46)):    # the flaky top of the dough round the custard
    ring=offset(CUST+CUST[:1],-dist)
    dashes([p for p in ring if p[1]<250-k*8 or p[0]<330],rt,W4,on=(14,40),off=(6,20))
for c in CREASE_PTS:                                       # the creases, with deep shade on their far side
    pl(thin(c),W3); hatch45([c+[(x+5+3*math.sin(j/len(c)*math.pi),y) for j,(x,y) in enumerate(c)][::-1]],gap=2.2)
# browned, crisp tips along the top edge
TIP=[(430,50),(452,53),(474,63),(496,80),(516,96)]
tip=arc(TIP); hatch45([tip+[(x-6,y+9) for x,y in tip][::-1]],gap=2.4)
tip2=arc([(196,130),(212,114),(236,100)]); hatch45([tip2+[(x+7,y+7) for x,y in tip2][::-1]],gap=2.6)
# the side away from the light
hatch45([DOUGH],[shift(DOUGH,-26,-26)],gap=6)
hatch45([DOUGH],[shift(DOUGH,-6,-6)],gap=3)

# ======================================================================== the custard
d.new_layer('custard')
occ(CUST); pl(thin(CUST,3),W3,True)

hatch45([CUST],[shift(CUST,-30,-30)],gap=6)                  # the mound turning away from the light


# ======================================================================== the icing: one thick ribbon with drips
d.new_layer('icing')
def drip(edge,x,y,ln,w):
    """Run a drip of icing down from the point of the edge nearest (x,y)."""
    j=min(range(len(edge)),key=lambda k:(edge[k][0]-x)**2+(edge[k][1]-y)**2); ex,ey=edge[j]
    a=max(0,j-3); b=min(len(edge)-1,j+3)
    shape=arc([edge[a],(ex-w*0.55,ey+ln*0.45),(ex-w*0.4,ey+ln),(ex,ey+ln+w*0.45),(ex+w*0.4,ey+ln),(ex+w*0.5,ey+ln*0.4),edge[b]],5)
    return edge[:a]+shape+edge[b+1:]
def ribbon(CL,WD,drips=(),seed=1):
    """A thick, uneven ribbon of icing along CL (widths WD at the points), rounded at both ends, with drips."""
    c=catmull(CL,6); m=len(c); r=random.Random(seed); ph=r.uniform(0,6)
    def wd(j):
        t=j/(m-1)*(len(WD)-1); i=min(int(t),len(WD)-2); u=t-i; return WD[i]*(1-u)+WD[i+1]*u
    L_=[];R_=[]
    for j in range(m):
        a,b=c[max(0,j-1)],c[min(m-1,j+1)]; tx,ty=b[0]-a[0],b[1]-a[1]; mm=math.hypot(tx,ty) or 1
        w=wd(j)/2*(1+0.13*math.sin(j*0.5+ph)+0.07*math.sin(j*1.4+ph*2))
        L_.append((c[j][0]-ty/mm*w,c[j][1]+tx/mm*w)); R_.append((c[j][0]+ty/mm*w,c[j][1]-tx/mm*w))
    for x,y,ln,w in drips:
        if min((p[1] for p in L_ if abs(p[0]-x)<20),default=1e9)>min((p[1] for p in R_ if abs(p[0]-x)<20),default=1e9): L_=drip(L_,x,y,ln,w)
        else: R_=drip(R_,x,y,ln,w)
    return smooth(L_+R_[::-1],1)
ICE=[ribbon([(468,104),(448,80),(420,66),(390,61),(355,63),(320,71),(290,84),(260,96),(232,106),(212,122),(205,144),(206,162)],
            [10,40,54,58,56,52,46,40,36,34,30,16],((470,112,12,10),),1),
     ribbon([(212,186),(214,210),(222,234),(242,254),(270,268),(300,283),(332,297),(372,304),(420,303),(466,298),(500,294)],
            [14,26,30,30,30,30,28,28,28,24,10],((296,300,46,30),(408,320,26,20),(462,312,14,13)),2),
     ccat([(548,190),(566,179),(590,180),(608,192),(617,214),(616,240),(612,262),(616,282),(608,296),(598,290),(590,282),
           (572,296),(552,300),(538,292),(546,276),(560,262),(568,244),(562,226),(550,212),(543,200)],4)]   # the blob on the right
for k,ice in enumerate(ICE):
    occ(ice); ok=inside(ice); edge=thin(ice,3); m=len(edge)
    dark=[not ok(x+5,y+5) for x,y in edge]                   # lower right: the side away from the light
    lit=[not ok(x-5,y-5) for x,y in edge]
    gaps=set()
    for g in (0.2,0.6):                                      # gloss: the lit edge breaks where light catches it
        ytop=min(y for x,y in edge)+0.35*(max(y for x,y in edge)-min(y for x,y in edge))
        j0=next((j for j in range(int(g*m),m) if lit[j] and not dark[j] and edge[j][1]<ytop),None)
        if j0 is not None: gaps.update(range(j0,min(m,j0+3)))
    seg=[];heavy=None
    for j,p in enumerate(edge+edge[:1]):
        jj=j%m; hv=dark[jj]
        if jj in gaps:
            if len(seg)>1: pl(seg,W1 if heavy else W2)
            seg=[];heavy=None; continue
        if heavy is not None and hv!=heavy:
            seg.append(p); pl(seg,W1 if heavy else W2); seg=[p]
        else: seg.append(p)
        heavy=hv
    if len(seg)>1: pl(seg,W1 if heavy else W2)
    hatch45([ice],[shift(ice,-6,-6)],gap=3)                  # the thick icing's own rounded underside
for seg in ([(300,57),(340,49),(380,47)],[(206,130),(200,146)],[(562,186),(584,184),(598,196)],
            [(330,296),(372,302),(410,302)],[(232,242),(252,256)]):
    pl(arc(seg),W4)                                          # a glint along the lit edge of the glossy icing

# ======================================================================== chopped hazelnuts
d.new_layer('nuts')
rn=random.Random(9)
for x,y,r,ang,sq_ in ((392,146,19,0.5,0.55),(431,172,11,-0.9,0.7),(364,204,14,1.7,0.5),(476,176,22,0.15,0.6),
                      (494,193,10,-1.2,0.75),(503,222,13,0.8,0.5),(594,158,21,-0.25,0.6),(186,150,12,1.1,0.65)):
    ca,sa=math.cos(ang),math.sin(ang)
    def q(u,v): return (x+(u*ca-v*sa), y+(u*sa+v*ca)*sq_)
    rad=[r*rn.uniform(0.78,1.05) for _ in range(8)]
    o=ccat([q(rad[k]*math.cos(t),rad[k]*math.sin(t)) for k,t in enumerate([k*2*math.pi/8 for k in range(8)])],3)
    edge=[(px,py+3.5) for px,py in o if py>y-1]
    occ(o+[(px,py+3.5) for px,py in o[::-1]],3)
    pl(o,W3,True); pl(edge,W4)                               # a slice of roasted hazelnut
    a0=rn.uniform(0,6)
    pl([q(r*0.62*math.cos(t),r*0.62*math.sin(t)) for t in [a0+k*0.25 for k in range(9)]],W4)   # part of the brown skin's edge
    hatch45([o],[shift(o,-r*0.3,-r*0.3)],gap=1.9)            # the skin on the side away from the light
save(d,"copenhagen-wienerbrod",QUIZ)
