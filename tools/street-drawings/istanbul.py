# Reference photo: File:Nostalgic tram on Istiklal Avenue in Istanbul.jpg by Janderk1968 (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Nostalgic_tram_on_Istiklal_Avenue_in_Istanbul.jpg
# İstiklal Caddesi in Beyoğlu, looking down the avenue: the red nostalgic tram coming toward us on its
# metre-gauge rails, seen three-quarters from the front, with its trailer behind, the bow collector
# pressed up against the contact wire and the span wires across the street; the late-Ottoman and
# Levantine apartment houses on both sides with their cumbas (closed bay windows on carved consoles),
# iron balconies, pedimented and arched windows, deep bracketed cornices and glazed shop floors; a
# Turkish flag out from a balcony, the granite setts, and the Galata Tower over the roofs where the
# avenue bends. Laid out after the photo (1280 x 1034) and redrawn in one-point perspective as an ink
# illustration after the approved recipe; the tower is moved into view to place the street. People,
# the route board, fleet numbers and all lettering are left out.
from streetlib import *
import random, math
st=Street(1280,x0=-60,x1=1340,y0=-40,top=0)
VP=(240,680); op=OnePoint(st,VP)
G=900; M=130                              # ground at the picture plane; photo px per metre at z = 1
def Z(d): return 1+d*0.11                 # depth in metres to z
def P(x,d,h): return op.P(x,Z(d),h)
def H(m): return G-m*M
def sc(d): return 1/Z(d)
XL,XR=-260,1560                           # the building lines (14 m apart)
DE=46                                     # where the avenue bends out of sight
TC=1000; GA=0.5*M                          # the track's centre line and half the metre gauge
def fq(x0,x1,d,m0,m1): return [P(x0,d,H(m0)),P(x1,d,H(m0)),P(x1,d,H(m1)),P(x0,d,H(m1))]   # facing us; m0 top, m1 bottom (metres)
def sq(x,d0,d1,m0,m1): return [P(x,d0,H(m0)),P(x,d1,H(m0)),P(x,d1,H(m1)),P(x,d0,H(m1))]   # in a plane along the street
def arch_side(x,d0,d1,ms,n=12):
    dc=(d0+d1)/2; r=(d1-d0)/2
    return [P(x,dc-r*math.cos(math.pi*k/n),H(ms+r*math.sin(math.pi*k/n))) for k in range(n+1)]
def arch_front(x0,x1,d,ms,n=12):
    xc=(x0+x1)/2; r=(x1-x0)/2
    return [P(xc-r*math.cos(math.pi*k/n),d,H(ms)-r*math.sin(math.pi*k/n)) for k in range(n+1)]
def hull(pts):
    pts=sorted(set((round(x,2),round(y,2)) for x,y in pts))
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[]; up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
def grow(poly,pad):
    """A convex polygon pushed out by pad on every side: the clean margin round a figure."""
    n=len(poly); lines=[]
    ar=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n)); sg=1 if ar>0 else -1
    for i in range(n):
        a,b=poly[i],poly[(i+1)%n]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        nx,ny=dy/L*sg*pad,-dx/L*sg*pad; lines.append(((a[0]+nx,a[1]+ny),(dx,dy)))
    out=[]
    for i in range(n):
        (p,r),(q,s_)=lines[i-1],lines[i]; den=r[0]*s_[1]-r[1]*s_[0]
        if abs(den)<1e-9: out.append(q); continue
        t=((q[0]-p[0])*s_[1]-(q[1]-p[1])*s_[0])/den; out.append((p[0]+r[0]*t,p[1]+r[1]*t))
    return out
def halo(pts,pad=7): st.occ(grow(hull(pts),pad))
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)

# ===================================================================== sky
st.back()
bird(470,150,1.5); bird(515,176,1.1)

# ===================================================================== the setts, the drainage channels and the rails
dd=-3.0; k=0
while dd<DE:
    step=0.55
    while (P(XL,dd+step,G)[1]-P(XL,dd,G)[1])>-8 and step<16: step*=2   # thin out the courses into the distance
    a=P(XL,dd,G); b=P(XR,dd,G); dy=abs(P(XL,dd+step,G)[1]-a[1])
    if dy<6: break
    if dd>-3.0: st.line(*a,*b,W4)
    if dy>7:                                                                   # staggered joints in the near courses
        x=XL+(k%2)*0.45*M
        while x<XR: st.line(*P(x,dd,G),*P(x,dd+step,G),W4); x+=0.9*M
    dd+=step; k+=1
for x in (XL+1.3*M,XR-1.6*M):
    st.line(*P(x,-3,G),*P(x,DE,G),W3); st.line(*P(x+0.3*M,-3,G),*P(x+0.3*M,DE,G),W4)
for x in (TC-GA,TC+GA):                                                        # grooved rails, each laid between long edge stones
    st.line(*P(x-8,-3,G),*P(x-8,DE,G),W2); st.line(*P(x+6,-3,G),*P(x+6,DE,G),W3)
    for o in (-0.2*M,0.2*M): st.line(*P(x+o,-3,G),*P(x+o,DE,G),W4)
    e=-3.0
    while e<DE:
        if abs(P(x,e+0.7,G)[1]-P(x,e,G)[1])<5: break
        for o0,o1 in ((-0.2*M,-8),(6,0.2*M)): st.line(*P(x+o0,e,G),*P(x+o1,e,G),W4)
        e+=0.7


# ===================================================================== the Galata Tower over the roofs
st.layer("galata")
GD=120; GX=1376; R=5.6
def ring(r,m0,m1): return fq(GX-r*M,GX+r*M,GD,m0,m1)
body=[P(GX-R*M,GD,H(14)),P(GX+R*M,GD,H(14)),P(GX+(R-0.4)*M,GD,H(51)),P(GX-(R-0.4)*M,GD,H(51))]
st.poly(body,W2,True,occ=True)
shade(st,[mix(body[0],body[1],0.66),body[1],body[2],mix(body[3],body[2],0.66)])   # the round shaft's shaded side
for m in (31,43):
    st.poly(fq(GX-0.4*M,GX+0.4*M,GD,m+2.8,m),W4,True)                            # slit windows
    st.poly(fq(GX-3.4*M,GX-2.7*M,GD,m+2.6,m+0.2),W4,True)
