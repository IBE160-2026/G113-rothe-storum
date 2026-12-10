from lib import *
# Reference photo: File:Borough Market - geograph.org.uk - 3200051.jpg by Stephen Armstrong (CC BY-SA 2.0), https://commons.wikimedia.org/wiki/File:Borough_Market_-_geograph.org.uk_-_3200051.jpg
# Quiz picture for london-q01 (Story 5.2, D1/D3). The entrance hall of Borough Market seen from the street
# corner: the white boarded valance over the entrance with its serrated lower edge, the stepped glazed hall
# rising behind it, and under the canopy the dark arcade of cast-iron columns, brackets and an ornamental girder,
# with lit lattice arches deeper in the hall and the lit glazed vault under the canopy's left end. Traced from
# the photo (photo x,y mapped by T()); The Shard stands behind the hall as the finished tower (crane, scaffolding
# and netting left out); the lettering and crests on the canopy, signs, people, the bin and the pub are left out. Facade lines run to one vanishing point on the right;
# the kerb in front is level. The street lamp carries an upright lantern on its bracket. The iron shed at the left (gutter, lattice girder, arched truss) and the brick
# building at the right (cornice, windows with reveals, fading courses) are kept as quiet edges. Light from the
# upper left: 45-degree hatching, densest (cross-hatched) in the hall's interior so the white canopy stands out.
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
COARSE=False                          # half pixels for the dense interior hatching (smaller file)
def pts_path(ps,w=W2):
    """Relative path data (smaller file); texture lines (W4) are rounded to half pixels."""
    q=(lambda v:round(v*2)/2) if COARSE else (lambda v:round(v*2)/2) if w==W4 else (lambda v:round(v,1))
    px,py=q(ps[0][0]),q(ps[0][1]); out=f"M{f(px)} {f(py)}l"
    for x,y in ps[1:]:
        x,y=q(x),q(y); out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
    return out.rstrip().replace(" -","-")
class DR(D):
    def line(s,x1,y1,x2,y2,w=W2): s.path(pts_path([(x1,y1),(x2,y2)],w),w)
d=DR()
SC=1.04
def T(x,y): return (SC*(x-431)+400, SC*(y-97)+84)
def tp(pts): return [T(*p) for p in pts]
def PL(pts,w=W2,close=False): d.path(pts_path(tp(pts),w)+("Z" if close else ""),w)
def L(x0,y0,x1,y1,w=W3): PL([(x0,y0),(x1,y1)],w)
def OCC(pts): d.occ_poly(tp(pts))
def HP(pts,gap=4,w=W4,angle=45):
    # hatch_poly limited to the canvas, so no lines are written outside the picture
    q=tp(pts); xs=[p[0] for p in q]; ys=[p[1] for p in q]
    d.hatch(max(0,min(xs)),max(0,min(ys)),min(800,max(xs)),min(600,max(ys)),gap=gap,w=w,angle=angle,clip=inside(q))
VX,VY=1350,455                       # vanishing point of the facade (photo coordinates)
def yv(x0,y0,x):
    """y at x on the facade line through (x0,y0) toward the vanishing point."""
    return y0+(VY-y0)*(x-x0)/(VX-x0)
def depth_xs(xa,xb,n):
    """n+1 points from xa to xb, evenly spaced along the receding facade (1/distance is linear)."""
    a,b=1/(VX-xa),1/(VX-xb); return [VX-1/(a+(b-a)*i/n) for i in range(n+1)]
