# Reference photo: File:マリトッツォ.jpg by ノボホショコロトソ (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:%E3%83%9E%E3%83%AA%E3%83%88%E3%83%83%E3%83%84%E3%82%A9.jpg
# Quiz picture for rome-q09 (Story 5.2, D1/D3). One maritozzo, a soft sweet bun split open and packed with whipped
# cream, on a small round plate near the front edge of a round cafe table, zoomed out so the bun takes about 38 % of
# the width. The bun is traced from the photo seen from the side (photo pixels x 0.37, see P()): the domed top half
# tilted back, three tiers of piped cream, the rounded bottom half. The plastic box of the photo is left out.
# Light from the upper left: shade is 45-degree hatching, denser in deeper shade.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
S=0.30*0.88
BX=318                                                              # the bun a little left of centre, the cup to the right
def P(px,py): return (BX+S*(px-590),440+S*(py-865))
def PP(pts): return [P(x,y) for x,y in pts]
def rel(pts):
    """Path data for a polyline in relative steps between rounded points."""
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
def occ(pts): d.occlude(rel(thin(list(pts)+[pts[0]],5))+"z")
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
        (x0,y0),(x1,y1)=poly[i-1],poly[i]; s0=x0+y0-c; s1=x1+y1-c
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
    """45-degree hatching (lower left to upper right) inside the union of polygons ins, outside those in outs."""
    pts=[p for q in ins for p in q]; c0=min(x+y for x,y in pts); c1=max(x+y for x,y in pts); c=c0+gap*0.5; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)]); B=union([v for q in outs for v in ivs(q,c)])
        for a,b in minus(A,B):
            if b-a>minlen/1.41:
                x0,y0,x1,y1=int(round(a)),int(round(c-a)),int(round(b)),int(round(c-b))
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)
def band(a,b):
    """Closed polygon between two open polylines a (top) and b (bottom), both running left to right."""
    return a+b[::-1]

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

