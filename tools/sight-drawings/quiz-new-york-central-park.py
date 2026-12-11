# Reference photo: File:Bow Bridge with the Central Park South skyline, Central Park, Manhattan, New York.jpg by Christian David (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Bow_Bridge_with_the_Central_Park_South_skyline,_Central_Park,_Manhattan,_New_York.jpg
# Quiz picture for new-york-q15 (Story 5.2, D1/D3): Central Park. Bow Bridge over The Lake, traced from the photo.
# Everything is drawn in "photo frame" coordinates (photo x,y -> 0.625x, 0.625y+45) and then framed closer on
# the bridge: scaled 1.3 about the right pier, waterline at y 420 (see FRAME at the end).
# The cast-iron bridge with its low arch, the railing of interlocking rings, the cornice, the arch rib with
# openwork spandrels, the stone pier with its urn. Behind it, kept light (W3/W4): the park's tree line and the
# Central Park South skyline. The big tree on the left bank is cropped by the frame; foliage is leaf-tick texture
# with a broken contour, sky holes with branches, and 45-degree hatching on the shade side. The Lake carries the
# bridge's broken reflection, fading toward the bottom. Light from the upper left. No people, boats, lettering, signs.
from lib import *
import random, re, lib
def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")   # the frame transform rounds to whole pixels at the end
lib.f=f
D.line=lambda s_,x1,y1,x2,y2,w=W2: s_.path(f"M{f(x1)} {f(y1)}l{f(x2-x1)} {f(y2-y1)}",w)   # relative: shorter
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(5)
WL=380            # waterline at the bridge (photo frame)
S,OX,OY=1.3,800,380   # frame: x' = 800+1.3(x-800), y' = 420+1.3(y-380)
VIS=lambda x,y: 800-800/S-6<x<806 and OY-420/S-6<y<OY+180/S+6     # the part of the photo frame that is shown

# ---------- helpers ----------
def _cr(pts, closed=False):
    P=[(p[0],p[1]) for p in pts]; n=len(P); segs=[]
    for i in (range(n) if closed else range(n-1)):
        i0,i2,i3=(i-1)%n,(i+1)%n,(i+2)%n
        if not closed: i0=max(i-1,0); i3=min(i+2,n-1)
        p0,p1,p2,p3=P[i0],P[i],P[i2],P[i3]
        segs.append((p1,(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6),(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6),p2))
    return segs
def curve(pts, w=W2, closed=False):
    s=_cr(pts,closed); out=f"M{f(s[0][0][0])} {f(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{f(b[0])} {f(b[1])} {f(c[0])} {f(c[1])} {f(e[0])} {f(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=False, k=6):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(tuple(pts[-1][:2]))
    return out
def fx(pts):
    """y(x) along a spline through pts (x increasing)."""
    P=dense(pts,k=12)
    def g(x):
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            if x0<=x<=x1: return y0+(y1-y0)*(x-x0)/max(x1-x0,1e-6)
        return P[0][1] if x<P[0][0] else P[-1][1]
    return g
def pl(pts,w=W2): d.poly(pts,w)
def trunk(x,base,top,tw=6):
    """Trunk with root flare and bark marks, shaded on its right; its top hides in the crown."""
    d.path(f"M{f(x-tw-6)} {f(base)}q5 -2 6 -10L{f(x-tw*0.7)} {f(top)}",W2)
    d.path(f"M{f(x+tw+6)} {f(base)}q-5 -2 -6 -10L{f(x+tw*0.7)} {f(top)}",W2)
    for k,yb in enumerate(range(int(base-14),int(top+6),-12)): d.path(f"M{f(x-2+(k%2)*3)} {f(yb)}q2 -4 0 -8",W4)
    d.hatch(x+1,top,x+tw+3,base-3,gap=3,w=W4,clip=lambda xx,yy:xx<x+tw*0.7+(tw*0.3)*(yy-top)/(base-10-top)-1)

