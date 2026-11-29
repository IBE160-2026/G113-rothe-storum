# Reference photo: File:Rue des Immeubles-Industriels, Paris, Looking South.jpg by Poulpy (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Rue_des_Immeubles-Industriels,_Paris,_Looking_South.jpg
# Rue des Immeubles-Industriels: two long, matching rows of stone apartment houses with
# round-arched windows, iron balconies and mansard dormers, cars parked along both kerbs.
# Traced in the photo's pixels (1280 x 1280), one-point perspective. Shop signs and plates are left out.
from streetlib import *
st=Street(1280)
op=OnePoint(st,(632,808))
L,R=0,1280                                  # the two house fronts at the near picture plane
ZMAX=18

def row(x, side, roof, base, floors, gf_top, first=1.18, bay=0.25):
    """One side of the street: wall, floor bands, a window per bay and floor, dormers on the roof."""
    st.poly([op.P(x,first-0.18,roof),op.P(x,ZMAX,roof)],W1)
    st.poly([op.P(x,first-0.18,base),op.P(x,ZMAX,base)],W2)
    for h in floors+[gf_top]: op.hline(x,first-0.18,ZMAX,h+14,W4); op.hline(x,first-0.18,ZMAX,h+26,W4)
    op.hline(x,first-0.18,ZMAX,gf_top,W3)
    z=first; k=0
    while z<ZMAX:
        ww=0.075*(1+0.02*z)
        for i,(top,bot) in enumerate(zip([roof+60]+floors,floors+[gf_top])):
            t,b=top+40,bot-30
            if z>8 and i<len(floors)-2: pass
            if i==len(floors):                       # the arched first floor above the shops
                p0,p1=op.P(x,z-ww,b),op.P(x,z+ww,b); a0,a1=op.P(x,z-ww,t+60),op.P(x,z+ww,t+60)
                st.d.path(f"M{f(st.T(*p0)[0])} {f(st.T(*p0)[1])}L{f(st.T(*a0)[0])} {f(st.T(*a0)[1])}"
                          f"Q{f(st.T(*op.P(x,z,t-20))[0])} {f(st.T(*op.P(x,z,t-20))[1])} {f(st.T(*a1)[0])} {f(st.T(*a1)[1])}"
                          f"L{f(st.T(*p1)[0])} {f(st.T(*p1)[1])}",W3 if z<3 else W4)
            else: op.rect(x,z-ww,z+ww,t,b,W3 if z<2.5 else W4)
            if z<6 and i>=1:                         # iron balcony rail across the lower third
                rt=b-(b-t)*0.3; op.rect(x,z-ww*1.15,z+ww*1.15,rt,b,W4)
                if z<2.6:
                    for j in range(1,6): op.vline(x,z-ww*1.15+j*ww*2.3/6,rt,b,W4)
            if z<4 and i<len(floors): op.vline(x,z,t,b,W4)       # casement split
        # shopfront below
        if z<7: op.rect(x,z-0.1,z+0.1,gf_top+40,base,W3 if z<2.5 else W4)
        if z<3: op.vline(x,z+0.125,gf_top,base,W3)                 # pilaster between shops
        # mansard dormer on the roof
        dz=0.04; p=[op.P(x,z-dz,roof),op.P(x,z-dz,roof-50),op.P(x,z,roof-75),op.P(x,z+dz,roof-50),op.P(x,z+dz,roof)]
        st.poly(p,W3 if z<3 else W4)
        k+=1; z=first+k*bay*(1+0.06*k)

# ---- the house that closes the far end, and a small tree in front of it
st.back()
st.poly([(588,850),(588,706),(692,706),(692,850)],W2,True)
for i in range(6):
    for j in range(6): st.poly([(596+j*16,716+i*20),(604+j*16,716+i*20),(604+j*16,728+i*20),(596+j*16,728+i*20)],W4,True)
st.line(588,712,692,712,W4); st.line(584,706,696,706,W3)
st.curve("M600 830 Q592 800 612 792 Q632 784 640 806 Q648 830 628 834 Z",W4); st.line(618,834,618,852,W4)
# ---- both rows of houses
st.layer("houses")
row(L,-1,roof:=-880,880,[-560,-260,30,330],600)
row(R,1,-700,940,[-420,-130,160,440],650)
op.hline(L,0.9,ZMAX,-860,W2); op.hline(R,0.9,ZMAX,-680,W2)        # cornices
# street lamps on brackets
st.curve("M100 160 Q160 96 214 110",W3); st.circle(226,124,22,W3); st.line(100,140,100,170,W3)
st.curve("M786 590 Q806 572 826 580",W4); st.circle(830,588,8,W4)
# ---- the street: kerbs, a yellow lane line, and cars parked along both sides
for x in (300,980): st.poly([op.P(x,1.0,1100),op.P(x,ZMAX,1100)],W3)
st.poly([op.P(780,1.0,1100),op.P(780,ZMAX,1100)],W4)
for k in range(1,30,2): st.line(*op.P(650,k*0.5+0.6,1180),*op.P(650,k*0.5+0.85,1180),W4)

def car(xo, xi, z0, ln, w):
    """A parked car: rear face at depth z0 between planes xo (road side) and xi (kerb side),
    side panel in plane xo, roof inset toward the middle."""
    z1=z0+ln; n=xo+(xi-xo)*0.14; m=xi+(xo-xi)*0.14
    rear=[op.P(xo,z0,1090),op.P(xo,z0,955),op.P(n,z0+0.05,850),op.P(m,z0+0.05,850),op.P(xi,z0,955),op.P(xi,z0,1090)]
    side=[op.P(xo,z0,1090),op.P(xo,z1,1090),op.P(xo,z1,950),op.P(n,z1-0.14,850),op.P(n,z0+0.05,850),op.P(xo,z0,955)]
    st.occ(rear); st.occ(side)
    st.poly(rear,w,True); st.poly(side,w,True)
    st.poly([op.P(xo,z0,955),op.P(xi,z0,955)],W4)
    # rear window, side windows, door line, bumper and lamps
    q=lambda x,zz,h:op.P(xo+(x)*(xi-xo),zz,h)
    st.poly([q(0.12,z0+0.04,940),q(0.2,z0+0.06,866),q(0.8,z0+0.06,866),q(0.88,z0+0.04,940)],W4,True)
    st.poly([op.P(xo,z0+0.1,940),op.P(n,z0+0.12,864),op.P(n,z1-0.18,864),op.P(xo,z1-0.1,945)],W4,True)
    op.vline(xo,z0+ln*0.5,862,1040,W4)
    st.poly([q(0,z0,1050),q(1,z0,1050)],W4)
    for u in (0.12,0.88): st.circle(*q(u,z0,990),16/z0,W4)
    for zz in (z0+ln*0.2,z1-ln*0.18):
        c=op.P(xo,zz,1050); st.circle(*c,44/zz,w); st.circle(*c,22/zz,W4)
def cars(xo, xi, z, near, sign):
    zs=[]
    while z<8: zs.append(z); z+=0.46+0.03*z
    st.layer("cars"+str(sign))
    for zz in reversed(zs[near:]): car(xo,xi,zz,0.42,W4)
    for zz in reversed(zs[:near]):
        st.layer(f"car{sign}{zz:.2f}"); car(xo,xi,zz,0.42,W2 if zz<1.8 else W3)
cars(330,130,1.12,5,-1)
cars(960,1170,1.0,5,1)
save(st,"paris")
