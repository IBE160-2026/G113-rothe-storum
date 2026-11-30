# Reference photo: File:Rom – Via die Condotti - Piazza di Spagna - Santa Trinità dei Monti - panoramio.jpg by Edgar El (CC BY 3.0), https://commons.wikimedia.org/wiki/File:Rom_%E2%80%93_Via_die_Condotti_-_Piazza_di_Spagna_-_Santa_Trinit%C3%A0_dei_Monti_-_panoramio.jpg
# Via dei Condotti, looking east to the Spanish Steps: stuccoed palazzi with rusticated ground floors
# and arched shop portals (fanlights, display windows, glazed doors, awnings and brass lamps),
# pedimented windows, louvred shutters, iron balconies and deep cornices with modillions and
# terracotta tile eaves, lanterns on scrolled brackets, two parked Vespas, the Barcaccia fountain in
# Piazza di Spagna (the sunken boat with its sun-faced spouts, the central bowl and the oval basin),
# the Spanish Steps (stepped flights with shadowed risers, landings, balustrades and urns, the twin
# curved ramps at the top with a strip of azaleas between them), and the twin bell towers of Trinità
# dei Monti, with their cupolas and the clock, behind the obelisk. Laid out after the photo (1920 x
# 1440, read at 1280 x 960) in one-point perspective and drawn as an ink illustration after the
# approved recipe; the church is drawn as it is without the restoration scaffold and banner in the
# photo. People and shop names are left out.
from streetlib import *
import random, math
st=Street(1280,x0=-60,x1=1340,y0=-80,top=0)
VP=(660,692); op=OnePoint(st,VP)
G=900; M=130                              # ground at the picture plane; photo px per metre at z = 1
def Z(d): return 1+d*0.14                 # depth in metres to z
def P(x,d,h): return op.P(x,Z(d),h)
def H(m): return G-m*M
def sc(d): return 1/Z(d)
XL,XR=-40,1360                            # the building lines (10.8 m apart)
DE=32                                     # where the street opens into the piazza
def front_q(x0,x1,d,h0,h1): return [P(x0,d,h0),P(x1,d,h0),P(x1,d,h1),P(x0,d,h1)]
def side_q(x,d0,d1,h0,h1): return [P(x,d0,h0),P(x,d1,h0),P(x,d1,h1),P(x,d0,h1)]
def arch_side(x,d0,d1,hs,n=12):
    dc=(d0+d1)/2; r=(d1-d0)/2
    return [P(x,dc-r*math.cos(math.pi*k/n),hs-r*M*math.sin(math.pi*k/n)) for k in range(n+1)]
def arch_front(x0,x1,d,hs,n=12):
    xc=(x0+x1)/2; r=(x1-x0)/2
    return [P(xc-r*math.cos(math.pi*k/n),d,hs-r*math.sin(math.pi*k/n)) for k in range(n+1)]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)

# ===================================================================== sky
st.back()
bird(560,120,1.5); bird(600,150,1.1); bird(1000,60,1.3)

# ===================================================================== Trinità dei Monti
CD=86; CB=20                                   # its depth and the height of its terrace above the piazza
cx=680
def cq(x0,x1,h0,h1,d=CD): return front_q(cx+x0*M,cx+x1*M,d,H(CB+h0),H(CB+h1))
def carch(x0,x1,hs,d=CD,n=12): return arch_front(cx+x0*M,cx+x1*M,d,H(CB+hs),n)
def opening(x0,x1,h0,hs,deep=True,w=W2):
    """A round-headed opening from h0 up to the springing hs, shaded inside."""
    pts=[P(cx+x0*M,CD,H(CB+h0))]+carch(x0,x1,hs)+[P(cx+x1*M,CD,H(CB+h0))]
    st.poly(pts,w,True,occ=True); shade(st,pts,deep=deep); return pts
def pediment(x0,x1,h,rise,w=W2):
    st.poly([P(cx+x0*M,CD,H(CB+h)),P(cx+(x0+x1)/2*M,CD,H(CB+h+rise)),P(cx+x1*M,CD,H(CB+h))],w,True,occ=True)
st.layer("church")
st.poly(cq(-11.8,11.8,21,0),W2,True,occ=True)                                 # the facade
st.poly(cq(-12.2,12.2,21.8,20.8),W2,True,occ=True)                            # main cornice
st.poly(cq(-12.0,12.0,11.8,10.8),W3,True)                                     # entablature of the lower order
for x in (-11.8,-4.2,3.4,11.0):                                               # tower edges as pilasters
    for h0,h1 in ((0,10.8),(11.8,20.8)): st.poly(cq(x,x+0.8,h1,h0),W3,True)
for x in (-8.4,7.6):                                                          # pilasters on the towers
    for h0,h1 in ((0,10.8),(11.8,20.8)): st.poly(cq(x,x+0.8,h1,h0),W4,True)
