# Reference photo: File:Lancaster Mews, Paddington.jpg by Oxfordian Kissuth (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Lancaster_Mews,_Paddington.jpg
# Lancaster Mews: a cobbled mews of small two-storey houses with dormers, garage doors and pot
# plants, the backs of tall terraces with their chimneys rising behind. Laid out after the photo
# (1280 x 854 pixels, vanishing point to the right) and drawn as an ink illustration after the
# Copenhagen recipe. The house number and the satellite dish are left out.
from streetlib import *
import random
st=Street(1280,x0=-40,x1=1320,top=20)
VP=(1110,470)
op=OnePoint(st,VP)
R=random.Random(5)
X0=-900                     # the mews fronts
PAVE=-650                   # the edge of their pavement
KERB_R=1040; RIGHT=1400      # the far pavement's kerb and the house front on the right
G=800                       # ground at the picture plane
def q(x,z0,z1,h0,h1): return [op.P(x,z0,h0),op.P(x,z1,h0),op.P(x,z1,h1),op.P(x,z0,h1)]
def wide(z0,z1): return abs(op.P(X0,z1,0)[0]-op.P(X0,z0,0)[0])*st.S
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def shutters(wq):
    """Louvred shutters either side of a window."""
    for u0,u1 in ((-0.46,-0.04),(1.04,1.46)):
        sq=[quadpt(wq,u0,0),quadpt(wq,u1,0),quadpt(wq,u1,1),quadpt(wq,u0,1)]
        st.poly(sq,W3,True)
        for k in range(1,9): st.line(*quadpt(sq,0.1,k/9),*quadpt(sq,0.9,k/9),W4)
def window_box(wq,plants=True):
    b=[quadpt(wq,-0.08,1.08),quadpt(wq,1.08,1.08),quadpt(wq,1.04,1.24),quadpt(wq,-0.04,1.24)]
    st.poly(b,W3,True,occ=True); shade(st,[quadpt(b,0.7,0),quadpt(b,1,0),quadpt(b,1,1),quadpt(b,0.7,1)])
    if plants:
        for u in (0.1,0.35,0.6,0.85):
            p=quadpt(wq,u,1.08); s_=abs(b[1][0]-b[0][0])*0.12
            st.curve(f"M{p[0]-s_} {p[1]}Q{p[0]-s_*0.6} {p[1]-s_*1.6} {p[0]} {p[1]-s_*1.7}Q{p[0]+s_*0.7} {p[1]-s_*1.5} {p[0]+s_} {p[1]}",W4)
def garage(gq,boards=True):
    st.poly(gq,W2,True)
    if boards:
        for k in range(1,9): st.line(*quadpt(gq,k/9,0.04),*quadpt(gq,k/9,1),W4)
    st.line(*quadpt(gq,0.5,0),*quadpt(gq,0.5,1),W3)
    shade(st,[quadpt(gq,0,0),quadpt(gq,1,0),quadpt(gq,1,0.08),quadpt(gq,0,0.08)],deep=True)
    for u in (0.42,0.58): st.circle(*quadpt(gq,u,0.55),1.5/ (1),W4)
def roof(z0,z1,eave,ridge,depth=220,tiles=True):
    """A pitched slate roof seen from the street: from the eaves on the front plane back to the ridge."""
    e=[op.P(X0,z0,eave),op.P(X0,z1,eave)]; r=[op.P(X0-depth,z0,ridge),op.P(X0-depth,z1,ridge)]
    rf=[r[0],r[1],e[1],e[0]]; st.poly(rf,W2,True,occ=True)
    if tiles:
        for t in (0.25,0.5,0.75): st.line(*mix(e[0],r[0],t),*mix(e[1],r[1],t),W4)
    return rf
def dormer(zc,dz,eave,ridge,depth=220):
    xa=X0-depth*0.35; ha=eave+(ridge-eave)*0.35; hb=ha-150
    fr=[op.P(xa,zc-dz,hb),op.P(xa,zc+dz,hb),op.P(xa,zc+dz,ha),op.P(xa,zc-dz,ha)]
    st.poly(fr,W2,True,occ=True)
    sash(st,[quadpt(fr,0.16,0.16),quadpt(fr,0.84,0.16),quadpt(fr,0.84,0.92),quadpt(fr,0.16,0.92)],2,2,0.0,side="right",reveal=0.2,sill=False)
    cap=[op.P(xa+20,zc-dz-0.02,hb),op.P(xa+20,zc+dz+0.02,hb),op.P(X0-depth,zc+dz+0.02,ridge+20),op.P(X0-depth,zc-dz-0.02,ridge+20)]
    st.poly(cap,W2,True,occ=True)
    shade(st,[fr[0],fr[1],quadpt(fr,1,0.1),quadpt(fr,0,0.1)],deep=True)
