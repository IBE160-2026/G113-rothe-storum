# Reference photo: File:James Street view from Covent Garden1.jpg by Schlaier (public domain), https://commons.wikimedia.org/wiki/File:James_Street_view_from_Covent_Garden1.jpg
# James Street, Covent Garden, looking north from the piazza: a red K6 telephone kiosk on the left
# pavement, a slender fingerpost with arms lettered in stroked capitals (Covent Garden, Soho, Big
# Ben), a few cast-iron bollards on the cobbles, the stone-and-brick corner house with its window
# boxes of geraniums, the narrow brick and stucco houses beyond, stepped forward behind a brick party
# wall and its stack, the cream arcaded building with its bracketed cornice on the right, a plane
# tree, and the Dutch gable and slate mansards at the end of the street. Laid out after the photo
# (1920 x 1440, read at 1280 x 960) in one-point perspective and drawn as an ink illustration after
# the approved recipe. People, the crane and the shop lettering are left out.
from streetlib import *
import random, math
st=Street(1280,x0=-80,x1=1360,y0=-110,top=0)
R=random.Random(11)
VP=(640,692); op=OnePoint(st,VP)
K=0.56                            # depth compression: a natural lens instead of a very wide one
def P(x,z,h): return op.P(x,1+(z-1)*K,h)
G=900; M=130                      # ground height at the picture plane, photo px per metre at z = 1
ZM=0.25                           # depth (z) per metre
XL,XR=-80,1360                    # the two building lines
ZE=9.5                            # the end of the street
def H(m): return G-m*M
def front_q(x0,x1,z,h0,h1): return [P(x0,z,h0),P(x1,z,h0),P(x1,z,h1),P(x0,z,h1)]
def side_q(x,z0,z1,h0,h1): return [P(x,z0,h0),P(x,z1,h0),P(x,z1,h1),P(x,z0,h1)]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)

def arch_pts(x,z0,z1,hs,n=12):
    """A round arch head in wall plane x between depths z0 and z1, springing at height hs."""
    zc=(z0+z1)/2; rz=(z1-z0)/2; rise=rz/ZM*M
    return [P(x,zc-rz*math.cos(math.pi*k/n),hs-rise*math.sin(math.pi*k/n)) for k in range(n+1)]

def chimney(x,z,h,w=110,tall=120,pots=3,side=1):
    """A brick chimney stack standing on a roof at depth z: front face, a shaded side face, the
    oversailing cap and the clay pots."""
    sx=x+w if side>0 else x
    sd=[P(sx,z,h-tall),P(sx,z+0.18,h-tall),P(sx,z+0.18,h),P(sx,z,h)]
    st.poly(sd,W3,True,occ=True); shade(st,sd)
    fr=front_q(x,x+w,z,h-tall,h); st.poly(fr,W2,True,occ=True)
    cap=front_q(x-10,x+w+10,z,h-tall-16,h-tall); st.poly(cap,W3,True,occ=True)
    for k in range(3): st.line(*P(x,z,h-tall+k*30+30),*P(x+w,z,h-tall+k*30+30),W4)
    for k in range(pots):
        px=x+w*(k+0.5)/pots
        pot=[P(px-11,z,h-tall-16),P(px+11,z,h-tall-16),P(px+8,z,h-tall-52),P(px-8,z,h-tall-52)]
        st.poly(pot,W3,True,occ=True); st.line(*P(px-10,z,h-tall-46),*P(px+10,z,h-tall-46),W4)

# ===================================================================== sky
st.back()
bird(700,120,1.6); bird(745,150,1.1); bird(860,70,1.3)

# ===================================================================== the cobbles (drawn first so the walls hide them)
stones(st,P(XL,0.62,G),P(XR,0.62,G),P(XL,ZE,G),P(XR,ZE,G),rows=26,per_row=20,seed=5,min_h=1.6)
for x in (XL+150,XR-150):                                                    # granite gutter strips
    st.line(*P(x,0.62,G),*P(x,ZE,G),W3); st.line(*P(x+40,0.62,G),*P(x+40,ZE,G),W4)

