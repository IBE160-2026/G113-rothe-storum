# Reference photo: File:Humpback Whale underwater shot.jpg by NOAA Photo Library (public domain, PD-USGov-NOAA), https://commons.wikimedia.org/wiki/File:Humpback_Whale_underwater_shot.jpg
# Drawing licence: CC0
# Quiz picture for sydney-q14 (Story 5.2, D1/D3). A humpback whale seen from the side under water, rising a little to the right.
# The body, the head and the long pectoral fin are traced from the photo (photo x,y -> 0.62x-8, 0.62y+140), zoomed out so
# the whole whale fits. The tail stock leaves the photo on the right, so it is shortened a little and the flukes are added
# after the species' usual shape: a broad horizontal blade seen slightly from above, pointed swept-back tips, a notch in the
# middle and a scalloped trailing edge.
# Humpback marks: the pectoral fin a third of the body long, in front of the body, with knobs on its leading edge; a few
# knobs (tubercles) on the head and chin; the throat grooves as fine lines along the underside; the small dorsal fin on its
# hump; the long mouth line. The dark back is 45-degree hatching, densest under the back line and fading down the flank into
# the pale belly; crosshatch only in a narrow band under the tail stock. The fin stays light.
# Under water: a gently wavy surface line with two faint undulations, and three sparse broken light rays from the upper left.
# Polish (Christian): tapering throat grooves, a few tiny barnacle rings (chin, a head knob, fin tip), light hatching on the underside half of the fin.
from lib import *
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
def T(x,y): return (0.62*x-8, 0.62*y+140)
def TP(pts): return [T(p[0],p[1])+tuple(p[2:]) for p in pts]

# ---------- spline helpers (as in quiz-tokyo-tanuki.py) ----------
def _cr(pts, closed):
    """Catmull-Rom spline as cubic Bezier segments. A point (x,y,1) is a sharp corner."""
    P=[(p[0],p[1]) for p in pts]; C=[len(p)>2 for p in pts]; n=len(P); segs=[]
    for i in (range(n) if closed else range(n-1)):
        i0,i2,i3=(i-1)%n,(i+1)%n,(i+2)%n
        if not closed: i0=max(i-1,0); i3=min(i+2,n-1)
        p0,p1,p2,p3=P[i0],P[i],P[i2],P[i3]
        t1=(0,0) if C[i] else ((p2[0]-p0[0])/6,(p2[1]-p0[1])/6)
        t2=(0,0) if C[i2] else ((p3[0]-p1[0])/6,(p3[1]-p1[1])/6)
        segs.append((p1,(p1[0]+t1[0],p1[1]+t1[1]),(p2[0]-t2[0],p2[1]-t2[1]),p2))
    return segs
def curve(pts, w=W2, closed=False):
    s=_cr(pts,closed); g=lambda v: f"{v:.0f}"
    out=f"M{g(s[0][0][0])} {g(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{g(b[0])} {g(b[1])} {g(c[0])} {g(c[1])} {g(e[0])} {g(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=True, k=6):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(pts[-1][:2])
    return out
def occ(p): d.occlude("M"+"L".join(f"{x:.0f} {y:.0f}" for x,y in p[::2])+"Z")
def bbox(p, m=1): xs=[q[0] for q in p]; ys=[q[1] for q in p]; return (min(xs)-m,min(ys)-m,max(xs)+m,max(ys)+m)
def thatch(clip, tone, box, gap=4.0, ang=45, w=W4, seed=1):
    """Tonal hatching: parallel lines `gap` apart; tone(x,y) picks how many show (>=0.5 every 4th, >=1 every 2nd, >=2 all)."""
    r=random.Random(seed); a=math.radians(ang); ux,uy=math.cos(a),-math.sin(a); nx,ny=-uy,ux
    x0,y0,x1,y1=box; cor=((x0,y0),(x1,y0),(x0,y1),(x1,y1))
    cs=[x*nx+y*ny for x,y in cor]; ts=[x*ux+y*uy for x,y in cor]
    c=min(cs)+gap*0.5; i=0; out=[]
    while c<max(cs):
        need=(0.5 if i%4==0 else 1 if i%2==0 else 2)+r.uniform(-0.25,0.25); t=min(ts); seg=None; last=None
        while t<=max(ts)+1.5:
            x=c*nx+t*ux; y=c*ny+t*uy
            if x0<=x<=x1 and y0<=y<=y1 and clip(x,y) and tone(x,y)>=need:
                if seg is None: seg=(x,y)
                last=(x,y)
            elif seg is not None:
                if math.dist(seg,last)>3: out.append(f"M{seg[0]:.0f} {seg[1]:.0f}l{round(last[0])-round(seg[0])} {round(last[1])-round(seg[1])}")
                seg=None
            t+=1.5
        c+=gap; i+=1
    if out: d.path("".join(out),w)