def chimney(z,ridge,depth=220,h=120):
    a=op.P(X0-depth,z,ridge); b=op.P(X0-depth,z+0.12,ridge)
    c=[a,b,(b[0],b[1]-h/z),(a[0],a[1]-h/z)]
    st.poly(c,W2,True,occ=True); shade(st,[quadpt(c,0.6,0),quadpt(c,1,0),quadpt(c,1,1),quadpt(c,0.6,1)])
    st.poly([quadpt(c,-0.1,0),quadpt(c,1.1,0),quadpt(c,1.1,0.12),quadpt(c,-0.1,0.12)],W3,True)
    for u in (0.3,0.7):
        p=quadpt(c,u,0); st.poly([(p[0]-2.5,p[1]),(p[0]+2.5,p[1]),(p[0]+2,p[1]-9/z*4),(p[0]-2,p[1]-9/z*4)],W4,True)

# ======================================================== sky and the backs of the tall terraces behind
st.back()
bird(760,40,1.4); bird(800,62,1.0); bird(690,20,0.9)
TB=X0-1500
for z0,z1,top in ((2.2,3.6,-1000),(3.6,5.2,-900),(5.2,7.4,-1050),(7.4,10,-900),(10,13,-980)):
    w=[op.P(TB,z0,top),op.P(TB,z1,top),op.P(TB,z1,600),op.P(TB,z0,600)]
    st.poly(w,W3,True)
    st.line(*op.P(TB,z0,top+40),*op.P(TB,z1,top+40),W4)
    n=max(2,int((z1-z0)*3))
    for k in range(n):
        zc=z0+(z1-z0)*(k+0.5)/n
        for row in range(3):
            h0=top+110+row*190
            wq=[op.P(TB,zc-0.06,h0),op.P(TB,zc+0.06,h0),op.P(TB,zc+0.06,h0+110),op.P(TB,zc-0.06,h0+110)]
            st.poly(wq,W4,True)
    for k in range(int((z1-z0)*2)+1):                                     # chimney stacks
        zc=z0+0.15+k*0.5
        if zc>z1-0.1: break
        a=op.P(TB,zc,top); b=op.P(TB,zc+0.2,top); hh=160/zc
        st.poly([a,b,(b[0],b[1]-hh),(a[0],a[1]-hh)],W3,True)
        for j in range(4):
            p=mix(a,b,(j+0.5)/4); st.line(p[0],p[1]-hh,p[0],p[1]-hh-12/zc*3,W4)
# the block that closes the mews
bk=[op.P(X0,13.5,-500),op.P(RIGHT+200,13.5,-500),op.P(RIGHT+200,13.5,G),op.P(X0,13.5,G)]
st.poly(bk,W2,True)
for i in range(6):
    for j in range(5):
        x=bk[0][0]+(bk[1][0]-bk[0][0])*(j+0.25)/5; y=bk[0][1]+(bk[2][1]-bk[0][1])*(0.08+i*0.15)
        st.poly([(x,y),(x+(bk[1][0]-bk[0][0])*0.09,y),(x+(bk[1][0]-bk[0][0])*0.09,y+(bk[2][1]-bk[0][1])*0.09),(x,y+(bk[2][1]-bk[0][1])*0.09)],W4,True)

# ======================================================== the cobbled mews and its pavements
st.layer("street")
for x,w_ in ((PAVE,W2),(KERB_R,W2)): st.poly([op.P(x,0.85,G),op.P(x,13.5,G)],w_)
st.poly([op.P(PAVE,0.85,G+16),op.P(PAVE,13.5,G+16)],W4); st.poly([op.P(KERB_R,0.85,G+16),op.P(KERB_R,13.5,G+16)],W4)
stones(st,op.P(PAVE,0.85,G+16),op.P(KERB_R,0.85,G+16),op.P(PAVE,13.5,G+16),op.P(KERB_R,13.5,G+16),rows=30,per_row=30,seed=4,min_h=2.2)
for z in [0.85+0.45*k for k in range(1,30)]:
    if z>13: break
    st.line(*op.P(X0,z,G),*op.P(PAVE,z,G),W4); st.line(*op.P(KERB_R,z,G),*op.P(RIGHT,z,G),W4)