st.poly(ring(R+0.8,52.6,51),W2,True,occ=True)                                    # the corbelled gallery
for k in range(7):
    x=GX-(R+0.4)*M+k*(R+0.4)*M/3; st.line(*P(x,GD,H(51)),*P(x+0.25*M*(1 if x>GX else -1)*0,GD,H(50.2)),W4)
st.poly(ring(R,57,52.6),W2,True,occ=True)                                       # the arcaded lookout storey
for k in range(5):
    x0=GX-(R-0.6)*M+k*2.0*M
    st.poly([P(x0,GD,H(53.2))]+arch_front(x0,x0+1.0*M,GD,55.6,8)+[P(x0+1.0*M,GD,H(53.2))],W4,True)
shade(st,[mix(P(GX-R*M,GD,H(57)),P(GX+R*M,GD,H(57)),0.75),P(GX+R*M,GD,H(57)),P(GX+R*M,GD,H(52.6)),mix(P(GX-R*M,GD,H(52.6)),P(GX+R*M,GD,H(52.6)),0.75)])
st.poly(ring(R+0.4,57.6,57),W3,True,occ=True)
cone=[P(GX-(R+0.3)*M,GD,H(57.6)),P(GX+(R+0.3)*M,GD,H(57.6)),P(GX,GD,H(69))]
st.poly(cone,W2,True,occ=True); shade(st,[P(GX+0.5*M,GD,H(57.6)),cone[1],cone[2]])
st.line(*P(GX,GD,H(69)),*P(GX,GD,H(72)),W3)

# ===================================================================== the houses where the avenue bends, seen square-on
st.layer("end")
def end_house(a,b,top):
    st.poly(fq(a,b,DE,top,0),W2,True,occ=True)
    n=max(2,int((b-a)/(2.6*M)))
    for fl in range(int((top-4.4)/3.4)):
        mb=4.4+fl*3.4+0.8
        for j in range(n):
            wx=a+(b-a)*(j+0.5)/n; ww=0.42*M
            q=fq(wx-ww,wx+ww,DE,mb+2.0,mb); st.poly(q,W4,True); st.line(*mix(q[0],q[1],0.5),*mix(q[3],q[2],0.5),W4)
    st.poly(fq(a-0.4*M,b+0.4*M,DE,top+0.5,top),W3,True,occ=True)
    st.poly([P(a-0.2*M,DE,H(top+0.5)),P(b+0.2*M,DE,H(top+0.5)),P(b-2.0*M,DE,H(top+2.0)),P(a+2.0*M,DE,H(top+2.0))],W3,True,occ=True)
    st.poly(fq(a+0.3*M,b-0.3*M,DE,4.0,3.3),W4,True)
    for j in range(n):
        g=fq(a+(b-a)*j/n+0.4*M,a+(b-a)*(j+1)/n-0.4*M,DE,3.0,0.4); st.poly(g,W4,True); shade(st,g)
end_house(XL-300,XL+620,17.5)
end_house(XL+620,XL+1350,13.5)
end_house(XL+1350,XR+300,16.5)

# ===================================================================== the late-Ottoman apartment houses
def shop(X,d0,d1,GF):
    """A glazed shop floor: pilasters, a blank fascia under the string course, display windows on a
    low stall riser and a recessed door."""
    st.poly(sq(X,d0+0.3,d1-0.3,GF-0.35,GF-1.15),W2,True)
    st.poly(sq(X,d0+0.45,d1-0.45,GF-0.5,GF-1.0),W4,True)
    n=max(2,int((d1-d0)/3.2))
    for j in range(n):
        a=d0+0.5+(d1-d0-1.0)*j/n; b=d0+0.5+(d1-d0-1.0)*(j+1)/n
        if j==n//2:
            m=(a+b)/2; dq=sq(X,m-0.65,m+0.65,GF-1.4,0); st.poly(dq,W2,True)      # a glazed double door under a transom
            st.line(*mix(dq[0],dq[3],0.25),*mix(dq[1],dq[2],0.25),W3); st.line(*quadpt(dq,0.5,0.25),*quadpt(dq,0.5,1),W3)
            shade(st,[mix(dq[0],dq[3],0.25),mix(dq[1],dq[2],0.25),dq[2],dq[3]])
            for e0,e1 in ((a+0.1,m-0.8),(m+0.8,b-0.1)):
                if e1-e0>0.5: st.poly(sq(X,e0,e1,GF-1.4,0.55),W3,True); st.poly(sq(X,e0,e1,0.55,0),W4,True)
        else:
            g=sq(X,a+0.1,b-0.1,GF-1.4,0.55); st.poly(g,W3,True)
            st.line(*mix(g[0],g[3],0.22),*mix(g[1],g[2],0.22),W4)                     # transom bar
            st.line(*quadpt(g,0.5,0.22),*quadpt(g,0.5,1),W4)
            shade(st,[g[0],g[1],mix(g[1],g[2],0.22),mix(g[0],g[3],0.22)])
            st.poly(sq(X,a+0.1,b-0.1,0.55,0),W4,True)
    for e in (d0+0.15,d1-0.15):                                               # rusticated pilasters
        st.poly(sq(X,e-0.15,e+0.15,GF-0.3,0),W3,True)
        for k in range(1,int((GF-0.3)/0.45)): st.line(*P(X,e-0.15,H(k*0.45)),*P(X,e+0.15,H(k*0.45)),W4)

def bracket(X,sd,dd,m0,proj,drop):
    """A carved console in the plane across the street at depth dd, from the wall at m0-drop out and up
    to the soffit at m0, proj metres out from the wall."""
    a=P(X,dd,H(m0-drop)); c=P(X+sd*proj*0.12*M,dd,H(m0-drop*0.1)); b=P(X+sd*proj*M,dd,H(m0))
    a2=P(X,dd,H(m0-drop*0.4)); e=P(X+sd*proj*0.45*M,dd,H(m0)); c2=P(X+sd*proj*0.12*M,dd,H(m0-drop*0.28))
    st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}L{e[0]} {e[1]}Q{c2[0]} {c2[1]} {a2[0]} {a2[1]}Z",W3)
    st.d.occ_poly(st.Ts([a,c,b,e,c2,a2]))

