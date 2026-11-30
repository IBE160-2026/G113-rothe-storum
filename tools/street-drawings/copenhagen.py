# Reference photo: File:Amagertorv (37848125536).jpg by Jorge Láscar from Melbourne, Australia (CC BY 2.0), https://commons.wikimedia.org/wiki/File:Amagertorv_(37848125536).jpg
# Detail photo for the café ground floor: File:20190520 Cafe Norden Kopenhamn 0009 (47933993316).jpg by Johan Wessman / News Oresund (CC BY 2.0), https://commons.wikimedia.org/wiki/File:20190520_Cafe_Norden_Kopenhamn_0009_(47933993316).jpg
# Amagertorv on Strøget, looking along the street past the Stork Fountain: the round basin on its two
# steps with water spouting from the plinth and falling from the cup, the column with relief panels,
# two storks taking flight from the capital (long necks and beaks, legs trailing, wings raised in
# a V with fingered black primaries) under the bronze dish with its bulrushes; Café Norden's
# white corner house on the left with granite piers, blank sign bands, awnings, globe
# lamps on scrolled brackets and iron railings at the first-floor windows; the brick Renaissance house
# with its copper roof, round-roofed dormers and the scrolled, stepped wall gable with obelisks; the
# yellow house with a tiled roof, gabled dormers and a firewall; the houses down Strøget with tiled
# and copper roofs, dormers and chimneys; a copper spire beyond; the patterned granite paving; city
# bikes parked end to end along Café Norden and under the far arcades, and a Christiania cargo bike
# with its lowercase wordmark (single-stroke letters) on the box. Redrawn from scratch on
# 2026-11-30 in one-point perspective (depth in metres) as an ink illustration after the approved
# recipe, after the photos above; people and shop names are left out, and the only lettering is the
# cargo bike's wordmark.
from streetlib import *
import random, math
st=Street(1280,x0=-60,x1=1340,y0=-80,top=0)
VP=(520,692); op=OnePoint(st,VP)
G=900; M=130                              # ground at the picture plane; photo px per metre at z = 1
EYE=(G-VP[1])/M                           # 1.6 m
def Z(d): return 1+d*0.1                  # depth in metres to z
def P(x,d,h): return op.P(x,Z(d),h)
def H(m): return G-m*M
def sc(d): return 1/Z(d)
def fq(x0,x1,d,m0,m1): return [P(x0,d,H(m0)),P(x1,d,H(m0)),P(x1,d,H(m1)),P(x0,d,H(m1))]   # facing us; m0 top, m1 bottom
def sq(x,d0,d1,m0,m1): return [P(x,d0,H(m0)),P(x,d1,H(m0)),P(x,d1,H(m1)),P(x,d0,H(m1))]   # in a plane along the street
def ln(a,b,w=W4): st.line(*a,*b,w)
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def smooth(pts,closed=False):
    """A smooth path through a point list (quadratic pieces between the midpoints)."""
    if closed:
        n=len(pts); m=[mix(pts[i],pts[(i+1)%n],0.5) for i in range(n)]
        d=f"M{m[-1][0]} {m[-1][1]}"
        for i in range(n): d+=f"Q{pts[i][0]} {pts[i][1]} {m[i][0]} {m[i][1]}"
        return d+"Z"
    if len(pts)==2: return f"M{pts[0][0]} {pts[0][1]}L{pts[1][0]} {pts[1][1]}"
    d=f"M{pts[0][0]} {pts[0][1]}"
    for i in range(1,len(pts)-1):
        mm=mix(pts[i],pts[i+1],0.5) if i<len(pts)-2 else pts[i+1]
        d+=f"Q{pts[i][0]} {pts[i][1]} {mm[0]} {mm[1]}"
    return d
def hull(pts):
    p=sorted(set((round(a,2),round(b,2)) for a,b in pts))
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for q in p:
        while len(lo)>=2 and cr(lo[-2],lo[-1],q)<=0: lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(up)>=2 and cr(up[-2],up[-1],q)<=0: up.pop()
        up.append(q)
    return lo[:-1]+up[:-1]

def lpath(d,S):
    """Map a path written in local coordinates through S(a, b); returns the path and its points."""
    import re
    out=[]; pts=[]; nums=[]
    for t in re.findall(r"[MLQCZ]|-?\d+(?:\.\d+)?", d):
        if t.isalpha(): out.append(t)
        else:
            nums.append(float(t))
            if len(nums)==2:
                p=S(*nums); pts.append(p); out.append(("" if out[-1].isalpha() else " ")+f"{p[0]:.1f} {p[1]:.1f}"); nums=[]
    return "".join(out),pts

XL=-200                                   # the left building line (the Café Norden side)
XS=1100                                   # Strøget's right building line, beyond the square
DE=20                                     # the far side of the square
XE=3600
CX=1400                                   # the Christiania bike's rear hub plane
FE=62                                     # where Strøget bends out of sight

# ===================================================================== sky
st.back()
bird(600,30,1.5); bird(640,58,1.1); bird(1150,-30,1.2)

# ===================================================================== the paving of Amagertorv
def pave():
    A,B=2.2,1.5                                     # a diamond's width across and depth along, in metres
    u0,u1=(XL-520)/M,(XE-520)/M; v0,v1=-3.0,14.0
    def g(u,v): return P(520+u*M,v,G)
    def cell(i,j): return [(A*(i+j)/2,B*(i-j)/2),(A*(i+1+j)/2,B*(i+1-j)/2),(A*(i+1+j+1)/2,B*(i+1-j-1)/2),(A*(i+j+1)/2,B*(i-j-1)/2)]
    ins=lambda u,v: u0<=u<=u1 and v0<=v<=v1
    for i in range(-60,60):
        for j in range(-60,60):
            c=cell(i,j)
            if not all(ins(u,v) for u,v in c): continue
            pts=[g(u,v) for u,v in c]
            st.poly(pts,W4,True)
            k=i-j; col=(i+j-(k%2))//2
            if (col+abs((k%6)-3))%3==0 and c[0][1]<11:                          # dark granite in zigzag bands
                shade(st,[mix(p,mix(pts[0],pts[2],0.5),0.1) for p in pts],deep=(c[0][1]<4))
    d=v1; step=1.2                                  # beyond the pattern: plain courses, thinning out
    while d<FE:
        ln(P(XL-600,d,G),P(XE,d,G)); d+=step; step*=1.15
pave()

# ===================================================================== roofs and their parts
def courses(x0,x1,d,m0,m1,step,holes,w=W4,within=None):
    """Horizontal courses (brick or stone joints) across a facade facing us, broken round the holes
    (and kept inside the outline 'within', when given)."""
    inH=[inside(st.Ts(h)) for h in holes]; m=m0
    inW=inside(st.Ts(within)) if within else (lambda x,y: True)
    while m<m1:
        a,b=st.T(*P(x0,d,H(m))),st.T(*P(x1,d,H(m))); xs=[a[0]+(b[0]-a[0])*k/140 for k in range(141)]
        seg=[]
        for x in xs:
            if inW(x,a[1]) and not any(f_(x,a[1]) for f_ in inH): seg.append(x)
            else:
                if len(seg)>1: st.d.line(seg[0],a[1],seg[-1],a[1],w)
                seg=[]
        if len(seg)>1: st.d.line(seg[0],a[1],seg[-1],a[1],w)
        m+=step

def chimney_f(x0,x1,d,m0,m1,pots=2,dd=0.5):
    """A chimney stack facing us at depth d, from m0 (where the roof hides its foot) up to m1: the
    side face toward the vanishing point, brick courses, the oversailing cap and clay pots."""
    left=P(x1,d,G)[0]<VP[0]
    sd=sq(x1 if left else x0,d,d+dd,m1,m0)
    st.poly(sd,W3,True,occ=True)
    if not left: shade(st,sd)
    fr=fq(x0,x1,d,m1,m0); st.poly(fr,W2,True,occ=True)
    if left: shade(st,fr)
    k=m0
    while k<m1-0.35: k+=0.3; ln(P(x0,d,H(k)),P(x1,d,H(k)))
    cap=fq(x0-0.08*M,x1+0.08*M,d,m1+0.18,m1); st.poly(cap,W3,True,occ=True)
    for j in range(pots):
        px=x0+(x1-x0)*(j+0.5)/pots; r=0.1*M
        pot=[P(px-r,d,H(m1+0.18)),P(px+r,d,H(m1+0.18)),P(px+r*0.75,d,H(m1+0.55)),P(px-r*0.75,d,H(m1+0.55))]
        st.poly(pot,W3,True,occ=True); ln(P(px-r*0.9,d,H(m1+0.48)),P(px+r*0.9,d,H(m1+0.48)))

