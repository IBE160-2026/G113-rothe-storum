# Reference photo: File:Rue des Immeubles-Industriels, Paris, Looking South.jpg by Poulpy (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Rue_des_Immeubles-Industriels,_Paris,_Looking_South.jpg
# Rue des Immeubles-Industriels: two matching rows of stone apartment houses with tall windows,
# iron balconies on the second and fifth floors, shopfronts and mansard roofs, in one-point perspective.
# The photo gives the street's layout and rhythm; the drawing is laid out in its own design space
# (1500 units wide, 4 per canvas pixel) so the roofs fit above the Arrival sheet, and drawn as an ink
# illustration after the Copenhagen recipe. The rows of parked cars are left out; a café terrace, a
# street lamp and a bike stand in for the street life, with café terraces and parasols added on
# Christian's request (2026-11-29). No lettering on the shopfronts or parasols.
# Reworked on the owner's feedback (2026-11-30): mansards in slate courses with a zinc roll, firewalls
# and chimney stacks with caps and pots, dormers with pediments and cheeks; the continuous balconies
# kept, made shallow, each on its own slab with consoles, hiding the windows behind their railings; glazed café fronts with fascia boards,
# transoms, doors and half curtains; bottles, glasses, cups, croissants and baguettes on the tables.
from streetlib import *
import random
st=Street(1500)
VX,VY=750,640
op=OnePoint(st,(VX,VY))
R=random.Random(4)
L,RT=300,1200                      # the two house fronts at the picture plane
GROUND=1000                        # pavement level at the picture plane
CORN=232; MANS_TOP=60              # main cornice and the top of the mansard
FLOORS=[1000,780,643,506,369,CORN] # shop floor, then four storeys
BAL=(643,369)                      # continuous balconies sit on these floors
Z0=0.6                             # the houses start at the canvas edges
ZS=[0.62+0.28*k for k in range(60) if 0.62+0.28*k<14]
ZEND=13.0

def q(x,z0,z1,h0,h1): return [op.P(x,z0,h0),op.P(x,z1,h0),op.P(x,z1,h1),op.P(x,z0,h1)]
def wide(x,z0,z1): return abs(op.P(x,z1,500)[0]-op.P(x,z0,500)[0])*st.S
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)

# ======================================================== sky and the house that closes the street
st.back()
bird(700,120,1.6); bird(742,146,1.2); bird(810,96,1.0)
far=[op.P(L,ZEND,MANS_TOP-30),op.P(RT,ZEND,MANS_TOP-30),op.P(RT,ZEND,GROUND),op.P(L,ZEND,GROUND)]
st.poly(far,W2,True)
fx0,fy0=far[0]; fx1,fy1=far[2]
for i in range(6):
    for j in range(7):
        x=fx0+(fx1-fx0)*(j+0.3)/7; y=fy0+(fy1-fy0)*(0.12+i*0.13)
        st.poly([(x,y),(x+(fx1-fx0)*0.06,y),(x+(fx1-fx0)*0.06,y+(fy1-fy0)*0.07),(x,y+(fy1-fy0)*0.07)],W4,True)
st.line(fx0,fy0+(fy1-fy0)*0.08,fx1,fy0+(fy1-fy0)*0.08,W4)

# ======================================================== the street floor: pavements, kerbs, cobbled road
st.layer("street")
for x in (420,1080):
    st.poly([op.P(x,Z0,GROUND),op.P(x,ZEND,GROUND)],W2)                     # kerb top edge
    st.poly([op.P(x,Z0,GROUND+18),op.P(x,ZEND,GROUND+18)],W3)               # kerb foot
    shade(st,[op.P(x,Z0,GROUND),op.P(x,ZEND,GROUND),op.P(x,ZEND,GROUND+18),op.P(x,Z0,GROUND+18)])
stones(st,op.P(420,0.8,GROUND+18),op.P(1080,0.8,GROUND+18),op.P(420,ZEND,GROUND+18),op.P(1080,ZEND,GROUND+18),rows=34,per_row=18,seed=3,min_h=2.0)
for z in [0.6+0.4*k for k in range(1,34)]:                                     # paving joints on the pavements
    if z>ZEND: break
    st.line(*op.P(L,z,GROUND),*op.P(420,z,GROUND),W4); st.line(*op.P(1080,z,GROUND),*op.P(RT,z,GROUND),W4)

# ======================================================== the two rows of houses
PW=[z for i,z in enumerate(ZS) if i%2==0 and z<ZEND-0.4]     # party walls: each house is two bays wide
def mx(X,side,h):
    """Where the mansard's slope is at height h (between the cornice and the top line)."""
    return X+side*120*(CORN-10-h)/(CORN-10-MANS_TOP)