def cumba(X,sd,a,b,m0,m1,FL,seed):
    """A cumba: the closed bay window of an Ottoman house, on carved consoles. Hanging above eye
    level, it shows its end face, its long face along the street and its soffit."""
    Xo=X+sd*0.95*M; ws="left" if sd>0 else "right"
    st.layer(f"cb-brk{seed}")
    for e in (a+0.25,b-0.25): bracket(X,sd,e,m0,0.9,1.3)
    st.layer(f"cb{seed}")
    so=[P(X,a,H(m0)),P(Xo,a,H(m0)),P(Xo,b,H(m0)),P(X,b,H(m0))]
    st.poly(so,W2,True,occ=True); shade(st,so,deep=True)
    side=sq(Xo,a,b,m1,m0); end=fq(min(X,Xo),max(X,Xo),a,m1,m0)
    st.poly(side,W1,True,occ=True); st.poly(end,W1,True,occ=True)
    nf=int(round((m1-m0)/FL)); holes=[]
    for f_ in range(nf):
        fb=m0+f_*FL
        if f_: st.line(*P(Xo,a,H(fb)),*P(Xo,b,H(fb)),W3); st.line(*P(X,a,H(fb)),*P(Xo,a,H(fb)),W3)
        for u0,u1 in ((0.1,0.45),(0.55,0.9)):
            q=sq(Xo,a+(b-a)*u0,a+(b-a)*u1,fb+FL-0.45,fb+0.8); holes.append(q)
            sash(st,q,2,3,0.3,side=ws,reveal=0.16,sill=True,lintel=False)
            p=sq(Xo,a+(b-a)*u0,a+(b-a)*u1,fb+0.6,fb+0.2); st.poly(p,W4,True); holes.append(p)   # carved panel
        sash(st,fq(min(X,Xo)+0.25*M,max(X,Xo)-0.25*M,a,fb+FL-0.45,fb+0.8),1,2,0.3,side=ws,reveal=0.2,sill=True,lintel=False)
    if sd>0: shade(st,side,holes)                                            # a left-hand bay's long face is in shade
    st.layer(f"cb-cap{seed}")
    Xc=Xo+sd*0.12*M
    st.poly(sq(Xc,a-0.12,b+0.12,m1+0.4,m1),W2,True,occ=True)
    st.poly(fq(min(X,Xc),max(X,Xc),a-0.12,m1+0.4,m1),W2,True,occ=True)
    st.line(*P(Xc,a-0.12,H(m1+0.15)),*P(Xc,b+0.12,H(m1+0.15)),W4)

def balcony(X,sd,a,b,m,seed,proj=0.65):
    """An iron balcony on a stone slab: the slab with its shaded soffit on two consoles, and the
    railing with its bars between a top rail and two bands."""
    Xo=X+sd*proj*M
    st.layer(f"bl-brk{seed}")
    for e in (a+0.25,b-0.25): bracket(X,sd,e,m-0.15,proj*0.9,0.7)
    st.layer(f"bl{seed}")
    so=[P(X,a,H(m-0.15)),P(Xo,a,H(m-0.15)),P(Xo,b,H(m-0.15)),P(X,b,H(m-0.15))]
    st.poly(so,W3,True,occ=True); shade(st,so,deep=True)
    st.poly(sq(Xo,a,b,m,m-0.15),W2,True,occ=True); st.poly(fq(min(X,Xo),max(X,Xo),a,m,m-0.15),W2,True,occ=True)
    rl=sq(Xo,a,b,m+1.0,m); re=fq(min(X,Xo),max(X,Xo),a,m+1.0,m)
    st.d.occ_poly(st.Ts(rl)); st.d.occ_poly(st.Ts(re))
    for q,n in ((rl,max(6,int((b-a)*5))),(re,4)):
        st.line(*q[0],*q[1],W2); st.line(*mix(q[0],q[3],0.82),*mix(q[1],q[2],0.82),W4)
        st.line(*mix(q[0],q[3],0.2),*mix(q[1],q[2],0.2),W4)
        for k in range(n+1): st.line(*quadpt(q,k/n,0.2),*quadpt(q,k/n,1),W4 if 0<k<n else W3)

def flag(X,sd,dd,m):
    """The Turkish flag hanging from a short pole out from a balcony rail, in still air: the hoist
    along the pole, the cloth falling straight down in soft folds. The motif follows the official
    construction in units of the hoist G: the crescent's outer circle (diameter G/2) centred G/2 from
    the hoist, its inner circle (0.4 G) set G/16 toward the fly, so the crescent opens toward the fly,
    and the five-pointed star (circumscribed diameter G/4) just outside the opening, one point toward
    the crescent and two toward the fly. Hanging, the fly is below: the crescent opens downward and the
    star below it points one tip up at the crescent, two tips down."""
    st.layer(f"flag-halo{dd}")
    p0=P(X+sd*0.55*M,dd,H(m)); p1=P(X+sd*2.9*M,dd,H(m+0.5))
    A=mix(p0,p1,0.24); B=mix(p0,p1,0.94); Gs=math.hypot(B[0]-A[0],B[1]-A[1])
    def F(u,v):                                                               # u from the hoist toward the fly (0..1.5), v across (0..1)
        x=A[0]+(B[0]-A[0])*v+0.07*Gs*u*math.sin(v*math.pi*2.2+0.5)          # the folds deepen toward the fly
        y=A[1]+(B[1]-A[1])*v+u*Gs*(1-0.03*math.cos(v*math.pi*2.2+0.5))
        return (x,y)
    out=[F(0,k/12) for k in range(13)]+[F(1.5*k/12,1) for k in range(1,13)]+[F(1.5,1-k/24) for k in range(1,25)]+[F(1.5*(1-k/12),0) for k in range(1,12)]
    halo(out+[p0,p1],3)
    st.layer(f"flag{dd}")
    st.line(*p0,*p1,W2); st.circle(*p1,0.07*M*sc(dd),W3)
    st.poly(out,W2,True,occ=True)
    def crescent(g=0):
        c1,r1,c2,r2=(0.5,0.5),0.25,(0.5625,0.5),0.2
        dc=c2[0]-c1[0]; a=(r1*r1-r2*r2+dc*dc)/(2*dc); hh=math.sqrt(r1*r1-a*a)
        t1=math.atan2(hh,a); t2=math.atan2(hh,a-dc)
        pts=[(c1[0]+r1*math.cos(t),c1[1]+r1*math.sin(t)) for t in [t1+(2*math.pi-2*t1)*k/32 for k in range(33)]]
        pts+=[(c2[0]+r2*math.cos(t),c2[1]+r2*math.sin(t)) for t in [2*math.pi-t2-(2*math.pi-2*t2)*k/32 for k in range(33)]]
        return [F(u,v) for u,v in pts]
    def star(g):
        R=0.125+g; ri=0.125*0.382+g*0.6
        return [F(0.821+(R if j%2==0 else ri)*math.cos(math.pi+j*math.pi/5),0.5+(R if j%2==0 else ri)*math.sin(math.pi+j*math.pi/5)) for j in range(10)]   # one point toward the crescent
    field=[F(0.03,0.03+0.94*k/12) for k in range(13)]+[F(0.03+1.44*k/12,0.97) for k in range(1,13)]+[F(1.47,0.97-0.94*k/12) for k in range(1,13)]+[F(1.47-1.44*k/12,0.03) for k in range(1,12)]
    def disc(c,r): return [F(c[0]+r*math.cos(t*math.pi/24),c[1]+r*math.sin(t*math.pi/24)) for t in range(48)]
    shade(st,field,holes=[disc((0.5,0.5),0.285),star(0.045)])                 # the red field in hatch; the motif stays white,
    shade(st,disc((0.5625,0.5),0.17),holes=[star(0.045)])                     # with a clear margin round the crescent and star
    st.poly(crescent(0),W3,True)
    st.poly(star(0),W3,True)
    st.curve("M"+" L".join(f"{F(u,0.3)[0]} {F(u,0.3)[1]}" for u in (1.08,1.28,1.47)),W4)   # a crease low in the fly