# ===================================================================== the end of the street
st.layer("end")
EZ=ZE+0.6
def end_house(a,b,top_m,kind,seed):
    """A house closing the end of the street, seen square-on: sash windows with sills (arched heads on
    the brick house), string courses, a Dutch gable or a cornice with a slate mansard and dormers,
    chimney stacks, and a shopfront with a fascia, display windows and a shaded door."""
    st.poly(front_q(a,b,EZ,H(top_m),G),W2,True,occ=True)
    n=max(2,int((b-a)/170))
    nf=round((top_m-4.4)/3.1) if kind=="brick" else int((top_m-4.4)/3.1)
    for f_ in range(nf):
        hb=H(4.4+f_*3.1); ht=hb-2.0*M
        st.line(*P(a,EZ,hb+12),*P(b,EZ,hb+12),W4)
        for j in range(n):
            wx=a+(b-a)*(j+0.5)/n; ww=(b-a)/n*0.24
            q=front_q(wx-ww,wx+ww,EZ,ht,hb-0.3*M); st.poly(q,W3,True)
            st.line(*mix(q[0],q[1],0.5),*mix(q[3],q[2],0.5),W4); st.line(*mix(q[0],q[3],0.5),*mix(q[1],q[2],0.5),W4)
            st.line(*P(wx-ww*1.3,EZ,hb-0.3*M+14),*P(wx+ww*1.3,EZ,hb-0.3*M+14),W3)      # sill
            if kind=="brick":
                c=P(wx,EZ,ht); rr=ww/(1+(EZ-1)*K)
                st.curve(f"M{c[0]-rr} {c[1]}Q{c[0]} {c[1]-rr*0.9} {c[0]+rr} {c[1]}",W3)
            else: st.line(*P(wx-ww*1.2,EZ,ht-14),*P(wx+ww*1.2,EZ,ht-14),W3)              # cornice hood
    if kind=="brick":
        m=(a+b)/2; T=H(top_m); r1=H(top_m+1.3); r2=H(top_m+3.6); r3=H(top_m+4.6)
        g=[P(a,EZ,T),P(a+40,EZ,r1),P(m-150,EZ,r1),P(m-110,EZ,H(top_m+2.0)),P(m-100,EZ,r2),P(m-40,EZ,r2),P(m-30,EZ,r3),
           P(m+30,EZ,r3),P(m+40,EZ,r2),P(m+100,EZ,r2),P(m+110,EZ,H(top_m+2.0)),P(m+150,EZ,r1),P(b-40,EZ,r1),P(b,EZ,T)]
        st.poly(g,W2,True,occ=True)                                             # a stepped Dutch gable
        st.circle(*P(m,EZ,H(top_m+2.3)),0.55*M/(1+(EZ-1)*K),W3)
        oc=P(m,EZ,H(top_m+2.3)); orr=0.55*M/(1+(EZ-1)*K)                         # the oculus's glazing bars
        st.circle(*oc,orr*0.75,W4); st.line(oc[0]-orr*0.75,oc[1],oc[0]+orr*0.75,oc[1],W4); st.line(oc[0],oc[1]-orr*0.75,oc[0],oc[1]+orr*0.75,W4)
        chimney(a+30,EZ,r1,w=110,tall=160,pots=3)
    else:
        st.poly(front_q(a-20,b+20,EZ,H(top_m+0.5),H(top_m)),W2,True,occ=True)  # cornice
        mf=front_q(a+10,b-10,EZ,H(top_m+3.2),H(top_m+0.5))                   # slate mansard
        mf=[mix(mf[0],mf[1],0.04),mix(mf[1],mf[0],0.04),mf[2],mf[3]]
        st.poly(mf,W2,True,occ=True)
        for k in range(1,5): st.line(*mix(mf[3],mf[0],k/5),*mix(mf[2],mf[1],k/5),W4)
        for j in range(n):                                                     # dormers
            wx=a+(b-a)*(j+0.5)/n; ww=(b-a)/n*0.18
            dq=front_q(wx-ww,wx+ww,EZ,H(top_m+2.5),H(top_m+0.9)); st.poly(dq,W3,True,occ=True)
            st.poly([P(wx-ww*1.25,EZ,H(top_m+2.5)),P(wx,EZ,H(top_m+3.1)),P(wx+ww*1.25,EZ,H(top_m+2.5))],W3,True,occ=True)
            st.line(*mix(dq[0],dq[1],0.5),*mix(dq[3],dq[2],0.5),W4)
        chimney(b-150,EZ,H(top_m+3.2),w=100,tall=120,pots=2)
    st.poly(front_q(a+10,b-10,EZ,H(4.1),H(3.5)),W2,True)                   # fascia
    st.line(*P(a+40,EZ,H(3.8)),*P(b-40,EZ,H(3.8)),W4)
    nw=max(2,int((b-a)/220))
    for j in range(nw):                                                      # display windows and a door
        x0=a+30+(b-a-60)*j/nw; x1=a+30+(b-a-60)*(j+1)/nw
        if j==nw//2:
            dq=front_q(x0+40,x1-40,EZ,H(3.3),G); st.poly(dq,W3,True); shade(st,dq,deep=True)
        else:
            gq=front_q(x0+16,x1-16,EZ,H(3.3),H(0.7)); st.poly(gq,W3,True); shade(st,[gq[0],gq[1],mix(gq[1],gq[2],0.3),mix(gq[0],gq[3],0.3)])
            st.poly(front_q(x0+16,x1-16,EZ,H(0.7),G),W4,True)
end_house(XL-260,XL+360,17,"stucco",1)
end_house(XL+360,XL+900,16.5,"brick",2)
end_house(XL+900,XR+40,15.5,"stucco",3)
st.layer("turret")
tx=XR+40; tz=EZ-0.4                                                          # the corner turret
st.poly(front_q(tx,tx+300,tz,H(18),G),W2,True,occ=True)
st.poly([P(tx-20,tz,H(18)),P(tx+150,tz,H(24)),P(tx+320,tz,H(18))],W2,True,occ=True)
st.line(*P(tx+150,tz,H(24)),*P(tx+150,tz,H(25.2)),W3)
for f_ in range(4):
    hb=H(4.4+f_*3.1); st.poly(front_q(tx+100,tx+200,tz,hb-2.0*M,hb-0.3*M),W3,True)