opening(-1.6,1.6,0,4.8)                                                       # the portal
pediment(-2.4,2.4,7.2,1.4); st.line(*P(cx-2.4*M,CD,H(CB+7.2)),*P(cx+2.4*M,CD,H(CB+7.2)),W3)
opening(-1.4,1.4,13,16.6,deep=False,w=W3)                                     # the upper window
st.poly(cq(-1.9,1.9,13,12.6),W3,True)
st.poly(cq(-3.8,3.8,23,21.8),W3,True,occ=True)                                # the attic between the towers
for k in range(15): xx=-3.4+6.8*k/14; st.line(*P(cx+xx*M,CD,H(CB+22.9)),*P(cx+xx*M,CD,H(CB+22.0)),W4)
for sd in (-1,1):
    tx=sd*7.8                                                                 # tower axis
    for h0,hs in ((3,7.2),(13.6,17.4)):                                       # niche and window
        if sd<0 and h0>10:                                                    # the clock on the left tower
            c=P(cx+tx*M,CD,H(CB+15.6)); r=1.4*M/Z(CD); st.circle(*c,r,W2); st.circle(*c,r*0.8,W4)
            st.line(*c,c[0],c[1]-r*0.65,W3); st.line(*c,c[0]+r*0.45,c[1]+r*0.15,W3)
        else:
            opening(tx-1.0,tx+1.0,h0,hs,deep=False,w=W3); pediment(tx-1.5,tx+1.5,hs+1.3,0.9,W3)
    def tq(a,b,h0,h1): return cq(tx+a,tx+b,h0,h1)
    st.poly(tq(-3.8,3.8,29.5,21.8),W2,True,occ=True)                          # belfry stage
    for a in (-3.8,-3.0,2.2,3.0): st.poly(tq(a,a+0.8,28.6,21.8),W4,True)      # paired pilasters
    opening(tx-1.3,tx+1.3,22.4,26.0)                                          # the bell opening
    st.poly(tq(-1.9,1.9,22.4,21.8),W3,True)
    st.poly(tq(-4.1,4.1,29.5,28.6),W2,True,occ=True)                          # entablature
    pediment(tx-4.1,tx+4.1,29.5,2.0)
    st.poly(tq(-2.4,2.4,32.6,31.0),W3,True,occ=True)                          # drum of the cupola
    c0,c1=P(cx+(tx-2.4)*M,CD,H(CB+32.6)),P(cx+(tx+2.4)*M,CD,H(CB+32.6)); top=P(cx+tx*M,CD,H(CB+35.6))
    st.curve(f"M{c0[0]} {c0[1]}C{c0[0]} {top[1]} {top[0]-(c1[0]-c0[0])*0.2} {top[1]} {top[0]} {top[1]}C{top[0]+(c1[0]-c0[0])*0.2} {top[1]} {c1[0]} {top[1]} {c1[0]} {c1[1]}",W2)
    st.d.occ_poly(st.Ts([c0,(c0[0],top[1]+4),(c1[0],top[1]+4),c1]))
    shade(st,[(top[0]+3,top[1]+3),(c1[0]-2,top[1]+6),c1,(top[0]+3,c1[1])])
    st.poly(tq(-0.4,0.4,36.6,35.6),W3,True)                                   # lantern, ball and cross
    st.line(*P(cx+tx*M,CD,H(CB+36.6)),*P(cx+tx*M,CD,H(CB+38.4)),W3)
    st.line(*P(cx+(tx-0.5)*M,CD,H(CB+37.8)),*P(cx+(tx+0.5)*M,CD,H(CB+37.8)),W3)
# ===================================================================== the obelisk on the terrace
st.layer("obelisk")
OD=CD-8
def oq(a,b,h0,h1): return front_q(cx+a*M,cx+b*M,OD,H(CB+h0),H(CB+h1))
st.poly(oq(-1.5,1.5,4.2,0),W2,True,occ=True); st.poly(oq(-1.8,1.8,4.8,4.2),W3,True,occ=True)
st.poly(oq(-1.0,1.0,3.4,1.0),W4,True)
sh=[P(cx-0.75*M,OD,H(CB+4.8)),P(cx+0.75*M,OD,H(CB+4.8)),P(cx+0.48*M,OD,H(CB+18.6)),P(cx-0.48*M,OD,H(CB+18.6))]
st.poly(sh,W2,True,occ=True); shade(st,[mix(sh[0],sh[1],0.55),sh[1],sh[2],mix(sh[3],sh[2],0.55)])
st.poly([sh[3],sh[2],P(cx,OD,H(CB+19.8))],W2,True,occ=True)
st.line(*P(cx,OD,H(CB+19.8)),*P(cx,OD,H(CB+21.0)),W3); st.circle(*P(cx,OD,H(CB+21.3)),0.3*M/Z(OD),W3)
# ===================================================================== the Spanish Steps
def U(u,d,h): return P(cx+u*M,d,H(h))
def bal(ua,ub,d0,d1,h0,h1,hgt=1.0):
    """A balustrade from (ua,d0,h0) to (ub,d1,h1) (u in metres from the axis): a plinth, turned
    balusters (paired strokes with a waist), a coping with its own thickness, and dies at the ends."""
    a0,b0=U(ua,d0,h0),U(ub,d1,h1); a1,b1=U(ua,d0,h0+hgt),U(ub,d1,h1+hgt)
    st.poly([a0,b0,b1,a1],W3,True,occ=True)
    p0,p1=mix(a0,a1,0.14),mix(b0,b1,0.14); st.line(*p0,*p1,W4)                  # plinth
    c0,c1=mix(a0,a1,0.82),mix(b0,b1,0.82); st.line(*c0,*c1,W4)                  # under the coping
    L=math.hypot(b0[0]-a0[0],b0[1]-a0[1]); n=max(3,int(L/5.5))
    for k in range(1,n):
        t=k/n; lo=mix(p0,p1,t); hi=mix(c0,c1,t); wv=mix(lo,hi,0.55)
        st.curve(f"M{lo[0]} {lo[1]}Q{wv[0]-1.2} {wv[1]} {hi[0]} {hi[1]}",W4)
    for e0,e1 in ((a0,a1),(b0,b1)):                                              # dies at the ends
        die=[(e0[0]-1.6,e0[1]),(e0[0]+1.6,e0[1]),(e1[0]+1.6,e1[1]-2),(e1[0]-1.6,e1[1]-2)]
        st.poly(die,W3,True,occ=True)