def blade(X,sd,dd,GF,seed):
    """A shop sign out from the wall on a scrolled iron bracket: a framed board, left blank."""
    st.layer(f"blade-halo{seed}")
    k=sc(dd); a=P(X,dd,H(GF-0.2)); b=P(X+sd*1.2*M,dd,H(GF-0.2))
    pts=[P(X,dd,H(GF-0.1)),P(X+sd*1.25*M,dd,H(GF-0.1)),P(X+sd*1.25*M,dd,H(GF-1.55)),P(X,dd,H(GF-1.55))]
    halo(pts,4)
    st.layer(f"blade{seed}")
    st.line(*a,*b,W2)
    c=P(X+sd*0.1*M,dd,H(GF-0.75)); st.curve(f"M{c[0]} {c[1]}Q{P(X+sd*0.15*M,dd,H(GF-0.25))[0]} {P(X+sd*0.15*M,dd,H(GF-0.25))[1]} {P(X+sd*0.75*M,dd,H(GF-0.2))[0]} {P(X+sd*0.75*M,dd,H(GF-0.2))[1]}",W3)
    for u in (0.45,1.05): st.line(*P(X+sd*u*M,dd,H(GF-0.2)),*P(X+sd*u*M,dd,H(GF-0.42)),W3)
    bd=fq(min(X+sd*0.3*M,X+sd*1.2*M),max(X+sd*0.3*M,X+sd*1.2*M),dd,GF-0.42,GF-1.45); st.poly(bd,W2,True,occ=True)
    st.poly([quadpt(bd,0.1,0.12),quadpt(bd,0.9,0.12),quadpt(bd,0.9,0.88),quadpt(bd,0.1,0.88)],W4,True)
    shade(st,[quadpt(bd,0.55,0),quadpt(bd,1,0),quadpt(bd,1,1),quadpt(bd,0.55,1)])

def awning(X,sd,a,b,GF,seed):
    """A striped canvas awning over the shop windows: the sloping cloth seen from below with its
    stripes running out from the wall, the side cheek, and the scalloped valance."""
    st.layer(f"aw{seed}")
    Xo=X+sd*1.3*M; t,bm=GF-1.0,GF-1.75
    so=[P(X,a,H(t)),P(X,b,H(t)),P(Xo,b,H(bm)),P(Xo,a,H(bm))]
    st.poly(so,W2,True,occ=True)
    n=int((b-a)/0.35)
    for k in range(1,n):
        if k%2: st.line(*mix(so[0],so[1],k/n),*mix(so[3],so[2],k/n),W4)
    vl=sq(Xo,a,b,bm,bm-0.3); st.poly(vl,W2,True,occ=True)
    for k in range(n):
        p0=quadpt(vl,k/n,1); p1=quadpt(vl,(k+1)/n,1); c=mix(p0,p1,0.5)
        st.curve(f"M{p0[0]} {p0[1]}Q{c[0]} {c[1]+4} {p1[0]} {p1[1]}",W4)
    st.poly([P(X,a,H(t)),P(Xo,a,H(bm)),P(Xo,a,H(bm-0.3)),P(X,a,H(t-0.15))],W2,True,occ=True)
    for e in (a+0.1,b-0.1): st.line(*P(X,e,H(t-0.6)),*P(Xo,e,H(bm-0.05)),W3)     # the iron arms

