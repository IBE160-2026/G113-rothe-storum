# Reference photo: File:Sultan Ahmed Mosque 2022 5.jpg by kallerna (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Sultan_Ahmed_Mosque_2022_5.jpg
from lib import *
# Quiz picture for istanbul-q07 (Story 5.2, D1/D3): the Sultan Ahmed Mosque (the Blue Mosque) from the
# south-west. The cascade of domes traced from the photo: the central dome on its windowed drum with the
# gilded finial, the four corner turrets, the half-dome and the smaller domes stepping down, the stepped
# buttresses, the lower facade, and five of the six pencil minarets with their balconies (serefe), muqarnas
# corbels and lead cones (the sixth is hidden behind the mosque). Left out: people, cars, signs, the
# scaffolding on the lower facade, the cables on the front minaret and the buildings outside the complex. The
# sultan's pavilion in front on the right stays as a quiet low building, and the trees and the garden wall of
# the photo become a low base.
# Coordinates are photo pixels (1280 x 856), mapped as X = 400 + S (x - 690), Y = S (y - 15), with no
# stretching. Light from the upper left: 45-degree hatching on right-hand faces, the right side of each dome
# and cone, and under the cornices and balconies.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
S=0.87
def X(x): return 400+S*(x-690)
def Y(y): return S*(y-15)
def PX(X_): return 690+(X_-400)/S
def PY(Y_): return 15+Y_/S

class DR(D):
    """Paths of the same weight are chained with relative moves (smaller file)."""
    pen=None
    def path(s,d_,w=W2):
        s.pen=None; D.path(s,d_,w)
    def pl(s,pts,w=W2,close=False):
        q=lambda v:round(v*2)/2   # half pixels are enough at 800 px
        pts=[(q(x),q(y)) for x,y in pts]
        if len(pts)<2 or all(p==pts[0] for p in pts): return
        ps=s.layers[s.layer].setdefault(w,[])
        x0,y0=pts[0]
        if s.pen and s.pen[0]==(s.layer,w):
            px,py=s.pen[1]; ps[-1]+=f"m{f(x0-px)} {f(y0-py)}"
        else: ps.append(f"M{f(x0)} {f(y0)}")
        out=""; px,py=x0,y0
        for x,y in pts[1:]: out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
        ps[-1]=(ps[-1]+"l"+out.rstrip()).replace(" -","-")
        if close: ps[-1]+="z"; px,py=x0,y0
        s.pen=((s.layer,w),(px,py))
    def line(s,x1,y1,x2,y2,w=W2): s.pl([(x1,y1),(x2,y2)],w)
    def occ_poly(s,pts):
        pts=[(round(x),round(y)) for x,y in pts]; o=f"M{pts[0][0]} {pts[0][1]}l"; px,py=pts[0]
        for x,y in pts[1:]:
            if (x,y)!=(px,py): o+=f"{x-px} {y-py} ".replace(" -","-"); px,py=x,y
        s.occs[s.layer].append(o.rstrip().replace("l-","l-")+"z")
    def svg(s):
        import re
        z=lambda m:re.sub(r'(?<![\d.])0\.(\d)',r'.\1',m.group(0))
        out=re.sub(r' d="[^"]*"',z,D.svg(s))
        # one outer fill="none" currentColor group instead of the same attributes on every stroke group
        out=re.sub(r' fill="none" stroke="currentColor" (stroke-width="[^"]*") stroke-linecap="round" stroke-linejoin="round"',r' \1',out)
        i=out.index('</defs>')+7
        return out[:i]+'<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'+out[i:-6]+'</g></svg>'