def front_roof(x0,x1,d,e,run,rise,kind="tile"):
    """A roof whose eaves run along a facade facing us at depth d, height e: the slope rises 'rise'
    metres over 'run' metres back to the ridge. Copper gets standing seams, tile gets courses."""
    a=P(x0,d,H(e)); b=P(x1,d,H(e)); c=P(x1,d+run,H(e+rise)); dd_=P(x0,d+run,H(e+rise))
    st.poly([a,b,c,dd_],W2,True,occ=True)
    if kind=="copper":
        n=int((x1-x0)/(0.5*M))
        for k in range(1,n): u=k/n; ln(mix(a,b,u),mix(dd_,c,u))
        for v in (0.36,0.7): ln(mix(a,dd_,v),mix(b,c,v))
    else:
        n=int(rise/0.34)
        for k in range(1,n):
            v=k/n; ln(mix(a,dd_,v),mix(b,c,v))
            m=int((x1-x0)/(0.8*M))
            for j in range(m):                                            # tile joints, staggered
                u=(j+0.5*(k%2)+0.25)/m
                if u>=1: continue
                p=mix(mix(a,b,u),mix(dd_,c,u),v); q=mix(mix(a,b,u),mix(dd_,c,u),v-1/n)
                ln(mix(p,q,0.15),mix(p,q,0.85))
    st.poly([dd_,c,P(x1,d+run,H(e+rise+0.18)),P(x0,d+run,H(e+rise+0.18))],W3,True,occ=True)   # ridge
    return lambda dz: e+rise*(dz-d)/run

def dormer_f(xc,w,d,e,run,rise,hgt=1.3,style="gable",off=0.7):
    """A dormer on a roof facing us: its front with the window stands on the slope; the cheek facing
    the vanishing point runs back into the roof, and its own small roof runs back to the main slope."""
    df=d+off; hb=e+rise*off/run; ht=hb+hgt
    x0,x1=xc-w/2*M,xc+w/2*M
    def back(h): return d+(h-e)*run/rise
    vx = x0 if P(xc,df,G)[0]>VP[0] else x1
    ch=[P(vx,df,H(ht)),P(vx,back(ht),H(ht)),P(vx,df,H(hb))]
    st.poly(ch,W3,True,occ=True); shade(st,ch)
    if style=="gable":
        ap=ht+w*0.5
        st.poly([P(xc,df,H(ap)),P(xc,back(ap),H(ap)),P(vx,back(ht),H(ht)),P(vx+(-0.1*M if vx==x0 else 0.1*M),df,H(ht))],W3,True,occ=True)
        ln(P(xc,df,H(ap)),P(xc,back(ap),H(ap)),W3)
    else:
        ap=ht+w*0.22
        st.poly([P(xc,df,H(ap)),P(xc,back(ap),H(ap)),P(vx,back(ht),H(ht)),P(vx,df,H(ht))],W3,True,occ=True)
    fr=fq(x0,x1,df,ht,hb); st.poly(fr,W2,True,occ=True)
    sash(st,[quadpt(fr,0.17,0.14),quadpt(fr,0.83,0.14),quadpt(fr,0.83,0.96),quadpt(fr,0.17,0.96)],2,2,0.0,side="left",reveal=0.16,sill=False,lintel=False)
    if style=="gable":
        tri=[P(x0-0.1*M,df,H(ht)),P(xc,df,H(ap)),P(x1+0.1*M,df,H(ht))]
        st.poly(tri,W2,True,occ=True)
        st.poly([P(x0+0.12*M,df,H(ht+0.08)),P(xc,df,H(ap-0.16)),P(x1-0.12*M,df,H(ht+0.08))],W4,True)
    else:
        pts=[P(x0-0.08*M+(x1-x0+0.16*M)*k/12,df,H(ht+(ap-ht)*math.sin(math.pi*k/12))) for k in range(13)]
        st.curve(smooth(pts),W2); st.d.occ_poly(st.Ts(pts))
        st.poly(fq(x0-0.08*M,x1+0.08*M,df,ht+0.06,ht-0.04),W3,True)

# ===================================================================== a copper spire over the roofs, beyond the square
st.layer("spire")
SX,SD=-480,72
def spq(a,b,m0,m1): return fq(SX+a*M,SX+b*M,SD,m0,m1)
tw=spq(-2.2,2.2,30,10); st.poly(tw,W3,True,occ=True)                             # the tower's top stage
shade(st,[mix(tw[0],tw[1],0.7),tw[1],tw[2],mix(tw[3],tw[2],0.7)])
st.circle(*P(SX,SD,H(27.2)),1.0*M*sc(SD),W4)                                     # the clock
for a in (-1.5,0.7): st.poly(spq(a,a+0.8,25,22.5),W4,True)                      # belfry openings
st.poly(spq(-2.5,2.5,30.6,30),W3,True,occ=True)
prof=((0,1.0),(0.22,1.1),(0.45,0.88),(0.65,0.48),(0.82,0.26),(1.0,0.24))         # a bulbous copper helmet
hL=[P(SX-2.3*w*M,SD,H(30.6+5.4*t)) for t,w in prof]; hR=[P(SX+2.3*w*M,SD,H(30.6+5.4*t)) for t,w in prof]
st.curve(smooth(hL),W3); st.curve(smooth(hR),W3); ln(hL[-1],hR[-1],W3)
st.occ(hL+hR[::-1]); shade(st,[P(SX+0.4*M,SD,H(30.6))]+hR+[P(SX+0.4*M,SD,H(36))])
st.poly(spq(-0.6,0.6,38.2,36.0),W3,True,occ=True)                              # the lantern
ln(P(SX,SD,H(36.0)),P(SX,SD,H(38.2)))
sp=[P(SX-0.75*M,SD,H(38.2)),P(SX+0.75*M,SD,H(38.2)),P(SX,SD,H(47))]
st.poly(sp,W3,True,occ=True); shade(st,[P(SX,SD,H(38.2)),sp[1],sp[2]])
st.line(*P(SX,SD,H(47)),*P(SX,SD,H(49.5)),W4); st.circle(*P(SX,SD,H(47.7)),0.35*M*sc(SD),W4)

# ===================================================================== the far end of Strøget
st.layer("far")
for k,(a,b,t,kind) in enumerate(((XL-300,260,15,"cornice"),(260,760,13.5,"gable"),(760,XS+400,16,"cornice"))):
    st.poly(fq(a,b,FE,t,0),W3,True,occ=True)
    if kind=="gable": st.poly([P(a,FE,H(t)),P((a+b)/2,FE,H(t+3.2)),P(b,FE,H(t))],W3,True,occ=True)
    else:
        st.poly([P(a-10,FE,H(t)),P(b+10,FE,H(t)),P(b-60,FE,H(t+2.4)),P(a+60,FE,H(t+2.4))],W3,True,occ=True)
    n=max(2,int((b-a)/(1.8*M)))
    for fl in range(int((t-4)/3.1)):
        for j in range(n):
            wx=a+(b-a)*(j+0.5)/n; st.poly(fq(wx-0.35*M,wx+0.35*M,FE,4+fl*3.1+2.2,4+fl*3.1+0.6),W4,True)
    st.poly(fq(a+40,b-40,FE,3.2,0.4),W4,True)
# ===================================================================== the houses along Strøget, far to near
def side_roof(X,sd,d0,d1,e,run,rise,kind="tile",dormers=(),chim=()):
    """A roof rising away from the street over a facade in wall plane X (sd = +1 on the left side,
    -1 on the right): tile courses or copper seams, the ridge, dormers standing on the slope with
    their cheeks and little roofs, and chimneys on the ridge."""
    Xr=X-sd*run*M
    def rh(x): return e+rise*abs(x-X)/(run*M)                                 # roof height at plane x
    for zc in chim:
        chimney_f(min(Xr,Xr+sd*0.7*M),max(Xr,Xr+sd*0.7*M),zc,e+rise-0.5,e+rise+1.3,pots=2,dd=0.6)
    if chim: st.layer(f"roof{X}-{d0}")                                       # the roof hides the stack's foot
    rf=[P(X,d0,H(e)),P(X,d1,H(e)),P(Xr,d1,H(e+rise)),P(Xr,d0,H(e+rise))]
    st.poly(rf,W2,True,occ=True)
    if kind=="copper":
        n=int((d1-d0)/(0.5 if d0<25 else 1.6))
        for k in range(1,n): ln(mix(rf[0],rf[1],k/n),mix(rf[3],rf[2],k/n))
    else:
        n=int(rise/(0.4 if d0<25 else 0.9))
        for k in range(1,n): ln(mix(rf[0],rf[3],k/n),mix(rf[1],rf[2],k/n))
    st.poly([rf[3],rf[2],P(Xr,d1,H(e+rise+0.15)),P(Xr,d0,H(e+rise+0.15))],W3,True,occ=True)
    for zd,w in dormers:                                                       # dormers, far to near
        DX=X-sd*0.38*run*M; hb=rh(DX); ht=hb+1.25; ap=ht+0.55
        a,b=zd-w/2,zd+w/2
        bx=X-sd*(ht-e)/rise*run*M; bx2=X-sd*(ap-e)/rise*run*M                 # where the cheek and the ridge meet the roof
        st.poly([P(DX,a,H(ht)),P(bx,a,H(ht)),P(DX,a,H(hb))],W3,True,occ=True)       # the near cheek
        if zd<25: shade(st,[P(DX,a,H(ht)),P(bx,a,H(ht)),P(DX,a,H(hb))])
        st.poly([P(DX,a-0.1,H(ht)),P(DX,zd,H(ap)),P(bx2,zd,H(ap)),P(bx,a-0.1,H(ht))],W3,True,occ=True)   # its roof's near slope
        fr=sq(DX,a,b,ht,hb); st.poly(fr,W2,True,occ=True)
        sash(st,[quadpt(fr,0.18,0.14),quadpt(fr,0.82,0.14),quadpt(fr,0.82,0.95),quadpt(fr,0.18,0.95)],2,2,0,side="left" if sd>0 else "right",sill=False,lintel=False)
        st.poly([P(DX,a-0.1,H(ht)),P(DX,zd,H(ap)),P(DX,b+0.1,H(ht))],W2,True,occ=True)