# a drain cover in the middle of the mews
dc=[op.P(300,2.3,G+16),op.P(450,2.3,G+16),op.P(450,2.6,G+16),op.P(300,2.6,G+16)]
st.poly(dc,W3,True)
for k in range(1,5): st.line(*quadpt(dc,k/5,0),*quadpt(dc,k/5,1),W4)

# ======================================================== the mews houses, far to near
HOUSES=[  # z0, z1, eave, ridge, kind
    (9.0,12.0,120,-20,"plain"),(7.0,9.0,60,-120,"plain"),(5.6,7.0,40,-150,"garage"),
    (4.5,5.6,-60,-250,"balcony"),(2.6,4.5,-150,-430,"tiled"),(1.66,2.6,-250,-420,"white")]
for n,(z0,z1,eave,ridge,kind) in enumerate(HOUSES):
    st.layer(f"house{n}")
    front=[op.P(X0,z0,eave),op.P(X0,z1,eave),op.P(X0,z1,G),op.P(X0,z0,G)]
    st.poly(front,W1 if kind=="white" else W2,True,occ=True)
    roof(z0,z1,eave,ridge,220 if kind!="balcony" else 160)
    st.line(*op.P(X0,z0,eave+14),*op.P(X0,z1,eave+14),W3)                         # gutter and fascia
    shade(st,q(X0,z0,z1,eave+14,eave+34),deep=True)
    mid=(eave+G)/2+20                                                             # first floor / ground floor
    st.line(*op.P(X0,z0,mid),*op.P(X0,z1,mid),W3)
    if kind=="white":
        # first floor: two sash windows with shutters and window boxes; ground: a bay of windows and a door
        for zc in (2.0,2.36):
            wq=q(X0,zc-0.07,zc+0.07,eave+110,mid-80); sash(st,wq,2,3,0.4,side="right",reveal=0.16)
            shutters(wq); window_box(wq)
        shade(st,q(X0,z0,z1,mid,mid+22))
        for zc in (1.92,2.05):
            sash(st,q(X0,zc-0.055,zc+0.055,mid+60,G-70),2,5,0.2,side="right",reveal=0.12,sill=False)
        door=q(X0,2.16,2.27,mid+110,G); st.poly(door,W2,True)
        fan=[quadpt(door,0,-0.3),quadpt(door,1,-0.3),quadpt(door,1,0),quadpt(door,0,0)]; st.poly(fan,W3,True)
        for u in (0.25,0.5,0.75): st.line(*quadpt(fan,0.5,1),*quadpt(fan,u,0),W4)
        for v0,v1 in ((0.08,0.45),(0.55,0.92)): st.poly([quadpt(door,0.15,v0),quadpt(door,0.85,v0),quadpt(door,0.85,v1),quadpt(door,0.15,v1)],W4,True)
        st.circle(*quadpt(door,0.5,0.5),1.6,W3); st.circle(*quadpt(door,0.8,0.55),1.2,W4)
        sash(st,q(X0,2.36,2.5,mid+60,G-70),2,5,0.2,side="right",reveal=0.12,sill=False)
        chimney(1.95,ridge,h=140)
    elif kind=="tiled":
        for zc in (2.85,3.4,3.95):
            wq=q(X0,zc-0.08,zc+0.08,eave+70,mid-60); sash(st,wq,2,2,0.0,side="right",reveal=0.18); window_box(wq)
        for zc in (3.0,3.6,4.15): dormer(zc,0.09,eave,ridge)
        tr=q(X0,2.7,4.4,mid+10,mid+90); st.poly(tr,W3,True)                       # trellis
        for k in range(1,14): st.line(*quadpt(tr,k/14,0),*quadpt(tr,(k-1)/14,1),W4); st.line(*quadpt(tr,(k-1)/14,0),*quadpt(tr,k/14,1),W4)
        garage(q(X0,3.95,4.4,mid+130,G))
        st.poly(q(X0,2.95,3.12,mid+150,G),W2,True); st.circle(*op.P(X0,3.1,mid+470),1.4,W4)
        for k in range(10):                                                       # tile cladding courses
            h=eave+50+k*(mid-eave-60)/10
            st.line(*op.P(X0,z0,h),*op.P(X0,z1,h),W4)
        chimney(2.8,ridge); chimney(4.2,ridge)
    elif kind=="balcony":
        bx=X0+80
        bal=[op.P(bx,z0+0.05,eave+20),op.P(bx,z1-0.05,eave+20),op.P(bx,z1-0.05,mid-30),op.P(bx,z0+0.05,mid-30)]
        st.poly(bal,W2,True,occ=True)
        for k in range(1,8): st.line(*quadpt(bal,0,k/8),*quadpt(bal,1,k/8),W4)
        shade(st,[quadpt(bal,0,1),quadpt(bal,1,1),quadpt(bal,1,1.12),quadpt(bal,0,1.12)],deep=True)
        sash(st,q(X0,4.7,4.85,mid+60,G-120),2,3,0.3,side="right",reveal=0.16)
        garage(q(X0,5.0,5.45,mid+120,G))
    elif kind=="garage":
        garage(q(X0,5.75,6.25,mid+120,G)); st.poly(q(X0,6.45,6.7,mid+140,G),W2,True)
        for zc in (5.9,6.3,6.7): sash(st,q(X0,zc-0.08,zc+0.08,eave+80,mid-60),2,2,0.0,side="right",reveal=0.16)
        for zc in (5.8,6.2,6.6):                                                  # pot plants on the garage roof
            p=op.P(X0,zc,eave); s_=60/zc
            st.poly([(p[0]-s_*0.5,p[1]),(p[0]+s_*0.5,p[1]),(p[0]+s_*0.4,p[1]-s_*0.5),(p[0]-s_*0.4,p[1]-s_*0.5)],W4,True)
            st.curve(f"M{p[0]-s_*0.6} {p[1]-s_*0.5}Q{p[0]} {p[1]-s_*1.6} {p[0]+s_*0.6} {p[1]-s_*0.5}",W4)
    else:
        n_=max(2,int((z1-z0)*1.5))
        for k in range(n_):
            zc=z0+(z1-z0)*(k+0.5)/n_
            st.poly(q(X0,zc-0.08,zc+0.08,eave+80,mid-60),W4,True); st.poly(q(X0,zc-0.1,zc+0.1,mid+100,G),W4,True)
    st.line(*op.P(X0,z0,eave),*op.P(X0,z0,G),W2)                                   # party wall

