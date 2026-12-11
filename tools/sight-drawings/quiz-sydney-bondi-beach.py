# Reference photo: File:(1)Bondi Beach 011.jpg by Sardaka (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:(1)Bondi_Beach_011.jpg
# Drawing licence: CC BY-SA 4.0
# Quiz picture for sydney-q06 (Story 5.2, D1/D3): Bondi Beach seen from the south end, looking north.
# Traced from the photo, cropped to 4:3 (photo x 213..1920; 800 = 1707 px). Three planes with a line-weight
# hierarchy: foreground grass slope and curved footpath (W1/W2), middle ground the crescent of sand, the
# promenade fence and the breaking surf (W2 nearest .. W4 farthest), background the town and Ben Buckler (W4,
# W3 only for the ridge and the nearest row).
# Light from the upper left: right-hand faces of buildings and rocks hatched, the sea darker with sparse
# horizontal dashes, the sand left light. Deliberate deviation from the photo: the round lifeguard tower is
# added small on the sand by the promenade, at the flagpole of the photo (the tower itself is not in this view).
# Round 8+ (reviewer): the hill behind the town is drawn about 20 px higher than in the photo so the land reads
# as rising behind the beach; sand gets a fine stipple, grass a light 45-degree tone, the sky only stratus streaks.
# No people, cars, signs, lettering.
from lib import *
import random, lib
def f(v): return str(round(v))   # whole pixels: plenty at 800x600, and keeps the file small
lib.f=f
D.line=lambda s_,x1,y1,x2,y2,w=W2: s_.path(f"M{f(x1)} {f(y1)}l{f(x2-x1)} {f(y2-y1)}",w)   # relative: shorter
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D(); rnd=random.Random(7)
# Re-crop (rounds 15 and 17): the scene from the sky down to the lower path is traced in photo-frame coordinates and moved
# down by DY when written, so the view sits higher and the foreground lawn takes less of the frame. The
# foreground (lawn, curved footpath) is then drawn directly in canvas coordinates with DY = 0.
import re as _re
DY=50
_NUM=_re.compile(r"[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?")
ZS,ZX,ZY=1.12,580,300   # round 17: zoom 1.12 about a point above the lifeguard tower; overflow is cut by the frame
def shift(dstr):
    """Map a path: y += DY (scene part only), then scale by ZS about (ZX, ZY). Relative values only scale."""
    X=lambda v: ZX+ZS*(v-ZX); Y=lambda v: ZY+ZS*(v+DY-ZY)
    out=[]; cmd=None; idx=0
    for t in _NUM.findall(dstr):
        if t.isalpha(): cmd=t; idx=0; out.append(t); continue
        v=float(t); c=cmd
        if c in "MLCQST": v=X(v) if idx%2==0 else Y(v)
        elif c=="H": v=X(v)
        elif c=="V": v=Y(v)
        elif c=="A": j=idx%7; v=v*ZS if j<2 else X(v) if j==5 else Y(v) if j==6 else v
        elif c=="a": j=idx%7; v=v*ZS if j in (0,1,5,6) else v
        else: v*=ZS                                   # l c q s t h v: relative offsets
        idx+=1; out.append((" " if out and not out[-1].isalpha() else "")+f(v))
    return "".join(out)
_path=D.path
D.path=lambda s_,dd,w=W2: _path(s_,shift(dd),w)
D.occ_poly=lambda s_,pts: s_.occs[s_.layer].append(shift('M'+'L'.join(f'{f(x)} {f(y)}' for x,y in pts)+'Z'))

# ---------- helpers ----------
def _cr(pts, closed=False):
    P=[(p[0],p[1]) for p in pts]; n=len(P); segs=[]
    for i in (range(n) if closed else range(n-1)):
        i0,i2,i3=(i-1)%n,(i+1)%n,(i+2)%n
        if not closed: i0=max(i-1,0); i3=min(i+2,n-1)
        p0,p1,p2,p3=P[i0],P[i],P[i2],P[i3]
        segs.append((p1,(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6),(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6),p2))
    return segs
