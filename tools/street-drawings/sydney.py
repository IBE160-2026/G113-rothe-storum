# Reference photo: File:Sydney Harbour Bridge - panoramio (15).jpg by qwesy qwesy (CC BY 3.0), https://commons.wikimedia.org/wiki/File:Sydney_Harbour_Bridge_-_panoramio_(15).jpg
# Hickson Road at Dawes Point, The Rocks, under the Sydney Harbour Bridge: the steel arch with its
# trussed top and bottom chords and hangers, springing from its granite bearing at the foot of the
# southern pylon; the deck girder crossing above the street and running on as the approach viaduct;
# the two granite pylons with their stepped Art Deco tops and arched openings; the sandstone retaining
# wall of The Rocks with its railing, the low brick wall and the figs; the wharf hotel with flags and
# a café terrace on the quay on the left, street lamps, kerbs, footpaths and the road running under the
# bridge. Laid out after the photo (1920 x 960, read at 1280 x 640) in one-point perspective and drawn
# as an ink illustration after the approved recipe. Cars, people and the maintenance gantries on the
# pylons are left out.
# Reworked on the owner's feedback (2026-11-30): the umbrellas that stood on the road are gone, the
# terrace keeps to the quay (two market umbrellas over tables, potted palms by the hotel door, a bench
# and a bin); the hotel has verandah lace, posts, louvred doors and glazed shopfronts, the terrace house
# a bargeboard, lace verandahs, French doors and a panelled front door; the flags wave in folds on
# poles with halyards (two Australian flags in line work, one halved flag with a disc); the sandstone
# wall has coping joints, weep holes with stains, convict pick marks and honeycomb weathering.
from streetlib import *
import random, math
st=Street(1280,x0=140,x1=1240,y0=-40,top=0)
VP=(440,600); op=OnePoint(st,VP)
GN=700                                   # footpath height at the near picture plane (z = 1)
RD=GN+8                                  # the road, a kerb lower
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def bez(c,t):
    p0,p1,p2,p3=c; u=1-t
    return (u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0], u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])
def samp(c,n=60): return [bez(c,k/n) for k in range(n+1)]
def offset(pts,d):
    """The polyline moved d px to the right of its direction of travel (inward on a rising arch)."""
    out=[]
    for i,p in enumerate(pts):
        a=pts[max(i-1,0)]; b=pts[min(i+1,len(pts)-1)]
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        out.append((p[0]-dy/L*d, p[1]+dx/L*d))
    return out
def y_on(pts,x):
    """Height of a polyline (x increasing) at column x."""
    for a,b in zip(pts,pts[1:]):
        if a[0]<=x<=b[0]: t=(x-a[0])/((b[0]-a[0]) or 1); return a[1]+(b[1]-a[1])*t
    return None
def line_y(p,q,x): return p[1]+(q[1]-p[1])*(x-p[0])/(q[0]-p[0])


def limb(p0,p1,w0,w1,bend=0.0,w=W2):
    """A tapering trunk or limb from p0 (width w0) to p1 (width w1), bowed sideways by bend px."""
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L,dx/L
    m=((p0[0]+p1[0])/2+nx*bend,(p0[1]+p1[1])/2+ny*bend)
    a0=(p0[0]+nx*w0/2,p0[1]+ny*w0/2); b0=(p0[0]-nx*w0/2,p0[1]-ny*w0/2)
    a1=(p1[0]+nx*w1/2,p1[1]+ny*w1/2); b1=(p1[0]-nx*w1/2,p1[1]-ny*w1/2)
    ma=(m[0]+nx*(w0+w1)/4,m[1]+ny*(w0+w1)/4); mb=(m[0]-nx*(w0+w1)/4,m[1]-ny*(w0+w1)/4)
    st.curve(f"M{a0[0]} {a0[1]}Q{ma[0]} {ma[1]} {a1[0]} {a1[1]}",w)
    st.curve(f"M{b0[0]} {b0[1]}Q{mb[0]} {mb[1]} {b1[0]} {b1[1]}",w)
    st.occ([a0,ma,a1,b1,mb,b0])
    return [a0,ma,a1,b1,mb,b0]
def foliage(cx,cy,rx,ry,seed,leaf=7,tufts=True):
    """A mass of foliage: an edge of small leafy scallops round a lumpy oval (flatter underneath),
    a few leaf tufts on the lit upper left and a 45-degree hatch on the shaded lower right."""
    r=random.Random(seed)
    per=math.pi*(rx+ry); n=max(10,int(per/leaf))
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1+r.uniform(-0.08,0.08)+0.07*math.sin(3*a+seed)
        yy=ry*(0.8 if math.sin(a)>0 else 1.0)
        pts.append((cx+rx*k*math.cos(a), cy+yy*k*math.sin(a)))
    d=f"M{pts[0][0]} {pts[0][1]}"
    for i in range(n):
        p0=pts[i]; p1=pts[(i+1)%n]; mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2
        ox,oy=mx-cx,(my-cy)*rx/ry; L=math.hypot(ox,oy) or 1; b=leaf*r.uniform(0.45,0.7)
        d+=f"Q{mx+ox/L*b} {my+oy/L*b*ry/rx} {p1[0]} {p1[1]}"
    st.curve(d+"Z",W2); st.occ(pts)
    sh=[(cx+rx*0.9*math.cos(a),cy+ry*0.72*math.sin(a)) for a in [math.radians(t) for t in range(-35,150,10)]]
    shade(st,[(cx-rx*0.15,cy-ry*0.05)]+sh)
    if tufts:
        for _ in range(max(2,int(rx*ry/700))):
            a=r.uniform(math.pi*0.95,math.pi*1.6); t=r.uniform(0.3,0.7)
            x,y=cx+rx*t*math.cos(a),cy+ry*t*math.sin(a); u=leaf*0.6
            st.curve(f"M{x-u} {y}Q{x-u*0.5} {y-u*0.8} {x} {y}Q{x+u*0.5} {y-u*0.8} {x+u} {y}",W4)