# ===================================================================== the left side, far to near
def shopfront(x,z0,z1,h_top,dark=True,door=0.3):
    """A Victorian shopfront in wall plane x: pilasters, a fascia with a cornice, the stall riser and
    a recessed door; the glass is in shade."""
    fas=side_q(x,z0,z1,h_top,h_top+70); st.poly(fas,W2,True)
    st.poly(side_q(x,z0-0.03,z1+0.03,h_top-16,h_top),W3,True)
    gl=side_q(x,z0+0.08,z1-0.08,h_top+82,H(0.6)); st.poly(gl,W3,True)
    if dark: shade(st,gl,deep=True)
    st.poly(side_q(x,z0+0.08,z1-0.08,H(0.6),G),W3,True)
    for zz in (z0,z1): st.poly(side_q(x,zz-0.04,zz+0.04,h_top+70,G),W3,True)
    dz=z0+(z1-z0)*door
    st.poly(side_q(x,dz,dz+0.22,h_top+90,G),W2,True)

def lhouse(z0,z1,floors,style,seed,roof="parapet",gf_h=4.2,fl_h=3.2,cols=3,X=XL):
    r=random.Random(seed)
    top_m=gf_h+fl_h*floors+0.8
    st.layer(f"L{seed}")
    fac=side_q(X,z0,z1,H(top_m),G); st.poly(fac,W2,True,occ=True)
    st.poly(side_q(X,z0,z1,H(top_m-0.25),H(top_m-0.55)),W3,True)            # cornice
    st.line(*P(X,z0,H(top_m-0.7)),*P(X,z1,H(top_m-0.7)),W4)
    if roof=="parapet":
        st.poly(side_q(X,z0,z1,H(top_m+0.9),H(top_m)),W3,True,occ=True)       # parapet
    elif roof=="mansard":
        rf=[P(X,z0,H(top_m)),P(X,z1,H(top_m)),P(X-260,z1,H(top_m+3.0)),P(X-260,z0,H(top_m+3.0))]
        st.poly(rf,W2,True,occ=True)
        for k in range(1,7): st.line(*mix(rf[0],rf[3],k/7),*mix(rf[1],rf[2],k/7),W4)
        zd=(z0+z1)/2                                                         # a dormer
        DX=X-110
        dm=side_q(DX,zd-0.22,zd+0.22,H(top_m+2.3),H(top_m+1.2)); st.poly(dm,W3,True,occ=True)
        st.poly([P(DX,zd-0.26,H(top_m+2.3)),P(DX,zd,H(top_m+3.0)),P(DX,zd+0.26,H(top_m+2.3))],W3,True,occ=True)
        sash(st,side_q(DX,zd-0.13,zd+0.13,H(top_m+2.15),H(top_m+1.3)),2,2,0,side="left",sill=False,lintel=False)
    elif roof=="gable":
        zm=(z0+z1)/2
        st.poly([P(X,z0,H(top_m)),P(X,zm,H(top_m+3.2)),P(X,z1,H(top_m))],W2,True,occ=True)
        st.poly(side_q(X,zm-0.12,zm+0.12,H(top_m+1.6),H(top_m+0.4)),W4,True)
        st.line(*P(X,zm,H(top_m+3.2)),*P(X,zm,H(top_m+3.8)),W3)            # finial
    for fl in range(floors):
        hb=H(gf_h+fl_h*fl); ht=H(gf_h+fl_h*(fl+1))
        st.line(*P(X,z0,hb),*P(X,z1,hb),W3 if fl==0 else W4)
        for j in range(cols):
            a=z0+(z1-z0)*(j+0.28)/cols; b=z0+(z1-z0)*(j+0.72)/cols
            q=side_q(X,a,b,ht+0.5*M,hb-0.55*M)
            if style=="stucco":
                st.poly(side_q(X,a-0.03,b+0.03,ht+0.2*M,ht+0.4*M),W4,True)   # hood moulding
            sash(st,q,2,3,0.36,side="left",reveal=0.2,sill=True,lintel=(style!="stucco"))
    if style=="brick":
        bricks(st,fac,40,12,near=lambda u,v: 0.55 if (u<0.12 or u>0.88) else 0.06,seed=seed)
    shopfront(X,z0+0.05,z1-0.05,H(gf_h)+60,door=0.15+r.random()*0.5)

XS=XL+170                         # the far houses stand forward of the corner house: the building line steps out
lhouse(8.2,ZE,3,"brick",17,roof="gable",cols=3,X=XS)
lhouse(7.2,8.2,4,"stucco",16,roof="mansard",cols=2,X=XS)
lhouse(6.3,7.2,3,"brick",15,roof="parapet",cols=2,X=XS)
lhouse(5.4,6.3,4,"stucco",14,roof="mansard",cols=2,X=XS)
lhouse(4.5,5.4,3,"brick",13,roof="parapet",cols=2,X=XS)
# the end wall where the building line steps out, toward us: brick, a parapet and a big chimney stack
st.layer("L-step")
tm=4.2+3.2*3+0.8
ew=front_q(XL-40,XS,4.5,H(tm+0.9),G); st.poly(ew,W2,True,occ=True)
st.poly(front_q(XL-50,XS+8,4.5,H(tm+1.1),H(tm+0.9)),W3,True,occ=True)       # coping
bricks(st,front_q(XL-40,XS,4.5,H(tm+0.9),H(4.8)),44,3,near=lambda u,v:0.5 if u>0.6 else 0.15,seed=9)
shade(st,front_q(XL-40,XS,4.5,H(4.8),G))                                    # the shop's return, in shadow
chimney(XL+10,4.5,H(tm+1.1),w=130,tall=int(2.2*M),pots=3,side=1)
for k in range(2): st.line(*P(XL-40,4.5,H(4.8+(k+1)*3.2)),*P(XS,4.5,H(4.8+(k+1)*3.2)),W4)
# a pub sign hanging from a scrolled bracket
st.layer("pubsign")
bz=6.8; bk0=P(XS,bz,H(5.0)); bk1=P(XS+220,bz,H(5.0))
st.line(*bk0,*bk1,W3); st.curve(f"M{bk0[0]} {P(XS,bz,H(4.3))[1]}Q{mix(bk0,bk1,0.4)[0]} {bk0[1]} {bk1[0]} {bk1[1]}",W4)
st.poly(front_q(XS+120,XS+230,bz,H(4.9),H(3.7)),W2,True,occ=True)
st.poly(front_q(XS+132,XS+218,bz,H(4.8),H(3.8)),W4,True)

