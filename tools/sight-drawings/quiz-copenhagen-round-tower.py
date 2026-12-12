from lib import *
# Reference photo: File:Kopenhagen (DK), Runder Turm -- 2017 -- 1614.jpg by Dietmar Rabich (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Kopenhagen_(DK),_Runder_Turm_--_2017_--_1614.jpg
# Quiz picture for copenhagen-q10 (Story 5.2, D1/D3). The Round Tower (1642) standing free against the sky, seen
# from street level and less steeply than the photo so the whole tower fits, at close to its real height-to-
# diameter ratio: a brick cylinder divided into tall recessed bays that end in a frieze of small round arches,
# paired arched windows in deep stepped recesses set in a rising spiral (they follow the ramp inside), iron wall
# anchors, a stone string course, scroll corbels under the eave and the iron railing of the roof platform with
# the observatory dome behind it. The neighbouring buildings, the gilded rebus (text) and people are left out.
# Every mark on the tower is placed in cylinder coordinates (angle, height) and projected, so courses, sills
# and arches curve with the wall. Light from the upper left: 45-degree hatching on the right, denser in shade.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
def pts_path(ps,w=W2):
    """Relative path data (smaller file); texture lines (W4) are rounded to half pixels."""
    q=(lambda v:round(v*2)/2) if w==W4 else (lambda v:round(v,1))
    px,py=q(ps[0][0]),q(ps[0][1]); out=f"M{f(px)} {f(py)}l"
    for x,y in ps[1:]:
        x,y=q(x),q(y); out+=f"{f(x-px)} {f(y-py)} "; px,py=x,y
    return out.rstrip().replace(" -","-")
class DR(D):
    def line(s,x1,y1,x2,y2,w=W2): s.path(pts_path([(x1,y1),(x2,y2)],w),w)
d=DR(); rg=random.Random(7)
PI=math.pi; sin,cos=math.sin,math.cos
cx=400; GY=586          # tower axis, ground line
R0,RT=128,116           # radius at the foot and at the cornice (slight convergence, seen from below)
YT=452                  # height of the brick body (to the string course), in px above ground
YEYE=26                 # eye height: courses above it bow upward, more the higher they are
def Rr(Y): return R0-(R0-RT)*max(0,min(Y,YT+80))/YT
def ee(Y): return 0.2*(Y-YEYE)/(YT-YEYE)
def P(th,Y,dr=0):
    R=Rr(Y)+dr; return (cx+R*sin(th), GY-Y-R*ee(Y)*cos(th))
def ring(Y,th0=-PI/2,th1=PI/2,dr=0,w=W2,n=None):
    n=n or max(2,int(abs(th1-th0)*28)); d.path(pts_path([P(th0+(th1-th0)*i/n,Y,dr) for i in range(n+1)],w),w)
def vert(th,Y0,Y1,w=W3,dr=0): d.path(pts_path([P(th,Y0,dr),P(th,(Y0+Y1)/2,dr),P(th,Y1,dr)],w),w)
# local coordinates on the wall: u = arc length (px) from the angle thc, v = height (px)
def Lp(thc,u,v,dr=0): return P(thc+u/R0,v,dr)
def lpath(thc,uv,w,dr=0,close=False): d.path(pts_path([Lp(thc,u,v,dr) for u,v in uv],w)+("Z" if close else ""),w)
def arch_uv(u0,u1,vb,vs,n=10):
    """Round-headed outline: up the left jamb from vb to the springing vs, over a half circle, down."""
    r=(u1-u0)/2; c=(u0+u1)/2
    return [(u0,vb),(u0,vs)]+[(c-r*cos(PI*i/n),vs+r*sin(PI*i/n)) for i in range(1,n)]+[(u1,vs),(u1,vb)]
def in_arch(u,v,u0,u1,vb,vs):
    r=(u1-u0)/2; c=(u0+u1)/2
    if not (u0<u<u1 and v>vb): return False
    return v<=vs or (u-c)**2+(v-vs)**2<r*r
def lhatch(thc,clip,u0,u1,v0,v1,gap=3,w=W4,ang=45,dr=0):
    """45-degree hatching laid out on the wall (local u,v) and projected; clip(u,v) keeps the inside."""
    a=math.radians(ang); dx,dy=cos(a),sin(a); Lk=(u1-u0)+(v1-v0); k=-Lk
    while k<Lk:
        seg=[]; t=0
        while t<2*Lk+2:
            u,v=u0+k+dx*t,v0+dy*t
            if u0<=u<=u1 and v0<=v<=v1 and clip(u,v): seg.append((u,v))
            elif len(seg)>1: lpath(thc,[seg[0],seg[-1]],w,dr); seg=[]
            else: seg=[]
            t+=0.8
        if len(seg)>1: lpath(thc,[seg[0],seg[-1]],w,dr)
        k+=gap
