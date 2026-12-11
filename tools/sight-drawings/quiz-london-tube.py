from lib import *
# Reference photo: File:Why London Underground is nicknamed The Tube.jpg by SPSmiler (Public domain), https://commons.wikimedia.org/wiki/File:Why_London_Underground_is_nicknamed_The_Tube.jpg
# Quiz picture for london-q07 (Story 5.2, D1/D3). A Northern line tube train coming head-on out of a round
# brick tunnel portal: the train's round-topped cab fills the circular tunnel almost to the brick ring, which
# is why the Underground is called "the Tube". Traced from the photo (1280x960, drawn at 0.625): the brick
# headwall with a ring of radial bricks round the portal, a second tunnel mouth half seen on the left, a cable
# tray and two risers, the track with running rails, centre and outer conductor rails and sleepers in one-point
# perspective, ballast in front. Lettering, numbers, signs, the driver, the notice on the relay box and most of
# the clutter on the right are left out. The red body is a light even hatch, the grey cab front a denser one.
# Light from the upper left: 45-degree hatching, denser in deeper shade; the tunnel interior is crosshatched dark.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
K=0.625                                   # photo px -> canvas px; all coordinates below are photo px
def pts_path(ps,w=W2):
    """Relative path data (smaller file); texture lines (W4) are rounded to half pixels."""
    q=(lambda v:round(v*2)/2) if w==W4 else (lambda v:round(v,1))
    px,py=q(ps[0][0]),q(ps[0][1]); out=f"M{f(px)} {f(py)}l"
    for x,y in ps[1:]:
        x,y=q(x),q(y); out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
    return out.rstrip().replace(" -","-")