def treads(d0,d1,h0,h1,u0,u1,u2,u3,bow,n,shade_side=1):
    """A flight of n steps between depths d0 and d1: each step a nosing (a bowed curve, bow > 0 toward
    the viewer) with the riser beneath it in light shade on the shadow side. u0..u1 is the flight's
    width at the bottom, u2..u3 at the top (metres from the axis)."""
    sil=[]
    for k in range(n+1):
        t=k/n; d=d0+(d1-d0)*t; h=h0+(h1-h0)*t; ua=u0+(u2-u0)*t; ub=u1+(u3-u1)*t
        a=U(ua,d,h); b=U(ub,d,h); m_=U((ua+ub)/2,d-bow,h)
        c=(2*m_[0]-(a[0]+b[0])/2,2*m_[1]-(a[1]+b[1])/2)
        st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",W3 if k in (0,n) else W4)
        if 0<k:                                                                  # the riser's shadow under the nosing, right side
            hh=h-(h1-h0)/n*0.3; ua_=ua+(ub-ua)*0.55
            p0=U(ua_,d,hh); p1=U(ub,d,hh); pm=U((ua_+ub)/2,d-bow,hh)
            pc=(2*pm[0]-(p0[0]+p1[0])/2,2*pm[1]-(p0[1]+p1[1])/2)
            if shade_side<0: p0,p1=U(ua,d,hh),U(ua+(ub-ua)*0.45,d,hh); pc=mix(p0,p1,0.5)
            st.curve(f"M{p0[0]} {p0[1]}Q{pc[0]} {pc[1]} {p1[0]} {p1[1]}",W4)
        sil.append((a,c,b))
    a0,c0,b0=sil[0]; a1,c1,b1=sil[-1]
    st.occ([a0,c0,b0,b1,c1,a1])
def urn(u,d,h):
    """A stone urn on a die."""
    c=U(u,d,h+1.55); r=0.42*M/Z(d)
    st.poly([U(u-0.3,d,h+1.05),U(u+0.3,d,h+1.05),U(u+0.3,d,h),U(u-0.3,d,h)],W3,True,occ=True)
    st.curve(f"M{c[0]-r} {c[1]-r*0.3}Q{c[0]-r} {c[1]+r*0.9} {c[0]} {c[1]+r*0.9}Q{c[0]+r} {c[1]+r*0.9} {c[0]+r} {c[1]-r*0.3}Z",W3)
    st.d.occ_poly(st.Ts([(c[0]-r,c[1]-r*0.3),(c[0]+r,c[1]-r*0.3),(c[0]+r,c[1]+r*0.9),(c[0]-r,c[1]+r*0.9)]))
def azalea(u,d,h,s=1.0):
    """A pot of azaleas: a tapered terracotta pot with a rim and a round head of blossom."""
    r=0.42*s*M/Z(d)
    pot=[U(u-0.28*s,d,h+0.55*s),U(u+0.28*s,d,h+0.55*s),U(u+0.2*s,d,h),U(u-0.2*s,d,h)]
    st.poly(pot,W4,True,occ=True); st.line(*mix(pot[0],pot[3],0.2),*mix(pot[1],pot[2],0.2),W4)
    c=U(u,d,h+0.55*s+0.32*s)
    st.curve(f"M{c[0]-r} {c[1]+r*0.5}Q{c[0]-r*1.05} {c[1]-r*0.85} {c[0]} {c[1]-r*0.85}Q{c[0]+r*1.05} {c[1]-r*0.85} {c[0]+r} {c[1]+r*0.5}Z",W4)
    st.d.occ_poly(st.Ts([(c[0]-r,c[1]+r*0.5),(c[0]-r,c[1]-r*0.85),(c[0]+r,c[1]-r*0.85),(c[0]+r,c[1]+r*0.5)]))
# the top: the terrace's balustrade, and two curved ramps of steps with a flowered strip between them
st.layer("steps-top")
for sd in (-1,1): bal(sd*6.6,sd*16,72,72,CB,CB)
st.layer("steps-ramps")
for sd in (-1,1):
    treads(63,72,12,CB,*((2.4,9.0,2.2,6.6) if sd>0 else (-9.0,-2.4,-6.6,-2.2)),bow=-1.0,n=9,shade_side=1)
st.layer("steps-ramps-bal")
for sd in (-1,1):
    bal(sd*9.0,sd*6.6,63,72,12,CB)                                               # outer balustrades
    bal(sd*2.4,sd*2.2,63,72,12,CB,hgt=0.9)                                       # inner ones, along the flower strip
st.layer("steps-strip")
for k in range(3):                                                               # azaleas climbing the central strip
    t=(k+0.5)/3; d=63+9*t; h=12+(CB-12)*t
    for u in (-0.75,0.75): azalea(u,d,h+0.1,0.85)
# the middle: landing, a straight flight, landing
st.layer("steps-mid")
for sd in (-1,1): bal(sd*9.6,sd*16,59,59,12,12)
treads(53,59,6,12,-10.0,10.0,-9.6,9.6,bow=0.5,n=7)
st.layer("steps-mid-bal")
for sd in (-1,1):
    bal(sd*10.0,sd*9.6,53,59,6,12); urn(sd*9.8,59,12)
for k in range(6):                                                               # a row of azaleas along the landing parapet
    for sd in (-1,1): azalea(sd*(10.6+k*0.9),58.6,12.3,0.9)
# the bottom: a wide convex flight from the piazza
st.layer("steps-low")
for sd in (-1,1): bal(sd*11,sd*16,50,50,6,6)
treads(44,50,0,6,-12,12,-11,11,bow=1.0,n=8)
st.layer("steps-low-bal")
for sd in (-1,1):
    bal(sd*12,sd*11,44,50,0,6); urn(sd*11.5,50,6); urn(sd*12,44,0)
for k in range(5):
    for sd in (-1,1): azalea(sd*(11.8+k*0.95),49.6,6.3)
# ===================================================================== the piazza and the Barcaccia
st.layer("piazza")
PL,PR=XL-1400,XR+1400
stones(st,P(PL,DE,G),P(PR,DE,G),P(PL,44,G),P(PR,44,G),rows=6,per_row=40,seed=9,min_h=1.0)
st.layer("barcaccia")
BD=38; bx=cx
def bp(u,h,dd=0): return P(bx+u*M,BD+dd,H(h))
def oval(du,hh,dd,n=24,front=True):
    """Points on the basin's oval at height hh, half-length du metres, half-depth dd metres."""
    out=[]
    for k in range(n+1):
        a=math.pi*k/n if front else math.pi+math.pi*k/n
        out.append(bp(-du*math.cos(a),hh,-dd*math.sin(a)))
    return out