d=DR()
def L(x1,y1,x2,y2,w=W2): d.line(X(x1),Y(y1),X(x2),Y(y2),w)
def PL(pts,w=W2,close=False): d.pl([(X(x),Y(y)) for x,y in pts],w,close)
def OCC(pts): d.occ_poly([(X(x),Y(y)) for x,y in pts])
def RECT(x0,y0,x1,y1,w=W2): PL([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True)
def hatch(x0,y0,x1,y1,clip,gap=3.5,w=W4,ang=45):
    """Hatching laid out on the canvas (45 degrees '/', or 135 for cross-hatching) in a photo-pixel box;
    clip(x, y) is tested in photo pixels."""
    sg=1 if ang==45 else -1
    xa,xb=X(x0),X(x1); ya,yb=Y(y0),Y(y1)
    lo,hi=(xa+ya,xb+yb) if sg>0 else (ya-xb,yb-xa)
    c=math.floor(lo/gap)*gap+gap*0.5
    while c<hi:
        xs,xe=(max(xa,c-yb),min(xb,c-ya)) if sg>0 else (max(xa,ya-c),min(xb,yb-c))
        seg=[]; x=xs
        while x<=xe+0.01:
            yy=c-x if sg>0 else c+x
            if clip(PX(x),PY(yy)): seg.append(x)
            else:
                if len(seg)>1: emit(seg[0],seg[-1],c,w,sg)
                seg=[]
            x+=0.5
        if len(seg)>1: emit(seg[0],seg[-1],c,w,sg)
        c+=gap
def emit(xa,xb,c,w,sg):
    if xb-xa>=1: d.line(xa,c-sg*xa,xb,c-sg*xb,w)
def inpoly(poly):
    def f_(x,y):
        c=False; n=len(poly)
        for i in range(n):
            x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1+1e-9)+x1: c=not c
        return c
    return f_
def arc_y(x,xl,xr,yend,b):
    """A horizontal ring seen from below: at its ends (xl, xr) at yend, b px higher in the middle."""
    c=(xl+xr)/2; R=(xr-xl)/2; u=(x-c)/R
    return yend-b*math.sqrt(max(0,1-u*u))
def ring(xl,xr,yend,b,x0=None,x1=None,w=W2,n=16):
    x0=xl if x0 is None else x0; x1=xr if x1 is None else x1
    PL([(x,arc_y(x,xl,xr,yend,b)) for x in (x0+(x1-x0)*i/n for i in range(n+1))],w)

# ---------------------------------------------------------------- reusable parts
def finial(x,yb,yt,k=1.0,w=W3):
    """Gilded alem: a fluted bell on the dome, three bulbs on a rod tapering upward, a spear tip."""
    hb=7*k; hh=(yb-yt)
    PL([(x-hb,yb),(x-hb*0.8,yb-hh*0.08),(x-hb*0.4,yb-hh*0.16),(x,yb-hh*0.18),(x+hb*0.4,yb-hh*0.16),(x+hb*0.8,yb-hh*0.08),(x+hb,yb)],w)
    L(x-hb*0.35,yb-hh*0.15,x-hb*0.45,yb,W4); L(x+hb*0.35,yb-hh*0.15,x+hb*0.45,yb,W4)
    L(x,yb-hh*0.18,x,yt+hh*0.12,W4)
    for t,r in ((0.34,3.0),(0.54,2.3),(0.72,1.7)):
        yc=yb-hh*t; r*=k
        PL([(x+r*math.sin(a*math.pi/5),yc-r*1.15*math.cos(a*math.pi/5)) for a in range(11)],w)
    PL([(x-1.3*k,yt+hh*0.13),(x,yt),(x+1.3*k,yt+hh*0.13)],W4)
def dome(cx,hw,foot,H,b,nrib,p=0.65,shade=0.15,rib_w=W4,lip=2.5,dark=False,occ=True,clipr=None):
    """A lead dome traced as profile cx +- hw, foot y, height H, with its foot ring b px higher in front.
    Meridian ribs, hatching on the right (shade side), a lip ring at the eave."""
    sil=[(cx+hw*u,foot-H*(1-u*u)**p) for u in (-1+2*i/40 for i in range(41))]
    PL(sil,W1)
    ring(cx-hw,cx+hw,foot,b,w=W2)
    ring(cx-hw-1.5,cx+hw+1.5,foot+lip,b,w=W2)
    L(cx-hw,foot,cx-hw-1.5,foot+lip,W2); L(cx+hw,foot,cx+hw+1.5,foot+lip,W2)
    def sy(u): return foot-H*(1-u*u)**p
    for i in range(1,nrib):
        ph=-math.pi/2+math.pi*i/nrib; sn,cs=math.sin(ph),math.cos(ph)
        if abs(sn)>0.94: continue
        pts=[]
        for j in range(8):
            s=0.12+0.88*j/7; u=s*sn
            y=foot-b*s*cs-H*(1-s*s)**p
            pts.append((cx+hw*u,max(y,sy(u)+0.6)))
        PL(pts,rib_w)
    def inside(x,y):
        u=(x-cx)/hw
        return -1<u<1 and y>sy(u)+0.8 and y<arc_y(x,cx-hw,cx+hw,foot,b)-0.6 and (clipr is None or clipr(x,y))
    g=3.0 if dark else 3.7
    hatch(cx+hw*shade,foot-H,cx+hw,foot,lambda x,y:inside(x,y) and (x-cx)/hw>shade+0.25*(1-(foot-y)/H)*0,gap=g)
    if dark: hatch(cx-hw,foot-H,cx+hw*shade,foot,inside,gap=4.6)
    hatch(cx+hw*0.55,foot-H,cx+hw,foot,lambda x,y:inside(x,y) and (x-cx)/hw>0.62,gap=g,ang=135)
    if occ: OCC(sil[::2]+[(cx+hw+2,foot+lip),(cx-hw-2,foot+lip)])
    return sil