def house(X,sd,d0,d1,floors,seed,cols=3,bay=None,balc=(),heads="ped",shutters=False,sign=None,aw=None):
    """A Pera apartment house of about 1900 on wall plane X (sd = +1 on the left, -1 on the right):
    a glazed shop floor, string courses, tall windows in stone surrounds under pediments or arched
    heads, a cumba over the middle, iron balconies, and a deep cornice on consoles under the eaves."""
    GF=4.6; FL=3.4; top=GF+FL*floors; ws="left" if sd>0 else "right"
    st.layer(f"h{seed}")
    st.poly(sq(X,d0,d1,top,0),W2,True,occ=True)
    st.poly(sq(X,d0,d1,GF+0.35,GF),W2,True)
    for f_ in range(1,floors):
        st.line(*P(X,d0,H(GF+FL*f_+0.05)),*P(X,d1,H(GF+FL*f_+0.05)),W3)
    for e in (d0+0.3,d1-0.3): st.poly(sq(X,e-0.3,e+0.3,top-0.4,GF+0.35),W4,True)   # flat pilasters at the party walls
    shop(X,d0,d1,GF)
    cw=(d1-d0)/cols
    for f_ in range(floors):
        fb=GF+FL*f_
        for c in range(cols):
            if bay and bay[0]<=c<=bay[1]: continue
            a=d0+cw*(c+0.32); b=d0+cw*(c+0.68); mid=(a+b)/2
            wt=fb+FL-0.6; wb=fb+0.75
            if heads=="arch":
                r=(b-a)/2*1.6                                                   # the head's rise in metres (depth is foreshortened)
                st.poly([P(X,a-0.14,H(wb-0.05))]+arch_side(X,a-0.14,b+0.14,wt-r+0.12)+[P(X,b+0.14,H(wb-0.05))],W4,True)
                ap=arch_side(X,a,b,wt-r)
                st.poly([P(X,a,H(wb))]+ap+[P(X,b,H(wb))],W3,True)
                shade(st,[P(X,a,H(wt-r))]+ap+[P(X,b,H(wt-r))],deep=True)
                g=sq(X,a+0.07,b-0.07,wt-r-0.05,wb+0.05); st.poly(g,W4,True)
                st.line(*mix(g[0],g[1],0.5),*mix(g[3],g[2],0.5),W4); st.line(*mix(g[0],g[3],0.4),*mix(g[1],g[2],0.4),W4)
                st.poly(sq(X,a-0.2,b+0.2,wb,wb-0.14),W3,True)
                st.poly(sq(X,mid-0.1,mid+0.1,wt+0.2,wt-0.3),W3,True)        # keystone
            else:
                st.poly(sq(X,a-0.14,b+0.14,wt+0.12,wb-0.05),W4,True)
                sash(st,sq(X,a,b,wt,wb),2,3,0.3,side=ws,reveal=0.18,sill=True,lintel=False)
                if shutters:                                                    # open louvred shutters
                    w_=(b-a)/2
                    for s0,s1 in ((a-0.16-w_,a-0.16),(b+0.16,b+0.16+w_)):
                        q=sq(X,s0,s1,wt,wb); st.poly(q,W3,True)
                        for k in range(1,9): st.line(*mix(q[0],q[3],k/9),*mix(q[1],q[2],k/9),W4)
                if f_%2==0:
                    st.poly([P(X,a-0.3,H(wt+0.2)),P(X,mid,H(wt+0.75)),P(X,b+0.3,H(wt+0.2))],W3,True)
                else:
                    st.poly([P(X,a-0.28+(b-a+0.56)*k/10,H(wt+0.2+0.4*math.sin(math.pi*k/10))) for k in range(11)],W3,True)
            ap_=sq(X,a,b,wb-0.2,wb-0.62); st.poly(ap_,W4,True)                    # the moulded apron under the window
            st.poly([quadpt(ap_,0.5,0.15),quadpt(ap_,0.85,0.5),quadpt(ap_,0.5,0.85),quadpt(ap_,0.15,0.5)],W4,True)
            if not shutters and c+1<cols and not (bay and bay[0]<=c+1<=bay[1]):  # a plaster panel between the windows
                a2=d0+cw*(c+1+0.32)
                pn=sq(X,b+0.3,a2-0.3,wt-0.15,wb+0.15)
                if a2-b>1.0: st.poly(pn,W4,True); st.poly([quadpt(pn,0.2,0.06),quadpt(pn,0.8,0.06),quadpt(pn,0.8,0.94),quadpt(pn,0.2,0.94)],W4,True)
    m_=max(2,int((d1-d0)/1.0))                                                # a frieze of swags under the cornice
    st.line(*P(X,d0,H(top-1.3)),*P(X,d1,H(top-1.3)),W4)
    for k in range(m_-1):
        e0=d0+0.45+(d1-d0-0.7)*k/(m_-1); e1=d0+0.35+(d1-d0-0.7)*(k+1)/(m_-1)
        a_=P(X,e0,H(top-0.5)); b_=P(X,e1,H(top-0.5)); c_=P(X,(e0+e1)/2,H(top-1.35))
        st.curve(f"M{a_[0]} {a_[1]}Q{c_[0]} {c_[1]} {b_[0]} {b_[1]}",W4)
    st.layer(f"h{seed}-top")                                                  # the cornice, seen from below
    CO=X+sd*0.8*M
    def cp(xx,e,hh): return P(xx,e,H(top+hh))
    st.poly(sq(X,d0,d1,top,top-0.4),W3,True,occ=True)
    nd=int((d1-d0)/0.35)
    for k in range(nd):
        e=d0+(d1-d0)*(k+0.25)/nd; st.poly(sq(X,e,e+(d1-d0)/nd*0.5,top-0.08,top-0.3),W4,True)
    ce=[cp(X,d0,0),cp(X,d1,0),cp(CO,d1,0.7),cp(CO,d0,0.7)]
    st.poly(ce,W3,True,occ=True); shade(st,ce)
    st.poly([cp(CO,d0,0.7),cp(CO,d1,0.7),cp(CO,d1,1.1),cp(CO,d0,1.1)],W2,True,occ=True)
    st.line(*cp(CO,d0,0.88),*cp(CO,d1,0.88),W4)
    st.poly(fq(min(X,CO),max(X,CO),d0,top+1.1,top+0.7),W2,True,occ=True)
    st.layer(f"h{seed}-mod")
    m_=max(2,int((d1-d0)/1.0))
    for k in range(m_):
        e=d0+0.35+(d1-d0-0.7)*k/(m_-1)
        st.poly([cp(X,e,0),cp(X,e+0.2,0),cp(CO-sd*14,e+0.2,0.62),cp(CO-sd*14,e,0.62)],W4,True,occ=True)
    st.layer(f"h{seed}-roof")                                                 # the tile ends along the eaves
    nt=int((d1-d0)*2.0)
    for k in range(nt):
        da=d0+(d1-d0)*k/nt; db_=d0+(d1-d0)*(k+1)/nt
        a_=P(CO,da,H(top+1.1)); b_=P(CO,db_,H(top+1.1)); r_=abs(b_[0]-a_[0])+abs(b_[1]-a_[1])
        m2=P(CO,(da+db_)/2,H(top+1.1)); st.curve(f"M{a_[0]} {a_[1]}Q{m2[0]} {m2[1]-r_*0.7} {b_[0]} {b_[1]}",W4)
    for k,(c,f_) in enumerate(balc):
        balcony(X,sd,d0+cw*(c+0.15),d0+cw*(c+0.85),GF+FL*f_+0.05,f"{seed}-{k}")
    if bay:
        cumba(X,sd,d0+cw*(bay[0]+0.1),d0+cw*(bay[1]+0.9),GF+0.6,top-0.35,FL,seed)
    if sign is not None: blade(X,sd,d0+sign,GF,seed)
    if aw: awning(X,sd,d0+aw[0],d0+aw[1],GF,seed)