# ======================================================================== the plate
d.new_layer('plate')
PCX,PCY,PRX,PRY=BX,430,144,40.5
RIM=ell(PCX,PCY,PRX,PRY); NEAR=ell(PCX,PCY+6,PRX,PRY,64,0,math.pi)
hatch45([shift(RIM,16,9)],[RIM,shift(RIM,0,6)],gap=3)             # its shadow on the table, lower right
occ(RIM); occ(shift(RIM,0,6))
pl(RIM,W2,True); pl(NEAR,W2)                                       # rim and its thickness along the near edge
pl([NEAR[0],RIM[0]],W2); pl([NEAR[-1],RIM[len(RIM)//2]],W2)
WELL=ell(PCX,PCY+3,PRX-28,PRY-10)
pl(WELL,W3,True)
hatch45([WELL],[shift(WELL,10,6)],gap=4.5)                         # far inner slope of the rim, in shade
# ======================================================================== the bun, traced from the photo
# bottom half: its top is hidden in the cream
LOW=ccat(PP([(198,548),(180,640),(195,720),(235,790),(300,832),(400,856),(520,866),(650,862),(760,845),(860,800),
             (920,730),(945,640),(950,560),(935,500),(910,484),(700,560),(400,580)]),5)
# top half: the glazed dome, tilted back, with its pale cut face showing underneath
CAP=ccat(PP([(230,256),(250,200),(290,145),(350,100),(430,70),(530,55),(620,52),(720,65),(810,100),(880,150),
             (930,210),(970,270),(996,330),(985,352),(955,366),(900,358),(800,336),(700,316),(600,300),(480,296),
             (370,300),(290,302),(244,290)]),5)
# the cream: the traced outline, let out a little to the sides so it bulges past the bread, then made billowy:
# soft, uneven lobes along the front face (none under the lid, where it is pressed flat)
CR0=ccat(PP([(330,296),(262,300),(252,362),(234,404),(212,448),(196,500),(192,555),(208,605),(258,636),(350,656),
             (450,668),(560,672),(680,660),(800,636),(884,606),(940,566),(938,515),(918,470),(910,440),(870,400),
             (850,372),(800,344),(600,300)]),8)
cx0=P(567,0)[0]; CR0=[(cx0+(x-cx0)*1.05,y) for x,y in CR0]
rb=random.Random(11); CREAM=[]; tacc=0; lam=rb.uniform(28,40); ph=0
for j,(x,y) in enumerate(CR0):
    a,b=CR0[j-1],CR0[(j+1)%len(CR0)]; tx,ty=b[0]-a[0],b[1]-a[1]; m=math.hypot(tx,ty) or 1
    if j: tacc+=math.hypot(x-CR0[j-1][0],y-CR0[j-1][1])
    if tacc>lam: tacc-=lam; lam=rb.uniform(26,42)
    free=y>P(0,330)[1]                                               # below the lid
    bump=(3.2*math.sin(math.pi*min(1,tacc/lam))) if free else 0
    CREAM.append((x-ty/m*bump,y+tx/m*bump))                          # outward normal (the loop runs anticlockwise on screen)
SH=ell(*P(600,866),S*430,S*62)
hatch45([shift(SH,26,7)],[LOW],gap=2.8)                            # the bun's shadow on the plate

# ---- bottom half
d.new_layer('low')
occ(LOW); pl(LOW,W1,True)
CRUST=catmull(PP([(186,622),(260,684),(380,708),(520,716),(660,709),(800,684),(900,644),(948,602)]),5)
pl(CRUST,W3)                                                       # pale cut crumb above, crust below
hatch45([LOW],[[(0,0),(800,0),(800,CRUST[-1][1])]+[(x,y+1) for x,y in CRUST][::-1]+[(0,CRUST[0][1])]],gap=4)  # golden crust tone
hatch45([LOW],[shift(LOW,-18,-15)],gap=3.5)                        # turning away from the light
hatch45([LOW],[shift(LOW,-7,-6)],gap=2.2)

# ---- the cream: white and soft, shade only under the lid and on the right
d.new_layer("cream"); ok=inside(CREAM)
occ(CREAM)
seg=[]; lit0=None                                                  # thinner outline on the lit left, where the cream catches the light
for x,y in CREAM+[CREAM[0]]:
    lit=x<P(400,0)[0] and y<P(0,560)[1]
    if lit0 is not None and lit!=lit0: seg.append((x,y)); pl(seg,W3 if lit0 else W2); seg=[]
    seg.append((x,y)); lit0=lit
pl(seg,W3 if lit0 else W2)
def piping(pts,seed,ln=(9,15),sag=2.2,w=W3,fade=None):
    """A piped roll's lower edge: a run of short, overlapping soft arcs, each bowing down a little."""
    r=random.Random(seed); c=catmull(pts,8); L=[0]
    for i in range(1,len(c)): L.append(L[-1]+math.hypot(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1]))
    def at(t):
        for i in range(1,len(c)):
            if L[i]>=t: u=(t-L[i-1])/((L[i]-L[i-1]) or 1); return (c[i-1][0]+(c[i][0]-c[i-1][0])*u,c[i-1][1]+(c[i][1]-c[i-1][1])*u)
        return c[-1]
    t=0
    while t<L[-1]-4:
        l=r.uniform(*ln); (x0,y0),(x1,y1)=at(t),at(min(L[-1],t+l))
        ww=w if (fade is None or x0>fade) else W4
        d.path(f"M{x0:.1f} {y0-0.8:.1f}Q{(x0+x1)/2:.1f} {(y0+y1)/2+sag*r.uniform(0.7,1.3):.1f} {x1:.1f} {y1:.1f}",ww)
        t+=l-r.uniform(1,3)
# the three tiers: each roll's lower edge, as piped cream (the lit left end thinner)
piping(PP([(376,330),(382,366),(428,392),(550,404),(700,406),(820,394),(866,374)]),1,ln=(16,26),sag=2.6,fade=P(470,0)[0])
piping(PP([(232,420),(296,460),(440,494),(560,508),(700,508),(830,494),(916,464)]),2,ln=(18,30),sag=3,fade=P(400,0)[0])
piping(PP([(258,352),(300,345),(350,344),(378,350)]),3,ln=(12,16),sag=1.8,w=W4)
# soft swirls on the face of each roll: a few short curved strokes following the roll round, not a pattern
rc=random.Random(5)
for (x0,x1,yc,amp) in ((470,820,368,9),(300,880,450,12),(260,900,580,16)):
    for k in range(3 if amp<12 else 4):
        px=x0+(x1-x0)*(k+rc.uniform(0.15,0.85))/(3 if amp<12 else 4)
        if px<420: continue                                            # the lit left stays clean
        py=yc+rc.uniform(-amp,amp)*0.6
        x,y=P(px,py); ln=rc.uniform(14,22)
        if ok(x-2,y) and ok(x+ln+2,y): d.path(f"M{x:.1f} {y:.1f}q{ln*0.5:.1f} {rc.uniform(2,3.2):.1f} {ln:.1f} {rc.uniform(-1.2,0.2):.1f}",W4)
hatch45([CREAM],[shift(CREAM,-20,-10)],gap=4)                      # the right side, away from the light
hatch45([CREAM],[shift(CREAM,-7,-3)],gap=2.6)
# the shade the lid casts on the top of the cream
hatch45([band(catmull(PP([(230,280),(560,290),(760,322),(900,356)])),catmull(PP([(230,322),(400,334),(560,340),(720,356),(880,390)])))],[],gap=2.2)

# ---- the top half, resting on the cream
d.new_layer('cap')
occ(CAP); pl(CAP,W1,True)
CUT=catmull(PP([(230,256),(330,262),(480,264),(600,272),(700,286),(820,306),(920,322),(994,330)]),5)
pl(CUT,W3)                                                         # glazed crust above, pale cut crumb below
hl=ell(*P(430,125),S*120,S*34)
UNDERSIDE=[(0,600),(800,600)]+[(x,y+1) for x,y in CUT][::-1]
hatch45([CAP],[hl,UNDERSIDE],gap=4)                                # the golden crust, a highlight left free
hatch45([CAP],[shift(CAP,-40,-36),UNDERSIDE],gap=3.5)              # the dome turning away from the light
hatch45([CAP],[shift(CAP,-12,-10),UNDERSIDE],gap=2.2)
hatch45([CAP],[[(0,0),(800,0)]+CUT[::-1],shift(CAP,-30,-6)],gap=4)  # the pale cut face, in light shade
rk=random.Random(8)
for _ in range(9):                                                 # a few sugar specks on the glaze
    x,y=P(rk.uniform(320,860),rk.uniform(80,220))
    if inside(CAP)(x,y): d.path(f"M{x:.0f} {y:.0f}l2 0",W4)

# ---- cream squeezed out under the front edge of the lid, in front of it
d.new_layer('squeeze')
# one continuous soft lip of cream, pressed out over the lid's lower edge in long, uneven lobes
LIDLOW=catmull(PP([(262,300),(370,302),(480,298),(600,302),(700,318),(800,338),(900,360),(950,368)]),12)
rq=random.Random(4); lip=[]; tacc=0; lam=rq.uniform(22,30)
for j,(x,y) in enumerate(LIDLOW):
    if j: tacc+=math.hypot(x-LIDLOW[j-1][0],y-LIDLOW[j-1][1])
    if tacc>lam: tacc-=lam; lam=rq.uniform(20,32)
    lip.append((x,y-1.5-2.6*math.sin(math.pi*min(1,tacc/lam))))
occ(lip+[(x,y+8) for x,y in LIDLOW][::-1])
pl(lip,W3)
hatch45([lip+[(x,y+8) for x,y in LIDLOW][::-1]],[[(0,0),(P(720,0)[0],0),(P(720,0)[0],600),(0,600)]],gap=2.4)  # its shaded right end

# ======================================================================== the espresso cup on its saucer, beside the plate
# a classic Italian espresso cup: a low, wide, thick-walled rounded bowl on a small foot, with a small loop handle,
# at the same depth on the table as the plate (the cup is about half the bun's height). Drawn in local units round
# the saucer's centre, scaled by K like the bun.
SCX,SCY,K=582,432,0.88
def Q(x,y): return (SCX+K*x,SCY+K*y)
def QQ(pts): return [Q(x,y) for x,y in pts]
def qell(cx,cy,rx,ry,n=96,a0=0,a1=2*math.pi): return QQ(ell(cx,cy,rx,ry,n,a0,a1))
d.new_layer('saucer')
SAU=qell(0,0,112,30); SAUN=qell(0,6,112,30,64,0,math.pi)
hatch45([shift(SAU,14,8)],[SAU,shift(SAU,0,5)],gap=3)                # its shadow on the table, lower right
occ(SAU); occ(shift(SAU,0,5))
pl(SAU,W2,True); pl(SAUN,W2); pl([SAUN[0],SAU[0]],W2); pl([SAUN[-1],SAU[len(SAU)//2]],W2)
RING=qell(0,2,62,16)
pl(RING,W3,True)                                                    # the raised ring the cup stands in
hatch45([RING],[shift(RING,7,4)],gap=4.5)
hatch45([qell(32,4,54,14)],[],gap=2.6)                              # the cup's shadow on the saucer
TOPY,TRX,TRY=-122,70,18                                             # rim: 122 units above the saucer
# the handle: a small loop just under the rim
d.new_layer('handle')
HO=catmull(QQ([(62,-112),(84,-114),(96,-102),(92,-86),(76,-76),(56,-74)]),6)
HI=catmull(QQ([(66,-102),(80,-103),(84,-95),(80,-87),(68,-84)]),6)
occ(HO+HI[::-1]); pl(HO,W1); pl(HI,W2)
hatch45([HO+HI[::-1]],[shift(HO+HI[::-1],-5,-5)],gap=2.2)
# the bowl
d.new_layer('cup')
SIDE_L=catmull(QQ([(-TRX,TOPY),(-TRX+1,TOPY+26),(-64,-58),(-50,-30),(-32,-14),(-22,-10),(-20,-4),(-24,0),(0,1)]),8)
SIDE_R=[(2*SCX-x,y) for x,y in SIDE_L]
BODY=SIDE_L+SIDE_R[::-1]+QQ([(TRX*math.cos(t),TOPY-TRY*math.sin(t)) for t in [k*math.pi/40 for k in range(41)]])
occ(BODY)
pl(SIDE_L+SIDE_R[::-1],W1)
RIMC=qell(0,TOPY,TRX,TRY); pl(RIMC,W2,True)
INNER=qell(0,TOPY+2,TRX-9,TRY-5); pl(INNER,W3,True)                  # the thick porcelain rim
COFFEE=qell(0,TOPY+6,TRX-11,TRY-9)
hatch45([COFFEE],[qell(-24,TOPY+4,16,3.5)],gap=2.2)                 # dark coffee, a glint of light on it
pl(qell(0,TOPY+6,TRX-11,TRY-9,48,math.pi*1.05,math.pi*1.95),W4)
pl(catmull(QQ([(-21,-13),(0,-9),(21,-13)])),W3)                      # where the bowl meets the foot
hatch45([BODY],[shift(BODY,-40,-10),RIMC],gap=3.6)                   # the side away from the light
hatch45([BODY],[shift(BODY,-14,-4),RIMC],gap=2.2)
hatch45([BODY],[[(0,0),(800,0),(800,Q(0,-40)[1]),(0,Q(0,-40)[1])],RIMC],gap=4.5)   # the underside of the bowl, turning in
save(d,"rome-maritozzo",QUIZ)