# ======================================================== bench and pots in front of the white house, a bike
st.layer("props")
def pot(z,x,size):
    b=op.P(x,z,G); s_=size/z
    pq=[(b[0]-s_*0.55,b[1]-s_),(b[0]+s_*0.55,b[1]-s_),(b[0]+s_*0.42,b[1]),(b[0]-s_*0.42,b[1])]
    st.poly(pq,W2,True,occ=True); st.line(pq[0][0],pq[0][1]+s_*0.14,pq[1][0],pq[1][1]+s_*0.14,W4)
    shade(st,[mix(pq[0],pq[1],0.62),pq[1],pq[2],mix(pq[3],pq[2],0.62)])
    lib.leafy(st.d,*st.T(b[0],b[1]-s_*1.7),s_*0.75*st.S,s_*0.7*st.S,seed=int(z*10))
pot(1.9,-800,150); pot(2.35,-820,120)
b0=op.P(-760,2.16,G); b1=op.P(-760,2.5,G); s_=1/2.3
for p in (b0,b1): st.line(p[0],p[1],p[0],p[1]-120*s_,W2)
seat=[(b0[0],b0[1]-120*s_),(b1[0],b1[1]-120*s_),(b1[0]+14*s_,b1[1]-134*s_),(b0[0]+14*s_,b0[1]-134*s_)]
st.poly(seat,W2,True,occ=True)
for k in range(1,4): st.line(*quadpt(seat,0,k/4),*quadpt(seat,1,k/4),W4)
back=[(b0[0]+16*s_,b0[1]-160*s_),(b1[0]+16*s_,b1[1]-160*s_),(b1[0]+16*s_,b1[1]-220*s_),(b0[0]+16*s_,b0[1]-220*s_)]
st.poly(back,W2,True)
for k in range(1,3): st.line(*quadpt(back,0,k/3),*quadpt(back,1,k/3),W4)
st.line(*seat[3],*back[3],W3); st.line(*seat[2],*back[2],W3)
st.layer("bike")
bp=op.P(-700,3.3,G); citybike(st,bp[0],bp[1],24,1)