# ---------- bridge geometry (traced) ----------
RT=fx([(250,323.5),(289,322.5),(390,314.5),(491,310.3),(591,312),(691,316.9),(762,318.8)])    # railing top
RB=fx([(250,339),(289,337.5),(390,329.5),(491,325.6),(591,328),(691,333.1),(762,334.4)])      # railing bottom
FB=fx([(289,341),(390,335.5),(491,333.1),(591,335.5),(691,341),(762,343)])                    # cornice bottom
RIB=[(296,378),(304,362),(322,350),(360,343),(420,338.5),(500,336.5),(580,338),(640,341),(690,346),(722,354),(744,366),(756,379)]
RIBIN=[(306,379),(314,365),(330,354),(362,346)]           # the soffit seen under the left end
RIBINR=[(650,343),(684,350),(706,360),(716,370),(720,380)]  # ... and the darker underside at the right end
rib=fx(RIB)

# ---------- back: sky and skyline ----------
d.layer='back'
d.cloud(440,104,0.85); d.cloud(590,100,0.55); d.cloud(628,180,0.45)
d.bird(456,142,0.8); d.bird(618,150,0.7); d.bird(640,140,0.55)
# the tall glass tower (One57): curved crown, curtain wall in vertical bands, right face in light shade
pl([(486,290),(486,166),(491,163),(500,161),(512,163),(522,170),(522,290)],W3)
d.line(500,161,500,290,W4); d.line(500,155,500,161,W4)
for x in (491,495,505,510,515):
    d.line(x,166 if x<500 else 164+abs(x-500)*0.35,x,290,W4)
for y in range(176,290,16): d.line(486,y,522,y+0.5,W4)
d.hatch(500,163,522,290,gap=3.2,w=W4,clip=lambda x,y:y>163+(x-500)*0.32+3)
# lower blocks, left of the tower
pl([(417,300),(417,253),(431,253),(431,248),(447,248),(447,256),(456,256),(456,300)],W3)
pl([(456,300),(456,266),(482,266),(482,300)],W3)
for y in range(262,300,7): d.line(420,y,428,y,W4); d.line(434,y,444,y,W4)
for y in range(272,300,7): d.line(460,y,478,y,W4)
d.hatch(447,256,456,300,gap=3.2,w=W4)
# blocks right of the tower
pl([(531,300),(531,261),(546,261),(546,254),(566,254),(566,261),(584,261),(584,300)],W3)
for y in range(268,300,7): d.line(534,y,543,y,W4); d.line(549,y,563,y,W4); d.line(569,y,581,y,W4)
d.hatch(566,261,584,300,gap=3.2,w=W4)
pl([(600,300),(600,262),(611,262),(611,300)],W3)
# the brick tower on the right, partly behind the right-hand tree
pl([(678,300),(678,209),(684,204),(720,204),(725,209),(725,300)],W3)
d.line(684,204,684,300,W4)
for y in range(218,300,9): d.line(688,y,722,y,W4)
for x in (694,702,710,718): d.line(x,214,x,300,W4)
d.hatch(710,209,725,300,gap=3.4,w=W4)