# the near corner house: rusticated stone ground floor, window boxes, a balcony on brackets, brick above
st.layer("L-near")
z0,z1=0.9,4.5
fac=side_q(XL,z0,z1,H(16),G); st.poly(fac,W1,True,occ=True)
bricks(st,side_q(XL,z0,z1,H(16),H(8.2)),46,30,near=lambda u,v: 0.6 if (u>0.9 or v<0.15) else 0.05,seed=21)
for k in range(1,9):                                                         # rusticated ground floor
    st.line(*P(XL,z0,H(k*0.5)),*P(XL,z1,H(k*0.5)),W4)
st.poly(side_q(XL,z0,z1,H(4.6),H(4.2)),W2,True)                              # plinth course under the windows
for k in range(9): st.line(*P(XL,z0+(z1-z0)*k/9,H(4.2)),*P(XL,z0+(z1-z0)*k/9,H(4.6)),W4)
st.layer("L-near-win")
for a,b in ((1.2,1.95),(2.35,3.0)):                                          # ground-floor windows
    st.occ(side_q(XL,a,b,H(3.6),H(0.8)))
    sash(st,side_q(XL,a,b,H(3.6),H(0.8)),2,3,0.3,side="left",reveal=0.22,lintel=False)
ad0,ad1=3.35,4.05                                                            # the arched door with a fanlight
ap=arch_pts(XL,ad0,ad1,H(2.9)); st.poly([P(XL,ad0,G)]+ap+[P(XL,ad1,G)],W1,True,occ=True)
inner=arch_pts(XL,ad0+0.06,ad1-0.06,H(2.9))
st.poly(inner,W3)
shade(st,[P(XL,ad0+0.06,G)]+inner+[P(XL,ad1-0.06,G)],deep=True)
c=P(XL,(ad0+ad1)/2,H(2.9))
for k in range(1,6): st.line(*c,*inner[k*2],W4)
rise=(ad1-ad0)/2/ZM*M
kz=(ad0+ad1)/2; st.poly(side_q(XL,kz-0.06,kz+0.06,H(2.9)-rise-20,H(2.9)-rise+40),W2,True)   # keystone
pl=side_q(XL,2.04,2.3,H(3.5),H(3.0)); st.poly(pl,W2,True,occ=True)           # the street-name plate
st.poly(side_q(XL,2.06,2.28,H(3.45),H(3.05)),W4,True)
for k,(a,b) in enumerate(((2.09,2.25),(2.09,2.2))): st.line(*P(XL,a,H(3.33-k*0.17)),*P(XL,b,H(3.33-k*0.17)),W3)
for a,b in ((1.25,1.95),(2.4,3.05),(3.5,4.1)):                               # first floor and its window boxes
    sash(st,side_q(XL,a,b,H(7.6),H(5.0)),2,3,0.34,side="left",reveal=0.2,sill=False)
for fl,(hb,ht) in enumerate(((H(8.6),H(11.6)),(H(12.4),H(15.0)))):           # the upper floors
    for a,b in ((1.3,1.95),(2.45,3.05),(3.55,4.1)):
        sash(st,side_q(XL,a,b,ht,hb-30),2,3 if fl<1 else 2,0.34,side="left",reveal=0.2,sill=(fl>0))
        if fl==0: st.poly(side_q(XL,a-0.06,b+0.06,ht-60,ht-20),W3,True)
for k,(a,b) in enumerate(((1.25,1.95),(2.4,3.05),(3.5,4.1))):                # window boxes, each in its own layer
    st.layer(f"box{k}")
    BX=XL+60
    bx=[P(BX,a-0.04,H(4.98)),P(BX,b+0.04,H(4.98)),P(BX,b+0.04,H(4.55)),P(BX,a-0.04,H(4.55))]
    st.poly([P(XL,a-0.04,H(4.98)),bx[0],bx[3],P(XL,a-0.04,H(4.55))],W3,True,occ=True)   # the box's end
    st.poly(bx,W2,True,occ=True)
    st.line(*mix(bx[0],bx[3],0.25),*mix(bx[1],bx[2],0.25),W4)
    for u in (0.33,0.66): st.line(*mix(mix(bx[0],bx[1],u),mix(bx[3],bx[2],u),0.35),*mix(mix(bx[0],bx[1],u),mix(bx[3],bx[2],u),1),W4)
    n=7                                                                      # a tidy bank of geraniums along the box
    pts=[P(BX-6,a+(b-a)*j/n,H(5.05+0.12*(j%2))) for j in range(n+1)]
    d=f"M{bx[0][0]} {bx[0][1]}"
    for j in range(n):
        p0,p1=pts[j],pts[j+1]; m_=((p0[0]+p1[0])/2,min(p0[1],p1[1])-(abs(p1[0]-p0[0])+abs(p1[1]-p0[1]))*0.45)
        d+=f"Q{m_[0]} {m_[1]} {p1[0]} {p1[1]}"
    d+=f"L{bx[1][0]} {bx[1][1]}"
    st.curve(d,W3); st.d.occ_poly(st.Ts([bx[0]]+[(p[0],p[1]-6) for p in pts]+[bx[1]]))
    for j in range(1,n,2):
        c=mix(pts[j],pts[j+1],0.5); rr=0.06*M/(1+(a-1)*K); st.circle(c[0],c[1]-rr*1.3,rr,W4)
    for zz in (a+0.05,b-0.02):                                               # ivy trailing over the box
        t0=P(BX,zz,H(4.6)); rr=0.3*M/(1+(zz-1)*K)
        st.curve(f"M{t0[0]} {t0[1]}Q{t0[0]+rr*0.25} {t0[1]+rr*0.6} {t0[0]-rr*0.05} {t0[1]+rr*1.1}",W4)
