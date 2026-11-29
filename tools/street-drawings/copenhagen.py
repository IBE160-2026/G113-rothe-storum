# Reference photo: File:Magstræde, Copenhagen.jpg by Mark Jensen from Copenhagen, Denmark (CC BY-SA 2.0), https://commons.wikimedia.org/wiki/File:Magstr%C3%A6de,_Copenhagen.jpg
# Magstræde: a curving cobbled lane between old brick and plastered town houses, bikes against the walls.
# Traced in the photo's pixels (1280 x 960). Street signs, graffiti and number plates are left out (no text).
from streetlib import *
st=Street(1280)
VP=(640,592)
def pw(xl,xr,yt,yb):
    """A wall-aligned rectangle on a left-hand facade: the vertical edge at xl, projected to xr toward VP."""
    k=(xr-xl)/(VP[0]-xl)
    return [(xl,yt),(xr,yt+(VP[1]-yt)*k),(xr,yb+(VP[1]-yb)*k),(xl,yb)]
def win(xl,xr,yt,yb,w=W4,bars=True):
    q=pw(xl,xr,yt,yb); st.poly(q,w,True)
    if bars:
        st.line(*mix(q[0],q[1],.5),*mix(q[3],q[2],.5),W4); st.line(*mix(q[0],q[3],.4),*mix(q[1],q[2],.4),W4)
    st.line(xl-3,yb+4,xr+3,q[2][1]+4,W4)

# ---- far end: the houses that close the view
st.back()
far=[(545,182,625,250,612),(625,150,690,262,600),(690,262,782,350,588),(782,236,815,300,585)]
for x0,t0,x1,t1,b in far:
    st.poly([(x0,t0),(x1,t1),(x1,b),(x0,b+8)],W2,True)
st.poly([(545,182),(520,60),(560,44),(600,100),(625,150)],W3)            # white house: steep roof with dormers
for x in (548,580): st.poly([(x,118),(x+4,96),(x+22,100),(x+22,128)],W4,True)
st.poly([(538,64),(538,22),(566,18),(566,60)],W3,True)                    # chimney
st.line(526,40,544,10,W4); st.line(530,22,556,24,W4)                       # aerial
st.poly([(625,150),(640,138),(690,160),(690,262)],W3)
st.poly([(690,262),(700,240),(782,300),(782,350)],W3)                      # yellow house roof
st.poly([(782,236),(800,236),(815,262)],W3)
for i in range(4):                                                          # window grids
    for j in range(3): x=556+j*21; y=262+i*76+j*7; st.poly([(x,y),(x+10,y+2),(x+10,y+44),(x,y+42)],W4,True)
    for j in range(3): x=634+j*17; y=262+i*68+j*8; st.poly([(x,y),(x+8,y+2),(x+8,y+40),(x,y+38)],W4,True)
    for j in range(4): x=704+j*19; y=372+i*50+j*8; st.poly([(x,y),(x+8,y+2),(x+8,y+28),(x,y+26)],W4,True)
st.curve("M700 590 L700 500 Q712 476 724 500 L724 586",W3)                 # arched gateway in the yellow house
st.wire(480,150,700,160,30); st.curve("M622 196 Q630 184 640 196 Z",W3); st.line(631,186,631,176,W4)  # hanging lamp
# parked car at the far kerb
st.poly([(748,612),(748,575),(760,556),(800,554),(810,575),(810,612)],W3,True); st.line(752,575,806,575,W4)
st.circle(762,612,8,W4); st.circle(800,612,8,W4)
for x,y,sz in ((556,622,34),(600,606,24),(676,592,16)): st.bike(x,y,sz,1,W4)
st.circle(455,492,15,W4); st.line(445,502,465,482,W4); st.line(455,507,455,640,W4)   # no-parking signs (no text)
st.circle(795,480,18,W4); st.line(783,492,807,468,W4); st.line(795,498,795,640,W4)

# ---- the lane: cobbles between the two kerbs, a flat pavement in front
st.poly([(350,880),(470,700),(640,600)],W2); st.poly([(380,880),(492,706),(645,606)],W4)   # left kerb
st.poly([(745,662),(1280,858)],W2); st.poly([(745,668),(1280,872)],W4); st.line(745,662,800,620,W3)
st.cobbles((420,880),(1200,880),(645,606),(745,604),rows=12,cols=16)
st.line(0,900,360,885,W4)

