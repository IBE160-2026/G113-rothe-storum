# Reference photo: File:Greenwich Village March 2025 112.jpg by Kidfly182 (CC BY 4.0), https://commons.wikimedia.org/wiki/File:Greenwich_Village_March_2025_112.jpg
# A side street in Greenwich Village: brownstone and red-brick row houses on the left with their
# stoops, iron railings and areaway fences, bracketed cornices and pedimented doorways; on the right
# the red-brick walk-up tenements of the photo, with iron fire escapes across their fronts, heavy
# pressed-metal cornices and shops at street level; a bishop's-crook street lamp carrying the corner's
# blade signs, a fire hydrant at the kerb, street trees in their pits, and a wooden water tower on the
# roof of the loft building that closes the street. The buildings follow the photo (1280 x 576); the
# view is redrawn in one-point perspective as an ink illustration after the approved recipe. The
# street-name signs are blank; people and cars are left out.
from streetlib import *
import random, math
st=Street(1280,x0=-60,x1=1340,y0=-80,top=0)
VP=(560,690); op=OnePoint(st,VP)
G=900; M=130                              # ground at the picture plane; photo px per metre at z = 1
def Z(d): return 1+d*0.12                 # depth in metres to z
def P(x,d,h): return op.P(x,Z(d),h)
def H(m): return G-m*M
def sc(d): return 1/Z(d)
XL,XR=-300,1500                           # the building lines (13.8 m apart)
KL,KR=XL+3.4*M,XR-3.4*M                   # the kerbs
CB=0.15                                   # kerb height: the road lies this much below the pavement
DE=46                                     # the cross street, with the loft building across it
def fq(x0,x1,d,m0,m1): return [P(x0,d,H(m0)),P(x1,d,H(m0)),P(x1,d,H(m1)),P(x0,d,H(m1))]   # facing us; m0 top, m1 bottom
def sq(x,d0,d1,m0,m1): return [P(x,d0,H(m0)),P(x,d1,H(m0)),P(x,d1,H(m1)),P(x,d0,H(m1))]   # in a plane along the street
def flat(x0,x1,d0,d1,m): return [P(x0,d0,H(m)),P(x1,d0,H(m)),P(x1,d1,H(m)),P(x0,d1,H(m))]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def ln(a,b,w=W4): st.line(*a,*b,w)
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
        lines.append(((a[0]+dy/L*sg*pad,a[1]-dx/L*sg*pad),(dx,dy)))
    out=[]
    for i in range(n):
        (p,r),(q,s_)=lines[i-1],lines[i]; den=r[0]*s_[1]-r[1]*s_[0]
        if abs(den)<1e-9: out.append(q); continue
        t=((q[0]-p[0])*s_[1]-(q[1]-p[1])*s_[0])/den; out.append((p[0]+r[0]*t,p[1]+r[1]*t))
    return out
def halo(pts,pad=5): st.occ(grow(hull(pts),pad))
def halo_path(pts,pad=4):
    for a,b in zip(pts,pts[1:]): halo([a,b],pad)
def bez(p0,p1,p2,p3,n=16):
    return [tuple(((1-t)**3*p0[i]+3*(1-t)**2*t*p1[i]+3*(1-t)*t*t*p2[i]+t**3*p3[i]) for i in (0,1)) for t in [k/n for k in range(n+1)]]

# ===================================================================== sky
st.back()
bird(640,170,1.5); bird(690,196,1.1)

# ===================================================================== the street: kerbs, pavement slabs, the asphalt
for x in (KL,KR):
    ln(P(x,-3,G),P(x,DE,G),W2); ln(P(x,-3,H(-CB)),P(x,DE,H(-CB)),W3)
for x0,x1 in ((XL,KL),(KR,XR)):                                              # pavement slabs
    e=-3.0
    while e<DE:
        a,b=P(x0,e,G),P(x1,e,G)
        if abs(P(x0,e+1.5,G)[1]-a[1])<5: break
        ln(a,b,W4); e+=1.5
    ln(P(x0+(x1-x0)*0.5,-3,G),P(x0+(x1-x0)*0.5,DE*0.4,G),W4) if False else None
R0=H(-CB)                                                                     # the road surface
def road(x0,x1,d0,d1): return [P(x0,d0,R0),P(x1,d0,R0),P(x1,d1,R0),P(x0,d1,R0)]
def cover(x,e,r=0.38):
    """A cast-iron manhole cover: the frame ring, the lid, and its waffle of raised bars."""
    def ring(rr): return [P(x+rr*M*math.cos(t*math.pi/16),e+rr*math.sin(t*math.pi/16),R0) for t in range(32)]
    far=e>10
    st.poly(ring(r),W4 if far else W3,True)
    if far: return
    st.poly(ring(r*0.8),W4,True)
    for k in (-0.45,0.45):                                                    # the lid's raised bars, across the street only
        h=r*0.8*math.sqrt(1-k*k); ln(P(x+k*r*0.8*M,e-h,R0),P(x+k*r*0.8*M,e+h,R0))
cover(660,6.5,0.45); cover(720,17.0,0.4)
# the painted crosswalk at the near corner: long bars along the street, and the stop line behind it
x=KL+0.4*M
while x<KR-0.8*M:
    st.poly(road(x,x+0.55*M,1.2,4.2),W3,True); x+=1.1*M
