# Reference photo: File:Rue des Immeubles-Industriels, Paris, Looking South.jpg by Poulpy (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Rue_des_Immeubles-Industriels,_Paris,_Looking_South.jpg
# Rue des Immeubles-Industriels: two matching rows of stone apartment houses with tall windows,
# iron balconies on the second and fifth floors, shopfronts and mansard roofs, in one-point perspective.
# The photo gives the street's layout and rhythm; the drawing is laid out in its own design space
# (1500 units wide, 4 per canvas pixel) so the roofs fit above the Arrival sheet, and drawn as an ink
# illustration after the Copenhagen recipe. The rows of parked cars are left out; a café terrace, a
# street lamp and a bike stand in for the street life, with café terraces and parasols added on
# Christian's request (2026-11-29). No lettering on the shopfronts or parasols.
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
def row(X,side):
    """One side of the street: wall plane X, windows on 4 storeys, balconies, shopfronts, mansard."""
    rev="right" if side<0 else "left"
    out=X-side*60                         # balconies stand forward of the wall, into the street
    mans=X+side*120                       # the mansard's top line is set back from the wall
    st.poly([op.P(X,Z0,GROUND),op.P(X,ZEND,GROUND)],W2)
    for h,w_ in ((CORN-10,W1),(CORN+8,W3),(CORN+26,W4)): st.line(*op.P(X,Z0,h),*op.P(X,ZEND,h),w_)
    shade(st,q(X,Z0,ZEND,CORN+26,CORN+48),deep=True)
    for h in (780,762): st.line(*op.P(X,Z0,h),*op.P(X,ZEND,h),W3 if h==780 else W4)   # shop-floor cornice
    shade(st,q(X,Z0,ZEND,780,798))
    for h in (506,369): st.line(*op.P(X,Z0,h+40),*op.P(X,ZEND,h+40),W4)                # string courses
    m0=[op.P(X,Z0,CORN-10),op.P(X,ZEND,CORN-10),op.P(mans,ZEND,MANS_TOP),op.P(mans,Z0,MANS_TOP)]
    st.poly(m0,W2,True)
    for t in (0.33,0.66): st.line(*mix(m0[0],m0[3],t),*mix(m0[1],m0[2],t),W4)
    for i,z in enumerate(ZS[:-1]):
        z1=ZS[i+1]; zc=(z+z1)/2; ww=0.042*(1+0.02*z)
        if z>ZEND-0.4: break
        tiny=wide(X,zc-ww,zc+ww)<1.6
        if i%2==0:                                                               # party wall and chimney
            st.line(*op.P(X,z,CORN-10),*op.P(mans,z,MANS_TOP),W3)
            if z<8:
                c=[op.P(mans,z-0.03,MANS_TOP),op.P(mans,z+0.05,MANS_TOP),op.P(mans,z+0.05,MANS_TOP-70),op.P(mans,z-0.03,MANS_TOP-70)]
                st.poly(c,W2 if z<3 else W3,True); shade(st,[quadpt(c,0.6,0),quadpt(c,1,0),quadpt(c,1,1),quadpt(c,0.6,1)])
                for k_ in (0.25,0.6): p_=quadpt(c,k_,0); st.line(p_[0],p_[1],p_[0],p_[1]-(8 if z<3 else 4),W4)
        if tiny:
            for h0,h1 in zip(FLOORS[1:],FLOORS[2:]): op.vline(X,zc,h1+30,h0-30,W4)
            continue
        dm=(X+mans)/2                                                            # dormer in the mansard
        if z<5:
          dq=[op.P(dm,zc-ww*0.8,96),op.P(dm,zc+ww*0.8,96),op.P(dm,zc+ww*0.8,176),op.P(dm,zc-ww*0.8,176)]
          st.poly(dq,W3 if z<3 else W4,True)
          ap=op.P(dm,zc,60); st.poly([dq[0],ap,dq[1]],W3 if z<3 else W4)
          if z<4: st.line(*quadpt(dq,0.5,0.1),*quadpt(dq,0.5,1),W4)
        for f,(h0,h1) in enumerate(zip(FLOORS[1:-1],FLOORS[2:])):               # four storeys of tall windows
            top=h1+22; bot=h0-14
            if f==0: top=h1+34
            wq=q(X,zc-ww,zc+ww,top,bot)
            sash(st,wq,2,3,0.3,side=rev,reveal=0.18,sill=(h0 not in BAL))
            if wide(X,zc-ww,zc+ww)>4 and f in (0,1):                             # window cornice
                cq=[quadpt(wq,-0.18,-0.16),quadpt(wq,1.18,-0.16),quadpt(wq,1.18,-0.08),quadpt(wq,-0.18,-0.08)]
                st.poly(cq,W3,True); shade(st,[quadpt(wq,-0.12,-0.08),quadpt(wq,1.12,-0.08),quadpt(wq,1.12,-0.03),quadpt(wq,-0.12,-0.03)])
        sq=q(X,z+0.02,z1-0.02,800,GROUND)                                       # shopfront
        st.poly(sq,W2 if z<3 else W3,True)
        if wide(X,z,z1)>5:
            door=[quadpt(sq,0.62,0.12),quadpt(sq,0.9,0.12),quadpt(sq,0.9,1),quadpt(sq,0.62,1)]
            st.poly(door,W3,True); st.line(*quadpt(door,0,0.3),*quadpt(door,1,0.3),W4)
            win=[quadpt(sq,0.08,0.12),quadpt(sq,0.54,0.12),quadpt(sq,0.54,0.8),quadpt(sq,0.08,0.8)]
            st.poly(win,W3,True); st.line(*quadpt(win,0.5,0),*quadpt(win,0.5,1),W4)
            st.line(*quadpt(sq,0,0.12),*quadpt(sq,1,0.12),W4)
            shade(st,[quadpt(sq,0.9,0.12),quadpt(sq,1,0.12),quadpt(sq,1,1),quadpt(sq,0.9,1)],deep=True)
    for h in BAL:                                                                # continuous balconies
        slab=q(X,Z0,ZEND,h-8,h+8); st.poly(slab,W3,True)
        rail=[op.P(out,Z0,h-100),op.P(out,ZEND,h-100),op.P(out,ZEND,h-8),op.P(out,Z0,h-8)]
        st.poly(rail,W2,True)
        st.line(*op.P(out,Z0,h-84),*op.P(out,ZEND,h-84),W4); st.line(*op.P(out,Z0,h-22),*op.P(out,ZEND,h-22),W4)
        z=Z0
        while z<ZEND:
            if wide(out,z,z+0.03)>0.9:
                a_=op.P(out,z,h-84); b_=op.P(out,z,h-22); st.line(*a_,*b_,W4)
            z+=0.03*(1+0.25*z)