house(XL,1,36,DE,4,8,cols=3,heads="arch")
house(XR,-1,34,DE,4,18,cols=3,bay=(1,1),shutters=True)
house(XL,1,25,36,5,7,cols=3,bay=(1,1))
house(XR,-1,23,34,4,17,cols=3,heads="arch",balc=((1,1),),sign=1.2)
house(XL,1,14,25,4,6,cols=3,heads="arch",balc=((1,0),(1,2)),sign=1.2)
house(XR,-1,11.5,23,5,16,cols=3,balc=((0,2),(2,2)),shutters=True)
flag(XR,-1,11.5+11.5/3*0.5,4.6+3.4*2+1.0)
house(XL,1,2,14,5,5,cols=3,bay=(1,1),balc=((0,1),(2,1)),aw=(0.6,4.4))
house(XR,-1,-1,11.5,4,15,cols=3,bay=(1,1),balc=((0,1),(2,1)),aw=(2.6,6.4))

# ===================================================================== the tram and its trailer
TA,TB=TC-1.15*M,TC+1.15*M                 # the car body's two sides
D0=0.4; D1=D0+9.0                          # the tram's front and back
E0=D1+0.7; E1=E0+7.4                       # the trailer
RED=dict(angle=45,gap=3.4)                 # the red of the livery: a light, open hatch (shadow is denser)
def red(poly,holes=()): clip_hatch(st,poly,holes,**RED)
def ell(x,dc,mc,r,n=30): return [P(x,dc+r*math.cos(2*math.pi*k/n),H(mc+r*math.sin(2*math.pi*k/n))) for k in range(n)]
def fdisc(x,d,m,r,n=24): return [P(x+r*M*math.cos(2*math.pi*k/n),d,H(m+r*math.sin(2*math.pi*k/n))) for k in range(n)]
def inset(q,u,v): return [quadpt(q,u,v),quadpt(q,1-u,v),quadpt(q,1-u,1-v),quadpt(q,u,1-v)]
st.layer("ground-shadow")                                                     # the shadow cast to the right
shade(st,[P(TB,D0,G),P(TB+1.5*M,D0+1.2,G),P(TB+1.5*M,E1,G),P(TB,E1,G)])

def running_gear(d0,d1,axles):
    """Under the body: the dark space, the disc wheels on the near rail with their tyres, hubs and
    bolt circles, the truck's side frame with the axleboxes, and the leaf spring."""
    st.layer(f"under{d0}")
    wx=TC-GA
    dk=sq(wx-0.12*M,d0+0.4,d1-0.4,0.9,0.12); st.poly(dk,W3,True,occ=True); shade(st,dk,deep=True)
    st.layer(f"wheels{d0}")
    for ax in axles:
        st.poly(ell(wx,ax,0.38,0.38),W2,True,occ=True); st.poly(ell(wx,ax,0.38,0.31),W4,True)
        st.poly(ell(wx,ax,0.38,0.1),W3,True)
        for k in range(6):
            t=k*math.pi/3; st.circle(*P(wx,ax+0.19*math.cos(t),H(0.38+0.19*math.sin(t))),0.022*M*sc(ax),W4)
    st.layer(f"truck{d0}")
    fx=wx-0.16*M
    tf=sq(fx,axles[0]-0.6,axles[-1]+0.6,0.86,0.76); st.poly(tf,W2,True,occ=True)
    for ax in axles:
        bx=sq(fx-0.02*M,ax-0.11,ax+0.11,0.52,0.26); st.poly(bx,W2,True,occ=True)
        st.line(*mix(bx[0],bx[3],0.5),*mix(bx[1],bx[2],0.5),W4)
        st.line(*P(fx,ax,H(0.52)),*P(fx,ax,H(0.76)),W3)
    m=(axles[0]+axles[-1])/2
    for k in range(3):
        a=P(fx,m-0.85+k*0.12,H(0.74)); b=P(fx,m+0.85-k*0.12,H(0.74)); c=P(fx,m,H(0.58+k*0.04))
        st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",W4 if k else W3)

def window_frame(q,big=True):
    """A cream window frame: the outer frame, the sash, the top light with its two small lights,
    and the head in shade."""
    st.poly(q,W2,True)
    gl=inset(q,0.06,0.06); st.poly(gl,W4,True)
    tl=mix(gl[0],gl[3],0.26),mix(gl[1],gl[2],0.26)
    st.line(*tl[0],*tl[1],W3); st.line(*mix(gl[0],gl[1],0.5),*mix(tl[0],tl[1],0.5),W4)
    shade(st,[gl[0],gl[1],mix(gl[1],gl[2],0.09),mix(gl[0],gl[3],0.09)])

def car_side(d0,d1,secs):
    """The car side in plane TA, in the İstiklal livery: the red lower body (light hatch) in panels
    with cream lining, the belt rail, the cream window band with its frames, the letter board, the
    white roof with its edge and the shadow under it."""
    st.poly(sq(TA,d0,d1,3.0,0.9),W1,True,occ=True)
    st.poly(sq(TA,d0,d1,1.88,1.74),W2,True)                                   # belt rail
    st.line(*P(TA,d0,H(2.84)),*P(TA,d1,H(2.84)),W4)                           # the letter board under the roof
    rf=sq(TA-0.07*M,d0-0.06,d1+0.06,3.16,2.98); st.poly(rf,W1,True,occ=True)
    st.line(*mix(rf[0],rf[3],0.45),*mix(rf[1],rf[2],0.45),W4)
    shade(st,sq(TA,d0,d1,2.98,2.9),deep=True)
    for kind,a,b in secs:
        a+=d0; b+=d0
        if kind in ("win","cab"):
            window_frame(sq(TA,a+0.1,b-0.1,2.78,1.96))
            pn=sq(TA,a+0.1,b-0.1,1.66,1.0); st.poly(pn,W3,True)                # a lined panel under it
            inn=inset(pn,0.06,0.12); st.poly(inn,W4,True); red(inn)
            st.line(*P(TA,b,H(1.74)),*P(TA,b,H(0.92)),W3)                      # the post between panels
        elif kind=="door":
            op_=sq(TA,a,b,2.9,0.9); st.poly(op_,W1,True)
            shade(st,sq(TA,a,b,2.9,2.4),deep=True)
            for e in (a+0.05,b-0.05): st.line(*P(TA-0.1*M,e,H(2.75)),*P(TA-0.1*M,e,H(1.05)),W2)   # grab rails
    st.line(*P(TA,d0+0.02,H(1.74)),*P(TA,d0+0.02,H(0.92)),W3)