st.poly(road(KL+0.2*M,KR-0.2*M,5.0,5.35),W3,True)
# a storm drain at the right kerb and a steel utility plate in the roadway
gr=road(KR-0.75*M,KR-0.05*M,10.0,10.9); st.poly(gr,W3,True)
for k in range(1,4): ln(mix(gr[0],gr[1],k/4),mix(gr[3],gr[2],k/4),W4)
st.poly(road(KR-0.05*M,KR,10.0,10.9),W4,True)
pl=road(470,700,12.5,14.5); st.poly(pl,W3,True); ln(mix(pl[0],pl[3],0.5),mix(pl[1],pl[2],0.5))
for u in (0.08,0.92):
    for v in (0.1,0.9): st.circle(*quadpt(pl,u,v),0.03*M*sc(13),W4)
ln(P(KL+0.1*M,DE,H(-CB)),P(KR-0.1*M,DE,H(-CB)),W3)                         # the far kerb of the cross street
x=KL+0.6*M
while x<KR-0.9*M:                                                             # the crosswalk at the corner
    st.poly(flat(x,x+0.5*M,DE-3.0,DE-0.8,-CB),W3,True); x+=1.0*M

# ===================================================================== the loft building across the street, with its water tower
st.layer("tower")
def water_tower(x,d,m):
    """A wooden water tank on a steel stand on a roof: the legs with their cross-bracing, the staves
    bound by iron hoops, the conical roof with its finial, and a ladder up the side."""
    R=1.9*M
    for u in (-0.8,-0.27,0.27,0.8): ln(P(x+u*R,d,H(m)),P(x+u*R*0.95,d,H(m+2.6)),W3)
    for a,b in ((-0.8,-0.27),(-0.27,0.27),(0.27,0.8)):
        ln(P(x+a*R,d,H(m+0.2)),P(x+b*R,d,H(m+2.4)),W4); ln(P(x+b*R,d,H(m+0.2)),P(x+a*R,d,H(m+2.4)),W4)
    st.poly(fq(x-0.95*R,x+0.95*R,d,m+2.75,m+2.6),W2,True,occ=True)          # the platform beams
    tk=fq(x-R,x+R,d,m+7.4,m+2.75); st.poly(tk,W2,True,occ=True)
    for k in range(1,9): ln(mix(tk[0],tk[1],k/9),mix(tk[3],tk[2],k/9),W4)    # staves
    for v in (0.12,0.4,0.66,0.88):                                           # hoops, bowed with the round tank
        a,b=mix(tk[0],tk[3],v),mix(tk[1],tk[2],v); c=mix(a,b,0.5)
        st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]+5} {b[0]} {b[1]}",W3)
    shade(st,[mix(tk[0],tk[1],0.68),tk[1],tk[2],mix(tk[3],tk[2],0.68)])
    cone=[P(x-R*1.08,d,H(m+7.4)),P(x+R*1.08,d,H(m+7.4)),P(x,d,H(m+9.4))]
    st.poly(cone,W2,True,occ=True); shade(st,[P(x+0.1*R,d,H(m+7.4)),cone[1],cone[2]])
    ln(P(x,d,H(m+9.4)),P(x,d,H(m+9.9)),W3); st.circle(*P(x,d,H(m+10.0)),0.12*M*sc(d),W3)
    for s in (-1.12,-0.98): ln(P(x+s*R,d,H(m+2.75)),P(x+s*R,d,H(m+7.0)),W4)  # the ladder
    for k in range(9): v=m+3.0+k*0.45; ln(P(x-1.12*R,d,H(v)),P(x-0.98*R,d,H(v)),W4)
def loft(a,b,top,d=DE+12):
    st.poly(fq(a,b,d,top,0),W2,True,occ=True)
    n=max(3,int((b-a)/(2.4*M)))
    for fl in range(int((top-4.6)/3.4)):
        mb=4.6+fl*3.4+0.7
        for j in range(n):
            wx=a+(b-a)*(j+0.5)/n; ww=0.55*M
            q=fq(wx-ww,wx+ww,d,mb+2.2,mb); st.poly(q,W4,True); ln(mix(q[0],q[3],0.5),mix(q[1],q[2],0.5))
            ln(P(wx-ww*1.2,d,H(mb+2.35)),P(wx+ww*1.2,d,H(mb+2.35)),W3)
        ln(P(a,d,H(mb-0.7)),P(b,d,H(mb-0.7)),W4)
    st.poly(fq(a-0.3*M,b+0.3*M,d,top+0.8,top),W2,True,occ=True)              # cornice
    for k in range(int((b-a)/(0.9*M))): x=a+(k+0.5)*0.9*M; ln(P(x,d,H(top)),P(x,d,H(top+0.5)),W4)
    for j in range(n):
        g=fq(a+(b-a)*j/n+0.4*M,a+(b-a)*(j+1)/n-0.4*M,d,3.6,0.5); st.poly(g,W4,True); shade(st,g)
water_tower(XL+1000,DE+14,21.5)
st.layer("loft")
loft(XL+420,XL+1500,21.5)
st.layer("loft-l"); loft(XL-500,XL+420,15.5,DE+11)
st.layer("loft-r"); loft(XL+1500,XR+500,17,DE+11)

# ===================================================================== windows, doors and cornices
def win(q,ws,lintel=True,big=False):
    """A two-over-two sash window under a stone lintel, on a stone sill."""
    sash(st,q,2,3 if big else 2,0.5,side=ws,reveal=0.18,sill=True,lintel=False)
    if lintel:
        a,b,c,dd=q; h=(dd[1]-a[1])*0.1
        st.poly([mix(a,b,-0.1),mix(a,b,1.1),(mix(a,b,1.1)[0],mix(a,b,1.1)[1]-h),(mix(a,b,-0.1)[0],mix(a,b,-0.1)[1]-h)],W3,True)

