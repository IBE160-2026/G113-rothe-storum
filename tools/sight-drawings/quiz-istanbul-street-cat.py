# Reference photo: File:Cat near Kabataş in Istanbul, 20260605 1734 1298.jpg by Jakub Hałun (CC BY 4.0), https://commons.wikimedia.org/wiki/File:Cat_near_Kabata%C5%9F_in_Istanbul,_20260605_1734_1298.jpg
# Quiz picture for istanbul-q06 (Story 5.2, D1/D3): an Istanbul street cat. The ginger tabby lying stretched out on
# a wall is traced from the photo (photo x,y -> 0.34x+94, 0.34y+252), drawn zoomed out so it needs little fur:
# a clean silhouette, the tabby stripes as bands that wrap the body, form hatching on the haunch, shoulder and belly.
# The wall becomes a stone seawall in the foreground. Behind it the Bosphorus, the far shore with hills, towns and
# the Maiden's Tower, and the Dolmabahçe Mosque by the water, traced from the photo's background: the baroque arched
# facade, the drum and ribbed dome, and both minarets left of the dome as the photo shows them.
# The poles, festoon lights, people and boats of the photo are left out. Light from the upper left.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(7)
def _line(x1,y1,x2,y2,w=W2): d.path(f"M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}",w)
d.line=_line      # whole pixels are enough for hatching and texture, and keep the file small