# ---- left: the brick corner house and its neighbours along the lane
st.layer("left")
st.facade([(45,0),(430,0),(430,668),(45,850)],W1)
st.poly([(0,0),(45,0),(45,850),(0,850)],W1,occ=True)
st.poly([(2,145),(43,145),(43,460),(2,460)],W3,True); st.line(2,300,43,300,W4); st.line(22,145,22,460,W4)
st.poly([(0,540),(40,540),(40,840),(0,840)],W3,True); st.hatch([(0,540),(40,540),(40,840),(0,840)],gap=10,angle=90)
for y in range(560,840,40): st.line(0,y,40,y,W4)
for xl,xr,yt,yb in ((222,262,185,475),(278,305,242,492),(318,338,286,498),(348,362,318,548)): win(xl,xr,yt,yb,W3)
for xl,xr,yt,yb in ((300,318,-20,40),(338,350,0,120),(360,370,30,170)): win(xl,xr,yt,yb)
for xl,xr in ((215,250),(268,295),(305,326),(340,356)):                     # round-headed ground-floor windows
    q=pw(xl,xr,600,790); st.poly([q[3],q[0]],W3); st.poly([q[1],q[2]],W3)
    st.curve(f"M{q[0][0]} {q[0][1]} Q{(xl+xr)/2} {q[0][1]-30} {q[1][0]} {q[1][1]}",W3)
for y,y2 in ((550,520),(580,553)): st.line(45,y+300,430,y2+148,W4)          # plinth
r0=__import__('random').Random(7)                                           # brick courses on the near wall
for k in range(60):
    xl=r0.uniform(50,200); xr=xl+r0.uniform(14,30); y=r0.uniform(20,560)
    q=pw(xl,xr,y,y); st.line(*q[0],*q[1],W4)
st.line(372,0,372,690,W3); st.line(380,0,380,686,W3)                         # downpipe
st.poly([(430,0),(440,30),(545,182)],W2); st.line(430,0,430,668,W2)         # timber-framed house
for xl,xr,yt,yb in ((440,458,310,372),(480,495,330,410),(516,528,352,422)): win(xl,xr,yt,yb)
for v in (0.3,0.55,0.8): q=pw(430,545,40+v*560,40+v*560); st.line(*q[0],*q[1],W4)     # timber frame
for x in (455,490,520): st.line(x,90+(x-430)*1.2,x,560,W4)
st.poly(pw(470,502,480,636),W3,True); st.hatch(pw(470,502,480,636),gap=6,angle=90)
st.line(545,182,545,612,W2)
st.bike(232,832,104,1,W2)

# ---- right: the plastered corner house with an ivy-covered wall
st.layer("right")
st.facade([(818,0),(1280,0),(1280,760),(818,666)],W1)
for y0,y1 in ((100,245),(345,482)): st.poly([(860,y0),(890,y0-4),(890,y1-2),(860,y1)],W3,True); st.line(875,y0-2,875,y1-1,W4)
st.poly([(860,590),(892,592),(892,668),(860,664)],W3,True); st.hatch([(860,590),(892,592),(892,668),(860,664)],gap=6,angle=90)
for x0,x1,y0,y1 in ((1022,1132,52,196),(1186,1280,45,196),(1026,1136,325,456),(1188,1280,322,396)):
    st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],W2,True); st.line((x0+x1)/2,y0,(x0+x1)/2,y1,W3); st.line(x0,y0+(y1-y0)*.36,x1,y0+(y1-y0)*.36,W3)
    st.line(x0-6,y1+6,x1+6,y1+6,W3)
st.line(1152,0,1152,390,W3); st.line(1160,0,1160,390,W3)
ivy=[(905,560),(920,500),(960,470),(1010,450),(1060,420),(1110,400),(1160,388),(1220,380),(1280,376),(1280,690),(1240,700),(1180,640),(1110,610),(1040,600),(980,590),(930,580)]
st.poly(ivy,W2,True,occ=True)
import random; r=random.Random(3)
for _ in range(140):
    x=r.uniform(915,1275); y=r.uniform(430,690)
    if inside(ivy)(x,y): a=st.T(x-8,y); st.d.path(f"M{f(a[0])} {f(a[1])}a{f(8*st.S)} {f(6*st.S)} 0 0 1 {f(16*st.S)} 0",W4)
st.line(818,666,1280,760,W2)
save(st,"copenhagen")