def cornice(X,sd,d0,d1,top,proj=0.75,brk=1.2):
    """A bracketed cornice seen from below: the frieze, the shaded soffit, the corona, and the scrolled
    brackets standing out against the shadow."""
    CO=X+sd*proj*M
    def cp(xx,e,hh): return P(xx,e,H(top+hh))
    fr=sq(X,d0,d1,top,top-0.7); st.poly(fr,W2,True,occ=True)
    ce=[cp(X,d0,0),cp(X,d1,0),cp(CO,d1,0.35),cp(CO,d0,0.35)]
    st.poly(ce,W3,True,occ=True); shade(st,ce)
    st.poly([cp(CO,d0,0.35),cp(CO,d1,0.35),cp(CO,d1,0.85),cp(CO,d0,0.85)],W2,True,occ=True)
    ln(cp(CO,d0,0.55),cp(CO,d1,0.55))
    st.poly(fq(min(X,CO),max(X,CO),d0,top+0.85,top+0.35),W2,True,occ=True)
    n=max(2,int((d1-d0)/brk))
    for k in range(n+1):                                                      # brackets down the frieze
        e=d0+0.15+(d1-d0-0.45)*k/n
        st.poly(sq(X,e,e+0.15,top+0.0,top-0.95),W3,True,occ=True)
        st.poly([cp(X,e,0),cp(X,e+0.15,0),cp(CO-sd*12,e+0.15,0.33),cp(CO-sd*12,e,0.33)],W4,True,occ=True)
    for k in range(int((d1-d0)/0.3)):                                         # dentils under the frieze
        e=d0+0.1+k*0.3; ln(P(X,e,H(top-0.75)),P(X,e,H(top-0.6)))

# ===================================================================== the left side: brownstones and brick row houses
def stoop(X,a,b,PF,seed,steps=9):
    """A brownstone stoop from the parlour door down to the pavement, at right angles to the house:
    the stepped side wall, the risers and treads, cast-iron railings with newel posts on both sides."""
    run=2.1/steps; x0=X+0.9*M
    def xs(k): return x0+k*run*M                                             # nose of step k (0 = the landing)
    def hs(k): return PF-k*PF/steps
    st.layer(f"stoop-far-rail{seed}")
    def railing(e,w):
        top0=P(X+0.05*M,e,H(PF+0.95)); top1=P(x0,e,H(PF+0.95)); bot=P(xs(steps)-0.1*M,e,H(0.95))
        st.line(*top0,*top1,w); st.line(*top1,*P(xs(steps)-0.19*M,e,H(1.0)),w)
        for k in range(steps): ln(P(xs(k)+run*M*0.5,e,H(hs(k)-PF/steps*0.5)),P(xs(k)+run*M*0.5,e,H(hs(k)+0.95-PF/steps*0.5)))
        for xx in (X+0.3*M,X+0.6*M): ln(P(xx,e,H(PF)),P(xx,e,H(PF+0.95)))
        nx=xs(steps)-0.1*M                                                     # the newel post: a square iron post with a cap and an urn
        nw=fq(nx-0.09*M,nx+0.09*M,e,1.0,0); st.poly(nw,W2,True,occ=True)
        st.poly(fq(nx-0.13*M,nx+0.13*M,e,1.08,1.0),W2,True,occ=True)
        ur=[P(nx-0.05*M,e,H(1.08)),P(nx+0.05*M,e,H(1.08)),P(nx+0.08*M,e,H(1.2)),P(nx,e,H(1.3)),P(nx-0.08*M,e,H(1.2))]
        st.poly(ur,W3,True,occ=True)
    railing(b-0.05,W3)
    st.layer(f"stoop{seed}")
    for k in range(steps):                                                    # risers and treads
        rq=sq(xs(k+1),a,b,hs(k),hs(k+1)) if False else [P(xs(k),a,H(hs(k))),P(xs(k),b,H(hs(k))),P(xs(k),b,H(hs(k+1))),P(xs(k),a,H(hs(k+1)))]
        tq=flat(xs(k),xs(k+1),a,b,hs(k+1))
        st.poly(tq,W4,True,occ=True); st.poly(rq,W3,True,occ=True)
    lnd=flat(X,x0,a,b,PF); st.poly(lnd,W3,True,occ=True)
    pts=[P(X,a,H(PF)),P(x0,a,H(PF))]
    for k in range(steps): pts+= [P(xs(k),a,H(hs(k+1))),P(xs(k+1),a,H(hs(k+1)))]
    pts+=[P(xs(steps),a,G),P(X,a,G)]
    st.poly(pts,W2,True,occ=True)                                             # the stoop's side wall, facing us
    ln(P(X,a,H(PF-0.25)),P(x0,a,H(PF-0.25)))
    st.layer(f"stoop-rail{seed}")
    railing(a+0.05,W2)

def fence(X,a,b,xo):
    """An areaway fence: iron pickets with spear tips between a top and a bottom rail, along the
    pavement in front of the basement."""
    tq=sq(xo,a,b,1.0,0.0); st.d.occ_poly(st.Ts(tq))
    ln(tq[0],tq[1],W3); ln(mix(tq[0],tq[3],0.85),mix(tq[1],tq[2],0.85),W4)
    n=max(3,int((b-a)/0.25))
    for k in range(n+1): ln(quadpt(tq,k/n,-0.06),quadpt(tq,k/n,1),W4)
    for e in (a,b): ln(P(X,e,H(1.0)),P(xo,e,H(1.0)),W3); ln(P(X,e,H(0.0)),P(xo,e,H(0.0)),W4)