# ---------- foliage: leaf ticks, a broken contour, sky holes with branches, hatching on the shade side ----------
NL=[0]
def foliage(cl, seed=1, holes=(), branches=(), edge=(W2,W3), tick=0.85, hatch_at=0.6, gap=3.0, gapping=0.5):
    """cl: (cx,cy,rx,ry,depth) masses, back to front (depth 0 lit, 2 deep in shade)."""
    r=random.Random(seed); NL[0]+=1; d.new_layer(f'fol{NL[0]}')
    ins=lambda c,x,y,k=1.0:((x-c[0])/c[2])**2+((y-c[1])/c[3])**2<k
    inhole=lambda x,y,m=0:any((x-a)**2+(y-b)**2<(c+m)**2 for a,b,c in holes)
    X0=min(c[0]-c[2] for c in cl); X1=max(c[0]+c[2] for c in cl); Y0=min(c[1]-c[3] for c in cl); Y1=max(c[1]+c[3] for c in cl)
    def shade(x,y):
        c=next((c for c in reversed(cl) if ins(c,x,y)),None)
        if c is None: return 0
        u,v=(x-c[0])/c[2],(y-c[1])/c[3]
        loc=max(0,min(1,0.5+0.45*u+0.6*v)); glob=(x-X0)/(X1-X0+1)*0.45+(y-Y0)/(Y1-Y0+1)*0.75
        return 0.5*loc+0.4*glob+0.12*c[4]
    for c in cl:
        if VIS(c[0],c[1]) or VIS(c[0]+c[2],c[1]+c[3]) or VIS(c[0]+c[2],c[1]-c[3]): d.occ_circle(c[0],c[1],c[2],c[3])
    def leaf(x,y,tx,ty,nx,ny,w,sz=2.4,pointy=None):
        """One leaf stroke along (tx,ty), bulging toward (nx,ny)."""
        if not VIS(x,y): return
        if pointy is None: pointy=r.random()<0.18
        if pointy: d.path(f"M{f(x-tx*sz)} {f(y-ty*sz)}l{f(tx*sz+nx*sz)} {f(ty*sz+ny*sz)}l{f(tx*sz-nx*sz)} {f(ty*sz-ny*sz)}",w)
        else: d.path(f"M{f(x-tx*sz)} {f(y-ty*sz)}q{f(tx*sz+nx*sz*2.2)} {f(ty*sz+ny*sz*2.2)} {f(2*tx*sz)} {f(2*ty*sz)}",w)
    # the outer contour: leaf strokes, with gaps where the light hits
    for i,c in enumerate(cl):
        cx,cy,rx,ry,dep=c; others=cl[:i]+cl[i+1:]; n=int(2*math.pi*math.sqrt((rx*rx+ry*ry)/2)/4.6)
        for k in range(n):
            a=2*math.pi*(k+r.uniform(-0.3,0.3))/n; j=1+r.uniform(-0.05,0.05)
            x,y=cx+rx*j*math.cos(a),cy+ry*j*math.sin(a)
            nx,ny=math.cos(a)*ry,math.sin(a)*rx; nl=math.hypot(nx,ny); nx,ny=nx/nl,ny/nl
            if any(ins(o,x,y,0.98) or any(ins(o,x+nx*t,y+ny*t) for t in (6,12,20)) for o in others):
                # inside the crown: the shaded lower edge of a front mass separates it from the mass behind
                later=cl[i+1:]
                if (math.degrees(a)%360<150) and not any(ins(o,x,y,1.0) for o in later) and any(ins(o,x,y) for o in cl[:i]) and r.random()<0.75:
                    leaf(x,y,-ny,nx,nx,ny,W3 if dep==0 else W4)
                continue
            lit=-0.707*nx-0.707*ny
            if lit>0.3 and r.random()<gapping: continue
            leaf(x+nx*r.uniform(-1,1.5),y+ny*r.uniform(-1,1.5),-ny,nx,nx,ny,edge[1] if lit>0.2 else edge[0])
    # leaf texture inside: short chains of small scallops, the undersides of leaf clusters; sparse in the light,
    # dense in the shade; none in the sky holes
    st=8.0; yy=Y0
    while yy<Y1:
        xx=X0
        while xx<X1:
            x,y=xx+r.uniform(-3,3),yy+r.uniform(-3,3)
            if VIS(x,y) and any(ins(c,x,y,0.84) for c in cl) and not inhole(x,y,3):
                sh=shade(x,y)
                if r.random()<(0.12+0.8*sh)*tick:
                    a=r.uniform(-0.45,0.25); tx,ty=math.cos(a),math.sin(a); nx,ny=-ty,tx; sz=r.uniform(1.5,2.1)
                    out=f"M{f(x)} {f(y)}"
                    for _ in range(r.choice((2,3,3,4))):
                        out+=f"q{f(tx*sz+nx*sz*1.5)} {f(ty*sz+ny*sz*1.5)} {f(2*tx*sz)} {f(2*ty*sz)}"
                    d.path(out,W4)
            xx+=st
        yy+=st*0.8
    # 45-degree hatching where the shade is deep
    d.hatch(max(X0,800-800/S-4),max(Y0,OY-420/S-4),X1,Y1,gap=gap,w=W4,
            clip=lambda x,y:VIS(x,y) and any(ins(c,x,y,0.9) for c in cl) and not inhole(x,y,1.5) and shade(x,y)>hatch_at+0.07*math.sin(x/5.1+y/7.3)+0.06*math.sin(y/3.7-x/9.1))
    # sky holes: a few leaf strokes round the rim, and the branches seen through them
    for a_,b_,c_ in holes:
        n=int(c_*1.1)
        for k in range(n):                     # the rim: leaf scallops bulging into the opening
            a=2*math.pi*(k+r.uniform(-0.15,0.15))/n; rr=c_*r.uniform(0.9,1.08)
            if r.random()<0.85: leaf(a_+rr*math.cos(a),b_+rr*math.sin(a),-math.sin(a),math.cos(a),-math.cos(a),-math.sin(a),W3 if math.sin(a)<0.2 else W4,sz=2.2,pointy=False)
    for br,bw in branches:
        P=dense(br,k=10)
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            if inhole((x0+x1)/2,(y0+y1)/2):
                nx,ny=-(y1-y0),x1-x0; nl=math.hypot(nx,ny) or 1; nx,ny=nx/nl*bw,ny/nl*bw
                d.line(x0+nx,y0+ny,x1+nx,y1+ny,W3); d.line(x0-nx,y0-ny,x1-nx,y1-ny,W3)