# ===================================================================== sky
st.back()
bird(300,40,1.6); bird(345,70,1.2); bird(1010,10,1.3)

# ===================================================================== the arch (west rib)
st.layer("arch")
UP=((262,420),(292,200),(420,95),(594,170))           # top chord: from behind the hotel to the pylon
LO=((268,424),(318,250),(470,118),(600,468))          # bottom chord: down to the bearing at the pylon foot
up=samp(UP); lo=samp(LO)
upi=offset(up,11); loi=offset(lo,-13)                 # the chords' other edges
st.poly(up,W1); st.poly(upi,W2)
st.poly(lo,W2); st.poly(loi,W1)
shade(st,lo+loi[::-1])                                # the bottom chord's underside is in shadow
st.d.occ_poly(st.Ts(up+loi[::-1]))                    # the arch hides the far rib and the sky behind it
# panel points, closer together toward the far end
xs=[]; x=292; s=13
while x<588: xs.append(x); x+=s; s*=1.075
for k,x in enumerate(xs):
    ya=y_on(upi,x); yb=y_on(lo,x)
    if ya is None or yb is None or yb-ya<4: continue
    gap=1.2+1.8*(x-290)/300
    st.line(x-gap,ya,x-gap,yb,W3); st.line(x+gap,ya,x+gap,yb,W4)        # built-up posts
    st.line(x-gap,ya,x+gap,ya,W4)
    if k+1<len(xs):                                                      # Warren diagonals
        x2=xs[k+1]; y2a=y_on(upi,x2); y2b=y_on(lo,x2)
        if y2a and y2b:
            if k%2==0: st.line(x,ya,x2,y2b,W4)
            else: st.line(x,yb,x2,y2a,W4)
    st.line(x,y_on(up,x) or ya,x,ya,W4)                                  # panel joint on the top chord

# ===================================================================== the second pylon (east), behind the deck
def pylon(xl,xc,xr,top,base,big=True):
    """A granite pylon seen corner-on: the lit west face xl..xc and the shaded face xc..xr toward us,
    tapering a little to a cornice, then the stepped crown in two stages with a cap slab."""
    t=(xr-xl)*0.035                                         # taper per side over the shaft
    y0=top+(60 if big else 34)                              # top of the shaft
    lf=[(xl-t,base),(xl,y0),(xc,y0),(xc,base)]; ff=[(xc,base),(xc,y0),(xr,y0),(xr+t,base)]
    st.poly(lf,W1,True,occ=True); st.poly(ff,W1,True,occ=True)
    cg=16 if big else 11                                     # granite courses
    y=y0+cg
    while y<base:
        st.line(xl-t*(y-y0)/(base-y0),y,xr+t*(y-y0)/(base-y0),y,W4); y+=cg
    if big:
        k=0; y=y0
        while y<base-cg:
            off=(k%2)*20
            for xx in range(int(xl+14+off),int(xc-6),40): st.line(xx,y,xx,y+cg,W4)
            y+=cg; k+=1
    shade(st,ff)
    st.line(xc,y0,xc,base,W2)                                # the corner arris
    c1=6 if big else 4; h2=34 if big else 22; i2=(xr-xl)*0.09; h3=18 if big else 12; i3=(xr-xl)*0.2
    def stage(a,b,y_top,y_bot,occ=True):
        l=[(a,y_bot),(a,y_top),(xc,y_top),(xc,y_bot)]; r=[(xc,y_bot),(xc,y_top),(b,y_top),(b,y_bot)]
        st.poly(l,W2,True,occ=occ); st.poly(r,W2,True,occ=occ); shade(st,r)
        return l,r
    stage(xl-c1,xr+c1,y0-7,y0)                                # cornice
    st.line(xl-c1,y0-3,xr+c1,y0-3,W4)
    y2=y0-7-h2
    l2,r2=stage(xl+i2,xr-i2,y2,y0-7)
    for q in (l2,r2):                                        # recessed Art Deco panels on the upper stage
        for u0,u1 in ((0.2,0.3),(0.45,0.55),(0.7,0.8)):
            pn=[mix(mix(q[1],q[2],u0),mix(q[0],q[3],u0),0.14),mix(mix(q[1],q[2],u1),mix(q[0],q[3],u1),0.14),
                mix(mix(q[1],q[2],u1),mix(q[0],q[3],u1),0.86),mix(mix(q[1],q[2],u0),mix(q[0],q[3],u0),0.86)]
            st.poly(pn,W4,True)
    stage(xl+i2-c1*0.7,xr-i2+c1*0.7,y2-5,y2)                 # band
    sh=6 if big else 4                                       # chamfered shoulders up to the top stage
    l=[(xl+i2-c1*0.7,y2-5),(xl+i3,y2-5-sh),(xc,y2-5-sh),(xc,y2-5)]; r=[(xc,y2-5),(xc,y2-5-sh),(xr-i3,y2-5-sh),(xr-i2+c1*0.7,y2-5)]
    st.poly(l,W2,True,occ=True); st.poly(r,W2,True,occ=True); shade(st,r)
    y3=y2-5-sh-h3
    l3,r3=stage(xl+i3,xr-i3,y3,y2-5-sh)                      # top stage
    for q in (l3,r3): st.line(*mix(q[1],q[2],0.5),*mix(q[0],q[3],0.5),W4)
    stage(xl+i3-c1*0.6,xr-i3+c1*0.6,y3-5,y3)                 # cap slab
    return y0

st.layer("pylon2")
pylon(848,895,968,86,600,big=False)
cx,sp,r=930,150,9
aw=[(cx-r,176),(cx-r,sp)]+[(cx-r*math.cos(math.pi*k/10),sp-r*math.sin(math.pi*k/10)) for k in range(11)]+[(cx+r,176)]
st.poly(aw,W3,True,occ=True); shade(st,aw,deep=True)