def planter(X,a,b,xo):
    """A tidy timber planter box on the pavement before the basement, with a clipped row of box shrubs."""
    fr=sq(xo,a,b,0.6,0.0); st.poly(fr,W2,True,occ=True)
    st.poly([P(X+1.9*M,a,H(0.6)),P(xo,a,H(0.6)),P(xo,a,G),P(X+1.9*M,a,G)],W2,True,occ=True)
    ln(quadpt(fr,0,0.2),quadpt(fr,1,0.2),W4); ln(quadpt(fr,0,0.85),quadpt(fr,1,0.85),W4)
    n=max(3,int((b-a)/0.45))
    pts=[P(xo-0.15*M,a+(b-a)*j/n,H(0.62)) for j in range(n+1)]
    d=f"M{fr[0][0]} {fr[0][1]}"
    for j in range(n):
        p0,p1=pts[j],pts[j+1]; mid=mix(p0,p1,0.5); r=abs(p1[0]-p0[0])+abs(p1[1]-p0[1])
        d+=f"Q{mid[0]} {mid[1]-r*0.9} {p1[0]} {p1[1]}"
    d+=f"L{fr[1][0]} {fr[1][1]}"
    st.curve(d,W3); st.d.occ_poly(st.Ts([fr[0]]+[(p[0],p[1]-6) for p in pts]+[fr[1]]))

def rowhouse(d0,d1,seed,brick=False,floors=3,front="fence"):
    """A Greenwich Village row house on the left: a raised basement, the tall parlour floor with its
    pedimented doorway at the top of the stoop, upper floors of sash windows and a bracketed cornice."""
    X=XL; ws="left"; PF=1.8; top=PF+3.6+3.2*(floors-1)
    st.layer(f"rh{seed}")
    fac=sq(X,d0,d1,top,0); st.poly(fac,W2,True,occ=True)
    if brick: bricks(st,sq(X,d0,d1,top-0.7,PF+0.2),int((top-PF)*3.5),int((d1-d0)*2.2),near=lambda u,v: 0.6 if (u<0.07 or u>0.93) else 0.0,seed=seed)
    st.poly(sq(X,d0,d1,PF+0.2,PF-0.05),W2,True)                               # water table
    for k in range(1,4): ln(P(X,d0,H(k*0.45)),P(X,d1,H(k*0.45)))               # rusticated basement
    st.line(*P(X,d0,G),*P(X,d0,H(top)),W2)
    cw=(d1-d0)/3; doorc=0
    for c in range(3):
        a=d0+cw*(c+0.27); b=d0+cw*(c+0.73)
        if c!=doorc:
            win(sq(X,a,b,PF+3.1,PF+0.5),ws,big=True)                           # parlour windows
            st.poly(sq(X,a-0.15,b+0.15,PF+3.55,PF+3.35),W2,True)               # a cornice hood on two consoles
            for e in (a-0.1,b+0.02): st.poly(sq(X,e,e+0.08,PF+3.35,PF+3.0),W4,True)
            bq=sq(X,a+0.05,b-0.05,1.45,0.45); st.poly(bq,W3,True); shade(st,bq)
        for f_ in range(floors-1):
            mb=PF+3.6+3.2*f_+0.8
            win(sq(X,a+0.05,b-0.05,mb+1.75,mb),ws)
            if not brick: st.poly(sq(X,a-0.12,b+0.12,mb+2.05,mb+1.85),W3,True)  # brownstone hood
    a=d0+cw*0.2; b=d0+cw*0.8; m=(a+b)/2                                       # the doorway
    dq=sq(X,a+0.15,b-0.15,PF+2.8,PF); st.poly(dq,W1,True)
    tr=sq(X,a+0.22,b-0.22,PF+2.7,PF+2.15); st.poly(tr,W3,True); shade(st,tr)    # transom light
    for u0,u1 in ((0.08,0.48),(0.52,0.92)):
        dl=[quadpt(dq,u0,0.3),quadpt(dq,u1,0.3),quadpt(dq,u1,0.96),quadpt(dq,u0,0.96)]; st.poly(dl,W4,True)
        st.poly([quadpt(dl,0.15,0.08),quadpt(dl,0.85,0.08),quadpt(dl,0.85,0.45),quadpt(dl,0.15,0.45)],W4,True)
    shade(st,sq(X,a+0.15,a+0.3,PF+2.8,PF),deep=True)
    for e in (a-0.05,b+0.05):                                                 # consoles and the pediment over the door
        st.poly(sq(X,e-0.12,e+0.12,PF+3.15,PF+2.55),W3,True)
    st.poly(sq(X,a-0.25,b+0.25,PF+3.35,PF+3.15),W2,True)
    st.poly([P(X,a-0.3,H(PF+3.35)),P(X,m,H(PF+3.9)),P(X,b+0.3,H(PF+3.35))],W2,True)
    st.layer(f"rh{seed}-top"); cornice(X,1,d0,d1,top)
    st.layer(f"rh{seed}-front")
    if front=="fence": fence(X,b+0.2,d1-0.1,X+2.6*M)
    elif front=="planter": planter(X,b+0.5,d1-0.5,X+2.5*M)
    stoop(X,a,b,PF,seed)