# ---------- the park's tree line behind the bridge (light) ----------
foliage([(632,282,34,32,1),(560,292,30,26,1),(470,298,28,22,1),(676,294,30,28,0),(588,300,32,24,0),
         (508,306,30,20,1),(446,308,22,18,1),(540,312,40,14,2),(640,312,44,16,2),(470,314,36,12,2)],
        seed=21,edge=(W3,W4),tick=0.6,hatch_at=0.76,gap=3.8,gapping=0.3)
d.new_layer('farbank')
# far bank seen under the arch: grass edge and low shrubs
d.occ_poly([(300,316),(760,316),(760,378),(300,378)])
FAR=[(300,362),(430,357),(520,356),(610,358),(760,362)]; far=fx(FAR)
curve(FAR,W3)
d.hatch(300,330,760,358,gap=4.4,w=W4,clip=lambda x,y:y>rib(x)+3 and far(x)-3>y>far(x)-11-4*math.sin(x/13)-3*math.sin(x/5.3))
for x0 in range(326,740,18):
    y=far(x0); d.path(f"M{f(x0)} {f(y)}l-1.5 -4M{f(x0+2.5)} {f(y)}l1 -5M{f(x0+5)} {f(y)}l2.5 -3",W4)

# ---------- the big tree on the left bank, cropped by the frame ----------
d.new_layer('trunks')
trunk(262,332,240,7.5)
d.path("M259 256q-12 -14 -26 -20M266 252q10 -14 24 -22M262 244q2 -16 -4 -30",W3)
BIG=[(350,262,32,30,2),(300,266,44,28,2),(226,270,50,28,2),
     (360,206,30,38,1),(318,178,40,40,1),(270,210,44,38,1),(206,214,48,40,1),
     (330,118,38,36,1),(352,154,26,32,1),(250,78,46,32,0),(292,140,46,40,0),(214,150,50,42,0),(200,86,40,34,0)]
foliage(BIG,seed=7,gap=3.8,tick=0.75,hatch_at=0.62,
        holes=((296,234,14),(232,234,12),(326,190,10)),
        branches=(([(262,250),(280,240),(296,234),(314,220),(326,198),(330,176)],1.8),([(296,236),(306,222),(304,212)],1.0),
                  ([(262,250),(246,240),(232,234),(216,226)],1.6),([(234,236),(230,224),(236,214)],0.9)))

# ---------- the tree on the right: airy twigs at the top, foliage below ----------
d.new_layer('rtrunk')
trunk(788,332,300,6)
foliage([(786,286,36,36,2),(738,268,32,34,2),(796,206,40,62,1),(760,220,44,52,1),(784,144,36,40,0),(744,170,30,32,0)],seed=9,gap=3.8,tick=0.75,
        holes=((774,246,11),),branches=(([(788,300),(780,262),(774,246),(768,226)],1.6),([(778,254),(786,240),(790,232)],1.0)))