def strøg_house(X,sd,d0,d1,floors,seed,roof="tile",gf=4.0,fl=3.0):
    """A town house along Strøget: shop floor, sash windows that simplify as they recede, a cornice,
    and its roof with dormers and a chimney on the near houses."""
    ws="left" if sd>0 else "right"
    top=gf+fl*floors+0.5
    st.layer(f"s{seed}-roof")
    nd=max(1,int((d1-d0)/3.0))
    dorm=[] if (sd<0 or d0>=25) else [(d0+(d1-d0)*(k+0.5)/nd,0.9) for k in range(nd)][::-1]
    side_roof(X,sd,d0,d1,top+0.3,2.6,3.4 if roof!="mansard" else 4.2,"copper" if roof=="copper" else "tile",dorm,chim=(d1-1.0,) if sd>0 else ())
    st.layer(f"s{seed}")
    fac=sq(X,d0,d1,top+0.3,0); st.poly(fac,W2 if d0<30 else W3,True,occ=True)
    st.poly(sq(X,d0,d1,top+0.3,top),W3,True)
    st.poly(sq(X,d0,d1,gf,gf-0.3),W3,True)
    n=max(2,int((d1-d0)/1.7))
    for f_ in range(floors):
        mb=gf+f_*fl+0.7
        for j in range(n):
            a=d0+(d1-d0)*(j+0.25)/n; b=d0+(d1-d0)*(j+0.72)/n
            q=sq(X,a,b,mb+1.75,mb)
            wpx=abs(q[1][0]-q[0][0])
            if wpx<11: st.poly(q,W4,True)
            elif wpx<26:
                st.poly(q,W4,True); ln(mix(q[0],q[3],0.32),mix(q[1],q[2],0.32))
                st.poly(sq(X,a-0.1,b+0.1,mb,mb-0.12),W4,True)
            else: sash(st,q,2,3,0.3,side=ws,reveal=0.18,lintel=False)
    for j in range(max(1,n//2)):                                               # the shop floor
        a=d0+(d1-d0)*(j+0.15)/max(1,n//2); b=d0+(d1-d0)*(j+0.85)/max(1,n//2)
        g=sq(X,a,b,gf-0.6,0.5); st.poly(g,W3 if d0<30 else W4,True)
        if d0<30: shade(st,g)
    st.poly(sq(X,d0+0.2,d1-0.2,gf-0.15,gf-0.5),W4,True)

for args in ((XL,1,48,FE,4,41,"tile"),(XL,1,38,48,4,42,"copper"),(XL,1,28,38,3,43,"tile"),(XL,1,20,28,4,44,"copper"),(XL,1,13.5,20,4,45,"mansard")):
    strøg_house(*args)
for args in ((XS,-1,50,FE,3,51,"tile"),(XS,-1,40,50,3,52,"tile"),(XS,-1,29,40,3,53,"copper")):
    strøg_house(*args)

# ===================================================================== the yellow house on the far side of the square
YA,YB=2300,3700; YE=13.6
def yx(m): return YA+m*M
st.layer("yellow-chim")
chimney_f(yx(1.2),yx(2.0),DE+4.0,16.6,19.0,pots=2)
st.layer("yellow-roof")
front_roof(YA,YB,DE,YE,4.2,4.8,"tile")
st.layer("yellow-dorm")
for xm in (1.3,3.6,5.9): dormer_f(yx(xm),1.15,DE,YE,4.2,4.8,1.35,"gable")
st.layer("yellow")
fac=fq(YA,YB,DE,YE,0); st.poly(fac,W2,True,occ=True)
st.poly(fq(YA-0.1*M,YB,DE,YE+0.35,YE),W2,True,occ=True)                       # eaves cornice
st.poly(fq(YA,YB,DE,YE,YE-0.3),W3,True)
for k in range(28): x=YA+0.15*M+k*0.32*M; st.poly(fq(x,x+0.14*M,DE,YE-0.32,YE-0.46),W4,True)   # dentils
st.poly(fq(YA,YB,DE,4.4,4.1),W3,True)                                          # string course over the shop
for fl in range(3):
    mb=4.4+fl*3.1+0.75
    for xm in (1.3,3.6,5.9):
        q=fq(yx(xm-0.55),yx(xm+0.55),DE,mb+1.9,mb)
        sash(st,q,2,3,0.3,side="left",reveal=0.18)
        if fl==0: st.poly([P(yx(xm-0.75),DE,H(mb+2.05)),P(yx(xm),DE,H(mb+2.55)),P(yx(xm+0.75),DE,H(mb+2.05))],W3,True)
for xm,kind in ((1.3,"door"),(3.6,"win"),(5.9,"win")):                           # the shop floor
    if kind=="door":
        dq=fq(yx(xm-0.7),yx(xm+0.7),DE,3.3,0); st.poly(dq,W2,True)
        st.poly(fq(yx(xm-0.6),yx(xm+0.6),DE,3.2,2.5),W3,True); shade(st,fq(yx(xm-0.6),yx(xm+0.6),DE,2.4,0),deep=True)
    else:
        g=fq(yx(xm-0.95),yx(xm+0.95),DE,3.4,0.55); st.poly(g,W2,True)
        st.line(*mix(g[0],g[3],0.25),*mix(g[1],g[2],0.25),W4); ln(quadpt(g,0.5,0.25),quadpt(g,0.5,1))
        shade(st,[g[0],g[1],mix(g[1],g[2],0.25),mix(g[0],g[3],0.25)])
        st.poly(fq(yx(xm-0.95),yx(xm+0.95),DE,0.55,0),W4,True)
st.poly(fq(yx(0.2),yx(6.8),DE,4.0,3.55),W3,True)                              # blank sign band
fw=[P(YA,DE,G),P(YA,DE,H(YE+0.35)),P(YA,DE+4.2,H(YE+5.0)),P(YA,DE+8.4,H(YE+0.35)),P(YA,DE+8.4,G)]   # its brick firewall, above the red roof
st.poly(fw,W2,True,occ=True)
h=11.6
while h<YE+4.7:                                                                 # its brick courses
    t=max(0,(h-(YE+0.35))/4.65); dl,dr=DE+0.05+4.2*t,DE+8.35-4.2*t
    if dr-dl>0.3: ln(P(YA,dl,H(h)),P(YA,dr,H(h)))
    h+=0.3
st.poly([P(YA,DE,H(YE+0.35)),P(YA,DE+4.2,H(YE+5.0)),P(YA,DE+4.2,H(YE+5.22)),P(YA,DE-0.1,H(YE+0.55))],W3,True,occ=True)   # coping

# ===================================================================== the red Renaissance house with its copper roof
RA,RB=XS,2300; RE=11.0
def rx(m): return RA+m*M
st.layer("red-chim")
chimney_f(rx(7.8),rx(8.5),DE+4.7,15.4,17.6,pots=2)
st.layer("red-side")                                                           # the gable end along Strøget, with its chimney
D1=DE+9.0; RR=DE+4.5; RT=RE+0.4+4.6
chimney_f(XS+0.05*M,XS+0.75*M,RR-0.35,RT-0.6,RT+1.5,pots=2)
st.layer("red-side-wall")
ge=[P(XS,DE,G),P(XS,DE,H(RE+0.4)),P(XS,RR,H(RT)),P(XS,D1,H(RE+0.4)),P(XS,D1,G)]
st.poly(ge,W2,True,occ=True)
st.poly([P(XS,DE,H(RE+0.4)),P(XS,RR,H(RT)),P(XS,RR,H(RT+0.22)),P(XS,DE-0.1,H(RE+0.55))],W3,True,occ=True)   # coping
for m0,m1 in ((9.9,7.9),(6.7,4.7),(14.0,12.8)):                                 # its side windows
    for a in ((DE+1.6,DE+5.2) if m0<12 else (DE+3.9,)):
        st.poly(sq(XS,a,a+1.1,m0,m1),W4,True)
st.layer("red-roof")
front_roof(RA,RB,DE,RE+0.4,4.5,4.6,"copper")
st.layer("red-dorm")
for xm in (1.3,7.9): dormer_f(rx(xm),1.0,DE,RE+0.4,4.5,4.6,1.25,"round",off=0.9)
st.layer("red")
fac=fq(RA,RB,DE,RE,0); st.poly(fac,W2,True,occ=True)
# the central gable (a wall dormer) rising through the roof: two scrolled tiers and a pedimented top,
# sandstone ledges, obelisks on the steps and a spike finial
GC=rx(4.6)
def gp(u,h): return P(GC+u*M,DE,H(RE+h))
HALF=("M-2.35 0L-2.35 2.2L-2.52 2.2L-2.52 2.42L-2.3 2.42Q-2.34 2.82 -2.04 2.84Q-1.6 2.88 -1.58 3.55"
      "L-1.58 4.5L-1.74 4.5L-1.74 4.7L-1.54 4.7Q-1.58 5.06 -1.32 5.08Q-0.92 5.12 -0.9 5.7L-0.9 6.5L-1.04 6.5L-1.04 6.7L0 7.4")
def gpath(sgn):
    d,pts=lpath(HALF,lambda u,h: gp(sgn*u,h)); return d,pts
dl,pl=gpath(1); dr,pr=gpath(-1)
st.occ(pl+pr[::-1])
st.curve(dl,W2); st.curve(dr,W2)
ln(gp(-1.04,6.7),gp(1.04,6.7),W3)                                               # the top pediment's base
st.poly([gp(-0.7,6.82),gp(0,7.22),gp(0.7,6.82)],W4,True)
for sgn in (-1,1):
    for u,h in ((2.42,2.42),(1.65,4.7)):                                        # obelisks on the ledges
        uu=sgn*u; st.poly([gp(uu-0.1,h),gp(uu+0.1,h),gp(uu+0.1,h+0.16),gp(uu-0.1,h+0.16)],W3,True,occ=True)
        st.poly([gp(uu-0.07,h+0.16),gp(uu+0.07,h+0.16),gp(uu,h+0.9)],W3,True,occ=True); st.circle(*gp(uu,h+0.96),0.06*M*sc(DE),W4)
    for u,h,r_ in ((2.06,2.62,0.15),(1.34,4.9,0.12)):   # the volutes' eyes
        st.circle(*gp(sgn*u,h),r_*M*sc(DE),W3)
for h0,h1,hw in ((2.2,2.42,2.35),(4.5,4.7,1.58),(6.5,6.7,0.9)): ln(gp(-hw,h0),gp(hw,h0),W3)
st.line(*gp(0,7.4),*gp(0,8.25),W3); st.circle(*gp(0,7.62),0.1*M*sc(DE),W3)     # the finial
for u0,u1,b,t in ((-1.6,-0.6,0.45,1.85),(0.6,1.6,0.45,1.85),(-0.45,0.45,2.9,4.15)):
    q=[gp(u0,t),gp(u1,t),gp(u1,b),gp(u0,b)]; sash(st,q,2,2,0.38,side="left",reveal=0.16,sill=True,lintel=False)
st.circle(*gp(0,5.75),0.3*M*sc(DE),W3); st.circle(*gp(0,5.75),0.2*M*sc(DE),W4)   # oculus
gh=[[gp(u0-0.15,t+0.15),gp(u1+0.15,t+0.15),gp(u1+0.15,b-0.2),gp(u0-0.15,b-0.2)] for u0,u1,b,t in ((-1.6,-0.6,0.45,1.85),(0.6,1.6,0.45,1.85),(-0.45,0.45,2.9,4.15))]
gh+=[[gp(-0.45,6.2),gp(0.45,6.2),gp(0.45,5.3),gp(-0.45,5.3)]]
for h0,h1,hw in ((2.1,2.5,2.6),(4.4,4.8,1.8),(6.4,6.8,1.1)): gh.append([gp(-hw,h1),gp(hw,h1),gp(hw,h0),gp(-hw,h0)])
gin=[mix(p,gp(0,3.5),0.03) for p in pl+pr[::-1]]
courses(rx(2.2),rx(7.0),DE,RE+0.25,RE+6.4,0.21,gh,within=gin)
# facade: brick with sandstone bands and quoins, cross windows with pediments, arcaded ground floor
holes=[]
for xm in (1.25,3.45,5.75,7.95):
    for mb in (4.85,8.0): holes.append(fq(rx(xm-0.72),rx(xm+0.72),DE,mb+2.75,mb-0.2))
for k in range(3): holes.append(fq(rx(0.45+k*2.9),rx(2.95+k*2.9),DE,4.0,0))
holes+= [fq(RA,rx(0.6),DE,RE,4.2),fq(rx(8.65),RB,DE,RE,4.2)]
courses(RA,RB,DE,4.4,RE-0.5,0.21,holes)                                         # brick courses, broken round the windows
arcs=[]
for k in range(3):                                                              # the sandstone ground floor: rusticated joints
    x0,x1=0.6+k*2.9,2.8+k*2.9; xc,r=(x0+x1)/2,(x1-x0)/2
    arcs.append([P(rx(x0-0.12),DE,G)]+[P(rx(xc-(r+0.12)*math.cos(math.pi*j/12)),DE,H(2.4+(r+0.12)*0.8*math.sin(math.pi*j/12))) for j in range(13)]+[P(rx(x1+0.12),DE,G)])
courses(RA,RB,DE,0.45,3.7,0.45,arcs)
for edge in (RA,RB-0.55*M):                                                     # quoins
    for k in range(7):
        m_=4.25+k*0.95; wq=0.6 if k%2==0 else 0.4
        x0=edge if edge==RA else RB-wq*M
        st.poly(fq(x0,x0+wq*M,DE,m_+0.85,m_+0.05),W3,True)
for m0,m1 in ((4.25,3.85),(7.45,7.2),(RE,RE-0.42)):
    st.poly(fq(RA-0.06*M,RB+0.06*M,DE,m0,m1),W3,True,occ=False)
WX=(1.25,3.45,5.75,7.95)
for fl,mb in enumerate((4.85,8.0)):
    for xm in WX:
        q=fq(rx(xm-0.55),rx(xm+0.55),DE,mb+2.0,mb)
        sash(st,q,2,3,0.34,side="left",reveal=0.18,lintel=False)
        if fl==0: st.poly([P(rx(xm-0.75),DE,H(mb+2.15)),P(rx(xm),DE,H(mb+2.7)),P(rx(xm+0.75),DE,H(mb+2.15))],W3,True)
        else:
            st.curve(smooth([P(rx(xm-0.7),DE,H(mb+2.12)),P(rx(xm),DE,H(mb+2.6)),P(rx(xm+0.7),DE,H(mb+2.12))]),W3)
            st.poly(fq(rx(xm-0.1),rx(xm+0.1),DE,mb+2.4,mb+2.0),W4,True)
for k,(x0,x1) in enumerate(((0.6,2.8),(3.5,5.7),(6.4,8.6))):                    # arcaded ground floor
    xc=(x0+x1)/2; r=(x1-x0)/2
    arc=[P(rx(xc-r*math.cos(math.pi*j/12)),DE,H(2.4+r*0.8*math.sin(math.pi*j/12))) for j in range(13)]
    st.poly([P(rx(x0),DE,G)]+arc+[P(rx(x1),DE,G)],W2,True)
    inner=[P(rx(xc-(r-0.15)*math.cos(math.pi*j/12)),DE,H(2.4+(r-0.15)*0.8*math.sin(math.pi*j/12))) for j in range(13)]
    if k==1:
        st.poly([P(rx(x0+0.15),DE,G)]+inner+[P(rx(x1-0.15),DE,G)],W3,True)
        shade(st,[P(rx(x0+0.15),DE,G)]+inner+[P(rx(x1-0.15),DE,G)],deep=True)
    else:
        st.poly([P(rx(x0+0.15),DE,H(0.6))]+inner+[P(rx(x1-0.15),DE,H(0.6))],W3,True)
        shade(st,[P(rx(x0+0.15),DE,H(2.4))]+inner+[P(rx(x1-0.15),DE,H(2.4))])
        ln(P(rx(x0+0.15),DE,H(2.4)),P(rx(x1-0.15),DE,H(2.4)),W3); ln(P(rx(xc),DE,H(0.6)),P(rx(xc),DE,H(2.4)))
    st.poly(fq(rx(xc-0.12),rx(xc+0.12),DE,2.4+r*0.8+0.2,2.4+r*0.8-0.25),W3,True)   # keystone


# ===================================================================== bicycles
def halo(a,b):
    """A thin knock-out round a tube, so the paving behind does not run through the frame."""
    A=st.T(*a); B=st.T(*b); st.d.occlude(f"M{f(A[0])} {f(A[1])}L{f(B[0])} {f(B[1])}")
def tube(a,b,w=W3): ln(a,b,w); halo(a,b)
def wheel(Mp,cu,cv,r,w_=0.0,spokes=True,occ=True):
    pts=[Mp(cu+r*math.cos(2*math.pi*k/36),cv+r*math.sin(2*math.pi*k/36),w_) for k in range(36)]
    big=abs(pts[0][0]-pts[18][0])>40
    st.curve(smooth(pts,True),W2 if big else W3)
    st.curve(smooth([Mp(cu+r*0.88*math.cos(2*math.pi*k/36),cv+r*0.88*math.sin(2*math.pi*k/36),w_) for k in range(36)],True),W4)
    if occ: st.occ(pts)
    if spokes and big:
        for k in range(12):
            a=k*math.pi/6; b=a+0.45
            ln(Mp(cu+0.05*math.cos(a),cv+0.05*math.sin(a),w_),Mp(cu+r*0.86*math.cos(b),cv+r*0.86*math.sin(b),w_))
        st.circle(*Mp(cu,cv,w_),0.05*M*sc(4),W4)
    return pts
def citybike3(Mp,step=False,basket=False,crate=False):
    """A Danish city bike side-on in the plane Mp maps: 28-inch wheels with mudguards, an upright
    frame (or a step-through one), a sprung saddle, swept-back bars, a carrier, chain guard and stand."""
    r=0.34; R=(0,r); F=(1.12,r); BB=(0.47,0.28); ST=(0.3,0.86); HT=(0.93,0.97); HB=(0.97,0.79)
    def m(p,w_=0): return Mp(p[0],p[1],w_)
    big=abs(m(R)[0]-m(F)[0])>90
    wl=W2 if big else W3
    wheel(Mp,*R,r); wheel(Mp,*F,r)
    for th0,th1,c in ((200,15,R),(165,-20,F)):                                    # mudguards
        pts=[Mp(c[0]+(r+0.05)*math.cos(math.radians(th0+(th1-th0)*k/12)),c[1]+(r+0.05)*math.sin(math.radians(th0+(th1-th0)*k/12)),0) for k in range(13)]
        st.curve(smooth(pts),W3 if big else W4)
    tube(m(R),m(BB),wl); tube(m(R),m((0.31,0.8)),wl); tube(m(BB),m(ST),wl)          # stays and seat tube
    if step:
        a,b=m(HB),m(BB); c=m((0.62,0.42)); st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",wl)
        a2=m((0.95,0.88)); c2=m((0.58,0.52)); st.curve(f"M{a2[0]} {a2[1]}Q{c2[0]} {c2[1]} {m((0.4,0.45))[0]} {m((0.4,0.45))[1]}",wl)
    else:
        tube(m(BB),m(HB),wl); tube(m((0.31,0.82)),m((0.94,0.9)),wl)
    tube(m(HT),m(HB),wl); tube(m(HB),m(F),wl)                                        # head tube, fork
    sd=[m((0.14,0.98)),m((0.42,0.99)),m((0.4,1.04)),m((0.18,1.05))]; st.poly(sd,wl,True)   # saddle
    tube(m((0.28,0.86)),m((0.28,0.98)),W3)
    a,b=m(HT),m((0.9,1.1)); ln(a,b,wl)                                           # stem and swept-back bars
    c=m((0.8,1.16)); e=m((0.7,1.07)); st.curve(f"M{b[0]} {b[1]}Q{c[0]} {c[1]} {e[0]} {e[1]}",wl)
    st.poly([m((-0.2,0.74)),m((0.32,0.74)),m((0.32,0.78)),m((-0.2,0.78))],W3 if big else W4,True)   # carrier
    ln(m((-0.16,0.74)),m(R)); tube(m((0.28,0.74)),m(R))
    st.poly([m((0.56,0.35)),m((0.02,0.4)),m((0.02,0.28)),m((0.56,0.2))],W3 if big else W4,True)   # chain guard
    ln(m(BB),m((0.58,0.1)),W3); tube(m((0.5,0.1)),m((0.66,0.1)),wl)             # crank and pedal
    tube(m((0.38,0.3)),m((0.3,0.0)),W3)                                            # the stand
    st.poly([m((1.02,0.97)),m((1.08,0.97)),m((1.08,0.91)),m((1.02,0.91))],W4,True)   # lamp
    if basket:
        bk=[m((1.0,1.0)),m((1.36,1.0)),m((1.33,0.76)),m((1.03,0.76))]; st.poly(bk,wl,True,occ=True)
        if big:
            for k in range(1,5): ln(quadpt(bk,k/5,0),quadpt(bk,k/5,1))
            ln(quadpt(bk,0,0.5),quadpt(bk,1,0.5))
    if crate:
        ck=[m((-0.24,0.98)),m((0.3,0.98)),m((0.3,0.78)),m((-0.24,0.78))]; st.poly(ck,wl,True,occ=True)
        if big:
            for k in range(1,4): ln(quadpt(ck,k/4,0),quadpt(ck,k/4,1))
def front_plane(x0,d,F): return lambda u,v,w_=0: P(x0+F*u*M,d+w_,H(v))
def side_plane(X,d0,F): return lambda u,v,w_=0: P(X+w_*M,d0+F*u,H(v))          # a bike parked along a wall, end to end

# ===================================================================== a small single-stroke font for the cargo bike's wordmark
def _arc(cx,cy,r,a0,a1,n=8):
    """A circular arc as quadratic pieces (font units, y up), from angle a0 to a1 in degrees."""
    pts=[]; d=""
    for k in range(n+1):
        t=math.radians(a0+(a1-a0)*k/n); pts.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    h=math.radians((a1-a0)/n/2); rc=r/math.cos(h)
    d=f"M{pts[0][0]:.3f} {pts[0][1]:.3f}"
    for k in range(n):
        t=math.radians(a0+(a1-a0)*(k+0.5)/n); d+=f"Q{cx+rc*math.cos(t):.3f} {cy+rc*math.sin(t):.3f} {pts[k+1][0]:.3f} {pts[k+1][1]:.3f}"
    return d
ARCH="M0 0.55Q0 1.0 0.43 1.0Q0.86 1.0 0.86 0.55L0.86 0"                       # the shoulder of n and h
GLYPHS={                                                                        # lowercase, x-height 1, rounded
    "c":(1.12,[_arc(0.5,0.5,0.5,48,312)]),
    "h":(1.22,["M0 1.62L0 0",ARCH]),
    "r":(0.78,["M0 1L0 0","M0 0.52Q0.02 1.0 0.5 0.98"]),
    "i":(0.42,["M0 1L0 0","DOT0 1.38"]),
    "s":(0.96,["M0.74 0.86Q0.62 1.0 0.4 1.0Q0.06 1.0 0.06 0.76Q0.06 0.54 0.4 0.5Q0.78 0.46 0.78 0.24Q0.78 0.0 0.4 0.0Q0.12 0.0 0.0 0.16"]),
    "t":(0.8,["M0.24 1.42L0.24 0.22Q0.24 0.0 0.52 0.02","M0 1L0.6 1"]),
    "a":(1.24,[_arc(0.46,0.5,0.47,0,360,12),"M0.93 1L0.93 0"]),
    "n":(1.22,["M0 1L0 0",ARCH]),
}
def wordmark(text,F,x0,vb,xh,w=W3):
    """Letter a word in the stroke font: F(u, v) maps font units (u along the line, v up) to photo px."""
    x=0.0
    for ch in text:
        adv,parts=GLYPHS[ch]
        for d in parts:
            if d.startswith("DOT"):
                a,b=map(float,d[3:].split()); c=F(x0+(x+a)*xh,vb+b*xh); q=F(x0+(x+a)*xh,vb+(b+0.1)*xh)
                st.line(*c,*q,w)                                               # the dot of the i, a short round-capped stroke
            else:
                st.curve(lpath(d,lambda a,b: F(x0+(x+a)*xh,vb+b*xh))[0],w)
        x+=adv+0.08
    return x*xh
def word_width(text): return sum(GLYPHS[c][0]+0.08 for c in text)-0.38

def christiania(x0,d,F):
    """A Christiania cargo bike: a wooden box between two small front wheels in front of the rider,
    steered by a bar from the box, the long frame back to the saddle and one big rear wheel."""
    Mp=front_plane(x0,d,F)
    def m(u,v,w_=0.0): return Mp(u,v,w_)
    W_=0.82                                                                       # the box's width
    st.layer("chr-far")
    wheel(Mp,1.72,0.25,0.25,W_-0.04,spokes=False)                               # the far front wheel
    st.layer("chr-rear")
    r=0.33; R=(0,r); BB=(0.52,0.28)
    wheel(Mp,*R,r,W_/2)
    pts=[Mp(R[0]+(r+0.05)*math.cos(math.radians(200-185*k/12)),R[1]+(r+0.05)*math.sin(math.radians(200-185*k/12)),W_/2) for k in range(13)]
    st.curve(smooth(pts),W3)
    def c(u,v): return m(u,v,W_/2)
    tube(c(*R),c(*BB),W2); tube(c(*R),c(0.34,0.84),W2); tube(c(*BB),c(0.33,0.92),W2)        # stays and seat tube
    for off in (0.0,0.05):                                                       # the double main tube, curving down to the box
        a,b=c(0.36+off*0.3,0.8-off),c(1.06,0.5-off); k_=c(0.8,0.78-off); st.curve(f"M{a[0]} {a[1]}Q{k_[0]} {k_[1]} {b[0]} {b[1]}",W2)
    tube(c(*BB),c(1.06,0.36),W3)
    st.poly([c(0.18,0.99),c(0.48,1.0),c(0.46,1.05),c(0.2,1.06)],W2,True)       # saddle
    tube(c(0.32,0.9),c(0.32,0.99),W3)
    st.poly([c(0.62,0.36),c(0.03,0.4),c(0.03,0.28),c(0.62,0.2)],W3,True)          # chain guard
    tube(c(*BB),c(0.64,0.1),W3); tube(c(0.56,0.1),c(0.72,0.1),W2)                   # crank and pedal
    st.poly([c(-0.24,0.72),c(0.28,0.72),c(0.28,0.76),c(-0.24,0.76)],W3,True)     # carrier
    ln(c(-0.2,0.72),c(*R)); tube(c(0.24,0.72),c(*R))
    ln(c(0.3,0.3),c(0.22,0.0),W3)                                                 # the stand
    st.layer("chr-bar")                                                          # the steering bar from the box
    b0=m(1.03,0.86,W_*0.5); b1=m(0.88,1.14,W_*0.5); ln(b0,b1,W2)
    tube(m(0.88,1.14,0.04),m(0.88,1.14,W_-0.04),W2)
    for w_ in (0.04,W_-0.04): tube(m(0.88,1.14,w_),m(0.78,1.12,w_),W1)            # grips
    st.layer("chr-box")
    BXb0,BXb1,BXt0,BXt1,Bb,Bt=1.06,2.08,1.0,2.36,0.3,0.86
    front=[m(BXt1,Bt,0),m(BXt1,Bt,W_),m(BXb1,Bb,W_),m(BXb1,Bb,0)]                # the sloping front panel
    st.poly(front,W2,True,occ=True)
    top=[m(BXt0,Bt,0),m(BXt1,Bt,0),m(BXt1,Bt,W_),m(BXt0,Bt,W_)]                # the opening, seen from above
    st.poly(top,W2,True,occ=True)
    inner=[m(BXt0+0.04,Bt,0.04),m(BXt1-0.04,Bt,0.04),m(BXt1-0.04,Bt,W_-0.04),m(BXt0+0.04,Bt,W_-0.04)]
    st.poly(inner,W4,True)
    shade(st,[inner[0],inner[3],m(BXt0+0.3,Bt,W_-0.04),m(BXt0+0.3,Bt,0.04)])    # the inside of the back panel in shade
    ln(m(BXt0+0.38,Bt,0.04),m(BXt0+0.38,Bt,W_-0.04),W3)                          # the bench across the box
    st.layer("chr-wheel")
    wheel(Mp,1.72,0.25,0.25,-0.04)                                                # the near front wheel, half under the box
    st.layer("chr-side")
    side=[m(BXt0,Bt),m(BXt1,Bt),m(BXb1,Bb),m(BXb0,Bb)]
    st.poly(side,W1,True,occ=True)
    word="christiania"; xh=0.066; wd=word_width(word)*xh                          # the wordmark, centred low on the panel
    uc=(BXt0+BXt1+BXb0+BXb1)/4+0.03
    wordmark(word,lambda a,b: m(uc+wd/2-a,b) if F<0 else m(uc-wd/2+a,b),0.0,0.52,xh)
    for u in (0.04,0.96): ln(quadpt(side,u,0.02),quadpt(side,u if u<0.5 else u-0.08,0.98))   # corner battens
    st.poly([m(BXt0-0.02,Bt+0.04),m(BXt1+0.02,Bt+0.04),m(BXt1+0.02,Bt-0.02),m(BXt0-0.02,Bt-0.02)],W3,True)   # the rim
    tube(m(1.5,Bb),m(1.72,0.25),W3); tube(m(1.95,Bb),m(1.72,0.25),W3)                # the axle brackets

# the bikes parked along the far side of the square
for k,(F,kw) in enumerate(((1,dict(step=True)),(-1,dict(basket=True)),(1,dict()),(-1,dict(step=True,basket=True)),(1,dict(crate=True)),(-1,dict(step=True)))):
    st.layer(f"bike-far{k}")
    if k>1: break
    sx=(935,1262)[k]                                                             # each bike's left end on screen, clear of the fountain and the cargo bike's rider
    L_=VP[0]+(sx-VP[0])*Z(DE-0.7)
    citybike3(front_plane(L_+(0.34 if F>0 else 1.46)*M,DE-0.7,F),**kw)

# ===================================================================== Café Norden: the white corner house on the left
C0,C1=1.6,13.5
BAYS=[C0+k*(C1-C0)/5 for k in range(6)]                                         # pier lines
st.layer("cafe")
fac=sq(XL,C0,C1,22,0); st.poly(fac,W1,True,occ=True)
GF=4.6
st.poly(sq(XL,C0,C1,GF+0.45,GF),W2,True)                                        # the cornice over the café floor
st.line(*P(XL,C0,H(GF+0.3)),*P(XL,C1,H(GF+0.3)),W4)
for fl,(mb,mt) in enumerate(((GF+0.85,GF+3.6),(GF+4.3,GF+6.4),(GF+7.3,GF+9.3),(GF+10.2,GF+12.1))):
    if fl: st.poly(sq(XL,C0,C1,mb-0.25,mb-0.45),W3,True)                      # sill courses
    for k in range(5):
        a,b=BAYS[k]+0.55,BAYS[k+1]-0.55
        q=sq(XL,a,b,mt,mb)
        sash(st,q,2,3 if fl==0 else 3,0.3,side="left",reveal=0.2,sill=(fl>0))
        if fl==0:                                                               # french windows behind iron railings
            rq=sq(XL,a-0.05,b+0.05,mb+0.95,mb)
            st.line(*rq[0],*rq[1],W3); st.line(*mix(rq[0],rq[3],0.85),*mix(rq[1],rq[2],0.85),W4)
            n=9
            for j in range(n+1): ln(mix(rq[0],rq[1],j/n),mix(rq[3],rq[2],j/n))
            st.poly(sq(XL,a-0.12,b+0.12,mt+0.35,mt+0.1),W3,True)               # cornice hood
        elif fl==1:
            st.poly([P(XL,a-0.15,H(mt+0.2)),P(XL,(a+b)/2,H(mt+0.7)),P(XL,b+0.15,H(mt+0.2))],W3,True)
st.layer("cafe-gf")
for k in range(5):
    a,b=BAYS[k],BAYS[k+1]
    pa,pb=a+0.28,b-0.28
    sg=sq(XL,pa,pb,GF-0.05,GF-0.85); st.poly(sg,W2,True)                         # the blank sign band
    st.poly(sq(XL,pa+0.15,pb-0.15,GF-0.2,GF-0.7),W4,True)
    for e,sgn in ((pa+0.35,1),(pb-0.35,-1)):                                    # little scrolls at its ends
        c=P(XL,e,H(GF-0.45)); r=0.12*M*sc(e)
        st.curve(f"M{c[0]-r} {c[1]}Q{c[0]-r} {c[1]-r} {c[0]} {c[1]-r}Q{c[0]+r} {c[1]-r} {c[0]+r} {c[1]}",W4)
    g=sq(XL,pa,pb,GF-1.0,0.55); st.poly(g,W2,True)                              # the big café window
    st.line(*mix(g[0],g[3],0.2),*mix(g[1],g[2],0.2),W3)
    for u in (0.33,0.66): ln(quadpt(g,u,0.2),quadpt(g,u,1))
    shade(st,[mix(g[0],g[3],0.2),mix(g[1],g[2],0.2),mix(g[1],g[2],0.45),mix(g[0],g[3],0.45)])
    st.poly(sq(XL,pa,pb,0.55,0),W3,True)
    if k==2:                                                                    # the café door
        dq=sq(XL,pa+0.5,pb-0.5,GF-1.0,0); st.poly(dq,W2,True); shade(st,dq,deep=True)
    for e in (a,b):                                                             # granite piers with their joints
        if e in (C0,): continue
        pq=sq(XL,e-0.28,e+0.28,GF,0); st.poly(pq,W2,True)
        for hh in (0.8,1.6,2.4,3.2,4.0): ln(P(XL,e-0.28,H(hh)),P(XL,e+0.28,H(hh)))
st.poly(sq(XL,C0,C0+0.3,GF,0),W2,True)
def globe_lamp(X,e,name):
    """A white globe lamp hanging from a scrolled iron bracket on a granite pier."""
    st.layer(name)
    Xo=X+0.8*M; a=P(X,e,H(4.45)); b=P(Xo,e,H(4.3)); c=P(X+0.35*M,e,H(4.75))
    st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",W3)
    a2=P(X,e,H(4.05)); c2=P(X+0.25*M,e,H(4.1)); b2=P(X+0.45*M,e,H(4.38))
    st.curve(f"M{a2[0]} {a2[1]}Q{c2[0]} {c2[1]} {b2[0]} {b2[1]}",W4)
    cc=P(X+0.18*M,e,H(4.2)); st.circle(*cc,0.07*M*sc(e),W4)                     # the scroll's curl
    ln(b,P(Xo,e,H(4.05)),W3)
    st.poly(fq(Xo-0.07*M,Xo+0.07*M,e,4.05,3.97),W3,True,occ=True)
    g=P(Xo,e,H(3.72)); r=0.25*M*sc(e)
    st.circle(*g,r,W2); st.d.occ_circle(*st.T(*g),r*st.S)
    st.curve(f"M{g[0]+r*0.2} {g[1]+r*0.8}Q{g[0]+r*0.85} {g[1]+r*0.55} {g[0]+r*0.85} {g[1]-r*0.1}",W4)
def awning(X,a,b,name):
    """A café awning: the underside in shade, the hem hanging along its front, the arms below."""
    st.layer(name)
    Xo=X+1.45*M
    us=[P(X,a,H(3.72)),P(X,b,H(3.72)),P(Xo,b,H(2.92)),P(Xo,a,H(2.92))]
    st.poly(us,W2,True,occ=True); shade(st,us,deep=True)
    hem=sq(Xo,a-0.03,b+0.03,2.95,2.62); st.poly(hem,W2,True,occ=True)
    st.line(*mix(hem[0],hem[3],0.35),*mix(hem[1],hem[2],0.35),W4)
    st.poly([P(X,a,H(3.72)),P(Xo,a-0.03,H(2.95)),P(Xo,a-0.03,H(2.62)),P(X,a,H(3.62))],W3,True,occ=True)   # its near end
for k in range(4,-1,-1):
    a,b=BAYS[k],BAYS[k+1]
    if k<4: globe_lamp(XL,b,f"lamp{k}")
    awning(XL,a+0.3,b-0.3,f"awn{k}")



# the bikes parked end to end along Café Norden, between the piers, far to near
for k,(d0,F,kw) in enumerate(((11.6,1,dict(step=True,basket=True)),(9.4,-1,dict(crate=True)),(7.2,1,dict(basket=True)),(5.0,-1,dict(step=True)),(2.8,1,dict(step=True,basket=True)))):
    st.layer(f"bike-cafe{k}")
    citybike3(side_plane(XL+0.75*M,d0+(0 if F>0 else 1.46),F),**kw)

# ===================================================================== the Stork Fountain
FX,FD=650,4.0
def ring(r,h,n=60,cx=None,cd=None):
    cx=FX if cx is None else cx; cd=FD if cd is None else cd
    return [P(cx+r*math.cos(2*math.pi*k/n)*M,cd+r*math.sin(2*math.pi*k/n),H(h)) for k in range(n)]
def near(r,h,n=60,cx=None,cd=None):
    """The near half of a horizontal circle (the half toward us), left to right."""
    cx=FX if cx is None else cx; cd=FD if cd is None else cd
    return [P(cx+r*math.cos(math.pi+math.pi*k/n)*M,cd-r*math.sin(math.pi*k/n),H(h)) for k in range(n+1)]
def drum(r0,h0,r1,h1,w=W2,top=True):
    """A round solid from radius r0 at h0 up to r1 at h1: its outline, the visible edge of each ring,
    and the whole top when it lies below the eye."""
    out=hull(ring(r0,h0)+ring(r1,h1)); st.poly(out,w,True,occ=True)
    st.curve(smooth(near(r0,h0)),W3 if w!=W4 else W4)
    if h1<EYE and top: st.curve(smooth(ring(r1,h1),True),W3)
    else: st.curve(smooth(near(r1,h1)),W3 if w!=W4 else W4)
    return out
def shade_right(r0,h0,r1,h1,f0=0.35,deep=False):
    """Shade the right-hand part of a round solid (light from the upper left): the quarter from the
    front round to the right-hand side, starting a fraction f0 in from the front."""
    a=[P(FX+r0*math.cos(-math.pi/2+(math.pi/2)*k/8)*M,FD+r0*math.sin(-math.pi/2+(math.pi/2)*k/8),H(h0)) for k in range(9)]
    b=[P(FX+r1*math.cos(-math.pi/2+(math.pi/2)*k/8)*M,FD+r1*math.sin(-math.pi/2+(math.pi/2)*k/8),H(h1)) for k in range(9)]
    shade(st,[mix(a[0],a[8],f0)]+a[3:]+b[::-1][:6]+[mix(b[0],b[8],f0)],deep=deep)

st.layer("f-apron")                                                             # plain flags round the fountain
ap=ring(4.5,0.0,72); st.poly(ap,W3,True,occ=True)
st.curve(smooth(ring(3.95,0.0,72),True),W4)
for k in range(24):
    t=2*math.pi*(k+0.5)/24; ln(P(FX+3.95*math.cos(t)*M,FD+3.95*math.sin(t),G),P(FX+4.5*math.cos(t)*M,FD+4.5*math.sin(t),G))
st.layer("f-shadow")                                                            # the fountain's shadow, cast to the right
sh=[P(FX+(1.3+3.4*math.cos(t))*M,FD+0.7+3.4*math.sin(t),G) for t in [2*math.pi*k/48 for k in range(48)]]
shade(st,sh)
st.layer("f-steps")
drum(3.35,0.0,3.35,0.16)
st.layer("f-step2")
drum(3.05,0.16,3.05,0.32)
st.layer("f-basin")
bo=drum(2.8,0.32,2.8,0.86,W2,top=False)
shade_right(2.8,0.32,2.8,0.86,0.5)
for k in range(12):                                                             # the basin's stone blocks
    t=math.pi+math.pi*(k+0.5)/12
    a=P(FX+2.8*math.cos(t)*M,FD+2.8*math.sin(t),H(0.36)); b=P(FX+2.8*math.cos(t)*M,FD+2.8*math.sin(t),H(0.8)); ln(a,b)
st.layer("f-rim")
rim_o=ring(2.9,0.94); rim_i=ring(2.55,0.94)
st.poly(hull(ring(2.9,0.86)+rim_o),W2,True,occ=True)
st.curve(smooth(rim_o,True),W2); st.curve(smooth(near(2.9,0.86)),W3)
st.curve(smooth(rim_i,True),W3)
wat=ring(2.5,0.78)
for k,(rr,a0,a1) in enumerate(((2.15,0.05,0.45),(1.8,0.55,0.95),(2.3,0.62,0.9),(1.6,0.08,0.3),(2.0,0.25,0.4))):   # ripples
    pts=[P(FX+rr*math.cos(math.pi+math.pi*(a0+(a1-a0)*j/10))*M,FD-rr*math.sin(math.pi*(a0+(a1-a0)*j/10))*0.999,H(0.8)) for j in range(11)]
    st.curve(smooth(pts),W4)
st.layer("f-plinth")
drum(1.0,0.78,1.0,1.18,W2); shade_right(1.0,0.8,1.0,1.18,0.45)
drum(1.12,1.18,1.12,1.3,W3)
for k in range(5):                                                              # spouts round the plinth
    t=math.pi+math.pi*(k+0.5)/5; c=P(FX+1.0*math.cos(t)*M,FD+1.0*math.sin(t),H(1.0)); st.circle(*c,0.06*M*sc(FD),W3)
st.layer("f-cup")
cup=drum(0.6,1.3,1.3,1.74,W2)
shade_right(0.6,1.3,1.3,1.74,0.5,deep=True)
drum(1.3,1.74,1.32,1.82,W3)
st.layer("f-jets")
for k in range(5):
    t=math.pi+math.pi*(k+0.5)/5
    a=P(FX+1.05*math.cos(t)*M,FD+1.05*math.sin(t),H(1.0)); b=P(FX+2.1*math.cos(t)*M,FD+2.1*math.sin(t),H(0.8))
    c=P(FX+1.6*math.cos(t)*M,FD+1.6*math.sin(t),H(1.45))
    st.curve(f"M{a[0]} {a[1]}Q{c[0]} {c[1]} {b[0]} {b[1]}",W4)
    r_=0.12*M*sc(FD+2.1*math.sin(t)); st.curve(f"M{b[0]-r_} {b[1]}Q{b[0]} {b[1]-r_*0.7} {b[0]+r_} {b[1]}",W4)   # the splash
st.layer("f-curtain")                                                           # water falling from the lower bowl
for k in range(15):
    t=math.pi+math.pi*(k+0.5)/15
    x0=FX+1.28*math.cos(t)*M; d0=FD+1.28*math.sin(t)
    a=P(x0,d0,H(1.72)); b=P(FX+1.36*math.cos(t)*M,FD+1.36*math.sin(t),H(1.2)); c=P(FX+1.4*math.cos(t)*M,FD+1.4*math.sin(t),H(0.8))
    st.curve(f"M{a[0]} {a[1]}Q{b[0]} {b[1]} {c[0]} {c[1]}",W4)
st.curve(smooth(near(1.5,0.8)),W4)
st.layer("f-col")
col=drum(0.6,1.82,0.56,3.05,W2)
shade_right(0.6,1.85,0.56,3.02,0.45)
for k in range(1,6):                                                            # relief panels
    t=math.pi+math.pi*k/6
    ln(P(FX+0.59*math.cos(t)*M,FD+0.59*math.sin(t),H(1.95)),P(FX+0.56*math.cos(t)*M,FD+0.56*math.sin(t),H(2.95)),W3)
for k in range(6):
    t=math.pi+math.pi*(k+0.5)/6
    c=P(FX+0.58*math.cos(t)*M,FD+0.58*math.sin(t),H(2.45)); w_=abs(math.sin(t))*0.18*M*sc(FD)+1.5; h_=0.3*M*sc(FD)
    st.curve(f"M{c[0]} {c[1]+h_}Q{c[0]-w_} {c[1]} {c[0]} {c[1]-h_}Q{c[0]+w_} {c[1]} {c[0]} {c[1]+h_}",W4)   # a leaf in each panel
st.curve(smooth(near(0.6,1.95)),W4); st.curve(smooth(near(0.57,2.95)),W4)

def margin(pts,r=1.3):
    """Knock out a margin of r canvas px round a silhouette, so what lies behind stops short of it."""
    T=st.Ts(pts)
    for k in range(8):
        a=k*math.pi/4; st.d.occ_poly([(x+r*math.cos(a),y+r*math.sin(a)) for x,y in T])

def _stork_wing():
    """A raised stork wing in local units (forward +a, up +b, the shoulder at (0.14, 0.86)): the leading
    edge bowed forward up to the wrist, six long primaries fanned out like fingers with rounded tips,
    and the secondaries scalloping down the trailing edge to the back. Returns the outline and the
    band of black flight feathers."""
    def qpts(p0,c,p1,n=8): return [((1-t)**2*p0[0]+2*(1-t)*t*c[0]+t*t*p1[0],(1-t)**2*p0[1]+2*(1-t)*t*c[1]+t*t*p1[1]) for t in [k/n for k in range(1,n+1)]]
    sh=(0.14,0.86); wr=(0.06,1.8); Hc=(-0.2,1.55)
    tips=[(-0.02,2.14),(-0.19,2.16),(-0.36,2.09),(-0.51,1.97),(-0.63,1.81),(-0.71,1.62)]
    out=[sh]+qpts(sh,(0.24,1.35),wr); L=len(out)
    for k,tp in enumerate(tips):
        d=(tp[0]-Hc[0],tp[1]-Hc[1]); n=math.hypot(*d); u=(d[0]/n,d[1]/n); p=(-u[1],u[0]); w=0.045
        s1=(tp[0]-u[0]*0.12-p[0]*w,tp[1]-u[1]*0.12-p[1]*w); s2=(tp[0]-u[0]*0.12+p[0]*w,tp[1]-u[1]*0.12+p[1]*w)
        out+=[s1]+qpts(s1,(tp[0]+u[0]*0.05,tp[1]+u[1]*0.05),s2,4)
        if k<len(tips)-1: out.append(mix(Hc,mix(tp,tips[k+1],0.5),0.52))     # the slot between two primaries
    pts=[mix(Hc,tips[-1],0.55),(-0.56,1.34),(-0.5,1.14),(-0.42,0.98),(-0.3,0.86)]
    for a,b in zip(pts,pts[1:]): out+=qpts(a,((a[0]+b[0])/2-0.02,(a[1]+b[1])/2),b,4)   # scalloped secondaries
    band=out[L:]+[(-0.34,1.0),(-0.4,1.2),(-0.36,1.4),(-0.22,1.55),(-0.06,1.62),(0.06,1.7)]
    return out,band
WING_O,WING_B=_stork_wing()
def _fit(p): return (0.14+(p[0]-0.14)*0.85,p[1]+0.06)                            # narrower, and seated on the back
WING_O=[_fit(p) for p in WING_O]; WING_B=[_fit(p) for p in WING_B]
STORK=("M-0.66 0.72Q-0.38 0.96 0.05 0.97Q0.3 0.97 0.44 0.99Q0.58 1.04 0.7 1.06Q0.79 1.06 0.83 1.02"
       "L1.3 0.94L0.82 0.96Q0.72 0.96 0.6 0.94Q0.44 0.9 0.34 0.78Q0.24 0.54 -0.08 0.52Q-0.42 0.54 -0.66 0.72Z")
def stork(ox,od,oh,f,s,name,tilt=0.1,sweep=-0.2,fw=0.5):
    """A stork taking flight from the capital: one clean silhouette of body, long neck and long straight
    beak, the long legs trailing back down to the capital, and both wings raised high (the far one just
    showing behind), their black flight feathers hatched."""
    def S0(a,b): return P(FX+(ox+f*a*s)*M,FD+od,H(oh+b*s))
    def S(a,b,rot=tilt,c=(0.0,0.72)):
        a-=c[0]; b-=c[1]; cs,sn=math.cos(rot),math.sin(rot)
        return S0(c[0]+a*cs-b*sn,c[1]+a*sn+b*cs)
    def Wn(a,b): return S(a,b,rot=tilt+sweep,c=(0.14,0.92))                    # the near wing, swept back
    def Wfar(a,b): return S(a-0.08,b+0.0,rot=tilt+sweep+fw,c=(0.14,0.92))
    st.layer(name+"-far")
    fo=[Wfar(*p) for p in WING_O]; st.poly(fo,W3,True); margin(fo,0.8); st.occ(fo)
    shade(st,fo)
    st.layer(name+"-legs")
    for (a0,b0),(a1,b1) in (((-0.16,0.56),(-0.46,0.0)),((-0.04,0.54),(-0.3,0.0))):
        A=S(a0,b0); B=S0(a1,b1); ln(A,B,W3); margin([A,B],0.8)
        ln(B,S0(a1-0.12,0.0),W4)
    st.layer(name)
    d,pts=lpath(STORK,S); st.curve(d,W2); margin(pts); st.occ(pts)
    shade(st,[S(-0.45,0.68),S(-0.05,0.62),S(0.22,0.66),S(0.33,0.78),S(0.22,0.56),S(-0.08,0.53),S(-0.42,0.56)])   # under the belly
    st.layer(name+"-wing")
    wo=[Wn(*p) for p in WING_O]; st.poly(wo,W2,True); margin(wo); st.occ(wo)
    shade(st,[Wn(*p) for p in WING_B],deep=True)

SH=3.32                                                                         # the storks stand on the capital
st.layer("f-stem")
stem=[P(FX-0.16*M,FD,H(3.3)),P(FX+0.16*M,FD,H(3.3)),P(FX+0.12*M,FD,H(6.0)),P(FX-0.12*M,FD,H(6.0))]
st.poly(stem,W2,True,occ=True); shade(st,[mix(stem[0],stem[1],0.55),stem[1],stem[2],mix(stem[3],stem[2],0.55)])
st.layer("f-egg")                                                               # the egg-shaped core between the storks
egg=[]
for k in range(13):
    t=k/12; h=3.4+1.15*t; r=0.1+0.3*math.sin(math.pi*t)**0.75
    egg.append((r,h))
eL=[P(FX-r*M,FD,H(h)) for r,h in egg]; eR=[P(FX+r*M,FD,H(h)) for r,h in egg]
st.curve(smooth(eL),W2); st.curve(smooth(eR),W2); st.occ(eL+eR[::-1])
shade(st,[P(FX+0.05*M,FD,H(3.5))]+eR[1:-1]+[P(FX+0.05*M,FD,H(4.5))])
STORKS=(dict(ox=-0.95,od=-0.25,f=-1,s=1.0),dict(ox=0.95,od=-0.35,f=1,s=1.0))
for k,a in enumerate(STORKS): stork(a["ox"],a["od"],SH,a["f"],a["s"],f"stork{k}")
st.layer("f-capital")                                                          # the platform the storks stand on
drum(0.62,2.95,1.0,3.18,W2); shade_right(0.62,2.97,1.0,3.16,0.4)
drum(1.04,3.18,1.04,3.32,W3)
st.layer("f-knop")
drum(0.2,5.6,0.2,5.75,W3)
st.layer("f-dish")
dish=hull(ring(0.25,5.8)+ring(1.0,6.25)); st.poly(dish,W2,True,occ=True)
cx_=P(FX,FD,G)[0]
shade(st,[p for p in dish if p[0]>cx_-0.15*M*sc(FD)],deep=True)               # the bowl's underside, in its own shadow
shade(st,[p for p in dish if p[0]<=cx_+0.1])
rim=hull(ring(1.0,6.25)+ring(1.03,6.37)); st.poly(rim,W2,True,occ=True)
st.curve(smooth(near(1.0,6.25)),W3)
st.layer("f-top")
for k,(dx,ht,lean) in enumerate(((-0.05,7.35,-0.25),(0.06,7.6,0.05),(0.12,7.25,0.28),(-0.12,7.05,-0.4),(0.2,6.9,0.45))):  # bulrushes
    b=P(FX+dx*M,FD,H(6.37)); t=P(FX+(dx+lean)*M,FD,H(ht)); m=P(FX+(dx+lean*0.3)*M,FD,H((6.37+ht)/2))
    st.curve(f"M{b[0]} {b[1]}Q{m[0]} {m[1]} {t[0]} {t[1]}",W3)
    hd=[mix(b,t,0.78),mix(b,t,0.93)]; st.line(*hd[0],*hd[1],W1)
for sd_ in (-1,1):                                                              # leaves among them
    b=P(FX,FD,H(6.37)); t=P(FX+sd_*0.55*M,FD,H(6.85)); m=P(FX+sd_*0.1*M,FD,H(6.9))
    st.curve(f"M{b[0]} {b[1]}Q{m[0]} {m[1]} {t[0]} {t[1]}",W3)


# ===================================================================== bicycles in the foreground
st.layer("bike-shadows")                                                        # short shadows to the right of the wheels
for x0,x1,d in ((CX-2.3*M,CX+0.4*M,1.6),):
    shade(st,[P(x0+0.3*M,d,G),P(x1+0.35*M,d,G),P(x1+0.35*M,d+0.55,G),P(x0+0.3*M,d+0.55,G)])
st.layer("bike-near")
christiania(CX,1.6,-1)
save(st,"copenhagen")