rowhouse(37.0,DE,7,brick=True)
rowhouse(30.5,37.0,6,front="planter")
rowhouse(24.0,30.5,5,brick=True,front="open")
rowhouse(17.5,24.0,4)
rowhouse(11.0,17.5,3,brick=True,front="planter")
rowhouse(4.5,11.0,2,front="open")
rowhouse(-2.0,4.5,1,brick=True)

# ===================================================================== the right side: walk-up tenements with fire escapes
def escape(X,a,b,levels,seed):
    """An iron fire escape: at each floor a balcony with a slatted floor seen from below, a railing of
    bars, and a stair down to the next balcony, the flights turning back and forth."""
    Xo=X-1.05*M
    for i,m in enumerate(levels):
        st.layer(f"fe{seed}-{i}")
        so=flat(X,Xo,a,b,m); st.poly(so,W3,True,occ=True)
        for k in range(1,5): ln(P(X-k*0.21*M,a,H(m)),P(X-k*0.21*M,b,H(m)))       # the floor slats, along the wall
        for u in (0.33,0.66): ln(P(X,a+(b-a)*u,H(m)),P(Xo,a+(b-a)*u,H(m)),W3)     # the bearers under them
        rl=sq(Xo,a,b,m+0.95,m); st.d.occ_poly(st.Ts(rl))
        ln(rl[0],rl[1],W2); ln(rl[3],rl[2],W2); ln(mix(rl[0],rl[3],0.15),mix(rl[1],rl[2],0.15))
        nb=int((b-a)/0.16)
        for k in range(nb+1): ln(quadpt(rl,k/nb,0),quadpt(rl,k/nb,1),W4 if 0<k<nb else W3)
        for e in (a,b):
            re=[P(X,e,H(m+0.95)),P(Xo,e,H(m+0.95)),P(Xo,e,H(m)),P(X,e,H(m))]
            st.d.occ_poly(st.Ts(re)); ln(re[0],re[1],W3)
            for u in (0.33,0.66): ln(mix(re[0],re[1],u),mix(re[3],re[2],u))
        for e in (a+0.2,b-0.2):                                                    # brackets bolted to the brick
            ln(P(X,e,H(m-0.8)),P(Xo+0.1*M,e,H(m)),W3)
            pl=sq(X,e-0.1,e+0.1,m-0.62,m-0.95); st.poly(pl,W3,True)
            for v in (0.3,0.7): st.circle(*quadpt(pl,0.5,v),0.025*M*sc(e),W4)
        if i==0:                                                                   # the drop ladder, held up beside the lowest balcony
            st.layer(f"fe{seed}-ladder")
            lx=Xo+0.06*M; l0,l1=b-0.75,b-0.3
            lq=sq(lx,l0,l1,m+0.95,m-1.7); st.d.occ_poly(st.Ts(lq))
            ln(lq[0],lq[3],W2); ln(lq[1],lq[2],W2)
            for k in range(1,9): ln(quadpt(lq,0,k/9),quadpt(lq,1,k/9),W3)
        if i+1<len(levels):
            st.layer(f"fe{seed}-s{i}")
            m2=levels[i+1]; up=(i%2==0)
            xs=X-0.55*M; w=0.28*M
            e0,e1=(a+0.3,b-0.6) if up else (b-0.3,a+0.6)
            def sp(x,t,dh=0): return P(x,e0+(e1-e0)*t,H(m+(m2-m)*t+dh))
            st.occ([sp(xs+w,0,-0.12),sp(xs+w,1,-0.12),sp(xs-w,1,0.95),sp(xs-w,0,0.95)])
            ln(sp(xs-w,0),sp(xs-w,1),W2); ln(sp(xs+w,0),sp(xs+w,1),W3)        # the two stringers
            ln(sp(xs-w,0,0.9),sp(xs-w,1,0.9),W3)                               # the hand rail and its posts
            for t in (0.0,0.5,1.0): ln(sp(xs-w,t),sp(xs-w,t,0.9))
            for k in range(1,11): t=k/11; ln(sp(xs-w,t),sp(xs+w,t))              # the treads

