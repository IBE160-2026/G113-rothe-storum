# Reference photo: File:Evening view - Kagurazaka, Tokyo - DSC04447.jpg by Daderot (CC0), https://commons.wikimedia.org/wiki/File:Evening_view_-_Kagurazaka,_Tokyo_-_DSC04447.jpg
# A stone-paved Kagurazaka lane climbing toward a shrine, old and new Tokyo together: two-storey
# wooden shophouses that step up the slope (tiled pent eaves and roofs, noren curtains, lattice fronts,
# paper lanterns, vertical signboards), and newer buildings between them (a convenience store, flats
# with balconies, laundry poles and a futon over the rail, a three-storey shop with an awning and
# air-conditioners); two utility poles with their full wiring (cross-arms with insulators, a low-
# voltage rack, a telecom cable bundle, a transformer, an LED street lamp, a service drop to each
# house); a drinks vending machine with a recycling bin, potted plants, a parked bicycle; at the top
# a flight of stone steps, a torii and the shrine hall among cedars, with Tokyo Skytree far beyond.
# The photo gave the lane, the paving, the poles and the evening mood; the street is laid out freely
# in one-point perspective and drawn as an ink illustration after the approved recipe. People, cars
# and all lettering are left out; signboards and fascias carry abstract strokes or nothing.
from streetlib import *
import random, math
st=Street(1280,x0=-80,x1=1360,y0=-110,top=0)
VP=(640,648); op=OnePoint(st,VP)
K=0.56                            # depth compression: a natural lens instead of a very wide one
G=920; M=170                      # datum ground height at the picture plane, photo px per metre at z = 1
ZM=0.25                           # depth (z) per metre
XL,XR=-80,1360                    # the two building lines
ZE=7.0                            # the foot of the shrine steps
GR=0.12                           # the lane climbs 12 % away from the viewer
def zz(z): return 1+(z-1)*K
def Q(x,z,m): return op.P(x,zz(z),G-m*M)          # photo px: plane x, depth z, m metres above the datum
def Yg(z): return GR*(z-1)/ZM                     # the ground's height at depth z
def px(m,z): return m*M/zz(z)*st.S                # m metres at depth z, in canvas px
def side_q(x,z0,z1,m0,m1): return [Q(x,z0,m0),Q(x,z1,m0),Q(x,z1,m1),Q(x,z0,m1)]
def front_q(x0,x1,z,m0,m1): return [Q(x0,z,m0),Q(x1,z,m0),Q(x1,z,m1),Q(x0,z,m1)]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def ell(cx,cy,rx,ry,w=W3):
    k=0.5523
    st.curve(f"M{cx-rx} {cy}C{cx-rx} {cy-ry*k} {cx-rx*k} {cy-ry} {cx} {cy-ry}C{cx+rx*k} {cy-ry} {cx+rx} {cy-ry*k} {cx+rx} {cy}"
             f"C{cx+rx} {cy+ry*k} {cx+rx*k} {cy+ry} {cx} {cy+ry}C{cx-rx*k} {cy+ry} {cx-rx} {cy+ry*k} {cx-rx} {cy}Z",w)
def ell_pts(cx,cy,rx,ry,n=20): return [(cx+rx*math.cos(2*math.pi*k/n),cy+ry*math.sin(2*math.pi*k/n)) for k in range(n)]
def foliage(cx,cy,rx,ry,seed,leaf=7,tufts=True):
    """A mass of foliage: small leafy scallops round a lumpy oval, leaf tufts on the lit upper left and
    a 45-degree hatch on the shaded lower right."""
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
def zsteps(x,z0,z1,m,gap):
    """Depths from z0 to z1 whose points on plane x at height m lie about gap canvas px apart."""
    out=[]; z=z0
    while z<z1:
        out.append(z); dz=0.01
        while math.dist(Q(x,z,m),Q(x,z+dz,m))*st.S<gap and dz<2: dz*=1.2
        z+=dz
    return out

# ===================================================================== sky
st.back()
bird(560,150,1.5); bird(600,178,1.0); bird(735,120,1.2)

# ===================================================================== the stone paving (first, so the walls hide it)
ZN=0.62
stones(st,Q(XL,ZN,Yg(ZN)),Q(XR,ZN,Yg(ZN)),Q(XL,ZE,Yg(ZE)),Q(XR,ZE,Yg(ZE)),rows=30,per_row=22,seed=4,min_h=1.5)
st.layer("gutters")                                                          # concrete gutters with iron grates
for X,dn in ((XL,1),(XR,-1)):
    a,b=X,X+dn*0.42*M
    st.poly([Q(a,ZN,Yg(ZN)),Q(a,ZE,Yg(ZE)),Q(b,ZE,Yg(ZE)),Q(b,ZN,Yg(ZN))],W3,True,occ=True)
    z=ZN
    while z<ZE-0.1:
        z1=min(ZE,z+0.22)
        if px(1,z)>6:
            gq=[Q(a+dn*0.08*M,z+0.02,Yg(z+0.02)),Q(a+dn*0.08*M,z1-0.02,Yg(z1-0.02)),Q(b-dn*0.08*M,z1-0.02,Yg(z1-0.02)),Q(b-dn*0.08*M,z+0.02,Yg(z+0.02))]
            st.poly(gq,W4,True)
            for k in range(1,6): st.line(*mix(gq[0],gq[3],k/6),*mix(gq[1],gq[2],k/6),W4)
        else:
            st.line(*Q(a,z1,Yg(z1)),*Q(b,z1,Yg(z1)),W4)
        z=z1+0.08

# ===================================================================== the shrine at the top of the steps
NS=7; RISE=0.17; TREAD=0.34*ZM
ZL=ZE+NS*TREAD; ML=Yg(ZE)+NS*RISE                                             # the landing
def sugi(x,z,m,h,w,seed):
    """A tall Japanese cedar (sugi): a straight trunk and a narrow spire of layered, saw-edged foliage
    shaded on the right."""
    r=random.Random(seed); base=Q(x,z,m); tip=Q(x,z,m+h); s=M/zz(z)
    st.poly([Q(x-0.12*M,z,m),Q(x+0.12*M,z,m),Q(x+0.08*M,z,m+h*0.4),Q(x-0.08*M,z,m+h*0.4)],W3,True,occ=True)
    n=11; L=[]; R=[]
    for k in range(n+1):
        t=k/n; y=base[1]+(tip[1]-base[1])*(0.14+0.86*t); hw=w*s*(1-t)**0.9*(1 if k%2==0 else 0.72)
        L.append((base[0]-hw*r.uniform(0.9,1.1),y)); R.append((base[0]+hw*r.uniform(0.9,1.1),y))
    pts=L+[tip]+R[::-1]
    st.poly(pts,W2,True,occ=True)
    shade(st,[(base[0]+w*s*0.08,L[0][1])]+[(p[0],p[1]) for p in R]+[tip])
    for k in range(2,n,2): st.line(L[k][0]+3,L[k][1],L[k][0]+(R[k][0]-L[k][0])*0.35,L[k][1]+6,W4)
for k,(x,z,h,w) in enumerate(((-150,ZL+5.0,19.0,2.0),(-520,ZL+4.0,15.5,1.8))):
    st.layer(f"sugi{k}"); sugi(x,z,ML,h,w,50+k)
zh=ZL+3.4; hx0,hx1=480,800
st.layer("tsuiji")                                                           # tile-capped walls either side of the hall
for x0,x1 in ((XL-600,hx0),(hx1,XR+600)):
    zw=zh+0.1; w_=front_q(x0,x1,zw,ML+2.1,ML); st.poly(w_,W2,True,occ=True)
    st.poly([Q(x0-30,zw,ML+2.1),Q(x1+30,zw,ML+2.1),Q(x1+10,zw,ML+2.4),Q(x0-10,zw,ML+2.4)],W2,True,occ=True)
    shade(st,front_q(x0,x1,zw,ML+2.1,ML+1.9))
    for k in range(1,3): st.line(*Q(x0,zw,ML+0.7*k),*Q(x1,zw,ML+0.7*k),W4)
