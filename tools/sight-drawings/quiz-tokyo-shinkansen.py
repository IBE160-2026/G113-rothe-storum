from lib import *
# Reference photo: File:Shinkansen Zero 0系新幹線 (2144737199).jpg by Yamaguchi Yoshiaki (CC BY-SA 2.0), https://commons.wikimedia.org/wiki/File:Shinkansen_Zero_0%E7%B3%BB%E6%96%B0%E5%B9%B9%E7%B7%9A_(2144737199).jpg
# Quiz picture for tokyo-q07 (Story 5.2, D1/D3). The nose and first car of a 0-series shinkansen on its track.
# Traced from the photo (photo x,y -> 0.65x-70, 0.65y+128): the bulbous nose with its domed cap, the round headlight,
# the raised cab with its windscreens, and the side receding to the left toward one vanishing point (photo -700,270)
# so the roof, window band, stripe, skirt and rails all converge. The window band and the lower stripe are hatched
# (mid values) so the two-tone livery reads. Left out: the platform fence, station roof, people, plate number and
# lettering; instead the train stands on ballast, sleepers and rails (front bogie under the cab, wheels on the rail)
# with low hills and a few buildings far behind it.
# Light from the upper left: curved contour hatching under the nose and on the cap, 45-degree hatching in shade.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
rg=random.Random(5)
SC,OX,OY=0.65,-70,128
def T(x,y): return (OX+SC*x, OY+SC*y)
def q(v): return f"{v:.1f}".rstrip("0").rstrip(".")
class DR(D):
    def line(s,x1,y1,x2,y2,w=W2):
        r=(lambda v:round(v*2)/2) if w==W4 else (lambda v:round(v,1))
        a,b,c,e=r(x1),r(y1),r(x2),r(y2); s.path(f"M{q(a)} {q(b)}l{q(c-a)} {q(e-b)}".replace(" -","-"),w)
d=DR()

# ---------- geometry (photo coordinates) ----------
VX,VY=-700,270                      # vanishing point of the car side
def L(yref,xref=630):
    """Line through the vanishing point: returns y(x) for a line with height yref at xref."""
    return lambda x: VY+(yref-VY)*(x-VX)/(xref-VX)
def cr(pts,closed=False):
    """Catmull-Rom spline through photo points -> list of cubic segments. (x,y,1) is a sharp corner."""
    P=[(p[0],p[1]) for p in pts]; C=[len(p)>2 for p in pts]; n=len(P); segs=[]
    for i in (range(n) if closed else range(n-1)):
        i0,i2,i3=(i-1)%n,(i+1)%n,(i+2)%n
        if not closed: i0=max(i-1,0); i3=min(i+2,n-1)
        p0,p1,p2,p3=P[i0],P[i],P[i2],P[i3]
        t1=(0,0) if C[i] else ((p2[0]-p0[0])/6,(p2[1]-p0[1])/6)
        t2=(0,0) if C[i2] else ((p3[0]-p1[0])/6,(p3[1]-p1[1])/6)
        segs.append((p1,(p1[0]+t1[0],p1[1]+t1[1]),(p2[0]-t2[0],p2[1]-t2[1]),p2))
    return segs
def segpath(segs,closed=False):
    a=T(*segs[0][0]); out=f"M{q(a[0])} {q(a[1])}"
    for _,b,c,e in segs:
        b,c,e=T(*b),T(*c),T(*e); out+=f"C{q(b[0])} {q(b[1])} {q(c[0])} {q(c[1])} {q(e[0])} {q(e[1])}"
    return out+("Z" if closed else "")
def sample(segs,n=8):
    out=[]
    for p0,p1,p2,p3 in segs:
        for i in range(n):
            t=i/n; u=1-t
            out.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                        u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    out.append(segs[-1][3]); return out