def roof(X,side):
    """The mansard of one row: its slate plane in courses, a zinc roll along the top, firewalls on the
    party walls and chimney stacks with a corbelled cap and clay pots. Drawn before the dormers and
    the facade, so the dormers in front hide what lies behind them."""
    mans=X+side*120
    m0=[op.P(X,Z0,CORN-10),op.P(X,ZEND,CORN-10),op.P(mans,ZEND,MANS_TOP),op.P(mans,Z0,MANS_TOP)]
    st.poly(m0,W2,True)
    for k in range(1,6):                                                          # slate courses
        h=CORN-10-(CORN-10-MANS_TOP)*k/6; x_=mx(X,side,h)
        st.line(*op.P(x_,Z0,h),*op.P(x_,ZEND,h),W4)
    st.line(*op.P(mans,Z0,MANS_TOP-7),*op.P(mans,ZEND,MANS_TOP-7),W3)             # zinc roll on the top edge
    for z in PW:
        far_=z>=8
        st.line(*op.P(X,z,CORN-10),*op.P(mans,z,MANS_TOP),W3)                    # firewall up the slope
        if not far_:
            st.line(*op.P(X,z+0.022,CORN-10),*op.P(mans,z+0.022,MANS_TOP),W4)
        if z<8:                                                                   # chimney stack on the firewall
            big=z<3; top=MANS_TOP-118
            c=[op.P(mans,z-0.03,MANS_TOP),op.P(mans,z+0.055,MANS_TOP),op.P(mans,z+0.055,top),op.P(mans,z-0.03,top)]
            st.poly(c,W2 if big else W3,True)
            shade(st,[quadpt(c,0.62,0),quadpt(c,1,0),quadpt(c,1,1),quadpt(c,0.62,1)])
            cap=[op.P(mans,z-0.04,top),op.P(mans,z+0.065,top),op.P(mans,z+0.065,top-14),op.P(mans,z-0.04,top-14)]
            st.poly(cap,W3 if big else W4,True)                                    # corbelled cap
            if big: st.line(*quadpt(c,0,0.86),*quadpt(c,1,0.86),W4)
            for k_ in ((0.2,0.45,0.7) if big else (0.3,0.65)):                      # clay pots
                b_=quadpt(cap,k_,1); w_=(8 if big else 5)*(1/z)*0.9; h_=(26 if big else 18)/z
                st.poly([(b_[0]-w_/2,b_[1]),(b_[0]+w_/2,b_[1]),(b_[0]+w_/2*0.8,b_[1]-h_),(b_[0]-w_/2*0.8,b_[1]-h_)],W3 if big else W4,True)
                if big: st.line(b_[0]-w_*0.55,b_[1]-h_,b_[0]+w_*0.55,b_[1]-h_,W3)
def dormers(X,side):
    """A dormer in each bay of the mansard: a front with its window rising from the slope, a little
    triangular pediment roof with its ridge running back into the mansard, and the cheek facing us."""
    xf=X+side*22                                                                  # dormer front, set back from the wall
    hs=CORN-10-(CORN-10-MANS_TOP)*22/120                                          # where that front meets the slope
    ht,ha=112,80                                                                  # window head, pediment apex
    xb=mx(X,side,ht); xr=mx(X,side,ha)
    for i,z in enumerate(ZS[:-1]):
        z1=ZS[i+1]; zc=(z+z1)/2; ww=0.042*(1+0.02*z)
        if z>=5 or wide(X,zc-ww,zc+ww)<1.6: break
        big=z<3; w1=W2 if big else W3; w2=W3 if big else W4
        a,b=zc-ww*0.85,zc+ww*0.85; e=ww*0.18
        near=a if True else b
        front=[op.P(xf,a,ht),op.P(xf,b,ht),op.P(xf,b,hs),op.P(xf,a,hs)]
        ped=[op.P(xf,a-e,ht),op.P(xf,zc,ha),op.P(xf,b+e,ht)]
        cheek=[op.P(xf,a,ht),op.P(xb,a,ht),op.P(xf,a,hs)]
        slope=[op.P(xf,a-e,ht),op.P(xf,zc,ha),op.P(xr,zc,ha),op.P(xb,a-e,ht)]
        for p_ in (front,ped,cheek,slope): st.occ(p_)
        st.poly(slope,w2,True); shade(st,slope)                         # underside of the near roof slope
        st.poly(cheek,w2,True); shade(st,cheek)
        st.poly(front,w1,True)
        st.poly(ped,w1,True)
        st.line(*op.P(xf,a-e,ht+6),*op.P(xf,b+e,ht+6),w2)                         # the pediment's cornice
        if big:
            tm=[op.P(xf,a+ww*0.5,ht-4),op.P(xf,zc,ha+14),op.P(xf,b-ww*0.5,ht-4)]; st.poly(tm,W4,True)
        win=[op.P(xf,a+ww*0.22,ht+16),op.P(xf,b-ww*0.22,ht+16),op.P(xf,b-ww*0.22,hs-6),op.P(xf,a+ww*0.22,hs-6)]
        if big: sash(st,win,2,2,0.0,side="left" if side>0 else "right",reveal=0.16,sill=False,lintel=False)
        else: st.poly(win,W4,True); st.line(*quadpt(win,0.5,0),*quadpt(win,0.5,1),W4)