st.layer("L-near-band")                                                      # a stone sill course under the second floor
st.poly(side_q(XL,0.9,4.5,H(8.6),H(8.25)),W2,True,occ=True)
st.line(*P(XL,0.9,H(8.5)),*P(XL,4.5,H(8.5)),W4)
st.layer("L-near-cornice")
rf=[P(XL,0.9,H(16.4)),P(XL,4.5,H(16.4)),P(XL-330,4.5,H(19.6)),P(XL-330,0.9,H(19.6))]          # slate mansard behind
st.poly(rf,W2,True,occ=True)
for k in range(1,8): st.line(*mix(rf[0],rf[3],k/8),*mix(rf[1],rf[2],k/8),W4)
for zd in (1.6,2.7,3.8):                                                     # dormers
    DX=XL-140
    st.poly(side_q(DX,zd-0.24,zd+0.24,H(18.6),H(17.0)),W2,True,occ=True)
    st.poly([P(DX,zd-0.3,H(18.6)),P(DX,zd,H(19.5)),P(DX,zd+0.3,H(18.6))],W2,True,occ=True)
    sash(st,side_q(DX,zd-0.15,zd+0.15,H(18.4),H(17.15)),2,2,0,side="left",sill=False,lintel=False)
for zc in (1.05,4.2): chimney(XL-420,zc,H(19.6),w=130,tall=170,pots=4)
st.poly([P(XL,0.9,H(16)),P(XL,4.5,H(16)),P(XL+120,4.5,H(16.4)),P(XL+120,0.9,H(16.4))],W2,True,occ=True)
for k in range(30):
    zb=0.95+3.5*k/29; st.poly(side_q(XL,zb,zb+0.04,H(15.9),H(15.6)),W4,True)

# ===================================================================== the right side
st.layer("R-far")
def rhouse(z0,z1,floors,seed,cols=2):
    top_m=4.2+3.2*floors+0.8
    fac=side_q(XR,z0,z1,H(top_m),G); st.poly(fac,W2,True,occ=True)
    bricks(st,fac,36,10,near=lambda u,v: 0.5 if (u<0.12 or u>0.88) else 0.05,seed=seed)
    st.poly(side_q(XR,z0,z1,H(top_m-0.25),H(top_m-0.55)),W3,True)
    st.poly(side_q(XR,z0,z1,H(top_m+0.9),H(top_m)),W3,True,occ=True)
    chimney(XR+190,z0+0.25,H(top_m+0.9),w=110,tall=130,pots=3,side=-1)
    for fl in range(floors):
        hb=H(4.2+3.2*fl); ht=H(4.2+3.2*(fl+1))
        for j in range(cols):
            a=z0+(z1-z0)*(j+0.28)/cols; b=z0+(z1-z0)*(j+0.72)/cols
            sash(st,side_q(XR,a,b,ht+0.5*M,hb-0.55*M),2,3,0.36,side="right",reveal=0.2)
    shopfront(XR,z0+0.05,z1-0.05,H(4.2)+60,door=0.6)
rhouse(8.4,ZE,3,31); rhouse(7.6,8.4,4,32)

# a plane tree on the right pavement of the far street, its trunk in an iron guard
st.layer("tree")
zt,xt=7.6,XR-250
trunk=[P(xt-24,zt,G),P(xt+24,zt,G),P(xt+16,zt,H(5.2)),P(xt-16,zt,H(5.2))]
st.poly(trunk,W2,True,occ=True)
for dx,dh in ((-170,7.6),(0,8.4),(170,7.4)):                                 # boughs into the crown
    b0=P(xt,zt,H(4.6)); b1=P(xt+dx,zt,H(dh)); m_=P(xt+dx*0.3,zt,H(dh-1.4))
    st.curve(f"M{b0[0]} {b0[1]}Q{m_[0]} {m_[1]} {b1[0]} {b1[1]}",W3)
gd=front_q(xt-50,xt+50,zt,H(1.4),G); st.poly(gd,W3,True)                     # tree guard
for u in (0.25,0.5,0.75): st.line(*mix(gd[0],gd[1],u),*mix(gd[3],gd[2],u),W4)
for k,(dx,dh,rx,ry) in enumerate(((-150,8.4,1.9,1.4),(160,8.2,1.9,1.4),(0,9.6,2.5,1.8))):
    st.layer(f"crown{k}")
    c=P(xt+dx,zt,H(dh)); r_=M/(1+(zt-1)*K)
    lib.leafy(st.d,*st.T(*c),rx*r_*st.S,ry*r_*st.S,seed=30+k)