# ===================================================================== the deck girder and the approach viaduct
st.layer("hangers")
DT=((200,410),(1260,94)); DB=((200,438),(1260,176))  # the deck: top edge and soffit, as straight lines
def dt(x): return line_y(*DT,x)
def db(x): return line_y(*DB,x)
def dm(x): return dt(x)+(db(x)-dt(x))*0.5            # bottom of the side girder
for x in xs:                                         # hangers from the bottom chord to the deck
    yb=y_on(loi,x)
    if yb is None or yb>dt(x)-14: continue
    st.line(x-1.5,yb,x-1.5,dt(x)-10,W3); st.line(x+1.5,yb,x+1.5,dt(x)-10,W4)
st.layer("deck")
for x0,x1 in ((200,600),(780,1260)):
    side=[(x0,dt(x0)),(x1,dt(x1)),(x1,dm(x1)),(x0,dm(x0))]
    soff=[(x0,dm(x0)),(x1,dm(x1)),(x1,db(x1)),(x0,db(x0))]
    st.poly(side,W2,True,occ=True); st.poly(soff,W2,True,occ=True)
    st.line(x0,dt(x0)-12,x1,dt(x1)-14,W3)                                # the railing
    n=int((x1-x0)/9)
    for k in range(n+1):
        x=x0+(x1-x0)*k/n; st.line(x,dt(x),x,dt(x)-12-2*k/n,W4)
    n=int((x1-x0)/26)                                                    # Warren web of the side girder
    for k in range(n):
        a=x0+(x1-x0)*k/n; b=x0+(x1-x0)*(k+0.5)/n; c=x0+(x1-x0)*(k+1)/n
        st.line(a,dt(a)+2,b,dm(b)-2,W4); st.line(b,dm(b)-2,c,dt(c)+2,W4)
    for k in range(n+1):                                                 # cross girders under the deck
        a=x0+(x1-x0)*k/n; st.line(a,dm(a),a+(db(a)-dm(a))*0.5,db(a),W4)
    shade(st,soff,deep=True)

# ===================================================================== the bearing at the pylon foot
st.layer("bearing")
ab=[(548,470),(642,470),(642,630),(548,630)]                            # granite skewback
st.poly(ab,W1,True,occ=True)
st.poly(rect(542,462,648,472),W2,True,occ=True)
for y in range(488,630,18): st.line(548,y,642,y,W4)
for k,y in enumerate(range(472,622,18)):
    for xx in range(560+(k%2)*16,640,32): st.line(xx,y,xx,y+18,W4)
shade(st,[(610,472),(642,472),(642,630),(610,630)])
pin=(594,458); st.circle(*pin,9,W2); st.circle(*pin,3,W4); st.d.occ_circle(*st.T(*pin),9*st.S)
st.poly([(570,462),(618,462),(612,450),(576,450)],W2,True)              # bearing shoe under the pin

# ===================================================================== the near pylon (west)
st.layer("pylon")
y0=pylon(600,698,792,40,630)
# the big arched opening on the face toward us, with voussoirs, keystone and a balcony
cx,sp,r=746,226,22
ar=[(cx-r,262),(cx-r,sp)]+[(cx-r*math.cos(math.pi*k/12),sp-r*1.05*math.sin(math.pi*k/12)) for k in range(13)]+[(cx+r,262)]
st.poly(ar,W2,True,occ=True)
for k in range(13):
    a=math.pi*k/12; st.line(cx-r*math.cos(a),sp-r*1.05*math.sin(a),cx-(r+9)*math.cos(a),sp-(r+9)*1.05*math.sin(a),W4)
st.poly([(cx-(r+9)*math.cos(math.pi*k/12),sp-(r+9)*1.05*math.sin(math.pi*k/12)) for k in range(13)],W3)
st.poly([(cx-5,sp-r*1.05-11),(cx+5,sp-r*1.05-11),(cx+4,sp-r*1.05+2),(cx-4,sp-r*1.05+2)],W3,True,occ=True)
shade(st,ar,deep=True)
st.poly(rect(cx-r-8,262,cx+r+8,268),W2,True,occ=True)
for xx in range(int(cx-r-4),int(cx+r+6),5): st.line(xx,268,xx,280,W4)
st.poly(rect(cx-r-8,280,cx+r+8,285),W2,True,occ=True)
# the west face: a smaller arched window over a balcony, and slit windows lower down
cx,sp,r=640,218,13
aw=[(cx-r,252),(cx-r,sp)]+[(cx-r*math.cos(math.pi*k/10),sp-r*math.sin(math.pi*k/10)) for k in range(11)]+[(cx+r,252)]
st.poly(aw,W2,True,occ=True); shade(st,aw,deep=True)
st.poly([(cx-(r+5)*math.cos(math.pi*k/10),sp-(r+5)*math.sin(math.pi*k/10)) for k in range(11)],W3)
st.poly(rect(cx-r-6,252,cx+r+6,257),W2,True,occ=True)
for xx in range(int(cx-r-3),int(cx+r+5),4): st.line(xx,257,xx,268,W4)
st.poly(rect(cx-r-6,268,cx+r+6,272),W2,True,occ=True)
for x0 in (628,648):
    q=rect(x0,350,x0+8,410); st.poly(q,W3,True); shade(st,q,deep=True)
q=rect(735,120,743,160); st.poly(q,W3,True); shade(st,q,deep=True)

# ===================================================================== The Rocks: figs, sandstone wall, low brick wall
WX=1240                                                                 # the wall's plane (photo x at z = 1)
ZE=op.z_at(WX,985)                                                      # where the tall wall ends
ZL=op.z_at(WX,548)                                                      # the low wall runs on past the pylon
TOPN,COP=236,250                                                        # wall top (coping) at z = 1
LOWN=540                                                                # top of the low wall at z = 1
def wp(z,h): return op.P(WX,z,h)
st.layer("fig-limbs")                                                   # Moreton Bay figs behind the railing
def wall_top(x): return wp(op.z_at(WX,x),TOPN-40)[1]+8
A=(1050,wall_top(1050)); B=(1172,wall_top(1172))
limb(A,(1046,250),26,16,bend=4)
limb((1046,266),(992,238),12,5,bend=-8); limb((1046,264),(1106,232),12,5,bend=7); limb((1046,264),(1052,214),10,4,bend=-3)
limb((1046,270),(1016,262),6,3,bend=-3)
limb(B,(1170,196),20,13,bend=-4)
limb((1170,200),(1132,178),9,4,bend=6); limb((1170,198),(1212,168),9,4,bend=-6); limb((1170,202),(1232,206),7,3,bend=-4)
masses=((1052,208,50,30),(1205,160,44,26),(1140,176,46,28),(990,240,46,28),(1108,232,44,26),(1236,204,34,24))
for k,(cx_,cy_,rx,ry) in enumerate(masses):
    st.layer(f"fig{k}"); foliage(cx_,cy_,rx,ry,seed=40+k,leaf=6.5)