def yat(poly, x, top=True):
    """The y of an open polyline (sorted by x) at x."""
    for (ax,ay),(bx,by) in zip(poly,poly[1:]):
        if min(ax,bx)<=x<=max(ax,bx) and ax!=bx: return ay+(by-ay)*(x-ax)/(bx-ax)
    return poly[0][1] if x<poly[0][0] else poly[-1][1]

def wavy(x0, x1, y, amp, wl, phase, w):
    pts=[(x,y+amp*math.sin((x-phase)/wl*2*math.pi)) for x in range(int(x0),int(x1)+1,6)]
    d.path("M"+"L".join(f"{x:.0f} {y_:.1f}" for x,y_ in pts),w)

# ================= back: the surface seen from below, light rays =================
d.layer='back'
wavy(-5,805,62,4,120,0,W2)                                       # the surface
wavy(40,360,47,3,120,30,W4); wavy(450,770,47,3,120,30,W4)       # two faint undulations above it
wavy(170,620,34,2.5,120,60,W4)
# three single light rays, converging a little toward the upper left, broken and fading downward
SX,SY=-420,-700
for x0 in (130,340,560):
    vx,vy=x0-SX,66-SY; L=math.hypot(vx,vy); ux,uy=vx/L,vy/L; t=8; out=[]
    for seg,gap_ in ((120,9),(85,13),(60,18),(40,24),(24,30),(12,0)):
        if 66+uy*(t+seg)>470: break
        out.append(f"M{x0+ux*t:.0f} {66+uy*t:.0f}l{ux*seg:.0f} {uy*seg:.0f}"); t+=seg+gap_
    d.path("".join(out),W4)

# ================= the whale body =================
d.new_layer('body')
TOP=[(113,378),(116,362),(130,350),(160,340),(197,328),(230,316),(263,305),(313,294),(380,282),(450,264),(520,242),
     (600,214),(660,190),(686,172),(712,150),(742,124,1),(744,136),(752,148,1),(778,140),(800,130),(822,124),(846,114),
     (872,110),(900,112),(935,128),(975,146),(1020,162),(1062,176)]
BOT=[(1062,210),(1020,207),(975,208),(930,224),(885,262),(838,310),(790,352),(740,392),(680,425),(600,446),(520,454),
     (440,458),(380,462),(313,458),(247,446),(180,426),(140,410),(120,396)]
BODY=TP(TOP+BOT)
curve(BODY,W2,True); bp=dense(BODY); occ(bp)
curve(TP(BOT[3:9]),W1)                                         # heavier line along the shaded belly
topl=sorted(dense(TP(TOP[:15]),False)+dense(TP(TOP[18:]),False)); botl=sorted(dense(TP(BOT),False))
EYE=T(314,386)
HEAD_BARN=[(121,384,1.9),(127,386,1.5),(122,388,1.2),(180,345,1.8),(186,347,1.4)]   # barnacles: chin tip, a head knob
MOUTH=TP([(116,378),(150,377),(200,373),(245,371),(272,376),(292,390)])
MOUTH_L=sorted(dense(MOUTH,False))
X=lambda px: T(px,0)[0]
def vpos(x,y):
    t=yat(topl,x); b=yat(botl,x); return (y-t)/max(8,b-t)
def body_tone(x,y):
    v=vpos(x,y)
    if math.dist((x,y),EYE)<7: return 0
    if any(math.dist((x,y),T(px,py))<5 for px,py,_ in HEAD_BARN): return 0
    if x<X(300) and y>yat(MOUTH_L,x)+2: return 0.0 if y>yat(MOUTH_L,x)+9 else 1.1   # lower jaw / throat
    if v<0.04 and x<X(330): return 0.7                            # a thin lit edge on top of the head
    tail=max(0,min(1,(x-X(700))/150))
    if v>0.58: return 0                                           # the pale belly
    return 0.3+2.5*(1-v/0.58)+0.4*tail                             # densest under the back line, fading down the flank