st.layer("R-main")                                                           # the cream arcaded building
z0,z1=0.85,7.6
TOP=H(18.6)
st.poly(side_q(XR,z0,z1,TOP,G),W1,True,occ=True)
bays=[z0+0.25+k*0.95 for k in range(8) if z0+0.25+k*0.95+0.6<z1]
st.poly(side_q(XR,z0,z1,H(4.6),H(4.2)),W2,True)
st.poly(side_q(XR,z0,z1,H(11.4),H(11.1)),W3,True)
st.poly(side_q(XR,z0,z1,H(15.2),H(14.9)),W3,True)
for k in range(len(bays)-1):                                                 # rusticated piers between the arches
    for hh in (0.6,1.2,1.8,2.4,3.0,3.6):
        st.line(*P(XR,bays[k]+0.62,H(hh)),*P(XR,bays[k+1]-0.02,H(hh)),W4)
for k,b in enumerate(bays):
    a,c=b,b+0.6; rise=(c-a)/2/ZM*M
    st.poly([P(XR,a,G)]+arch_pts(XR,a,c,H(3.4))+[P(XR,c,G)],W2,True)          # arched shop opening
    gl=[P(XR,a+0.06,H(0.5))]+arch_pts(XR,a+0.06,c-0.06,H(3.4))+[P(XR,c-0.06,H(0.5))]
    st.poly(gl,W3,True)
    lun=arch_pts(XR,a+0.06,c-0.06,H(3.4)); shade(st,[P(XR,a+0.06,H(3.4))]+lun+[P(XR,c-0.06,H(3.4))],deep=True)   # dark fanlight
    st.line(*P(XR,a+0.06,H(3.4)),*P(XR,c-0.06,H(3.4)),W3)
    for u in (1/3,2/3): st.line(*P(XR,a+0.06+(c-a-0.12)*u,H(0.5)),*P(XR,a+0.06+(c-a-0.12)*u,H(3.4)),W4)
    st.line(*P(XR,a+0.06,H(1.0)),*P(XR,c-0.06,H(1.0)),W4)
    shade(st,side_q(XR,a+0.06,a+0.14,H(3.4),H(0.5)))
    kq=[P(XR,(a+c)/2-0.05,H(3.4)-rise-14),P(XR,(a+c)/2+0.05,H(3.4)-rise-14),P(XR,(a+c)/2+0.035,H(3.4)-rise+34),P(XR,(a+c)/2-0.035,H(3.4)-rise+34)]
    st.poly(kq,W3,True); st.d.occ_poly(st.Ts(kq))                           # keystone
    ap=arch_pts(XR,a+0.06,c-0.06,H(8.8))                                     # round-headed first-floor window
    st.poly([P(XR,a+0.06,H(5.2))]+ap+[P(XR,c-0.06,H(5.2))],W2,True)
    st.poly([P(XR,a+0.12,H(5.3))]+arch_pts(XR,a+0.12,c-0.12,H(8.8))+[P(XR,c-0.12,H(5.3))],W4,True)
    st.line(*P(XR,(a+c)/2,H(5.3)),*P(XR,(a+c)/2,H(8.8)),W4)
    for hh in (6.6,8.0): st.line(*P(XR,a+0.12,H(hh)),*P(XR,c-0.12,H(hh)),W4)
    st.poly(side_q(XR,a,c,H(5.2),H(4.95)),W3,True)
    sash(st,side_q(XR,a+0.08,c-0.08,H(14.2),H(11.9)),2,3,0.34,side="right",reveal=0.18)
    st.poly(side_q(XR,a,c,H(14.6),H(14.3)),W3,True)
    sash(st,side_q(XR,a+0.12,c-0.12,H(17.4),H(15.8)),2,2,0.0,side="right",reveal=0.18,sill=False,lintel=False)
    pz=b-0.17
    if pz>z0: st.poly(side_q(XR,pz-0.06,pz+0.06,H(18.0),H(4.6)),W3,True)     # pilasters
st.layer("R-main-cornice")
sof=[P(XR,z0,TOP),P(XR,z1,TOP),P(XR-140,z1,H(19.0)),P(XR-140,z0,H(19.0))]
st.poly(sof,W2,True,occ=True)
shade(st,[sof[0],sof[1],mix(sof[1],sof[2],0.45),mix(sof[0],sof[3],0.45)])     # the soffit's shadow near the wall
for k in range(34):                                                          # modillions under the cornice
    zb=z0+0.12+(z1-z0-0.24)*k/33
    st.poly([P(XR,zb,TOP),P(XR,zb+0.05,TOP),P(XR-110,zb+0.05,H(18.9)),P(XR-110,zb,H(18.9))],W4,True,occ=True)
st.poly([P(XR-140,z0,H(19.0)),P(XR-140,z1,H(19.0)),P(XR-140,z1,H(19.4)),P(XR-140,z0,H(19.4))],W2,True,occ=True)
for k in range(60):
    zb=z0+0.05+(z1-z0-0.1)*k/59; st.poly(side_q(XR,zb,zb+0.035,H(18.5),H(18.2)),W4,True)
shade(st,side_q(XR,z0,z1,H(18.6),H(18.3)))