def tenement(d0,d1,seed,floors=4,escape_cols=None,awning=False,sign=None):
    """A five-storey red-brick walk-up on the right: a shop at street level under a cast-iron cornice,
    four floors of sash windows under stone lintels, brick courses toward the corners, a deep
    bracketed cornice, and an iron fire escape across the middle bays."""
    X=XR; ws="right"; GF=4.2; FL=3.1; top=GF+FL*floors
    st.layer(f"tn{seed}")
    fac=sq(X,d0,d1,top,0); st.poly(fac,W2,True,occ=True)
    bricks(st,sq(X,d0,d1,top-0.7,GF+0.4),int((top-GF)*3.2),int((d1-d0)*2.0),near=lambda u,v: 0.6 if (u<0.06 or u>0.94) else 0.0,seed=seed)
    st.poly(sq(X,d0,d1,GF+0.4,GF),W2,True)                                     # cornice over the shop
    for f_ in range(1,floors): ln(P(X,d0,H(GF+FL*f_)),P(X,d1,H(GF+FL*f_)))
    cols=4; cw=(d1-d0)/cols
    for f_ in range(floors):
        mb=GF+FL*f_+0.8
        for c in range(cols):
            a=d0+cw*(c+0.25); b=d0+cw*(c+0.75)
            win(sq(X,a,b,mb+1.75,mb),ws)
    # the shop: a fascia, two display windows, a recessed door between them
    st.poly(sq(X,d0+0.2,d1-0.2,GF-0.05,GF-0.75),W2,True)
    st.poly(sq(X,d0+0.35,d1-0.35,GF-0.18,GF-0.62),W4,True)
    m=(d0+d1)/2
    for a,b in ((d0+0.5,m-0.75),(m+0.75,d1-0.5)):
        g=sq(X,a,b,GF-0.95,0.55); st.poly(g,W3,True); ln(mix(g[0],g[3],0.24),mix(g[1],g[2],0.24),W3)
        np_=max(2,int((b-a)/0.45))
        for k in range(1,np_): ln(quadpt(g,k/np_,0),quadpt(g,k/np_,0.24))      # the transom's small panes
        ln(quadpt(g,0.5,0.24),quadpt(g,0.5,1),W3)
        shade(st,[mix(g[0],g[3],0.24),mix(g[1],g[2],0.24),quadpt(g,1,0.34),quadpt(g,0,0.34)])
        for u in (0.12,0.62): ln(quadpt(g,u,0.75),quadpt(g,u+0.1,0.55))      # glints
        rs=sq(X,a,b,0.55,0.0); st.poly(rs,W4,True)
        st.poly([quadpt(rs,0.06,0.25),quadpt(rs,0.94,0.25),quadpt(rs,0.94,0.75),quadpt(rs,0.06,0.75)],W4,True)
    dq=sq(X,m-0.6,m+0.6,GF-0.95,0); st.poly(dq,W2,True)                       # the shop door, glazed, under a transom
    st.poly([quadpt(dq,0,0.22),quadpt(dq,1,0.22),quadpt(dq,1,0.22),quadpt(dq,0,0.22)],W3)
    shade(st,[quadpt(dq,0,0),quadpt(dq,1,0),quadpt(dq,1,0.22),quadpt(dq,0,0.22)],deep=True)
    dg=[quadpt(dq,0.2,0.3),quadpt(dq,0.8,0.3),quadpt(dq,0.8,0.72),quadpt(dq,0.2,0.72)]; st.poly(dg,W3,True); shade(st,dg)
    st.poly([quadpt(dq,0.2,0.8),quadpt(dq,0.8,0.8),quadpt(dq,0.8,0.94),quadpt(dq,0.2,0.94)],W4,True)
    for e in (d0+0.2,d1-0.2,m-0.7,m+0.7): st.poly(sq(X,e-0.08,e+0.08,GF-0.75,0),W3,True)
    st.layer(f"tn{seed}-top"); cornice(X,-1,d0,d1,top,proj=0.9,brk=1.0)
    if awning:                                                                  # a canvas awning over the left window
        st.layer(f"aw{seed}")
        a,b=d0+0.4,m-0.65; Xo=X-1.4*M
        so=[P(X,a,H(GF-0.9)),P(X,b,H(GF-0.9)),P(Xo,b,H(GF-1.6)),P(Xo,a,H(GF-1.6))]
        st.poly(so,W2,True,occ=True); shade(st,so)
        vl=sq(Xo,a,b,GF-1.6,GF-1.95); st.poly(vl,W2,True,occ=True)
        nk=int((b-a)/0.45)
        for k in range(nk):
            u0=k/nk; u1=(k+1)/nk; p0=quadpt(vl,u0,1); p1=quadpt(vl,u1,1); c=mix(p0,p1,0.5)
            st.curve(f"M{p0[0]} {p0[1]}Q{c[0]} {c[1]+3} {p1[0]} {p1[1]}",W4)
        st.poly(fq(Xo,X,a,GF-0.9,GF-1.95) if False else [P(X,a,H(GF-0.9)),P(Xo,a,H(GF-1.6)),P(Xo,a,H(GF-1.95))],W2,True,occ=True)
    if sign:                                                                    # a shop sign out from the wall on an iron bracket, blank
        st.layer(f"sg{seed}-halo"); e=d0+sign
        sg=fq(X-1.15*M,X-0.3*M,e,3.7,2.95); halo(sg+[P(X,e,H(3.85)),P(X-1.2*M,e,H(3.85))],4)
        st.layer(f"sg{seed}")
        ln(P(X,e,H(3.85)),P(X-1.2*M,e,H(3.85)),W2)
        st.curve(f"M{P(X,e,H(3.35))[0]} {P(X,e,H(3.35))[1]}Q{P(X-0.1*M,e,H(3.8))[0]} {P(X-0.1*M,e,H(3.8))[1]} {P(X-0.7*M,e,H(3.85))[0]} {P(X-0.7*M,e,H(3.85))[1]}",W3)
        for u in (0.4,1.05): ln(P(X-u*M,e,H(3.85)),P(X-u*M,e,H(3.7)),W3)
        st.poly(sg,W2,True,occ=True); st.poly([quadpt(sg,0.1,0.15),quadpt(sg,0.9,0.15),quadpt(sg,0.9,0.85),quadpt(sg,0.1,0.85)],W4,True)
        shade(st,[quadpt(sg,0.6,0),sg[1],sg[2],quadpt(sg,0.6,1)])
    if escape_cols:
        c0,c1=escape_cols
        escape(X,d0+cw*(c0+0.1),d0+cw*(c1+0.9),[GF+FL*f_+0.05 for f_ in range(floors)],seed)

tenement(36.0,DE,17)
tenement(27.0,36.0,16,escape_cols=(1,2))
tenement(18.5,27.0,15,sign=0.6)
tenement(9.0,18.5,14,escape_cols=(1,2),awning=True)
tenement(-2.0,9.0,13)