def cafe_front(sq,i,big):
    """A glazed café front in one bay: a blank fascia board, then either a shop window or a pair of
    glazed doors with a side light, transom lights over both, stall risers below, half curtains."""
    w1=W2 if big else W3; w2=W3 if big else W4
    st.poly(sq,w1,True)
    fas=[quadpt(sq,0,0),quadpt(sq,1,0),quadpt(sq,1,0.15),quadpt(sq,0,0.15)]
    st.poly(fas,w2,True)
    st.poly([quadpt(sq,0.06,0.035),quadpt(sq,0.94,0.035),quadpt(sq,0.94,0.115),quadpt(sq,0.06,0.115)],W4,True)
    shade(st,[quadpt(sq,0,0.15),quadpt(sq,1,0.15),quadpt(sq,1,0.19),quadpt(sq,0,0.19)],deep=True)
    def glazing(u0,u1,v0,v1,mull):
        g=[quadpt(sq,u0,v0),quadpt(sq,u1,v0),quadpt(sq,u1,v1),quadpt(sq,u0,v1)]
        st.poly(g,w2,True)
        st.line(*quadpt(g,0,0.22),*quadpt(g,1,0.22),w2)                           # transom bar
        for k in range(1,mull): st.line(*quadpt(g,k/mull,0),*quadpt(g,k/mull,1),W4)
        if big:                                                                   # half curtain on a rod
            st.line(*quadpt(g,0,0.55),*quadpt(g,1,0.55),W3)
            n=6*mull
            for k in range(n):
                a_=quadpt(g,k/n,0.55); b_=quadpt(g,(k+1)/n,0.55); c_=quadpt(g,(k+0.5)/n,0.93)
                st.line(*mix(a_,b_,0.5),*c_,W4)
            d=""
            for k in range(n):
                a_=quadpt(g,k/n,0.9); b_=quadpt(g,(k+1)/n,0.9); m_=quadpt(g,(k+0.5)/n,0.96)
                d+=(f"M{a_[0]} {a_[1]}" if k==0 else "")+f"Q{m_[0]} {m_[1]} {b_[0]} {b_[1]}"
            st.curve(d,W4)
        return g
    if i%2==0:                                                                    # the shop window
        glazing(0.07,0.93,0.21,0.8,3)
        rs=[quadpt(sq,0.07,0.84),quadpt(sq,0.93,0.84),quadpt(sq,0.93,1),quadpt(sq,0.07,1)]
        st.poly(rs,w2,True)
        if big: st.poly([quadpt(rs,0.06,0.25),quadpt(rs,0.94,0.25),quadpt(rs,0.94,0.75),quadpt(rs,0.06,0.75)],W4,True)
    else:                                                                         # side light and the doors
        glazing(0.07,0.4,0.21,0.8,1)
        st.poly([quadpt(sq,0.07,0.84),quadpt(sq,0.4,0.84),quadpt(sq,0.4,1),quadpt(sq,0.07,1)],w2,True)
        dr=[quadpt(sq,0.48,0.21),quadpt(sq,0.93,0.21),quadpt(sq,0.93,1),quadpt(sq,0.48,1)]
        st.poly(dr,w1,True)
        st.line(*quadpt(dr,0,0.2),*quadpt(dr,1,0.2),w2)                           # transom light
        st.line(*quadpt(dr,0.5,0.2),*quadpt(dr,0.5,1),w2)                         # meeting stiles
        for u0,u1 in ((0.1,0.4),(0.6,0.9)):
            gl=[quadpt(dr,u0,0.27),quadpt(dr,u1,0.27),quadpt(dr,u1,0.78),quadpt(dr,u0,0.78)]
            st.poly(gl,W4,True)
            st.poly([quadpt(dr,u0,0.84),quadpt(dr,u1,0.84),quadpt(dr,u1,0.95),quadpt(dr,u0,0.95)],W4,True)  # kick panels
        if big:
            for u in (0.44,0.56): st.line(*quadpt(dr,u,0.48),*quadpt(dr,u,0.6),W3)  # door handles
        shade(st,[quadpt(dr,0,0.2),quadpt(dr,1,0.2),quadpt(dr,1,0.27),quadpt(dr,0,0.27)])