def curve(pts, w=W2, closed=False):
    s=_cr(pts,closed); out=f"M{f(s[0][0][0])} {f(s[0][0][1])}"
    for a,b,c,e in s: out+=f"C{f(b[0])} {f(b[1])} {f(c[0])} {f(c[1])} {f(e[0])} {f(e[1])}"
    d.path(out+("Z" if closed else ""),w)
def dense(pts, closed=False, k=8):
    out=[]
    for a,b,c,e in _cr(pts,closed):
        for j in range(k):
            t=j/k; u=1-t
            out.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*e[0], u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*e[1]))
    if not closed: out.append(tuple(pts[-1][:2]))
    return out
def fx(pts):
    P=dense(pts,k=12)
    def g(x):
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            if x0<=x<=x1: return y0+(y1-y0)*(x-x0)/max(x1-x0,1e-6)
        return P[0][1] if x<P[0][0] else P[-1][1]
    return g
def seg_curve(pts, t0, t1, w):
    """Part of a spline between parameters t0..t1 (0..1 along its sample list)."""
    P=dense(pts,k=12); n=len(P)-1; a=int(t0*n); b=max(a+1,int(t1*n))
    d.poly(P[a:b+1],w)

# ---------- geometry (traced) ----------
SHORE=[(286,182),(305,190),(330,204),(370,222),(430,243),(500,262),(580,279),(660,293),(740,304),(806,313)]
WET=[(300,188),(322,200),(360,218),(420,240),(495,259),(575,276),(655,290),(735,301),(806,309)]
SANDBACK=[(-6,200),(60,193),(140,187),(220,183),(290,181)]           # sand meets the promenade wall / town
FENCE=[(-6,272),(60,290),(150,314),(250,338),(350,360),(450,378),(550,389),(650,395),(800,400)]
PROM=[(-6,298),(80,316),(180,338),(280,360),(380,382),(460,398),(510,407),(545,411)]   # promenade's lower edge = top of slope
LOWPATH_T=fx([(-6,409),(200,410),(400,412),(520,413),(806,417)])
LOWPATH_B=fx([(-6,419),(200,420),(400,421),(520,422),(806,425)])
# the hill behind the beach: higher on the left and in the centre, falling to the Ben Buckler point (right)
RIDGE=[(-6,118),(50,112),(120,117),(200,123),(270,128),(340,126),(420,122),(500,123),(570,127),
       (620,133),(660,143),(690,153),(712,161),(740,167),(772,173)]
TOWNBASE=fx([(-6,190),(100,186),(200,183),(290,180),(400,178),(560,177),(700,176),(776,177)])
ridge=fx(RIDGE); shore=fx(SHORE); fence=fx(FENCE); prom=fx(PROM)
def shore_x(y):
    """x of the shoreline at height y (the shore runs down to the right)."""
    P=dense(SHORE,k=12)
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        if y0<=y<=y1: return x0+(x1-x0)*(y-y0)/max(y1-y0,1e-6)
    return 806

# ---------- back: sky, town, headland, sea ----------
d.layer='back'
# sky: only a few long thin stratus streaks, as in the photo
d.path("M98 26q130 -6 286 -2M482 9q100 -4 223 1M562 79q50 -2 107 0",W4)   # three streaks, different lengths
# the horizon: open sea beyond the headland
d.line(764,156,806,156,W3)

# hill: light 45-degree tone on the slope, read between and above the houses; the ridge line
ridge_pts=RIDGE[:-2]
curve(ridge_pts,W3)
d.hatch(-6,108,716,182,gap=7,w=W4,clip=lambda x,y:y>ridge(x)+3)
# the vent stack on the hill (the photo's thin vertical landmark at the left)
d.new_layer('stack')
SX=110; SB=ridge(SX)+14   # placed a little right of the photo so the zoom keeps it in frame
d.occ_poly([(SX-4,SB),(SX-4,88),(SX+4,88),(SX+4,SB)])
d.path(f"M{SX-2} {f(SB)}V92M{SX+2} {f(SB)}V92M{SX-3} 92h6M{SX-2} 89h4v3",W2)
d.hatch(SX,92,SX+2,SB,gap=2.5,w=W4)

