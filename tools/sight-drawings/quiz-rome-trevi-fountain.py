# Reference photo: File:Fontaine Trevi - Rome.jpg by Wilfredo Rodríguez (Wilfredor) (CC0), https://commons.wikimedia.org/wiki/File:Fontaine_Trevi_-_Rome.jpg
from lib import *
# Quiz picture for rome-q06 (Story 5.2, D1/D3): the Trevi Fountain seen from the front. The Palazzo Poli facade
# with its triumphal-arch centre (four giant columns, attic with statues and the papal arms), Oceanus in the
# central niche on his shell, the two sea horses with their tritons, the rock cascade and the wide basin with a
# few coins glinting in the water. Traced from the photo; the people, the neighbouring houses and all lettering
# (the attic inscription and the frieze) are left out: the inscription band is drawn empty.
# All coordinates are photo pixels: u = offset from the facade axis (x 624), y = photo row.
# Mapping to the canvas: X = 400 + 0.74 u, Y = 600 - 0.74 (777 - y) (real proportions, no stretching).
import random, re
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
S=0.74
def X(u): return 400+u*S
def Y(y): return 600-(777-y)*S
def U(x): return (x-400)/S
def PY(yc): return 777-(600-yc)/S
rg=random.Random(7)

class DR(D):
    """Polylines are chained into the previous path of the same weight with a relative move and written in
    relative coordinates, rounded to half pixels for outlines and structure, to whole pixels for detail and
    texture (smaller file)."""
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
        q=(lambda v:round(v*2)/2) if w in (W1,W2) else round
        pts=[(q(x),q(y)) for x,y in pts]
        pts=[p for i,p in enumerate(pts) if i==0 or p!=pts[i-1]]
        if len(pts)<2: return
        ps=s._start(*pts[0],w); out=""; px,py=pts[0]
        for x,y in pts[1:]: out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
        ps[-1]=(ps[-1]+"l"+out.rstrip()).replace(" -","-")
        if close: ps[-1]+="z"; px,py=pts[0]
        s.pen=((s.layer,w),(px,py))
    def line(s,x1,y1,x2,y2,w=W2): s.pl([(x1,y1),(x2,y2)],w)
    def occ_poly(s,pts):
        pts=[(round(x),round(y)) for x,y in pts]; o=f"M{pts[0][0]} {pts[0][1]}l"; px,py=pts[0]
        for x,y in pts[1:]:
            if (x,y)!=(px,py): o+=f"{x-px} {y-py} "; px,py=x,y
        s.occs[s.layer].append(o.rstrip().replace(" -","-")+"z")
    def svg(s):
        def z(m):
            t=re.sub(r'(?<![\d.])0\.(\d)',r'.\1',m.group(0))
            t=re.sub(r'l(-?[\d.]+) 0(?=[mMz"])',r'h\1',t)          # single horizontal / vertical steps
            return re.sub(r'l0 ?(-?[\d.]+)(?=[mMz"])',r'v\1',t)
        out=re.sub(r' d="[^"]*"',z,D.svg(s)).replace(' stroke-linecap="round" stroke-linejoin="round"','')
        return out.replace('height="600">','height="600" stroke-linecap="round" stroke-linejoin="round">',1)
d=DR()
def L(u1,y1,u2,y2,w=W2): d.line(X(u1),Y(y1),X(u2),Y(y2),w)
def PL(pts,w=W2,close=False): d.pl([(X(u),Y(y)) for u,y in pts],w,close)
def R(u0,y0,u1,y1,w=W3): PL([(u0,y0),(u1,y0),(u1,y1),(u0,y1)],w,True)
def OCC(pts): d.occ_poly([(X(u),Y(y)) for u,y in pts])
def OCR(u0,y0,u1,y1): OCC([(u0,y0),(u1,y0),(u1,y1),(u0,y1)])
def both(fn):
    fn(-1); fn(1)