def curve(pts,w=W2,closed=False): d.path(segpath(cr(pts,closed),closed),w)
def pl(pts,w=W2,close=False):
    """Polyline in relative coordinates (smaller file); texture lines are rounded to half pixels."""
    r=(lambda v:round(v*2)/2) if w==W4 else (lambda v:round(v,1))
    c=[(r(x),r(y)) for x,y in (T(*p) for p in pts)]
    out=f"M{q(c[0][0])} {q(c[0][1])}l"+" ".join(f"{q(b[0]-a[0])} {q(b[1]-a[1])}" for a,b in zip(c,c[1:]))
    d.path(out.replace(" -","-")+("Z" if close else ""),w)
def ln(x1,y1,x2,y2,w=W2): pl([(x1,y1),(x2,y2)],w)
def cpoly(pts): return [T(*p) for p in pts]          # photo polygon -> canvas polygon
def ell(cx,cy,rx,ry,a0=0,a1=2*math.pi,n=40):
    return [(cx+rx*math.cos(a0+(a1-a0)*i/n), cy+ry*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def hatchc(poly_photo,gap=4,w=W4,angle=45):
    hatch_poly(d,cpoly(poly_photo),gap=gap,w=w,angle=angle)

def runs(pts,keep,w=W4):
    """Draw only the parts of a photo polyline where keep(x,y) is true."""
    cur=[]
    for p in pts:
        if keep(*p): cur.append(p)
        else:
            if len(cur)>1: pl(cur,w)
            cur=[]
    if len(cur)>1: pl(cur,w)
def in_ell(cx,cy,rx,ry): return lambda x,y: ((x-cx)/rx)**2+((y-cy)/ry)**2<1

# key lines of the car side (photo y at x), all through the vanishing point
roofL=L(118); shoulderL=L(160); bandT=L(252); greenT=L(360); greenB=L(396); bodyB=L(468)
skirtB=L(508); railT=L(552); railB=L(559); sleepL=L(566); balT=L(574)
toeL=L(640); farR=L(522); farB=L(515)
XL,XR=-40,1400                           # off the frame on both sides
V2=(2320,270)                            # second vanishing point (across the track)
def across(x,f1,f2,w=0):
    """A sleeper edge: the line through V2 and the near-rail point at x, cut at two track lines (functions of x)."""
    px,py=x+w,railT(x+w); dx,dy=px-V2[0],py-V2[1]; out=[]
    for fn in (f1,f2):
        m=(fn(1000)-VY)/(1000-VX)
        t=(VY+m*(px-VX)-py)/(dy-m*dx); out.append((px+t*dx,py+t*dy))
    return out
def xs_depth(xa,xb,n):
    """n points equally spaced in depth along the car side (1/(x-VX) is linear)."""
    a=1/(xa-VX); b=1/(xb-VX); return [VX+1/(a+(b-a)*i/(n-1)) for i in range(n)]

# ================================================================ back: sky and distance
d.layer='back'
d.bird(380,96); d.bird(404,84,0.8); d.bird(250,150,0.6); d.bird(610,120,0.7); d.bird(632,110,0.55)
HZ=T(0,VY)[1]
d.path(f"M700 {q(HZ-6)}C730 {q(HZ-14)} 750 {q(HZ-22)} 772 {q(HZ-18)}S795 {q(HZ-8)} 805 {q(HZ-9)}",W4)   # low hills
for x0,wd,h in ((744,12,16),(758,9,26),(769,16,12)):
    d.rect(x0,HZ-h,wd,h,W4)
d.line(700,HZ,800,HZ,W4)

# ================================================================ ground: track bed beyond and in front of the train
d.new_layer('ground')
d.occ_poly([T(XL,VY+1),T(XR,VY+1),(800,600),(0,600)])
# far side of the track ahead of the nose: far rail and ballast edge
pl([(1150,farR(1150)),(XR,farR(XR))],W3); pl([(1150,farB(1150)),(XR,farB(XR))],W4)
# ballast top edge (beyond the sleeper ends) and the toe of the shoulder
pl([(XL,balT(XL)),(XR,balT(XR))],W3)
pl([(XL,toeL(XL)),(XR,toeL(XR))],W2)
# ballast stones on the shoulder: small angular outlines in rows that follow the perspective,
# set more sparsely and smaller toward the distance so the texture fades out to the left
for row in range(4):
    t=(row+0.6)/4.2
    for x in xs_depth(XL,XR,56):
        if rg.random()>0.15+0.6*(x-XL)/(XR-XL): continue
        sc=(x-VX)/1330; xx=x+rg.uniform(-10,10)*sc
        y=balT(xx)+(toeL(xx)-balT(xx))*t; r=rg.uniform(2.6,3.8)*sc
        pl([(xx-r,y),(xx-r*0.3,y-r*0.55),(xx+r*0.8,y-r*0.3),(xx+r,y+r*0.2),(xx,y+r*0.4)],W4,True)
# shade on the lower part of the shoulder (it turns away from the light)
hatchc([(XL,toeL(XL)-(toeL(XL)-balT(XL))*0.35),(XR,toeL(XR)-(toeL(XR)-balT(XR))*0.35),(XR,toeL(XR)),(XL,toeL(XL))],gap=5)
# grass along the toe of the embankment: short strokes, shorter and fewer into the distance
for x in xs_depth(XL,XR,90):
    sc=(x-VX)/1330; y=toeL(x)+2*sc
    if rg.random()<0.25+0.4*(XR-x)/(XR-XL): continue
    h=rg.uniform(7,13)*sc
    pl([(x,y),(x+rg.uniform(-2,3)*sc,y-h)],W4)
# the grass verge beyond the toe: rows of small tufts in perspective, thinning out into the distance
for yr in (668,705,752):
    gl=L(yr)
    for x in xs_depth(XL,XR,26):
        sc=(x-VX)/1330; xx=x+rg.uniform(-14,14)*sc
        if rg.random()<0.2+0.5*(XR-xx)/(XR-XL): continue
        y=gl(xx)
        if T(xx,y)[1]>598 or T(xx,y)[0]<-5: continue
        for k in (-1,0,1):
            pl([(xx+k*4*sc,y),(xx+k*7*sc,y-(9-abs(k)*3)*sc)],W4)
# sleepers ahead of the nose, between the rails (in the open)
for x in xs_depth(1190,XR+80,7):
    s=(x-VX)/1800
    for w in (0,16*s): pl(across(x,farB,sleepL,w),W4)

# ================================================================ under the car: deep shadow, bogie
d.new_layer('under')
FS=[(1188,551),(1194,566),(1180,584),(1130,594),(1060,594),(1000,skirtB(1000))]   # front skirt bottom
und=[(XL,skirtB(XL)),(1000,skirtB(1000))]+sample(cr(FS[::-1]),6)+[(1206,railT(1206)),(XL,railT(XL))]
d.occ_poly(cpoly(und))
hatchc(und,gap=2.6); hatchc(und,gap=4.5,angle=-45)
# cast shadow on the ballast ahead of the nose (light from the upper left): plain 45-degree hatching
hatchc([(1206,railT(1206)),(1290,railT(1290)),(1300,balT(1300)),(1214,balT(1214))],gap=3.4)
# front bogie: only the lower parts of the wheels and the axle boxes show below the skirt, in shade
d.new_layer('bogie')
for x in (640,905):
    sc=140*(x-VX)/1940; ry=0.46*sc; rx=ry*0.84; cy=railT(x)-ry
    a0=math.asin(max(-1,min(1,(skirtB(x)-cy)/ry)))
    arc=ell(x,cy,rx,ry,a0,math.pi-a0,n=24)
    d.occ_poly(cpoly(arc)); pl(arc,W2)
    rim=[p for p in ell(x,cy,rx*0.8,ry*0.8,0,math.pi,n=20) if p[1]>skirtB(p[0])+1]
    if len(rim)>1: pl(rim,W4)
    hatchc(arc,gap=3.4)                              # the wheel face, in shade
    bx=[(x-15*sc/100,skirtB(x)),(x-15*sc/100,cy+12*sc/100),(x+15*sc/100,cy+11*sc/100),(x+15*sc/100,skirtB(x))]
    if cy+12*sc/100>skirtB(x): d.occ_poly(cpoly(bx)); pl(bx,W3); hatchc(bx,gap=2.4)   # axle box
# ================================================================ near rail and sleeper ends
d.new_layer('rail')
rp=[(XL,railT(XL)-1),(XR,railT(XR)-1),(XR,sleepL(XR)),(XL,sleepL(XL))]
d.occ_poly(cpoly(rp))
pl([(XL,railT(XL)),(XR,railT(XR))],W2)
pl([(XL,railB(XL)),(XR,railB(XR))],W4)
pl([(XL,sleepL(XL)),(XR,sleepL(XR))],W3)
hatchc([(XL,railB(XL)+1),(XR,railB(XR)+1),(XR,sleepL(XR)),(XL,sleepL(XL))],gap=2.6)
for x in xs_depth(XL,XR,60):
    a,b=across(x,sleepL,balT); a2,b2=across(x,sleepL,balT,14*(x-VX)/1800)
    pl([a,b,b2,a2],W4)

# ================================================================ the car body and nose
d.new_layer('body')
xr=700
nose_top=[(xr,roofL(xr)),(820,100),(930,96),(992,106),(1035,128),(1058,165),(1068,205),
          (1130,226),(1180,262),(1214,312),(1234,372),(1241,432),(1236,492),(1218,530),(1188,551),(1150,557)]
bot_nose=[(1150,557),(1070,552),(1010,540),(960,bodyB(960))]
sil=[(XL,roofL(XL))]+sample(cr(nose_top),10)+sample(cr(bot_nose),6)+[(XL,bodyB(XL))]
# skirt: one band below the body side, running into the front skirt that follows the nose
sk=[(XL,bodyB(XL)),(960,bodyB(960))]+sample(cr(bot_nose[::-1]),6)+sample(cr(FS),6)+[(XL,skirtB(XL))]
d.occ_poly(cpoly(sil)); d.occ_poly(cpoly(sk))
pl([(XL,roofL(XL)),(xr,roofL(xr))],W1)
curve(nose_top,W1); curve(bot_nose,W1)
pl([(960,bodyB(960)),(XL,bodyB(XL))],W1)
curve(FS,W2); pl([(1000,skirtB(1000)),(XL,skirtB(XL))],W2)
hatchc([(XL,bodyB(XL)),(960,bodyB(960))]+sample(cr(bot_nose[::-1]),6)+[(1180,553)]+sample(cr(FS),6)+[(XL,skirtB(XL))],gap=4.2)
curve([(1176,562),(1120,574),(1050,574),(990,bodyB(990)+22)],W4)        # the skirt's curved edge under the nose
# ---------- roof
pl([(XL,shoulderL(XL)),(622,shoulderL(622))],W3)        # where the roof turns into the side
for x in xs_depth(-10,600,11):                            # roof vents: groups of slanted slots
    s=(x-VX)/1330
    for k in range(4):
        xx=x+k*9*s
        pl([(xx,roofL(xx)+(shoulderL(xx)-roofL(xx))*0.24),(xx+6*s,roofL(xx)+(shoulderL(xx)-roofL(xx))*0.48)],W3)
for x in xs_depth(-20,640,22):                            # soft highlight edge just under the crest
    pl([(x,roofL(x)+3.5),(x+14,roofL(x+14)+3.5)],W4)

# ---------- window band and lower stripe (hatched mid values)
band_end=[(600,bandT(600)),(645,258),(676,292),(689,345),(690,greenT(690),1)]
bandpoly=[(XL,bandT(XL))]+sample(cr(band_end),8)+[(690,greenT(690)),(XL,greenT(XL))]
wins=[]
for x in xs_depth(48,452,14):
    s=(x-VX)/1330
    if 150<x<180: continue
    wins.append((x,24*s,bandT(x)+12*s,greenT(x)-14*s))
def winpoly(x,ww,wt,wb,r=5):
    a=bandT(x+ww)-bandT(x); b=greenT(x+ww)-greenT(x)
    return [(x+r,wt),(x+ww-r,wt+a),(x+ww,wt+a+r),(x+ww,wb+b-r),(x+ww-r,wb+b),(x+r,wb),(x,wb-r),(x,wt+r)]
DOORS=((521,553),(574,606))
cw=[inside(cpoly(winpoly(*w))) for w in wins]+[inside(cpoly([(x0-2,200),(x1+2,200),(x1+2,480),(x0-2,480)])) for x0,x1 in DOORS]
cb=cpoly(bandpoly); ib=inside(cb)
d.hatch(0,min(p[1] for p in cb),800,max(p[1] for p in cb),gap=3.0,w=W4,clip=lambda x,y: ib(x,y) and not any(c(x,y) for c in cw))
curve(band_end,W3); pl([(XL,bandT(XL)),(600,bandT(600))],W3)
pl([(XL,greenT(XL)),(690,greenT(690))],W3)
for x,ww,wt,wb in wins:
    pl(winpoly(x,ww,wt,wb),W3,True)
    hatchc([(x+ww*0.35,wb),(x+ww,wb-ww*0.6),(x+ww,wb-ww*0.1)],gap=2.4)   # glass, darker in the lower corner
cg=cpoly([(XL,greenT(XL)),(690,greenT(690)),(691,greenB(691)-8),(684,greenB(684)),(XL,greenB(XL))]); ig=inside(cg)
d.hatch(0,min(p[1] for p in cg),800,max(p[1] for p in cg),gap=4.4,w=W4,clip=lambda x,y: ig(x,y) and not any(c(x,y) for c in cw[-2:]))
curve([(XL,greenB(XL),1),(670,greenB(670),1),(686,greenB(686)-2),(691,greenB(691)-10),(690,greenT(690),1)],W3)
# the lower body turns under (tumblehome): a narrow band of shade above the bottom edge
hatchc([(XL,bodyB(XL)-9),(960,bodyB(960)-13),(1000,bodyB(1000)-6),(1000,bodyB(1000)),(XL,bodyB(XL))],gap=5.5)

# doors behind the cab: two tall outlines with windows
for x0,x1 in DOORS:
    ytop=210; yb0=bodyB(x0)-5; yb1=bodyB(x1)-5
    pl([(x0,ytop+3),(x0,yb0),(x1,yb1),(x1,ytop+2)],W3)
    curve([(x0,ytop+3),(x0+3,ytop),(x1-3,ytop-1),(x1,ytop+2)],W3)
    pl([(x0+5,232),(x0+5,310),(x1-6,312),(x1-6,232)],W3,True)
    hatchc([(x1-14,312),(x1-6,300),(x1-6,262)],gap=2.4)
    ln(x1-8,385,x1-8,405,W3)                     # handle

# ---------- cab: side window, windscreens
pl([(630,165),(636,150),(742,143),(746,218),(632,220)],W2,True)
for wp in ([(646,171),(684,167),(685,206),(647,208)],[(692,166),(737,162),(738,205),(693,206)]):
    pl(wp,W3,True); hatchc(wp,gap=2.6)
fw=[(737,146),(934,128),(975,203),(747,213)]
pl([(730,141),(938,122),(983,206),(740,220)],W2,True); pl(fw,W3,True)
sw=[(944,129),(1000,138),(1040,163),(1064,203),(983,203)]
curve([(938,122),(1004,132),(1046,160),(1068,205)],W2)
curve([(944,129),(1000,138),(1040,163),(1062,202)],W3); ln(983,203,1062,202,W3)
def glass(poly,gap=3.0,gaps=((0.3,0.42),(0.55,0.6))):
    cp=cpoly(poly); xs=[p[0] for p in cp]; ys=[p[1] for p in cp]; x0,x1=min(xs),max(xs); ii=inside(cp)
    def clip(x,y):
        if not ii(x,y): return False
        t=((x-x0)-(y-min(ys)))/(x1-x0)
        return not any(a<t<b for a,b in gaps)
    d.hatch(x0,min(ys),x1,max(ys),gap=gap,w=W4,clip=clip)
glass(fw); glass(sw,gap=2.6,gaps=((0.1,0.2),))
ln(770,208,820,205,W3); ln(845,206,900,203,W3)            # wipers
curve([(632,222),(760,224),(900,222),(985,212),(1068,206)],W4)   # cowl under the windscreens

# ---------- nose: headlight, cap, slots, form shading
HX,HY,HR,HRY=979,430,41,39
NX,NY,NRX,NRY=1147,428,92,119
inH=in_ell(HX,HY,HR+7,HRY+7); inN=in_ell(NX,NY,NRX,NRY)
# curved contour lines following the underside of the nose, longest at the bottom, fading upward
def bot_y(x):
    if x<960: return bodyB(x)
    ps=sample(cr(bot_nose),10)[::-1]
    for (xa,ya),(xb,yb) in zip(ps,ps[1:]):
        if xa<=x<=xb: return ya+(yb-ya)*(x-xa)/(xb-xa)
    return ps[-1][1]
for k in range(1,9):
    off=6+k*6.5; xa=800+k*22; xb=1150-k*4
    pts=[(x,bot_y(x)-off) for x in range(int(xa),int(xb),8)]
    runs(pts,lambda x,y: not inH(x,y) and not inN(x,y))
# headlight: rim, lens, shade on the lower right, glint
d.occ_poly(cpoly(ell(HX,HY,HR+3,HRY+3)))
pl(ell(HX,HY,HR,HRY,n=48),W2,True); pl(ell(HX,HY,HR-6,HRY-6,n=44),W3,True)
hatchc(ell(HX,HY,HR-7,HRY-7,-0.6,2.2,n=20)+[(HX+4,HY+2)],gap=2.4)
pl(ell(HX-6,HY-6,22,20,3.5,4.3,n=8),W4)
# nose cap: dome outline, crescent of contour lines on the lower right, highlight upper left
pl(ell(NX,NY,NRX,NRY,math.pi*0.42,math.pi*1.62,n=40),W2)
for k in range(1,6):
    r=1-k*0.07
    arc=ell(NX-k*4,NY-k*5,NRX*r,NRY*r,-0.1+k*0.1,1.65-k*0.12,n=24)
    runs(arc,lambda x,y: inN(x,y))
pl(ell(NX-8,NY-10,NRX*0.64,NRY*0.68,math.pi*1.1,math.pi*1.38,n=10),W3)
for (x0,y0,x1,y1) in ((1060,413,1084,420),(1062,442,1077,449),(1067,475,1093,483)):   # three slots
    curve([(x0,y0+3),(x0+3,y0),(x1-3,y0),(x1,y0+3),(x1-3,y1),(x0+3,y1),(x0,y0+3)],W3)
# upper nose: the seam from the windscreen pillar, and the soft crease where the side turns into the nose top
curve([(1068,206),(1112,240),(1150,300),(1160,312)],W4)
curve([(880,240),(980,252),(1060,282),(1120,314)],W4)
# shade on the right flank of the nose above the cap
hatchc(sample(cr([(1180,262),(1214,312),(1234,372),(1238,410)]),6)+[(1215,380),(1196,320),(1172,276)],gap=3.6)

# ================================================================ save
save(d,"tokyo-shinkansen",QUIZ)