def yf(x): return 527-0.022*(x-160)   # floor of the hall and foot of the facade (follows the perspective)
KY=556                                # kerb of the pavement: level
def bez(a,c,b,n=16):
    return [((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in (i/n for i in range(n+1))]
def lattice(o,i_,w=W3):
    """Lattice rib between two matching point lists: both chords and a zigzag of braces."""
    PL(o,w); PL(i_,w); PL([(o if k%2 else i_)[k] for k in range(len(o))],W4)
def sk(x): return (VX-x)/(VX-300)    # size factor along the facade (1 at x=300)

# ---------------------------------------------------------------- back: sky
d.layer='back'
d.cloud(40,92,1.0); d.cloud(680,58,0.85); d.cloud(700,200,0.6)
d.bird(470,70); d.bird(492,60,0.8); d.bird(120,150,0.7); d.bird(146,160,0.55)

# ---------------------------------------------------------------- The Shard, behind the hall
# Traced from the photo: the edges pass x 540 and x 622 at mid-height (photo y 150); its foot is hidden by the hall.
# The tower was unfinished when the photo was taken and its top is outside the frame, so the outline is
# carried up to a crisp apex inside the picture. Facets: the lit one turned to the left, the shaded one to the right.
d.new_layer('shard')
A=(589,40)                                                  # apex
BL,BC,BR=(476,310),(612,310),(660,310)                      # foot (hidden by the hall and the canopy)
OCC([BL,(579,46),(585,32),(594,28),(599,46),BR])
PL([BL,(581,48)],W2); PL([BR,(597,46)],W2)                  # outer edges
PL([BC,(592,54),A],W3)                                       # the corner between the two facets
PL([(581,48),(585,32),(587,50)],W3); PL([(597,46),(594,28),(590,52)],W3)   # the open fins at the top
PL([(520,310),(575,90)],W4)                                  # a secondary crease on the lit facet
def edge_x(p,q,y): return p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])
for k,y in enumerate(range(64,300,8)):                       # floors: lines across both facets
    xl=edge_x(BL,(581,48),y); xc=edge_x(BC,(592,54),y); xr=edge_x(BR,(597,46),y)
    if k%2==0 or y>150: L(xl+(4 if k%3 else 0),y+1.5,xc,y,W4)    # lit facet: lighter, broken near its edge
    L(xc,y,xr,y+2,W4)
HP([BC,(592,54),(597,46),BR],gap=3.6)                        # the shaded facet

# ---------------------------------------------------------------- left: the iron shed next door, as structure
d.new_layer('shed')
def sl(x,y0): return y0-0.58*(x-60)                       # lines parallel to the shed's roof edge
OCC([(30,sl(30,222)),(176,sl(176,222)),(176,yf(176)),(30,yf(30))])
PL([(30,sl(30,226)),(176,sl(176,226))],W2); PL([(30,sl(30,236)),(176,sl(176,236))],W2)   # box gutter
HP([(30,sl(30,229)),(176,sl(176,229)),(176,sl(176,236)),(30,sl(30,236))],gap=2.4)
for x in range(48,176,22): L(x,sl(x,236),x,sl(x,226),W4)
HP([(30,sl(30,237)),(176,sl(176,237)),(176,sl(176,256)),(30,sl(30,256))],gap=4)          # shade under the roof
gxs=list(range(30,177,12))                                   # lattice girder: chords, posts, alternating diagonals
PL([(30,sl(30,258)),(176,sl(176,258))],W3); PL([(30,sl(30,272)),(176,sl(176,272))],W3)
for k,x in enumerate(gxs):
    L(x,sl(x,258),x,sl(x,272),W4)
    if k<len(gxs)-1: xn=gxs[k+1]; L(x,sl(x,258 if k%2 else 272),xn,sl(xn,272 if k%2 else 258),W4)
o=bez((14,470),(66,292),(176,262)); i_=bez((24,470),(76,304),(176,274))
lattice(o,i_)                                                # the big arched truss under it
for t in (3,6,9,12):                                          # glazing bars of the roof, seen from below
    x,y=o[t]; L(x,y-1,x,sl(x,273),W4)
o2=bez((98,470),(118,330),(176,304)); PL(o2,W3)               # the next truss, deeper in
HP([(30,446),(176,424),(176,yf(176)),(30,yf(30))],gap=4)   # the shed's depth, in shade, under a stall roof
PL([(30,446),(176,424)],W3)
HP([(30,470),(176,450),(176,yf(176)),(30,yf(30))],gap=5,angle=135)
xc=112; c0=sl(xc,272)                                         # one iron column of the shed
OCC([(xc-4,c0),(xc+4,c0),(xc+5,yf(xc)),(xc-5,yf(xc))])
L(xc-4,c0,xc-4,yf(xc)-8,W2); L(xc+4,c0,xc+4,yf(xc)-8,W2); L(xc+1.5,c0+6,xc+1.5,yf(xc)-10,W4)
PL([(xc-6,yf(xc)),(xc-6,yf(xc)-8),(xc+6,yf(xc)-8),(xc+6,yf(xc))],W2)

