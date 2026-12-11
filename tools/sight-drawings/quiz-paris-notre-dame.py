# Reference photo: File:NotreDameDeParis.jpg by Sanchezn (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:NotreDameDeParis.jpg
from lib import *
# Quiz picture for paris-q08 (Story 5.2, D1/D3): the west front of Notre-Dame de Paris, intact (as rebuilt),
# traced straight-on from a night photo and redrawn in daylight with the light from the upper left. Two square
# towers with paired tall lancets, the open gallery between them with the slender spire behind, the rose window
# between two blind roses and arched windows, the balustrade, the Gallery of Kings and three pointed portals.
# The neighbouring buildings, the fence, lamps, people and the gear on the towers are left out. Trees of the
# square stand at the sides. Statues are simple repeated niche figures.
# All facade coordinates are photo pixels: u = offset from the facade axis (x 638), y = photo row.
# Mapping to the canvas: X = 400 + 0.375 u, Y = 562 - 0.375 (1615 - y) (real proportions, no stretching).
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
S=0.375; G=562; GP=1615
def X(u): return 400+u*S
def Y(y): return G-(GP-y)*S
def U(x): return (x-400)/S
def PY(yc): return GP-(G-yc)/S
rg=random.Random(11)
class DR(D):
    """Polylines and circles are chained into the previous path of the same weight with a relative move,
    and written in relative coordinates (smaller file). All but the W1 outline are rounded to half pixels."""
    pen=None
    def path(s,d_,w=W2):
        s.pen=None; D.path(s,d_,w)
    def _start(s,x,y,w):
        ps=s.layers[s.layer].setdefault(w,[])
        if s.pen and s.pen[0]==(s.layer,w):
            px,py=s.pen[1]
            if (round(x-px,1),round(y-py,1))!=(0,0): ps[-1]+=f"m{f(x-px)} {f(y-py)}"
        else: ps.append(f"M{f(x)} {f(y)}")
        return ps
    def pl(s,pts,w=W2,close=False):
        q=(lambda v:round(v*2)/2) if w!=W1 else (lambda v:round(v,1))
        pts=[(q(x),q(y)) for x,y in pts]
        if len(pts)<2 or all(p==pts[0] for p in pts): return
        ps=s._start(*pts[0],w); out=""; px,py=pts[0]
        for x,y in pts[1:]: out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
        ps[-1]=(ps[-1]+"l"+out.rstrip()).replace(" -","-")
        if close: ps[-1]+="z"; px,py=pts[0]
        s.pen=((s.layer,w),(px,py))
    def line(s,x1,y1,x2,y2,w=W2): s.pl([(x1,y1),(x2,y2)],w)
    def svg(s):
        """Path data without leading zeros (0.5 -> .5), which SVG allows."""
        import re
        z=lambda m:re.sub(r'(?<![\d.])0\.(\d)',r'.\1',m.group(0))
        return re.sub(r' d="[^"]*"',z,D.svg(s))
    def circle(s,cx,cy,r,w=W2):
        x,y=round(cx-r,1),round(cy,1); ps=s._start(x,y,w)
        ps[-1]+=f"a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0"
        s.pen=((s.layer,w),(x,y))
d=DR()
def L(u1,y1,u2,y2,w=W2): d.line(X(u1),Y(y1),X(u2),Y(y2),w)
def PL(pts,w=W2,close=False): d.pl([(X(u),Y(y)) for u,y in pts],w,close)
def both(fn,*a,**k):
    fn(-1,*a,**k); fn(1,*a,**k)
def hatchP(u0,y0,u1,y1,clip,gap=3.0,w=W4,ang=45):
    """45-degree hatching in a photo-coordinate box; clip(u,y) is tested in photo coordinates. The lines
    lie on x + y = integer, so their ends round to whole pixels and stay on the line (smaller file).
    Spacing: gap <= 2.7 gives 3 (deep shade), <= 3.4 gives 4, else 5 (along x)."""
    g=3 if gap<=2.7 else 4 if gap<=3.4 else 5
    sg=1 if ang==45 else -1               # 45: lines x + y = c ("/"); 135: lines y - x = c ("\\", cross-hatching)
    x0,x1=sorted((X(u0),X(u1))); ya,yb=Y(y0),Y(y1)
    lo,hi=(x0+ya,x1+yb) if sg>0 else (ya-x1,yb-x0)
    c=math.floor(lo)+1
    while c<hi:
        xs,xe=(max(x0,c-yb),min(x1,c-ya)) if sg>0 else (max(x0,ya-c),min(x1,yb-c))
        seg=[]; x=xs
        yof=lambda x:c-x if sg>0 else c+x
        while x<=xe+0.01:
            if clip(U(x),PY(yof(x))): seg.append(x)
            else:
                if len(seg)>1: emit(seg[0],seg[-1],c,w,sg)
                seg=[]
            x+=0.5
        if len(seg)>1: emit(seg[0],seg[-1],c,w,sg)
        c+=g