# town: four tiers of blocks of varied size stepping down the hill to the water and onto the headland;
# each tier hides the one behind it, right-hand faces hatched
def town_tier(t,seed):
    """Distance = lighter and less detail: W4 blocks (W3 only for the nearest row), few windows, light hatching."""
    r=random.Random(seed); x=-6+r.uniform(0,8); w=W3 if t==2 else W4
    while x<706:
        big=r.random()<0.2
        bw=(r.uniform(14,22) if big else r.uniform(7,13)) * (0.7 if x>650 else 1)
        g=TOWNBASE(x+bw/2); top=ridge(x+bw/2)+8+t*17+r.uniform(-3,5)-(r.uniform(5,10) if big else 0)
        base=g if t==2 else min(g,top+r.uniform(10,18))
        if base-top<5 or r.random()<0.2: x+=bw+r.uniform(5,12); continue
        d.occ_poly([(x-0.5,base+1),(x-0.5,top-0.5),(x+bw+0.5,top-0.5),(x+bw+0.5,base+1)])
        if not big and r.random()<0.2:         # a pitched roof here and there
            d.poly([(x,base),(x,top),(x+bw/2,top-3),(x+bw,top),(x+bw,base)],w)
            d.occ_poly([(x,top),(x+bw/2,top-3.5),(x+bw,top)])
        else: d.poly([(x,base),(x,top),(x+bw,top),(x+bw,base)],w)
        sw=min(5 if t==2 else 4,bw*0.3)
        d.hatch(x+bw-sw,top+1,x+bw,base,gap=3 if t==2 else 5,w=W4)
        if t==2: d.line(x+bw-sw,top,x+bw-sw,base,W4); d.line(x,top+2,x+bw,top+2,W4)   # side edge, roof parapet
        if big and r.random()<0.5:                                       # windows only on a handful
            for j in range(min(3,int((base-top-4)/6))):
                d.line(x+3,top+4.5+j*6,x+bw-sw-3,top+4.5+j*6,W4)
        x+=bw+r.uniform(3,9)
for t in range(3):
    d.new_layer(f'town{t}'); town_tier(t,31+t)
# Bondi Pavilion: long low building with arches at the back of the beach (left)
d.new_layer('pav')
d.occ_poly([(-6,194),(-6,174),(70,174),(70,194)])
d.poly([(-6,174),(66,174),(66,193)],W3); d.line(-6,178,66,178,W4)
for x in range(2,62,8): d.arch(x,193,5,10,W4)
d.hatch(58,178,66,193,gap=3,w=W4)
# Ben Buckler: a low rocky point running out to sea, cliff face hatched, rock ledges at the water
d.new_layer('head')
HEAD=[(668,171),(680,163),(692,158),(700,156),(712,157),(722,159),(731,163),(740,164),(748,169),(756,172),(764,179)]
head=fx(HEAD)   # angular: rock steps, not a smooth hump
d.occ_poly([(668,178)]+dense(HEAD,k=4)+[(772,184),(668,184)])
d.poly(HEAD,W2)
d.path("M664 181L676 179L692 182L708 180L724 182L740 180L754 182L766 180L774 182",W3)   # rock shelf at the water
d.path("M700 182l8 -2 10 2M734 183l9 -2 8 2",W4)
d.path("M731 163L727 180M740 164L737 180M748 169L746 180",W3)                                           # cliff edges
d.hatch(668,150,770,181,gap=2.6,w=W4,clip=lambda x,y:y>head(x)+2 and y<180 and x>727)   # shaded cliff face
for x0 in range(690,726,6): d.line(x0,head(x0)+3,x0+1,min(head(x0)+8,179),W4)
# the bay's back shore: a low sea wall under the town
d.new_layer('wall')
d.poly([(x,TOWNBASE(x)+1) for x in range(290,670,15)]+[(668,TOWNBASE(668)+1)],W3)
for x in range(296,668,11): d.line(x,TOWNBASE(x)+1,x+2,TOWNBASE(x)+3.5,W4)

# the sea: darker horizontal dashes, densest just seaward of each breaking wave so the foam reads white
d.layer='back'
WAVES=[[(500,190),(600,196),(700,204),(806,212)],                       # farthest: faintest
       [(470,204),(560,218),(660,234),(760,246),(806,251)],
       [(440,220),(500,236),(580,253),(660,267),(740,278),(806,287)]]           # nearest, at the sand: boldest