# ---------------------------------------------------------------- far right: a brick building behind the canopy end
d.new_layer('far')
import random
rb=random.Random(4)
OCC([(640,258),(830,258),(830,yf(830)),(640,yf(640))])
PL([(640,yf(640)),(640,266),(636,266),(636,258),(830,258)],W2)        # cornice
PL([(636,266),(830,266)],W2); L(640,270,830,270,W4)
for x in range(642,830,5): L(x,266,x,270,W4)                         # dentils
HP([(640,270),(830,270),(830,275),(640,275)],gap=2.4)                # its shadow
def window(x,y,w=16,h=26):
    PL([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],W3,True)
    PL([(x+3,y+h),(x+3,y+3),(x+w,y+3)],W4)                          # reveal: the light falls from the upper left
    HP([(x,y),(x+w,y),(x+w,y+3),(x+3,y+3),(x+3,y+h),(x,y+h)],gap=2)
    HP([(x+3,y+3),(x+w,y+3),(x+w,y+h),(x+3,y+h)],gap=5)             # dark glass
    L(x+3+(w-3)/2,y+3,x+3+(w-3)/2,y+h,W4)
    PL([(x-3,y+h+4),(x-3,y+h+1),(x+w+3,y+h+1),(x+w+3,y+h+4)],W2)       # sill
    L(x-2,y+h+6.5,x+w+4,y+h+6.5,W4)
for x in (730,780):
    for y in (292,350): window(x,y)
def bricks(x,y,n,ln):                                                 # brick courses in a patch that fades out
    for j in range(n):
        hw=ln*(1-abs(j-(n-1)/2)/n); L(x-hw,y+j*4.6,x+hw,y+j*4.6,W4)
        for k in range(-2,3):
            xj=x+k*10+(j%2)*5
            if abs(xj-x)<hw-2: L(xj,y+j*4.6,xj,y+j*4.6+4.6,W4) if j<n-1 else None
bricks(722,280,4,26); bricks(812,382,6,24)
PL([(712,428),(830,428)],W2); PL([(712,436),(830,436)],W3)           # shopfront fascia
HP([(712,442),(830,442),(830,yf(830)),(712,yf(712))],gap=4.8)       # the recessed shop window, dark
L(712,442,830,442,W3); L(770,436,770,yf(770),W3); L(776,436,776,yf(776),W3)

# ---------------------------------------------------------------- the glazed hall
d.new_layer('hall')
G=[(178,330),(178,173),(232,147),(300,129),(347,117),(352,101),(394,93),(552,258),(583,244),(614,270),(614,330)]
OCC(G)
PL(G[1:-1],W1); L(178,173,178,215,W1)
V=[(300,129),(340,104),(352,101),(347,117)]                # the ridge vent, dark
PL(V,W2,True); HP(V,gap=2.2)
def hline(x0,y0,w=W2):
    """Transom from (x0,y0) toward the vanishing point, ended at the right rake."""
    x=x0
    while x<600 and yv(x0,y0,x)>93+(x-394)*(258-93)/(552-394): x+=1
    PL([(x0,y0),(x,yv(x0,y0,x))],w); return x
xr1=hline(232,155); xr2=hline(347,123); hline(178,182,W3)
def top_at(x):
    for (x1,y1),(x2,y2) in zip(G[1:8],G[2:8]):
        if x1<=x<=x2 and x2>x1: return y1+(y2-y1)*(x-x1)/(x2-x1)
mx=depth_xs(178,552,24)
for x in mx[1:-1]: PL([(x,top_at(x)+1.5),(x,330)],W3)
HP([(394,93),(552,258),(552,330),(430,330),(430,140)],gap=4.6)            # shade: the right slope turns from the light
HP([(450,150),(552,258),(552,330),(480,330)],gap=5.5,angle=135)
HP([(178,182),(232,155),(xr1,yv(232,155,xr1)),(xr1,330),(178,330)],gap=9)  # the lower tier, under the eave
L(552,258,552,330,W3); PL([(552,258),(583,244),(614,270)],W2)          # the small glazed gable to the right
for x in (562,572,583,594,604): PL([(x,(244+(583-x)*0.45 if x<583 else 244+(x-583)*0.84)+3),(x,320)],W4)
L(552,276,614,284,W4)
HP([(583,246),(614,270),(614,330),(583,330)],gap=3.5)

# ---------------------------------------------------------------- interior under the canopy
d.new_layer('interior')
IN=[(152,334),(222,289),(712,358),(712,yf(712)),(160,yf(160))]
OCC(IN)
ARCH=[]                                                   # two lit iron arches deeper in the hall, the roof lit beyond
for c,r,top in ((444,28,392),(556,44,374)):
    ys=top+r
    ARCH.append((c,r,ys,[(c-r,ys+14)]+[(c-r*math.cos(math.pi*i/14),ys-r*math.sin(math.pi*i/14)) for i in range(15)]+[(c+r,ys+14)]))