# ===================================================================== street trees, the hydrant and the lamp with the blade signs
def foliage(cx,cy,rx,ry,seed,leaf=7):
    """A mass of foliage: small leafy scallops round a lumpy oval, a few leaf tufts and a 45-degree
    hatch on the shaded lower right."""
    r=random.Random(seed)
    per=math.pi*(rx+ry); n=max(10,int(per/leaf)); pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1+r.uniform(-0.08,0.08)+0.07*math.sin(3*a+seed)
        yy=ry*(0.8 if math.sin(a)>0 else 1.0); pts.append((cx+rx*k*math.cos(a), cy+yy*k*math.sin(a)))
    d=f"M{pts[0][0]} {pts[0][1]}"
    for i in range(n):
        p0=pts[i]; p1=pts[(i+1)%n]; mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2
        ox,oy=mx-cx,(my-cy)*rx/ry; L=math.hypot(ox,oy) or 1; b=leaf*r.uniform(0.45,0.7)
        d+=f"Q{mx+ox/L*b} {my+oy/L*b*ry/rx} {p1[0]} {p1[1]}"
    st.curve(d+"Z",W2); st.occ(pts)
    sh=[(cx+rx*0.9*math.cos(a),cy+ry*0.72*math.sin(a)) for a in [math.radians(t) for t in range(-35,150,10)]]
    shade(st,[(cx-rx*0.15,cy-ry*0.05)]+sh)
    for _ in range(max(2,int(rx*ry/700))):
        a=r.uniform(math.pi*0.95,math.pi*1.6); t=r.uniform(0.3,0.7)
        x,y=cx+rx*t*math.cos(a),cy+ry*t*math.sin(a); u=leaf*0.6
        st.curve(f"M{x-u} {y}Q{x-u*0.5} {y-u*0.8} {x} {y}Q{x+u*0.5} {y-u*0.8} {x+u} {y}",W4)
def tree(x,d,seed):
    st.layer(f"tree-halo{seed}"); halo(fq(x-0.65*M,x+0.65*M,d-0.6,0.5,0),3); halo([P(x-0.13*M,d,G),P(x+0.13*M,d,G),P(x+0.09*M,d,H(3.6)),P(x-0.09*M,d,H(3.6))],3)
    st.layer(f"tree{seed}")
    k=M*sc(d)
    pit=flat(x-0.6*M,x+0.6*M,d-0.6,d+0.6,0); st.poly(pit,W3,True)            # the tree pit with its low guard
    gd=fq(x-0.6*M,x+0.6*M,d-0.6,0.45,0); st.poly(gd,W3,True,occ=True)
    for u in (0.25,0.5,0.75): ln(mix(gd[0],gd[1],u),mix(gd[3],gd[2],u))
    tr=[P(x-0.13*M,d,G),P(x+0.13*M,d,G),P(x+0.09*M,d,H(3.6)),P(x-0.09*M,d,H(3.6))]
    st.poly(tr,W2,True,occ=True); shade(st,[mix(tr[0],tr[1],0.55),tr[1],tr[2],mix(tr[3],tr[2],0.55)])
    for dx,dh in ((-0.8,4.8),(0.0,5.2),(0.8,4.7)):
        b0=P(x,d,H(3.3)); b1=P(x+dx*M,d,H(dh)); m_=P(x+dx*0.3*M,d,H(dh-0.8))
        st.curve(f"M{b0[0]} {b0[1]}Q{m_[0]} {m_[1]} {b1[0]} {b1[1]}",W3)
    for j,(dx,dh,rx,ry) in enumerate(((0.0,5.9,2.3,1.7),)):
        st.layer(f"crown{seed}-{j}")
        c=P(x+dx*M,d,H(dh)); foliage(c[0],c[1],rx*k,ry*k,seed*7+j,leaf=max(3.5,7*sc(d)*1.6))
tree(KL-0.6*M,20.5,1)

st.layer("hydrant-halo"); halo(fq(KR+0.45*M-0.28*M,KR+0.45*M+0.28*M,6.5,0.88,0),4)
st.layer("hydrant")
def hydrant(x,d):
    """A New York fire hydrant: the flanged foot, the barrel, the two side nozzles with their caps,
    the bonnet and the operating nut."""
    k=M*sc(d)
    st.poly(fq(x-0.2*M,x+0.2*M,d,0.1,0),W2,True,occ=True)
    br=fq(x-0.14*M,x+0.14*M,d,0.62,0.1); st.poly(br,W2,True,occ=True)
    shade(st,[mix(br[0],br[1],0.6),br[1],br[2],mix(br[3],br[2],0.6)])
    st.poly(fq(x-0.18*M,x+0.18*M,d,0.68,0.62),W2,True,occ=True)
    for s in (-1,1):
        nz=fq(min(x+s*0.14*M,x+s*0.27*M),max(x+s*0.14*M,x+s*0.27*M),d,0.5,0.36); st.poly(nz,W2,True,occ=True)
    c=P(x,d,H(0.68)); r=0.15*k
    st.curve(f"M{c[0]-r} {c[1]}Q{c[0]-r} {c[1]-r*1.1} {c[0]} {c[1]-r*1.1}Q{c[0]+r} {c[1]-r*1.1} {c[0]+r} {c[1]}Z",W2)
    st.d.occ_poly(st.Ts([(c[0]-r,c[1]),(c[0],c[1]-r*1.1),(c[0]+r,c[1])]))
    st.poly(fq(x-0.04*M,x+0.04*M,d,0.86,0.78),W3,True,occ=True)