d=D(); rg=random.Random(11)
sin,cos,rad=math.sin,math.cos,math.radians
def sp(ps,w=W2,close=False): d.path(pts_path(ps,w)+("Z" if close else ""),w)      # canvas coords
def pl(ps,w=W2,close=False): sp([(x*K,y*K) for x,y in ps],w,close)                # photo coords
def ln(x1,y1,x2,y2,w=W2): pl([(x1,y1),(x2,y2)],w)
def occ(ps): d.occ_poly([(x*K,y*K) for x,y in ps])
def arc(cx,cy,r,a0,a1,ry=None,n=None):
    """Points on a circle (degrees, 0 = right, 90 = up)."""
    ry=ry or r; n=n or max(3,int(abs(a1-a0)/3))
    return [(cx+r*cos(rad(a0+(a1-a0)*i/n)),cy-ry*sin(rad(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rrect(x0,y0,x1,y1,r,n=4):
    """Rounded rectangle as a point list."""
    ps=[]
    for cx,cy,a in ((x1-r,y0+r,90),(x0+r,y0+r,180),(x0+r,y1-r,270),(x1-r,y1-r,360)):
        ps+=arc(cx,cy,r,a-90 if a!=90 else 0,a,n=n)
    return ps
def hat(clip,x0,y0,x1,y1,gap=4,ang=45,w=W4,minlen=1.5):
    """Hatching in canvas px (gap, angle) over a photo-px box; clip(x,y) takes photo px."""
    X0,Y0,X1,Y1=x0*K,y0*K,x1*K,y1*K; a=rad(ang); ux,uy=cos(a),-sin(a); nx,ny=-uy,ux
    cs=[X*nx+Y*ny for X in (X0,X1) for Y in (Y0,Y1)]; ts=[X*ux+Y*uy for X in (X0,X1) for Y in (Y0,Y1)]
    c=min(cs)+gap*0.5; back=False
    while c<max(cs):
        seg=[]; t=min(ts); out=[]
        while t<=max(ts)+1:
            X,Y=c*nx+t*ux,c*ny+t*uy
            if X0<=X<=X1 and Y0<=Y<=Y1 and clip(X/K,Y/K): seg.append((X,Y))
            else:
                if len(seg)>1 and math.dist(seg[0],seg[-1])>=minlen: out.append([seg[0],seg[-1]])
                seg=[]
            t+=0.8
        if len(seg)>1 and math.dist(seg[0],seg[-1])>=minlen: out.append([seg[0],seg[-1]])
        if back: out=[o[::-1] for o in out[::-1]]     # every other line runs backwards: shorter moves in the file
        for o in out: sp(o,w)
        c+=gap; back=not back
def inpoly(poly):
    def f_(x,y):
        c=False; n=len(poly)
        for i in range(n):
            x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1+1e-9)+x1: c=not c
        return c
    return f_

# ---------------------------------------------------------------- key geometry (photo px)
GY=748                    # foot of the headwall / tunnel floor
TX,TY,RI,RO=652,530,265,300          # main tunnel: centre, inner radius, outer edge of the brick ring
RM=(RI+RO)/2                          # joint between the two header courses of the ring
LX,LY,LRI,LRO=-196,540,331,366       # second tunnel, half seen at the left
CX=662                                # centre line of the train front
XL,XR,TT=458,866,287                  # train sides, top of the cab
RB=627                                # bottom of the red body
YS=420                                # the round top runs into the straight sides here
def cab_top(x):
    """Upper outline of the cab: a superellipse (flat crown, full shoulders) that follows the tunnel ring."""
    u=min(1,abs(x-CX)/((XR-XL)/2)); return YS-(YS-TT)*(1-u**2.4)**(1/2.4)
def in_tunnel(x,y): return (x-TX)**2+(y-TY)**2<RI*RI and y<GY
def in_ltunnel(x,y): return (x-LX)**2+(y-LY)**2<LRI*LRI and y<GY
# perspective of the track: vanishing point, eye height 2.2 m, focal length in px
VX,VY,EH,FL=450,370,2.2,2535
def pj(X,Yh,Dz): return (VX+FL*X/Dz, VY+FL*(EH-Yh)/Dz)

# ================================================================ back: headwall, tunnels, cables
d.layer='back'
# coping band along the top of the wall
ln(0,22,1280,22,W3); ln(0,42,1280,42,W2)
for x in range(90,1280,170): ln(x,22,x,42,W4)
hat(lambda x,y:True,0,42,1280,51,gap=3,ang=45)            # thin shadow under the coping
# the right-hand part of the wall stands forward (its edge shows above and below the riser)
ln(1062,51,1062,150,W3)
# the main tunnel: dark interior
AI=math.degrees(math.asin((GY-TY)/RI))      # angle below the horizontal where the opening meets the floor
AO=math.degrees(math.asin((GY-TY)/RO))
B0,B1=-36,216                                # the radial bricks run between these angles
pl(arc(TX,TY,RI,-AI,180+AI,n=130),W1)
pl(arc(TX,TY,RO,-AO,180+AO,n=130),W2)
pl(arc(TX,TY,RM,B0,B1,n=110),W4)
a=B0+1.0
while a<B1:                                                # radial header bricks, two courses, staggered
    for r0,r1,off in ((RI,RM,0),(RM,RO,1.6)):
        aa=a+off
        if B0<aa<B1: ln(TX+r0*cos(rad(aa)),TY-r0*sin(rad(aa)),TX+r1*cos(rad(aa)),TY-r1*sin(rad(aa)),W4)
    a+=3.2
for aa in (B0,B1): ln(TX+RI*cos(rad(aa)),TY-RI*sin(rad(aa)),TX+RO*cos(rad(aa)),TY-RO*sin(rad(aa)),W3)
# below the bricks the ring is a concrete footing; a sloping plinth spreads it to the ground
for sg,aa in ((-1,B1),(1,B0)):
    x0,y0=TX+RO*cos(rad(aa)),TY-RO*sin(rad(aa)); pl([(x0,y0),(x0+sg*34,GY)],W2)
def ring_shade(x,y):
    r=math.hypot(x-TX,y-TY); a=math.degrees(math.atan2(TY-y,x-TX))
    return RI<r<RO and y<GY and (a<40 and a>-90)
hat(ring_shade,TX,TY-RO,TX+RO+40,GY,gap=4.5,ang=45)        # the ring turns away from the light on the right
hat(lambda x,y: y>TY-RO*sin(rad(B1)) and math.hypot(x-TX,y-TY)>RI and x<TX and x>TX+RO*cos(rad(B1))-34*(y-(TY-RO*sin(rad(B1))))/(GY-(TY-RO*sin(rad(B1)))),
    TX-RO-40,TY,TX,GY,gap=6,ang=45)
hat(lambda x,y: y>TY-RO*sin(rad(B0)) and math.hypot(x-TX,y-TY)>RI and x>TX and x<TX+RO*cos(rad(B0))+34*(y-(TY-RO*sin(rad(B0))))/(GY-(TY-RO*sin(rad(B0)))),
    TX,TY,TX+RO+40,GY,gap=3.2,ang=45)
# tunnel darkness: three-way crosshatch, the train hides most of it
hat(in_tunnel,TX-RI,TY-RI,TX+RI,GY,gap=2.8,ang=45)
hat(in_tunnel,TX-RI,TY-RI,TX+RI,GY,gap=2.8,ang=135)
def lining(x,y):              # the lining just inside the mouth on the right catches a little light
    a=math.degrees(math.atan2(TY-y,x-TX)); return -60<a<35 and math.hypot(x-TX,y-TY)>RI-38
hat(lambda x,y:in_tunnel(x,y) and not lining(x,y),TX-RI,TY-RI,TX+RI,GY,gap=4,ang=0)
# the second tunnel at the left, quieter: ring and darkness only
pl(arc(LX,LY,LRI,-39,54,n=50),W1)
pl(arc(LX,LY,LRO,-34,58,n=50),W2)
a=-24
while a<58:
    ln(LX+LRI*cos(rad(a)),LY-LRI*sin(rad(a)),LX+LRO*cos(rad(a)),LY-LRO*sin(rad(a)),W4); a+=3.4
hat(in_ltunnel,0,LY-LRI,LX+LRI,GY,gap=3.6,ang=45)         # lighter than the main tunnel, so it stays behind
hat(in_ltunnel,0,LY-LRI,LX+LRI,GY,gap=5.5,ang=135)

# fixtures first (the brick and the weathering keep clear of them)
TR0,TR1=352,1040                       # cable ladder along the wall above the tunnel
TF,TB,TC=226,238,184                   # its front rail (top, bottom) and the top of the cable bundle
LAD=(234,286)                          # the vertical ladder down the pier to the relay box
BOX=(202,344,664,736)                  # relay box front: x0, x1, top, bottom
def wall_free(x,y):
    if y<56 or y>GY-4: return False
    if (x-TX)**2+(y-TY)**2<(RO+5)**2: return False
    if (x-LX)**2+(y-LY)**2<(LRO+5)**2: return False
    if 112<y<TB+6 and LAD[0]-8<x<TR1+12: return False      # hangers, cable ladder
    if LAD[0]-8<x<LAD[1]+8 and 160<y<664: return False     # vertical ladder
    if 1030<x<1068 and 150<y<525: return False              # right riser
    if BOX[0]-4<x<BOX[1]+26 and BOX[2]-20<y<GY: return False
    if 988<x<1024 and 470<y<GY: return False               # post
    if 1056<x<1068 and y<150: return False                 # edge of the forward wall
    return 0<x<1280
# brickwork: continuous courses that grow out of the ring, the second ring, the corners and the edges,
# and thin out (with ragged, broken ends) toward the open, lit middle of the wall
def field(x,y):
    r=math.hypot(x-TX,y-TY)-RO; rl=math.hypot(x-LX,y-LY)-LRO
    v=max(math.exp(-max(0,r)/70)*(1.0 if y>TY-RO*0.6 else 0.75), math.exp(-max(0,rl)/60)*0.8,
          math.exp(-(1280-x)/90)*0.9, math.exp(-math.hypot(x,y-56)/140)*0.85, math.exp(-abs(x-1062)/50)*0.6*(y<150 or y>520),
          math.exp(-(GY-y)/45)*0.7, math.exp(-(y-TB)/40)*0.6*(LAD[0]<x<TR1 and y>TB))
    return v
CH,BL=14,44
prev=[]
for k,yc in enumerate(range(56+CH,GY,CH)):
    ph=[rg.uniform(0,6.3) for _ in range(3)]
    def nz(x): return 0.14*sin(x/45+ph[0])+0.07*sin(x/19+ph[1])+0.03*sin(x/6+ph[2])   # smooth: long runs, ragged ends
    run=[]; x=0.0; runs=[]
    while x<=1280:
        ok=wall_free(x,yc) and field(x,yc)+nz(x)>0.6
        if ok: run.append(x)
        if (not ok or x>=1280) and run:
            if run[-1]-run[0]>=8: ln(run[0],yc,run[-1],yc,W4); runs.append((run[0],run[-1]))
            run=[]
        x+=4
    off=(k%2)*BL/2; xk=off
    while xk<1280:                     # perpends only between two drawn courses, well inside both
        inside=lambda rs:any(r0+6<xk<r1-6 for r0,r1 in rs)
        if k>0 and inside(runs) and inside(prev) and field(xk,yc)>0.55 and wall_free(xk,yc-CH/2): ln(xk,yc-CH,xk,yc,W4)
        xk+=BL
    prev=runs
# weathering: soot and rain streaks as light vertical hatching, under the ladder and down from the coping
def streaks(x0,x1,y0,ln_lo,ln_hi,gap=6.5,dens=0.7):
    x=x0
    while x<x1:
        if rg.random()<dens:
            L=rg.uniform(ln_lo,ln_hi); ys=[y0+t for t in range(0,int(L),3) if wall_free(x,y0+t)]
            if len(ys)>3: ln(x,ys[0],x,ys[-1],W4)
        x+=gap*rg.uniform(0.8,1.25)
streaks(TR0+6,TR1,TB+21,10,55,gap=7,dens=0.6)

# cable ladder above the tunnel, seen a little from below: front rail, the underside with its rungs
# running back to the wall, and a bundle of cables lying in it, tied at intervals
for y in (TF,TB): ln(TR0,y,TR1,y,W2 if y==TB else W3)
ln(TR0,TB+10,TR1,TB+10,W4)                              # back rail, where the ladder meets the wall
x=TR0+20
while x<TR1:
    sk=(x-VX)*0.03; ln(x,TB,x+sk,TB+10,W3); x+=34          # rungs, foreshortened toward the vanishing point
hat(lambda x,y:True,TR0,TB+1,TR1,TB+10,gap=3.2,ang=45)    # the underside is in shade
for j,y in enumerate((TC,TC+10,TC+20,TC+30)):           # cables: bundle bulging above the front rail
    ps=[]; x=TR0-24
    while x<=TR1+6: ps.append((x,y+2*sin((x+j*40)/60))); x+=24
    pl(ps,W3 if j==0 else W4)
for x in range(TR0+40,TR1,110): pl([(x,TC-2),(x+3,TF)],W3)                   # ties round the bundle
hat(lambda x,y:True,TR0,TC+24,TR1,TF,gap=4,ang=45)       # the underside of the bundle turns from the light
hat(lambda x,y:True,TR0+4,TB+11,TR1+6,TB+20,gap=3,ang=45)   # the ladder's shadow on the wall
hx=list(range(345,1096,77))
for x0,x1 in zip(hx,hx[1:]): pl([(x0,131),((x0+x1)/2,135),(x1,131)],W4)     # clipped cable, sagging between hangers
for x in hx: ln(x,123,x,132,W3)
# the bundle turns down at the left into a vertical cable ladder on the pier, down to the relay box
xa,xb=LAD
for j in range(4):                                       # cables bending round the corner into the ladder
    xj=244+j*11; R=TR0+4-xj
    pl(arc(TR0+4,TC+j*10+R,R,90,180,n=8)+[(xj,BOX[2]-14)],W3 if j==0 else W4)
for x in (xa,xb): ln(x,262,x,BOX[2]-14,W2 if x==xa else W3)
for y in range(290,BOX[2]-14,46): ln(xa,y,xb,y,W3)
hat(lambda x,y:x>xb-10,xb-12,262,xb,BOX[2]-14,gap=3,ang=45)   # shade on the right edge of the bundle
# right riser down the forward wall
pl([(TR1-5,TF),(1050,TF+2),(1058,TF+12),(1058,515)],W2); pl([(TR1-5,TB),(1044,TB+2),(1046,TB+8),(1046,515)],W3)
for y in range(270,510,34): ln(1046,y,1058,y,W3)
# relay box (its notice left out): front, top seen from above, right side in shade
bx0,bx1,by0,by1=BOX; dx,dy=14,-12
pl([(bx0,by0),(bx1,by0),(bx1,by1),(bx0,by1)],W2,True)
pl([(bx0,by0),(bx0+dx,by0+dy),(bx1+dx,by0+dy),(bx1,by0)],W2)
pl([(bx1+dx,by0+dy),(bx1+dx,by1+dy+2),(bx1,by1)],W2)
hat(inpoly([(bx1,by0),(bx1+dx,by0+dy),(bx1+dx,by1+dy+2),(bx1,by1)]),bx1,by0+dy,bx1+dx,by1,gap=2.8,ang=45)
ln(bx0+6,by0+10,bx1-6,by0+10,W4); ln(bx1-24,by0+26,bx1-24,by0+44,W3)   # lid seam, handle
hat(inpoly([(bx0,by1),(bx1,by1),(bx1+dx,by1+dy+2),(bx1+dx+18,by1+8),(bx0+8,by1+10)]),bx0,by1-12,bx1+dx+20,by1+12,gap=3,ang=45)

# ground: the wall foot with a soft shadow along it
ln(0,GY,TX-RI*0.78,GY,W2); ln(TX+RI*0.8,GY,1280,GY,W2)
def foot_shade(x,y):
    return GY<y<GY+7+3*sin(x/23) and not (TX-RI*0.8<x<TX+RI*0.82) and not (BOX[0]<x<BOX[1]+40)
hat(foot_shade,0,GY,1280,GY+12,gap=3.4,ang=45)
# the wooden post with the cables from the tunnel clipped to it and led down into the ground
d.new_layer('fixtures')
# a cable trough runs from the relay box out across the ballast, parallel to the track
TX0,TX1,TH=-1.45,-1.17,0.12
tt=[pj(TX0,TH,8.2),pj(TX1,TH,8.2),pj(TX1,TH,15.05),pj(TX0,TH,15.05)]
pl(tt,W3,True)
side=[pj(TX1,TH,8.2),pj(TX1,0,8.2),pj(TX1,0,15.05),pj(TX1,TH,15.05)]
pl(side[:3],W3)
hat(inpoly(side),side[2][0]-5,side[3][1],side[0][0]+5,side[1][1],gap=3,ang=45)
Dz=9.0
while Dz<15:                                              # lid joints
    pl([pj(TX0,TH,Dz),pj(TX1,TH,Dz),pj(TX1,0,Dz)],W4); Dz+=1.6
occ(tt+[side[1],side[2]])
trough_poly=[tt[0],tt[1],side[1],side[2],tt[2],tt[3]]

post=[(996,478),(1016,476),(1016,GY),(996,GY)]
occ(post[:2]+[(1016,GY-5),(996,GY-5)]); pl(post,W2,True)
hat(inpoly([(1008,478),(1016,476),(1016,GY),(1008,GY)]),1000,470,1020,GY,gap=3,ang=45)
d.new_layer('cables')
cab=[]
for k in range(2):
    c=[(918+k*6,472+k*9)]
    for t in range(1,9): c.append((918+k*6+(986-k*4-918-k*6)*t/8, 472+k*9+(540-472-k*9)*t/8+9*sin(math.pi*t/8)))
    c+=[(986-k*4,GY)]; cab.append(c); pl(c,W3)
occ(cab[0]+cab[1][::-1])
ln(984,532,1000,532,W3); ln(984,640,1000,640,W3)          # cable clips on the post
for k,(x,a) in enumerate(((1020,0.4),(1027,-0.1),(1032,0.6),(990,-0.5),(1038,0.2))):   # a tuft of weeds at its foot
    h=rg.uniform(14,26); pl([(x,GY+1),(x+a*h*0.6,GY-h*0.6),(x+a*h,GY-h)],W4)

# ================================================================ track
d.new_layer('track')
def rail_pts(X,Yh,D0,D1): return [pj(X,Yh,D0),pj(X,Yh,D1)]
DN,DF=8.4,17.6                                            # near and far ends of the drawn track (m)
# sleepers: top faces between and a little beyond the running rails, every 0.65 m
Dz=DN+0.1; sleepers=[]
while Dz<15.0:
    t=[pj(0.2,0.07,Dz),pj(2.3,0.07,Dz),pj(2.3,0.07,Dz+0.26),pj(0.2,0.07,Dz+0.26)]
    g=[pj(2.3,0,Dz),pj(0.2,0,Dz)]
    pl(t,W3,True); pl([t[1],g[0],g[1],t[0]],W3)
    if Dz<13: hat(inpoly([t[0],t[1],g[0],g[1]]),t[0][0]-2,t[0][1],t[1][0]+2,g[0][1]+1,gap=3.2,ang=45,w=W4)
    occ(t+[g[0],g[1]]); sleepers.append(t+[g[0],g[1]])
    Dz+=0.68
# ballast: sparse little stones, more of them along the track bed and toward the viewer
for Dz in [DN+0.1+0.68*k+0.26 for k in range(10)]:         # gravel showing between the sleepers
    for j in range(int(20*10/Dz)):
        x,y=pj(rg.uniform(0.25,2.25),0.05,Dz+rg.uniform(0.04,0.38))
        if all(not inpoly(q)(x,y) for q in sleepers): pl([(x,y),(x+0.6,y)],W3)
def stone(x,y,s):
    if rg.random()<0.92: pl([(x,y),(x+0.6,y)],W3)                 # a dot of stipple
    else:                                                          # a small stone
        a=rg.uniform(0,6.3); pl([(x+s*cos(a+i*1.25)*(1 if i%2 else 0.7),y+s*0.6*sin(a+i*1.25)) for i in range(5)],W4,True)
def on_bed(x,y):
    Dz=FL*EH/max(1,y-VY); X=(x-VX)*Dz/FL; return -0.1<X<2.7
for i in range(1300):
    x=rg.uniform(0,1280); y=GY+4+(960-GY-4)*rg.random()**0.7
    keep=(0.8 if on_bed(x,y) else 0.22)*(0.3+0.9*(y-GY)/212)
    if rg.random()>keep or any(inpoly(q)(x,y) for q in sleepers+[trough_poly]): continue
    stone(x,y,2+3*(y-GY)/212)

# ================================================================ rails
d.new_layer('rails')
def rail(X,top=0.16,hw=0.035,w=W2):
    """Rail head (two top edges) and its web toward the camera, from the near edge into the tunnel."""
    a=rail_pts(X-hw,top,DN,DF); b=rail_pts(X+hw,top,DN,DF); c=rail_pts(X-hw*0.6,0.03,DN,DF)
    pl(a,w); pl(b,W3); pl(c,W4)
    occ([a[0],a[1],b[1],b[0]]); occ([a[0],a[1],c[1],c[0]])
rail(0.546); rail(1.965)
rail(1.255,top=0.2,hw=0.04)                               # centre (negative) conductor rail
rail(2.37,top=0.22,hw=0.04)                               # outer (positive) conductor rail
for Dz in (9.2,12.0,14.8):                                # its insulator pots
    a,b=pj(2.33,0.2,Dz),pj(2.41,0.2,Dz); c,e=pj(2.33,0.05,Dz),pj(2.41,0.05,Dz)
    pl([a,c,e,b],W3)

# ================================================================ the train
d.new_layer('train')
top=[(x,cab_top(x)) for x in [CX+(XR-XL)/2*math.copysign(abs(i/40)**0.6,i) for i in range(-40,41)]]
body=top+[(XR,YS),(XR+2,RB-6),(XR-4,RB),(XL+4,RB),(XL-2,RB-6),(XL,YS)]
occ(body+[(XR-22,RB),(XR-22,655),(XL+22,655),(XL+22,RB)])
occ([(CX+(x-CX)*1.025,450+(y-450)*1.03) for x,y in body[:-1]])   # a slightly wider halo round the cab: it stands clear of the dark
pl(body,W1,True)
# cab corners: the front face turns into the side 20 px in from the outline
CL,CR=XL+20,XR-20
def corner(sg):
    """Edge where the front face turns into the side: straight, then easing into the shoulder."""
    xc=CX+sg*(CX-XL-20); xe=CX+sg*(CX-XL-4); y0=398; ye=cab_top(xe)+1
    return [(xc,RB),(xc,y0)]+[((1-t)**2*xc+2*t*(1-t)*xc+t*t*xe,(1-t)**2*y0+2*t*(1-t)*(cab_top(xc)+4)+t*t*ye) for t in (0.2,0.4,0.6,0.8,1)]
CLp,CRp=corner(-1),corner(1); pl(CLp,W3); pl(CRp,W3)
side_l=inpoly(CLp+[(XL-5,YS-60),(XL-5,RB)]); side_r=inpoly(CRp+[(XR+5,YS-60),(XR+5,RB)])
YG=528                                                     # grey above, red below
ln(XL,YG,XR,YG,W2)
# destination display (blank)
dd=[(CX-60,294),(CX+60,294),(CX+60,326),(CX-60,326)]
pl(dd,W3,True)
# windows: rounded corners, the outer top corner follows the roof curve
def window(sg,ins=0):
    """Cab window: square to the door, its outer top corner rounded with the roof."""
    xi,xo=CX+sg*(66+ins),CX+sg*(178-ins); y0,y1=346+ins,488-ins; R=36-ins; r=12-ins*0.6
    ps=[(xi,y1-r),(xi,y0+r)]
    ps+=[(xi+sg*r-sg*r*cos(rad(a)),y0+r-r*sin(rad(a))) for a in range(15,90,15)]
    ps+=[(xo-sg*R+sg*R*cos(rad(a)),y0+R-R*sin(rad(a))) for a in range(90,-1,-10)]
    ps+=[(xo,y1-r)]+[(xo-sg*r+sg*r*cos(rad(a)),y1-r+r*sin(rad(a))) for a in range(15,90,15)]
    ps+=[(xi+sg*r-sg*r*cos(rad(a)),y1-r+r*sin(rad(a))) for a in range(90,-1,-15)]
    return ps
wins=[window(-1),window(1)]
for sg,w_ in zip((-1,1),wins):
    pl(w_,W2,True); pl(window(sg,5),W4,True)

# door with its window and handle
door=[(CX-56,328),(CX+56,328),(CX+56,RB),(CX-56,RB)]
pl(door[:1]+door[3:]+[],W2); ln(CX-56,328,CX+56,328,W2); ln(CX+56,328,CX+56,RB,W2)
dw=rrect(CX-38,340,CX+38,462,5); pl(dw,W2,True)
ln(CX+34,470,CX+34,492,W3)
# wipers
for sg in (-1,1):
    ln(CX+sg*126,338,CX+sg*74,412,W3); ln(CX+sg*74,412,CX+sg*68,422,W3)
# headlight clusters, grilles, small cover
for sg in (-1,1):
    x0,x1=sorted((CX+sg*80,CX+sg*168))
    pl(rrect(x0,533,x1,571,12),W2,True)
    lx=CX+sg*146; pl(arc(lx,552,11,0,360,n=24),W2)
    pl(arc(lx,552,5,0,360,n=12),W4)
    sx0,sx1=sorted((CX+sg*106,CX+sg*128)); pl([(sx0,542),(sx1,542),(sx1,562),(sx0,562)],W3,True)
    gx=CX+sg*146; pl(arc(gx,595,19,0,360,ry=11,n=24),W3)
    for yy in (590,595,600): ln(gx-14,yy,gx+14,yy,W4)
    bx0,bx1=sorted((CX+sg*82,CX+sg*112)); pl([(bx0,581),(bx1,581),(bx1,607),(bx0,607)],W3,True)
# anticlimber / skirt and the centre grille
sk=[(XL+22,RB),(XR-22,RB),(XR-22,652),(XL+22,652)]
pl(sk,W2,True)
pl([(CX-50,622),(CX+50,622),(CX+50,650),(CX-50,650)],W2,True)
for yy in range(627,650,5): ln(CX-46,yy,CX+46,yy,W4)
# coupler box below
cb=[(CX-69,658),(CX+68,658),(CX+68,700),(CX-69,700)]
occ(cb); pl(cb,W2,True)
ln(CX-20,668,CX+20,668,W3)
for xx in (CX-24,CX,CX+24): pl(arc(xx,686,6,0,360,n=12),W3)

# --- tone: grey front (denser), red body (light, even), shade on the right
inbody=inpoly(body)
def in_wins(x,y): return any(inpoly(w_)(x,y) for w_ in wins) or inpoly(dw)(x,y) or inpoly(dd)(x,y)
def glint(x,y): return x<CX+40 and y<cab_top(x)+9 and y<YS+40 and x>XL+3    # light along the roof, left of centre
grey=lambda x,y: inbody(x,y) and y<YG and not in_wins(x,y) and not (CX-56<x<CX+56 and y>328) and not glint(x,y) and not side_l(x,y) and not side_r(x,y)
grey_door=lambda x,y: CX-56<x<CX+56 and 328<y<YG and not inpoly(dw)(x,y)
hat(lambda x,y:grey(x,y) or grey_door(x,y),XL,TT,XR,YG,gap=3.7,ang=45)
hat(lambda x,y:(grey(x,y) or grey_door(x,y)) and x>CX+115,XL,TT,XR,YG,gap=4.4,ang=135)
def red(x,y):
    if not inbody(x,y) or y<=YG+1 or y>RB: return False
    if 533<y<571 and (CX+80<abs(x-CX)+CX<CX+168): return False
    if 581<y<607 and (CX+82<abs(x-CX)+CX<CX+112): return False
    if ((abs(x-CX)-146)/19)**2+((y-595)/11)**2<1.1: return False
    return True
hat(red,XL,YG,XR,RB,gap=7.5,ang=45)
hat(lambda x,y:red(x,y) and x>CR,XL,YG,XR,RB,gap=4,ang=135)
# red cab corners above the grey line; the right one is turned from the light
hat(lambda x,y:inbody(x,y) and (side_l(x,y) or side_r(x,y)) and y<YG,XL,TT,XR,YG,gap=7.5,ang=45)
hat(lambda x,y:inbody(x,y) and side_r(x,y) and y<YG,XL,TT,XR,YG,gap=4,ang=135)
hat(lambda x,y:inpoly(dd)(x,y),CX-60,294,CX+60,326,gap=2.6,ang=45)
hat(lambda x,y:inpoly(sk)(x,y) and not (CX-50<x<CX+50 and y>621),XL,RB,XR,652,gap=2.8,ang=45)
# glass: a couple of reflections, lit from the upper left
for w_ in wins+[dw]:
    xs=[p[0] for p in w_]; x0=min(xs)
    ln(x0+18,470,x0+52,372,W4); ln(x0+30,475,x0+62,384,W4)
# light catches the top of the cab on the left
pl([(x,cab_top(x)+10) for x in range(XL+8,CX+44,12)],W4)

# smaller file: each subpath starts with a move relative to where the previous one ended
import re
def rel_moves(pieces):
    out=[]; cx_=cy_=None
    for pc in pieces:
        m=re.match(r"M(-?[\d.]+) (-?[\d.]+)(l[-\d. ]*Z?)$",pc)
        if not m: out.append(pc); cx_=None; continue     # arcs and absolute paths stay as they are
        x,y=float(m.group(1)),float(m.group(2)); rest=m.group(3)
        if cx_ is None: out.append(pc)
        else: out.append(f"m{f(x-cx_)} {f(y-cy_)}".replace(" -","-")+rest)
        nums=[float(v) for v in re.findall(r"-?[\d.]+",rest)]
        if rest.endswith("Z"): cx_,cy_=x,y
        else: cx_,cy_=x+sum(nums[0::2]),y+sum(nums[1::2])
        cx_,cy_=round(cx_,2),round(cy_,2)
    return out
for L in d.layers.values():
    for w_ in L: L[w_]=rel_moves(L[w_])
save(d,"london-tube",QUIZ)