keep=[]   # (thc, u0, u1, v0, v1): wall areas the brick texture leaves alone

# ---------------------------------------------------------------- back: sky
d.layer='back'
d.cloud(70,110,1.1); d.cloud(590,74,0.9); d.cloud(640,300,0.7)
d.bird(612,160); d.bird(640,146,0.8); d.bird(180,200,0.7); d.bird(150,214,0.55)

# ---------------------------------------------------------------- the tower
d.new_layer('tower')
top_y=GY-(YT+86)
side=lambda sg:[P(sg*PI/2,Y,dr) for Y,dr in ((0,4),(16,4),(17,0),(YT-1,0),(YT,2),(YT+5,2),(YT+21,15),(YT+48,13))]
d.occ_poly(side(-1)+[(cx-60,top_y-40),(cx+60,top_y-40)]+side(1)[::-1]+[P(t/10,0,4) for t in range(15,-16,-1)])
# bays: 8 tall recessed panels (33 degrees) between flat piers (12 degrees); the front panel sits just left of centre
PER=PI/4; PAN=math.radians(33); TH0=-0.16
PLINTH=16; SPRING=YT-34          # foot of the panels, springing of the arch frieze
panels=[TH0+k*PER for k in (-2,-1,0,1,2)]
pw=PAN*R0; g=5; aw=(pw-2*g)/3
for thc in panels:
    for side in (-1,1):          # panel edges (the piers' sides)
        th=thc+side*PAN/2
        if abs(th)<PI/2-0.03: vert(th,PLINTH,SPRING,W3 if abs(th)<1.2 else W4)
    if abs(thc)>PI/2+0.2: continue
    # arch frieze closing the panel: three round arches springing from small stone corbels
    for i in range(3):
        u0=-pw/2+i*(aw+g); uv=arch_uv(u0,u0+aw,SPRING,SPRING,8)[1:-1]
        if all(abs(thc+u/R0)<PI/2-0.02 for u,v in uv):
            lpath(thc,uv,W3)
            c=u0+aw/2; r=aw/2+3.5         # brick ring of the arch, with its voussoir joints
            lpath(thc,[(c-r*cos(PI*j/8),SPRING+r*sin(PI*j/8)) for j in range(9)],W4)
            for j in range(1,8,2): lpath(thc,[(c-(r-3.5)*cos(PI*j/8),SPRING+(r-3.5)*sin(PI*j/8)),(c-r*cos(PI*j/8),SPRING+r*sin(PI*j/8))],W4)
        if abs(thc)<1.25:   # shade in the top of each arch
            c=u0+aw/2; r=aw/2
            lhatch(thc,lambda u,v,c=c,r=r:(u-c)**2+(v-SPRING)**2<r*r and (u-c+2.5)**2+(v-SPRING+3)**2>r*r and v>SPRING,u0,u0+aw,SPRING,SPRING+r,gap=2.6)
        if i<2:
            cu=u0+aw
            if abs(thc+(cu+g/2)/R0)<PI/2-0.05:
                lpath(thc,[(cu-2,SPRING),(cu-2,SPRING-4),(cu+g+2,SPRING-4),(cu+g+2,SPRING)],W3)
    if abs(thc)<0.9:             # small window in the middle arch
        lpath(thc,arch_uv(-6,6,SPRING-8,SPRING+2,6),W3); lpath(thc,[(-8,SPRING-9),(8,SPRING-9)],W3,dr=1)
        lhatch(thc,lambda u,v:in_arch(u,v,-6,6,SPRING-8,SPRING+2),-6,6,SPRING-8,SPRING+8,gap=2)
    keep.append((thc,-pw/2,pw/2,SPRING-14,YT+30))
# the piers cast a narrow shadow onto the recessed panel to their right: a fine second line beside the edge
for thc in panels:
    th=thc-PAN/2+3.5/R0
    if -PI/2<th<1.2: vert(th,PLINTH,SPRING-3,W4)