def win(cx,top,bot,w,pointed=False,ww=W3,niche=0):
    """Round- or pointed-headed window; niche>0 draws a recessed arch around it."""
    r=w/2; n=8; pts=[(cx-r,bot)]
    if pointed:
        for i in range(n+1):
            a=math.pi*i/n; pts.append((cx-r*math.cos(a), top+r*1.25-r*1.25*math.sin(a)**0.8))
    else:
        for i in range(n+1):
            a=math.pi*i/n; pts.append((cx-r*math.cos(a), top+r-r*math.sin(a)))
    pts.append((cx+r,bot)); PL(pts,ww)
def lattice(cx,top,bot,w,gap=2.2,cross=True):
    r=w/2
    clip=lambda x,y:abs(x-cx)<r-0.6 and top+r*0.9<y<bot-0.5 and (y>top+r or (x-cx)**2+(y-top-r)**2<(r-0.8)**2)
    hatch(cx-r,top,cx+r,bot,clip,gap=gap)
    if cross: hatch(cx-r,top,cx+r,bot,clip,gap=gap,ang=135)
def dark_open(cx,top,bot,w,gap=2.1):
    r=w/2
    clip=lambda x,y:abs(x-cx)<r-0.5 and y<bot-0.4 and (y>top+r or (x-cx)**2+(y-top-r)**2<(r-0.7)**2)
    hatch(cx-r,top,cx+r,bot,clip,gap=gap); hatch(cx-r,top,cx+r,bot,clip,gap=gap*1.4,ang=135)