# the sunken basin: the back of the rim, the water, the boat, then the front rim and its step
back=oval(6.6,0.3,2.6,front=False); st.poly(back,W3)
st.layer("boat")
bow,stern=bp(-5.0,2.8),bp(5.0,2.8)
g0,g1=bp(-3.4,1.55),bp(3.4,1.55); w0,w1=bp(-4.2,0.25),bp(4.2,0.25)
hull=(f"M{bow[0]} {bow[1]}Q{bp(-4.5,1.6)[0]} {bp(-4.5,1.6)[1]} {g0[0]} {g0[1]}Q{bp(0,1.25)[0]} {bp(0,1.25)[1]} {g1[0]} {g1[1]}"
      f"Q{bp(4.5,1.6)[0]} {bp(4.5,1.6)[1]} {stern[0]} {stern[1]}Q{bp(5.1,0.9)[0]} {bp(5.1,0.9)[1]} {w1[0]} {w1[1]}"
      f"Q{bp(0,0.05)[0]} {bp(0,0.05)[1]} {w0[0]} {w0[1]}Q{bp(-5.1,0.9)[0]} {bp(-5.1,0.9)[1]} {bow[0]} {bow[1]}Z")
st.curve(hull,W2); st.d.occ_poly(st.Ts([bow,g0,bp(0,1.3),g1,stern,w1,bp(0,0.1),w0]))
st.curve(f"M{bp(-3.6,1.3)[0]} {bp(-3.6,1.3)[1]}Q{bp(0,1.02)[0]} {bp(0,1.02)[1]} {bp(3.6,1.3)[0]} {bp(3.6,1.3)[1]}",W4)   # the gunwale moulding
for u in (-2.2,2.2):                                                             # the papal arms on the hull: shield and crown
    c=bp(u,0.78); r=0.26*M/Z(BD)
    st.curve(f"M{c[0]-r} {c[1]-r}L{c[0]+r} {c[1]-r}L{c[0]+r} {c[1]+r*0.3}Q{c[0]+r} {c[1]+r*1.1} {c[0]} {c[1]+r*1.3}Q{c[0]-r} {c[1]+r*1.1} {c[0]-r} {c[1]+r*0.3}Z",W4)
shade(st,[bp(2.8,1.2),bp(3.6,1.3),bp(4.2,0.3),bp(2.8,0.3)])
for sd in (-1,1):                                                                # sun faces at prow and stern, spouting water
    c=bp(sd*4.65,2.0); r=0.42*M/Z(BD)
    st.circle(*c,r,W3)
    for k in range(8):
        a=2*math.pi*k/8+0.39; st.line(c[0]+r*1.2*math.cos(a),c[1]+r*1.2*math.sin(a),c[0]+r*1.55*math.cos(a),c[1]+r*1.55*math.sin(a),W4)
    m=(c[0],c[1]+r*0.35)
    e=bp(sd*6.1,0.3,-1.6); st.curve(f"M{m[0]} {m[1]}Q{e[0]} {m[1]-r*0.6} {e[0]} {e[1]}",W4)   # the jet arcing into the basin
    sc_=bp(sd*5.15,2.65); st.circle(*sc_,0.2*M/Z(BD),W3)                          # the curled tips
st.layer("boat-bowl")
bs=[bp(-1.0,1.9),bp(1.0,1.9),bp(0.55,1.45),bp(-0.55,1.45)]; st.poly(bs,W2,True,occ=True)   # the central bowl on its stem
st.poly([bp(-0.25,1.45),bp(0.25,1.45),bp(0.25,1.05),bp(-0.25,1.05)],W3,True,occ=True)
for sd in (-1,1):                                                                # water spilling from the bowl
    a=bp(sd*1.0,1.9); b=bp(sd*1.35,1.05); st.curve(f"M{a[0]} {a[1]}Q{b[0]} {a[1]} {b[0]} {b[1]}",W4)
st.line(*bp(0,1.9),*bp(0,2.6),W3)                                                # the jet
for sd in (-1,1): st.curve(f"M{bp(0,2.6)[0]} {bp(0,2.6)[1]}Q{bp(sd*0.35,2.75)[0]} {bp(sd*0.35,2.75)[1]} {bp(sd*0.6,2.0)[0]} {bp(sd*0.6,2.0)[1]}",W4)
st.layer("basin-front")
fr=oval(6.6,0.3,2.6); fo=oval(6.9,0.3,2.9); fb=oval(6.9,0.0,2.9)
rim=fr+fo[::-1]; st.poly(rim,W2,True,occ=True)
st.poly(fb,W3); st.d.occ_poly(st.Ts(fo+fb[::-1]))
st.poly(oval(7.4,0.0,3.4),W4)                                                    # the low step round the basin
for k in (3,6,9,12,15,18,21):                                                    # joints of the rim stones
    st.line(*fo[k],*fb[k],W4)
for k,(du,dd) in enumerate(((5.6,1.6),(4.6,1.1))):                               # ripples on the water, seen over the rim
    pts=oval(du,0.5,dd,n=12); st.poly(pts[2:-2],W4)

# ===================================================================== the street
st.layer("street")
stones(st,P(XL,-3,G),P(XR,-3,G),P(XL,DE,G),P(XR,DE,G),rows=30,per_row=26,seed=4,min_h=1.4)
for x in (XL+170,XR-170):                                                        # narrow pavements with a kerb
    st.line(*P(x,-3,G),*P(x,DE,G),W2)
    st.line(*P(x,-3,H(0.12)),*P(x,DE,H(0.12)),W3)