inA=[inside(tp(a[3])) for a in ARCH]
inI=inside(tp(IN))
VO=bez((164,424),(212,252),(296,334)); VI=bez((174,424),(216,268),(296,346))   # the arch over the lit vault at the left
VA=VO+[(296,400),(164,428)]
inV=inside(tp(VA))
x0,y0=T(150,280); x1,y1=T(712,540)
dark=lambda x,y:inI(x,y) and not any(f_(x,y) for f_ in inA) and not inV(x,y)
def IT(X,Y): return ((X-400)/SC+431,(Y-84)/SC+97)
COARSE=True
d.hatch(x0,y0,x1,y1,gap=3.4,w=W3,clip=dark)
d.hatch(x0,y0,x1,y1,gap=3.9,w=W4,angle=135,clip=lambda x,y:dark(x,y) and IT(x,y)[1]<yf(IT(x,y)[0])-22)
COARSE=False
for c,r,ys,a in ARCH:
    HP(a,gap=7.5)
    n=14; r2=r-5*sk(c)
    o=[(c-r*math.cos(math.pi*i/n),ys-r*math.sin(math.pi*i/n)) for i in range(n+1)]
    i_=[(c-r2*math.cos(math.pi*i/n),ys-r2*math.sin(math.pi*i/n)) for i in range(n+1)]
    lattice(o,i_)
    for k in (-0.5,0,0.5): L(c+k*r2*0.9,ys-r2*math.sqrt(1-(k*0.9)**2)+1,c+k*r2*0.7,ys+12,W4)   # purlins of the roof beyond
    L(c-r,ys+13,c+r,ys+13,W3)                              # the tops of the stalls beyond
# the lit vault: the front arch as a lattice rib, smaller ribs behind it running into the depth
HP(VA,gap=8)
F=(240,382)
for sc_,w in ((0.78,W3),(0.6,W3),(0.44,W4)):
    PL([(F[0]+(x-F[0])*sc_,F[1]+(y-F[1])*sc_) for x,y in VI],w)
for t in (2,5,8,11,14): x,y=VI[t]; L(x,y,F[0]+(x-F[0])*0.44,F[1]+(y-F[1])*0.44,W4)
HP([(F[0]+(x-F[0])*0.44,F[1]+(y-F[1])*0.44) for x,y in VI],gap=4)
lattice(VO,VI)
PL([(164,428),(296,400)],W3)                               # the vault's springing beam
d.new_layer('stall')
for c,r,ys,a in ARCH:                                      # thin back columns carrying the lit arches
    for x in (c-r,c+r):
        w=1.8*sk(x); OCC([(x-w,ys),(x+w,ys),(x+w,yf(x)-2),(x-w,yf(x)-2)]); L(x-w,ys,x-w,yf(x)-2,W3); L(x+w,ys,x+w,yf(x)-2,W3)
STL=[(270,430),(338,424),(338,512),(270,515)]             # a shuttered stall standing inside
OCC(STL); PL(STL,W2,True)
for k in range(1,15): L(272,430+k*5.8,336,424+k*5.8,W4)  # roller shutter slats
HP([(270,430),(338,424),(338,512),(270,515)],gap=7)
L(264,430,344,423,W2); L(304,427,304,513,W3)

# ---------------------------------------------------------------- the arcade: girder with lacework, brackets, columns
d.new_layer('arcade')
gtop=lambda x:yv(222,303,x); gbot=lambda x:yv(222,318,x)
X0,X1=290,712
OCC([(X0,gtop(X0)),(X1,gtop(X1)),(X1,gbot(X1)),(X0,gbot(X0))])
PL([(X0,gtop(X0)),(X1,gtop(X1))],W3); PL([(X0,gbot(X0)),(X1,gbot(X1))],W2)
gx=depth_xs(X0,X1,34)
wave=[]
for i in range(len(gx)-1):                                # running scroll with roundels in its loops
    xa,xb=gx[i],gx[i+1]
    for j in range(4):
        x=xa+(xb-xa)*j/4; m=(gtop(x)+gbot(x))/2; h=(gbot(x)-gtop(x))*0.3
        wave.append((x,m+h*math.sin(math.pi*(i+j/4))))
    cx,cy=T((xa+xb)/2,(gtop(xa)+gbot(xa))/2+(-1 if i%2 else 1)*(gbot(xa)-gtop(xa))*0.12)
    d.circle(cx,cy,1.6*sk(xa)*SC,W4)