st.layer("lamp")                                                             # a London street lamp
lz=3.0; lx=XR-180
st.poly([P(lx-12,lz,G),P(lx+12,lz,G),P(lx+7,lz,H(3.4)),P(lx-7,lz,H(3.4))],W2,True,occ=True)
st.poly(front_q(lx-26,lx+26,lz,H(0.5),G),W2,True,occ=True)
st.poly(front_q(lx-18,lx+18,lz,H(0.9),H(0.5)),W3,True,occ=True)
st.poly(front_q(lx-24,lx+24,lz,H(3.5),H(3.4)),W3,True,occ=True)
st.line(*P(lx-40,lz,H(3.15)),*P(lx+40,lz,H(3.15)),W3)                       # the ladder bar
lan=[P(lx-40,lz,H(3.6)),P(lx+40,lz,H(3.6)),P(lx+52,lz,H(4.4)),P(lx-52,lz,H(4.4))]
st.poly(lan,W2,True,occ=True)
for u in (0.33,0.66): st.line(*mix(lan[0],lan[1],u),*mix(lan[3],lan[2],u),W4)
st.poly([P(lx-60,lz,H(4.4)),P(lx+60,lz,H(4.4)),P(lx,lz,H(4.85))],W2,True,occ=True)
st.line(*P(lx,lz,H(4.85)),*P(lx,lz,H(5.0)),W3)

def bollard(x,z):
    """A black cast-iron bollard: a flared foot, a tapering shaft, a collar and a domed cap."""
    s=[P(x-30,z,G),P(x+30,z,G),P(x+22,z,H(0.2)),P(x+16,z,H(0.78)),P(x-16,z,H(0.78)),P(x-22,z,H(0.2))]
    st.poly(s,W2 if z<3 else W3,True,occ=True)
    shade(st,[mix(s[0],s[1],0.6),s[1],s[2],s[3],mix(s[4],s[3],0.6)],deep=True)
    st.poly(front_q(x-22,x+22,z,H(0.86),H(0.78)),W3,True,occ=True)
    c=P(x,z,H(0.86)); r=22/z
    st.curve(f"M{c[0]-r} {c[1]}Q{c[0]-r} {c[1]-r*1.3} {c[0]} {c[1]-r*1.3}Q{c[0]+r} {c[1]-r*1.3} {c[0]+r} {c[1]}",W3)
    st.d.occ_circle(*st.T(c[0],c[1]-r*0.5),r*st.S)
    if z<3: st.line(*P(x-18,z,H(0.35)),*P(x+18,z,H(0.35)),W4)
# a small single-stroke capital font for the fingerpost (glyphs on a 4 x 6 grid, y down)
GLYPHS={
 "C":[[(4,1),(3,0),(1,0),(0,1),(0,5),(1,6),(3,6),(4,5)]],
 "O":[[(1,0),(3,0),(4,1),(4,5),(3,6),(1,6),(0,5),(0,1),(1,0)]],
 "V":[[(0,0),(2,6),(4,0)]],
 "E":[[(4,0),(0,0),(0,6),(4,6)],[(0,3),(3,3)]],
 "N":[[(0,6),(0,0),(4,6),(4,0)]],
 "T":[[(0,0),(4,0)],[(2,0),(2,6)]],
 "G":[[(4,1),(3,0),(1,0),(0,1),(0,5),(1,6),(3,6),(4,5),(4,3.4),(2.4,3.4)]],
 "A":[[(0,6),(2,0),(4,6)],[(0.7,4),(3.3,4)]],
 "R":[[(0,6),(0,0),(3,0),(4,1),(4,2),(3,3),(0,3)],[(2,3),(4,6)]],
 "D":[[(0,0),(2.5,0),(4,1.5),(4,4.5),(2.5,6),(0,6),(0,0)]],
 "S":[[(4,1),(3,0),(1,0),(0,1),(0,2),(1,3),(3,3),(4,4),(4,5),(3,6),(1,6),(0,5)]],
 "H":[[(0,0),(0,6)],[(4,0),(4,6)],[(0,3),(4,3)]],
 "B":[[(0,0),(3,0),(4,1),(4,2),(3,3),(0,3)],[(3,3),(4,4),(4,5),(3,6),(0,6),(0,0)]],
 "I":[[(1,0),(1,6)],[(0,0),(2,0)],[(0,6),(2,6)]],
}
def text_width(txt,u): return sum((3 if c==" " else (2 if c=="I" else 4)+1.7) for c in txt)*u-1.7*u
def letters(txt,x0,z,ytop,u):
    """Stroked capitals facing the viewer at depth z: x0, ytop in near-plane photo px, u = grid unit."""
    x=x0
    for c in txt:
        if c==" ": x+=3*u; continue
        for stroke in GLYPHS[c]:
            pts=[P(x+gx*u,z,ytop+gy*u) for gx,gy in stroke]
            st.poly(pts,W4)
        x+=((2 if c=="I" else 4)+1.7)*u