# ======================================================== the yellow-brick house on the right
st.layer("right")
RZ0,RZ1=0.85,6.0
rf=[op.P(RIGHT,RZ0,-700),op.P(RIGHT,RZ1,-700),op.P(RIGHT,RZ1,G),op.P(RIGHT,RZ0,G)]
st.poly(rf,W2,True,occ=True)
PIERS=(1.42,1.7,2.05,2.5,3.1,3.9,5.0)
for zc in PIERS:                                                                # brick piers
    pier=q(RIGHT,zc,zc+0.04*zc,-180,G)
    st.poly(pier,W2 if zc<1.6 else W3,True)
    shade(st,[quadpt(pier,0,0),quadpt(pier,0.5,0),quadpt(pier,0.5,1),quadpt(pier,0,1)])
for a_,b_ in zip(PIERS,PIERS[1:]):
    za=a_+0.04*a_; zb=b_; zm=(za+zb)/2; dz=(zb-za)
    # arched opening on the ground floor, with a recessed door in shade
    op_=q(RIGHT,za+dz*0.12,zb-dz*0.12,60,G)
    tl,tr,br,bl=op_; m_=mix(tl,tr,0.5); rise=(bl[1]-tl[1])*0.16
    st.curve(f"M{bl[0]} {bl[1]}L{tl[0]} {tl[1]+rise}Q{tl[0]} {m_[1]-rise*0.2} {m_[0]} {m_[1]-rise*0.2}Q{tr[0]} {m_[1]-rise*0.2} {tr[0]} {tr[1]+rise}L{br[0]} {br[1]}",W2 if a_<2 else W3)
    shade(st,[quadpt(op_,0.75,0.15),quadpt(op_,1,0.15),quadpt(op_,1,1),quadpt(op_,0.75,1)])
    # a sash window on the upper floor
    sash(st,q(RIGHT,zm-dz*0.2,zm+dz*0.2,-560,-300),2,3,0.3,side="left",reveal=0.16)
st.line(*op.P(RIGHT,RZ0,-200),*op.P(RIGHT,RZ1,-200),W3); shade(st,q(RIGHT,RZ0,RZ1,-200,-178),deep=True)
st.line(*op.P(RIGHT,RZ0,-224),*op.P(RIGHT,RZ1,-224),W4)
bricks(st,q(RIGHT,RZ0,RZ1,-700,-230),20,24,lambda u,v: 0.55 if u<0.12 else 0.0,seed=6)
# a lantern on a bracket over the pavement
lp=op.P(RIGHT,1.6,-120); s_=1/1.6
st.curve(f"M{lp[0]} {lp[1]}Q{lp[0]-46*s_} {lp[1]-8*s_} {lp[0]-58*s_} {lp[1]+20*s_}",W3)
st.line(lp[0],lp[1]-14*s_,lp[0],lp[1]+14*s_,W3)
lt=[(lp[0]-74*s_,lp[1]+22*s_),(lp[0]-42*s_,lp[1]+22*s_),(lp[0]-46*s_,lp[1]+80*s_),(lp[0]-70*s_,lp[1]+80*s_)]
st.poly(lt,W2,True,occ=True); st.line(lp[0]-58*s_,lp[1]+22*s_,lp[0]-58*s_,lp[1]+80*s_,W4)
st.poly([(lp[0]-80*s_,lp[1]+22*s_),(lp[0]-36*s_,lp[1]+22*s_),(lp[0]-58*s_,lp[1]+4*s_)],W3,True)
shade(st,[(lp[0]-58*s_,lp[1]+22*s_),(lp[0]-42*s_,lp[1]+22*s_),(lp[0]-46*s_,lp[1]+80*s_),(lp[0]-58*s_,lp[1]+80*s_)])
save(st,"london")