hydrant(KR+0.45*M,6.5)

def lamp_halo(x,d):
    """The clean margin round the lamp post, its crook, the lantern and the signs."""
    st.layer("lamp-halo")
    halo([P(x-0.2*M,d,G),P(x+0.2*M,d,G),P(x+0.17*M,d,H(1.1)),P(x-0.17*M,d,H(1.1))],4)
    halo_path([P(x,d,H(1.0)),P(x,d,H(4.6))],4)
    halo_path(bez(P(x,d,H(4.6)),P(x,d,H(5.3)),P(x-0.4*M,d,H(5.6)),P(x-0.9*M,d,H(5.4)))+[P(x-1.05*M,d,H(5.0))],4)
    lx=x-1.05*M
    halo(fq(lx-0.2*M,lx+0.2*M,d,5.0,4.3),4)
    halo(fq(x-1.1*M,x+0.15*M,d,3.4,3.15)+sq(x,d-0.5,d+0.6,3.75,3.5),4)
    halo(fq(x-0.45*M,x+0.08*M,d,2.75,2.5),4)
lamp_halo(KR+0.55*M,3.2)
st.layer("lamp")
def lamp(x,d):
    """A bishop's-crook lamp post: the fluted base, the tapering post, the crook curling out over the
    street with the lantern hanging from it, and the two blank blade signs crossed on the post."""
    k=M*sc(d)
    st.poly([P(x-0.2*M,d,G),P(x+0.2*M,d,G),P(x+0.14*M,d,H(1.0)),P(x-0.14*M,d,H(1.0))],W2,True,occ=True)
    for u in (0.33,0.66): ln(mix(P(x-0.2*M,d,G),P(x+0.2*M,d,G),u),mix(P(x-0.14*M,d,H(1.0)),P(x+0.14*M,d,H(1.0)),u))
    st.poly(fq(x-0.17*M,x+0.17*M,d,1.1,1.0),W3,True,occ=True)
    st.poly([P(x-0.06*M,d,H(1.1)),P(x+0.06*M,d,H(1.1)),P(x+0.045*M,d,H(4.6)),P(x-0.045*M,d,H(4.6))],W1,True,occ=True)
    a=P(x,d,H(4.6)); b=P(x-0.15*M,d,H(5.5)); c=P(x-0.9*M,d,H(5.4)); e=P(x-1.05*M,d,H(5.0))
    st.curve(f"M{a[0]} {a[1]}C{P(x,d,H(5.3))[0]} {P(x,d,H(5.3))[1]} {P(x-0.4*M,d,H(5.6))[0]} {P(x-0.4*M,d,H(5.6))[1]} {c[0]} {c[1]}Q{e[0]} {P(x-1.05*M,d,H(5.4))[1]} {e[0]} {e[1]}",W1)
    st.curve(f"M{P(x,d,H(4.2))[0]} {P(x,d,H(4.2))[1]}Q{P(x-0.1*M,d,H(4.9))[0]} {P(x-0.1*M,d,H(4.9))[1]} {P(x-0.55*M,d,H(5.3))[0]} {P(x-0.55*M,d,H(5.3))[1]}",W4)
    lx=x-1.05*M
    st.poly(fq(lx-0.16*M,lx+0.16*M,d,5.0,4.92),W3,True,occ=True)
    lt=[P(lx-0.2*M,d,H(4.92)),P(lx+0.2*M,d,H(4.92)),P(lx+0.12*M,d,H(4.4)),P(lx-0.12*M,d,H(4.4))]
    st.poly(lt,W2,True,occ=True); ln(mix(lt[0],lt[1],0.5),mix(lt[3],lt[2],0.5))
    shade(st,[mix(lt[0],lt[1],0.55),lt[1],lt[2],mix(lt[3],lt[2],0.55)])
    st.poly(fq(lx-0.06*M,lx+0.06*M,d,4.4,4.3),W3,True,occ=True)
    # the blade signs on top of a short collar at 3.3 m, one across the street and one along it
    st.poly(fq(x-0.08*M,x+0.08*M,d,3.45,3.05),W3,True,occ=True)
    bl=fq(x-1.1*M,x+0.15*M,d,3.4,3.15); st.poly(bl,W2,True,occ=True)
    st.poly([quadpt(bl,0.04,0.2),quadpt(bl,0.96,0.2),quadpt(bl,0.96,0.8),quadpt(bl,0.04,0.8)],W4,True)
    b2=sq(x,d-0.5,d+0.6,3.75,3.5); st.poly(b2,W2,True,occ=True)
    st.poly([quadpt(b2,0.06,0.2),quadpt(b2,0.94,0.2),quadpt(b2,0.94,0.8),quadpt(b2,0.06,0.8)],W4,True)
    st.line(*P(x,d,H(3.5)),*P(x,d,H(3.4)),W3)
    ow=fq(x-0.45*M,x+0.08*M,d,2.75,2.5); st.poly(ow,W2,True,occ=True)           # a one-way sign: only its arrow
    a0=quadpt(ow,0.15,0.5); a1=quadpt(ow,0.75,0.5); ln(a0,a1,W3)
    st.poly([quadpt(ow,0.62,0.22),quadpt(ow,0.86,0.5),quadpt(ow,0.62,0.78)],W3,True)
lamp(KR+0.55*M,3.2)

save(st,"new-york")