def fingerpost():
    """A Westminster fingerpost: a slender fluted post on a plinth with a collar and a ball-and-spike
    finial, carrying three pointed arms lettered in stroked capitals."""
    fz=1.8; fx=XL+560
    post=[P(fx-10,fz,G),P(fx+10,fz,G),P(fx+7,fz,H(4.0)),P(fx-7,fz,H(4.0))]
    st.poly(post,W2,True,occ=True)
    shade(st,[mix(post[0],post[1],0.55),post[1],post[2],mix(post[3],post[2],0.55)],deep=True)
    st.poly(front_q(fx-20,fx+20,fz,H(0.55),G),W2,True,occ=True)                # plinth
    st.poly(front_q(fx-15,fx+15,fz,H(0.7),H(0.55)),W3,True,occ=True)           # collar
    st.poly(front_q(fx-12,fx+12,fz,H(4.08),H(4.0)),W3,True,occ=True)
    c=P(fx,fz,H(4.2)); st.circle(*c,13/(1+(fz-1)*K),W2); st.d.occ_circle(*st.T(*c),13/(1+(fz-1)*K)*st.S)
    st.line(*P(fx,fz,H(4.3)),*P(fx,fz,H(4.5)),W3)                             # finial spike
    u=2.5; capH=6*u
    for d,top,txt in ((-1,3.8,"COVENT GARDEN"),(1,3.48,"SOHO"),(-1,3.16,"BIG BEN")):
        tw=text_width(txt,u); L=tw+30; t=H(top); b_=t+capH+9
        a=fx+d*10; e=fx+d*(10+L)
        arm=[P(a,fz,t),P(e,fz,t),P(e+d*14,fz,(t+b_)/2),P(e,fz,b_),P(a,fz,b_)]
        st.poly(arm,W2,True,occ=True)
        x0=(a+d*14) if d>0 else (e+14)
        letters(txt,x0,fz,t+4.5,u)

# ===================================================================== bollards and the fingerpost, far to near
for z in (7.4,5.0,3.3,2.15):                                                 # a few bollards, well spaced
    st.layer(f"bollard-l{z}"); bollard(XL+420,z)
    st.layer(f"bollard-r{z}"); bollard(XR-420,z+0.3)
st.layer("fingerpost"); fingerpost()

# ===================================================================== the telephone kiosk
def kiosk(x,z,dz=0.23):
    """A K6 kiosk: the domed roof with its crown, the blank header panels, the glazed door with eight
    rows of small panes, the shaded side and the plinth."""
    kw=0.92*M
    sideq=side_q(x+kw,z,z+dz,H(2.35),G)
    st.poly(sideq,W2,True,occ=True); shade(st,sideq)
    sa,sb=P(x+kw,z,H(2.35)),P(x+kw,z+dz,H(2.35)); sm=P(x+kw,z+dz/2,H(2.62))   # the domed top of the side
    sc_=(2*sm[0]-(sa[0]+sb[0])/2,2*sm[1]-(sa[1]+sb[1])/2)
    st.curve(f"M{sa[0]} {sa[1]}Q{sc_[0]} {sc_[1]} {sb[0]} {sb[1]}",W2)
    st.d.occ_poly(st.Ts([sa,sc_,sb]))
    hp=side_q(x+kw,z+0.03,z+dz-0.03,H(2.3),H(2.12)); st.poly(hp,W3,True)       # the side's header panel
    gl=side_q(x+kw,z+0.035,z+dz-0.035,H(2.0),H(0.55)); st.poly(gl,W3,True)
    for k in range(1,8): st.line(*mix(gl[0],gl[3],k/8),*mix(gl[1],gl[2],k/8),W4)
    for k in (1,2): st.line(*mix(gl[0],gl[1],k/3),*mix(gl[3],gl[2],k/3),W4)
    fr=front_q(x,x+kw,z,H(2.35),G); st.poly(fr,W1,True,occ=True)
    top=P(x+kw/2,z,H(2.62)); l=P(x-6,z,H(2.35)); r=P(x+kw+6,z,H(2.35))
    ctl=(top[0],2*top[1]-l[1])
    st.curve(f"M{l[0]} {l[1]}Q{ctl[0]} {ctl[1]} {r[0]} {r[1]}",W1)
    st.d.occ_poly(st.Ts([mix(mix(l,ctl,t/10),mix(ctl,r,t/10),t/10) for t in range(11)]))
    cr=P(x+kw/2,z,H(2.55)); s=10/z                                           # crown
    st.curve(f"M{cr[0]-s*1.4} {cr[1]}L{cr[0]-s*1.2} {cr[1]-s*1.2}L{cr[0]-s*0.5} {cr[1]-s*0.6}L{cr[0]} {cr[1]-s*1.6}L{cr[0]+s*0.5} {cr[1]-s*0.6}L{cr[0]+s*1.2} {cr[1]-s*1.2}L{cr[0]+s*1.4} {cr[1]}Z",W3)
    st.poly(front_q(x+12,x+kw-12,z,H(2.3),H(2.12)),W2,True)                  # header panel
    st.poly(front_q(x+24,x+kw-24,z,H(2.27),H(2.15)),W4,True)
    st.poly(front_q(x+14,x+kw-14,z,H(2.06),H(0.42)),W2,True)                 # door
    g=front_q(x+26,x+kw-26,z,H(2.0),H(0.55)); st.poly(g,W3,True)
    for k in range(1,8): st.line(*mix(g[0],g[3],k/8),*mix(g[1],g[2],k/8),W4)
    for k in (1,2): st.line(*mix(g[0],g[1],k/3),*mix(g[3],g[2],k/3),W4)
    st.poly(front_q(x+kw-24,x+kw-16,z,H(1.3),H(1.05)),W3,True)               # door handle
    st.poly(front_q(x,x+kw,z,H(0.42),G),W2,True)                             # plinth
    st.poly(front_q(x+14,x+kw-14,z,H(0.36),H(0.08)),W4,True)
    for u in (0.1,0.9): st.line(*mix(fr[0],fr[1],u),*mix(fr[3],fr[2],u),W4)  # corner posts
st.layer("kiosk"); kiosk(XL+330,1.12)

save(st,"london")