def minaret(ax,tip,ctip,cbase,chw,shaft,balc,foot,foot_hw,base=None):
    """A pencil minaret: finial, lead cone, a band of small windows, shaft sections between balconies
    (serefe) with a pierced parapet and a muqarnas corbel, fluted lower shaft, shaded on the right.
    shaft: half-widths per section top->bottom; balc: [(parapet top, parapet bottom, half-width, corbel
    bottom)]."""
    out=[]
    # finial on the cone tip
    L(ax,ctip,ax,tip+3,W3); 
    for t in (0.35,0.65):
        yc=ctip-(ctip-tip)*t; PL([(ax,yc-2),(ax+1.6,yc),(ax,yc+2),(ax-1.6,yc),(ax,yc-2)],W4)
    PL([(ax-1.6,tip+3),(ax,tip),(ax+1.6,tip+3)],W4)
    # cone: slightly concave sides
    cl=[(ax-chw*(t**1.15),ctip+(cbase-ctip)*t) for t in (i/10 for i in range(11))]
    cr=[(ax+chw*(t**1.15),ctip+(cbase-ctip)*t) for t in (i/10 for i in range(11))]
    PL(cl,W1); PL(cr,W1)
    ring(ax-chw-1.5,ax+chw+1.5,cbase+1.5,1.2,w=W2,n=4)
    L(ax-chw,cbase,ax-chw-1.5,cbase+1.5,W2); L(ax+chw,cbase,ax+chw+1.5,cbase+1.5,W2)
    for k in (-0.45,0.0,0.45): PL([(ax+chw*k*t**1.15,ctip+(cbase-ctip)*t) for t in (0.25,1.0)],W4)
    cone=lambda x,y: ctip<y<cbase and abs(x-ax)<chw*((y-ctip)/(cbase-ctip))**1.15-0.4
    hatch(ax-chw,ctip,ax+chw,cbase,lambda x,y:cone(x,y) and x>ax-chw*0.35*((y-ctip)/(cbase-ctip)),gap=3.0)
    hatch(ax,ctip,ax+chw,cbase,lambda x,y:cone(x,y) and x>ax+chw*0.55*((y-ctip)/(cbase-ctip)),gap=2.7,ang=135)
    out+=cl[::-1][:-1]+[(ax,ctip)]+cr[1:]
    # sections: band under the cone, then shaft / balcony alternately
    tops=[cbase+1.5]+[bc[3] for bc in balc]
    bots=[bc[0] for bc in balc]+[foot]
    for i,(yt,yb) in enumerate(zip(tops,bots)):
        hw=shaft[i]; hwb=foot_hw if i==len(bots)-1 else hw
        L(ax-hw,yt,ax-hwb,yb,W1); L(ax+hw,yt,ax+hwb,yb,W1)
        if i==0:   # band of small windows under the cone
            ring(ax-hw,ax+hw,yt+3.5,1,w=W4,n=4)
            for k in (-0.6,-0.2,0.2,0.6): L(ax+hw*k,yt+0.8,ax+hw*k,yt+3,W4)
        else:      # flutes with pointed tops under the corbel
            for k in (-0.55,-0.2,0.15,0.5):
                x0=ax+hw*k; L(x0,yt+5,x0+(hwb-hw)*k,yb-1,W4)
        hatch(ax,yt,ax+hwb,yb,lambda x,y,hw=hw,hwb=hwb,yt=yt,yb=yb:x<ax+(hw+(hwb-hw)*(y-yt)/(yb-yt))-0.5 and x>ax+0.3*hw,gap=3.6)
    for i,(pt,pb,phw,cb) in enumerate(balc):
        hw_above=shaft[i]; hw_below=shaft[i+1]
        ring(ax-phw,ax+phw,pt,1.2,w=W2,n=6);         ring(ax-phw,ax+phw,pb,1.2,w=W2,n=6)
        L(ax-phw,pt,ax-phw,pb,W2); L(ax+phw,pt,ax+phw,pb,W2)
        n=7
        for j in range(1,n):   # parapet posts, foreshortened toward the sides
            u=math.sin(-math.pi/2+math.pi*j/n); L(ax+phw*u,pt+1.5,ax+phw*u,pb-0.5,W4)
        # corbel: straight drop, then a taper into the shaft, with a row of muqarnas cells
        mid=pb+(cb-pb)*0.45
        PL([(ax-phw+0.5,pb),(ax-phw+1.5,mid),(ax-hw_below,cb)],W2)
        PL([(ax+phw-0.5,pb),(ax+phw-1.5,mid),(ax+hw_below,cb)],W2)
        m=6
        for j in range(m):
            u0=-1+2*j/m; u1=u0+2/m; xa,xb=ax+(phw-1.5)*u0,ax+(phw-1.5)*u1
            PL([(xa,mid),(xa+(xb-xa)*0.15,mid-(mid-pb)*0.7),((xa+xb)/2,pb+0.6),(xb-(xb-xa)*0.15,mid-(mid-pb)*0.7),(xb,mid)],W4)
        ring(ax-phw+1.5,ax+phw-1.5,mid,1,w=W3,n=6)
        hatch(ax-phw,pb,ax+phw,cb,lambda x,y,pb=pb,cb=cb,mid=mid,phw=phw,hb=hw_below:
              y>mid+0.5 and abs(x-ax)<(phw-1.5)+(hb-phw+1.5)*(y-mid)/(cb-mid)-0.4,gap=2.4)
        hatch(ax+phw*0.2,pb,ax+phw,mid,lambda x,y:y<mid-0.3,gap=2.8)
        hatch(ax+phw*0.4,pt,ax+phw,pb,lambda x,y:pt+1<y<pb-0.5,gap=3.0)
    # occluder outline
    sides=[(cbase+1.5,chw+1.5)]
    for i,(pt,pb,phw,cb) in enumerate(balc):
        sides+=[(pt,shaft[i]),(pt,phw),(pb,phw),(pb+(cb-pb)*0.45,phw-1.5),(cb,shaft[i+1])]
    sides+=[(foot,foot_hw)]
    right=[(ax+h,y) for y,h in sides]; left=[(ax-h,y) for y,h in sides][::-1]
    OCC([(ax,ctip)]+right+left)