def emit(xa,xb,c,w,sg=1):
    xa,xb=round(xa),round(xb)
    if xb-xa>=1: d.line(xa,c-sg*xa,xb,c-sg*xb,w)
def parc(cu,uc,r,y0,a0,a1,n=10):
    """Points on a circle centred (uc, y0) of radius r, angles in degrees (0 = right, 90 = up)."""
    return [(uc+r*math.cos(math.radians(a0+(a1-a0)*i/n)),y0-r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def pointed(cu,hs,ys,off,n=8):
    """Pointed arch over the axis cu: half-span hs, springing ys, arc centres at cu-off and cu+off."""
    r=hs+off; top=math.degrees(math.acos(off/r))
    left=[(cu+off+r*math.cos(math.radians(180-t*top/n)),ys-r*math.sin(math.radians(180-t*top/n))) for t in range(n+1)]
    right=[(cu-off+r*math.cos(math.radians(top-t*top/n)),ys-r*math.sin(math.radians(top-t*top/n))) for t in range(n+1)]
    return left+right[1:]
def APL(cu,hs,ys,off,yb=None,w=W2):
    """Pointed arch as two SVG arcs (smaller than a polyline), with optional jambs down to yb."""
    r=(hs+off)*S; top=ys-math.sqrt((hs+off)**2-off**2)
    p=f"M{f(X(cu-hs))} {f(Y(yb if yb else ys))}"+(f"V{f(Y(ys))}" if yb else "")
    p+=f"A{f(r)} {f(r)} 0 0 1 {f(X(cu))} {f(Y(top))}A{f(r)} {f(r)} 0 0 1 {f(X(cu+hs))} {f(Y(ys))}"
    if yb: p+=f"V{f(Y(yb))}"
    d.path(p,w)
def in_pointed(u,y,cu,hs,ys,off):
    r=hs+off
    return y<=ys+0.01 and (u-(cu+off))**2+(y-ys)**2<r*r and (u-(cu-off))**2+(y-ys)**2<r*r and abs(u-cu)<hs
def in_opening(u,y,cu,hs,ys,off,yb):
    return abs(u-cu)<hs and ((ys<y<yb) or in_pointed(u,y,cu,hs,ys,off))
def ashlar(ua,ub,y0,y1,free,n,step=14,bl=26):
    """Ashlar in the Round Tower manner: small patches of 2-4 stacked bed joints, longest in the middle,
    with staggered head joints between them; placed mostly in the right half of the bay and just under its
    cornice, sparse on the lit left."""
    for _ in range(n):
        t=rg.random()
        u=ua+(ub-ua)*(0.45+0.55*t**0.6 if rg.random()<0.75 else t)
        yb=y0+4+(y1-y0-30)*rg.random()**1.7; yb=y0+round((yb-y0)/step)*step
        m=rg.randint(3,5); half=rg.uniform(18,34)
        for j in range(m):
            y=yb+j*step; hw=half*(1-abs(j-(m-1)/2)/m)+rg.uniform(-4,4)
            a,b=max(u-hw,ua+3),min(u+hw,ub-3)
            if b-a<8 or y>y1: continue
            run=None; q=a                       # draw only the free runs: joints stop at shafts and openings
            while q<=b:
                if free(q,y): run=run if run is not None else q; last=q
                elif run is not None:
                    if last-run>=8: L(run,y,last,y,W4)
                    run=None
                q+=3
            if run is not None and last-run>=8: L(run,y,last,y,W4)
            if j<m-1:
                k=a+((j%2)*bl/2+rg.uniform(4,10))
                while k<b-4:
                    if rg.random()<0.6 and free(k,y+step-2): L(k,y,k,y+step,W4)
                    k+=bl

# ---------------------------------------------------------------- outline numbers (photo pixels)
OUT=[(481,1615),(481,1228),(474,1222),(474,1100),(467,1094),(466,945),(462,940),(462,745),(466,745),(466,728),
     (438,728),(438,392),(446,390),(446,346),(432,346),(432,320),(400,320),(400,300),(373,255),(346,300),(346,320),
     (100,320),(100,346),(86,346),(86,390),(93,392),(93,728),(0,728)]
SILH=OUT+[(-u,y) for u,y in OUT[::-1]][1:]
TOP_W=728; BUT_O=370; BUT_I=(125,169)     # walkway level, outer buttress inner face, inner buttress faces
TOW=(93,438)                              # tower inner and outer face

# ---------------------------------------------------------------- back: sky, trees, spire, roof
d.layer='back'
d.cloud(30,118,1.05); d.cloud(612,96,0.9); d.cloud(668,250,0.62); d.cloud(70,268,0.55)
d.bird(120,198); d.bird(146,186,0.8); d.bird(650,176,0.75); d.bird(676,166,0.6)
# the spire over the crossing, seen between the towers
sp=lambda y:2+12*(y-520)/(740-520)
for s in (-1,1): PL([(-10+s*sp(y),y) for y in (520,600,680,740)],W3)
for y in range(540,740,22): L(-10-sp(y),y,-10+sp(y),y,W4)
for y in range(540,720,22):
    L(-10-sp(y),y,-10+sp(y+22),y+22,W4)
    for s in (-1,1): L(-10+s*sp(y),y,-10+s*(sp(y)+5),y-6,W4)
L(-10,520,-10,478,W3); L(-18,494,-2,494,W3)
hatchP(-10,520,6,740,lambda u,y:-10+sp(y)*0.2<u<-10+sp(y),gap=3)
def trunk(x,base,top,tw=6.5):
    """Trunk with a root flare and bark marks, shaded on its right; its top hides in the crown."""
    d.path(f"M{f(x-tw-7)} {f(base)}q{f(6)} {f(-2)} {f(7)} {f(-11)}L{f(x-tw*0.7)} {f(top)}",W2)
    d.path(f"M{f(x+tw+7)} {f(base)}q{f(-6)} {f(-2)} {f(-7)} {f(-11)}L{f(x+tw*0.7)} {f(top)}",W2)
    for k,yb in enumerate(range(int(base-16),int(top+6),-13)): d.path(f"M{f(x-2+(k%2)*3)} {f(yb)}q2 -4 0 -8",W4)
    d.hatch(x+1,top,x+tw+3,base-3,gap=3.2,w=W4,clip=lambda xx,yy:xx<x+tw*0.7+(tw*0.3)*(yy-top)/(base-11-top)-1)
    d.path(f"M{f(x-tw-7)} {f(base)}h-6M{f(x+tw+7)} {f(base)}h7",W4)
def tree_at(x,cy,rx,ry,sd,tw):
    trunk(x,G,cy+ry*0.5,tw)
    d.new_layer(f'crown{sd}'); leafy(d,x,cy,rx,ry,seed=sd)
d.new_layer('treesnear'); tree_at(84,446,74,78,3,7.5); d.new_layer('treesnear2'); tree_at(720,444,72,80,5,7.5)
# ---------------------------------------------------------------- the facade
d.new_layer('facade')
d.occ_poly([(X(u),Y(y)) for u,y in SILH])
for (ua,ya_),(ub,yb_) in zip(SILH,SILH[1:]):
    du,dy=ub-ua,yb_-ya_                      # the outline runs counter-clockwise: outward normal is (-dy, du)
    L(ua,ya_,ub,yb_,W1 if (-dy>0 or du>0) else W2)

# --- towers: corner buttresses, paired lancets with louvres, cornice and parapet
def tower(s):
    i,o=TOW; bo=o-70; bi=i+75
    for u in (bo,bi): L(s*u,395,s*u,715,W2)
    for u in (o-14,bo+12,i+14,bi-12): L(s*u,404,s*u,712,W4)
    # crockets on the outer arrises of the corner buttresses
    for y in range(420,712,30):
        for u,dir_ in ((o,1),(i,-1)):
            PL([(s*u,y),(s*(u+dir_*7),y-6),(s*(u+dir_*3),y-11)],W3)
    # cornice: a corbel table of small round arches under the parapet, open parapet with quatrefoil holes
    L(s*(i-7),390,s*(o+8),390,W2); L(s*(i-7),378,s*(o+8),378,W3); L(s*i,346,s*o,346,W2)
    n=16; pw=(o-i)/n
    for k in range(n):
        u0=s*(i+k*pw); u1=s*(i+(k+1)*pw)
    for k in range(1,n,2): L(s*(i+k*pw),336,s*(i+k*pw),343,W4)   # the openwork parapet
    ca=f"a{f(pw*S/2)} {f(pw*S/2)} 0 0 1 {f(pw*S)} 0"
    d.path(f"M{f(X(min(s*i,s*o)))} {f(Y(378))}"+(f"v-1.9{ca}v1.9"*n),W4)
    hatchP(s*i,378,s*o,392,lambda u,y:True,gap=3.2)
    hatchP(s*i,346,s*o,356,lambda u,y:True,gap=2.8)
    # pinnacle at the outer corner
    L(s*346,320,s*400,320,W2); L(s*346,300,s*400,300,W3)
    pc=s*373
    hatchP(pc,256,pc+27,320,lambda u,y,pc=pc:(u>pc and u-pc<(y-255)*27/45-1.5) or (y>300 and u>pc),gap=2.6)
    L(s*373,255,s*373,244,W3); d.circle(X(s*373),Y(242),1.6,W3)
    # paired lancets (dark louvred openings, cross-hatched), set in two stepped orders under a hood moulding
    for c in (311,218):
        cu=s*c; hs=25; ys=490; yb=715
        APL(cu,hs,ys,8,yb,W2)
        APL(cu,hs+11,ys,12,yb,W3)
        APL(cu,hs+18,ys+6,15,None,W3)
        hatchP(cu-hs,420,cu+hs,yb,lambda u,y,cu=cu:in_opening(u,y,cu,hs,ys,8,yb),gap=2.5)
        hatchP(cu-hs,420,cu+hs,yb,lambda u,y,cu=cu:in_opening(u,y,cu,hs,ys,8,yb) and (y<560 or u<cu-6),gap=3.2,ang=135)
        hatchP(cu-hs-11,420,cu,yb,lambda u,y,cu=cu:in_opening(u,y,cu,hs+11,ys,12,yb) and not in_opening(u,y,cu,hs+1,ys,8,yb),gap=3.2)
    # clustered shafts of the pier between the lancets
    L(s*264.5,480,s*264.5,715,W4)
both(tower)

# spire is behind; walkway balustrade across the whole width at the foot of the towers
L(-466,728,466,728,W2); L(-462,745,462,745,W2); L(-462,737,462,737,W4)
d.path(f"M{f(X(-462))} {f(Y(745))}"+(f"a{f(10*S)} {f(10*S)} 0 0 1 {f(20*S)} 0"*46),W4)   # its little arches
for s in (-1,1):  # cast shadow under the balustrade on the tower bases is part of the gallery hatch below
    pass

# --- grand gallery (745-940): a continuous arcade of slender columns; the centre is open to the sky
GA_T=790; GA_S=808; GA_B=925
cols=[]
for s in (-1,1):
    for k in range(4): cols.append(s*(462-k*30.7))
    for k in range(7): cols.append(s*(BUT_O-k*33.5))
    cols.append(s*BUT_I[1])
for k in range(9): cols.append(-125+k*250/8)
cols=sorted(set(round(c,1) for c in cols))
L(-462,760,462,760,W3)
for a,b in zip(cols,cols[1:]):
    if b-a<10: continue
    hs=(b-a)/2-3; cu=(a+b)/2
    APL(cu,hs,GA_S,hs*0.35,None,W3)
    centre=abs(cu)<125
    if not centre:
        hatchP(cu-hs,GA_T-6,cu+hs,GA_B,lambda u,y,cu=cu,hs=hs:in_opening(u,y,cu,hs,GA_S,hs*0.35,GA_B),gap=3.2)
        hatchP(cu-hs,GA_T-6,cu+hs,GA_B,lambda u,y,cu=cu,hs=hs:in_opening(u,y,cu,hs,GA_S,hs*0.35,GA_B) and y<850,gap=3.2,ang=135)
for c in cols:
    L(c-3,GA_S,c-3,GA_B,W3); L(c+3,GA_S,c+3,GA_B,W3)
    L(c-5,GA_S,c+5,GA_S,W4)
# the gable of the nave roof seen through the open centre of the gallery, broken by the columns
ccols=[c for c in cols if abs(c)<=126]
def between(u): return all(abs(u-c)>6 for c in ccols)
for sg in (-1,1):
    run=None
    for k in range(61):
        t=k/60; p=(sg*86*(1-t),925-113*t)
        if between(p[0]): run=run or p; last=p
        elif run: L(*run,*last,W2); run=None
    if run: L(*run,*last,W2)
hatchP(0,812,86,925,lambda u,y:u>3 and y>812+u*113/86+3 and between(u),gap=2.6)
# the buttresses run through the gallery as clustered shafts
for s in (-1,1):
    for u in (BUT_O,BUT_I[0],BUT_I[1]): L(s*u,745,s*u,940,W2)
L(-462,GA_B,462,GA_B,W2); L(-466,940,466,940,W2); L(-466,955,466,955,W3)
hatchP(-466,955,466,962,lambda u,y:True,gap=3.2)

# --- rose level (955-1185)
# centre: the rose under a round relieving arch
RC=1092
PL(parc(0,0,125,1087,180,0,20),W2); PL(parc(0,0,114,1087,180,0,20),W3)
d.circle(X(0),Y(RC),90*S,W2); d.circle(X(0),Y(RC),83*S,W3); d.circle(X(0),Y(RC),50*S,W3); d.circle(X(0),Y(RC),18*S,W3); d.circle(X(0),Y(RC),8*S,W4)
for k in range(24):
    a=math.radians(k*15+7.5); L(50*math.cos(a),RC-50*math.sin(a),83*math.cos(a),RC-83*math.sin(a),W4)
for k in range(24):
    a=math.radians(k*15); d.circle(X(72*math.cos(a)),Y(RC-72*math.sin(a)),3.6*S*1.4,W4)
for k in range(12):
    a=math.radians(k*30); L(18*math.cos(a),RC-18*math.sin(a),50*math.cos(a),RC-50*math.sin(a),W4)
def rose_glass(u,y):
    r=math.hypot(u,y-RC); a=math.degrees(math.atan2(RC-y,u))%360
    if r>81 or r<20 or 47<r<53: return False
    if r>53:
        if abs(((a-7.5)%15)-7.5)*math.pi/180*r<3.2: return False
        if math.hypot(u-72*math.cos(math.radians(round(a/15)*15)),y-(RC-72*math.sin(math.radians(round(a/15)*15))))<7: return False
    elif abs(((a)%30+15)%30-15)*math.pi/180*r<3: return False
    return True
hatchP(-82,RC-82,82,RC+82,rose_glass,gap=2.5)
hatchP(-90,RC-90,90,RC+90,lambda u,y:83<math.hypot(u,y-RC)<90 and (u<-20 or y<RC-40),gap=2.4)
# spandrel roundels with trefoils
def roundel(u,y,r=17):
    d.circle(X(u),Y(y),r*S,W3)
    d.circle(X(u),Y(y),r*0.45*S,W4)
for u in (-108,108,-303,-183,183,303): roundel(u,975 if abs(u)<120 else 985)
# side bays: a large pointed arch over a blind rose and two arched windows
for s in (-1,1):
    cu=s*268
    APL(cu,100,1100,16,1185,W2)
    APL(cu,90,1100,18,1185,W3)
    d.circle(X(cu),Y(1033),33*S,W2); d.circle(X(cu),Y(1033),9*S,W3)
    for k in range(6):
        a=math.radians(k*60+30); d.circle(X(cu+21*math.cos(a)),Y(1033-21*math.sin(a)),8*S,W4)
    hatchP(cu-34,1000,cu+34,1066,lambda u,y,cu=cu:31>math.hypot(u-cu,y-1033)>28 and (u<cu or y<1033),gap=2.2)
    for wc in (cu-46,cu+46):
        APL(wc,34,1102,10,1185,W3)
        PL([(wc-22,1185)]+parc(0,wc,22,1102,180,0,8)+[(wc+22,1185)],W2)
        hatchP(wc-22,1075,wc+22,1185,lambda u,y,wc=wc:abs(u-wc)<22 and (y>1102 or math.hypot(u-wc,y-1102)<22),gap=2.3)
        hatchP(wc-34,1060,wc+34,1185,lambda u,y,wc=wc:in_opening(u,y,wc,34,1102,10,1185) and not (abs(u-wc)<23 and (y>1102 or math.hypot(u-wc,y-1102)<23)) and u<wc-12,gap=3)
# tabernacles with little gables on the buttress fronts
def tabernacle(u):
    PL([(u-22,1185),(u-22,1105),(u,1062),(u+22,1105),(u+22,1185)],W3)
    PL([(u-14,1185),(u-14,1128)]+parc(0,u,14,1128,180,0,6)+[(u+14,1185)],W4)
    PL([(u,1062),(u,1048)],W4)
    hatchP(u,1062,u+22,1105,lambda uu,y:y>1062+(uu-u)*43/22+2,gap=2.6)
    hatchP(u-14,1110,u+14,1185,lambda uu,y:abs(uu-u)<14 and (y>1128 or math.hypot(uu-u,y-1128)<14) and uu<u+4,gap=2.8)
for u in (-420,-147,147,420): tabernacle(u)
for s in (-1,1):
    for u in (BUT_O,BUT_I[0],BUT_I[1]): L(s*u,955,s*u,1185,W2)
    L(s*474,1100,s*467,1094,W3)

# --- balustrade (1185-1215)
L(-474,1185,474,1185,W2); L(-474,1192,474,1192,W3); L(-474,1215,474,1215,W2)
for k in range(40): u=-468+k*24; L(u,1194,u,1213,W4)

# --- Gallery of Kings (1218-1318): 28 crowned figures in a trefoil-headed arcade
L(-478,1220,478,1220,W2); L(-478,1232,478,1232,W3)
hatchP(-478,1232,478,1240,lambda u,y:True,gap=3.2)
N=28; K0=-425; KP=850/N
ka=f"a{f((KP/2-1)*S)} {f((KP/2-1)*S)} 0 0 1 {f((KP-2)*S)} 0"
d.path(f"M{f(X(K0+1))} {f(Y(1250))}"+(ka+f"m{f(2*S)} 0")*N,W4)
for k in range(N+1):
    u=K0+k*KP; L(u,1241,u,1300,W3)
for k in range(N):
    c=K0+(k+0.5)*KP
    # figure: crowned head, shoulders and a long robe
    PL([(c-10,1300),(c-9,1286),(c-9,1270),(c-5,1265),(c-5,1248),(c-2.5,1252),(c,1246),(c+2.5,1252),(c+5,1248),(c+5,1265),(c+9,1270),(c+9,1286),(c+10,1300)],W4)
L(-478,1300,478,1300,W2); L(-481,1318,481,1318,W2); L(-481,1309,481,1309,W4)

# --- portals (1318-1615)
def portal(cu,hs,apex,ys,orders,step,door_hs,door_top,trumeau=True):
    r=(hs*hs+(ys-apex)**2)/(2*hs); off=r-hs          # arc centres so the outer arch reaches the apex
    inner=hs-orders*step
    for j in range(orders+1):                          # concentric archivolts sharing the arc centres
        h=hs-j*step; w=W2 if j in (0,orders) else W4 if j%2 else W3
        APL(cu,h,ys,off,1580,w)
    # springing line and plinth
    L(cu-hs,ys,cu-inner,ys,W3); L(cu+inner,ys,cu+hs,ys,W3)
    L(cu-hs,1580,cu-door_hs,1580,W3); L(cu+door_hs,1580,cu+hs,1580,W3)
    # tympanum: two lintels with rows of figures, a seated figure group above, then the doors
    L(cu-inner,door_top,cu+inner,door_top,W2)
    for yy in (door_top-30,door_top-58): L(cu-inner,yy,cu+inner,yy,W3)
    for yy in (door_top,):     # a row of small standing figures on the lintel
        n=int(2*inner/15); pts=[]
        for k in range(n):
            fu=cu-inner+(k+0.5)*2*inner/n
            pts+=[(fu-4,yy-1),(fu-3.5,yy-17),(fu,yy-23),(fu+3.5,yy-17),(fu+4,yy-1)]
        PL(pts,W4)
    ty=door_top-58
    d.circle(X(cu),Y(ty-38),4*S,W4); PL([(cu-8,ty-1),(cu-7,ty-31),(cu+7,ty-31),(cu+8,ty-1)],W4)
    for sg in (-1,1):
        for k in (1,):
            fu=cu+sg*k*17
            if abs(fu-cu)<inner-16: d.circle(X(fu),Y(ty-26+k*3),2.8*S,W4); PL([(fu-4,ty-1),(fu-3.5,ty-21+k*3),(fu+3.5,ty-21+k*3),(fu+4,ty-1)],W4)
    PL([(cu-door_hs,1595),(cu-door_hs,door_top+4),(cu+door_hs,door_top+4),(cu+door_hs,1595)],W2)
    if trumeau: L(cu-5,door_top+4,cu-5,1595,W3); L(cu+5,door_top+4,cu+5,1595,W3)
    # shade: the left embrasure and the soffit shade the recess; the doors are dark wood
    band=lambda u,y,j:in_opening(u,y,cu,hs-j*step,ys,off,1580) and not in_opening(u,y,cu,hs-(j+1)*step,ys,off,1580)
    for j,(gl,gr) in enumerate(((5,9),(3.6,9),(3.2,5),(2.6,3.6),(2.6,3.2))):
        hatchP(cu-hs,apex,cu,1580,lambda u,y,j=j:band(u,y,j) and u<cu,gap=gl)
        if gr<9: hatchP(cu,apex,cu+hs,1580,lambda u,y,j=j:band(u,y,j) and u>=cu,gap=gr)
    hatchP(cu-hs,apex,cu,1580,lambda u,y:in_opening(u,y,cu,hs-3*step,ys,off,1580) and not in_opening(u,y,cu,inner,ys,off,1580) and u<cu,gap=3.2,ang=135)
    hatchP(cu-inner,door_top-62,cu+inner,door_top,lambda u,y:u<cu-inner+14 and in_opening(u,y,cu,inner,ys,off,1580),gap=2.8)
    hatchP(cu-door_hs,door_top+4,cu+door_hs,1595,lambda u,y:abs(u-cu)<door_hs and not (trumeau and abs(u-cu)<6),gap=2.6)
    hatchP(cu-door_hs,door_top+4,cu+door_hs,1595,lambda u,y:abs(u-cu)<door_hs and not (trumeau and abs(u-cu)<6),gap=3.2,ang=135)
portal(0,127,1323,1508,5,9,48,1515)
portal(-276,100,1365,1508,5,8,45,1530)
portal(276,100,1358,1508,5,8,45,1530)
# gable over the Portal of the Virgin (left)
arch_l=lambda u,y,m=3:in_opening(u,y,-276,100+m,1508,52,1600)
for sg in (-1,1):
    for top,hw,w in ((1322,107,W2),(1339,95,W3)):
        for k in range(24):
            t0,t1=k/24,(k+1)/24; a=(-276+sg*hw*t0,top+(1470-top)*t0); b=(-276+sg*hw*t1,top+(1470-top)*t1)
            if not arch_l(*a) and not arch_l(*b): L(*a,*b,w)
    for t in range(1,8):
        uu=-276+sg*107*t/8; yy=1322+148*t/8; PL([(uu,yy),(uu+sg*5,yy-7),(uu+sg*9,yy-6)],W4)
hatchP(-276,1322,-169,1470,lambda u,y:y>1322+(u+276)*148/107+1 and y<1339+(u+276)*131/95-1 and not arch_l(u,y,5),gap=2.6)
# statues in canopied niches on the buttresses
def niche(u):
    PL([(u-15,1515),(u-15,1450),(u,1430),(u+15,1450),(u+15,1515)],W3)
    d.circle(X(u),Y(1460),4*S,W4); PL([(u-6,1468),(u-7,1505),(u+7,1505),(u+6,1468)],W4)
    L(u-17,1515,u+17,1515,W3); L(u-17,1521,u+17,1521,W4)
    hatchP(u+6,1450,u+15,1515,lambda uu,y:True,gap=2.4)
for u in (-421,-150,150,421): niche(u)
# buttress faces in the portal zone, and their cast shadow on the wall to the right
for s in (-1,1):
    for u in (BUT_O,BUT_I[0],BUT_I[1]): L(s*u,1318,s*u,1595,W2)
SH=30   # how far a buttress throws its shadow onto the wall to its right (light at 45 degrees)
def shadow(u,y0,y1,avoid=lambda uu,y:False):
    hatchP(u,y0,u+SH,y1,lambda uu,y:uu-u<SH and y>y0+(uu-u)+2 and not avoid(uu,y),gap=3.2)
lanc=lambda uu,y:any(in_opening(uu,y,c,26,490,8,715) for c in (-311,-218,218,311))
for u in (-BUT_O,-BUT_I[0],BUT_I[1]):
    shadow(u,1326,1595,lambda uu,y:any(in_opening(uu,y,c,h+3,1508,o,1600) for c,h,o in ((0,127,71),(-276,100,52),(276,100,52))) or (abs(uu+150)<17 and 1428<y<1522))
    shadow(u,962,1185,lambda uu,y:in_opening(uu,y,268*(1 if u>0 else -1),102,1100,16,1190) or math.hypot(uu,y-1087)<127)
    shadow(u,745,925,lambda uu,y:y>GA_T-8 and not any(abs(uu-c)<4 for c in cols))
shadow(-368,395,715,lanc); shadow(168,395,715,lanc)
# ashlar courses: few on the lit left, more toward the right
def free(u,y):
    if abs(u)>474: return False
    if any(in_opening(u,y,c,h+8,1508,o,1600) for c,h,o in ((0,127,71),(-276,100,52),(276,100,52))): return False
    if 1422<y<1530 and any(abs(u-c)<22 for c in (-421,-150,150,421)): return False
    if -390<u<-162 and y<1478 and y>1322+abs(u+276)*148/107-8: return False
    return True
for ua,ub,n in ((-481,-370,3),(-370,-169,4),(-169,-125,2),(-125,125,6),(125,169,3),(169,370,7),(370,481,5)):
    ashlar(ua,ub,1326,1580,free,n)
def free2(u,y):
    if math.hypot(u,y-1087)<128: return False
    if any(math.hypot(u-ru,y-ry)<24 for ru,ry in ((-108,975),(108,975),(-303,985),(-183,985),(183,985),(303,985))): return False
    for s in (-1,1):
        if in_opening(u,y,s*268,104,1100,16,1190): return False
        if abs(u-s*420)<26 or abs(u-s*147)<26: return False
    return y<1180
for ua,ub,n in ((-467,-370,3),(-370,-169,3),(-169,-125,2),(-125,125,4),(125,169,3),(169,370,5),(370,467,5)):
    ashlar(ua,ub,962,1182,free2,n)
def free3(u,y):
    if any(in_opening(u,y,sg*c,25+20,496,15,720) for sg in (-1,1) for c in (311,218)): return False
    if any(abs(abs(u)-v)<5 for v in (368,424,380,93,107,156,168,264)): return False
    return 93<abs(u)<438 and y>398
for sg in (-1,1):
    for ua,ub,n in ((368,438,3 if sg<0 else 4),(168,368,4 if sg<0 else 6),(93,168,3 if sg<0 else 4)):
        a,b=sorted((sg*ua,sg*ub)); ashlar(a,b,398,712,free3,n)
# the light from the upper left at facade scale: a light tone over the right-hand buttress and the right
# tower's right face (the openings there keep their own, denser hatching)
hatchP(370,728,481,1615,lambda u,y:u<(466 if y<940 else 474 if y<1222 else 481)-1.5 and not (GA_T-8<y<GA_B) and not (1428<y<1522 and abs(u-421)<17) and not (1060<y<1186 and abs(u-420)<23) and not (1232<y<1318),gap=4)
hatchP(368,392,438,728,lambda u,y:u<436.5,gap=4)

# ---------------------------------------------------------------- the square in front
d.new_layer('ground'); d.occ_poly([(0,G+0.5),(800,G+0.5),(800,600),(0,600)])
for xa,xb in ((0,66),(102,700),(738,800)): d.line(xa,G,xb,G,W2)
VX,VY=400,548
for y,half in ((567,250),(575,300),(588,360)):           # bed joints, breaking up away from the centre
    x=VX-half
    while x<VX+half:
        ln=rg.uniform(30,70); fade=abs(x-VX)/half
        if rg.random()>fade*0.9: d.line(x,y,min(x+ln,VX+half),y,W4)
        x+=ln+rg.uniform(8,30)*(1+2*fade)
for k in range(-6,7):                                    # joints converging on the centre
    xg=VX+k*46; fade=abs(k)/7
    if rg.random()<fade*0.6: continue
    yb=G+(22-12*fade)
    t=(yb-480)/(G-480); d.line(xg,G+2,VX+(xg-VX)*t,yb,W4)
# cast shadow of the front's right corner and of the trees on the paving
hatch_poly(d,[(X(481)-4,G+0.5),(X(481)+46,G+0.5),(X(481)+34,G+8),(X(481)-4,G+8)],gap=3.6)
for x in (84,720): hatch_poly(d,[(x+4,G+1),(x+42,G+1),(x+34,G+6),(x+2,G+6)],gap=3.6)
save(d,"paris-notre-dame",QUIZ)