PL(wave,W4)
def column(x,ytop,ybot,w,front=False):
    wc=w*1.9; hc=1.8*w
    OCC([(x-wc,ytop),(x+wc,ytop),(x+wc,ytop+3),(x+w,ytop+hc),(x+w*1.6,ybot),(x-w*1.6,ybot),(x-w,ytop+hc),(x-wc,ytop+3)])
    WL=W1 if front else W2
    PL([(x-wc,ytop),(x+wc,ytop),(x+wc,ytop+3),(x+w,ytop+hc),(x-w,ytop+hc),(x-wc,ytop+3)],W2,True)  # capital
    L(x-w*1.3,ytop+hc*0.6,x+w*1.3,ytop+hc*0.6,W4)
    PL([(x-w,ytop+hc),(x-w,ybot-w*3)],WL); PL([(x+w,ytop+hc),(x+w,ybot-w*3)],WL)
    L(x-w,ytop+hc+w,x+w,ytop+hc+w,W4)                    # necking ring
    PL([(x-w*1.6,ybot),(x-w*1.6,ybot-w*2.2),(x-w,ybot-w*3),(x+w,ybot-w*3),(x+w*1.6,ybot-w*2.2),(x+w*1.6,ybot)],W2)
    L(x+w*0.45,ytop+hc+w*1.5,x+w*0.45,ybot-w*3.3,W4)     # shade on the round shaft
COLS=[301,400,478,545,603,652,698]                        # front row of the arcade
for x in COLS:
    w=4*sk(x); yt=gbot(x)+1
    # curved iron brackets from the shaft up to the girder, with a ring in each
    for sg in (-1,1):
        if x==698 and sg>0: continue
        bw=20*sk(x); bh=18*sk(x)
        br=[(x+sg*w,yt+bh)]+[(x+sg*(w+bw*(1-math.cos(math.pi/2*j/6))),yt+bh*(1-math.sin(math.pi/2*j/6))) for j in range(7)]
        OCC(br+[(x+sg*w,yt)])
        PL(br,W3)
        cx,cy=T(x+sg*(w+bw*0.33),yt+bh*0.33); d.circle(cx,cy,bh*0.2*SC,W4)
    column(x,yt,yf(x),w)

# ---------------------------------------------------------------- the canopy (valance)
d.new_layer('canopy')
ft=lambda x:yv(222,207,x); fb=lambda x:yv(222,215,x); cb=lambda x:yv(222,287,x)
teeth=depth_xs(222,712,72)
def tooth_path(base,depth):
    out=[]
    for i,(x,y) in enumerate(base):
        out.append((x,y))
        if i<len(base)-1:
            xn,yn=base[i+1]; out.append(((x+xn)/2,(y+yn)/2+depth((x+xn)/2)))
    return out
FT=tooth_path([(x,cb(x)) for x in teeth],lambda x:9*sk(x)**0.8)
te=[150+i*6 for i in range(13)]
eb=lambda x:331-(x-150)*44/72
ET=tooth_path([(x,eb(x)) for x in te],lambda x:9)
OCC([(150,205),(222,208)]+ET[::-1])
OCC([(222,ft(222)-2),(712,ft(712)-2)]+FT[::-1])
PL([(150,205),(222,208)],W1); L(150,205,150,331,W1); L(222,208,222,287,W2)
PL(ET,W3)
PL([(222,ft(222)-2),(712,ft(712)-2)],W1)                 # the green fascia, dark
PL([(222,fb(222)),(712,fb(712))],W2)
for k in (1.6,3.6,5.6): PL([(222,yv(222,205+k,222)),(712,yv(222,205+k,712))],W3)   # its mouldings, a dark band
PL(FT,W3)
L(712,ft(712)-2,712,cb(712),W1)
for i,x in enumerate(teeth[1:-1]):                         # vertical boards: every third drawn full, the rest as
    L(x,(fb(x)+7*sk(x)) if i%3 else (fb(x)+2.5),x,cb(x)-0.5,W4) if i%3==0 else L(x,cb(x)-13*sk(x),x,cb(x)-0.5,W4)  # stubs above the fringe
for i,x in enumerate(te[1:-1]): L(x,(207+(x-150)*3/72+1) if i%2==0 else eb(x)-14,x,eb(x)-0.5,W4)
HP([(222,fb(222)),(712,fb(712)),(712,fb(712)+5),(222,fb(222)+6)],gap=2.6)   # shadow under the fascia