def deep(x,y):
    """A narrow band of crosshatch: behind the root of the fin and under the tail stock."""
    v=vpos(x,y)
    if x>X(900) and 0.62<v<0.95: return 2.2
    return 0
thatch(inside(bp),body_tone,bbox(bp),gap=3.6,seed=5)
thatch(inside(bp),deep,bbox(bp),gap=4.5,ang=-45,seed=6)
curve(MOUTH,W2)
d.path("M{:.0f} {:.0f}q4 3 9 1".format(*T(118,392)),W3)          # the chin
ex,ey=EYE                                                        # a small eye just behind the corner of the mouth
d.path(f"M{ex-4:.0f} {ey:.0f}q4 -3 8 0q-4 3 -8 0",W3); d.circle(ex+0.5,ey,1.2,W3)
d.path(f"M{ex-5:.0f} {ey-5:.0f}q5 -3 10 0",W4)
# tubercles: a few knobs on the outline of the rostrum, along the upper lip and on the chin
topd=dense(TP(TOP[:12]),False,k=10)
def on_top(px):
    x=X(px); i=min(range(len(topd)-1),key=lambda j: abs(topd[j][0]-x)); (ax,ay),(bx,by)=topd[i],topd[i+1]
    L=math.hypot(bx-ax,by-ay) or 1; return (ax,ay),((bx-ax)/L,(by-ay)/L)
for px,r_ in ((127,3.8),(152,4.6),(182,4.2),(214,3.4)):
    (x,y),(ux,uy)=on_top(px); nx,ny=uy,-ux
    d.path(f"M{x-ux*r_:.0f} {y-uy*r_:.0f}Q{x+nx*r_*1.5:.0f} {y+ny*r_*1.5:.0f} {x+ux*r_:.0f} {y+uy*r_:.0f}",W2)
for px,py in ((150,367),(190,363),(228,362),(128,389)):
    x,y=T(px,py); d.path(f"M{x-3.5:.0f} {y+1:.0f}q3.5 -6 7 0",W3); d.path(f"M{x-2:.0f} {y+3:.0f}q2 1.2 4 0",W4)
for px in (790,815,840,866,892):                                 # the knobbly ridge behind the dorsal fin
    x,y=T(px,yat(sorted(p[:2] for p in TOP[18:]),px)); d.path(f"M{x-4:.0f} {y+1:.0f}q4 -5 8 0",W3)
for k in range(1,6):                  # throat grooves: back along the underside to just behind the fin root, tapering out
    end=478-k*9; pts=[]
    for px in range(128+k*6,end+1,6):
        f_=1 if px<end-70 else 0.45+0.55*(end-px)/70             # the grooves close up toward the belly line at the end
        x=X(px); pts.append((x,yat(botl,x)-k*4.4*f_))
    main,tail_=pts[:-5],pts[-6:]
    d.path("M"+"L".join(f"{x:.0f} {y:.1f}" for x,y in main),W4)
    d.path("M{:.0f} {:.1f}L{:.0f} {:.1f}M{:.0f} {:.1f}L{:.0f} {:.1f}".format(*tail_[0],*tail_[2],*tail_[3],*tail_[4]),W4)   # broken end

# ================= flukes: a broad horizontal blade seen slightly from above =================
# drawn straight in canvas coordinates: the far lobe reaches up and back, partly hidden behind the nearer, bigger lobe
DY=30
def C(pts): return [(p[0],p[1]+DY)+tuple(p[2:]) for p in pts]
def scallop(seg, n, amp, clip):
    """A trailing edge with n small scallops bulging out of the blade."""
    lo=dense(seg,False,k=12); out=f"M{lo[0][0]:.0f} {lo[0][1]:.0f}"; st=(len(lo)-1)/n
    for i in range(1,n+1):
        A_=lo[round((i-1)*st)]; B_=lo[round(i*st)]; mx,my=(A_[0]+B_[0])/2,(A_[1]+B_[1])/2
        dx,dy=B_[0]-A_[0],B_[1]-A_[1]; L_=math.hypot(dx,dy) or 1; nx,ny=-dy/L_,dx/L_
        if clip(mx+nx*3,my+ny*3): nx,ny=-nx,-ny
        out+=f"Q{mx+nx*amp:.1f} {my+ny*amp:.1f} {B_[0]:.0f} {B_[1]:.0f}"
    d.path(out,W2)