# ===================================================================== the palazzi
def portal(x,a,b,sd,seed,near=False):
    """A shop in a Roman arched portal on wall plane x, between depths a and b: a moulded stone
    arch with voussoirs and a keystone, a glazed fanlight with radiating bars, then either a blank
    fascia or a canvas awning at the springing, a display window with mullions over a stall riser,
    a glazed door with a push bar, and a pair of brass wall lamps on the nearer shops."""
    r=random.Random(seed); mid=(a+b)/2; rr=(b-a)/2; SP=3.6
    outer=[P(x,a-0.25,G)]+arch_side(x,a-0.25,b+0.25,H(SP))+[P(x,b+0.25,G)]
    st.poly(outer,W3)                                                            # the stone frame
    st.poly([P(x,a,G)]+arch_side(x,a,b,H(SP))+[P(x,b,G)],W2,True,occ=True)
    ov=arch_side(x,a-0.25,b+0.25,H(SP),n=12); iv=arch_side(x,a,b,H(SP),n=12)
    for k in range(1,12,2): st.line(*iv[k],*ov[k],W4)                            # voussoirs
    kq=[P(x,mid-0.2,H(SP+rr+0.4)),P(x,mid+0.2,H(SP+rr+0.4)),P(x,mid+0.14,H(SP+rr-0.05)),P(x,mid-0.14,H(SP+rr-0.05))]
    st.poly(kq,W3,True,occ=True)
    ai,bi=a+0.18,b-0.18                                                          # the shopfront frame inside the reveal
    lun=arch_side(x,ai,bi,H(SP),n=12)
    st.poly([P(x,ai,G)]+lun+[P(x,bi,G)],W3,True)
    st.line(*P(x,ai,H(SP)),*P(x,bi,H(SP)),W3)
    c=P(x,mid,H(SP))
    for k in (3,6,9): st.line(*c,*lun[k],W4)                                     # fanlight bars
    st.poly(arch_side(x,mid-0.35,mid+0.35,H(SP),n=6),W4)
    rev=side_q(x,a,ai,H(SP),G) if sd>0 else side_q(x,bi,b,H(SP),G)               # the reveal on the shadow side
    shade(st,rev)
    if r.random()<0.5:                                                           # a blank fascia
        fq=side_q(x,ai,bi,H(SP-0.08),H(SP-0.62)); st.poly(fq,W3,True)
        st.poly(side_q(x,ai+0.15,bi-0.15,H(SP-0.2),H(SP-0.5)),W4,True)
        awn=False
    else: awn=True
    top=SP-0.62
    dz=bi-0.95 if sd>0 else ai+0.95                                              # door on the far side of the portal
    d_a,d_b=(dz,bi-0.05) if sd>0 else (ai+0.05,dz)
    w_a,w_b=(ai+0.05,dz-0.1) if sd>0 else (dz+0.1,bi-0.05)
    st.poly(side_q(x,w_a,w_b,H(0.55),G),W3,True)                                 # stall riser
    st.poly(side_q(x,w_a+0.1,w_b-0.1,H(0.42),H(0.13)),W4,True)
    wq=side_q(x,w_a,w_b,H(top),H(0.55)); st.poly(wq,W3,True)                     # display window
    st.line(*quadpt(wq,0.5,0),*quadpt(wq,0.5,1),W4)
    st.line(*quadpt(wq,0,0.18),*quadpt(wq,1,0.18),W4)
    st.line(*quadpt(wq,0.62,0.4),*quadpt(wq,0.75,0.3),W4); st.line(*quadpt(wq,0.66,0.5),*quadpt(wq,0.82,0.38),W4)   # glints
    dq=side_q(x,d_a,d_b,H(top),G); st.poly(dq,W2,True)                           # the glazed door
    gq=[quadpt(dq,0.16,0.08),quadpt(dq,0.84,0.08),quadpt(dq,0.84,0.86),quadpt(dq,0.16,0.86)]
    st.poly(gq,W4,True); shade(st,[quadpt(gq,0.5,0),quadpt(gq,1,0),quadpt(gq,1,1),quadpt(gq,0.5,1)])
    hx=0.22 if sd>0 else 0.78
    st.line(*quadpt(dq,hx,0.42),*quadpt(dq,hx,0.62),W3)                          # push bar
    if awn:                                                                      # a canvas awning at the springing
        st.layer(f"awn{seed}")
        AO=x+sd*230
        aq=[P(x,ai,H(SP-0.1)),P(x,bi,H(SP-0.1)),P(AO,bi,H(SP-0.95)),P(AO,ai,H(SP-0.95))]
        st.poly(aq,W2,True,occ=True)
        for k in range(1,7): st.line(*quadpt(aq,k/7,0),*quadpt(aq,k/7,1),W4)    # stripes
        v0,v1=P(AO,ai,H(SP-0.95)),P(AO,bi,H(SP-0.95)); n_=6; dpt="M"+f"{v0[0]} {v0[1]}"
        for k in range(n_):
            p0=mix(v0,v1,k/n_); p1=mix(v0,v1,(k+1)/n_); m_=mix(p0,p1,0.5)
            dpt+=f"Q{m_[0]} {m_[1]+abs(p1[1]-p0[1])*0.9+0.35*M*sc((ai+bi)/2)} {p1[0]} {p1[1]}"
        st.curve(dpt,W3)                                                         # scalloped valance
        st.line(*P(x,ai,H(SP-1.0)),*v0,W4)                                       # the arm
        st.layer(f"awn{seed}-x")
    if near:                                                                     # brass lamps on scrolled brackets
        for dd in (a-0.5,):
            st.layer(f"plamp{seed}{dd}")
            wpt=P(x,dd,H(3.1)); s_=1.0*sc(dd); tip=(wpt[0]+sd*55*s_,wpt[1]-4*s_)
            st.curve(f"M{wpt[0]} {wpt[1]}Q{wpt[0]+sd*30*s_} {wpt[1]-22*s_} {tip[0]} {tip[1]}",W3)
            st.line(*wpt,*P(x,dd,H(2.9)),W3)
            lx,ly=tip[0],tip[1]+4*s_
            lt=[(lx-10*s_,ly),(lx+10*s_,ly),(lx+7*s_,ly+26*s_),(lx-7*s_,ly+26*s_)]
            st.poly([(lx-13*s_,ly),(lx+13*s_,ly),(lx,ly-9*s_)],W3,True,occ=True)
            st.poly(lt,W3,True,occ=True); st.line(lx,ly,lx,ly+26*s_,W4)
            st.poly([(lx-7*s_,ly+26*s_),(lx+7*s_,ly+26*s_),(lx,ly+33*s_)],W3,True,occ=True)