st.layer("hall")                                                             # the shrine hall (haiden)
st.poly(front_q(hx0-60,hx1+60,zh,ML+0.45,ML),W2,True,occ=True)              # the stone platform
st.poly(front_q(hx0,hx1,zh,ML+2.45,ML+0.45),W2,True,occ=True)
for u in (0.0,0.25,0.5,0.75,1.0):
    x=hx0+(hx1-hx0)*u; st.poly(front_q(x-12,x+12,zh,ML+2.45,ML+0.45),W3,True)
for u0,u1 in ((0.04,0.21),(0.29,0.46),(0.54,0.71),(0.79,0.96)):            # lattice doors
    q=front_q(hx0+(hx1-hx0)*u0,hx0+(hx1-hx0)*u1,zh,ML+2.1,ML+0.55); st.poly(q,W4,True)
    for k in range(1,4): st.line(*mix(q[0],q[1],k/4),*mix(q[3],q[2],k/4),W4)
shade(st,front_q(hx0,hx1,zh,ML+2.45,ML+2.15),deep=True)
# the roof: a broad tiled hip sweeping up at the corners, the ridge with its end tiles
ea=ML+2.75; ri=ML+3.85; o=180
p0=Q(hx0-o,zh,ea+0.35); p1=Q(hx0-o+110,zh,ea); p2=Q(hx1+o-110,zh,ea); p3=Q(hx1+o,zh,ea+0.35)
q0=Q(hx0+40,zh,ri); q1=Q(hx1-40,zh,ri)
st.curve(f"M{p0[0]} {p0[1]}Q{p1[0]-30} {p1[1]+2} {p1[0]} {p1[1]}L{p2[0]} {p2[1]}Q{p2[0]+30} {p2[1]+2} {p3[0]} {p3[1]}L{q1[0]} {q1[1]}L{q0[0]} {q0[1]}Z",W2)
st.occ([p0,p1,p2,p3,q1,q0])
fa=[p1,p2,Q(hx1+o-110,zh,ea-0.16),Q(hx0-o+110,zh,ea-0.16)]; st.poly(fa,W3,True,occ=True)
for k in range(1,12):
    u=k/12; st.line(*mix(p1,p2,u),*mix(q0,q1,u),W4)
st.poly([Q(hx0+30,zh,ri+0.22),Q(hx1-30,zh,ri+0.22),q1,q0],W2,True,occ=True)
for x in (hx0+30,hx1-30): st.poly(front_q(x-20,x+20,zh,ri+0.42,ri),W3,True,occ=True)
st.layer("landing")                                                          # the landing and the steps
for k in range(NS-1,-1,-1):
    z=ZE+k*TREAD; m0=Yg(ZE)+k*RISE
    st.poly(front_q(XL,XR,z,m0+RISE,m0),W3,True,occ=True)
shade(st,front_q(XL,XR,ZE,Yg(ZE)+RISE*0.4,Yg(ZE)))

# ===================================================================== the houses
def slats(x,za,zb,m0,m1,n,w=W4):
    for k in range(1,n):
        z=za+(zb-za)*k/n; st.line(*Q(x,z,m0),*Q(x,z,m1),w)