d.new_layer('fluke_far')
FAR_LEAD=C([(632,221),(648,212),(668,202),(694,195),(722,191),(750,190,1)])
FAR_TRAIL=C([(750,190,1),(736,197),(722,206),(710,218),(700,233,1)])
farp=dense(FAR_LEAD+FAR_TRAIL[1:]+C([(680,228),(650,226)]),True)
occ([q for q in farp if q[0]>636]); fclip_far=inside(farp)
curve(FAR_LEAD,W2); scallop(FAR_TRAIL,5,2.0,fclip_far)
thatch(fclip_far,lambda x,y: 1.4,bbox(farp),gap=4,seed=3)
d.new_layer('fluke_near')
MID=C([(632,222),(656,226),(682,230),(700,233,1)])                # the near lobe's upper edge, over the far lobe
NEAR_TRAIL=C([(700,233,1),(716,240),(732,249),(752,258),(778,266,1)])
NEAR_LEAD=C([(778,266,1),(754,274),(722,276),(690,270),(662,258),(644,247),(632,240)])
nearp=dense(MID+NEAR_TRAIL[1:]+NEAR_LEAD[1:],True)
occ([q for q in nearp if q[0]>636]); fclip_near=inside(nearp)
curve(MID,W3); curve(NEAR_LEAD,W2); scallop(NEAR_TRAIL,6,2.0,fclip_near)
thatch(fclip_near,lambda x,y: 1.0 if x<690 else 0,bbox(nearp),gap=4,seed=4)

# ================= the near pectoral fin, in front of the body =================
d.new_layer('fin')
LEAD=[(412,459),(440,463),(462,472),(490,486),(528,504),(578,520),(610,530),(640,546),(690,557),(740,560),(775,552),
      (784,540,1)]
UPF=[(772,527),(745,518),(700,500),(645,476),(605,452),(565,438),(510,430),(462,428),(434,436),(418,448),(412,459)]
FIN=TP(LEAD+UPF[:-1])
fp=dense(FIN,True); occ(fp)
curve(TP(LEAD[-2:]+UPF),W2)                                        # rounded tip and the whole upper edge, across the body
# leading (lower) edge: knobs between the traced points, starting where the throat line meets the fin
lo=dense(TP(LEAD[:-1]),False,k=12); s=f"M{lo[0][0]:.0f} {lo[0][1]:.0f}"; step=9
r=random.Random(4)
for i in range(step,len(lo),step):
    a=lo[i-step]; b=lo[i]; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
    k_=0 if i<step*2 else 3.6+r.uniform(-0.6,0.6)
    s+=f"Q{mx+dy/L*k_:.0f} {my-dx/L*k_:.0f} {b[0]:.0f} {b[1]:.0f}"
s+="L{:.0f} {:.0f}".format(*T(*LEAD[-1][:2]))
d.path(s,W2)
upl=sorted(dense(TP(UPF[:-3]),False))
lowl=sorted(dense(TP(LEAD[:-1]),False))
FIN_BARN=[(728,551,2.0),(735,553,1.6),(731,546,1.3),(758,549,1.8),(763,545,1.3)]
def fin_tone(x,y):
    if any(math.dist((x,y),T(px,py))<5 for px,py,_ in FIN_BARN): return 0
    if x<X(470): return 1.3                                        # shade at the root
    u,l=yat(upl,x),yat(lowl,x); return 0.9 if (y-u)/max(4,l-u)>0.55 else 0   # the underside half, so it reads as a rounded wing
thatch(inside(fp),fin_tone,bbox(fp),gap=4,seed=8)
d.path("M{:.0f} {:.0f}L{:.0f} {:.0f}".format(*T(396,461),*T(414,459)),W2)   # closes the outline where the throat meets the fin
# barnacles: a few tiny rings in small clusters (chin tip, a head knob, the fin's leading edge near the tip)
def barnacles(pts):
    for px,py,rr in pts:
        x,y=T(px,py); d.circle(x,y,rr,W4)
d.layer='body'
barnacles(HEAD_BARN)
d.layer='fin'
barnacles(FIN_BARN)

save(d,"sydney-humpback-whale",QUIZ)