# ================================================================ back: sky, the hidden minaret's cone
d.layer='back'
d.cloud(X(330),Y(110),1.1); d.cloud(X(860),Y(70),0.9); d.cloud(X(1030),Y(200),0.75); d.cloud(X(380),Y(300),0.55)
d.bird(X(470),Y(190)); d.bird(X(500),Y(178),0.8); d.bird(X(830),Y(270),0.7)
# the minaret behind the dome: only its cone and finial show
L(582,328,582,314,W3); PL([(580.8,317),(582,313),(583.2,317)],W4)
PL([(576,385),(578.5,355),(582,328),(585.5,355),(588,385)],W2)
hatch(576,328,588,385,lambda x,y:abs(x-582)<6*(y-328)/57-0.4 and x>581,gap=2.2)

# ================================================================ main dome and its drum
d.new_layer('dome')
CX=630
dome(CX,78,401,34,7,26,p=0.55)
finial(CX,367,317,1.0)
# drum: cornice ring, wall with arched windows in niches, piers between them
DL,DR_=532,728
ring(DL,DR_,414,10,w=W1); ring(DL+1,DR_-1,417,10,w=W3)
L(DL,414,533,436,W1)
ring(DL,DR_,436,8,w=W2)
DW=[(545,4.5),(558,6),(577,7.5),(597,8),(620,8),(684,7),(699,6)]
for x,w in DW:
    top=arc_y(x,DL,DR_,419,10); win(x,top+1,top+19,w,niche=1)
    PL([(x-w/2-2.2,top+20),(x-w/2-2.2,top+3)],W4); PL([(x+w/2+2.2,top+20),(x+w/2+2.2,top+3)],W4)
def in_drum(x,y):
    if not (DL<x<DR_ and arc_y(x,DL,DR_,417,10)+0.8<y<arc_y(x,DL,DR_,436,8)-0.6): return False
    for wx,w in DW:
        top=arc_y(wx,DL,DR_,419,10)+1; r=w/2
        if abs(x-wx)<r+0.4 and y>top and (y>top+r or (x-wx)**2+(y-top-r)**2<(r+0.4)**2): return False
    return True
hatch(DL,400,DR_,440,in_drum,gap=3.3)
hatch(600,400,DR_,440,lambda x,y:in_drum(x,y) and x>655,gap=3.0,ang=135)
OCC([(DL,414)]+[(x,arc_y(x,DL,DR_,413,10)) for x in range(DL,DR_+1,14)]+[(DR_,414),(DR_,470),(DL,470)])

# ================================================================ turrets, buttresses, the wall below the drum
d.new_layer('turrets')
# wall under the drum (lit) with the stepped buttress on its right
PL([(520,440),(620,436)],W2)
STEPS=[(573+5.5*i,433+4.2*i) for i in range(9)]
sp=[(568,433)]
for x,y in STEPS: sp+=[(x,y),(x,y+4.2)]
PL(sp,W2)
for x,y in STEPS[:-1]: hatch(x-5.5,y+0.3,x,y+2.6,lambda a,b:True,gap=1.8)
OCC([(510,438),(568,433)]+sp+[(622,475),(510,475)])
# flying arch buttress to the left turret
PL([(509,440),(511,423),(530,421),(538,424),(540,440)],W2)
win(527,426,440,9,ww=W3); dark_open(527,426,440,9)
# right turret: a square tower with a small dome
RT=(623,668,415)
PL([(RT[0],470),(RT[0],RT[2]),(RT[1],RT[2]),(RT[1],470)],W1)
PL([(RT[0]-1.5,RT[2]),(RT[1]+1.5,RT[2])],W2); PL([(RT[0],RT[2]+3),(RT[1],RT[2]+3)],W3)
L(657,RT[2]+3,657,470,W3)
hatch(657,RT[2]+3,RT[1],470,lambda x,y:657.5<x<RT[1]-0.4,gap=2.9)
hatch(RT[0],RT[2]+3,657,RT[2]+7,lambda x,y:RT[0]<x<657,gap=2.4)   # shadow under the cornice
L(632,436,632,470,W4); L(646,445,646,470,W4)
dome(646,19,414,14,2.5,10,p=0.6)
finial(646,400,385,0.55)
OCC([(RT[0],RT[2]),(RT[1],RT[2]),(RT[1],470),(RT[0],470)])
# the dark side of the drum and the half-dome right of the turret (shade side)
PL([(668,440),(712,447)],W2)
hatch(668,437,712,470,lambda x,y:y>437+(x-668)*0.16,gap=2.4)
# left turret
LT=(463,507,442)
PL([(LT[0],484),(LT[0],LT[2]),(LT[1],LT[2]),(LT[1],484)],W1)
PL([(LT[0]-1.5,LT[2]),(LT[1]+1.5,LT[2])],W2); PL([(LT[0],LT[2]+3),(LT[1],LT[2]+3)],W3)
L(497,LT[2]+3,497,484,W3)
hatch(497,LT[2]+3,LT[1],484,lambda x,y:497.5<x<LT[1]-0.4,gap=2.9)
hatch(LT[0],LT[2]+3,497,LT[2]+7,lambda x,y:LT[0]<x<497,gap=2.4)
dome(485.5,22,441,17,3,12,p=0.6)
finial(485.5,424,409,0.6)
OCC([(LT[0],LT[2]),(LT[1],LT[2]),(LT[1],484),(LT[0],484)])