WW=(W4,W3,W2); BAND=(8,11,14)
wavef=[fx(w) for w in WAVES]
def seawater():
    y=182
    while y<312:
        x=max(shore_x(y)+14,300)+rnd.uniform(0,14)
        while x<800:
            ln=rnd.uniform(10,26)
            if x+ln>800: ln=800-x
            dist=min([(wf(x)-y) for wf in wavef if wf(x)-y>-1]+[99])   # how far above the next crest
            foam=any(wf(x)-2<y<wf(x)+BAND[i]+2 or wf(x+ln)-2<y<wf(x+ln)+BAND[i]+2 for i,wf in enumerate(wavef))
            if ln>4 and not foam and y<shore(x)-6: d.line(x,y,x+ln,y,W4)
            gap=8 if dist<9 else 22+18*(y-182)/130
            x+=ln+rnd.uniform(gap*0.6,gap*1.3)
        y+=4.5
    y=161
    while y<178:                    # open sea beyond the headland
        x=770+rnd.uniform(0,4)
        while x<800:
            ln=rnd.uniform(5,10); d.line(x,y,min(800,x+ln),y,W4); x+=ln+rnd.uniform(4,8)
        y+=4
seawater()
# breaking waves: a broken crest line with curls, a blank band of white water, a scalloped foam edge
d.new_layer('surf')
for k,wv in enumerate(WAVES):
    P=dense(wv,k=10); Q=dense(wv,k=3)
    bd=BAND[k]; d.occ_poly(Q+[(p[0],p[1]+bd+1) for p in reversed(Q)])
    # crest: long runs with a gap or two; the wave face just seaward gets short dark strokes
    c0=rnd.randint(8,len(P)//2-4); cut=(c0,rnd.randint(c0+8,len(P)-8))
    for q0,q1 in ((0,cut[0]),(cut[0]+2,cut[1]),(cut[1]+2,len(P))): d.poly(P[q0:q1],WW[k])
    for (x0,y0) in P[1::2]:
        if rnd.random()<0.3+0.25*k: d.line(x0,y0-2,x0+rnd.uniform(4,9),y0-2.3,W4)
    # white water: blank band, closed by a lace of small scallops
    lace=[f"M{f(P[0][0])} {f(P[0][1]+bd)}"]
    for (x0,y0) in P[2::2]: lace.append(f"Q{f(x0-4)} {f(y0+bd+3+rnd.uniform(-1,1.5))} {f(x0)} {f(y0+bd)}")
    d.path("".join(lace),W4)
# the waterline: scalloped foam line, a thin wet-sand band, then the dry sand
d.new_layer('sand')
P=dense(SHORE,k=12)
d.occ_poly(P+[(806,330),(806,420),(-6,420),(-6,200)])
curve(SHORE,W2)
sc=[f"M{f(P[3][0])} {f(P[3][1]-3)}"]
for (x0,y0) in P[4::2]: sc.append(f"Q{f(x0-3)} {f(y0-7)} {f(x0)} {f(y0-3)}")
d.path("".join(sc),W4)                                                   # foam lace on the water side
curve([(x-4,y+7) for x,y in SHORE[1:]],W4)                              # wet-sand edge
curve(SANDBACK,W3)
# sand: very sparse fine stipple, denser in the wet-sand band
def dot(x,y): d.path(f"M{f(x)} {f(y)}h.6",W3)
for _ in range(240):
    x=rnd.uniform(0,800); y=rnd.uniform(185,400)
    if y>fx(SANDBACK)(x)+6 and y<fence(x)-9 and (x<shore_x(y)-14): dot(x,y)
for _ in range(110):
    t=rnd.random(); i=int(t*(len(P)-1)); x0,y0=P[i]; o=rnd.uniform(1,10)
    if x0>310: dot(x0-o*0.5+rnd.uniform(-2,2),y0+o)
d.hatch(-6,260,806,402,gap=4,w=W4,clip=lambda x,y:fence(x)-7<y<fence(x)-1)   # shade under the promenade wall
curve([(x,y-9) for x,y in FENCE],W4)                                         # its soft upper edge

# lifeguard tower (deliberate deviation from the photo: Bondi's round tower is not in this view):
# a narrow round base, a glazed observation drum, a flat roof disc, a flag mast, a short stair and a shadow
TX,TY=612,368; K=1.12
def tp(dx,dy): return f"{f(TX+dx*K)} {f(TY+dy*K)}"
d.new_layer('tower')
d.occ_poly([(TX-20*K,TY+4*K),(TX-20*K,TY-40*K),(TX+20*K,TY-40*K),(TX+20*K,TY+4*K)])
d.occ_poly([(TX-2*K,TY-40*K),(TX-2*K,TY-58*K),(TX+15*K,TY-58*K),(TX+15*K,TY-40*K)])
d.occ_poly([(TX-34*K,TY+5*K),(TX-34*K,TY-6*K),(TX-10*K,TY-24*K),(TX-10*K,TY+5*K)])
d.path(f"M{tp(-11,0)}L{tp(-11,-20)}M{tp(11,0)}L{tp(11,-20)}M{tp(-11,0)}Q{tp(0,4)} {tp(11,0)}",W2)           # base drum
d.path(f"M{tp(-3,2)}L{tp(-3,-9)}Q{tp(0,-12)} {tp(3,-9)}L{tp(3,2)}",W4)                                       # door
d.path(f"M{tp(-15,-20)}Q{tp(0,-15)} {tp(15,-20)}M{tp(-15,-20)}L{tp(-15,-34)}M{tp(15,-20)}L{tp(15,-34)}",W2)  # glazed drum
d.path(f"M{tp(-17,-34)}Q{tp(0,-40)} {tp(17,-34)}Q{tp(0,-28)} {tp(-17,-34)}",W2)                             # roof disc
for i in (-10,-4,2,8): d.line(TX+i*K,TY-31*K,TX+i*K,TY-19*K,W4)                                            # mullions
d.path(f"M{tp(-15,-23)}Q{tp(0,-18)} {tp(15,-23)}",W4)
d.hatch(TX+4*K,TY-20*K,TX+11*K,TY+3*K,gap=2.4,w=W4); d.hatch(TX+8*K,TY-32*K,TX+15*K,TY-20*K,gap=2.4,w=W4)
d.line(TX+2*K,TY-36*K,TX+2*K,TY-56*K,W3); d.path(f"M{tp(2,-56)}L{tp(13,-52.5)}L{tp(2,-49)}",W3)           # mast, flag
d.path(f"M{tp(-11,-20)}L{tp(-32,2)}M{tp(-11,-14)}L{tp(-26,2)}",W3)                                         # stair
for k in range(1,6): d.line(TX+(-11-k*3.6)*K,TY+(-20+k*3.7)*K,TX+(-11-k*2.6)*K,TY+(-14+k*2.9)*K,W4)
d.hatch(TX-4,TY,TX+46,TY+12,gap=3,w=W4,clip=lambda x,y:((x-TX-18)/25)**2+((y-TY-3.5)/5.5)**2<1 and y>TY+1)  # shadow

# ---------- front: promenade, slope, paths, foreground grass ----------
d.new_layer('prom')
FP=dense(FENCE,k=12)
d.occ_poly(FP+[(806,430),(-6,430)])
curve(FENCE,W2)                                       # top rail
curve([(x,y+5) for x,y in FENCE],W4)                  # mid rail
for (x,y) in FP[::2]:
    if x<800: d.line(x,y,x,y+9,W4)                    # posts
curve([(x,y+10) for x,y in FENCE],W3)                 # promenade's sand-side edge
curve(PROM,W2)
# paved plaza right of the slope, down to the lower path
for x in range(500,800,38): d.line(x,402+(x-500)*0.01,x-5,LOWPATH_B(x)-1,W4)
# grass slope: an even light tone of 45-degree hatching, denser shade under the promenade, a few blades
d.hatch(-6,290,545,412,gap=6,w=W4,clip=lambda x,y:prom(x)+8<y<LOWPATH_T(x)-2)
d.hatch(-6,290,545,412,gap=3,w=W4,clip=lambda x,y:prom(x)+2<y<prom(x)+8)
for _ in range(26):
    x=rnd.uniform(0,500); t=0.4+0.6*rnd.random()
    y=prom(x)+10+(LOWPATH_T(x)-prom(x)-13)*t
    if LOWPATH_T(x)-prom(x)>14: d.path(f"M{f(x)} {f(y)}q-1 -3 -2 {f(-3-3*t)}",W4)
# lower path across the slope
d.poly([(x,LOWPATH_T(x)) for x in range(-6,540,20)]+[(545,LOWPATH_T(545))],W2)
d.poly([(x,LOWPATH_B(x)) for x in range(-6,807,20)],W2)
DY=0   # from here on: canvas coordinates
LB=lambda x: LOWPATH_B(x)+50
# curved footpath (lower right anchor), smaller after the re-crop, narrow, with a paving kerb along both edges
OUTER=[(806,490),(730,497),(672,507),(628,519),(604,530)]
INB=[(806,501),(740,507),(692,515),(664,525),(652,533)]
BOT=547; TOPH=538
outer=fx(OUTER[::-1]); inb=fx(INB[::-1])
d.new_layer('fore')
d.occ_poly(dense(OUTER,k=4)+[(596,549),(806,549)])
curve(OUTER,W1)
d.path(f"M604 530Q596 536 597 {BOT}L806 {BOT}",W1)
curve(INB,W2); d.path(f"M652 533Q654 {TOPH} 660 {TOPH}L806 {TOPH}",W2)
curve([(x,y+2.5) for x,y in OUTER[:-1]],W4)                     # kerb lines
d.line(604,BOT-2.5,806,BOT-2.5,W4)
for x in range(680,800,36): d.line(x,TOPH,x+2,BOT,W4)           # slab joints
for x0 in (770,712,662): d.line(x0,outer(x0),x0+2,inb(x0),W4)
# foreground grass: sparse fine irregular blades, a little longer toward the viewer
def blades(x,y,h,w,n):
    out=[]
    for _ in range(n):
        bx=x+rnd.uniform(-4,4); lean=rnd.uniform(-0.5,0.5); hh=h*rnd.uniform(0.6,1.2)
        out.append(f"M{f(bx)} {f(y)}q{f(lean*hh*0.3)} {f(-hh*0.6)} {f(lean*hh)} {f(-hh)}")
    d.path("".join(out),w)
def ok(x,y): return not (x>590 and outer(x)-7<y<BOT+6) and not (x>640 and inb(x)-4<y<TOPH+4)
for (y0,y1,h,n,w) in ((482,520,4,10,W4),(520,560,6,12,W4),(560,600,9,14,W4)):
    for _ in range(n):
        x=rnd.uniform(0,800); y=rnd.uniform(y0,y1)
        if ok(x,y): blades(x,y,h,w,rnd.randint(2,3))
# lawn tone: lightest where the slope catches the light (upper left), deepening toward the bottom edge
wav=lambda x: 545+7*math.sin(x/70)+4*math.sin(x/23)   # dark band starts near canvas y 572 after the zoom
mid=lambda x: 492+0.07*x+6*math.sin(x/90)          # boundary between the lit and the middle tone
lawn=lambda x,y: y>LB(x)+3 and ok(x,y)
d.hatch(-6,470,806,580,gap=17,w=W4,clip=lambda x,y:lawn(x,y) and y<mid(x))
d.hatch(-6,490,806,590,gap=10,w=W4,clip=lambda x,y:lawn(x,y) and mid(x)<=y<wav(x)-14)
d.hatch(-6,540,806,590,gap=6.5,w=W4,clip=lambda x,y:lawn(x,y) and max(mid(x),wav(x)-14)<=y<wav(x))
d.hatch(-6,555,806,606,gap=4.5,w=W4,clip=lambda x,y:y>=wav(x) and ok(x,y))
d.hatch(-6,555,806,606,gap=8,w=W4,angle=-45,clip=lambda x,y:y>wav(x)+16)
for _ in range(10):
    blades(rnd.uniform(0,800),rnd.uniform(566,575),12,W3,2)

save(d,"sydney-bondi-beach",QUIZ)