# window recesses: two arched lights in a stepped, round-arched niche on a stone sill
def recess(thc,vb):
    if abs(thc)>1.32: return
    sh=abs(thc)>1.0
    lpath(thc,[(-31,vb),(31,vb)],W2,dr=2); lpath(thc,[(-31,vb-4),(31,vb-4)],W3,dr=2)       # sill
    lpath(thc,[(-31,vb),(-31,vb-4)],W3,dr=2); lpath(thc,[(31,vb),(31,vb-4)],W3,dr=2)
    lpath(thc,[(-27,vb-7),(33,vb-7)],W4); lpath(thc,[(31,vb-4),(33,vb-7)],W4)                   # its shadow line
    lpath(thc,arch_uv(-27,27,vb,vb+26,12),W2)                                                  # outer order
    lpath(thc,arch_uv(-23,23,vb,vb+26,12),W3)
    lpath(thc,arch_uv(-19.5,19.5,vb,vb+26,10),W3)                                              # inner order
    for i in range(1,8):                                                                       # voussoirs
        a=PI*i/8; lpath(thc,[(-23*cos(a),vb+26+23*sin(a)),(-27*cos(a),vb+26+27*sin(a))],W4)
    # shadow inside the niche: the left jamb and the soffit of the arch shade its back
    lhatch(thc,lambda u,v:in_arch(u,v,-19.5,19.5,vb,vb+26) and not in_arch(u-4,v+4,-19.5,19.5,vb,vb+26)
           and not any(in_arch(u,v,c-6.5,c+6.5,vb+3,vb+19) for c in (-8.5,8.5)),-19.5,19.5,vb,vb+46,gap=3)
    for c in (-8.5,8.5):                                                                       # the two lights
        lpath(thc,arch_uv(c-6.5,c+6.5,vb+3,vb+19,8),W3)
        lhatch(thc,lambda u,v,c=c:in_arch(u,v,c-6.5,c+6.5,vb+3,vb+19),c-6.5,c+6.5,vb+3,vb+26,gap=2.7 if not sh else 2.2)
    lpath(thc,arch_uv(-4.5,4.5,vb+30,vb+31,6)[1:-1]+[(-4.5,vb+31)],W4)                        # blind lunette
    lhatch(thc,lambda u,v:in_arch(u,v,-4.5,4.5,vb+30,vb+31),-4.5,4.5,vb+30,vb+36,gap=2)
    keep.append((thc,-32,32,vb-9,vb+55))
ST=76                                     # one turn of the ramp: one window per bay and storey
rows={-2:[126,202,278],-1:[103,179,255,331],0:[80,156,232,308],1:[42,118,194,270,346],2:[72,148,224,300]}
for k,vbs in rows.items():
    for vb in vbs: recess(TH0+k*PER,vb)
# the entrance at the foot of the front bay: a round-arched door in a sandstone surround
DT=TH0
lpath(DT,arch_uv(-20,20,PLINTH,48,12),W2); lpath(DT,arch_uv(-15,15,PLINTH,48,10),W2)
for i in range(1,10):
    a=PI*i/10; lpath(DT,[(-15*cos(a),48+15*sin(a)),(-20*cos(a),48+20*sin(a))],W4)
lpath(DT,[(0,PLINTH),(0,48)],W3)
lhatch(DT,lambda u,v:in_arch(u,v,-15,15,PLINTH,48),-15,15,PLINTH,64,gap=2.6)
lpath(DT,[(-26,PLINTH),(26,PLINTH)],W2,dr=4)
keep.append((DT,-22,22,0,72))
# iron wall anchors on the piers and at the panel sides, in staggered rows
for thc in panels:
    for j,vb in enumerate(range(70,SPRING-20,64)):
        th=thc+PAN/2+PER*0.135+(0.03 if j%2 else -0.03)
        if abs(th)<1.35:
            lpath(th,[(0,vb),(0,vb+24)],W3,dr=1); lpath(th,[(-2,vb+12),(2,vb+12)],W4,dr=1)
# brick courses: short projected runs, grouped in patches, more of them toward the shade
def free(th,Y):
    for thc,u0,u1,v0,v1 in keep:
        u=(th-thc)*R0
        if u0-2<u<u1+2 and v0<Y<v1: return False
    return True