def row(X,side):
    """One side of the street: wall plane X, windows on 4 storeys, shopfronts with café fronts."""
    rev="right" if side<0 else "left"
    st.poly([op.P(X,Z0,GROUND),op.P(X,ZEND,GROUND)],W2)
    for h,w_ in ((CORN-10,W1),(CORN+8,W3),(CORN+26,W4)): st.line(*op.P(X,Z0,h),*op.P(X,ZEND,h),w_)
    shade(st,q(X,Z0,ZEND,CORN+26,CORN+48),deep=True)
    for h in (780,762): st.line(*op.P(X,Z0,h),*op.P(X,ZEND,h),W3 if h==780 else W4)   # shop-floor cornice
    shade(st,q(X,Z0,ZEND,780,798))
    for h in (506,369): st.line(*op.P(X,Z0,h+40),*op.P(X,ZEND,h+40),W4)                # string courses
    for i,z in enumerate(ZS[:-1]):
        z1=ZS[i+1]; zc=(z+z1)/2; ww=0.042*(1+0.02*z)
        if z>ZEND-0.4: break
        tiny=wide(X,zc-ww,zc+ww)<1.6
        if tiny:
            for h0,h1 in zip(FLOORS[1:],FLOORS[2:]): op.vline(X,zc,h1+30,h0-30,W4)
            continue
        for f,(h0,h1) in enumerate(zip(FLOORS[1:-1],FLOORS[2:])):               # four storeys of tall windows
            top=h1+22; bot=h0-14
            if f==0: top=h1+34
            wq=q(X,zc-ww,zc+ww,top,bot)
            sash(st,wq,2,3,0.3,side=rev,reveal=0.18,sill=(h0 not in BAL))
            if wide(X,zc-ww,zc+ww)>4 and f in (0,1):                             # window cornice
                cq=[quadpt(wq,-0.18,-0.16),quadpt(wq,1.18,-0.16),quadpt(wq,1.18,-0.08),quadpt(wq,-0.18,-0.08)]
                st.poly(cq,W3,True); shade(st,[quadpt(wq,-0.12,-0.08),quadpt(wq,1.12,-0.08),quadpt(wq,1.12,-0.03),quadpt(wq,-0.12,-0.03)])
        sq=q(X,z+0.02,z1-0.02,800,GROUND)                                       # shopfront
        if wide(X,z,z1)>5: cafe_front(sq,i,wide(X,z,z1)>14)
        else:
            st.poly(sq,W3,True); st.line(*quadpt(sq,0,0.15),*quadpt(sq,1,0.15),W4)
            st.line(*quadpt(sq,0.5,0.15),*quadpt(sq,0.5,1),W4)
def balconies(X,side,tag):
    """The continuous balconies of one row (one per balcony floor, running the whole street as in the
    photo): a shallow stone slab with its front edge and shaded underside, consoles at the party walls,
    and an iron railing standing on it. Each floor is a layer after the facade, so the slab and the
    railing hide the wall and the lower part of the French windows behind them."""
    out=X-side*28; zr=0.45; t=14                                          # depth, start off the picture, slab thickness
    for h in BAL:
        st.layer(f"bal-{tag}-{h}")
        under=[op.P(X,zr,h+t),op.P(X,ZEND,h+t),op.P(out,ZEND,h+t),op.P(out,zr,h+t)]
        top_=[op.P(X,zr,h),op.P(X,ZEND,h),op.P(out,ZEND,h),op.P(out,zr,h)]
        edge=[op.P(out,zr,h),op.P(out,ZEND,h),op.P(out,ZEND,h+t),op.P(out,zr,h+t)]
        rail=[op.P(out,zr,h-62),op.P(out,ZEND,h-62),op.P(out,ZEND,h),op.P(out,zr,h)]
        for p_ in (under,top_,edge,rail): st.occ(p_)
        if h+t<VY:
            st.line(*op.P(X,zr,h+t),*op.P(X,ZEND,h+t),W4)                 # where the slab meets the wall
            shade(st,under)
            for z in PW:                                                  # consoles at the party walls
                if wide(X,z,z+0.02)<0.6: continue
                a_,b_,c_,d_=op.P(X,z,h+t),op.P(X-side*22,z,h+t),op.P(X-side*5,z,h+t+8),op.P(X,z,h+t+30)
                st.curve(f"M{a_[0]} {a_[1]}L{b_[0]} {b_[1]}Q{c_[0]} {c_[1]} {d_[0]} {d_[1]}Z",W4)
        st.poly(edge,W3,True)                                             # the slab's front edge: the floor line
        st.line(*op.P(out,zr,h-62),*op.P(out,ZEND,h-62),W2)               # handrail
        st.line(*op.P(out,zr,h-55),*op.P(out,ZEND,h-55),W4); st.line(*op.P(out,zr,h-9),*op.P(out,ZEND,h-9),W4)
        z=zr; n=0
        while z<ZEND:                                                     # bars about 2.4 px apart, posts at the party walls
            dz=max(0.006,2.4*z*z/(abs(out-VX)*st.S))
            if wide(out,z,z+dz)>0.9:
                st.line(*op.P(out,z,h-55),*op.P(out,z,h-9),W4)
                if n%2==1 and wide(out,z,z+dz)>2.2:                       # a ring between the bars
                    c_=op.P(out,z+dz/2,h-32); st.circle(c_[0],c_[1],min(3.2/z,wide(out,z,z+dz)/st.S*0.3),W4)
            z+=dz; n+=1
        for z in PW:
            if z>zr and wide(out,z,z+0.02)>0.4: st.line(*op.P(out,z,h-62),*op.P(out,z,h),W3)