def palazzo(x,d0,d1,floors,seed,cols=3,sd=1,roof=None,balcony=True):
    """A Roman palazzo on wall plane x (sd = +1 on the left, -1 on the right): rusticated ground floor
    with arched shop portals, a piano nobile with alternating pediments and an iron balcony, upper
    floors with open louvred shutters, a deep bracketed cornice and the tiled eaves."""
    GF=5.2; FL=3.6; top=GF+FL*floors+0.4
    st.layer(f"p{seed}-chim")
    if roof=="chimney":                                                          # chimneys with little tiled caps, behind the eaves
        for dd in (d0+2.0,d1-2.5):
            cx0=x-sd*(120 if sd>0 else 230)
            ch=4.6 if sd>0 else 6.2
            q=front_q(cx0,cx0-sd*110,dd,H(top+ch),H(top+1.3)); st.poly(q,W2,True,occ=True)
            shade(st,[mix(q[0],q[1],0.6),q[1],q[2],mix(q[3],q[2],0.6)])
            st.poly([P(cx0+sd*20,dd,H(top+ch)),P(cx0-sd*130,dd,H(top+ch)),P(cx0-sd*55,dd,H(top+ch+1.0))],W2,True,occ=True)
            for u in (0.3,0.7): st.line(*mix(q[0],q[3],u),*mix(q[1],q[2],u),W4)
    st.layer(f"p{seed}")
    st.poly(side_q(x,d0,d1,H(top),G),W2,True,occ=True)
    for k in range(1,11): st.line(*P(x,d0,H(k*0.5)),*P(x,d1,H(k*0.5)),W4)        # bugnato courses
    st.poly(side_q(x,d0,d1,H(GF+0.4),H(GF)),W2,True)
    n=max(2,int((d1-d0)/4.2))
    st.layer(f"p{seed}-gf")
    for j in range(n):                                                           # shop portals
        a=d0+(d1-d0)*(j+0.18)/n; b=d0+(d1-d0)*(j+0.82)/n; mid=(a+b)/2; rr=(b-a)/2
        portal(x,a,b,sd,seed*7+j,near=(a<16))
    st.layer(f"p{seed}-up")
    for fl in range(floors):
        hb=H(GF+0.4+FL*fl+0.9); ht=H(GF+0.4+FL*fl+3.1)
        st.line(*P(x,d0,H(GF+0.4+FL*fl)),*P(x,d1,H(GF+0.4+FL*fl)),W4)
        for j in range(cols):
            a=d0+(d1-d0)*(j+0.34)/cols; b=d0+(d1-d0)*(j+0.66)/cols; mid=(a+b)/2
            st.poly(side_q(x,a-0.15,b+0.15,ht-6,hb+6),W3,True)                   # stone frame
            sash(st,side_q(x,a,b,ht,hb),2,3,0.3,side="left" if sd>0 else "right",reveal=0.2,sill=True,lintel=False)
            if fl==0:                                                            # piano nobile: pediments
                if j%2==0: st.poly([P(x,a-0.3,ht-8),P(x,mid,ht-0.7*M),P(x,b+0.3,ht-8)],W2,True)
                else:
                    seg=[P(x,a-0.3+(b-a+0.6)*k/10,ht-8-0.35*M*math.sin(math.pi*k/10)) for k in range(11)]
                    st.poly(seg,W2,True)                                         # segmental pediment
            else:
                st.poly(side_q(x,a-0.25,b+0.25,ht-20,ht-6),W3,True)               # cornice hood
                for s0,s1 in ((a-0.62,a-0.08),(b+0.08,b+0.62)):                 # open louvred shutters
                    sq=side_q(x,s0,s1,ht,hb); st.poly(sq,W3,True)
                    for k in range(1,10): st.line(*mix(sq[0],sq[3],k/10),*mix(sq[1],sq[2],k/10),W4)
        if fl==0 and balcony:                                                    # iron balcony on the middle window
            j=cols//2; a=d0+(d1-d0)*(j+0.24)/cols; b=d0+(d1-d0)*(j+0.76)/cols
            BO=x+sd*110
            st.poly([P(x,a,hb),P(x,b,hb),P(BO,b,hb),P(BO,a,hb)],W2,True,occ=True)
            st.poly([P(BO,a,hb),P(BO,b,hb),P(BO,b,hb+24),P(BO,a,hb+24)],W2,True,occ=True)
            rl=[P(BO,a,hb),P(BO,b,hb),P(BO,b,H(GF+0.4+1.9)),P(BO,a,H(GF+0.4+1.9))]
            st.poly(rl,W2,True,occ=True)
            for k in range(1,12): st.line(*quadpt(rl,k/12,0),*quadpt(rl,k/12,1),W4)
            st.line(*quadpt(rl,0,0.2),*quadpt(rl,1,0.2),W4)
            for u in (0.15,0.85):
                b0=P(x,a+(b-a)*u,hb+24); b1=P(x,a+(b-a)*u,hb+90); b2=P(BO,a+(b-a)*u,hb+24)
                st.curve(f"M{b1[0]} {b1[1]}Q{b0[0]} {b0[1]} {b2[0]} {b2[1]}",W3)
    st.layer(f"p{seed}-top")                                                     # the cornicione seen from below
    CO=x+sd*110
    def cp(xx,dd,hh): return P(xx,dd,H(top+hh))
    st.poly(side_q(x,d0,d1,H(top),H(top-0.4)),W3,True,occ=True)                  # bed moulding with dentils
    nd=int((d1-d0)/0.32)
    for k in range(nd):
        dd=d0+(d1-d0)*(k+0.25)/nd; st.poly(side_q(x,dd,dd+(d1-d0)/nd*0.5,H(top-0.08),H(top-0.32)),W4,True)
    ce=[cp(x,d0,0),cp(x,d1,0),cp(CO,d1,0.9),cp(CO,d0,0.9)]
    st.poly(ce,W3,True,occ=True)                                                 # the soffit, in light shade
    shade(st,ce)
    st.poly([cp(CO,d0,0.9),cp(CO,d1,0.9),cp(CO,d1,1.35),cp(CO,d0,1.35)],W2,True,occ=True)   # corona
    st.line(*cp(CO,d0,1.1),*cp(CO,d1,1.1),W4)
    st.poly([cp(CO+sd*8,d0,1.35),cp(CO+sd*8,d1,1.35),cp(CO+sd*8,d1,1.45),cp(CO+sd*8,d0,1.45)],W3,True,occ=True)
    st.layer(f"p{seed}-mod")                                                     # carved modillions, lit against the shade
    m_=max(2,int((d1-d0)/0.85))
    for k in range(m_):
        dd=d0+0.35+(d1-d0-0.7)*k/(m_-1); w_=0.22
        q=[cp(x,dd,0),cp(x,dd+w_,0),cp(CO-sd*20,dd+w_,0.75),cp(CO-sd*20,dd,0.75)]
        st.poly(q,W4,True,occ=True)
    st.layer(f"p{seed}-roof")                                                    # terracotta eaves: coppi ends over the corona
    nt=int((d1-d0)*2.6)
    for k in range(nt):
        da=d0+(d1-d0)*k/nt; db_=d0+(d1-d0)*(k+1)/nt
        a_=P(CO+sd*8,da,H(top+1.45)); b_=P(CO+sd*8,db_,H(top+1.45)); r_=abs(b_[0]-a_[0])+abs(b_[1]-a_[1])
        m_=P(CO+sd*8,(da+db_)/2,H(top+1.45))
        st.curve(f"M{a_[0]} {a_[1]}Q{m_[0]} {m_[1]-r_*1.1} {b_[0]} {b_[1]}",W3 if r_>3 else W4)
        if r_>4:
            i0=mix(a_,b_,0.25); i1=mix(a_,b_,0.75); st.curve(f"M{i0[0]} {i0[1]}Q{m_[0]} {m_[1]-r_*0.6} {i1[0]} {i1[1]}",W4)
    rl0=P(CO+sd*8,d0,H(top+1.45)); rl1=P(CO+sd*8,d1,H(top+1.45))
    st.line(*rl0,*rl1,W4)