st.layer("lowwall")
lw=[wp(ZE,LOWN),wp(ZL,LOWN),wp(ZL,GN),wp(ZE,GN)]
st.poly(lw,W2,True,occ=True)
st.poly([wp(ZE,LOWN-14),wp(ZL,LOWN-14),wp(ZL,LOWN),wp(ZE,LOWN)],W3,True,occ=True)   # coping
bricks(st,[wp(ZE,LOWN),wp(ZL,LOWN),wp(ZL,GN),wp(ZE,GN)],14,22,near=lambda u,v:max(0,0.7-1.4*u) if (v>0.55 or u<0.12) else max(0,0.2-0.4*u),seed=7)
st.layer("wall")
wall=[wp(1,TOPN),wp(ZE,TOPN),wp(ZE,GN),wp(1,GN)]
st.poly(wall,W1,True,occ=True)
st.poly([wp(1,TOPN),wp(ZE,TOPN),wp(ZE,COP),wp(1,COP)],W2,True)          # coping
shade(st,[wp(1,COP),wp(ZE,COP),wp(ZE,COP+8),wp(1,COP+8)],deep=True)     # its shadow line
rr=random.Random(5)
rt=random.Random(9)                                                     # the added surface detail (own seed)
def tafoni(q):
    """Honeycomb weathering, typical of Sydney sandstone: a cluster of small hollows, each with its
    shadowed upper lip."""
    for _ in range(rt.randint(2,4)):
        c=quadpt(q,rt.uniform(0.2,0.8),rt.uniform(0.3,0.75)); r_=(q[3][1]-q[0][1])*rt.uniform(0.13,0.2)
        st.curve(f"M{c[0]-r_} {c[1]}Q{c[0]-r_} {c[1]-r_*0.9} {c[0]} {c[1]-r_*0.9}Q{c[0]+r_} {c[1]-r_*0.9} {c[0]+r_} {c[1]}Q{c[0]+r_*0.6} {c[1]+r_*0.7} {c[0]} {c[1]+r_*0.6}Q{c[0]-r_*0.7} {c[1]+r_*0.6} {c[0]-r_} {c[1]}",W4)
        st.curve(f"M{c[0]-r_*0.7} {c[1]-r_*0.3}Q{c[0]} {c[1]-r_*0.75} {c[0]+r_*0.7} {c[1]-r_*0.3}",W4)
def pickmarks(q):
    """The rows of slanting pick marks left by the convict masons who dressed the stone."""
    for v in (0.3,0.52,0.74):
        n=max(3,int(abs(q[1][0]-q[0][0])/7))
        for k in range(n):
            a=quadpt(q,(k+0.3)/n,v-0.07); b=quadpt(q,(k+0.75)/n,v+0.07); st.line(*a,*b,W4)
hs=[COP+8]                                                              # ashlar courses of uneven height
while hs[-1]<GN-20: hs.append(hs[-1]+rr.choice((30,34,38,44)))
hs[-1]=GN
for i in range(len(hs)-1):
    h0,h1=hs[i],hs[i+1]
    if i>0: st.line(*wp(1,h0),*wp(ZE,h0),W3 if i%3==0 else W4)
    z=1-rr.uniform(0,0.06); blk=[]
    while z<ZE:
        z1=min(ZE,z+rr.uniform(0.07,0.13)*z)
        blk.append((z,z1)); z=z1
    for a,b in blk:
        if a>1: st.line(*wp(a,h0),*wp(a,h1),W4)
        q=[wp(max(a,1),h0),wp(b,h0),wp(b,h1),wp(max(a,1),h1)]
        if rr.random()<0.2: shade(st,q)                                  # weathered, darker stones
        elif rr.random()<0.3:                                            # tooled face
            m0=mix(q[0],q[3],0.35); m1=mix(q[1],q[2],0.35)
            st.line(*mix(m0,m1,0.15),*mix(m0,m1,0.6),W4)
        elif i<len(hs)-2 and abs(q[1][0]-q[0][0])>22:
            k_=rt.random()
            if k_<0.15: pickmarks(q)
            elif k_<0.3: tafoni(q)
shade(st,[wp(1,hs[-2]),wp(ZE,hs[-2]),wp(ZE,GN),wp(1,GN)])               # damp at the foot
z=1.06                                                                  # coping stones, each with its joint
while z<ZE:
    st.line(*wp(z,TOPN),*wp(z,COP),W4); z*=1.09
hw_=hs[-3]+(hs[-2]-hs[-3])*0.55                                         # weep holes with stains below
for z in (1.12,1.45,1.9,2.5):
    if z>=ZE: break
    hq=[wp(z,hw_-6),wp(z*1.03,hw_-6),wp(z*1.03,hw_+6),wp(z,hw_+6)]
    st.poly(hq,W3,True); shade(st,hq,deep=True)
    for du in (0.3,0.75):
        a=quadpt(hq,du,1); b=wp(z*(1+0.03*du),hs[-2]+10)
        st.curve(f"M{a[0]} {a[1]}Q{a[0]+1.5} {(a[1]+b[1])/2} {b[0]} {b[1]}",W4)
st.layer("railing")
for k in range(36):                                                     # the iron railing along the top
    z=1+(ZE-1)*k/35; st.line(*wp(z,TOPN),*wp(z,TOPN-42),W4)