st.layer("roof-left"); roof(L,-1)
st.layer("roof-right"); roof(RT,1)
st.layer("dormers-left"); dormers(L,-1)
st.layer("dormers-right"); dormers(RT,1)
st.layer("left"); row(L,-1)
st.layer("right"); row(RT,1)
balconies(L,-1,"l"); balconies(RT,1,"r")

# ======================================================== café terrace, a street lamp, a bike
st.layer("terrace")
def chair(bx,by,s,facing):
    """A bistro chair side-on: two legs, a round seat rim, a bent-wood back with a loop."""
    F=facing
    seat=by-46*s
    st.line(bx-F*14*s,by,bx-F*12*s,seat,W3); st.line(bx+F*14*s,by,bx+F*12*s,seat,W3)          # legs
    st.curve(f"M{bx-F*12*s} {by-16*s}Q{bx} {by-22*s} {bx+F*12*s} {by-16*s}",W4)               # stretcher hoop
    st.poly([(bx-F*18*s,seat),(bx+F*18*s,seat),(bx+F*16*s,seat-5*s),(bx-F*16*s,seat-5*s)],W3,True,occ=True)
    st.curve(f"M{bx-F*14*s} {seat-5*s}Q{bx-F*22*s} {seat-40*s} {bx-F*12*s} {seat-56*s}Q{bx-F*4*s} {seat-62*s} {bx-F*2*s} {seat-48*s}Q{bx-F*6*s} {seat-30*s} {bx-F*8*s} {seat-5*s}",W3)
FS=1.3                                                                              # size of the things on the tables
TALL={"bottle":4.5,"glass":4.0,"basket":8.0,"bread":8.0}                                         # half widths of what rises past the far rim
def table(x,z,menu=(),part="base"):
    """A round bistro table between two chairs, standing on the pavement at depth z. part="base" draws
    the chairs and the leg, part="top" the table top, in a layer after what stands on it: the far half
    of the rim is left open behind a bottle or a glass so the rim does not cross it."""
    s=1/z; base=op.P(x,z,GROUND); bx,by=base
    top=by-72*s; rx,ry=34*s,7*s
    tx,ty=st.T(bx,top); RX,RY=rx*st.S,ry*st.S
    if part=="base":
        chair(bx-62*s,by,s,1); chair(bx+62*s,by,s,-1)
        st.d.occ_circle(tx,ty,RX,RY)
        st.line(bx,top+ry,bx,by,W2); st.curve(f"M{bx-16*s} {by}Q{bx} {by-10*s} {bx+16*s} {by}",W2)
        return
    gaps=[((bx+(dx-TALL[k]*FS-1)*s-bx)*st.S,(bx+(dx+TALL[k]*FS+1)*s-bx)*st.S) for k,dx,dy in menu if k in TALL]
    st.d.path(f"M{f(tx-RX)} {f(ty)}a{f(RX)} {f(RY)} 0 0 0 {f(2*RX)} 0",W2)            # near half
    seg=[]
    for k in range(41):                                                             # far half, with gaps
        a_=math.pi+math.pi*k/40; px,py=tx+RX*math.cos(a_),ty+RY*math.sin(a_)
        if any(g0<px-tx<g1 for g0,g1 in gaps):
            if len(seg)>1: st.d.poly(seg,W3)
            seg=[]
        else: seg.append((px,py))
    if len(seg)>1: st.d.poly(seg,W3)