# ================================================================ the half-dome with its windowed ring
d.new_layer('half')
dome(550,57,465,28,5,20,p=0.6)
RL,RR=470,612
ring(RL,RR,470,6,w=W2); ring(RL,RR,486,4,w=W2)
L(RL,470,RL,486,W1)
RW=[(477,3.5),(488,5),(500,6),(513,6.5),(530,7),(550,7),(568,7),(587,6.5),(604,5.5)]
for x,w in RW:
    top=arc_y(x,RL,RR,473,6); win(x,top,top+12,w)
hatch(585,466,RR,486,lambda x,y:arc_y(x,RL,RR,470,6)+0.6<y<arc_y(x,RL,RR,486,4)-0.5 and not any(abs(x-wx)<w/2+0.5 for wx,w in RW),gap=2.8)
OCC([(RL,470)]+[(x,arc_y(x,RL,RR,469,6)) for x in range(RL,RR+1,10)]+[(RR,470),(RR,490),(RL,490)])
# right of the front minaret: a corner turret, a windowed ring and the shade side of the east half-dome
PL([(735,447),(752,450),(772,457),(792,468)],W1)
hatch(735,447,792,470,lambda x,y:y>447+(x-735)*0.37 and y<472,gap=2.4)
dome(771.5,19,454,13,2.5,9,p=0.6)
finial(771.5,441,428,0.5)
PL([(753,470),(753,456),(790,456),(790,470)],W2)
hatch(780,456,790,470,lambda x,y:780<x<789.5,gap=2.9)
ring(740,815,474,3,w=W2); ring(740,815,492,2,w=W2)
for x,w in ((750,4),(766,5.5),(784,5.5),(800,4.5)): win(x,476,489,w)
OCC([(740,447),(792,447),(815,474),(815,492),(740,492)])

# ================================================================ the middle tier
d.new_layer('mid')
# left lower block with three tall pointed windows
LB=(453,540,483)
PL([(LB[0],530),(LB[0],LB[2]),(LB[1],LB[2]-1),(LB[1],530)],W1)
PL([(LB[0]-1.5,LB[2]),(LB[1]+1,LB[2]-1)],W2); PL([(LB[0],LB[2]+3),(LB[1],LB[2]+2)],W3)
for x,w,t in ((477,8,497),(492.5,9,493),(508,8.5,496)):
    win(x,t,527,w,pointed=True); lattice(x,t,527,w,gap=2.9)
    PL([(x-w/2-2,t+w*0.6),(x-w*0.3,t-2.2),(x,t-3.4),(x+w*0.3,t-2.2),(x+w/2+2,t+w*0.6)],W4)