# ---------- the bridge ----------
d.new_layer('bridge')
xs=list(range(250,763,6))+[762]
top=[(x,RT(x)) for x in xs]; bot=[(x,FB(x)) for x in xs if x>=289]
d.occ_poly(top+[(762,343),(762,380)]+list(reversed(dense(RIB,k=6)))+[(289,380),(250,380),(250,339)])
pl(top,W1)
pl([(x,RT(x)+2.4) for x in xs],W4)                       # top rail moulding
pl([(x,RB(x)) for x in xs],W3)                            # bottom rail
pl(bot,W2)                                                # underside of the cornice
# railing of interlocking rings
x=294
while x<757:
    h=RB(x)-RT(x)-2.4; cy=RT(x)+2.4+h/2; r=h*0.47
    d.circle(x,cy,r,W4); d.circle(x,cy,r*0.36,W4); x+=r*2
# the approach railing to the left of the post
x=254
while x<284:
    h=RB(x)-RT(x)-2.4; cy=RT(x)+2.4+h/2; r=h*0.47; d.circle(x,cy,r,W4); x+=r*2
# the left post and the stone wall under the approach
pl([(285,321),(285,343),(296,343),(296,321),(285,321)],W2)
pl([(283,320),(298,320)],W2)
pl([(284,343),(284,380)],W2); pl([(296,343),(296,380)],W2)
rubble(d,lambda x,y:250<x<283 and 342<y<378,250,340,284,380,seed=3,w=W4)
d.hatch(250,340,284,380,gap=3.5,w=W4,clip=lambda x,y:y>352)
# the arch rib: its outer edge, its upper edge and the soffit seen at both ends
curve(RIB,W1)
up=[(x,y-5) for x,y in RIB[1:-1]]
curve([p for p in up if p[0]<=360],W3); curve([p for p in up if p[0]>=640],W3)
curve(RIBIN,W3); curve(RIBINR,W2)
rinr=fx(RIBINR)
d.hatch(645,340,722,381,gap=2.4,w=W4,clip=lambda x,y:y>rib(x)+1 and y<380 and y<rinr(x) and x>650)
d.hatch(296,346,364,380,gap=2.6,w=W4,clip=lambda x,y:y>rib(x)+1 and y<fx(RIBIN)(x) and x>300)
# openwork spandrels: scrolls between the cornice and the rib
def spandrel(x0,x1,seed):
    """Openwork cast iron: rings with an inner scroll, the gaps between them hatched dark."""
    rings=[]; x=x0+3
    while x<x1-2:
        ya=FB(x)+1.5; yb=rib(x)-5.5
        if yb-ya>=6:
            r=min(4.6,(yb-ya)/2.2); rings.append((x+r,(ya+yb)/2,r)); d.circle(x+r,(ya+yb)/2,r,W4)
            d.path(f"M{f(x+r)} {f((ya+yb)/2-r*0.5)}a{f(r*0.5)} {f(r*0.5)} 0 1 1 {f(-r*0.5)} {f(r*0.5)}",W4)
            if yb-ya>15:                     # a second row where the spandrel is deep
                d.circle(x+r*2,(ya+yb)/2+r*1.7,r*0.8,W4); rings.append((x+r*2,(ya+yb)/2+r*1.7,r*0.8))
                d.circle(x+r*2,(ya+yb)/2-r*1.7,r*0.8,W4); rings.append((x+r*2,(ya+yb)/2-r*1.7,r*0.8))
            x+=2*r+1.5
        else: x+=4
    d.hatch(x0,300,x1,380,gap=2.2,w=W4,clip=lambda x,y:FB(x)+1<y<rib(x)-5 and all((x-a)**2+(y-b)**2>(c+1)**2 for a,b,c in rings))