st.line(*wp(1,TOPN-42),*wp(ZE,TOPN-42),W3); st.line(*wp(1,TOPN-36),*wp(ZE,TOPN-36),W4)
for k in range(5):
    z=1+(ZE-1)*k/4; st.line(*wp(z,TOPN),*wp(z,TOPN-48),W3); st.circle(*wp(z,TOPN-50),2.2/z,W4)

# ===================================================================== the far end of the street
st.layer("far")
for x0,x1,h in ((372,410,566),(410,470,578),(470,520,570)):
    fy=op.P(x0,9,RD)[1]
    st.poly(rect(x0,h,x1,fy),W3,True,occ=True)
    for xx in range(int(x0+6),int(x1-4),10): st.poly(rect(xx,h+6,xx+5,h+13),W4,True)

# ===================================================================== the wharf hotel on the left
def lace(x0,x1,y,h,w=W4,n=None):
    """A cast-iron verandah frieze under a beam: a run of little arches with a bead between them."""
    n=n or max(2,int((x1-x0)/7)); d=""
    for k in range(n):
        a=x0+(x1-x0)*k/n; b=x0+(x1-x0)*(k+1)/n
        d+=f"M{a} {y}Q{(a+b)/2} {y+h*1.5} {b} {y}"
    st.curve(d,w); st.line(x0,y,x1,y,w)
def bracket(x,y,r,F):
    """A lace bracket in the corner between a verandah post and the beam (F: which side)."""
    st.curve(f"M{x} {y+r}Q{x} {y} {x+F*r} {y}",W4)
    st.curve(f"M{x} {y+r*0.55}Q{x+F*r*0.1} {y+r*0.1} {x+F*r*0.55} {y}",W4)
st.layer("shed")                                                         # a two-storey terrace house
sh=[(140,630),(140,452),(172,428),(204,452),(204,630)]
st.poly(sh,W2,True,occ=True)
st.poly([(136,454),(172,425),(208,454)],W3)                              # bargeboard
st.poly([(142,450),(172,431),(202,450)],W4)
st.line(172,425,172,416,W3); st.circle(172,414,1.8,W4)                   # finial
st.circle(172,443,5,W3); st.circle(172,443,2.5,W4)                       # round vent in the gable
st.poly(rect(184,404,194,432),W3,True,occ=True)                          # chimney behind the gable
st.poly(rect(182,400,196,405),W3,True)
for yv,yf in ((458,500),(506,560)):                                      # the two verandah storeys
    st.poly([(138,yv),(206,yv),(206,yv+4),(138,yv+4)],W3,True)          # verandah beam
    lace(140,204,yv+4,3)
    for x in (142,172,202):                                              # posts with lace brackets
        st.line(x,yv+4,x,yf,W3)
        if x>142: bracket(x,yv+4,5,-1)
        if x<202: bracket(x,yv+4,5,1)
st.poly(rect(140,486,204,500),W4,True)                                   # the upper balustrade, lace panels
for x0 in (142,172):
    for k in range(3):
        a=x0+3+k*9; st.line(a,488,a+7,498,W4); st.line(a+7,488,a,498,W4)
st.line(138,500,206,500,W3)
for x0 in (148,178):                                                     # French doors on the balcony
    q=rect(x0,466,x0+18,500); st.poly(q,W4,True); st.line(x0+9,466,x0+9,500,W4)
    shade(st,rect(x0,466,x0+18,470))
sash(st,rect(147,514,166,548),2,2,0.0,side="left",reveal=0.16,sill=True,lintel=False)   # ground floor window
dq=rect(178,572,196,630); st.poly(dq,W2,True)                            # front door with a fanlight
st.curve("M178 572Q187 562 196 572",W3)
for y0,y1 in ((578,598),(604,624)): st.poly(rect(181,y0,193,y1),W4,True)
st.line(191,600,191,603,W4)
st.poly(rect(174,626,200,630),W3,True)                                   # door step
sash(st,rect(147,576,166,614),2,2,0.0,side="left",reveal=0.16,sill=True,lintel=False)
st.line(140,566,204,566,W3)
st.layer("hotel")
HL,HR,HT,HB=204,430,392,630
st.poly(rect(HL,HT,HR,HB),W2,True,occ=True)
st.poly([(196,HT),(438,HT),(438,HT+8),(196,HT+8)],W2,True,occ=True)      # parapet coping
st.line(HL,HT+12,HR,HT+12,W4)                                            # moulding under it
st.poly([(280,HT),(298,370),(316,HT)],W2,True,occ=True)                 # the little central gable
st.circle(298,384,4,W4)
for fl in range(3):                                                      # three floors of verandahs
    yt=HT+18+fl*54; yb=yt+46
    st.line(HL,yt,HR,yt,W3)                                              # verandah beam
    lace(HL,HR,yt,2.6,n=int((HR-HL)/6))
    posts=list(range(HL+6,HR-2,36))
    for x in posts:                                                      # verandah posts with brackets
        st.line(x,yt,x,yb,W4)
        bracket(x,yt+2,5,1); bracket(x,yt+2,5,-1)
    for x in posts[:-1]:                                                 # louvred French doors behind
        q=rect(x+7,yt+9,x+29,yb-12); st.poly(q,W4,True); st.line(x+18,yt+9,x+18,yb-12,W4)
        for k in range(1,5): st.line(x+7,yt+9+(yb-yt-21)*k/5,x+29,yt+9+(yb-yt-21)*k/5,W4)
    st.line(HL,yb,HR,yb,W3); st.line(HL,yb+4,HR,yb+4,W4)                 # verandah floor
    st.line(HL,yb-12,HR,yb-12,W4)                                        # balustrade rail
    for x in range(HL+4,HR,5): st.line(x,yb-12,x,yb,W4)