def arc(uc,yc,r,a0,a1,n=12,ry=None):
    ry=ry or r
    return [(uc+r*math.cos(math.radians(a0+(a1-a0)*i/n)),yc-ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def curve(pts,n=6):
    """Smooth open curve through points (Catmull-Rom), returned as a dense polyline."""
    out=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(n):
            t=k/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out
def C(pts,w=W2,n=6): PL(curve(pts,min(n,3 if w==W4 else 4)),w)
def hatchP(u0,y0,u1,y1,clip,gap=3.2,w=W4,ang=45):
    """45-degree hatching in a photo-coordinate box, clip(u,y) in photo coordinates. Lines lie on x+y=integer.
    gap <= 2.7 gives 3 px (deep shade), <= 3.4 gives 4 px, else 5 px (along x)."""
    g=3 if gap<=2.7 else 4 if gap<=3.4 else 5
    sg=1 if ang==45 else -1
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

WING=447            # outer face of the wings
PIL=(-435,-356,-277)        # wing pilaster axes (left half); mirrored on the right
WIN=(-395,-316,-236)        # window axes (left half)
COL=(195,90)                # giant columns of the centre, |u|
CB=219              # half width of the projecting centre block

# ================================================================ sky
d.layer='back'
d.cloud(18,92,0.95); d.cloud(640,70,0.9); d.cloud(700,168,0.55); d.cloud(40,190,0.5)
d.bird(120,140); d.bird(142,130,0.75); d.bird(675,128,0.7); d.bird(655,118,0.55)

# ================================================================ facade (wall, windows, entablature)
d.layer='front'
SKY=[(-464,275),(-464,262),(-454,262),(-454,236),(-447,236),(-454,236),(-454,228),(-224,228),(-224,170),(-208,170),
     (-208,136),(-176,136),(-176,146),(-104,146),(-104,136),(-76,136),(-76,148)]
SILH=SKY+[(-u,y) for u,y in SKY[::-1]]
OCC([(-WING,600)]+[p for p in SILH]+[(WING,600)])
# skyline: W1 outline
PL([(-WING,548),(-WING,275),(-464,275),(-464,262),(-454,262),(-454,236),(-454,228),(-224,228),(-224,170),(-208,170),
    (-208,136),(-176,136),(-176,146),(-104,146),(-104,136),(-76,136),(-76,148),(76,148),(76,136),(104,136),(104,146),
    (176,146),(176,136),(208,136),(208,170),(224,170),(224,228),(454,228),(454,262),(464,262),(464,275),(WING,275),(WING,548)],W1)

def wing(s):
    # attic storey of the wing: cornice, small windows and garland panels
    L(s*454,236,s*224,236,W3); L(s*447,240,s*224,240,W4)
    hatchP(min(s*454,s*224),236,max(s*454,s*224),241,lambda u,y:True,gap=3.6)
    for c in WIN:
        c=s*abs(c)
        R(c-11,242,c+11,262,W3); L(c,242,c,262,W4); L(c-11,251,c+11,251,W4)
        hatchP(c-11,242,c+11,262,lambda u,y,c=c:abs(u-c)<11,gap=3.4)
    for a,b in ((-447,-407),(-383,-328),(-304,-248)):
        a,b=sorted((s*abs(a),s*abs(b)))
        R(a+3,244,b-3,259,W4)
    # main cornice (projecting), dentils, frieze, architrave
    L(s*464,262,s*224,262,W2); L(s*459,268,s*224,268,W3); L(s*453,275,s*224,275,W2)
    hatchP(min(s*459,s*224),268,max(s*459,s*224),279,lambda u,y:True,gap=3.6)
    for k in range(int((WING-224)/8)):
        u=s*(WING-3-k*8); L(u,280,u,284,W4)
    L(s*WING,285,s*224,285,W3); L(s*WING,298,s*224,298,W3)
    # pilasters: capital, shaft with the shade on its right face
    for p in PIL:
        p=s*abs(p)
        L(p-12,318,p-12,540,W2 if abs(p)<430 else W4); L(p+12,318,p+12,540,W2)
        R(p-15,314,p+15,318,W3)
        PL([(p-12,345),(p-12,326)],W3); PL([(p+12,345),(p+12,326)],W3); L(p-12,345,p+12,345,W3)
        for sg in (-1,1): C([(p+sg*9,320),(p+sg*14,322),(p+sg*15,327),(p+sg*12,329),(p+sg*11,325)],W4,2)   # volutes
        for k in (-7,0,7): PL([(p+k-4,345),(p+k-3,336),(p+k,331),(p+k+3,336),(p+k+4,345)],W4)            # leaves
        hatchP(p+6,345,p+16,540,lambda u,y:True,gap=3.5)   # shaded side of the shaft and its cast shadow on the wall
    # bays: windows on two floors
    for c in WIN:
        c=s*abs(c)
        # upper floor: segmental hood, framed window with a casement cross, balcony on corbels
        PL(arc(c,318,20,180,0,8,11),W3); L(c-21,318,c+21,318,W3)
        R(c-16,321,c+16,357,W3); R(c-10,326,c+10,357,W3)
        L(c,326,c,357,W4); L(c-10,338,c+10,338,W4)
        hatchP(c-10,326,c+10,357,lambda u,y,c=c:abs(u-c)<10 and (y<334 or u>c),gap=3.4)
        hatchP(c-16,318,c+18,324,lambda u,y:True,gap=3.4)
        R(c-19,357,c+19,383,W3); L(c-17,362,c+17,362,W4); L(c-17,378,c+17,378,W4)
        for k in range(-2,3): L(c+k*6,364,c+k*6,377,W4)
        for sg in (-1,1): PL([(c+sg*16,383),(c+sg*16,391),(c+sg*13,395),(c+sg*11,391),(c+sg*11,383)],W4)
        hatchP(c-19,383,c+19,392,lambda u,y,c=c:u>c-16 and y<387,gap=3.4)
        # lower floor: triangular pediment, framed window, balcony on corbels
        PL([(c-23,447),(c,430),(c+23,447)],W3); L(c-24,447,c+24,447,W3)
        hatchP(c-23,447,c+23,451,lambda u,y:True,gap=3.4)
        R(c-17,451,c+17,502,W3); R(c-10,458,c+10,502,W3)
        L(c,458,c,502,W4); L(c-10,472,c+10,472,W4)
        hatchP(c-10,458,c+10,502,lambda u,y,c=c:abs(u-c)<10,gap=3.2)
        R(c-19,502,c+19,524,W3); L(c-17,507,c+17,507,W4); L(c-17,519,c+17,519,W4)
        for k in range(-2,3): L(c+k*6,509,c+k*6,518,W4)
        for sg in (-1,1): PL([(c+sg*16,524),(c+sg*16,530),(c+sg*13,534),(c+sg*11,530),(c+sg*11,524)],W4)
        # ground floor windows (dark, behind iron bars)
        R(c-10,560,c+10,598,W3); L(c-14,556,c+14,556,W3)
        hatchP(c-10,560,c+10,598,lambda u,y,c=c:abs(u-c)<10,gap=3.4)
    # string course between the floors
    for a,b in ((-423,-368),(-344,-289),(-265,-219)):
        a,b=sorted((s*abs(a),s*abs(b)))
        L(a,401,b,401,W3); L(a,413,b,413,W3)
        hatchP(a,413,b,416,lambda u,y:True,gap=3.4)
    # base course
    L(s*WING,540,s*224,540,W2); L(s*WING,548,s*224,548,W2)
both(wing)

# ---------------------------------------------------------------- centre block
# upper attic: balustrades, pedestals, cornice
for s in (-1,1):
    L(s*224,170,s*76,170,W2); L(s*224,176,s*76,176,W3)
    hatchP(min(s*224,s*76),170,max(s*224,s*76),179,lambda u,y:True,gap=3.6)
    for a,b in ((176,208),(76,104)):
        a,b=sorted((s*a,s*b)); R(a,136,b,170,W2); L(a-2,141,b+2,141,W4)
        hatchP(b-7,141,b,170,lambda u,y:True,gap=3.2)
    a,b=sorted((s*104,s*176))
    L(a,150,b,150,W3); L(a,165,b,165,W3)
    for k in range(int((b-a)/7)):
        u=a+5+k*7; L(u,151,u,164,W4)
    hatchP(a,150,b,165,lambda u,y,a=a:(u-a)%7>4.5 or (u-a)%7<1.5,gap=3.4)
L(-76,148,76,148,W2); L(-76,154,76,154,W3)
# attic body: empty inscription panel and two side panels, the attic cornice below
R(-76,186,76,236,W2); R(-70,191,70,231,W3)
hatchP(-76,186,76,193,lambda u,y:u<74,gap=3.2); hatchP(68,186,76,236,lambda u,y:True,gap=3.2)
for s in (-1,1):
    a,b=sorted((s*118,s*162)); R(a,196,b,230,W3); R(a+4,200,b-4,226,W4)
    hatchP(b-4,200,b,230,lambda u,y:True,gap=3.2)
    for u in (s*208,s*104): L(u,176,u,236,W3)
L(-224,236,224,236,W2); L(-226,242,226,242,W2); L(-226,250,226,250,W3); L(-222,256,222,256,W3)
hatchP(-226,242,226,256,lambda u,y:y>250,gap=3.6)
for k in range(55): u=-216+k*8; L(u,258,u,262,W4)
L(-219,263,219,263,W3); L(-219,287,219,287,W3); L(-219,299,219,299,W3)   # frieze (empty) and architrave
for s in (-1,1): L(s*CB,240,s*CB,548,W2)
# relief panels, inscription bands, side niches
for s in (-1,1):
    a,b=sorted((s*116,s*166))
    R(a-2,320,b+2,388,W2); R(a+3,325,b-3,383,W4)
    m=(a+b)/2   # a loosely suggested relief group: two figures and a cloud of drapery
    C([(m-14,380),(m-12,358),(m-8,348),(m-4,345),(m-2,352),(m-4,366),(m-2,380)],W4,4)
    C([(m+2,380),(m+4,362),(m+10,350),(m+14,338),(m+18,346),(m+16,364),(m+18,380)],W4,4)
    d.circle(X(m-6),Y(341),2.6,W4); d.circle(X(m+13),Y(333),2.6,W4)
    C([(a+6,350),(m-14,342),(m-12,334)],W4,3)
    hatchP(a+3,325,b-3,383,lambda u,y,m=m:u>m+2 and u<m+18 and y>346,gap=3.2)
    L(a-4,394,b+4,394,W3); L(a-4,399,b+4,399,W4); R(a,399,b,413,W4); L(a-4,416,b+4,416,W3)
    R(a,422,b,530,W2)
    hatchP(a,422,b,530,lambda u,y,a=a:u<a+9 or y<430,gap=2.6)
    L(a-4,530,b+4,530,W3); R(a-2,530,b+2,536,W4)
# the giant order of the centre: piers behind the columns, then the columns themselves (own layer)
for s in (-1,1):
    for c in COL:
        p=s*c
        for e in (p-21,p+21): L(e,300,e,540,W3)
# central arch: archivolt, coffered half dome, impost, apse with columns
AR=(71,60,53); SPR=396
for r,w in zip(AR,(W2,W3,W2)):
    PL(arc(0,SPR,r,180,0,24),w)
for k in range(1,22,2):     # ornament on the archivolt band
    a=math.radians(180*k/22); rr=65.5
    d.circle(X(rr*math.cos(a)),Y(SPR-rr*math.sin(a)),1.7,W4)
def dome(u,y): return math.hypot(u,y-SPR)<53 and y<SPR
# coffers: a diamond lattice clipped to the half dome
for k in range(-12,13):
    for sg in (-1,1):
        seg=[]
        for j in range(107):
            uu=-53+j; p=(uu,SPR-6+uu*sg*0.9+k*8)
            if dome(*p) and p[1]>SPR-50: seg.append(p)
            elif len(seg)>1: PL([seg[0],seg[-1]],W4); seg=[]
            else: seg=[]
        if len(seg)>1: PL([seg[0],seg[-1]],W4)
hatchP(-53,SPR-53,53,SPR,lambda u,y:dome(u,y) and (u<10 or y<SPR-30),gap=2.6)
hatchP(-53,SPR-53,53,SPR,lambda u,y:dome(u,y) and u<-20,gap=3.2,ang=135)
# impost and the curved ledge of the apse
L(-78,396,78,396,W2); L(-78,402,78,402,W3)
for s in (-1,1):
    a,b=sorted((s*78,s*CB)); L(a,394,b,394,W3)
C([(-58,404),(-30,418),(0,422),(30,418),(58,404)],W2,5)
C([(-56,410),(-30,424),(0,428),(30,424),(56,410)],W3,5)
hatchP(-58,402,58,428,lambda u,y:y>404+ (1-(u/58)**2)*18 and y<410+(1-(u/56)**2)*18,gap=2.6)
# apse back wall (deep shade behind Oceanus)
hatchP(-34,428,34,532,lambda u,y:abs(u)<33 and (u<0 or y<455),gap=2.6)
hatchP(-34,428,34,500,lambda u,y:abs(u)<33 and u<-14,gap=3.2,ang=135)
L(-78,530,78,530,W3); L(-80,536,80,536,W3)

# ================================================================ giant columns
d.new_layer('columns')
for s in (-1,1):
    for c in COL+(56,38):
        p=s*c; big=c in COL; r=14 if big else 6.5
        top=330 if big else 432; base=528
        OCR(p-r-1,300 if big else 426,p+r+1,540)
        L(p-r,top,p-r,base,W2); L(p+r,top,p+r,base,W2)
        if big:
            # Corinthian capital: abacus, volutes, two rows of acanthus
            R(p-20,300,p+20,305,W3)
            PL([(p-20,305),(p-17,309),(p-19,313),(p-16,316)],W3); PL([(p+20,305),(p+17,309),(p+19,313),(p+16,316)],W3)
            PL([(p-16,316),(p-14,322),(p-16,327),(p-r,330)],W3); PL([(p+16,316),(p+14,322),(p+16,327),(p+r,330)],W3)
            for k in (-8,0,8): PL([(p+k-3,329),(p+k,318),(p+k+3,329)],W4)
            for k in (-4,4): PL([(p+k-3,318),(p+k,309),(p+k+3,318)],W4)
            L(p-r,330,p+r,330,W3)
            R(p-r-3,528,p+r+3,533,W3); R(p-r-5,533,p+r+5,540,W3)
            for k in range(6): u=p-r+3+k*4.5; L(u,334,u,526,W4) if k in (2,3) else None
            hatchP(p+r*0.2,330,p+r,528,lambda u,y:True,gap=2.6)
            hatchP(p-20,305,p+20,330,lambda u,y,p=p:u>p+6,gap=3.2)
        else:
            R(p-r-2,top-6,p+r+2,top,W3); PL([(p-r-1,top-6),(p,top-11),(p+r+1,top-6)],W4)
            R(p-r-2,base,p+r+2,base+4,W4)
            hatchP(p,top,p+r,base,lambda u,y:True,gap=2.6)

# the projecting centre throws a shadow on the right wing
hatchP(219,300,236,548,lambda u,y:u-219<(y-298)*0.6,gap=3.2)
# ================================================================ statues
d.new_layer('statues')
def robed(cu,yt,yb,sg=1,staff=False,hold=False):
    """A standing robed figure (attic and niche statues): head, shoulders, an arm across, falling folds."""
    h=yb-yt; k=h/100
    hd=(cu+sg*1.5*k,yt+7*k)
    body=[(cu-13*k,yb),(cu-15*k,yb-28*k),(cu-12*k,yb-55*k),(cu-11*k,yt+22*k),(cu-6*k,yt+15*k),(cu+6*k,yt+15*k),
          (cu+12*k,yt+24*k),(cu+13*k,yb-50*k),(cu+16*k,yb-24*k),(cu+15*k,yb)]
    OCC(body+[(cu+5*k,yt+12*k),(cu+6*k,yt),(cu-6*k,yt),(cu-5*k,yt+12*k)])
    d.occ_circle(X(hd[0]),Y(hd[1]),6.2*k*S+1)
    C(body,W3,4)
    d.circle(X(hd[0]),Y(hd[1]),6*k*S,W3)
    L(cu-12*k,yb,cu+15*k,yb,W3)
    # folds and an arm across the body
    C([(cu-11*k,yt+30*k),(cu,yt+40*k),(cu+10*k,yt+34*k)],W4,4)
    C([(cu-4*k,yt+42*k),(cu-6*k,yb-30*k),(cu-3*k,yb-4*k)],W4,4)
    if h>80: C([(cu+4*k,yt+48*k),(cu+6*k,yb-26*k),(cu+5*k,yb-4*k)],W4,4)
    C([(cu-12*k,yb-48*k),(cu-2*k,yb-40*k),(cu+13*k,yb-50*k)],W4,4)
    if staff: L(cu+sg*18*k,yt+5*k,cu+sg*14*k,yb,W3)
    if hold: C([(cu+sg*11*k,yt+26*k),(cu+sg*20*k,yt+16*k),(cu+sg*22*k,yt+4*k)],W3,4)
    hatchP(cu,yt,cu+16*k,yb,lambda u,y,cu=cu,k=k:u>cu+4*k and u<cu+15*k and y>yt+16*k,gap=3.2)
for cu,sg in ((-204,1),(-96,-1),(96,1),(204,-1)):
    robed(cu,158,233,sg,hold=True)
    OCR(cu-16,233,cu+16,240); R(cu-16,233,cu+16,240,W3)
robed(-141,432,522,1,hold=True)      # Abundance
robed(141,434,522,1,staff=True)      # Health
# papal arms on the attic: a cartouche shield under the tiara, keys behind, two fames with wings
# papal arms on the attic: the crossed keys behind, then the cartouche shield under the tiara and two fames
d.new_layer('keys')
for s in (-1,1):
    PL([(s*30,50),(s*12,82)],W3); PL([(s*33,54),(s*16,84)],W3)
    d.circle(X(s*32),Y(46),4.2*S,W3); PL([(s*25,55),(s*33,60)],W3)
d.new_layer('crown')
sh=[(-24,84),(-18,78),(-8,80),(0,76),(8,80),(18,78),(24,84),(20,98),(24,114),(20,130),(10,140),(0,148),(-10,140),(-20,130),(-24,114),(-20,98)]
ins=[(-14,90),(0,88),(14,90),(13,112),(14,126),(6,134),(0,138),(-6,134),(-14,126),(-13,112)]
OCC(sh); C(sh+[sh[0]],W2,3); C(ins+[ins[0]],W3,3)
for y in (100,112,124): C([(-12,y),(0,y-3),(12,y)],W4,3)   # the bends of the arms, plain
hatchP(0,76,24,148,lambda u,y:inside(sh)(u,y) and not inside(ins)(u,y) and u>4,gap=2.6)
hatchP(0,88,14,138,lambda u,y:inside(ins)(u,y) and u>6,gap=3.2)
tia=[(-9,74),(-10,62),(-8,50),(-4,40),(0,37),(4,40),(8,50),(10,62),(9,74)]
OCC(tia); C(tia,W3,4); L(-9,74,9,74,W3)
for y in (50,61,71): L(-9.5,y,9.5,y,W4)
L(0,37,0,29,W3); L(-3,32,3,32,W3)
hatchP(0,37,10,74,lambda u,y:inside(tia+[(0,74)])(u,y) and u>3,gap=3.2)
def fame(s):
    """A winged fame seated beside the arms, one arm raised toward the tiara."""
    M=lambda P:[(s*u,y) for u,y in P]
    wing_=M([(-54,92),(-60,84),(-70,82),(-80,88),(-84,96),(-78,98),(-80,104),(-72,104),(-70,110),(-62,108)])
    body=M([(-44,86),(-38,96),(-36,110),(-30,124),(-28,140),(-34,150),(-62,150),(-68,140),(-66,124),(-62,110),(-58,96),(-54,88)])
    OCC(wing_); C(wing_,W3,3)
    for t in range(3): C(M([(-58-t*6,92+t),(-66-t*5,96+t*2),(-70-t*4,104)]),W4,2)
def fame2(s):
    """The fame's body: seated, leaning toward the arms, knee forward, one arm raised toward the tiara."""
    M=lambda P:[(s*u,y) for u,y in P]
    body=M([(-46,86),(-40,92),(-38,104),(-40,113),(-33,119),(-27,124),(-29,132),(-33,145),(-29,150),(-62,150),(-66,138),
            (-64,122),(-62,106),(-58,94),(-54,88)])
    OCC(body); d.occ_circle(X(s*-50),Y(80),5.5*S+1)
    C(body+[body[0]],W3,2)
    d.circle(X(s*-50),Y(80),5.2*S,W3)
    C(M([(-41,93),(-35,86),(-31,77)]),W3,2); C(M([(-38,98),(-33,90),(-29,79)]),W3,2)   # raised arm
    C(M([(-60,118),(-46,118),(-34,121)]),W4,2)              # thigh and lap
    C(M([(-58,130),(-48,136),(-36,144)]),W4,2); C(M([(-52,98),(-50,108),(-56,118)]),W4,2)
    if s>0: L(30,80,34,56,W3); d.path(f"M{f(X(34)-2)} {f(Y(56))}l2-5l2 5",W4)   # the trumpet
    hatchP(min(s*-27,s*-66),86,max(s*-27,s*-66),150,
           lambda u,y:inside(body)(u,y) and (u>s*-49 if s<0 else u>47) and y>100,gap=3.2)
fame(-1); fame(1)
d.new_layer('fames')
fame2(-1); fame2(1)
for s in (-1,1): C([(s*22,146),(s*40,158),(s*58,154),(s*76,160)],W4,3)

# ---------------------------------------------------------------- Oceanus: cloak behind him, the figure, his shell
d.new_layer('cloak')
cloak=[(-12,452),(-26,450),(-38,456),(-36,464),(-30,468),(-32,484),(-24,496),(-28,514),(-36,536),(-8,538),(12,526),(26,506),(30,488),(20,480),(12,466)]
OCC(cloak); C(cloak,W3,4)
C([(-30,470),(-27,490),(-32,512),(-30,530)],W4,3); C([(-22,500),(-18,518),(-22,534)],W4,3); C([(22,490),(20,510),(12,524)],W4,3)
hatchP(-40,450,32,538,lambda u,y:inside(cloak)(u,y) and (u>14 or u<-27),gap=2.6)
d.new_layer('oceanus')
body=[(-5,446),(-18,453),(-20,462),(-15,470),(-13,482),(-16,492),(-14,510),(-14,528),(-18,535),(-6,536),(-5,512),(0,499),
      (6,510),(16,527),(22,535),(30,532),(20,512),(13,495),(12,482),(13,468),(11,453),(3,446)]
OCC(body); d.occ_circle(X(-1),Y(439),6.5*S+1)
C(body,W3,4)
d.circle(X(-1),Y(439),6.3*S,W3)
C([(-5,433),(-1,431),(4,434)],W4,2)                        # hair
C([(-6,443),(-5,452),(-1,456),(3,452),(4,443)],W4,3)      # beard
C([(-14,463),(-6,466),(0,464),(6,466),(11,463)],W4,3)     # chest
L(-1,467,-1,482,W4); C([(-8,474),(-1,476),(6,474)],W4,2)
C([(-14,484),(0,492),(13,496)],W3,3); C([(-15,492),(-2,500),(8,503)],W4,3)   # drapery around the hips
# arms: his right hand holds the cloak out to the side, the left rests on his hip
OCC([(-18,453),(-26,468),(-30,480),(-24,482),(-20,470),(-14,458)])
C([(-18,453),(-25,466),(-29,479)],W3,3); C([(-14,459),(-20,470),(-24,481)],W3,3); C([(-29,479),(-26,483),(-24,481)],W3,2)
C([(11,455),(16,466),(14,476),(9,480)],W3,3); C([(8,460),(11,468),(8,476)],W4,3)
C([(-12,512),(-10,526)],W4,2); C([(10,512),(18,526)],W4,2)
hatchP(0,446,30,536,lambda u,y:inside(body)(u,y) and u>5,gap=3.2)
d.new_layer('shell')
HU,HY,HR=0,584,50
rim=[]
for k in range(13):
    a=math.radians(166-k*152/12); rr=HR*(1 if k%2==0 else 0.93)
    rim.append((HU+rr*math.cos(a),HY-rr*math.sin(a)*0.98))
shellp=[(HU,HY)]+rim
OCC(shellp); C(rim,W2,3); PL([rim[0],(HU,HY),rim[-1]],W2)
for k in range(0,13,2):
    a=math.radians(166-k*152/12); PL([(HU,HY),(HU+HR*0.96*math.cos(a),HY-HR*0.96*math.sin(a))],W4)
hatchP(-50,530,50,586,lambda u,y:inside(shellp)(u,y) and (u>18 or y>570),gap=3.2)

# ================================================================ rocks (scogliera)
def rock(poly,facets=(),shades=(),deep=(),holes=()):
    """A travertine rock traced from the photo: outline, facet edges between its planes, hatched faces turned
    away from the light, cross-hatched cavities and a few small holes."""
    OCC(poly); PL(poly,W2,True)
    for fc in facets: C(fc,W3,2)
    for sp,g in shades:
        hatchP(min(p[0] for p in sp),min(p[1] for p in sp),max(p[0] for p in sp),max(p[1] for p in sp),
               lambda u,y,sp=sp:inside(sp)(u,y) and inside(poly)(u,y),gap=g)
    for dp in deep:
        PL(dp,W3,True)
        y0=min(p[1] for p in dp)
        hatchP(min(p[0] for p in dp),y0,max(p[0] for p in dp),max(p[1] for p in dp),lambda u,y,dp=dp:inside(dp)(u,y),gap=2.6)
        hatchP(min(p[0] for p in dp),y0,max(p[0] for p in dp),max(p[1] for p in dp),
               lambda u,y,dp=dp,y0=y0:inside(dp)(u,y) and y<y0+14,gap=3.6,ang=135)
    for hu,hy,hr in holes:
        d.path(f"M{f(X(hu)-hr)} {f(Y(hy))}a{f(hr)} {f(hr*0.6)} 0 1 0 {f(2*hr)} 0a{f(hr)} {f(hr*0.6)} 0 1 0 {f(-2*hr)} 0",W4)
d.new_layer('rocksback')
rock([(-504,660),(-494,630),(-480,604),(-466,582),(-450,568),(-432,561),(-414,563),(-400,573),(-390,590),(-384,612),(-380,660)],
     facets=[[(-466,582),(-458,598),(-440,606),(-420,604)],[(-494,630),(-478,626),(-462,630)]],
     shades=[([(-432,561),(-414,563),(-400,573),(-390,590),(-384,612),(-382,640),(-404,628),(-420,604),(-440,606),(-458,598),(-450,575)],3.6)],
     holes=[(-470,610,2.4),(-446,632,2)])
rock([(-400,660),(-398,600),(-380,586),(-356,578),(-330,580),(-312,586),(-296,580),(-270,574),(-246,570),(-226,576),(-210,588),(-196,582),
      (-176,577),(-160,585),(-150,600),(-148,660)],
     facets=[[(-380,586),(-370,598),(-340,602),(-318,596)],[(-270,574),(-262,590),(-240,594),(-214,594)],[(-176,577),(-170,592),(-156,598)]],
     shades=[([(-398,606),(-370,606),(-340,608),(-318,604),(-300,612),(-296,660),(-400,660)],3.6),
             ([(-246,570),(-226,576),(-210,588),(-210,602),(-240,600),(-240,594),(-214,594)],2.6),
             ([(-176,577),(-160,585),(-150,600),(-148,660),(-166,646),(-170,592)],3.6)])
rock([(160,660),(166,604),(186,590),(206,584),(226,572),(246,562),(266,558),(282,564),(296,576),(306,592),(310,660)],
     facets=[[(186,590),(200,600),(226,604),(250,598)],[(266,558),(262,578),(276,592),(296,598)]],
     shades=[([(266,558),(282,564),(296,576),(306,592),(308,612),(296,598),(276,592),(262,578)],2.6),
             ([(200,600),(226,604),(250,598),(276,592),(296,598),(308,612),(310,660),(190,660),(190,610)],3.6)])
rock([(290,660),(296,600),(320,590),(350,594),(380,600),(400,606),(412,620),(410,660)],
     facets=[[(320,590),(326,606),(352,610),(380,614)]],
     shades=[([(326,606),(352,610),(380,614),(400,606),(412,620),(410,660),(330,660)],3.6)])
rock([(380,660),(392,620),(410,596),(428,578),(440,556),(452,534),(468,512),(486,500),(502,502),(516,514),(526,534),(536,560),(541,572),(541,660)],
     facets=[[(452,534),(458,556),(470,570),(490,578)],[(486,500),(484,520),(496,540),(520,552)],[(428,578),(436,600),(456,610)]],
     shades=[([(502,502),(516,514),(526,534),(536,560),(541,572),(541,610),(520,590),(520,552),(496,540),(484,520),(486,500)],2.6),
             ([(410,596),(428,578),(436,600),(456,610),(470,620),(440,632),(400,632)],3.6)],
     holes=[(470,590,2.4),(500,600,2)])
# Oceanus' rock under the shell, with the upper ledge the water spills over
rock([(-66,620),(-62,606),(-58,596),(-48,590),(-40,582),(-26,580),(-18,586),(-6,582),(8,584),(20,580),(34,584),(44,590),(56,592),(64,602),(66,620)],
     facets=[[(-58,596),(-44,600),(-30,597)],[(-18,586),(-14,596),(-2,599),(12,597)],[(34,584),(38,596),(52,600)],[(-50,605),(-20,607),(20,607),(50,605)]],
     shades=[([(20,580),(34,584),(44,590),(56,592),(64,602),(66,620),(40,620),(38,596)],3.2)])
r=random.Random(3)
for k in range(-10,11):                    # thin threads of water falling from the ledge
    u=k*4.4+r.uniform(-1.2,1.2); y0=609+r.uniform(0,3)
    if r.random()<0.75: L(u,y0,u,y0+r.uniform(3,10),W4)

# ================================================================ sea horses and tritons
def triton(head,body,arms,shade_u,lines):
    """A triton seen from the front: bearded head with curly hair, broad shoulders and chest, arms."""
    hu,hy=head
    for a in arms: OCC(a)
    OCC(body); d.occ_circle(X(hu),Y(hy-0.5),6.2*S+1)
    for a in arms: C(a+[a[0]],W3,2)
    C(body,W3,3)
    PL(arc(hu,hy,5.6,-50,230,12),W3)                                         # head, open into the beard
    C([(hu-5.6,hy+2),(hu-3,hy+7),(hu,hy+8),(hu+3,hy+7),(hu+5.6,hy+2)],W3,2)   # beard
    C([(hu-6,hy-1),(hu-4,hy-6),(hu-1,hy-7),(hu+2,hy-6.5),(hu+5,hy-5),(hu+6.5,hy-1)],W4,2)   # curls
    for c in lines: C(c,W4,2)
    hatchP(min(p[0] for p in body),min(p[1] for p in body),max(p[0] for p in body),max(p[1] for p in body),
           lambda u,y:inside(body)(u,y) and u>shade_u,gap=3.2)
def horse(P,ou,oy,k,parts,shade):
    """A horse drawn in local units (chest at 0,0), placed at (ou,oy) with scale k."""
    T=lambda pts:[(ou+k*x,oy+k*y) for x,y in pts]
    out=T(P); OCC(out); C(out+[out[0]],W2,3)
    for pts,w in parts: C(T(pts),w,3)
    hatchP(min(p[0] for p in out),min(p[1] for p in out),max(p[0] for p in out),max(p[1] for p in out),
           lambda u,y:inside(out)(u,y) and shade((u-ou)/k,(y-oy)/k),gap=3.2)
    return T
d.new_layer('horse1')
# left: the rearing horse, head high, forelegs thrown out to the left; its triton holds the mane
LH=[(2,-36),(-2,-33),(-11,-27),(-16,-21),(-17,-18),(-14,-16),(-12,-14),(-6,-16),(-1,-19),(0,-14),(-4,-6),(-7,4),
    (-16,3),(-26,2),(-29,8),(-28,14),(-31,18),(-26,21),(-23,16),(-22,9),(-14,9),(-6,11),
    (-12,16),(-15,22),(-17,28),(-13,31),(-8,31),(-10,25),(-6,19),(2,18),(12,24),(24,30),(34,32),
    (36,8),(26,-2),(14,-8),(8,-20),(5,-31),(5,-35),(3,-31)]
T=horse(LH,-120,563,1.3,[([(-10,-25),(-6,-22),(-2,-26)],W4),([(-1,-19),(2,-24),(4,-30)],W4),
     ([(6,-28),(10,-18),(16,-10),(24,-4)],W4),([(4,-22),(8,-12),(14,-4)],W4),
     ([(-6,-2),(0,4),(4,14)],W4),([(-22,9),(-25,12)],W4),([(-10,25),(-14,24)],W4),([(4,18),(10,10),(20,6)],W4)],
     lambda x,y:(x>4 and y>-4) or y>16 or x<-23)
d.circle(X(-120-1.3*4),Y(563-1.3*28),1.3,W3); C([(-120-1.3*15.5,563-1.3*20),(-120-1.3*14,563-1.3*19)],W4,1)
# right: the calm horse, head lowered to the left; its triton reaches over to the mane
RH=[(4,-40),(0,-36),(-6,-28),(-10,-20),(-10,-16),(-7,-14),(-2,-16),(2,-20),(4,-14),(2,-4),(0,6),
    (-1,14),(-1,21),(-1,26),(-3,30),(3,30),(3,26),(4,20),(6,15),(9,18),(10,23),(11,27),(9,30),(15,30),(15,26),(16,20),
    (24,18),(34,16),(34,-6),(22,-14),(14,-28),(8,-35),(8,-39),(6,-35)]
T=horse(RH,91,576,1.15,[([(-4,-24),(0,-21),(2,-25)],W4),([(2,-20),(5,-26),(7,-31)],W4),
     ([(10,-31),(16,-22),(22,-12),(28,-6)],W4),([(8,-26),(12,-16),(16,-8)],W4),
     ([(4,-2),(8,6),(8,14)],W4),([(-1,21),(3,21)],W4),([(11,25),(15,25)],W4)],
     lambda x,y:(x>8 and y>-12) or y>18)
d.circle(X(91+1.15*-1),Y(576-1.15*30),1.3,W3); C([(91-1.15*9.5,576-1.15*18.5),(91-1.15*8,576-1.15*18)],W4,1)
d.new_layer('tritons')
triton((-80,549),[(-90,606),(-91,592),(-94,578),(-95,568),(-91,562),(-85,559),(-83,556),(-77,556),(-75,559),(-68,561),(-64,566),(-63,578),(-64,592),(-62,606)],
       [[(-92,562),(-100,556),(-110,548),(-117,541),(-121,543),(-114,552),(-104,561),(-95,570)],[(-68,561),(-61,568),(-58,578),(-62,584),(-66,580),(-64,572),(-68,568)]],
       -73,[[(-90,568),(-85,572),(-80,570)],[(-79,570),(-74,572),(-69,568)],[(-79,574),(-79,586)],[(-88,580),(-84,584)],[(-70,580),(-74,584)]])
triton((147,548),[(126,606),(126,592),(128,578),(129,568),(133,562),(141,559),(143,555),(149,555),(151,559),(158,561),(163,567),(165,578),(164,592),(162,606)],
       [[(133,562),(124,556),(114,549),(106,544),(103,547),(110,554),(120,561),(129,570)],[(158,561),(166,566),(168,556),(163,547),(159,549),(162,557),(158,565)]],
       152,[[(132,568),(137,572),(142,570)],[(143,570),(148,572),(153,568)],[(143,574),(143,586)],[(134,580),(138,584)],[(156,580),(152,584)]])

# ================================================================ cascade, front rocks and basin
d.new_layer('cascade')
OCC([(-102,640),(-102,618),(0,630),(102,618),(102,712),(-102,712)])
PL(arc(0,618,100,180,360,20,12),W2); PL(arc(0,622,100,180,360,20,12),W4)
r=random.Random(9); u=-96
while u<96:
    t=(u/100)**2; ya=626+12*(1-t); yb=702-6*t
    y=ya+r.uniform(0,8)
    while y<yb-6:
        ln=r.uniform(10,30); L(u,y,u+0.5,min(yb-2,y+ln),W4); y+=ln+r.uniform(6,16)
    u+=r.uniform(4.5,7.5) if u<30 else r.uniform(3.2,5)
fo=curve([(-114,694),(-60,704),(0,708),(60,704),(114,696)],6)
for i in range(0,len(fo)-1):
    (u0,y0),(u1,y1)=fo[i],fo[i+1]; C([(u0,y0),((u0+u1)/2,y0-2.5),(u1,y1)],W3 if i%3 else W4,2)
d.new_layer('rocksfront')
rock([(-541,716),(-541,694),(-510,678),(-470,664),(-430,652),(-400,646),(-380,650),(-374,662),(-400,674),(-440,686),(-480,700),(-520,716)],
     facets=[[(-536,698),(-500,686),(-460,672),(-420,662),(-384,658)]],
     shades=[([(-541,700),(-500,688),(-460,674),(-420,664),(-384,660),(-374,664),(-400,676),(-440,688),(-480,702),(-520,718),(-541,718)],3.6)])
rock([(-398,648),(-392,636),(-370,630),(-330,628),(-296,624),(-268,622),(-246,626),(-238,636),(-244,648),(-280,652),(-330,656),(-380,658)],
     facets=[[(-392,641),(-360,641),(-320,639),(-280,637),(-246,637)]],
     shades=[([(-392,642),(-360,642),(-320,640),(-280,638),(-244,638),(-242,650),(-280,654),(-330,658),(-380,660),(-400,650)],3.6)])
rock([(-392,658),(-386,690),(-350,698),(-300,700),(-262,696),(-240,702),(-232,690),(-238,650),(-260,650),(-300,654),(-340,658)],
     deep=[[(-382,662),(-340,660),(-300,656),(-262,654),(-250,662),(-270,672),(-300,678),(-330,674),(-360,678),(-380,674)]],
     facets=[[(-360,680),(-340,686),(-310,684),(-290,692)]],
     shades=[([(-386,684),(-350,692),(-300,694),(-262,690),(-240,696),(-240,704),(-386,704)],3.6)])
rock([(-246,704),(-250,660),(-246,628),(-236,612),(-214,602),(-190,600),(-170,604),(-150,600),(-126,604),(-104,612),(-100,630),(-100,704)],
     facets=[[(-236,612),(-232,624),(-210,628),(-190,622)],[(-190,622),(-186,640),(-188,662)],[(-150,600),(-146,616),(-124,622),(-106,624)],
             [(-246,662),(-220,664),(-196,668),(-170,664),(-140,668),(-104,664)]],
     shades=[([(-246,664),(-220,666),(-196,670),(-170,666),(-140,670),(-100,666),(-100,706),(-246,706)],3.6),
             ([(-124,622),(-106,624),(-100,630),(-100,664),(-122,664)],2.6),
             ([(-190,622),(-170,604),(-150,600),(-146,616),(-150,664),(-186,662),(-186,640)],3.6)],
     holes=[(-214,640,2.4),(-160,644,2)])
rock([(100,704),(100,630),(116,618),(140,610),(170,604),(196,602),(220,606),(234,616),(236,650),(220,690),(190,698),(150,704)],
     facets=[[(116,618),(122,632),(150,636),(180,632),(214,630),(232,628)],[(150,636),(146,670),(150,700)]],
     shades=[([(150,638),(180,634),(214,632),(234,630),(236,650),(220,690),(190,698),(150,702),(146,670)],3.6)])
for k in range(4): L(158+k*2.4,640+k,158+k*2.4,698,W4)      # a thin fall over the rock
rock([(220,702),(226,650),(236,624),(256,606),(280,598),(304,600),(326,610),(340,630),(344,660),(336,690),(300,702)],
     facets=[[(256,606),(262,618),(290,614),(318,620)]],
     deep=[[(250,702),(251,672),(256,650),(268,636),(284,632),(298,638),(306,654),(309,678),(308,702)]],
     shades=[([(318,620),(326,610),(340,630),(344,660),(336,690),(300,702),(296,684),(308,660),(306,632)],3.6)])
rock([(320,704),(326,670),(340,650),(370,640),(410,642),(440,648),(462,656),(470,672),(460,690),(420,698),(370,704)],
     facets=[[(334,662),(380,656),(420,660),(462,668)]],
     shades=[([(334,664),(380,658),(420,662),(462,670),(470,674),(460,690),(420,700),(370,706),(324,704),(326,672)],3.6)])
rock([(470,690),(476,664),(500,652),(541,646),(541,700),(500,700)],
     facets=[[(480,668),(510,662),(541,660)]],
     shades=[([(476,670),(510,664),(541,662),(541,702),(470,702)],3.6)])
rock([(150,716),(156,702),(190,696),(230,698),(260,704),(290,702),(320,710),(316,718),(160,718)],
     shades=[([(150,712),(320,712),(320,720),(150,720)],3.6)])
# the basin: its rim on both sides and the water with ripples, a few coins glinting on the bottom
d.new_layer('basin')
OCC([(-541,706),(541,706),(541,777),(-541,777)])
C([(-541,734),(-500,724),(-440,712),(-390,706)],W2,4); C([(-541,744),(-500,734),(-440,722),(-394,716)],W3,4)
C([(541,736),(500,726),(450,714),(410,708)],W2,4); C([(541,746),(500,736),(450,724),(414,718)],W3,4)
def ripples(y0,y1):
    r=random.Random(5); y=y0
    while y<y1:
        k=(y-y0)/(y1-y0); gapx=int(80-45*k); x=r.randint(0,40)
        while x<800:
            ln=r.randint(8,26); u=U(x)
            lim=lambda u:(706+(-390-u)*0.2) if u<-390 else (708+(u-410)*0.25) if u>410 else 0
            if PY(y)>lim(u)+4 and PY(y)>lim(U(x+ln))+4: d.line(x,y,min(x+ln,800),y,W4)
            x+=ln+r.randint(gapx//2+8,gapx+16)
        y+=6+k*5
ripples(Y(716),600)
for cx,cy,gl in ((262,576,True),(275,581,False),(498,585,True),(511,579,False),(606,570,False),(340,592,False)):
    d.path(f"M{f(cx-3.4)} {f(cy)}a3.4 1.5 0 1 0 6.8 0a3.4 1.5 0 1 0 -6.8 0",W4)
    if gl: d.path(f"M{f(cx+1)} {f(cy-3.5)}v-4M{f(cx-1)} {f(cy-5.5)}h4",W4)

save(d,"rome-trevi-fountain",QUIZ)