palazzo(XL,34,DE,4,4,cols=2,sd=1,roof="chimney")
palazzo(XR,32,DE,4,14,cols=2,sd=-1,roof="chimney")
palazzo(XL,22,34,5,3,cols=3,sd=1,roof="chimney")
palazzo(XR,18,32,4,13,cols=3,sd=-1,roof="chimney",balcony=False)
palazzo(XL,9,22,4,2,cols=3,sd=1,roof="chimney")
palazzo(XR,5,18,5,12,cols=3,sd=-1)
palazzo(XL,-3,9,5,1,cols=3,sd=1,balcony=False)
palazzo(XR,-3,5,5,11,cols=1,sd=-1,balcony=False)

# ===================================================================== lanterns on scrolled brackets
def lantern(x,d,h):
    """An iron lantern hung from a scrolled bracket on the wall plane x."""
    s=1.4*sc(d); a=P(x,d,h); side=-1 if x<VP[0] else 1; tip=(a[0]-side*150*s,a[1]+10*s)
    st.curve(f"M{a[0]} {a[1]}L{tip[0]} {tip[1]}",W2)
    st.curve(f"M{a[0]} {a[1]+30*s}Q{a[0]-side*60*s} {a[1]+30*s} {a[0]-side*80*s} {a[1]+6*s}",W3)
    for k in range(3):
        cx_=a[0]-side*(30+k*40)*s; st.curve(f"M{cx_} {a[1]+2*s}Q{cx_-side*14*s} {a[1]+20*s} {cx_-side*2*s} {a[1]+26*s}Q{cx_+side*8*s} {a[1]+18*s} {cx_} {a[1]+12*s}",W4)
    lx,ly=tip
    st.line(lx,ly,lx,ly+14*s,W3)
    st.poly([(lx-30*s,ly+30*s),(lx+30*s,ly+30*s),(lx,ly+10*s)],W2,True,occ=True)
    lt=[(lx-26*s,ly+30*s),(lx+26*s,ly+30*s),(lx+18*s,ly+96*s),(lx-18*s,ly+96*s)]
    st.poly(lt,W2,True,occ=True)
    for u in (0.33,0.66): st.line(*quadpt(lt,u,0),*quadpt(lt,u,1),W4)
    st.poly([(lx-20*s,ly+96*s),(lx+20*s,ly+96*s),(lx+8*s,ly+110*s),(lx-8*s,ly+110*s)],W2,True,occ=True)
    st.circle(lx,ly+4*s,4*s,W3)
    shade(st,[(lx+2*s,ly+30*s),(lx+26*s,ly+30*s),(lx+18*s,ly+96*s),(lx+2*s,ly+96*s)])
for i,(x,d,h) in enumerate(((XL,30,H(5.0)),(XR,26,H(5.0)),(XL,14,H(5.0)),(XR,2.5,H(5.2)))):
    st.layer(f"lantern{i}"); lantern(x,d,h)