def parasol(x,z,r=150,turn=0.0):
    """A café parasol seen from just above: eight striped panels from the finial to a scalloped rim
    (an ellipse in perspective), a valance hanging from the front half, and the pole down to the table."""
    sc=1/z; bx,by=op.P(x,z,GROUND)
    top=by-270*sc; rw=r*sc; ry=rw*0.24; cy=top+52*sc
    big=z<1.8
    n=8
    pts=[(bx+rw*math.cos(turn+math.pi/8+k*2*math.pi/n), cy+ry*math.sin(turn+math.pi/8+k*2*math.pi/n)) for k in range(n)]
    apex=(bx,top)
    st.line(bx,by-72*sc,bx,cy+ry*0.2,W2 if big else W3)                                         # pole, from the table up
    st.poly([(bx-3*sc,cy+ry*0.5),(bx+3*sc,cy+ry*0.5),(bx+3*sc,cy+ry*0.5+14*sc),(bx-3*sc,cy+ry*0.5+14*sc)],W4,True)
    occ=[apex]
    for k in range(n):
        a_=pts[k]; b_=pts[(k+1)%n]; m_=mix(a_,b_,0.5)
        out=(m_[0]+(m_[0]-bx)*0.06,m_[1]+(m_[1]-cy)*0.06+3*sc)                                # rim sags between the ribs
        occ+=[a_,out]
    st.d.occ_poly([st.T(*p_) for p_ in sorted(occ,key=lambda p_:math.atan2(p_[1]-cy,p_[0]-bx))] )
    st.layer(f"canopy{x}_{z}")
    for k in range(n):                                                                            # panels and stripes
        a_=pts[k]; b_=pts[(k+1)%n]; m_=mix(a_,b_,0.5); out=(m_[0]+(m_[0]-bx)*0.06,m_[1]+(m_[1]-cy)*0.06+3*sc)
        st.curve(f"M{a_[0]} {a_[1]}Q{out[0]} {out[1]} {b_[0]} {b_[1]}",W2 if big else W3)
        st.line(*apex,*a_,W3 if big else W4)
        if k%2==0: shade(st,[apex,a_,out,b_])
    for k in range(n):                                                                            # valance on the front half
        a_=pts[k]; b_=pts[(k+1)%n]
        if (a_[1]+b_[1])/2<cy: continue
        m_=mix(a_,b_,0.5); out=(m_[0]+(m_[0]-bx)*0.06,m_[1]+(m_[1]-cy)*0.06+3*sc)
        h_=14*sc
        st.curve(f"M{a_[0]} {a_[1]}L{a_[0]} {a_[1]+h_}Q{(a_[0]+out[0])/2} {(a_[1]+out[1])/2+h_*1.6} {out[0]} {out[1]+h_}Q{(out[0]+b_[0])/2} {(out[1]+b_[1])/2+h_*1.6} {b_[0]} {b_[1]+h_}L{b_[0]} {b_[1]}",W3 if big else W4)
    st.line(bx,top,bx,top-16*sc,W3); st.circle(bx,top-19*sc,3.5*sc,W3)                          # finial
def lamp(x,z):
    """A Paris street lamp: fluted post on a stepped base, a lantern with a little crown."""
    b=op.P(x,z,GROUND); t=op.P(x,z,GROUND-640); s=1/z
    st.poly([(b[0]-22*s,b[1]),(b[0]+22*s,b[1]),(b[0]+16*s,b[1]-50*s),(b[0]-16*s,b[1]-50*s)],W2,True,occ=True)
    st.poly([(b[0]-8*s,b[1]-50*s),(b[0]+8*s,b[1]-50*s),(t[0]+5*s,t[1]+90*s),(t[0]-5*s,t[1]+90*s)],W2,True,occ=True)
    for k_ in (-3,3): st.line(b[0]+k_*s,b[1]-60*s,t[0]+k_*0.6*s,t[1]+100*s,W4)
    lt=[(t[0]-30*s,t[1]),(t[0]+30*s,t[1]),(t[0]+20*s,t[1]+80*s),(t[0]-20*s,t[1]+80*s)]
    st.poly(lt,W2,True,occ=True); st.line(t[0],t[1],t[0],t[1]+80*s,W4)
    st.poly([(t[0]-38*s,t[1]),(t[0]+38*s,t[1]),(t[0]+20*s,t[1]-24*s),(t[0]-20*s,t[1]-24*s)],W2,True,occ=True)
    st.line(t[0],t[1]-24*s,t[0],t[1]-44*s,W3); st.circle(t[0],t[1]-48*s,5*s,W3)
    shade(st,[(t[0]+4*s,t[1]),(t[0]+30*s,t[1]),(t[0]+20*s,t[1]+80*s),(t[0]+4*s,t[1]+80*s)])