BL=11; CH=4.6                         # brick length and course height (px)
for _ in range(62):
    th=rg.uniform(-1.4,1.15); Y=rg.uniform(PLINTH+6,SPRING-20)
    if th<-0.45 and rg.random()<0.3 or th>0.98: continue        # the lit side keeps fewer
    n=rg.randint(3,6); half=rg.uniform(14,30)
    for j in range(n):
        Yj=Y+j*CH; hw=half*(1-abs(j-(n-1)/2)/n)+rg.uniform(-3,3)
        t0=th-hw/R0; t1=th+hw/R0
        if t1-t0<5/R0 or not all(free(t,Yj) and free(t,Yj+CH) for t in (t0,t1,(t0+t1)/2)): continue
        ring(Yj,t0,t1,0,W4,n=2)
        tk=th+((j%2)*BL/2-BL*2)/R0
        while tk<t1-2/R0:
            if tk>t0+2/R0 and rg.random()<0.3: d.line(*P(tk,Yj),*P(tk,Yj+CH),W4)
            tk+=BL/R0
# shading of the cylinder: 45-degree hatching in screen space, denser where the wall turns from the light
def theta_of(x,y):
    Y=GY-y; R=Rr(Y)
    s=(x-cx)/R
    if abs(s)>=1: return None
    th=math.asin(s); Y=GY-y-R*ee(Y)*cos(th)
    return th if Y>0 else None
def bodyclip(t0,t1=9):
    def c(x,y):
        th=theta_of(x,y)
        if th is None or not (t0<th<t1): return False
        return P(th,YT)[1]+2<y<P(th,0)[1]-1
    return c
xr=cx+R0
d.hatch(cx+R0*0.3,GY-YT-40,xr,GY,gap=8,w=W4,clip=bodyclip(0.38))
d.hatch(cx+R0*0.66,GY-YT-40,xr,GY,gap=8,w=W4,clip=lambda x,y:bodyclip(0.8)(x+4,y+4) and bodyclip(0.8)(x,y))
d.hatch(cx+R0*0.9,GY-YT-40,xr,GY,gap=5,w=W4,angle=135,clip=bodyclip(1.18))
d.hatch(cx-R0,GY-YT-40,cx-R0*0.93,GY,gap=6,w=W4,clip=lambda x,y:(lambda th:th is not None and th<-1.36)(theta_of(x,y)) and bodyclip(-9)(x,y))
# long broken courses: they bow with the wall and give the cylinder its curve
for Y in range(PLINTH+14,SPRING-10,17):
    th=-1.5+rg.uniform(0,0.2)
    while th<1.45:
        ln=rg.uniform(10,26)/R0; gp=rg.uniform(16,44)/R0*(1.2 if th<-0.4 else 1.0)
        for j in range(2):          # courses come in pairs, a brick's height apart, so they read as brickwork
            o=(j*rg.uniform(-4,4))/R0
            if all(free(t,Y+j*CH) for t in (th+o,th+o+ln/2,th+o+ln)): ring(Y+j*CH,th+o,th+o+ln,0,W4,n=2)
        th+=ln+gp
# the eave's shadow on the top of the wall
d.hatch(cx-R0,GY-YT-40,xr,GY-YT+40,gap=4,w=W4,clip=lambda x,y:(lambda th:th is not None and P(th,YT)[1]<y<P(th,YT-9)[1])(theta_of(x,y)))
# outline and plinth
for s in (-1,1): d.path(pts_path([P(s*PI/2,Y) for Y in (PLINTH,YT/2,YT)]),W1)
for s in (-1,1): d.path(pts_path([P(s*PI/2,0,4),P(s*PI/2,PLINTH,4)]),W1)
ring(PLINTH,dr=4,w=W2); ring(PLINTH-3,dr=4,w=W4); ring(PLINTH,w=W3)
# string course, corbels, the projecting eave and the railing of the platform
ring(YT,w=W2,dr=2); ring(YT+5,w=W2,dr=2)
for s in (-1,1): d.path(pts_path([P(s*PI/2,YT,2),P(s*PI/2,YT+5,2)]),W2)
CB=YT+5; CT=YT+21; ED=14
corb=[k*0.26 for k in range(-6,7)]
for th in corb:                       # stone corbels: a block over a scroll
    if abs(th)>1.5: continue
    lpath(th,[(-6,CT),(-6,CT-6),(6,CT-6),(6,CT)],W3,dr=4)                       # block
    lpath(th,[(-5,CT-6),(-4.5,CB+7),(-2.5,CB+3.5),(0,CB+2.5),(2.5,CB+3.5),(4.5,CB+7),(5,CT-6)],W3,dr=4)  # scroll
    lpath(th,[(1.9*cos(PI*i/4),CB+6.4+1.9*sin(PI*i/4)) for i in range(9)],W4,dr=4)            # its curl
    if th>0.2: lhatch(th,lambda u,v:True,2,6,CB+3,CT,gap=2.2,dr=4)