# ===================================================================== a Vespa at the right kerb
def ellipse(cx_,cy_,rx,ry,w):
    """An ellipse as four cubic arcs (photo coordinates)."""
    kk=0.5523
    st.curve(f"M{cx_-rx} {cy_}C{cx_-rx} {cy_-ry*kk} {cx_-rx*kk} {cy_-ry} {cx_} {cy_-ry}C{cx_+rx*kk} {cy_-ry} {cx_+rx} {cy_-ry*kk} {cx_+rx} {cy_}"
             f"C{cx_+rx} {cy_+ry*kk} {cx_+rx*kk} {cy_+ry} {cx_} {cy_+ry}C{cx_-rx*kk} {cy_+ry} {cx_-rx} {cy_+ry*kk} {cx_-rx} {cy_}Z",w)
def vespa(x,d,F=1,c=1.0,tag=""):
    """A Vespa side-on, in metres: 10-inch wheels, the bulbous rear cowl over the engine, the long
    saddle, the floorboard, the curved leg shield, the teardrop front mudguard and the handlebar
    with its round headlamp. (x, d) is the ground point under the rear hub; F = -1 faces left; c < 1
    foreshortens it when it is parked at an angle to the street."""
    k=M*sc(d); bx,by=P(x,d,G)
    def Q(u,v): return (bx+F*u*k*c, by-v*k)
    def C(*pts): return " ".join(f"{f(Q(*p)[0])} {f(Q(*p)[1])}" for p in pts)
    rw,fw=(0,0.22),(1.2,0.22)
    st.layer("vespa-wheels"+tag)
    for wc in (rw,fw):
        for rr_,w_ in ((0.22,W2),(0.13,W4),(0.04,W4)): ellipse(*Q(*wc),rr_*k*c,rr_*k,w_)
        X,Y=st.T(*Q(*wc)); st.d.occ_circle(X,Y,0.22*k*c*st.S,0.22*k*st.S)
    st.layer("vespa"+tag)
    cowl=[(-0.34,0.3),(-0.36,0.5),(-0.22,0.7),(0.06,0.76),(0.36,0.72),(0.52,0.56),(0.54,0.3),(0.26,0.3),(0,0.48),(-0.26,0.3)]
    st.curve("M"+C((-0.34,0.30))+"C"+C((-0.38,0.58),(-0.18,0.76),(0.08,0.76))+"C"+C((0.34,0.76),(0.54,0.62),(0.54,0.30))
             +"L"+C((0.27,0.30))+"Q"+C((0.0,0.62),(-0.27,0.30))+"Z",W2)                       # rear cowl over the wheel
    st.d.occ_poly([st.T(*Q(*p)) for p in cowl])
    for v in (0.42,0.48,0.54): st.curve("M"+C((0.30,v))+"L"+C((0.44,v-0.02)),W4)               # engine louvres
    shade(st,[Q(0.18,0.62),Q(0.44,0.6),Q(0.53,0.32),Q(0.3,0.32)])
    st.curve("M"+C((-0.26,0.77))+"Q"+C((-0.24,0.88),(-0.08,0.88))+"L"+C((0.40,0.85))+"Q"+C((0.46,0.84),(0.44,0.76))+"Z",W2)   # saddle
    st.d.occ_poly([st.T(*Q(*p)) for p in ((-0.26,0.77),(-0.22,0.88),(0.44,0.85),(0.44,0.76))])
    st.poly([Q(-0.36,0.6),Q(-0.4,0.62),Q(-0.4,0.56),Q(-0.35,0.54)],W3,True)                  # tail light
    fb=[Q(0.54,0.30),Q(0.96,0.30),Q(0.96,0.24),Q(0.54,0.24)]; st.poly(fb,W2,True,occ=True)     # floorboard
    st.curve("M"+C((0.92,0.30))+"C"+C((0.96,0.58),(0.97,0.86),(0.99,1.0))+"L"+C((1.08,1.0))
             +"C"+C((1.10,0.82),(1.12,0.54),(1.06,0.30))+"Z",W2)                                  # leg shield
    st.d.occ_poly([st.T(*Q(*p)) for p in ((0.92,0.30),(0.97,0.7),(0.99,1.0),(1.08,1.0),(1.11,0.6),(1.06,0.30))])
    st.curve("M"+C((1.0,0.36))+"C"+C((1.04,0.6),(1.05,0.8),(1.04,0.96)),W4)
    st.line(*Q(1.04,0.34),*Q(1.18,0.22),W3)                                                      # front link
    st.curve("M"+C((1.0,0.36))+"C"+C((1.04,0.52),(1.30,0.54),(1.40,0.34))+"L"+C((1.36,0.32))
             +"C"+C((1.28,0.46),(1.10,0.46),(1.06,0.34))+"Z",W2)                                  # teardrop mudguard
    st.d.occ_poly([st.T(*Q(*p)) for p in ((1.0,0.36),(1.2,0.5),(1.40,0.34),(1.06,0.34))])
    st.line(*Q(1.04,1.0),*Q(1.03,1.08),W2)                                                       # steering column
    st.poly([Q(0.86,1.08),Q(1.16,1.08),Q(1.16,1.13),Q(0.86,1.13)],W2,True,occ=True)              # handlebar
    st.line(*Q(0.80,1.11),*Q(0.86,1.11),W1)                                                      # grip
    ellipse(*Q(1.16,1.06),0.06*k*max(c,0.5),0.06*k,W2); ellipse(*Q(1.16,1.06),0.035*k*max(c,0.5),0.035*k,W4)                    # headlamp
    st.line(*Q(0.62,0.24),*Q(0.58,0.0),W3); st.line(*Q(0.82,0.24),*Q(0.86,0.0),W3)              # centre stand
vespa(XL+330,6.5,1,1.0,"b")                                                    # two Vespas, far to near
vespa(XR-330,1.0,-1)

save(st,"rome")