def food(x,z,menu):
    """What stands on a table: wine bottles and glasses, coffee cups on saucers, a baguette, a basket
    of croissants. Each hides what lies behind it (with the mask's small halo), so it reads against
    the café front; the table top is drawn in the next layer, so the halo leaves its rim alone."""
    s0=1/z; bx,by=op.P(x,z,GROUND); ty=by-72*s0
    big=z<1.6; w1=W3 if big else W4
    def ell(cx,cy,rx,ry):
        X_,Y_=st.T(cx,cy)
        st.d.path(f"M{f(X_-rx*st.S)} {f(Y_)}a{f(rx*st.S)} {f(ry*st.S)} 0 1 0 {f(2*rx*st.S)} 0a{f(rx*st.S)} {f(ry*st.S)} 0 1 0 {f(-2*rx*st.S)} 0",W4)
    for kind,dx,dy in menu:
        x_=bx+dx*s0; y_=ty+dy*s0; s=FS/z
        if kind=="bottle":
            pts=[(x_-4.5*s,y_),(x_-4.5*s,y_-22*s),(x_-1.6*s,y_-30*s),(x_-1.6*s,y_-40*s),(x_+1.6*s,y_-40*s),(x_+1.6*s,y_-30*s),(x_+4.5*s,y_-22*s),(x_+4.5*s,y_)]
            st.occ(pts)
            st.curve(f"M{x_-4.5*s} {y_}L{x_-4.5*s} {y_-22*s}Q{x_-4.5*s} {y_-27*s} {x_-1.6*s} {y_-30*s}L{x_-1.6*s} {y_-40*s}L{x_+1.6*s} {y_-40*s}L{x_+1.6*s} {y_-30*s}Q{x_+4.5*s} {y_-27*s} {x_+4.5*s} {y_-22*s}L{x_+4.5*s} {y_}Z",w1)
            if big:
                st.poly([(x_-4.5*s,y_-8*s),(x_+4.5*s,y_-8*s),(x_+4.5*s,y_-17*s),(x_-4.5*s,y_-17*s)],W4,True)   # blank label
                st.line(x_-1.6*s,y_-36*s,x_+1.6*s,y_-36*s,W4)
                shade(st,[(x_+1.5*s,y_-1*s),(x_+4.2*s,y_-1*s),(x_+4.2*s,y_-21*s),(x_+1.5*s,y_-23*s)])
        elif kind=="glass":
            st.occ([(x_-4*s,y_-21*s),(x_+4*s,y_-21*s),(x_+4*s,y_-12*s),(x_+1*s,y_-8*s),(x_+3*s,y_),(x_-3*s,y_),(x_-1*s,y_-8*s),(x_-4*s,y_-12*s)])
            st.curve(f"M{x_-4*s} {y_-21*s}Q{x_-4.4*s} {y_-10*s} {x_} {y_-9*s}Q{x_+4.4*s} {y_-10*s} {x_+4*s} {y_-21*s}Z",w1)
            st.line(x_,y_-9*s,x_,y_-1*s,W4); st.line(x_-3*s,y_,x_+3*s,y_,w1)
            if big: st.curve(f"M{x_-3.8*s} {y_-16*s}Q{x_} {y_-14.6*s} {x_+3.8*s} {y_-16*s}",W4)   # the wine in it
        elif kind=="cup":
            ell(x_,y_,7.5*s,2*s)                                                          # saucer
            st.occ([(x_-4.5*s,y_-7*s),(x_+4.5*s,y_-7*s),(x_+3.4*s,y_-0.5*s),(x_-3.4*s,y_-0.5*s)])
            st.poly([(x_-4.5*s,y_-7*s),(x_+4.5*s,y_-7*s),(x_+3.4*s,y_-0.5*s),(x_-3.4*s,y_-0.5*s)],w1,True)
            st.curve(f"M{x_+4.2*s} {y_-5.8*s}Q{x_+8*s} {y_-5.4*s} {x_+3.8*s} {y_-2.4*s}",W4)    # handle
        elif kind=="baguette":                                                           # lying aslant across the table
            L_=26*s; a_=0.12; c_,sn=math.cos(a_),math.sin(a_); hw=3.2*s
            P_=lambda u,v:(x_+u*c_-v*sn,y_+u*sn+v*c_)
            ol=[P_(-L_/2,-hw),P_(L_/2,-hw),P_(L_/2,hw),P_(-L_/2,hw)]
            st.occ(ol)
            a0,a1,a2,a3=P_(-L_/2,-hw),P_(L_/2,-hw),P_(L_/2,hw),P_(-L_/2,hw); e0,e1=P_(L_/2+hw,0),P_(-L_/2-hw,0)
            st.curve(f"M{a0[0]} {a0[1]}L{a1[0]} {a1[1]}Q{e0[0]} {e0[1]-hw*0} {a2[0]} {a2[1]}L{a3[0]} {a3[1]}Q{e1[0]} {e1[1]} {a0[0]} {a0[1]}Z",w1)
            if big:
                for u in (-0.3,-0.1,0.1,0.3):                                            # the scores in the crust
                    p0,p1=P_(u*L_-2.4*s,-hw*0.6),P_(u*L_+2.4*s,hw*0.1); st.line(*p0,*p1,W4)
        elif kind=="bread":                                                              # a basket with a baguette standing in it
            bk=[(x_-7*s,y_-7*s),(x_+7*s,y_-7*s),(x_+5.5*s,y_),(x_-5.5*s,y_)]
            a_=-1.15; c_,sn=math.cos(a_),math.sin(a_); hw=2.6*s; L_=30*s; o=(x_-1*s,y_-4*s)
            P_=lambda u,v:(o[0]+u*c_-v*sn,o[1]+u*sn+v*c_)
            a0,a1,a2,a3,e0=P_(0,-hw),P_(L_,-hw),P_(L_,hw),P_(0,hw),P_(L_+hw,0)
            st.occ(bk+[a3,a2,e0,a1,a0])
            st.curve(f"M{a0[0]} {a0[1]}L{a1[0]} {a1[1]}Q{e0[0]} {e0[1]} {a2[0]} {a2[1]}L{a3[0]} {a3[1]}",w1)
            for u in (0.45,0.65,0.85):
                p0,p1=P_(u*L_-2*s,-hw*0.5),P_(u*L_+2*s,hw*0.3); st.line(*p0,*p1,W4)
            st.poly(bk,w1,True)
            if big:
                for u in (0.25,0.5,0.75): st.line(*quadpt(bk,u,0),*quadpt(bk,u,1),W4)
        elif kind=="basket":                                                             # a bread basket with croissants
            bk=[(x_-8*s,y_-6*s),(x_+8*s,y_-6*s),(x_+6*s,y_),(x_-6*s,y_)]
            st.occ([(x_-8*s,y_-6*s),(x_-5*s,y_-10*s),(x_+5*s,y_-10*s),(x_+8*s,y_-6*s),(x_+6*s,y_),(x_-6*s,y_)])
            for cx_ in (-3*s,3*s):
                st.curve(f"M{x_+cx_-5*s} {y_-6*s}Q{x_+cx_-4*s} {y_-11*s} {x_+cx_} {y_-11*s}Q{x_+cx_+4*s} {y_-11*s} {x_+cx_+5*s} {y_-6*s}",W4)
            st.poly(bk,w1,True)
            if big:
                for u in (0.25,0.5,0.75): st.line(*quadpt(bk,u,0),*quadpt(bk,u,1),W4)