# the soffit between the corbels, in deep shade
for th0,th1 in zip(corb,corb[1:]):
    a=max(th0+6.5/R0,-1.5); b=min(th1-6.5/R0,1.5)
    if b<=a: continue
    poly=[P(a+(b-a)*i/4,CB) for i in range(5)]+[P(b-(b-a)*i/4,CT,ED) for i in range(5)]
    hatch_poly(d,poly,gap=2.9 if (a+b)/2<0.6 else 2.3)
ring(CT,dr=ED,w=W1); ring(CT+7,dr=ED,w=W2)
for s in (-1,1): d.path(pts_path([P(s*PI/2,CB,2),P(s*PI/2,CT,ED),P(s*PI/2,CT+7,ED)]),W1)
# observatory behind the railing: a round drum with a ribbed dome
RB=CT+7; RTp=RB+20; RD=ED-2
OR=44; OB=RB+40; OC=GY-OB-RT*ee(OB)*0.2
DB=P(-0.35,RB,RD)[1]-2           # the drum's foot stays hidden behind the railing
d.line(cx-OR,OC,cx-OR,DB,W2); d.line(cx+OR,OC,cx+OR,DB,W2)
d.path(f"M{f(cx-OR-3)} {f(OC)}Q{cx} {f(OC+12)} {f(cx+OR+3)} {f(OC)}",W2)
d.path(f"M{f(cx-OR-3)} {f(OC)}C{f(cx-OR)} {f(OC-40)} {f(cx+OR)} {f(OC-40)} {f(cx+OR+3)} {f(OC)}",W1)
for k in (-2,-1,1,2): d.path(f"M{f(cx+k*OR*0.42)} {f(OC+4)}Q{f(cx+k*OR*0.36)} {f(OC-24)} {f(cx+k*3)} {f(OC-30)}",W4)
d.rect(cx-6,OC-37,12,7,W3); d.line(cx,OC-37,cx,OC-46,W3)
hatch_poly(d,[(cx+OR*0.5,DB),(cx+OR*0.5,OC+6),(cx+OR+3,OC),(cx+OR,DB)],gap=3)
hatch_poly(d,[(cx+OR*0.35,OC+5),(cx+OR*0.4,OC-20),(cx+OR*0.2,OC-29),(cx+OR*0.7,OC-22),(cx+OR+3,OC)],gap=3.5)
# railing: posts, a middle rail and a lattice of crosses and rings
d.new_layer('rail')
d.occ_poly([P(-PI/2+PI*i/20,RB,RD) for i in range(21)]+[P(PI/2-PI*i/20,RTp,RD) for i in range(21)])
ring(RTp,dr=RD,w=W2); ring(RB+10,dr=RD,w=W4)
posts=[-PI/2+PI*i/30 for i in range(31)]
for i,th in enumerate(posts):
    d.line(*P(th,RB,RD),*P(th,RTp,RD),W3 if i%3==0 else W4)
    if i<30 and 0<i:
        tm=th+PI/60
        if abs(tm)<1.4:
            a,b=P(th,RB+1,RD),P(th+PI/30,RTp-1,RD); c_,e_=P(th,RTp-1,RD),P(th+PI/30,RB+1,RD)
            d.line(*a,*b,W4); d.line(*c_,*e_,W4)
for s in (-1,1): d.line(*P(s*PI/2,RB,RD),*P(s*PI/2,RTp,RD),W2)
# ---------------------------------------------------------------- street in front
d.new_layer('street'); d.occ_poly([(0,GY+1),(800,GY+1),(800,600),(0,600)])
d.line(0,GY,800,GY,W1)
for y,gp in ((GY+6,0),(GY+14,1)):
    d.line(0,y,800,y,W4)
    for x in range(int(-10+gp*14),800,28): d.line(x,y-(6 if not gp else 8)+1,x+(x-cx)*0.03,y,W4)
hatch_poly(d,[(cx+R0-12,GY+1),(cx+R0+70,GY+1),(cx+R0+52,GY+10),(cx+R0-12,GY+10)],gap=4)
save(d,"copenhagen-round-tower",QUIZ)