yg=HT+18+3*54                                                            # the ground floor: shopfronts and the entrance
st.line(HL,yg,HR,yg,W3); st.line(HL,yg+5,HR,yg+5,W4)
for x0 in (210,246,336,372):
    g_=rect(x0,yg+12,x0+30,HB-8); st.poly(g_,W3,True)
    st.line(x0,yg+22,x0+30,yg+22,W4); st.line(x0+15,yg+22,x0+15,HB-8,W4)
    st.poly(rect(x0,HB-8,x0+30,HB),W4,True)                              # stall riser
    shade(st,rect(x0,yg+12,x0+30,yg+16))
st.poly(rect(284,584,336,590),W3,True,occ=True)                          # the entrance: canopy, doors, fanlight
dr=rect(290,594,330,HB); st.poly(dr,W2,True)
st.line(310,594,310,HB,W3)
for x0 in (293,313):
    st.poly(rect(x0,604,x0+14,622),W4,True)
st.poly(rect(290,590,330,594),W4,True)
for x in (306,314): st.line(x,608,x,614,W4)
shade(st,[(392,HT+8),(HR,HT+8),(HR,HB),(392,HB)])

def flag(x,base,top,kind,F=1,w=44,h=27,phase=0.0):
    """A flag flying from a pole: a gilt ball finial, the halyard down beside the pole to a cleat,
    and the cloth waving in two folds, with its design drawn as line work bent along the folds."""
    st.line(x,base,x,top,W3); st.circle(x,top-3,2.4,W3)
    st.line(x+1.6*F,top+1,x+1.6*F,base-26,W4); st.line(x+1.6*F,base-28,x+3.4*F,base-24,W4)   # halyard, cleat
    def P_(u,v):                                                         # cloth point: u along the fly, v down the hoist
        A=4.0*u+0.6; y_=top+1+v*h+A*math.sin(2*math.pi*(u*1.25)+phase)
        return (x+F*(u*w-1.5*u*u*w*0.08), y_-u*2.0)
    def path(pts): return "M"+"L".join(f"{p[0]:.2f} {p[1]:.2f}" for p in pts)
    us=[k/24 for k in range(25)]
    outline=[P_(u,0) for u in us]+[P_(1,v/6) for v in range(1,7)]+[P_(u,1) for u in reversed(us)]
    st.occ(outline)
    st.curve(path(outline)+"Z",W3)
    for k in range(-2,3):                                                # the folds: a crease and a shadow
        u0=((math.pi/2-phase)/(2*math.pi)+k)/1.25                        # where the cloth dips lowest
        if not 0.12<u0<0.9: continue
        st.curve(path([P_(u0-0.02+0.03*v/6,0.08+v*0.09) for v in range(7)]),W4)
        shade(st,[P_(u0,0.02),P_(u0+0.11,0.02),P_(u0+0.11,0.98),P_(u0,0.98)])
    if kind=="aus":                                                      # Union Jack canton, the stars
        c=lambda u,v: P_(u*0.5,v*0.5)
        st.curve(path([c(u/8,0.5) for u in range(9)]),W3); st.curve(path([c(0.5,v/8) for v in range(9)]),W3)
        st.curve(path([c(u/8,u/8) for u in range(9)]),W4); st.curve(path([c(u/8,1-u/8) for u in range(9)]),W4)
        st.curve(path([c(1,v/8) for v in range(9)]),W4); st.curve(path([c(u/8,1) for u in range(9)]),W4)
        def star(u,v,r):
            cx_,cy_=P_(u,v)
            for k in range(7 if r>1.4 else 5):
                a=math.pi/2+k*2*math.pi/(7 if r>1.4 else 5); st.line(cx_,cy_,cx_+r*math.cos(a),cy_-r*math.sin(a),W4)
        star(0.25,0.76,2.2)                                              # Commonwealth Star
        for u,v in ((0.75,0.2),(0.62,0.48),(0.88,0.42),(0.75,0.82),(0.8,0.58)): star(u,v,1.3)   # Southern Cross
    else:                                                                # a flag halved, with a disc in the middle
        st.curve(path([P_(u/12,0.5) for u in range(13)]),W3)
        cx_,cy_=P_(0.5,0.5); st.circle(cx_,cy_,h*0.2,W3)
    st.line(x,top+h+2,x,base,W3)
for i,(x,base,top,kind,ph) in enumerate(((172,416,318,"aus",0.4),(250,HT,292,"aus",1.3),(410,HT,312,"half",2.2))):
    st.layer(f"flag{i}"); flag(x,base,top,kind,phase=ph)

# ===================================================================== the gum tree in front of the hotel
st.layer("tree-trunk")                                                  # a gum tree: pale trunk, open crown
tb=(352,630)
limb(tb,(350,560),11,8,bend=-2)
limb((350,564),(318,518),7,3.5,bend=-4); limb((352,562),(388,512),7,3.5,bend=5); limb((350,562),(354,490),6,3,bend=-2)
for y in (590,606): st.curve(f"M{tb[0]-4} {y}Q{tb[0]} {y+3} {tb[0]+4} {y-1}",W4)   # peeling bark
st.poly(rect(336,628,368,632),W3,True)                                   # tree grate
for k,(cx_,cy_,rx,ry) in enumerate(((314,508,28,18),(392,502,30,19),(352,482,34,20),(336,528,20,12),(372,526,22,12))):
    st.layer(f"crown{k}"); foliage(cx_,cy_,rx,ry,seed=60+k,leaf=5)

# ===================================================================== the street
st.layer("street")
def g(xn,z,h=None): return op.P(xn,z,GN if h is None else h)
KR,KL=980,170                                                         # kerb lines (photo x at z = 1)
Z0,Z1=0.55,9
st.line(*g(KR,Z0),*g(KR,Z1),W2); st.line(*g(KR,Z0,RD),*g(KR,Z1,RD),W3)  # right kerb, its face
st.line(*g(KL,Z0),*g(KL,Z1),W2); st.line(*g(KL,Z0,RD),*g(KL,Z1,RD),W3)
for xn in (1060,1140): st.line(*g(xn,Z0),*g(xn,ZE),W4)                 # footpath flags along the wall
z=0.58
while z<ZE:
    st.line(*g(KR,z),*g(WX,z),W4); z*=1.11