def lantern(x,z,mt,big=True):
    """A paper lantern (chochin) hung on a cord from the eave above it: caps, a ribbed body and a
    tassel; shaded on the right."""
    s=M/zz(z); cx,cy=Q(x,z,mt-0.62)
    rx,ry=0.21*s,0.3*s
    top=Q(x,z,mt); st.line(*top,cx,cy-ry-0.07*s,W4)
    cap=[(cx-rx*0.55,cy-ry-0.07*s),(cx+rx*0.55,cy-ry-0.07*s),(cx+rx*0.55,cy-ry*0.92),(cx-rx*0.55,cy-ry*0.92)]
    st.poly(cap,W3,True,occ=True)
    ell(cx,cy,rx,ry,W2 if big else W3); st.occ(ell_pts(cx,cy,rx,ry))
    bot=[(cx-rx*0.55,cy+ry*0.92),(cx+rx*0.55,cy+ry*0.92),(cx+rx*0.55,cy+ry+0.07*s),(cx-rx*0.55,cy+ry+0.07*s)]
    st.poly(bot,W3,True,occ=True)
    nr=5 if big else 3
    for k in range(1,nr):
        v=-1+2*k/nr; hw=rx*math.sqrt(1-v*v); y=cy+ry*v
        st.curve(f"M{cx-hw} {y}Q{cx} {y+ry*0.12} {cx+hw} {y}",W4)
    shade(st,[(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in [math.radians(t) for t in range(-70,80,10)]]+[(cx+rx*0.5,cy+ry*0.6),(cx+rx*0.5,cy-ry*0.6)])
    st.line(cx,cy+ry+0.07*s,cx,cy+ry+0.2*s,W4)

def vsign(X,dn,z,m0,m1,marks=4,w_m=0.5):
    """A vertical signboard on two iron brackets, standing out from the wall square to the street;
    abstract brush strokes only, no lettering. The board's thin edge shows its depth."""
    a=X+dn*0.12*M; b=X+dn*(0.12+w_m)*M
    for m in (m0-0.12,m1+0.12): st.line(*Q(X,z,m),*Q(a,z,m),W3)
    ed=[Q(b,z,m0),Q(b,z+0.012,m0),Q(b,z+0.012,m1),Q(b,z,m1)]
    st.poly(ed,W3,True,occ=True); shade(st,ed,deep=True)
    fq=front_q(min(a,b),max(a,b),z,m0,m1); st.poly(fq,W2,True,occ=True)
    st.poly(front_q(min(a,b)+0.06*M,max(a,b)-0.06*M,z,m0-0.06,m1+0.06),W4,True)
    if px(w_m,z)<7: return
    r=random.Random(int(z*100))
    c=(a+b)/2; ww=w_m*M*0.24; s=M/zz(z)
    mc=Q(c,z,m0-0.22); st.circle(*mc,0.1*s,W3)                               # a round house mark at the top
    n=6; top=m0-0.42; h=(top-(m1+0.15))/n
    for k in range(n):                                                         # wavy brush dashes, no lettering
        mm=top-h*(k+0.5); L=ww*r.uniform(0.55,1.0)
        p=Q(c-L,z,mm+0.02); q=Q(c+L,z,mm-0.02); m1_=Q(c-L*0.3,z,mm+0.07); m2_=Q(c+L*0.3,z,mm-0.07)
        st.curve(f"M{p[0]} {p[1]}C{m1_[0]} {m1_[1]} {m2_[0]} {m2_[1]} {q[0]} {q[1]}",W3)

def house(name,X,dn,z0,z1,seed,door=(0.3,0.62),noren=True,lanterns=(),sign=None,upper="lattice"):
    """A two-storey wooden shophouse on the slope: a stone plinth that grows toward the foot of the
    hill, posts, a lattice front with a doorway hung with a noren, a tiled pent eave, the upper floor's
    windows, the deep main eave and a tiled roof with its verge on the downhill end."""
    b=Yg(z1)+0.08; g1=b+2.9; g2=g1+2.45
    out=lambda m: X+dn*m*M
    st.layer(name)
    st.poly([Q(X,z0,g2),Q(X,z1,g2),Q(X,z1,Yg(z1)),Q(X,z0,Yg(z0))],W2,True,occ=True)
    st.poly([Q(X,z0,b),Q(X,z1,b),Q(X,z1,Yg(z1)),Q(X,z0,Yg(z0))],W3,True)    # the stone plinth
    nj=int((z1-z0)/0.22)+1
    for k in range(1,nj): z=z0+(z1-z0)*k/nj; st.line(*Q(X,z,b),*Q(X,z,Yg(z)),W4)
    for z in (z0+0.02,z1-0.02): st.poly(side_q(X,z-0.02,z+0.02,g2,b),W3,True)     # corner posts
    d0=z0+(z1-z0)*door[0]; d1=z0+(z1-z0)*door[1]
    for a,c in ((z0+0.05,d0-0.03),(d1+0.03,z1-0.05)):                         # lattice fronts
        if c-a<0.08: continue
        lq=side_q(X,a,c,g1-0.35,b+0.15); st.poly(lq,W3,True)
        n=max(2,int(math.dist(lq[0],lq[1])*st.S/2.2)); slats(X,a,c,g1-0.35,b+0.15,n)
        st.line(*Q(X,a,g1-0.85),*Q(X,c,g1-0.85),W4)
        st.poly(side_q(X,a,c,b+0.15,b+0.05),W4,True)
    st.poly(side_q(X,d0,d1,g1-0.25,b),W2,True)                                 # the doorway
    if noren:
        nb=g1-1.45; n=3 if px(1,z0)>12 else 2
        shade(st,side_q(X,d0,d1,nb,b),deep=True)
        st.poly(side_q(X,d0,d1,b+0.04,b),W3,True)
        st.line(*Q(X,d0-0.02,g1-0.28),*Q(X,d1+0.02,g1-0.28),W2)               # the rod
        gap=0.02
        for k in range(n):
            a=d0+(d1-d0)*k/n+(gap if k else 0.004); c=d0+(d1-d0)*(k+1)/n-(gap if k<n-1 else 0.004)
            pq=side_q(X,a,c,g1-0.3,nb); m_=mix(pq[3],pq[2],0.5)
            st.curve(f"M{pq[0][0]} {pq[0][1]}L{pq[1][0]} {pq[1][1]}L{pq[2][0]} {pq[2][1]}Q{m_[0]} {m_[1]+3} {pq[3][0]} {pq[3][1]}Z",W3)
            st.line(*Q(X,a,g1-0.42),*Q(X,c,g1-0.42),W4)
        if px(1,z0)>8:                                                         # a mon on the curtain, no lettering
            zc=(d0+d1)/2; mc=(g1-0.42+nb)/2; rr=0.24
            st.poly([Q(X,zc+rr*ZM*math.cos(t*math.pi/10),mc+rr*math.sin(t*math.pi/10)) for t in range(20)],W3,True)
    else:                                                                      # a sliding lattice door
        dq=side_q(X,d0+0.02,d1-0.02,g1-0.32,b+0.04); st.poly(dq,W3,True)
        slats(X,d0+0.02,d1-0.02,g1-0.32,b+0.04,max(2,int(math.dist(dq[0],dq[1])*st.S/2.4)))
        st.line(*Q(X,d0+0.02,g1-1.5),*Q(X,d1-0.02,g1-1.5),W4)
    nw=max(1,int((z1-z0)/0.55))                                                # upper floor
    for j in range(nw):
        a=z0+(z1-z0)*(j+0.16)/nw; c=z0+(z1-z0)*(j+0.84)/nw
        q=side_q(X,a,c,g2-0.55,g1+0.55); st.poly(q,W2,True)
        st.poly(side_q(X,a+0.01,c-0.01,g2-0.62,g1+0.6),W4,True)
        if upper=="lattice":
            n=max(2,int(math.dist(q[0],q[1])*st.S/2.4)); slats(X,a,c,g2-0.62,g1+0.6,n)
            st.line(*Q(X,a,g1+1.05),*Q(X,c,g1+1.05),W4)
        else:                                                                 # sliding shoji panes and a rail
            for k in (1,2,3): st.line(*Q(X,a+(c-a)*k/4,g2-0.62),*Q(X,a+(c-a)*k/4,g1+0.6),W4)
            for v in (0.33,0.66): st.line(*mix(q[0],q[3],v),*mix(q[1],q[2],v),W4)
            st.poly(side_q(X,a-0.02,c+0.02,g1+0.95,g1+0.88),W3,True)
            for k in range(1,9): z=a+(c-a)*k/9; st.line(*Q(X,z,g1+0.88),*Q(X,z,g1+0.58),W4)
    shade(st,side_q(X,z0,z1,g1-0.02,g1-0.22))                                 # shadow of the pent eave
    shade(st,side_q(X,z0,z1,g2,g2-0.18),deep=True)                             # shadow of the main eave
    # the tiled pent eave (hisashi) over the ground floor
    st.layer(name+"-hisashi")
    e=0.75; dz=0.03
    st.poly([Q(X,z0-dz,g1),Q(X,z1+dz,g1),Q(out(e),z1+dz,g1-0.32),Q(out(e),z0-dz,g1-0.32)],W2,True,occ=True)
    for z in zsteps(out(e),z0-dz,z1+dz,g1-0.32,3.2)[1:]: st.line(*Q(X,z,g1),*Q(out(e),z,g1-0.32),W4)
    st.poly([Q(out(e),z0-dz,g1-0.32),Q(out(e),z1+dz,g1-0.32),Q(out(e),z1+dz,g1-0.42),Q(out(e),z0-dz,g1-0.42)],W2,True,occ=True)
    for (lz,big) in lanterns: lantern(out(e*0.6),lz,g1-0.2-0.32*0.6,big)
    if sign: vsign(X,dn,*sign)
    hs=b-0.02; dm=(d0+d1)/2                                                    # a stone step at the door
    if hs-Yg(d0)>0.1:
        st.layer(name+"-step")
        tp=[Q(X,d0-0.02,hs),Q(X,d1+0.02,hs),Q(out(0.4),d1+0.02,hs),Q(out(0.4),d0-0.02,hs)]
        st.poly(tp,W3,True,occ=True)
        fr=[Q(out(0.4),d0-0.02,hs),Q(out(0.4),d1+0.02,hs),Q(out(0.4),d1+0.02,Yg(d1+0.02)),Q(out(0.4),d0-0.02,Yg(d0-0.02))]
        st.poly(fr,W3,True,occ=True)
        en=[Q(X,d0-0.02,hs),Q(out(0.4),d0-0.02,hs),Q(out(0.4),d0-0.02,Yg(d0-0.02)),Q(X,d0-0.02,Yg(d0-0.02))]
        st.poly(en,W3,True,occ=True)
        if dn<0: shade(st,en)
        else: shade(st,fr)
    # the main eave and the tiled roof above it
    st.layer(name+"-roof")
    e2=1.0; dz=0.05; RB=-3.0
    rf=[Q(out(e2),z0-dz,g2+0.12),Q(out(e2),z1+dz,g2+0.12),Q(out(RB),z1+dz,g2+1.9),Q(out(RB),z0-dz,g2+1.9)]
    st.poly(rf,W2,True,occ=True)
    nc=max(2,min(6,int(math.dist(rf[0],rf[3])*st.S/4)))                      # tile courses
    for k in range(1,nc): st.line(*mix(rf[0],rf[3],k/nc),*mix(rf[1],rf[2],k/nc),W4)
    st.poly([Q(out(RB),z0-dz,g2+1.9),Q(out(RB),z1+dz,g2+1.9),Q(out(RB),z1+dz,g2+2.15),Q(out(RB),z0-dz,g2+2.15)],W2,True,occ=True)
    st.layer(name+"-eave")
    so=[Q(X,z0-dz,g2),Q(X,z1+dz,g2),Q(out(e2),z1+dz,g2-0.1),Q(out(e2),z0-dz,g2-0.1)]
    st.poly(so,W2,True,occ=True)                                               # soffit and rafter ends
    for z in zsteps(out(e2),z0,z1,g2,3.6)[1:]: st.line(*Q(X,z,g2),*Q(out(e2),z,g2-0.1),W4)
    shade(st,[so[0],so[1],mix(so[1],so[2],0.3),mix(so[0],so[3],0.3)],deep=True)
    st.poly([Q(out(e2),z0-dz,g2-0.1),Q(out(e2),z1+dz,g2-0.1),Q(out(e2),z1+dz,g2+0.12),Q(out(e2),z0-dz,g2+0.12)],W2,True,occ=True)
    for z in zsteps(out(e2),z0,z1,g2+0.01,4.0)[1:]:
        if px(1,z)>9: st.circle(*Q(out(e2),z,g2+0.01),0.035*M/zz(z),W4)      # round tile ends on the fascia
    vg=[Q(out(e2),z0-dz,g2+0.12),Q(out(RB),z0-dz,g2+1.9),Q(out(RB),z0-dz,g2+1.72),Q(out(e2),z0-dz,g2-0.1)]
    st.poly(vg,W2,True,occ=True)                                              # the verge on the downhill end

def pot(x,z,kind,seed):
    """A glazed pot standing on the paving with a small clipped shrub or a fern."""
    st.layer(f"pot{seed}")
    m=Yg(z); s=M/zz(z)
    pq=[Q(x-0.2*M,z,m+0.42),Q(x+0.2*M,z,m+0.42),Q(x+0.15*M,z,m),Q(x-0.15*M,z,m)]
    st.poly(pq,W2,True,occ=True)
    st.poly([Q(x-0.23*M,z,m+0.48),Q(x+0.23*M,z,m+0.48),Q(x+0.23*M,z,m+0.42),Q(x-0.23*M,z,m+0.42)],W3,True,occ=True)
    shade(st,[mix(pq[0],pq[1],0.6),pq[1],pq[2],mix(pq[3],pq[2],0.6)])
    if kind=="shrub":
        c=Q(x,z,m+0.78); foliage(c[0],c[1],0.3*s,0.28*s,seed,leaf=0.13*s,tufts=False)
    else:
        r=random.Random(seed); base=Q(x,z,m+0.48)
        for k in range(7):
            a=math.radians(200+k*23); L=0.55*s*r.uniform(0.8,1.05)
            tip=(base[0]+L*math.cos(a)*1.1,base[1]+L*math.sin(a)*0.9)
            ctl=(base[0]+L*0.5*math.cos(a),base[1]-L*0.75)
            st.curve(f"M{base[0]} {base[1]}Q{ctl[0]} {ctl[1]} {tip[0]} {tip[1]}",W3)

def pole(name,x,z,trans=False,lamp=False):
    """A concrete utility pole as Tokyo wires them: a tapering shaft shaded on the right with step
    bolts; two braced cross-arms with insulators for the high-voltage lines; a rack of spool
    insulators for the low-voltage lines; a clamp for the black telecom cable bundle; and, on one, a
    pole transformer with its lead wires and an LED street lamp on a curved arm.
    Returns the attachment points by name."""
    st.layer(name)
    m=Yg(z); top=m+9.6; sd=-1 if x>640 else 1                                # sd: toward the lane's middle
    sh=[Q(x-0.17*M,z,m),Q(x+0.17*M,z,m),Q(x+0.11*M,z,top),Q(x-0.11*M,z,top)]
    st.poly(sh,W2 if z>2 else W1,True,occ=True)
    shade(st,[mix(sh[0],sh[1],0.55),sh[1],sh[2],mix(sh[3],sh[2],0.55)])
    for k in range(9):
        mm=m+2.4+k*0.55; s_=1 if k%2 else -1; xs=x+s_*0.15*M
        st.line(*Q(xs,z,mm),*Q(xs+s_*0.12*M,z,mm),W3)
    st.poly(front_q(x-0.2*M,x+0.2*M,z,m+1.5,m+1.25),W3,True)               # the number plate band
    P={"hv":[],"lv":[],"tel":None}
    for k,mm in enumerate((top-0.45,top-1.15)):                              # high-voltage cross-arms
        L=(1.0 if k==0 else 0.85)*M
        st.poly(front_q(x-L,x+L,z,mm,mm-0.12),W2,True,occ=True)
        for xi in (x-L*0.85,x-L*0.4,x+L*0.4,x+L*0.85):
            st.poly(front_q(xi-0.05*M,xi+0.05*M,z,mm+0.2,mm),W3,True,occ=True)
            st.line(*Q(xi-0.07*M,z,mm+0.1),*Q(xi+0.07*M,z,mm+0.1),W4)
            P["hv"].append(Q(xi,z,mm+0.2))
        st.line(*Q(x-L*0.6,z,mm-0.12),*Q(x-0.1*M,z,mm-0.6),W3); st.line(*Q(x+L*0.6,z,mm-0.12),*Q(x+0.1*M,z,mm-0.6),W3)
    rx=x+sd*0.3*M                                                            # the low-voltage rack
    st.poly(front_q(min(x,rx),max(x,rx)+0.02*M,z,top-2.75,top-2.8),W3,True,occ=True)
    st.poly(front_q(min(x,rx),max(x,rx)+0.02*M,z,top-3.85,top-3.9),W3,True,occ=True)
    st.line(*Q(rx,z,top-2.75),*Q(rx,z,top-3.9),W3)
    for k in range(3):
        mm=top-3.0-k*0.35; c=Q(rx,z,mm); r_=0.07*M/zz(z)
        st.poly([(c[0]-r_,c[1]-r_*0.8),(c[0]+r_,c[1]-r_*0.8),(c[0]+r_,c[1]+r_*0.8),(c[0]-r_,c[1]+r_*0.8)],W3,True,occ=True)
        P["lv"].append(c)
    tc=front_q(x-0.2*M,x+0.2*M,z,top-4.55,top-4.7); st.poly(tc,W3,True,occ=True)   # telecom clamp
    P["tel"]=Q(x+sd*0.22*M,z,top-4.62)
    if lamp:                                                                 # an LED street lamp on a curved arm
        st.layer(name+"-lamp")
        a0=Q(x,z,top-5.3); a1=Q(x+sd*1.3*M,z,top-5.0); c_=Q(x+sd*0.7*M,z,top-4.7)
        st.curve(f"M{a0[0]} {a0[1]}Q{c_[0]} {c_[1]} {a1[0]} {a1[1]}",W2)
        hd=front_q(min(x+sd*1.05*M,x+sd*1.6*M),max(x+sd*1.05*M,x+sd*1.6*M),z,top-4.92,top-5.08)
        st.poly(hd,W2,True,occ=True); shade(st,hd,deep=True)
        st.poly(front_q(x-0.14*M,x+0.14*M,z,top-5.2,top-5.4),W3,True,occ=True)
    if trans:
        st.layer(name+"-trans")
        c=x+sd*0.62*M; mt=top-1.75
        for mm in (mt-0.2,mt-0.8): st.poly(front_q(min(x,c),max(x,c),z,mm+0.04,mm-0.04),W3,True,occ=True)   # hanger brackets
        r_=0.28*M; a_=Q(c-r_,z,mt); b_=Q(c+r_,z,mt); d_=Q(c+r_,z,mt-1.0); e_=Q(c-r_,z,mt-1.0)
        ry=(b_[0]-a_[0])*0.18; cx=(a_[0]+b_[0])/2
        body=[a_,b_,d_,e_]
        st.curve(f"M{a_[0]} {a_[1]}L{e_[0]} {e_[1]}Q{cx} {e_[1]+ry*2} {d_[0]} {d_[1]}L{b_[0]} {b_[1]}",W2)   # a grey drum
        st.occ(body+[(cx,e_[1]+ry)]); ell(cx,a_[1],(b_[0]-a_[0])/2,ry,W2); st.occ(ell_pts(cx,a_[1],(b_[0]-a_[0])/2,ry))
        for v in (0.25,0.7):
            p=mix(a_,e_,v); q=mix(b_,d_,v); st.curve(f"M{p[0]} {p[1]}Q{cx} {p[1]+ry*2} {q[0]} {q[1]}",W4)
        shade(st,[mix(a_,b_,0.62),b_,d_,(mix(e_,d_,0.62)[0],d_[1]+ry*0.8)])
        for k,dx in enumerate((-0.12,0.12)):                                 # bushings and their lead wires
            t=Q(c+dx*M,z,mt+0.3); st.line(*Q(c+dx*M,z,mt+0.02),*t,W3)
            h=Q(x+sd*0.34*M*(1+k*0.6),z,top-1.15+0.2)
            st.curve(f"M{t[0]} {t[1]}Q{(t[0]+h[0])/2} {t[1]} {h[0]} {h[1]}",W4)
    return P

def vending(z0):
    """Two drinks vending machines side by side against the right-hand wall, facing down the lane, and
    a recycling bin beside them. Each has a lit header, an illuminated display with rows of cans and
    bottles and a price button under each, the coin slot and return lever, and the pickup flap; the
    long side of the outer machine faces the lane."""
    for k,(xa,xb) in enumerate(((XR-1.0*M,XR-0.04*M),)):
        st.layer(f"vending{k}")
        z1=z0+0.19; m=Yg(z1)+0.05; mt=m+1.83
        if k==0:
            sd=[Q(xa,z0,mt),Q(xa,z1,mt),Q(xa,z1,Yg(z1)),Q(xa,z0,Yg(z0))]
            st.poly(sd,W2,True,occ=True)
            st.poly([mix(mix(sd[0],sd[1],0.15),mix(sd[3],sd[2],0.15),0.06),mix(mix(sd[0],sd[1],0.85),mix(sd[3],sd[2],0.85),0.06),
                     mix(mix(sd[0],sd[1],0.85),mix(sd[3],sd[2],0.85),0.9),mix(mix(sd[0],sd[1],0.15),mix(sd[3],sd[2],0.15),0.9)],W4,True)
        fr=[Q(xa,z0,mt),Q(xb,z0,mt),Q(xb,z0,Yg(z0)),Q(xa,z0,Yg(z0))]
        st.poly(fr,W1,True,occ=True)
        w=xb-xa; X=lambda u: xa+w*u
        st.poly(front_q(X(0.05),X(0.95),z0,mt-0.05,mt-0.2),W3,True)            # the lit header
        st.line(*Q(X(0.3),z0,mt-0.125),*Q(X(0.7),z0,mt-0.125),W4)
        dq=front_q(X(0.05),X(0.95),z0,mt-0.26,m+0.92); st.poly(dq,W2,True)    # the illuminated display
        for rr in range(3):
            top=mt-0.3-rr*0.24; nb=6 if rr!=1 else 7
            for j in range(nb):
                a_=0.08+0.84*(j+0.15)/nb; c_=0.08+0.84*(j+0.85)/nb; mc=(a_+c_)/2; nk=(c_-a_)*0.18
                if (rr+k)%2==0:                                               # bottles
                    st.poly([Q(X(a_),z0,top-0.18),Q(X(a_),z0,top-0.07),Q(X(mc-nk),z0,top-0.03),Q(X(mc-nk),z0,top),
                             Q(X(mc+nk),z0,top),Q(X(mc+nk),z0,top-0.03),Q(X(c_),z0,top-0.07),Q(X(c_),z0,top-0.18)],W4,True)
                else:                                                         # cans
                    cq=front_q(X(a_),X(c_),z0,top-0.04,top-0.18); st.poly(cq,W4,True)
                    st.line(*mix(cq[0],cq[3],0.2),*mix(cq[1],cq[2],0.2),W4)
                st.poly(front_q(X(mc-0.025),X(mc+0.025),z0,top-0.2,top-0.225),W4,True)   # its price button
            st.line(*Q(X(0.06),z0,top-0.19),*Q(X(0.94),z0,top-0.19),W4)
        for j in range(2): st.line(*quadpt(dq,0.12+0.1*j,0.12),*quadpt(dq,0.04+0.1*j,0.3),W4)   # glints on the glass
        cp=front_q(X(0.66),X(0.9),z0,m+0.84,m+0.48); st.poly(cp,W3,True)       # coin slot, note slot, return lever
        st.line(*quadpt(cp,0.45,0.15),*quadpt(cp,0.45,0.32),W2)
        st.poly([quadpt(cp,0.2,0.45),quadpt(cp,0.8,0.45),quadpt(cp,0.8,0.58),quadpt(cp,0.2,0.58)],W4,True)
        st.circle(*quadpt(cp,0.5,0.8),0.035*M/zz(z0),W3)
        st.poly(front_q(X(0.1),X(0.6),z0,m+0.84,m+0.6),W4,True)               # the change cup
        fl=front_q(X(0.1),X(0.62),z0,m+0.4,m+0.14); st.poly(fl,W2,True)        # the pickup flap
        shade(st,[fl[0],fl[1],mix(fl[1],fl[2],0.45),mix(fl[0],fl[3],0.45)],deep=True)
        st.poly([Q(xa,z0,m+0.06),Q(xb,z0,m+0.06),Q(xb,z0,Yg(z0)),Q(xa,z0,Yg(z0))],W3,True)   # plinth
    st.layer("vending-bin")
    zb=z0-0.03; m=Yg(zb); bx0,bx1=XR-1.5*M,XR-1.06*M                          # the recycling bin
    bq=front_q(bx0,bx1,zb,m+0.9,m); st.poly(bq,W2,True,occ=True)
    st.poly(front_q(bx0-0.02*M,bx1+0.02*M,zb,m+0.98,m+0.9),W2,True,occ=True)
    c=Q((bx0+bx1)/2,zb,m+0.66); st.circle(*c,0.09*M/zz(zb),W3)                 # the round slot
    st.poly(front_q(bx0+0.08*M,bx1-0.08*M,zb,m+0.42,m+0.3),W4,True)
    shade(st,[mix(bq[0],bq[1],0.7),bq[1],bq[2],mix(bq[3],bq[2],0.7)])

def torii():
    """The torii (myojin style) at the foot of the shrine steps: two pillars leaning in a little on
    black foot collars, the nuki tie beam, the strut with a blank plaque, and the double lintel
    (shimaki and kasagi) curving up at the ends."""
    st.layer("torii")
    zt=ZE-0.1; mb=Yg(zt); tx0,tx1=330,950; H_=4.6
    for x,s_ in ((tx0,-1),(tx1,1)):
        p=[Q(x-36,zt,mb),Q(x+36,zt,mb),Q(x+28-s_*14,zt,mb+H_-0.4),Q(x-28-s_*14,zt,mb+H_-0.4)]
        st.poly(p,W2,True,occ=True); shade(st,[mix(p[0],p[1],0.55),p[1],p[2],mix(p[3],p[2],0.55)])
        fc=front_q(x-46,x+46,zt,mb+0.45,mb); st.poly(fc,W2,True,occ=True); shade(st,fc,deep=True)
    nk=front_q(tx0-130,tx1+130,zt,mb+3.5,mb+3.2); st.poly(nk,W2,True,occ=True)
    shade(st,[mix(nk[0],nk[3],0.55),mix(nk[1],nk[2],0.55),nk[2],nk[3]])
    st.poly(front_q(612,668,zt,mb+3.95,mb+3.5),W3,True,occ=True)
    pl=front_q(586,694,zt,mb+3.92,mb+3.52); st.poly(pl,W2,True,occ=True)
    st.poly(front_q(600,680,zt,mb+3.86,mb+3.58),W4,True)
    sm=front_q(tx0-170,tx1+170,zt,mb+4.22,mb+3.97); st.poly(sm,W2,True,occ=True)
    shade(st,[mix(sm[0],sm[3],0.6),mix(sm[1],sm[2],0.6),sm[2],sm[3]])
    ka0=Q(tx0-260,zt,mb+4.78); ka1=Q(tx1+260,zt,mb+4.78); kb0=Q(tx0-215,zt,mb+4.22); kb1=Q(tx1+215,zt,mb+4.22)
    kt=Q(640,zt,mb+4.52); kc=Q(640,zt,mb+4.22)
    dy=kt[1]-(ka0[1]+ka1[1])/2
    st.curve(f"M{ka0[0]} {ka0[1]}Q{kt[0]} {kt[1]+dy} {ka1[0]} {ka1[1]}L{kb1[0]} {kb1[1]}Q{kc[0]} {kc[1]+dy*0.5} {kb0[0]} {kb0[1]}Z",W1)
    st.occ([ka0,(kt[0],kt[1]+dy*0.5),ka1,kb1,(kc[0],kc[1]+dy*0.25),kb0])
    m0=mix(ka0,kb0,0.55); m1=mix(ka1,kb1,0.55); mm=mix(kt,kc,0.55)
    st.curve(f"M{m0[0]} {m0[1]}Q{mm[0]} {mm[1]+dy*0.75} {m1[0]} {m1[1]}",W4)

def wcirc(x,zc,mc,r,n=18):
    """A circle of radius r metres lying in the wall plane x, centred at depth zc and height mc."""
    return [Q(x,zc+r*ZM*math.cos(2*math.pi*k/n),mc+r*math.sin(2*math.pi*k/n)) for k in range(n)]

def alu_window(X,a,c,m0,m1,big=True):
    """An aluminium sliding window: the frame, two sashes meeting off-centre, a thin sill."""
    q=side_q(X,a,c,m0,m1); st.poly(q,W2 if big else W3,True)
    st.poly(side_q(X,a+0.008,c-0.008,m0-0.05,m1+0.05),W4,True)
    st.line(*Q(X,a+(c-a)*0.48,m0-0.05),*Q(X,a+(c-a)*0.48,m1+0.05),W4)
    st.line(*Q(X,a+(c-a)*0.53,m0-0.05),*Q(X,a+(c-a)*0.53,m1+0.05),W4)
    st.poly(side_q(X,a-0.01,c+0.01,m1,m1-0.06),W3,True)
    st.line(*Q(X,a+(c-a)*0.2,m0-0.25),*Q(X,a+(c-a)*0.3,m0-0.12),W4)               # a glint

def ac_unit(X,dn,za,mb):
    """An air-conditioner's outdoor unit on wall brackets: the casing, the round fan guard, the
    grille, and its pipe running up the wall."""
    out=lambda m: X+dn*m*M; zb=za+0.8*ZM
    en=[Q(X,za,mb+0.6),Q(out(0.3),za,mb+0.6),Q(out(0.3),za,mb),Q(X,za,mb)]
    st.poly(en,W3,True,occ=True); shade(st,en)
    fq=side_q(out(0.3),za,zb,mb+0.6,mb); st.poly(fq,W2,True,occ=True)
    if px(1,za)>10:
        st.poly(wcirc(out(0.3),za+0.3*ZM,mb+0.3,0.22),W3,True)
        st.poly(wcirc(out(0.3),za+0.3*ZM,mb+0.3,0.1),W4,True)
        for v in (0.25,0.45,0.65): st.line(*Q(out(0.3),za+0.6*ZM,mb+0.6*v+0.1),*Q(out(0.3),zb-0.03*ZM,mb+0.6*v+0.1),W4)
    st.line(*Q(X,za+0.1*ZM,mb-0.05),*Q(out(0.3),za+0.1*ZM,mb-0.05),W3)              # brackets
    st.line(*Q(X,zb-0.1*ZM,mb-0.05),*Q(out(0.3),zb-0.1*ZM,mb-0.05),W3)
    p0=Q(out(0.3),zb-0.05*ZM,mb+0.45); p1=Q(X,zb+0.1*ZM,mb+0.45); p2=Q(X,zb+0.1*ZM,mb+1.4)
    st.curve(f"M{p0[0]} {p0[1]}L{p1[0]} {p1[1]}L{p2[0]} {p2[1]}",W3)

def modern(name,X,dn,z0,z1,seed,floors=3,kind="apt",sign=None,ac=()):
    """A newer building between the wooden houses: rendered concrete with floor bands, aluminium
    sashes, a parapet, and a ground floor that is a convenience store (a glass front, an automatic
    door and a striped fascia without lettering), a small shop under a striped awning, or the entrance
    of a block of flats whose balconies carry laundry poles."""
    b=Yg(z1)+0.05; g1=b+3.1; fh=2.8; top=g1+fh*(floors-1); pt=top+0.55
    out=lambda m: X+dn*m*M
    st.layer(name)
    st.poly([Q(X,z0,pt),Q(X,z1,pt),Q(X,z1,Yg(z1)),Q(X,z0,Yg(z0))],W2,True,occ=True)
    st.poly([Q(X,z0,b),Q(X,z1,b),Q(X,z1,Yg(z1)),Q(X,z0,Yg(z0))],W3,True)
    st.poly(side_q(X,z0,z1,pt,pt-0.12),W3,True); shade(st,side_q(X,z0,z1,pt-0.12,pt-0.3))   # coping
    for f_ in range(1,floors): st.poly(side_q(X,z0,z1,g1+fh*(f_-1)+0.02,g1+fh*(f_-1)-0.14),W3,True)   # floor bands
    nb=max(1,round((z1-z0)/0.32)) if kind!="apt" else 2
    if kind=="konbini":
        fa=side_q(X,z0+0.03,z1-0.03,g1-0.1,g1-0.75); st.poly(fa,W2,True)          # the striped fascia
        for v in (0.55,0.7,0.85): st.line(*mix(fa[0],fa[3],v),*mix(fa[1],fa[2],v),W3 if v==0.7 else W4)
        lg=side_q(X,z0+0.08,z0+0.08+0.45*ZM,g1-0.18,g1-0.5); st.poly(lg,W3,True)    # a blank logo square
        st.poly(wcirc(X,z0+0.08+0.225*ZM,g1-0.34,0.11),W4,True)
        gl=side_q(X,z0+0.05,z1-0.05,g1-0.85,b+0.3); st.poly(gl,W2,True)
        st.poly(side_q(X,z0+0.05,z1-0.05,b+0.3,b),W3,True)
        dz0=z0+(z1-z0)*0.42; dz1=dz0+1.6*ZM
        for k in range(1,5):
            zk=z0+0.05+(z1-z0-0.1)*k/5
            if not dz0-0.01<zk<dz1+0.01: st.line(*Q(X,zk,g1-0.85),*Q(X,zk,b+0.3),W3)
        st.poly(side_q(X,dz0,dz1,g1-0.85,b),W2,True); st.line(*Q(X,(dz0+dz1)/2,g1-0.85),*Q(X,(dz0+dz1)/2,b),W3)   # the automatic door
        st.poly(side_q(X,dz0,dz1,g1-0.85,g1-1.05),W3,True)
        for mm in (b+0.9,b+1.4):                                                  # shelves seen through the glass
            for za,zb in ((z0+0.08,dz0-0.03),(dz1+0.03,z1-0.08)):
                if zb>za: st.line(*Q(X,za,mm),*Q(X,zb,mm),W4)
        st.layer(name+"-mat")
        st.poly([Q(X,dz0,Yg(dz0)+0.01),Q(X,dz1,Yg(dz1)+0.01),Q(out(0.6),dz1,Yg(dz1)+0.01),Q(out(0.6),dz0,Yg(dz0)+0.01)],W3,True,occ=True)
        st.layer(name+"-u")
    elif kind=="shop":
        gl=side_q(X,z0+0.06,z1-0.06,g1-0.6,b+0.4); st.poly(gl,W2,True)
        st.poly(side_q(X,z0+0.06,z1-0.06,b+0.4,b),W3,True)
        dz=z0+(z1-z0)*0.62; st.poly(side_q(X,dz,dz+0.9*ZM,g1-0.6,b),W2,True)
        st.line(*Q(X,dz+0.75*ZM,b+0.9),*Q(X,dz+0.75*ZM,b+1.3),W2)
        for k in (1,2): zk=z0+0.06+(dz-z0-0.06)*k/3; st.line(*Q(X,zk,g1-0.6),*Q(X,zk,b+0.4),W3)
        st.layer(name+"-awning")                                                 # the striped awning
        aw=[Q(X,z0+0.03,g1-0.25),Q(X,z1-0.03,g1-0.25),Q(out(1.0),z1-0.03,g1-0.75),Q(out(1.0),z0+0.03,g1-0.75)]
        st.poly(aw,W2,True,occ=True)
        for zk in zsteps(out(1.0),z0+0.03,z1-0.03,g1-0.75,5.0)[1:]: st.line(*Q(X,zk,g1-0.25),*Q(out(1.0),zk,g1-0.75),W4)
        vq=side_q(out(1.0),z0+0.03,z1-0.03,g1-0.75,g1-0.98); st.poly(vq,W2,True,occ=True)
        for zk in zsteps(out(1.0),z0+0.03,z1-0.03,g1-0.98,5.0)[1:]: st.line(*Q(out(1.0),zk,g1-0.75),*Q(out(1.0),zk,g1-0.98),W4)
        shade(st,side_q(X,z0+0.06,z1-0.06,g1-0.6,g1-0.95))
        st.layer(name+"-u")
    else:                                                                      # entrance to the flats
        dz=z0+(z1-z0)*0.55
        st.poly(side_q(X,dz,dz+1.0*ZM,g1-0.5,b),W2,True)
        st.poly(side_q(X,dz+0.08*ZM,dz+0.92*ZM,g1-0.6,b+0.05),W3,True); st.line(*Q(X,dz+0.8*ZM,b+0.9),*Q(X,dz+0.8*ZM,b+1.3),W2)
        shade(st,side_q(X,dz+0.08*ZM,dz+0.92*ZM,g1-0.6,b+1.6))
        mb=side_q(X,z0+0.1,z0+0.1+1.0*ZM,b+1.7,b+0.9); st.poly(mb,W3,True)       # the letterboxes
        for k in range(1,4): st.line(*mix(mb[0],mb[1],k/4),*mix(mb[3],mb[2],k/4),W4)
        st.line(*mix(mb[0],mb[3],0.5),*mix(mb[1],mb[2],0.5),W4)
        for za in (z0+0.1+1.3*ZM,): 
            q=side_q(X,za,za+0.9*ZM,g1-0.6,g1-1.4); st.poly(q,W3,True)            # a small window with a grille
            for k in range(1,6): st.line(*mix(q[0],q[1],k/6),*mix(q[3],q[2],k/6),W4)
        st.layer(name+"-canopy")
        cq=[Q(X,dz-0.02,g1-0.42),Q(X,dz+1.02*ZM+0.02,g1-0.42),Q(out(0.8),dz+1.02*ZM+0.02,g1-0.42),Q(out(0.8),dz-0.02,g1-0.42)]
        st.poly(cq,W2,True,occ=True); st.poly(side_q(out(0.8),dz-0.02,dz+1.02*ZM+0.02,g1-0.42,g1-0.55),W2,True,occ=True)
    for f_ in range(1,floors):                                                 # the upper floors
        fb=g1+fh*(f_-1)
        for j in range(nb):
            a=z0+(z1-z0)*(j+0.15)/nb; c=z0+(z1-z0)*(j+0.85)/nb
            if kind=="apt": alu_window(X,a,c,fb+2.25,fb+0.15)                    # balcony doors
            else: alu_window(X,a,c,fb+2.15,fb+0.95)
        shade(st,side_q(X,z0,z1,fb+fh-0.14,fb+fh-0.32))
    if kind=="apt":
        for f_ in range(1,floors):
            fb=g1+fh*(f_-1)
            st.layer(f"{name}-bal{f_}")
            za,zb=z0+0.03,z1-0.03
            if f_<floors:                                                      # laundry poles and washing
                for zq in (za+0.02,zb-0.02): st.line(*Q(X,zq,fb+2.05),*Q(out(0.75),zq,fb+2.05),W3)
                st.line(*Q(out(0.72),za+0.02,fb+2.05),*Q(out(0.72),zb-0.02,fb+2.05),W3)
                r=random.Random(seed*10+f_)
                for u0,wdt,ln in ((0.2,0.12,0.38),(0.62,0.1,0.3))[:2 if f_==1 else 1]:
                    zk=za+(zb-za)*u0                                          # towels and a shirt on hangers
                    tq=side_q(out(0.72),zk,zk+wdt,fb+1.98,fb+1.98-ln); st.poly(tq,W3,True,occ=True)
                    st.line(*Q(out(0.72),zk+wdt/2,fb+2.05),*Q(out(0.72),zk+wdt/2,fb+1.98),W4)
                    st.line(*mix(tq[0],tq[3],0.8),*mix(tq[1],tq[2],0.8),W4)
            st.layer(f"{name}-rail{f_}")
            sl=[Q(X,za,fb),Q(X,zb,fb),Q(out(0.95),zb,fb),Q(out(0.95),za,fb)]          # the slab
            st.poly(side_q(out(0.95),za,zb,fb,fb-0.16),W2,True,occ=True); st.occ(sl)
            st.poly([Q(X,za,fb),Q(out(0.95),za,fb),Q(out(0.95),za,fb-0.16),Q(X,za,fb-0.16)],W2,True,occ=True)
            shade(st,[Q(X,za,fb-0.16),Q(X,zb,fb-0.16),Q(X,zb,fb-0.45),Q(X,za,fb-0.45)])
            if f_<floors:                                                      # the railing
                rq=side_q(out(0.95),za,zb,fb+1.1,fb); st.poly(rq,W2,True,occ=True)
                st.poly(side_q(out(0.95),za,zb,fb+1.1,fb+1.02),W3,True)
                st.line(*Q(out(0.95),za,fb+0.2),*Q(out(0.95),zb,fb+0.2),W4)       # a solid panel railing
                if f_==floors-1:                                                  # a futon airing over the rail
                    fa,fz=za+(zb-za)*0.3,za+(zb-za)*0.75
                    fq=[Q(out(0.97),fa,fb+1.16),Q(out(0.97),fz,fb+1.16),Q(out(0.98),fz,fb+0.55),Q(out(0.98),fa,fb+0.58)]
                    st.poly(fq,W2,True,occ=True)
                    for v in (0.35,0.7): st.line(*mix(fq[0],fq[3],v),*mix(fq[1],fq[2],v),W4)
                    shade(st,[mix(fq[0],fq[1],0.8),fq[1],fq[2],mix(fq[3],fq[2],0.8)])
                st.line(*Q(X,za,fb+1.1),*Q(out(0.95),za,fb+1.1),W2)                 # the open end: a top rail and a post
                st.line(*Q(out(0.95),za,fb+1.1),*Q(out(0.95),za,fb),W2)
    for (za,f_) in ac:
        st.layer(f"{name}-ac{za}"); ac_unit(X,dn,za,g1+fh*(f_-2)+0.25)
    if sign:
        st.layer(name+"-sign"); vsign(X,dn,*sign)
    return pt

def bike(xb,zr,facing=1):
    """A tidy mamachari parked along the wall, drawn in its own vertical plane: two wheels with rims and
    hubs, the step-through frame, chain guard, mudguards, the rear carrier, the sprung saddle, swept-back
    bars, the front basket and the kickstand."""
    st.layer("bike")
    g=Yg(zr)
    def B(u,h): return Q(xb,zr+u*ZM,g+GR*u+h)
    r=0.33
    for u in (0.0,1.08):
        rim=wcirc(xb,zr+u*ZM,g+GR*u+r,r,24); st.poly(rim,W2,True); st.occ(rim)
        st.poly(wcirc(xb,zr+u*ZM,g+GR*u+r,r*0.88,24),W4,True)
        st.poly(wcirc(xb,zr+u*ZM,g+GR*u+r,0.04,8),W4,True)
        for k in range(6):
            t=k*math.pi/3; st.line(*B(u,r),*B(u+r*0.85*math.cos(t),r+r*0.85*math.sin(t)),W4)
    hub,fh_=B(0,r),B(1.08,r); bb=B(0.46,0.28); seat=B(0.3,0.8); head=B(0.9,0.86); hl=B(0.94,0.62)
    for p,q in ((hub,bb),(seat,hub),(bb,seat),(head,fh_)): st.line(*p,*q,W2)
    c1=B(0.62,0.3); st.curve(f"M{hl[0]} {hl[1]}Q{c1[0]} {c1[1]} {bb[0]} {bb[1]}",W2)       # step-through down tube
    st.line(*head,*hl,W2)
    cg=[B(0.04,0.38),B(0.52,0.4),B(0.56,0.22),B(0.04,0.26)]; st.poly(cg,W3,True)            # chain guard
    st.circle(*bb,0.07*M/zz(zr),W3)
    st.line(*bb,*B(0.6,0.12),W3); st.line(*B(0.53,0.12),*B(0.68,0.12),W2)                    # crank and pedal
    for u in (0.0,1.08):
        a_=B(u-0.34,r+0.05); m_=B(u,r+0.44); b_=B(u+0.3,r+0.2)
        st.curve(f"M{a_[0]} {a_[1]}Q{m_[0]} {m_[1]} {b_[0]} {b_[1]}",W3)                    # mudguards
    cr=[B(-0.22,0.72),B(0.24,0.72),B(0.24,0.68),B(-0.22,0.68)]; st.poly(cr,W3,True)          # carrier
    st.line(*B(-0.18,0.68),*hub,W4)
    st.poly([B(0.18,0.84),B(0.42,0.86),B(0.42,0.9),B(0.2,0.92)],W2,True)                     # saddle
    st.line(*seat,*B(0.3,0.84),W2)
    hb=B(0.78,1.02); st.line(*head,*B(0.88,0.98),W2); st.line(*B(0.88,0.98),*hb,W2)          # bars
    st.line(*hb,*B(0.7,1.0),W1)
    bk=side_q(xb,zr+0.98*ZM,zr+1.3*ZM,g+GR+0.98,g+GR+0.68); st.poly(bk,W2,True); st.occ(bk)  # basket
    for k in range(1,5): st.line(*mix(bk[0],bk[1],k/5),*mix(bk[3],bk[2],k/5),W4)
    st.line(*mix(bk[0],bk[3],0.5),*mix(bk[1],bk[2],0.5),W4)
    st.line(*B(0.1,r),*B(0.05,0.0),W3)                                                        # kickstand

def skytree():
    """Tokyo Skytree far beyond the shrine: the slender shaft swelling toward its foot, a few ring
    lines, the two observation decks and the antenna mast, lightly shaded on the right."""
    st.layer("skytree")
    cx=688; yb=420; yt=210
    def w(y): return 5+19*((y-yt)/(yb-yt))**1.6 if y>yt else 5-1.2*(yt-y)/60
    ys=[yb-k*(yb-150)/18 for k in range(19)]
    L=[(cx-w(y),y) for y in ys]; Rr=[(cx+w(y),y) for y in ys]
    st.poly(L,W3); st.poly(Rr,W3); st.occ(L+Rr[::-1])
    for y in (360,290,245): st.line(cx-w(y),y,cx+w(y),y,W4)
    for yc,hw,hh in ((yt,15,8),(162,10,5)):                                    # the Tembo deck and the Galleria
        d=[(cx-hw,yc-hh*0.4),(cx-hw*0.8,yc-hh),(cx+hw*0.8,yc-hh),(cx+hw,yc-hh*0.4),(cx+hw*0.85,yc+hh*0.6),(cx-hw*0.85,yc+hh*0.6)]
        st.poly(d,W3,True,occ=True)
        shade(st,[(cx+hw*0.3,yc-hh),(cx+hw*0.8,yc-hh),(cx+hw,yc-hh*0.4),(cx+hw*0.85,yc+hh*0.6),(cx+hw*0.3,yc+hh*0.6)])
    st.poly([(cx-2.5,150),(cx-1.2,95),(cx+1.2,95),(cx+2.5,150)],W3,True,occ=True)   # the antenna mast

# ===================================================================== far to near
skytree()
LH=[("L5",5.9,ZE,51,dict(door=(0.35,0.7),upper="shoji")),
    ("L4",4.75,5.9,52,dict(door=(0.3,0.68),lanterns=((5.02,False),))),
    ("L3",3.55,4.75,53,dict(door=(0.3,0.66),lanterns=((3.85,False),))),
    ("L2",2.3,3.55,54,"apt",dict(floors=3)),
    ("L1b",1.45,2.3,56,"konbini",dict(floors=2,ac=((1.62,2),))),
    ("L1",0.55,1.45,55,dict(door=(0.45,0.8),upper="shoji",lanterns=((1.33,True),)))]
RH=[("R5",6.0,ZE,61,dict(door=(0.3,0.66),noren=False)),
    ("R4",4.9,6.0,62,dict(door=(0.3,0.66),upper="shoji",lanterns=((5.12,False),))),
    ("R3",3.7,4.9,63,dict(door=(0.35,0.7))),
    ("R2",2.45,3.7,64,"shop",dict(floors=3,ac=((2.62,2),(3.25,3)))),
    ("R1b",1.5,2.45,66,dict(door=(0.45,0.75),lanterns=((2.32,True),))),
    ("R1",0.55,1.5,65,dict(door=(0.35,0.7),upper="shoji"))]
SIGNS={"L4":5.45,"L3":4.6,"R3":3.85,"R1":0.75,"R2":3.58}
POLES={"P2":(XR-1.15*M,4.3,True),"P1":(XL+1.15*M,2.45,False)}
EAVE={}; fh_m=2.8
for side,spec in sorted([("L",s) for s in LH]+[("R",s) for s in RH],key=lambda t:-t[1][2]):
    name,z0,z1,seed=spec[:4]; kw=dict(spec[-1]); kind=spec[4] if len(spec)==6 else None
    X,dn=(XL,1) if side=="L" else (XR,-1)
    if kind:
        g1=Yg(z1)+0.05+3.1
        if name in SIGNS: kw["sign"]=(SIGNS[name],g1+2.2,g1+0.5)
        modern(name,X,dn,z0,z1,seed,kind=kind,**kw)
        EAVE[name]=(X,dn,z0,z1,g1+fh_m*(kw.get('floors',3)-1)+0.2)
    else:
        g1=Yg(z1)+0.08+2.9
        if name in SIGNS: kw["sign"]=(SIGNS[name],g1+1.9,g1+0.15)
        house(name,X,dn,z0,z1,seed,**kw)
        EAVE[name]=(X,dn,z0,z1,g1+2.45-0.22)
    if name=="L2": bike(XL+0.5*M,2.33)
ins={pn:pole(pn,x,z,trans=tr,lamp=tr) for pn,(x,z,tr) in POLES.items()}
torii()

# ===================================================================== near furniture
vending(1.52)
for k,(z,kind) in enumerate(((1.38,"fern"),(0.86,"shrub"))):
    pot(XL+0.62*M,z,kind,80+k)

# ===================================================================== the wires
st.layer("wires")
def span(a,b,sag,w=W4): st.wire(a[0],a[1],b[0],b[1],sag,w)
A,B=ins["P1"],ins["P2"]
for i in range(8): span(A["hv"][i],B["hv"][i],26+(i//4)*8)                  # high voltage, pole to pole
for i in range(3): span(A["lv"][i],B["lv"][i],40+i*4)                       # low voltage
span(A["tel"],B["tel"],52,W3); span((A["tel"][0],A["tel"][1]+5),(B["tel"][0],B["tel"][1]+5),54,W3)   # the telecom bundle
t=0.42; cx_=A["tel"][0]+(B["tel"][0]-A["tel"][0])*t; cy_=A["tel"][1]+(B["tel"][1]-A["tel"][1])*t+52*2*t*(1-t)*2+2
st.poly([(cx_-14,cy_-6),(cx_+14,cy_-6),(cx_+14,cy_+7),(cx_-14,cy_+7)],W2,True)   # a cable closure on the bundle
for i in (0,2,5,7): span(A["hv"][i],(-130+i*30,-120),18)                   # on to the next pole, behind the viewer
for i in range(3): span(A["lv"][i],(-160+i*12,-120+i*0),10)
span(A["tel"],(-170,-60),12,W3)
for name,(X,dn,z0,z1,mh) in EAVE.items():                                    # a service drop to every house, from its own side's pole
    zp=POLES['P1' if X==XL else 'P2'][1]; zc=min(max(zp,z0+0.12),z1-0.12); pt=Q(X,zc,mh)
    src=(A if X==XL else B)["lv"][int(zc*7)%3]
    span(src,pt,4); st.circle(*pt,0.05*M/zz(zc),W3)
save(st,"tokyo")