MENUS=[[("bottle",-14,1),("glass",-24,3),("glass",11,2)],
       [("cup",-16,1),("cup",14,2)],
       [("baguette",-16,1),("bottle",13,1),("glass",24,3)],
       [("basket",-15,1),("cup",15,2)],
       [("bottle",-16,1),("glass",-26,3),("glass",10,2),("cup",22,1)],
       [("basket",-14,1),("bread",16,1)]]
# the lamp (farther than the terraces), then the terraces far to near so each hides what lies behind.
# The striped awnings of the first version were taken out: under the parasols only scraps of them showed.
st.layer("lamp"); lamp(1150,3.6)
TERR=[(372,2.9,"L",True),(1128,2.6,"R",True),(372,2.0,"L",True),(1128,1.85,"R",True),(372,1.35,"L",True),(1128,1.25,"R",True)]
for i,(x,z,side,umb) in enumerate(sorted(TERR,key=lambda t:-t[1])):
    st.layer(f"terrace{i}"); table(x,z,MENUS[i],"base")
    st.layer(f"food{i}"); food(x,z,MENUS[i])
    st.layer(f"top{i}"); table(x,z,MENUS[i],"top")
    if umb: parasol(x,z,150,turn=0.3*i)
st.layer("bike")
bp=op.P(1150,0.8,GROUND)
citybike(st,bp[0]-10,bp[1],32,1)
save(st,"paris")