z=0.6
while z<3.6:                                                           # the paved quay on the left
    st.line(*g(KL,z),*g(-400,z),W4); z*=1.12
for k in range(14):                                                    # dashed centre line
    za=0.9*1.2**k; zb=za*1.1
    if zb>Z1: break
    a,b=g(575,za,RD),g(575,zb,RD); st.line(*a,*b,W3)
for xn in (KR-30,KL+30): st.line(*g(xn,Z0,RD),*g(xn,Z1,RD),W4)       # edge lines
xn=KL+50                                                               # a zebra crossing near the corner
while xn+40<KR-40:
    st.poly([g(xn,0.74,RD),g(xn+40,0.74,RD),g(xn+40,0.84,RD),g(xn,0.84,RD)],W3,True); xn+=80
for z in (0.9,1.6):                                                    # drain grates in the gutters
    q=[g(KR-4,z,RD),g(KR-4,z*1.06,RD),g(KR-40,z*1.06,RD),g(KR-40,z,RD)]
    st.poly(q,W4,True)
    for u in (0.33,0.66): st.line(*mix(q[0],q[3],u),*mix(q[1],q[2],u),W4)

# ===================================================================== the café terrace on the quay
# Earlier versions had four market umbrellas standing in a row, two of them out on the road. Now the
# terrace keeps to the quay in front of the hotel: two umbrellas over tables side by side, potted
# palms either side of the hotel entrance, and a bench and a bin along the kerb.
def M(z): return 59/z                                                    # one metre at depth z
def yz(z): return VP[1]+(GN-VP[1])/z                                     # footpath level at depth z
def cafe_chair(x,yb,m,F):
    """A café chair side-on, facing F: legs, seat, a slatted back."""
    seat=yb-0.45*m
    st.line(x-F*0.2*m,yb,x-F*0.18*m,seat,W4); st.line(x+F*0.2*m,yb,x+F*0.18*m,seat,W4)
    st.line(x-F*0.22*m,seat,x+F*0.22*m,seat,W3)
    st.line(x-F*0.2*m,seat,x-F*0.24*m,seat-0.42*m,W3)
    st.line(x-F*0.21*m,seat-0.18*m,x-F*0.23*m,seat-0.3*m,W4)
def market_umbrella(x,z):
    """A white market umbrella over a round table with two chairs. Its canopy is just above eye
    level, so it shows as a shallow cone over the underside: the ribs fan out from the hub to the
    hem, the far edge of the hem shows through, and a scalloped valance hangs on the near edge."""
    m=M(z); yb=yz(z); big=z<2.6
    hub=(x,yb-2.12*m); apex=(x,yb-2.62*m); hy=yb-2.2*m; w=1.35*m; ry=0.12*m
    tt=yb-0.74*m                                                         # the table
    for F in (1,-1): cafe_chair(x-F*0.62*m,yb,m,F)
    st.d.path(f"M{f(st.T(x-0.42*m,tt)[0])} {f(st.T(x,tt)[1])}a{f(0.42*m*st.S)} {f(0.07*m*st.S)} 0 1 0 {f(0.84*m*st.S)} 0a{f(0.42*m*st.S)} {f(0.07*m*st.S)} 0 1 0 {f(-0.84*m*st.S)} 0",W3)
    st.line(x,tt+0.07*m,x,yb,W3); st.line(x-0.22*m,yb,x+0.22*m,yb,W3)
    st.line(x,hub[1],x,tt,W3)                                            # pole
    n=16; front=[(x+w*math.cos(math.pi*k/n),hy+ry*math.sin(math.pi*k/n)) for k in range(n+1)]
    back=[(x-w*math.cos(math.pi*k/n),hy-ry*math.sin(math.pi*k/n)) for k in range(n+1)]
    sil=[apex,(x-w,hy)]+front[::-1]+[(x+w,hy)]
    val=[]                                                               # the valance below the near hem
    for k in range(n+1): p=front[n-k]; val.append((p[0],p[1]+0.16*m))
    st.occ([apex,(x-w,hy)]+front[::-1][1:]+[(x+w,hy)])
    st.occ([(x-w,hy)]+front[::-1]+[(x+w,hy+0.16*m)]+val[::-1]+[(x-w,hy+0.16*m)])
    st.poly([(x-w,hy),apex,(x+w,hy)],W2)                                # the cone's silhouette
    st.poly(back,W4)                                                     # far edge of the hem
    st.poly(front,W2)                                                    # near edge of the hem
    for k in range(1,8):                                                 # ribs under the canopy
        a=math.pi*k/8; st.line(*hub,x+w*math.cos(a),hy+ry*math.sin(a),W4)
    shade(st,[(x-w,hy)]+back[::-1][1:-1]+[(x+w,hy)]+front[1:-1])        # the underside is in shadow
    d=f"M{front[n][0]} {front[n][1]}"
    for k in range(n):                                                   # valance scallops
        a=front[n-k]; b=front[n-k-1]
        d+=f"L{a[0]} {a[1]+0.12*m}Q{(a[0]+b[0])/2} {(a[1]+b[1])/2+0.22*m} {b[0]} {b[1]+0.12*m}"
    st.curve(d+f"L{front[0][0]} {front[0][1]}",W3 if big else W4)
    st.line(*apex,apex[0],apex[1]-0.12*m,W3); st.circle(apex[0],apex[1]-0.16*m,0.05*m,W4)   # finial
for i,(x,z) in enumerate(((258,2.8),(188,2.8))):
    st.layer(f"umb{i}"); market_umbrella(x,z)