def door_gate_and_step(a,b):
    """The folding lattice gate across the platform doorway, and the two-tread step beneath it."""
    st.layer(f"gate{a}")
    g=sq(TA,a+0.08,b-0.08,2.4,0.95); st.d.occ_poly(st.Ts(g)); st.poly(g,W3,True)
    n=4; rows=4
    for k in range(n+1): st.line(*quadpt(g,k/n,0),*quadpt(g,k/n,1),W4 if 0<k<n else W3)
    for k in range(n):
        for j in range(rows):
            p=[quadpt(g,k/n,j/rows),quadpt(g,(k+1)/n,j/rows),quadpt(g,(k+1)/n,(j+1)/rows),quadpt(g,k/n,(j+1)/rows)]
            st.line(*p[0],*p[2],W4); st.line(*p[1],*p[3],W4)
    st.layer(f"step{a}")
    for h,o in ((0.62,0.16),(0.36,0.34)):                                      # upper and lower tread, the lower one further out
        ox=TA-o*M
        top=[P(TA,a+0.05,H(h)),P(TA,b-0.05,H(h)),P(ox,b-0.05,H(h)),P(ox,a+0.05,H(h))]
        st.poly(top,W2,True,occ=True)
        for k in range(1,4): st.line(*mix(top[0],top[3],k/4),*mix(top[1],top[2],k/4),W4)
        ed=sq(ox,a+0.05,b-0.05,h,h-0.07); st.poly(ed,W2,True,occ=True)
    for e in (a+0.12,b-0.12): st.line(*P(TA-0.33*M,e,H(0.29)),*P(TA,e,H(0.9)),W3)   # the hangers

def roof_end(d,lift=0.3):
    """The arched end of the roof over a car's front, overhanging the body a little."""
    def arc(m_edge,m_top,x0,x1,n=16):
        return [P(x0+(x1-x0)*k/n,d,H(m_edge+(m_top-m_edge)*math.sin(math.pi*k/n))) for k in range(n+1)]
    lo=arc(2.98,2.98+lift,TA-0.07*M,TB+0.07*M); hi=arc(3.16,3.16+lift,TA-0.07*M,TB+0.07*M)
    st.poly(hi+lo[::-1],W1,True,occ=True)
    return arc(2.98,2.98+lift,TA,TB)

# a clean margin round the tram and its trailer, so the cars stand clear of the facades behind
st.layer("tram-halo")
halo([P(TA-0.07*M,d,H(3.16)) for d in (D0-0.06,E1+0.06)]+[P(TA,d,H(1.0)) for d in (D0,E1)]
     +[P(TB+0.07*M,D0-0.08,H(3.16)),P(TC,D0-0.08,H(3.48)),P(TB,D0,H(1.0))],7)
halo(fq(TA+0.42*M,TB-0.42*M,D0+0.12,3.62,3.2),5); halo(fdisc(TC,D0+0.14,3.98,0.22)+[P(TC,D0+0.14,H(3.6))],5)   # the boards and lamps on the roof
for x in (TA+0.2*M,TB-0.2*M): halo(fdisc(x,D0+0.1,3.86,0.27)+[P(x,D0+0.1,H(3.2))],5)

# the trailer, behind
running_gear(E0,E1,(E0+2.0,E0+5.2))
st.layer("trailer")
st.poly(fq(TA,TB,E0,3.0,0.9),W1,True,occ=True)
roof_end(E0-0.06)
car_side(E0,E1,(("door",0,1.0),("win",1.0,3.1),("win",3.1,5.2),("win",5.2,7.4)))
door_gate_and_step(E0,E0+1.0)
st.layer("coupling")
st.poly(sq(TC-0.1*M,D1-0.1,E0+0.1,0.9,0.7),W2,True,occ=True)

# the lyre bow on the tram's roof, pressed up against the contact wire
st.layer("collector")
WH=5.6
bd=D0+4.4; pd=D0+6.0; md=(bd+pd)/2; mh=(3.4+WH)/2
def bar(a,b,w=W2,pad=2.2):
    """A rod with a thin clear margin, so it reads against the busy facades behind."""
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L*pad,dx/L*pad
    st.occ([(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)]); st.line(*a,*b,w)
def arm(s_):
    """One side of the lyre: from its foot on the roof it swings in toward the middle and out again
    to the end of the contact strip."""
    pts=[]
    for k in range(13):
        t=k/12; x=TC+s_*M*(0.42-0.28*math.sin(math.pi*t*0.9)+0.25*t*t); dd=bd+(pd-bd)*t; h=3.35+(WH-0.12-3.35)*t
        pts.append(P(x,dd,H(h)))
    for a,b in zip(pts,pts[1:]): bar(a,b,W2,2.0)
for s_ in (-1,1): arm(s_)
bar(P(TC-0.24*M,md,H(mh)),P(TC+0.24*M,md,H(mh)),W3)                           # the cross-stay
st.poly(fq(TC-0.55*M,TC+0.55*M,bd,3.5,3.3),W2,True,occ=True)                  # the base with its insulators
for s_ in (-1,1): st.circle(*P(TC+s_*0.42*M,bd,H(3.55)),0.06*M*sc(bd),W3)
bar(P(TC-0.75*M,pd,H(WH-0.08)),P(TC+0.75*M,pd,H(WH-0.08)),W1,2.6)            # the contact strip
for s_ in (-1,1):
    a=P(TC+s_*0.75*M,pd,H(WH-0.08)); b=P(TC+s_*1.0*M,pd,H(WH-0.45)); c=P(TC+s_*0.98*M,pd,H(WH))
    st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",W2)
    st.occ([a,c,b,(b[0]-s_*3,b[1]),(a[0],a[1]+3)])

# the tram
running_gear(D0,D1,(D0+3.4,D0+6.2))
st.layer("tram")
car_side(D0,D1,(("cab",0,1.4),("door",1.4,2.5),("win",2.5,4.6),("win",4.6,6.7),("win",6.7,8.8)))
# the front: the lined red dash with the headlamp, the cream window band with three framed windows
dash=fq(TA,TB,D0,1.74,0.9); st.poly(dash,W1,True,occ=True)
dl=inset(dash,0.05,0.1); st.poly(dl,W3,True)                                 # the cream lining round the dash
c=P(TC,D0,H(1.28)); r=0.19*M*sc(D0)
lampring=fdisc(TC,D0,1.28,0.27)
red(inset(dash,0.08,0.18),holes=[lampring]+[fdisc(x,D0,1.52,0.11) for x in (TA+0.3*M,TB-0.3*M)])
st.poly(inset(dash,0.08,0.18),W4,True)
st.poly(fq(TA,TB,D0,1.88,1.74),W2,True,occ=True)
lo=roof_end(D0-0.08,0.32)
up=[P(TA,D0,H(1.88))]+lo+[P(TB,D0,H(1.88))]
st.poly(up,W1,True,occ=True)
st.line(*P(TA,D0,H(2.84)),*P(TB,D0,H(2.84)),W4)
for x0,x1 in ((TA+0.1*M,TA+0.62*M),(TA+0.72*M,TB-0.72*M),(TB-0.62*M,TB-0.1*M)):
    window_frame(fq(x0,x1,D0,2.78,1.98))