# ---------------------------------------------------------------- the street: the hall's foot follows the perspective, the kerb is level
d.new_layer('street')
OCC([(-30,yf(-30)),(830,yf(830)),(830,640),(-30,640)])
PL([(-30,yf(-30)),(830,yf(830))],W2)
PL([(-30,KY),(830,KY)],W2); PL([(-30,KY+3),(830,KY+3)],W4); PL([(-30,KY+6),(830,KY+6)],W2)   # kerb
for x in (40,130,215,300,385,470,555,640,725):                        # paving slabs
    L(x,yf(x)+1,x-(x-400)*0.04,KY-1,W4)
y=KY+14; k=0                                                           # setts: courses fading toward the edges and the bottom
while y<600 and k<3:
    half=360-k*70; h=6+k*2
    PL([(400-half+30,y),(400+half-30,y)],W4)
    for x in (400-half,400+half-22): L(x,y,x+18,y,W4)                   # the course breaks up at its ends
    xs=400-half+30+(k%2)*13
    while xs<400+half-30:
        L(xs,y,xs-(xs-400)*0.02,y+h*(0.5 if abs(xs-400)>half-80 else 1),W4); xs+=26
    y+=h+4; k+=1

# ---------------------------------------------------------------- in front: the corner column, bollards and the street lamp
d.new_layer('near')
column(156,340,550,6,True)
def bollard(x,yb,h=30,w=3.2):
    pts=[(x-w,yb),(x-w,yb-h+4),(x-w*0.6,yb-h),(x+w*0.6,yb-h),(x+w,yb-h+4),(x+w,yb)]
    OCC(pts); PL(pts,W2)
    L(x-w,yb-h+9,x+w,yb-h+9,W4); L(x-w,yb-h+12,x+w,yb-h+12,W4)      # its collar
    HP([(x,yb-h+1),(x+w*0.6,yb-h),(x+w,yb-h+4),(x+w,yb),(x,yb)],gap=1.8)
    L(x-w-2,yb,x+w+2,yb,W3)
for x in (240,336,505): bollard(x,550)
LX=668                                                      # the street lamp: pole, bracket and an upright lantern
pole=[(LX-3,128),(LX+3,128),(LX+3.4,536),(LX+7,542),(LX+7,552),(LX-7,552),(LX-7,542),(LX-3.4,536)]
OCC(pole)
L(LX-3,128,LX-3.4,536,W2); L(LX+3,128,LX+3.4,536,W2)
PL([(LX-4,128),(LX,120),(LX+4,128)],W2,True); d.circle(*T(LX,117),2.4,W3)   # finial
PL([(LX-7,552),(LX-7,542),(LX-4,536),(LX+4,536),(LX+7,542),(LX+7,552)],W2)   # its base on the pavement
L(LX-9,552,LX+9,552,W3)
for y in (200,206): L(LX-4,y,LX+4,y,W3)                     # collar under the bracket
L(LX+1.4,132,LX+1.6,532,W3)                                                     # shade on the right of the pole
HP([(LX,537),(LX+4,537),(LX+7,542),(LX+7,552),(LX,552)],gap=2)
# bracket: a straight arm out to the left with a scroll under it, the lantern standing on its end
CX=646
br=[(LX-3,184),(CX-4,184),(CX-4,180),(LX-3,180)]
OCC(br); PL(br,W2,True)
a,b,c=T(LX-3,204),T(CX+4,202),T(CX+2,186)
d.path(f"M{f(a[0])} {f(a[1])}Q{f(b[0])} {f(b[1])} {f(c[0])} {f(c[1])}",W3)
d.circle(*T(CX+5,190),2.6,W4)
# the lantern: a cup on the arm, glass widening upward, a cap and a finial
LT=[(CX-4,180),(CX-7,174),(CX-10,150),(CX+10,150),(CX+7,174),(CX+4,180)]
CAP=[(CX-13,150),(CX-13,147),(CX,136),(CX+13,147),(CX+13,150)]
OCC(LT); OCC(CAP+[(CX,132)])
PL(LT,W2,True); PL([(CX-7,174),(CX+7,174)],W3)
L(CX-3,174,CX-4,150,W4); L(CX+3,174,CX+4,150,W4)            # glass panes
HP([(CX+3,174),(CX+4,150),(CX+10,150),(CX+7,174)],gap=2)      # shade on the right
PL(CAP,W2,True); L(CX,136,CX,131,W3); d.circle(*T(CX,129.5),1.6,W3)
HP([(CX,137),(CX+13,147),(CX+13,150),(CX,150)],gap=2.2)
save(d,"london-borough-market",QUIZ)