def palm(x,z,seed):
    """A potted cabbage-tree palm: a tapered terracotta pot with a rim, a short ringed trunk and a
    rosette of arching fronds with leaflets."""
    m=M(z); yb=yz(z); r=random.Random(seed)
    pot=[(x-0.32*m,yb-0.62*m),(x+0.32*m,yb-0.62*m),(x+0.24*m,yb),(x-0.24*m,yb)]
    rim=[(x-0.36*m,yb-0.72*m),(x+0.36*m,yb-0.72*m),(x+0.36*m,yb-0.62*m),(x-0.36*m,yb-0.62*m)]
    tr=[(x-0.06*m,yb-0.72*m),(x+0.06*m,yb-0.72*m),(x+0.045*m,yb-1.5*m),(x-0.045*m,yb-1.5*m)]
    cr=(x,yb-1.52*m)
    fr=[]
    for k in range(9):
        a=math.radians(-168+k*19.5+r.uniform(-5,5)); L=(0.9+r.uniform(-0.1,0.12))*m
        c_=math.cos(a); up=-math.sin(a)                                   # up>0 for the fronds that rise
        ctl=(cr[0]+L*0.5*c_,cr[1]-L*(0.55*up+0.25))
        tip=(cr[0]+L*0.95*c_,cr[1]-L*(0.35*up-0.2)+L*0.45*abs(c_))
        fr.append((ctl,tip))
    for p_ in (pot,rim,tr): st.occ(p_)
    st.occ([(cr[0]-0.12*m,cr[1]+0.05*m),(cr[0],cr[1]-0.2*m),(cr[0]+0.12*m,cr[1]+0.05*m)])
    st.poly(pot,W2,True); st.poly(rim,W2,True); shade(st,[(x+0.06*m,yb-0.62*m),(x+0.32*m,yb-0.62*m),(x+0.24*m,yb),(x+0.04*m,yb)])
    st.poly(tr,W3,True)
    for k in range(1,5): yk=yb-0.72*m-k*0.16*m; st.line(x-0.05*m,yk,x+0.05*m,yk,W4)
    for ctl,tip in fr:
        st.curve(f"M{cr[0]} {cr[1]}Q{ctl[0]} {ctl[1]} {tip[0]} {tip[1]}",W3)
        for t in (0.45,0.65,0.85):                                       # leaflets hanging from the rib
            u=1-t; px=u*u*cr[0]+2*u*t*ctl[0]+t*t*tip[0]; py=u*u*cr[1]+2*u*t*ctl[1]+t*t*tip[1]
            ln=0.2*m*(1-t*0.5)
            for sgn in (-1,1): st.line(px,py,px+sgn*0.05*m+(tip[0]-cr[0])*0.06,py+ln,W4)
def bench(x0,z):
    """A park bench parallel to the kerb, seen from the front: cast-iron ends, three seat slats and
    two back slats."""
    m=M(z); yb=yz(z); x1=x0+1.8*m; seat=yb-0.45*m
    out=[(x0,yb),(x0,seat-0.42*m),(x1,seat-0.42*m),(x1,yb)]; st.occ(out)
    for xe in (x0+0.08*m,x1-0.08*m):                                     # cast-iron ends
        st.line(xe,yb,xe,seat-0.42*m,W2)
        st.curve(f"M{xe-0.07*m} {yb}Q{xe} {yb-0.12*m} {xe+0.07*m} {yb}",W3)
        st.circle(xe,seat-0.2*m,0.035*m,W4)
    for k in range(3): yk=seat+k*0.035*m; st.line(x0,yk,x1,yk,W3 if k==0 else W4)
    for yk in (seat-0.22*m,seat-0.36*m): st.line(x0,yk,x1,yk,W3); st.line(x0,yk+0.05*m,x1,yk+0.05*m,W4)
def bin_(x,z):
    """A street bin: a slatted drum with a domed lid."""
    m=M(z); yb=yz(z); r_=0.24*m; ht=0.9*m
    q=[(x-r_,yb-ht),(x+r_,yb-ht),(x+r_,yb),(x-r_,yb)]; st.occ(q+[(x,yb-ht-0.14*m)])
    st.poly(q,W2,True)
    st.curve(f"M{x-r_-0.03*m} {yb-ht}Q{x} {yb-ht-0.22*m} {x+r_+0.03*m} {yb-ht}Z",W2)
    for u in (-0.6,-0.2,0.2,0.6): st.line(x+u*r_,yb-ht+0.1*m,x+u*r_,yb-0.06*m,W4)
    st.poly(rect(x-0.08*m,yb-ht+0.14*m,x+0.08*m,yb-ht+0.2*m),W4,True)    # the slot
    shade(st,[(x+0.3*r_,yb-ht),(x+r_,yb-ht),(x+r_,yb),(x+0.3*r_,yb)])
for i,x in enumerate((284,334)): st.layer(f"palm{i}"); palm(x,3.25,seed=3+i)
st.layer("bench"); bench(146,1.42)
st.layer("bin"); bin_(232,1.42)

# ===================================================================== street lamps on the right footpath
def lamp(z,xn=1010):
    """A tall Sydney street lamp: a tapered pole on a plinth, one long arm curving out over the road
    and a flat luminaire."""
    b=g(xn,z); s=1/z; top=b[1]-430*s
    st.poly([(b[0]-6*s,b[1]),(b[0]+6*s,b[1]),(b[0]+3.5*s,top),(b[0]-3.5*s,top)],W2,True,occ=True)
    st.poly(rect(b[0]-10*s,b[1]-46*s,b[0]+10*s,b[1]),W2,True,occ=True)
    st.line(b[0]-10*s,b[1]-40*s,b[0]+10*s,b[1]-40*s,W4)
    ax=b[0]-150*s
    st.curve(f"M{b[0]} {top+30*s}Q{b[0]} {top-8*s} {b[0]-40*s} {top-12*s}L{ax} {top-14*s}",W2)
    lum=[(ax-34*s,top-16*s),(ax+4*s,top-15*s),(ax,top-6*s),(ax-30*s,top-7*s)]
    st.poly(lum,W2,True,occ=True); st.line(ax-28*s,top-4*s,ax-2*s,top-3.5*s,W3)
for i,z in enumerate((2.2,1.25)):
    st.layer(f"lamp{i}"); lamp(z)

save(st,"sydney")