st.line(*P(TA+0.67*M,D0,H(2.8)),*P(TA+0.67*M,D0,H(1.9)),W3); st.line(*P(TB-0.67*M,D0,H(2.8)),*P(TB-0.67*M,D0,H(1.9)),W3)
for x in (TA+0.04*M,TB-0.04*M): st.line(*P(x,D0-0.02,H(2.7)),*P(x,D0-0.02,H(1.0)),W3)   # the corner grab poles
st.layer("headlamp")
st.circle(*c,r*1.35,W2); st.d.occ_circle(*st.T(*c),r*1.35*st.S)              # the headlamp: rim, lens and a glint
st.circle(*c,r,W1); st.circle(*c,r*0.6,W4)
st.curve(f"M{c[0]-r*0.55} {c[1]-r*0.1}Q{c[0]-r*0.5} {c[1]-r*0.55} {c[0]-r*0.1} {c[1]-r*0.6}",W3)
for x in (TA+0.3*M,TB-0.3*M):                                                 # the two small marker lamps on the dash
    cc=P(x,D0,H(1.52)); rr=0.075*M*sc(D0)
    st.circle(*cc,rr,W2); st.circle(*cc,rr*0.5,W4); st.d.occ_circle(*st.T(*cc),rr*st.S)
# on the roof front: the destination board, the route disc on its stalk, and the two big signal lamps
st.layer("roof-gear")
bdq=fq(TA+0.42*M,TB-0.42*M,D0+0.12,3.62,3.3); st.poly(bdq,W2,True,occ=True)
st.poly(inset(bdq,0.04,0.18),W4,True)
for x in (TA+0.6*M,TB-0.6*M): st.line(*P(x,D0+0.12,H(3.3)),*P(x,D0+0.12,H(3.2)),W3)
st.line(*P(TC,D0+0.14,H(3.62)),*P(TC,D0+0.14,H(3.76)),W3)
rd=fdisc(TC,D0+0.14,3.98,0.22); st.poly(rd,W2,True,occ=True); st.poly(fdisc(TC,D0+0.14,3.98,0.16),W4,True)
for x in (TA+0.2*M,TB-0.2*M):
    st.line(*P(x,D0+0.1,H(3.2)),*P(x,D0+0.1,H(3.6)),W2)                         # the lamp's bracket
    body=fdisc(x,D0+0.1,3.82,0.21); st.poly(body,W1,True,occ=True)
    lens=fdisc(x,D0+0.1,3.82,0.14); st.poly(lens,W3,True); red(lens)
    vz=[P(x-0.24*M,D0+0.08,H(3.86)),P(x-0.2*M,D0+0.08,H(4.08)),P(x,D0+0.08,H(4.12)),P(x+0.2*M,D0+0.08,H(4.08)),P(x+0.24*M,D0+0.08,H(3.86))]
    st.poly(vz,W2)                                                              # the visor over the lens
door_gate_and_step(D0+1.4,D0+2.5)
# the life-guard apron under the dash, curving out and down, red with a rolled edge
st.layer("apron")
a0=P(TA+0.04*M,D0,H(0.9)); a1=P(TB-0.04*M,D0,H(0.9))
b0=P(TA+0.08*M,D0-0.32,H(0.62)); b1=P(TB-0.08*M,D0-0.32,H(0.62))
c0=P(TA+0.28*M,D0-0.32,H(0.46)); c1=P(TB-0.28*M,D0-0.32,H(0.46))
ap=f"M{a0[0]} {a0[1]}L{a1[0]} {a1[1]}Q{b1[0]+2} {a1[1]} {b1[0]} {b1[1]}Q{b1[0]-2} {c1[1]} {c1[0]} {c1[1]}L{c0[0]} {c0[1]}Q{b0[0]+2} {c0[1]} {b0[0]} {b0[1]}Q{b0[0]-2} {a0[1]} {a0[0]} {a0[1]}Z"
st.curve(ap,W1); st.occ([a0,a1,b1,c1,c0,b0])
red([mix(a0,b0,0.15),mix(a1,b1,0.15),mix(b1,a1,0.15),mix(b0,a0,0.15)])
st.line(*b0,*b1,W3); st.line(*mix(b0,c0,0.45),*mix(b1,c1,0.45),W4)           # the rolled edge
shade(st,[mix(b0,c0,0.45),mix(b1,c1,0.45),c1,c0],deep=True)
st.poly(fq(TC-0.12*M,TC+0.12*M,D0-0.34,0.62,0.48),W2,True)                   # the coupler under the apron

# ===================================================================== the contact wire and the span wires
st.layer("wires")
st.line(*P(TC,-3,H(WH)),*P(TC,DE,H(WH)),W3)                                   # the contact wire, over the track to the bend
for e in (14.0,30.0):
    hL,hR=WH+1.7,WH+1.5
    a=P(XL,e,H(hL)); m=P(TC,e,H(WH+0.3)); b=P(XR,e,H(hR))
    st.line(*a,*m,W4); st.line(*m,*b,W4)
    st.line(*m,*P(TC,e,H(WH)),W3)                                            # the hanger down to the wire
    st.poly(fq(TC-0.12*M,TC+0.12*M,e,WH+0.06,WH-0.06),W3,True)                # its clamp
    for p0,p1 in ((a,m),(m,b)):                                               # strain insulators near the walls and the hanger
        for t in ((0.1,) if p0 is a else (0.9,)):
            c=mix(p0,p1,t); r=0.11*M*sc(e)
            st.circle(*c,r,W3); st.d.occ_circle(*st.T(*c),r*st.S)
    for x,hh in ((XL,hL),(XR,hR)):                                            # rosettes fixed to the walls
        c=P(x,e,H(hh)); r=0.24*M*sc(e)
        st.circle(*c,r,W2); st.circle(*c,r*0.45,W3)

save(st,"istanbul")