L(533,LB[2]+2,533,530,W3)
hatch(533,LB[2]+2,LB[1],530,lambda x,y:533.5<x<LB[1]-0.4,gap=2.9)
OCC([(LB[0],LB[2]),(LB[1],LB[2]-1),(LB[1],532),(LB[0],532)])
# far-left block steps and the small domed bay with its drum
PL([(430,545),(430,497),(457,497)],W1); L(428,497,457,497,W2); L(430,500,453,500,W3)
L(440,513,453,513,W3); L(430,525,453,525,W4)
dome(410,33,527,24,4,14,p=0.6,clipr=lambda x,y:x<430)
finial(410,503,467,0.75)
PL([(375,545),(375,529),(430,529)],W2)
for x,w in ((385,4),(403,6),(421,5)): win(x,531,541,w)
OCC([(375,529),(430,529),(430,546),(375,546)])
# centre: the low dark dome, the cube with a pyramid roof, the small dome to the right
dome(574,32,503,13,3,10,p=0.6,dark=True)
PL([(603,487),(603,467),(650,467),(650,487)],W2)
PL([(601,467),(626,459),(652,467)],W2)
hatch(626,459,652,467,lambda x,y:y>459+(x-626)*0.3+0.6 and x<651,gap=2.4)
hatch(638,467,650,487,lambda x,y:638<x<649.6,gap=2.9)
L(638,467,638,487,W3)
OCC([(601,467),(626,459),(652,467),(652,488),(601,488)])
PL([(540,530),(540,505),(622,505),(622,530)],W2)
for x in (550,570): win(x,509,523,6); lattice(x,509,523,6,gap=2.4)
L(593,505,593,530,W3); win(605,510,524,6)
dome(662,40,500,23,4,16,p=0.6)
PL([(622,527),(622,503),(702,503),(702,527)],W2)
for x,w in ((636,8),(659,8),(689,7)): win(x,508,523,w); dark_open(x,508,523,w)
hatch(690,503,702,527,lambda x,y:695<x<701.6 and not abs(x-689)<4,gap=2.9)
OCC([(540,505),(702,503),(702,532),(540,532)])
# right part: blocks between the front minaret and the second minaret
PL([(745,530),(745,492),(812,492),(812,530)],W2)
L(783,492,783,530,W3); hatch(783,492,812,530,lambda x,y:783.5<x<811.6,gap=2.9)
win(758,517,530,5)
PL([(812,530),(812,502),(830,502),(830,510),(870,510),(870,532)],W2)
hatch(850,510,870,532,lambda x,y:850<x<869.6,gap=2.9)
finial(831,503,482,0.55)
OCC([(745,492),(812,492),(812,502),(870,502),(870,535),(745,535)])
dome(901.5,11.5,520,9,1.5,6,p=0.6)
PL([(890,532),(890,520),(913,520),(913,532)],W2)
PL([(872,558),(872,532),(920,532),(920,558)],W2)
hatch(904,520,913,532,lambda x,y:905<x<912.6,gap=2.9); hatch(905,532,920,558,lambda x,y:905.5<x<919.6,gap=2.9)
OCC([(872,532),(890,532),(890,520),(913,520),(913,532),(920,532),(920,560),(872,560)])
PL([(858,557),(858,540),(864,532),(870,540),(870,557)],W3)

# ================================================================ lower facade
d.new_layer('facade')
FT=538
PL([(320,650),(320,FT+4),(400,FT+4)],W1)
BAYS=[(400,418,533),(418,500,532),(500,514,531),(514,596,531),(596,610,531),(610,712,531)]
prev=None
for x0,x1,t in BAYS:
    PL([(x0,t+(4 if x0==400 else 0)),(x0,t),(x1,t)],W1 if True else W2)
    L(x0,t+3,x1,t+3,W3)
for x in (400,418,500,514,596,610): L(x,531,x,650,W2)
for x0,x1 in ((400,418),(500,514),(596,610)):
    hatch(x0+(x1-x0)*0.55,531,x1,650,lambda x,y,x1=x1:x<x1-0.4,gap=2.9)
    L(x0+(x1-x0)*0.55,534,x0+(x1-x0)*0.55,650,W4)
L(712,531,712,650,W1)
for x0,x1 in ((320,400),(418,500),(514,596),(610,712)):
    n=3 if x1-x0>85 else 2; step=(x1-x0)/(n+1)
    for k in range(1,n+1):
        x=x0+step*k; win(x,560,590,10); lattice(x,560,590,10,gap=3.2,cross=False)
        PL([(x-7.5,566),(x-4,557.5),(x,556),(x+4,557.5),(x+7.5,566)],W4)
        RECT(x-5,610,x+5,632,W3)
    L(x0,600,x1,600,W4)
hatch(320,534,712,546,lambda x,y:y>(FT+5 if x<400 else 535)+0.6 and y<(FT+9 if x<400 else 539) and not any(a<x<b for a,b in ((400,418),(500,514),(596,610))),gap=2.2)
OCC([(320,FT+4),(400,FT+4),(400,533),(712,531),(712,660),(320,660)])
# left minaret's base block
PL([(290,650),(290,566),(320,560)],W2)

# ================================================================ the sultan's pavilion (quiet), front right
d.new_layer('pavilion')
PL([(735,577),(790,556),(882,556),(965,584)],W1)
PL([(735,577),(965,584)],W2)
PL([(790,556),(800,580)],W3); PL([(882,556),(870,582)],W3)
for t in range(1,9):
    xa=790+(882-790)*t/9; L(xa,556.5,xa+(t-4.5)*1.6,580.5,W4)