# ---------- helpers ----------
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
def h1(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def curve(pts, w=W2, closed=False):
    s=_cr(pts,closed); out=f"M{h1(s[0][0][0])} {h1(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{h1(b[0])} {h1(b[1])} {h1(c[0])} {h1(c[1])} {h1(e[0])} {h1(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=True, k=4):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p): d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p)+"Z")
def pl(pts, w=W2, close=False):
    d.path("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in pts)+("Z" if close else ""),w)
def bbox(p):
    xs=[q[0] for q in p]; ys=[q[1] for q in p]; return min(xs),min(ys),max(xs),max(ys)
def hatchp(poly, gap=4, w=W4, angle=45, extra=None):
    ins=inside(poly); clip=ins if extra is None else (lambda x,y: ins(x,y) and extra(x,y))
    d.hatch(*bbox(poly),gap=gap,w=w,angle=angle,clip=clip)

# ================= SKY =================
d.layer='back'
d.cloud(84,96,0.9); d.cloud(340,70,0.7); d.cloud(520,40,0.55)
d.bird(238,170,1.0); d.bird(264,158,0.8); d.bird(452,126,0.75)

# ================= FAR SHORE (the Asian side): a far ridge, a nearer hill, towns along the water =================
HZ=330
ridge=[(0,300),(50,292),(110,298),(180,284),(240,292),(300,288),(370,296),(430,282),(500,290),(560,298),(640,292),(720,296),(800,290)]
curve(ridge,W4)
hill=[(0,318),(40,312),(90,316),(150,304),(210,312),(260,318),(320,310),(380,316),(440,306),(500,314),(560,320),(640,314),(720,318),(800,312)]
curve(hill,W3); pl([(0,HZ),(800,HZ)],W4)
for x,y in ((60,315),(70,314),(160,306),(172,305),(186,307),(330,311),(342,310),(450,307),(462,306)):   # trees on the hill
    d.path(f"M{x-5} {y+2}a5 4 0 0 1 10 0",W4)
d.layer='front'
def house(x,w,h,roof=0,wins=True):
    t=HZ-h; pts=[(x,HZ),(x,t),(x+w,t),(x+w,HZ)]
    if roof: pts=[(x,HZ),(x,t),(x+w/2,t-roof),(x+w,t),(x+w,HZ)]
    pl(pts,W4); d.occ_poly(pts)
    d.hatch(x+w*0.6,t,x+w,HZ,gap=3.5,w=W4)
def tinymosque(x,dw,minh):
    d.path(f"M{x-dw} {HZ-6}a{dw} {dw*0.8} 0 0 1 {2*dw} 0",W4); pl([(x-dw-2,HZ),(x-dw-2,HZ-6),(x+dw+2,HZ-6),(x+dw+2,HZ)],W4)
    for mx in (x-dw-6,x+dw+6): pl([(mx,HZ),(mx,HZ-minh),(mx+1,HZ-minh-4)],W4)
    d.occ_poly([(x-dw-7,HZ),(x-dw-7,HZ-minh-5),(x+dw+7,HZ-minh-5),(x+dw+7,HZ)])
x=4
for w,h,r in ((9,8,3),(12,11,0),(8,6,3),(10,14,0),(7,7,3)): house(x,w,h,r); x+=w+2
tinymosque(78,9,26)
x=96
for w,h,r in ((8,7,3),(11,10,0),(9,6,3)): house(x,w,h,r); x+=w+3
x=214
for w,h,r in ((10,9,0),(8,6,3),(13,12,0),(9,8,3),(12,7,0)): house(x,w,h,r); x+=w+2
tinymosque(300,7,20)
x=330
for w,h,r in ((9,7,3),(14,13,0),(10,9,0),(8,6,3),(11,10,0),(9,7,3)): house(x,w,h,r); x+=w+2
x=452
for w,h,r in ((10,8,3),(12,11,0),(8,6,3)): house(x,w,h,r); x+=w+2
# the Maiden's Tower on its islet, small, in the water off the far shore
pl([(500,HZ+12),(506,HZ+8),(526,HZ+8),(532,HZ+12)],W4); pl([(511,HZ+8),(511,HZ-6),(521,HZ-6),(521,HZ+8)],W4)
pl([(513,HZ-6),(513,HZ-12),(519,HZ-12),(519,HZ-6)],W4); pl([(512,HZ-12),(516,HZ-19),(520,HZ-12)],W4)
d.occ_poly([(498,HZ+13),(510,HZ-20),(522,HZ-20),(534,HZ+13)])
# ================= THE BOSPHORUS =================
water(d,HZ+16,468,seed=4,density=0.3)
water(d,HZ+2,HZ+14,x0=0,x1=490,seed=9,density=0.5)

# ================= THE DOLMABAHÇE MOSQUE on the quay at the right, traced from the photo =================
d.new_layer('mosque')
QY=432
pl([(540,QY),(800,QY)],W2); pl([(540,QY),(540,QY+7),(800,QY+7)],W3)
for x in range(552,800,22): d.line(x,QY,x,QY+7,W4)
occ([(536,QY+9),(536,QY-2),(800,QY-2),(800,QY+9)])
CX=697                                           # axis of the facade
FL,FR_,SR,CT=642,752,786,338                     # front face left/right, the side face's far edge, cornice
# the drum and dome stand back on the roof: drawn first, the facade's crown hides their foot
# the drum: arched windows between buttress piers
DX=706; DL,DR_,DB,DT=DX-44,DX+44,CT,CT-38
pl([(DL,DB),(DL,DT),(DR_,DT),(DR_,DB)],W2); pl([(DL-3,DT),(DR_+3,DT)],W3)
for k in range(-3,4):
    x=DX+k*12; pl([(x-1,DB),(x-1,DT+2)],W4) if k else None
    d.arch(x+2,DT+17,6,12,W4); d.hatch(x+2,DT+8,x+8,DT+17,gap=1.8,w=W4)
d.hatch(DX+18,DT,DR_,DB,gap=3,w=W4)
d.occ_poly([(DL-4,DB+2),(DL-4,DT-2),(DR_+4,DT-2),(DR_+4,DB+2)])
# the dome: ribs, a lantern finial, shade on the right
RX,RY=46,40; DY_=DT-1
d.path(f"M{DX-RX} {DY_}A{RX} {RY} 0 0 1 {DX+RX} {DY_}",W2)
for a in (-62,-38,-14,10,34,58):
    s_=math.sin(math.radians(a)); pts=[(DX+RX*s_*math.cos(math.radians(t)), DY_-RY*math.sin(math.radians(t))) for t in range(0,91,15)]
    pl(pts,W4)
d.hatch(DX+4,DY_-RY,DX+RX,DY_,gap=3.4,w=W4,clip=lambda x,y: ((x-DX)/RX)**2+((y-DY_)/RY)**2<0.97 and x>DX+RX*0.15+(DY_-y)*0.2)
d.hatch(DX+20,DY_-RY,DX+RX,DY_,gap=3.4,w=W4,angle=-45,clip=lambda x,y: ((x-DX)/RX)**2+((y-DY_)/RY)**2<0.97 and x>DX+RX*0.62)
d.line(DX,DY_-RY,DX,DY_-RY-14,W3); d.circle(DX,DY_-RY-6,2,W4); d.path(f"M{DX-4} {DY_-RY-17}a4 4 0 0 0 8 0",W4)
d.occ_poly([(DX-RX-2,DY_+1),(DX-RX+4,DY_-22),(DX-24,DY_-36),(DX,DY_-RY-18),(DX+24,DY_-36),(DX+RX-4,DY_-22),(DX+RX+2,DY_+1)])
d.new_layer('hall')
# the hall: front face, and the side face in shade receding to the right
pl([(FL,QY),(FL,CT),(FR_,CT),(FR_,QY)],W2); pl([(FR_,CT),(SR,CT-4),(SR,QY)],W2)
pl([(FL-3,CT+4),(FR_,CT+4),(SR,CT)],W3)          # cornice
for x in range(FL+2,FR_,4): d.line(x,CT+4,x,CT+7,W4)    # dentils
pl([(FL+6,CT+8),(FL+6,QY)],W4); pl([(FR_-6,CT+8),(FR_-6,QY)],W4)   # corner pilasters
pl([(FL,QY-12),(FR_,QY-12),(SR,QY-14)],W3)       # plinth
d.hatch(FR_,CT-4,SR,QY,gap=3.4,w=W4,clip=lambda x,y: y>CT-4+(x-FR_)*-0.12+4)
for wx in (760,774):                             # tall windows in the side face, dark
    d.arch(wx,QY-18,8,46,W4); d.hatch(wx,QY-64,wx+8,QY-18,gap=1.8,w=W4)
# the baroque facade: a great arch under a curved crown with volutes
d.path(f"M{CX-40} {QY-12}V368A40 40 0 0 1 {CX+40} 368V{QY-12}",W2)
d.path(f"M{CX-34} {QY-12}V368A34 34 0 0 1 {CX+34} 368V{QY-12}",W3)
d.path(f"M{CX-50} {CT}C{CX-40} {CT-6} {CX-20} {CT-26} {CX} {CT-28}C{CX+20} {CT-26} {CX+40} {CT-6} {CX+50} {CT}",W2)
d.path(f"M{CX-50} {CT}a4 4 0 1 1 6 -4M{CX+50} {CT}a4 4 0 1 0 -6 -4",W3)
d.hatch(CX-34,CT-24,CX+34,CT+2,gap=4,w=W4,clip=lambda x,y: y>CT-26+((x-CX)/50)**2*26 and ((x-CX)/40)**2+((y-368)/40)**2>1)
# inside the arch: a rose window, three arched windows, three tall arched windows below
d.circle(CX,352,8,W3); d.circle(CX,352,4,W4)
for k in (-1,0,1):
    d.arch(CX+k*16-5,384,10,18,W3); d.hatch(CX+k*16-5,371,CX+k*16+5,384,gap=1.8,w=W4)
    d.arch(CX+k*16-6,QY-14,12,26,W3); d.hatch(CX+k*16-6,QY-34,CX+k*16+6,QY-14,gap=1.8,w=W4)
pl([(CX-34,388),(CX+34,388)],W4)
for sx in (FL+14,FR_-20):                        # side bays of the front, each with two windows
    d.arch(sx,372,8,18,W4); d.hatch(sx,358,sx+8,372,gap=1.8,w=W4)
    d.arch(sx,QY-16,8,22,W4); d.hatch(sx,QY-34,sx+8,QY-16,gap=1.8,w=W4)
d.occ_poly([(FL-4,QY),(FL-4,CT),(CX-50,CT),(CX,CT-30),(CX+50,CT),(SR+2,CT-6),(SR+2,QY)])
# corner turrets with small domes
for tx in (FL+4,FR_+6):
    pl([(tx-5,CT),(tx-5,CT-14),(tx+5,CT-14),(tx+5,CT)],W3); d.path(f"M{tx-6} {CT-14}a6 6 0 0 1 12 0",W3); d.line(tx,CT-20,tx,CT-24,W4)
    d.hatch(tx,CT-20,tx+6,CT,gap=2.5,w=W4)
    d.occ_poly([(tx-7,CT),(tx-7,CT-22),(tx+7,CT-22),(tx+7,CT)])
# the two minarets, both left of the dome as the photo shows them: slender shafts, a şerefe balcony, a pencil cap
d.new_layer('minarets')
def minaret(x, tip, ser, base=QY):
    wb,wt=5,4                                         # half-width at the base and under the balcony
    pl([(x-7,base),(x-7,base-30),(x+7,base-30),(x+7,base)],W3); pl([(x-8,base-30),(x+8,base-30)],W3)   # square pedestal
    d.hatch(x,base-30,x+7,base,gap=3,w=W4)
    pl([(x-wb,base-30),(x-wt,ser+10)],W3); pl([(x+wb,base-30),(x+wt,ser+10)],W3)
    for y in (base-70,ser+40): pl([(x-wb+1,y),(x+wb-1,y)],W4)
    pl([(x-wt,ser+10),(x-9,ser+2),(x+9,ser+2),(x+wt,ser+10)],W3)                            # corbelled base of the balcony
    for k in range(-3,4): d.line(x+k*2.4,ser+3,x+k*1.4,ser+8,W4)
    pl([(x-10,ser+2),(x+10,ser+2)],W3); pl([(x-10,ser+2),(x-10,ser-3),(x+10,ser-3),(x+10,ser+2)],W4)   # railing
    for k in range(-3,4): d.line(x+k*3,ser-3,x+k*3,ser+2,W4)
    pl([(x-3,ser-3),(x-3,tip+30)],W3); pl([(x+3,ser-3),(x+3,tip+30)],W3); pl([(x-4,tip+30),(x+4,tip+30)],W4)
    pl([(x-4,tip+30),(x,tip),(x+4,tip+30)],W3); d.line(x,tip,x,tip-7,W4); d.path(f"M{x-2} {tip-9}a2 2 0 0 0 4 0",W4)
    d.hatch(x+0.5,tip+4,x+wb+1,base-30,gap=2.8,w=W4,clip=lambda X,Y: X>x+0.5)
    d.occ_poly([(x-9,base),(x-9,base-31),(x-wb-1,base-32),(x-wt-1,ser+10),(x-11,ser+3),(x-11,ser-4),(x-4,ser-4),(x-5,tip+30),(x,tip-10),
                (x+5,tip+30),(x+4,ser-4),(x+11,ser-4),(x+11,ser+3),(x+wt+1,ser+10),(x+wb+1,base-32),(x+9,base-31),(x+9,base)])
minaret(598,150,232); minaret(654,168,246)
# a low wing in front, left: it hides the foot of the first minaret
d.new_layer('wing')
pl([(560,QY),(560,404),(636,404),(636,QY)],W3); pl([(557,404),(639,404)],W3); pl([(560,407),(636,407)],W4)
for k in range(5): d.arch(566+k*14,QY-6,7,14,W4); d.hatch(566+k*14,QY-18,573+k*14,QY-6,gap=1.8,w=W4)
d.occ_poly([(556,QY),(556,402),(640,402),(640,QY)])

# ================= THE SEAWALL in the foreground =================
d.new_layer('wall')
BK,FR=468,498                                       # back and front edge of the coping
occ([(0,BK-2),(800,BK-2),(800,600),(0,600)])
pl([(0,BK),(800,BK)],W2); pl([(0,FR),(800,FR)],W1); pl([(0,FR+6),(800,FR+6)],W3)
for x in (60,560,760): pl([(x-8,BK),(x,FR)],W4); pl([(x,FR),(x,FR+6)],W4)    # joints of the coping slabs
d.hatch(0,FR+6,800,FR+15,gap=2.6,w=W4)               # the shadow under the coping lip
rows=[(FR+6,FR+50),(FR+50,FR+94),(FR+94,604)]
for i,(y0,y1) in enumerate(rows):
    if y1<600: pl([(0,y1),(800,y1)],W3)
    x=-60+i*70; xs=[]
    while x<820: xs.append(x); x+=rnd.uniform(140,180)
    for x in xs:
        if 0<x<800: d.line(x,y0,x,y1,W3)
    for xa,xb in zip(xs,xs[1:]):
        d.hatch(xb-7,y0+2,xb-1,y1-1,gap=3,w=W4)                   # shade strip on the right edge
        if y1<600: d.hatch(xa+2,y1-6,xb-1,y1-1,gap=3,w=W4)       # and on the bottom edge
        if y1<600 and rnd.random()<0.6:                            # a chipped corner, its broken face in shade
            cx_=xb-1 if rnd.random()<0.5 else xa+1; sg=-1 if cx_==xb-1 else 1; cy_=y0+2 if rnd.random()<0.5 else y1-1
            sy=1 if cy_==y0+2 else -1
            chip=[(cx_,cy_+sy*9),(cx_+sg*4,cy_+sy*4),(cx_+sg*10,cy_)]
            pl(chip,W3); hatchp([(cx_,cy_)]+chip,gap=1.8)
        for _ in range(3):                                         # stone texture: small pits and scratches, clustered
            px=rnd.uniform(max(xa,0)+12,min(xb,800)-14); py=rnd.uniform(y0+8,min(y1,598)-8)
            for _ in range(rnd.randint(1,3)):
                qx=px+rnd.uniform(-8,8); qy=py+rnd.uniform(-4,4)
                if rnd.random()<0.5: d.path(f"M{qx:.0f} {qy:.0f}a1.5 1.2 0 0 1 3 0",W4)
                else: d.line(qx,qy,qx+rnd.uniform(3,7),qy+rnd.uniform(-1,1),W4)
d.hatch(0,FR+94,800,600,gap=7,w=W4)
for _ in range(22):                                  # a rough top surface
    x=rnd.uniform(5,795); y=rnd.uniform(BK+5,FR-5)
    d.line(x,y,x+rnd.uniform(3,7),y,W4)

# ================= THE CAT =================
d.new_layer('cat')
S=0.34; OX,OY=94,252
T=lambda pts:[(OX+S*p[0],OY+S*p[1])+tuple(p[2:]) for p in pts]
def P(x,y): return OX+S*x, OY+S*y
CAT=T([(78,370,1),(120,392),(155,405),(190,401),(232,396),(272,391),(296,377),(322,348),(348,325,1),(347,352),(341,386),
       (339,416),(348,442),(372,464),(404,476),(452,472),(500,471),(560,476),(640,481),(720,485),(800,486),(862,488),(918,500),
       (966,524),(1008,556),(1058,580),(1108,592),(1148,603),(1176,616),(1200,626),(1216,650),(1211,676),(1192,689),(1165,690),
       (1132,690),(1100,686),(1072,689),(1040,685),(1000,681),(900,680),(760,682),(600,688),(470,693),(424,692),
       (408,701),(372,703),(340,699),(312,697),(290,697),(262,704),(222,707),(198,697),(188,672),(192,646),(210,626),(230,613),
       (196,606),(168,596),(150,578),(138,566),(131,552),(124,546),(121,530),(113,516),(111,498),(106,478),(97,442),(87,405)])
curve(CAT,W2,True); cp=dense(CAT); occ(dense(CAT,k=2)); ci=inside(cp)
curve(T([(470,693),(600,688),(760,682),(900,680),(1000,681),(1040,685)]),W1)     # weight on the shaded underside
d.layer='wall'                                        # the cat's shadow on the coping
for k in range(3):
    y=OY+S*704+k*1.8; d.line(OX+S*430,y,OX+S*1200+k*8,y,W4)
d.hatch(OX+S*1150,OY+S*680,OX+S*1300,OY+S*712,gap=2.4,w=W4,clip=lambda x,y: not ci(x,y) and (y-OY)/S>690-((x-OX)/S-1150)*0.1 and (x-OX)/S<1290-((y-OY)/S-680)*1.5)
d.layer='cat'
def band(pts, wid, gap=1.5, start=0.12):
    """A tabby stripe: a tapering band toned with close crosshatching (no outline)."""
    Pp=dense(pts,closed=False,k=5); n=len(Pp); L=[]; R=[]
    for i,(x,y) in enumerate(Pp):
        a=Pp[max(i-1,0)]; b=Pp[min(i+1,n-1)]; tx,ty=b[0]-a[0],b[1]-a[1]; l=math.hypot(tx,ty) or 1
        nx,ny=-ty/l,tx/l; t=i/(n-1); ww=wid*S*math.sin(math.pi*(start+(1-start)*t))*(1.0-0.4*t)/2+0.3
        L.append((x+nx*ww,y+ny*ww)); R.append((x-nx*ww,y-ny*ww))
    poly=L+R[::-1]
    hatchp(poly,gap=gap,w=W4,extra=ci)
    core=[(a[0]+(b[0]-a[0])*0.15,a[1]+(b[1]-a[1])*0.15) for a,b in zip(L,R)]+[(b[0]+(a[0]-b[0])*0.15,b[1]+(a[1]-b[1])*0.15) for a,b in zip(L,R)][::-1]
    hatchp(poly,gap=gap*1.6,w=W4,angle=-45,extra=lambda x,y: ci(x,y) and inside(core)(x,y))
def arcs(cx,cy,r0,r1,a0,a1,step=11,extra=None):
    """Form hatching that follows a round mass: concentric arcs (photo coords), kept inside the cat."""
    r=r0
    while r<=r1:
        seg=[]
        for k in range(0,41):
            a=math.radians(a0+(a1-a0)*k/40); x,y=P(cx+r*math.cos(a),cy+r*math.sin(a))
            if ci(x,y) and (extra is None or extra(x,y)): seg.append((x,y))
            else:
                if len(seg)>2: d.path("M"+"L".join(f"{h1(p[0])} {h1(p[1])}" for p in seg[::2]+[seg[-1]]),W4)
                seg=[]
        if len(seg)>2: d.path("M"+"L".join(f"{h1(p[0])} {h1(p[1])}" for p in seg[::2]+[seg[-1]]),W4)
        r+=step
# --- head: ears with inner hatching and tufts ---
curve(T([(90,388),(100,418),(118,446)]),W3); curve(T([(146,410),(132,428),(118,446)]),W4)
hatchp(dense(T([(92,392),(104,420),(118,444),(132,428),(146,412)]),closed=True),gap=2.4)
curve(T([(340,340),(330,372),(312,398)]),W3); curve(T([(298,384),(306,394),(312,398)]),W4)
hatchp(dense(T([(338,342),(330,372),(312,396),(302,386),(318,360)]),closed=True),gap=2.4)
for a,b in (((120,444),(110,420)),((126,440),(122,416)),((314,396),(326,372)),((320,398),(334,380))): curve(T([a,b]),W4)
curve(T([(338,436),(336,482),(326,530),(306,566),(286,580)]),W3)                  # right cheek
curve(T([(214,590),(240,596),(272,588)]),W4)                                       # under the jaw
# --- the face, traced: half-closed almond eyes (dark upper lid, no pupils), a shaded nose, no smile ---
def eye(o,m,i,lo):
    curve(T([o,m,i]),W2); curve(T([o,lo,i]),W4)
    poly=dense(T([o,m,i,lo]),closed=True); hatchp(poly,gap=1.9,extra=lambda x,y: True)
eye((166,499),(190,489),(212,505),(191,511)); eye((263,493),(283,478),(303,479),(285,498))
curve(T([(212,505),(217,512)]),W4); curve(T([(263,493),(258,500)]),W4)            # inner corners
curve(T([(166,499),(158,494)]),W4); curve(T([(303,479),(312,474)]),W4)            # outer corners, the lid line runs on
curve(T([(226,512),(230,530),(234,545)]),W4); curve(T([(256,506),(258,526),(262,543)]),W4)   # bridge of the nose
NOSE=T([(232,546),(262,544),(249,561)]); pl(NOSE,W3,True); hatchp(NOSE,gap=1.6)
curve(T([(249,561),(249,571)]),W4)                                                   # philtrum
curve(T([(249,570),(236,567),(222,574)]),W4); curve(T([(249,570),(262,566),(278,572)]),W4)   # whisker pads
hatchp(dense(T([(232,580),(266,577),(262,590),(244,593)]),closed=True),gap=2.2)     # chin shadow
hatchp(dense(T([(214,560),(232,566),(236,578),(222,582),(210,572)]),closed=True),gap=3.2)   # under the left pad
for a,b,c in (((206,562),(160,568),(112,582)),((206,570),(160,588),(116,608)),((210,577),(176,602),(146,626)),
              ((286,558),(320,550),(352,548)),((288,566),(318,568),(348,576))):
    curve(T([a,b,c]),W4)                                                              # whiskers
# --- body contours ---
curve(T([(424,692),(418,662),(396,643),(362,640),(338,655),(330,680),(336,699)]),W3) # right forepaw
curve(T([(396,643),(440,626),(492,614)]),W3)                                        # right foreleg
curve(T([(290,697),(296,668),(284,640),(262,620),(232,613)]),W3)                    # left forepaw
curve(T([(872,512),(912,544),(940,598),(966,646),(1010,672),(1040,685)]),W3)        # the round haunch
curve(T([(968,566),(1030,588),(1092,604),(1148,610)]),W3)                           # hind shin
curve(T([(1100,686),(1098,650),(1110,620),(1140,608)]),W3)                          # the two hind feet
curve(T([(1176,616),(1178,650),(1170,676),(1165,690)]),W3)                          # tail tip
for a,b in (((216,652),(218,692)),((252,642),(258,700)),((366,662),(368,698)),((392,658),(396,700)),
            ((1068,642),(1070,686)),((1136,642),(1138,688))):
    curve(T([a,b]),W4)
# --- tabby stripes that wrap the form: wide where they come over the back, curving down the flank ---
SB=[([(578,474),(570,516),(584,562),(608,604)],18),([(656,479),(644,526),(656,578),(684,622)],20),
    ([(734,484),(724,532),(736,584),(762,624)],19),([(808,487),(800,532),(812,580),(834,612)],16),
    ([(472,616),(462,652),(470,686)],12),([(520,610),(510,646),(518,684)],12),       # bands round the foreleg
    ([(1002,566),(994,604),(1002,640)],12),([(1048,586),(1040,622)],10),            # and round the hind shin
    ([(1198,640),(1206,666)],10),
    ([(130,512),(160,528)],8),([(292,510),(324,516)],8),([(294,530),(322,538)],8)]   # cheeks
for pts,wid in SB: band(T(pts),wid,start=0.4 if len(pts)>3 else 0.12)
for pts in ([(204,412),(212,442),(220,472)],[(232,404),(234,440),(236,478)],[(260,404),(254,440),(250,474)]):
    curve(T(pts),W4)                                                                 # the forehead "M": long soft lines, not marks
# haunch stripes: arcs round the hip, wrapping the round mass
for r,a0,a1 in ((70,-175,-95),(98,-170,-110),(124,-160,-120)):
    pts=[(950+r*math.cos(math.radians(a)),622+r*math.sin(math.radians(a))) for a in (a0,(a0+a1)/2,a1)]
    band(T(pts),13)
# --- form shading: the haunch and shoulder as round masses, the belly, the neck under the chin ---
arcs(950,622,40,120,10,110,step=12)                                                  # lower right of the haunch
arcs(480,600,40,80,30,100,step=13)                                                  # the shoulder, behind the foreleg
hatchp(dense(T([(540,606),(620,612),(720,616),(820,618),(900,616),(950,640),(990,668),(900,680),(760,682),(600,688),(560,688)])),gap=5.5,extra=ci)
hatchp(dense(T([(562,690),(566,652),(700,650),(840,652),(950,660),(1010,676),(1000,681),(900,680),(760,682),(600,688)])),gap=3,extra=ci)
hatchp(dense(T([(290,580),(322,570),(366,590),(400,624),(392,642),(362,640),(340,652),(312,630),(280,606),(262,596)])),gap=3.2,extra=ci)
hatchp(dense(T([(337,462),(350,450),(372,466),(404,480),(418,530),(400,580),(366,590),(322,570),(306,566),(326,530),(334,490)])),gap=5.5,extra=ci)
hatchp(dense(T([(104,470),(118,470),(126,520),(146,560),(168,590),(150,578),(124,546),(111,498)])),gap=5,extra=ci)
save(d,"istanbul-street-cat",QUIZ)