spandrel(298,350,1); spandrel(668,752,2)
# the right pier with its panel, boss and urn; the stone abutment below
pl([(758,380),(758,320),(800,320)],W1)
pl([(756,316.5),(800,316.5)],W2); pl([(756,316.5),(756,320.5),(800,320.5)],W3)
d.rect(766,325,13,9,W3); d.circle(772.5,329.5,2.8,W4)
d.line(758,343,800,343,W3); d.line(783,320,783,380,W3)
d.circle(773,353,3.4,W3)
rubble(d,lambda x,y:784<x<800 and 345<y<378,784,343,800,380,seed=5,w=W4)
d.hatch(783,320,800,380,gap=2.8,w=W4)
d.hatch(758,343,783,380,gap=5,w=W4,clip=lambda x,y:y>360)
# urn on the pier, and the far urn behind the railing: a shallow bowl with a rim, a stem, a foot
def urn(x,y,k,w):
    """x: centre, y: bottom of the foot, k: scale."""
    P=[(x-10*k,y-14*k),(x+10*k,y-14*k),(x+9.5*k,y-12*k),(x+7*k,y-8.5*k),(x+2*k,y-6.5*k),(x+1.6*k,y-3*k),(x+4*k,y-1.5*k),
       (x+4.5*k,y),(x-4.5*k,y),(x-4*k,y-1.5*k),(x-1.6*k,y-3*k),(x-2*k,y-6.5*k),(x-7*k,y-8.5*k),(x-9.5*k,y-12*k)]
    d.occ_poly(P); pl(P+[P[0]],w); d.line(x-9.6*k,y-12*k,x+9.6*k,y-12*k,W4)
    d.hatch(x,y-12*k,x+10*k,y,gap=2.4,w=W4,clip=inside(P))
d.new_layer('urns'); urn(767.5,316.5,0.95,W2); urn(733,318,0.62,W3)

# ---------- the near bank on the left: shrubs in the tree's shade, grass ----------
foliage([(200,326,40,26,2),(262,338,30,22,2),(226,356,36,20,1),(276,362,22,16,0)],seed=71,edge=(W3,W4),tick=0.85,hatch_at=0.55,gap=3.2)
d.new_layer('bankgrass')
BANK=[(180,383),(210,382),(250,381),(284,380)]; bank=fx(BANK)
d.occ_poly([(180,372)]+BANK+[(284,390),(180,392)])
pl(BANK,W2)
for x0 in range(186,282,8):
    y=bank(x0); hh=rnd.uniform(6,11)
    d.path(f"M{f(x0)} {f(y)}q-1.5 {f(-hh*0.6)} -4 {f(-hh)}M{f(x0+2)} {f(y)}q1 {f(-hh*0.7)} 2.5 {f(-hh-2)}M{f(x0+4)} {f(y)}q2.5 {f(-hh*0.4)} 5.5 {f(-hh*0.7)}",W4)

# ---------- The Lake: the bridge's reflection is the main texture, ripples fade toward the bottom ----------
d.new_layer('lake')
YB=OY+180/S          # bottom edge of the frame in photo coordinates
d.occ_poly([(180,386),(284,380),(806,380),(806,YB+6),(180,YB+6)])
def mirror(fn,x): return WL+(WL-fn(x))*0.9
def broken(fn,x0,x1,w,ln=(10,22),gp=(4,10),dy=0):
    """A reflected edge as horizontal dashes at its mirrored height."""
    x=x0
    while x<x1:
        x2=min(x+rnd.uniform(*ln),x1); y=mirror(fn,(x+x2)/2)+dy; d.line(x,y,x2,y,w); x=x2+rnd.uniform(*gp)
broken(RT,258,756,W2,(12,26),(3,8)); broken(RB,290,756,W3); broken(FB,292,756,W4)
broken(rib,300,752,W2,(10,20),(3,7)); broken(rib,320,740,W4,(6,14),(6,12),dy=-3)
# the railing's rings, broken by the ripples into short wavering strokes
x=294
while x<757:
    h=RB(x)-RT(x)-2.4; cy=mirror(lambda _:RT(x)+2.4+h/2,x); rr=h*0.47
    if rnd.random()<0.55: d.path(f"M{f(x-rr)} {f(cy)}q{f(rr)} {f(rr*0.8)} {f(2*rr)} 0",W4)
    x+=rr*2
# the pier's reflection: its edges as broken verticals, its shaded face as dense short dashes
for xe in (758,783):
    y=WL+2
    while y<WL+30: d.line(xe,y,xe,min(y+4,WL+30),W3 if xe==758 else W4); y+=rnd.uniform(8,12)