hatch(870,556,965,584,lambda x,y:y>556+(x-882)*0.34+0.6 and y<584-0.6 and x>871,gap=2.9)
PL([(768,650),(768,582),(955,586),(955,650)],W2)
L(860,583.5,860,650,W3)
for x in (785,805,825,845): win(x,590,610,9,ww=W3); L(x-5.5,610,x+5.5,610,W3)
for k in range(3): L(768,615+k*8,860,615+k*8,W4)
hatch(860,584,955,650,lambda x,y:860.5<x<954.6 and not any(abs(x-wx)<4.5 and 592<y<610 for wx in (880,900,920,940)),gap=4.0)
for x in (880,900,920,940): win(x,592,610,8,ww=W3); dark_open(x,592,610,8,gap=2.4)
OCC([(735,577),(790,556),(882,556),(965,584),(955,586),(955,660),(768,660),(768,582)])

# ================================================================ minarets
d.new_layer('minarets')
minaret(730,33,62,160,15,[14,16,18,19],[(228,245,25,268),(318,335,26.5,352),(410,425,28,440)],600,21)
minaret(316,190,210,295,11,[11,12.5,13.5,14.5],[(345,358,19,368),(405,418,19.5,430),(468,482,20.5,495)],566,15.5)
minaret(941.5,222,238,305,10,[8.5,9.5,10.5,12],[(355,368,17,378),(425,438,18,448),(488,500,19.5,508)],586,13)
minaret(1085,372,385,470,8,[8,9],[(487,498,13.5,505)],640,10)
PL([(1074,650),(1075,640),(1095,640),(1096,650)],W2)
# M730 base
PL([(705,650),(707,600),(753,600),(755,650)],W2); L(709,604,751,604,W3)
hatch(735,604,755,650,lambda x,y:742<x<754,gap=2.9)

# ================================================================ low base: terrace, lawn, garden wall, two trees
d.new_layer('base')
L(230,650,1150,650,W2); L(230,654,1150,654,W4)
rg=random.Random(9)
for i,x in enumerate(range(300,1150,64)):   # paving joints on the terrace
    L(x,656,x-6,668,W4); L(x+32-6,668,x+32-12,682,W4)
L(230,668,1150,668,W4)
# the low garden wall of the photo along the bottom: coping and joints
L(230,684,1150,684,W2); L(230,688,1150,688,W3)
for x in range(262,1150,58): L(x,688,x,705,W4)
hatch(230,684,1150,688,lambda a,b:True,gap=3.2)
# a bare tree on each side, in the Istanbul polaroids' tree language (the photo has bare trees on the left
# and a leafy group on the right, kept low here so the mosque stands alone)
def bare(x,base,h,seed,spread=0.9,lean=0.25):
    """A leafless tree like lib.bare_tree, one level shallower (file size), branches as short polylines."""
    r=random.Random(seed); tw=h*0.045; top=(x+lean*h*0.2,base-h*0.42)
    d.pl([(x-tw,base),(x-tw*0.8,base-h*0.2),(top[0]-tw*0.4,top[1])],W2)
    d.pl([(x+tw,base),(x+tw*0.8,base-h*0.2),(top[0]+tw*0.4,top[1])],W2)
    def br(x0,y0,ang,ln,depth):
        bend=r.uniform(-0.25,0.25); x1=x0+ln*math.cos(ang); y1=y0-ln*math.sin(ang)
        d.pl([(x0,y0),(x0+ln*0.5*math.cos(ang+bend),y0-ln*0.5*math.sin(ang+bend)),(x1,y1)],W2 if depth>=3 else W3 if depth>=2 else W4)
        if depth==0: return
        n=2
        for i in range(n):
            br(x1,y1,ang+(i-(n-1)/2)*0.55*spread+r.uniform(-0.2,0.2),ln*r.uniform(0.62,0.78),depth-1)
    for a in (1.2,1.6,2.0):
        br(top[0],top[1],a+lean*0.2+r.uniform(-0.1,0.1),h*0.26,4)
bare(X(258),Y(684),190*S,7)
bare(X(1032),Y(684),185*S,9,spread=1.0,lean=0.1)
save(d,"istanbul-blue-mosque",QUIZ)