st.layer("left"); row(L,-1)
st.layer("right"); row(RT,1)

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
def table(x,z):
    """A round bistro table between two chairs, standing on the pavement at depth z."""
    s=1/z; base=op.P(x,z,GROUND); bx,by=base
    chair(bx-62*s,by,s,1); chair(bx+62*s,by,s,-1)
    top=by-72*s; rx,ry=34*s,7*s
    tx,ty=st.T(bx,top); st.d.path(f"M{f(tx-rx*st.S)} {f(ty)}a{f(rx*st.S)} {f(ry*st.S)} 0 1 0 {f(2*rx*st.S)} 0a{f(rx*st.S)} {f(ry*st.S)} 0 1 0 {f(-2*rx*st.S)} 0",W2)
    st.d.occ_circle(tx,ty,rx*st.S,ry*st.S)
    st.line(bx,top+ry,bx,by,W2); st.curve(f"M{bx-16*s} {by}Q{bx} {by-10*s} {bx+16*s} {by}",W2)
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
def awning(X,side,z0,z1,depth=200):
    """A striped café awning out from the shop floor of the wall plane X."""
    aw=[op.P(X,z0,800),op.P(X,z1,800),op.P(X-side*depth,z1,890),op.P(X-side*depth,z0,890)]
    st.poly(aw,W2,True,occ=True)
    n=8
    for k in range(1,n): st.line(*quadpt(aw,k/n,0),*quadpt(aw,k/n,1),W4)
    for k in range(0,n,2): shade(st,[quadpt(aw,k/n,0),quadpt(aw,(k+1)/n,0),quadpt(aw,(k+1)/n,1),quadpt(aw,k/n,1)])
    for k in range(n):
        a_=quadpt(aw,k/n,1); b_=quadpt(aw,(k+1)/n,1); m_=mix(a_,b_,0.5)
        st.curve(f"M{a_[0]} {a_[1]}Q{m_[0]} {m_[1]+16/z0} {b_[0]} {b_[1]}",W4)
# café awnings over two shopfronts, then the terraces far to near so each hides what lies behind
st.layer("awnings")
awning(L,-1,1.6,2.6,240); awning(RT,1,1.9,3.0,240)
TERR=[(372,2.9,"L",True),(1128,2.6,"R",True),(372,2.0,"L",True),(1128,1.85,"R",True),(372,1.35,"L",True),(1128,1.25,"R",True)]
for i,(x,z,side,umb) in enumerate(sorted(TERR,key=lambda t:-t[1])):
    st.layer(f"terrace{i}")
    table(x,z)
    if umb: parasol(x,z,150,turn=0.3*i)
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
st.layer("lamp"); lamp(1150,3.6)
st.layer("bike")
bp=op.P(1150,0.8,GROUND)
citybike(st,bp[0]-10,bp[1],32,1)
save(st,"paris")