y=WL+4
while y<YB:
    t=(y-WL)/(YB-WL); x=180+rnd.uniform(0,8)
    while x<806:
        ln=rnd.uniform(6,14)*(1+t*1.2)
        tree=x<300-(y-WL)*0.5 and y<WL+60                      # reflection of the dark shrubs and tree
        arch=300<x<752 and y<mirror(rib,x)-2                   # the shaded opening under the arch
        band=262<x<758 and mirror(rib,x)-2<=y<=mirror(RT,x)+3  # the pale bridge: kept open
        pier=x>756 and y<WL+58
        if tree or pier: p_=0.85
        elif arch: p_=0.55
        elif band: p_=0.0
        elif x>440: p_=0.12+0.25*(1-t)**1.2
        else: p_=0.16+0.35*(1-t)**1.2
        p_*=0.7+0.3*math.sin(x/31+y/9)*math.cos(y/21-x/77)     # ripples gather in loose bands
        if rnd.random()<p_: d.line(x,y,min(x+ln,806),y,W3 if (tree and rnd.random()<0.3) else W4)
        x+=ln+rnd.uniform(4,9)
    y+=4.6+(y-WL)*0.04

# ---------- FRAME: scale the photo frame about the right pier and lower the waterline to y 420 ----------
NUM=re.compile(r'[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)')
ARGS={'M':2,'L':2,'H':1,'V':1,'C':6,'S':4,'Q':4,'T':2,'A':7,'Z':0}
def frame(p):
    tk=NUM.findall(p); out=[]; i=0; cmd=None
    def g(v): return str(round(v))
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i]; out.append(cmd); i+=1
        if cmd in 'Zz': continue
        n=ARGS[cmd.upper()]; v=[float(t) for t in tk[i:i+n]]; i+=n; rel=cmd.islower(); U=cmd.upper()
        if U=='A':
            v=[v[0]*S,v[1]*S,v[2],v[3],v[4]]+([v[5]*S,v[6]*S] if rel else [OX+S*(v[5]-OX),420+S*(v[6]-OY)])
            o=[g(v[0]),g(v[1]),f"{int(v[2])}",f"{int(v[3])}",f"{int(v[4])}",g(v[5]),g(v[6])]
        elif U=='H': o=[g(v[0]*S if rel else OX+S*(v[0]-OX))]
        elif U=='V': o=[g(v[0]*S if rel else 420+S*(v[0]-OY))]
        else: o=[g(t*S if rel else (OX+S*(t-OX) if k%2==0 else 420+S*(t-OY))) for k,t in enumerate(v)]
        out.append(" ".join(o)+" ")
        if cmd=='M': cmd='L'
        elif cmd=='m': cmd='l'
    return re.sub(r" (?=[A-Za-z-])","","".join(out)).strip()
def compact(p):
    """Rewrite each absolute moveto as a relative one where that is shorter (all values are whole pixels now)."""
    tk=NUM.findall(p); out=[]; i=0; cmd=None; x=y=sx=sy=0
    while i<len(tk):
        if tk[i].isalpha(): cmd=tk[i]; i+=1
        U=cmd.upper(); rel=cmd.islower()
        if U=='Z': out.append(cmd); x,y=sx,sy; continue
        n=ARGS[U]; v=[int(t) for t in tk[i:i+n]]; i+=n
        if U=='M':
            ax,ay=(x+v[0],y+v[1]) if rel else (v[0],v[1])
            a_=f"M{ax} {ay}"; r_=f"m{ax-x} {ay-y}"
            out.append(r_ if out and len(r_)<len(a_) else a_); x,y=sx,sy=ax,ay
            cmd='l' if rel else 'L'; continue
        out.append(cmd+" ".join(map(str,v)))
        if U=='H': x=x+v[0] if rel else v[0]
        elif U=='V': y=y+v[0] if rel else v[0]
        else: x,y=(x+v[-2],y+v[-1]) if rel else (v[-2],v[-1])
    return re.sub(r" (?=-)","","".join(out))
for name in d.order:
    for w in d.layers[name]: d.layers[name][w]=[compact("".join(frame(p) for p in d.layers[name][w]))]
    d.occs[name]=[frame(p) for p in d.occs[name]]
svg=d.svg()
with open(os.path.join(QUIZ,"new-york-central-park.svg"),"w") as fh: fh.write(svg)
