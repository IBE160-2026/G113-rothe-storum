# Reference photo: File:Magstræde, Copenhagen.jpg by Mark Jensen from Copenhagen, Denmark (CC BY-SA 2.0), https://commons.wikimedia.org/wiki/File:Magstr%C3%A6de,_Copenhagen.jpg
# Magstræde: a curving cobbled lane between old brick and plastered town houses, a bike against the wall.
# Laid out after the photo (1280 x 960 pixels) and then drawn as an ink illustration: one light from the
# upper left, shadow as a single 45-degree hatch, texture only where it frames a surface. The bike is
# moved to the flat brick front so it can be drawn side-on. Street-name plates are blank; graffiti and
# number plates are left out.
from streetlib import *
import random
st=Street(1280,x0=-110,x1=1390,top=40)   # zoomed out a little, with room above for the roofs
VP1=(640,592)
op1=OnePoint(st,VP1)           # the near left wall (plane x = 45 at the picture plane)
NX=45
R=random.Random(7)
def zq(z0,z1,h0,h1): return [op1.P(NX,z0,h0),op1.P(NX,z1,h0),op1.P(NX,z1,h1),op1.P(NX,z0,h1)]
def fq(x0,x1,yt,yb,top,bot):
    def s(y): t=(y-top[1])/(bot[1]-top[1]); return top[0]+(bot[0]-top[0])*t
    return [(x0,yt),(x1,yt+s(yt)*(x1-x0)),(x1,yb+s(yb)*(x1-x0)),(x0,yb)]
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def plate(q,w=W3,dark=True):
    """A street-name plate: frame, inner border, dark field as dense hatch (no lettering)."""
    st.poly(q,w,True,occ=True); inner=[quadpt(q,0.04,0.16),quadpt(q,0.96,0.16),quadpt(q,0.96,0.84),quadpt(q,0.04,0.84)]
    st.poly(inner,W4,True)
    if dark: lib.hatch_poly(st.d,st.Ts(inner),gap=1.2,w=W4,angle=90)
def arch(x0,x1,ys,yt,yb,w=W3):
    st.curve(f"M{x0} {yb}L{x0} {ys}Q{x0} {yt} {(x0+x1)/2} {yt}Q{x1} {yt} {x1} {ys}L{x1} {yb}",w)
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)

# ===================================================================== sky and the far row
st.back()
bird(660,-60,1.3); bird(694,-40,1.0); bird(620,-96,0.8)
# white gabled house: roof with dormers, a chimney, the eaves in shade
WT=(0.91,198); WB=(-0.13,600)
st.poly([(496,66),(519,43),(542,60),(621,132)],W2); st.poly([(542,198),(542,604),(621,592),(621,132)],W2)
for k in range(1,6): st.line(519+k*4,43+k*3,542+k*15,60+k*14,W4)           # roof slates, a few
eave=[(542,198),(621,270),(621,282),(542,210)]; st.poly(eave,W3,True); shade(st,eave,deep=True)
for x0,y0,x1,y1 in ((529,102,555,158),(555,139,582,178),(582,168,602,198)):
    st.poly([(x0,y1),(x0,y0+8),((x0+x1)/2,y0-6),(x1,y0+8),(x1,y1)],W3,True)
    sash(st,[(x0+5,y0+12),(x1-5,y0+14),(x1-5,y1-4),(x0+5,y1-4)],1,2,0.4,sill=False)
st.poly([(542,73),(542,20),(568,18),(568,62)],W3,True); st.poly([(538,20),(572,18),(572,12),(538,14)],W3,True)
shade(st,[(560,20),(568,19),(568,62),(560,66)])
for x in (548,560): st.poly([(x-3,12),(x+3,12),(x+3,4),(x-3,4)],W4,True)
def farwin(q,w=W3):
    """A small window seen from afar: frame, sill, mullion and transom only, so it stays clean."""
    st.poly(q,w,True); st.line(*quadpt(q,0.5,0),*quadpt(q,0.5,1),W4); st.line(*quadpt(q,0,0.35),*quadpt(q,1,0.35),W4)
    st.line(*quadpt(q,-0.18,1.06),*quadpt(q,1.18,1.06),W3)
Wq=[(542,206),(621,278),(621,592),(542,604)]
def wsub(u0,u1,v0,v1): return [quadpt(Wq,u0,v0),quadpt(Wq,u1,v0),quadpt(Wq,u1,v1),quadpt(Wq,u0,v1)]
for v0,v1 in ((0.07,0.22),(0.31,0.46),(0.55,0.7)):
    for uc in (0.2,0.5,0.8): farwin(wsub(uc-0.085,uc+0.085,v0,v1))
dq=wsub(0.42,0.62,0.8,1.0); st.poly(dq,W2,True); st.line(*quadpt(dq,0.5,0.12),*quadpt(dq,0.5,1),W4)
shade(st,[quadpt(dq,0,0),quadpt(dq,0.2,0),quadpt(dq,0.2,1),quadpt(dq,0,1)],deep=True)
for uc in (0.2,0.8): farwin(wsub(uc-0.085,uc+0.085,0.8,0.93))
for v in (0.76,0.78): st.line(*quadpt(Wq,0,v),*quadpt(Wq,1,v),W4)             # string course over the shop floor
# grey house
GT=(0.7,142); GB=(-0.1,592)
st.poly([(612,130),(624,118),(660,122),(700,190)],W3); st.poly([(621,142),(697,198),(697,586)],W2)
eave=[(621,142),(697,198),(697,208),(621,152)]; shade(st,eave,deep=True)
st.poly([(640,124),(640,104),(660,104),(660,124)],W3,True)
for yt,yb in ((188,228),(270,310),(353,389),(449,502)):
    for x0,x1 in ((640,654),(662,675),(681,690)): sash(st,fq(x0,x1,yt,yb,GT,GB),2,2,0.4)
st.poly(fq(641,655,541,594,GT,GB),W3,True)
# yellow house: tiled roof, arched gateway in shade
YT=(0.64,297); YB=(-0.02,582)
st.poly([(684,165),(790,297)],W2); st.poly([(697,198),(697,300),(782,356),(782,580),(697,584)],W2)
for k in range(1,7): st.line(690+k*13,172+k*16,697+k*12,198+k*14,W4)
eave=[(690,297),(782,356),(782,364),(690,305)]; st.poly(eave,W3,True); shade(st,eave,deep=True)
for yt,yb in ((330,358),(384,410),(436,460),(486,508),(532,556)):
    for x0 in (704,720,737,753,770):
        if yt>470 and x0==704: continue
        sash(st,fq(x0,x0+8,yt+(x0-704)*0.3,yb+(x0-704)*0.18,YT,YB),1,2,0.4,sill=False)
arch(694,712,500,482,584,W3); shade(st,[(696,500),(710,500),(710,584),(696,584)],deep=True)
st.poly([(782,236),(800,236),(815,262),(815,580)],W2)
for yt in (300,350,400,450,500): arch(790,800,yt+8,yt,yt+30,W4)
# a street lamp on a wall bracket of the white house
st.curve("M621 300Q640 296 648 306",W3); st.line(621,294,621,312,W3)
lp=[(642,306),(654,306),(658,318),(652,336),(644,336),(638,318)]
st.poly(lp,W3,True); st.line(638,318,658,318,W4); st.line(648,336,648,342,W3)

# ===================================================================== the lane
st.layer("lane")
kerb_road=[(330,905),(380,820),(442,704),(520,650),(640,600)]
kerb_top=[(380,905),(420,830),(462,735),(540,668),(645,606)]
st.poly(kerb_road,W2); st.poly(kerb_top,W3)
st.poly([(743,669),(867,707),(1080,770),(1290,821)],W2); st.poly([(745,661),(870,698),(1080,758),(1290,808)],W3)
shade(st,[(743,669),(867,707),(1080,770),(1290,821),(1290,830),(1080,779),(867,716),(743,677)])
stones(st,(380,905),(1290,905),(645,606),(745,604),rows=28,per_row=24,seed=5,min_h=2.0)
for z in (1.5,1.75,2.05,2.45,3.0,3.8):                                              # flagstones on the left pavement
    a=op1.P(NX,z,880); b=op1.P(380,z,905)
    for (x1,y1),(x2,y2) in zip(kerb_road,kerb_road[1:]):                             # stop at the kerb
        d=(b[0]-a[0])*(y2-y1)-(b[1]-a[1])*(x2-x1)
        if abs(d)<1e-9: continue
        t=((x1-a[0])*(y2-y1)-(y1-a[1])*(x2-x1))/d; u=((x1-a[0])*(b[1]-a[1])-(y1-a[1])*(b[0]-a[0]))/d
        if 0<=t<=1 and 0<=u<=1: b=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); break
    st.line(*a,*b,W4)
for t in (0.08,0.2,0.34,0.5,0.68,0.86):                                             # flagstones on the right pavement
    a=mix((819,661),(1290,762),t); b=mix((743,669),(1290,821),t+0.01); st.line(*a,*b,W4)

# ===================================================================== left: the long brick wall
st.layer("left")
Z0,ZE=op1.z_at(NX,216),op1.z_at(NX,383)
wall=zq(Z0,ZE,-200,880); st.poly(wall,W2,True,occ=True)
for k in range(5):
    z=1.42+0.21*k
    sash(st,zq(z-0.066,z+0.066,14,426),2,4,0.28,side="right",reveal=0.2)
    sash(st,zq(z-0.05,z+0.05,-110,-20),2,2,0.0,side="right",reveal=0.2,sill=False)      # low attic windows
def near_wall(u,v): return 0.75 if (u>0.9 and v<0.52) else 0.0
bricks(st,wall,40,26,near_wall,seed=2)
# eaves cornice with dentils, in shade underneath
for h,w_ in ((-200,W2),(-188,W4),(-166,W3)): st.line(*op1.P(NX,Z0,h),*op1.P(NX,ZE,h),w_)
z=Z0+0.01
while z<ZE-0.02: st.poly(zq(z,z+0.022,-186,-168),W4,True); z+=0.045
shade(st,zq(Z0,ZE,-166,-150),deep=True)
# the roof: tiled plane between the eaves and the ridge, two dormers and a chimney
RX,RH=-78,-387                                          # ridge plane and height (it meets the gable apex)
eave=[op1.P(NX,Z0,-200),op1.P(NX,ZE,-200)]; ridge=[op1.P(RX,Z0,RH),op1.P(RX,ZE,RH)]
roof=[ridge[0],ridge[1],eave[1],eave[0]]
st.poly(roof,W2,True,occ=True)
for t in (0.3,0.6): st.line(*mix(eave[0],ridge[0],t),*mix(eave[1],ridge[1],t),W4)
def dormer(z0,z1):
    xa,ha,hb=NX+(RX-NX)*0.32,-200+(RH+200)*0.32,-200+(RH+200)*0.32-120
    fr=[op1.P(xa,z0,hb),op1.P(xa,z1,hb),op1.P(xa,z1,ha),op1.P(xa,z0,ha)]
    st.poly(fr,W2,True,occ=True); sash(st,[quadpt(fr,0.15,0.18),quadpt(fr,0.85,0.18),quadpt(fr,0.85,0.95),quadpt(fr,0.15,0.95)],2,2,0.0,side="right",reveal=0.2,sill=False)
    apex=op1.P(xa,(z0+z1)/2,hb-60); st.poly([fr[0],apex,fr[1]],W2)
    st.poly([apex,op1.P(RX,(z0+z1)/2,RH+30),op1.P(RX,z1,RH+30),fr[1]],W3)
    shade(st,[fr[0],apex,fr[1],quadpt(fr,1,0.12),quadpt(fr,0,0.12)])
cz=1.8; c0=op1.P(RX,cz,RH); c1=op1.P(RX,cz+0.07,RH)
ch=[c0,c1,(c1[0],c1[1]-46),(c0[0],c0[1]-46)]
st.poly(ch,W2,True,occ=True); shade(st,[quadpt(ch,0.6,0),quadpt(ch,1,0),quadpt(ch,1,1),quadpt(ch,0.6,1)])
st.poly([(c0[0]-3,c0[1]-46),(c1[0]+3,c1[1]-46),(c1[0]+3,c1[1]-52),(c0[0]-3,c0[1]-52)],W3,True)
for h in (470,486): st.line(*op1.P(NX,Z0,h),*op1.P(NX,ZE,h),W3)                   # string course moulding
shade(st,zq(Z0,ZE,486,500))
# ground floor in the shade of the lane: arched glazed door, three barred windows, plinth
low=zq(Z0,ZE,500,880)
openings=[rect(224,582,262,804),rect(266,598,292,690),rect(306,588,326,694),rect(338,580,358,704)]
shade(st,low,openings)
arch(227,260,606,584,802,W2); arch(232,256,612,594,802,W4)
for x in (240,248): st.line(x,604,x,802,W4)
for y in (650,700,750): st.line(232,y,256,y-2,W4)
st.poly([(220,802),(266,802),(266,812),(220,812)],W3,True)                          # step
for x0,x1,yt,yb in ((269,290,606,684),(310,323,596,690),(340,356,587,701)):
    q=[(x0,yt),(x1,yt-(x1-x0)*0.25),(x1,yb-(x1-x0)*0.1),(x0,yb)]; st.poly(q,W2,True)
    for k in (1,2,3): st.line(*quadpt(q,k/4,0),*quadpt(q,k/4,1),W4)
    st.line(*quadpt(q,0,0.5),*quadpt(q,1,0.5),W4); st.poly([quadpt(q,-0.15,1.0),quadpt(q,1.15,1.0),quadpt(q,1.15,1.06),quadpt(q,-0.15,1.06)],W3,True)
st.line(*op1.P(NX,Z0,820),*op1.P(NX,ZE,820),W3)
for x in (370,381): st.line(x,236,x,690,W3)                                          # downpipe with brackets
for y in (320,540): st.poly([(366,y),(385,y),(385,y+6),(366,y+6)],W4,True)
st.poly([(364,226),(388,232),(388,240),(364,236)],W3,True)                          # hopper head
st.curve("M370 690Q370 702 360 704L352 706",W3); st.curve("M381 690Q381 708 366 712L352 712",W3)

# house 2: brick, hooded upper windows, a panelled door with a fanlight, a white doorway
st.layer("house2")
h2=[(383,-12),(440,22),(540,182),(540,612),(383,690)]
st.poly(h2,W2,True,occ=True)
r2=[(383,-62),(540,128),(540,182),(440,22),(383,-12)]
st.poly(r2,W2,True,occ=True)
for t in (0.25,0.5,0.75): st.line(*mix((383,-12),(383,-62),t),*mix((540,182),(540,128),t),W4)
st.poly([(414,-60),(436,-60),(436,-6),(414,-26)],W2,True,occ=True); st.poly([(410,-66),(440,-66),(440,-60),(410,-60)],W3,True)
shade(st,[(428,-60),(436,-60),(436,-8),(428,-17)])
eav=[(383,-12),(440,22),(540,182),(540,192),(440,32),(383,-2)]; shade(st,eav,deep=True)
for x0,x1,yt,yb,hood in ((433,460,304,403,False),(480,500,330,420,False),(460,483,198,277,True),(502,519,218,297,True),(400,428,420,500,False)):
    q=[(x0,yt),(x1,yt+(x1-x0)*0.55),(x1,yb+(x1-x0)*0.2),(x0,yb)]
    sash(st,q,2,3,0.34,side="right",reveal=0.18)
    if hood:
        hq=[(x0-6,yt-4),(x0-2,yt-26),(x1+4,yt-26+(x1-x0)*0.5),(x1+6,yt+(x1-x0)*0.55-2)]
        st.poly(hq,W3,True); shade(st,hq)
door=[(470,478),(500,486),(500,590),(470,594)]; st.poly(door,W2,True)
fan=[quadpt(door,0.08,0.04),quadpt(door,0.92,0.04),quadpt(door,0.92,0.2),quadpt(door,0.08,0.2)]
st.poly(fan,W4,True)
for k in (0.3,0.5,0.7): st.line(*quadpt(fan,k,0),*quadpt(fan,0.5,1),W4)
for v0,v1 in ((0.26,0.56),(0.62,0.94)):
    for u0,u1 in ((0.12,0.46),(0.54,0.88)):
        st.poly([quadpt(door,u0,v0),quadpt(door,u1,v0),quadpt(door,u1,v1),quadpt(door,u0,v1)],W4,True)
st.circle(*quadpt(door,0.82,0.6),1.6,W4)
shade(st,[quadpt(door,0.88,0),quadpt(door,1,0),quadpt(door,1,1),quadpt(door,0.88,1)],deep=True)
st.poly([(466,594),(504,588),(504,598),(466,604)],W3,True)
st.poly([(384,562),(400,560),(400,662),(384,668)],W2,True); st.line(384,576,400,574,W4)
shade(st,[(384,562),(388,562),(388,667),(384,668)],deep=True)
st.line(466,270,466,640,W3); st.line(471,270,471,638,W3)
for y in (300,450,600): st.poly([(463,y),(474,y),(474,y+5),(463,y+5)],W4,True)

# ===================================================================== the corner house: flat brick front
st.layer("corner")
gy=27.5                                                 # the eaves height at the corner
steps=[(40,gy),(40,gy-26),(62,gy-26),(62,gy-62),(84,gy-62),(84,gy-98),(106,gy-98),(106,gy-134),(150,gy-134),(150,gy-98),(172,gy-98),(172,gy-62),(194,gy-62),(194,gy-26),(216,gy-26),(216,gy)]
front=[(40,905)]+steps+[(216,905)]
st.poly(front,W1,True,occ=True)
for (xa,ya),(xb,yb) in zip(steps,steps[1:]):
    if ya==yb and xb>xa: st.poly([(xa-2,ya),(xb+2,ya),(xb+2,ya+5),(xa-2,ya+5)],W3,True)      # coping on each step
st.line(40,gy,216,gy,W3); st.line(40,gy+8,216,gy+8,W4)
st.circle(128,-44,18,W2); st.circle(128,-44,13,W4); st.line(115,-44,141,-44,W4); st.line(128,-57,128,-31,W4)
shade(st,[(128,-62),(146,-50),(146,-38),(128,-50)])
def near_corner(u,v): return 0.85 if u>0.88 else (0.5 if (u<0.07 and v<0.5) else 0.0)
bricks(st,rect(40,gy,216,905),76,8,near_corner,seed=3)
# a wall lantern on a scrolled bracket
st.curve("M150 250Q174 246 182 262",W3); st.curve("M150 262Q162 270 172 262",W4); st.line(150,244,150,270,W3)
lam=[(176,262),(190,262),(194,274),(186,300),(180,300),(172,274)]
st.poly(lam,W3,True,occ=True); st.line(172,274,194,274,W4); st.line(183,262,183,300,W4); st.line(183,300,183,306,W3)
# the narrow house on the far left: a sash window and a panelled door with a step
st.poly([(-112,905),(-112,110),(40,110),(40,905)],W1,True,occ=True)
st.poly([(-112,110),(-112,40),(40,60),(40,110)],W2,True,occ=True)
for y in (72,88,100): st.line(-112,y-(y-40)*0.1,40,y,W4)
st.poly([(-112,110),(40,110),(40,122),(-112,122)],W3,True); shade(st,[(-112,122),(40,122),(40,130),(-112,130)],deep=True)
st.poly([(-60,10),(-36,10),(-36,50),(-60,47)],W2,True,occ=True); st.poly([(-64,4),(-32,4),(-32,10),(-64,10)],W3,True)
for x0 in (-80,4): sash(st,rect(x0,160,x0+34,352),1,3,0.3,side="left",reveal=0.16)
sash(st,rect(-80,560,-46,760),1,3,0.3,side="left",reveal=0.16)
dr=rect(2,540,36,890); st.poly(dr,W2,True)
for y0 in (556,672,788): st.poly(rect(7,y0,31,y0+96),W4,True)
st.circle(30,720,1.8,W4); st.poly(rect(-4,890,44,905),W3,True); st.poly(rect(-112,890,-4,905),W4,True)
st.layer("plate")
plate([(58,366),(182,368),(182,394),(58,392)])
plate([(190,372),(214,374),(214,402),(190,400)],W3)
plate([(-4,376),(76,378),(76,436),(-4,434)],W2,dark=False)
for x0 in (8,30,52): st.line(x0,398,x0+14,398,W3); st.line(x0,414,x0+14,414,W3)

# ===================================================================== three city bikes
st.layer("bikes-far")
citybike(st,500,632,18,1)
st.layer("bikes-mid")
citybike(st,404,676,21,1)
st.layer("bike")
citybike(st,84,894,32,1)

# ===================================================================== right: the plastered house and the ivy
st.layer("right")
facade=[(819,-40),(1390,-40),(1390,790),(819,661)]
st.poly(facade,W1,True,occ=True)
rf=[(830,-40),(1390,-40),(1390,-170),(880,-170)]
st.poly(rf,W2,True,occ=True)
for y in range(-56,-170,-16): st.line(830+(-40-y)*0.38,y,1390,y,W4)
for x0 in (1030,1210):
    df=[(x0,-58),(x0+80,-58),(x0+80,-126),(x0,-126)]; st.poly(df,W2,True,occ=True)
    sash(st,[(x0+14,-112),(x0+66,-112),(x0+66,-62),(x0+14,-62)],2,2,0.0,side="left",reveal=0.12,sill=False)
    st.poly([(x0-8,-122),(x0+40,-160),(x0+88,-122)],W2); shade(st,[(x0,-126),(x0+40,-156),(x0+80,-126),(x0+80,-118),(x0,-118)])
st.poly([(930,-170),(930,-120),(966,-120),(966,-170)],W2,True,occ=True); shade(st,[(954,-170),(966,-170),(966,-120),(954,-120)])
for y,w_ in ((-40,W2),(-32,W4),(-18,W3)): st.line(819,y,1390,y,w_)
for x in range(826,1390,18): st.poly([(x,-30),(x+8,-30),(x+8,-20),(x,-20)],W4,True)
shade(st,[(819,-18),(1390,-18),(1390,-8),(819,-8)],deep=True)
sash(st,[(860,96),(892,92),(892,246),(860,248)],1,3,0.3,side="left",reveal=0.18)
sash(st,[(860,344),(892,342),(892,483),(860,485)],1,3,0.3,side="left",reveal=0.18)
cel=[(860,589),(892,591),(892,672),(860,668)]; st.poly(cel,W2,True)
shade(st,cel,deep=True)
for k in range(1,5): st.line(*quadpt(cel,k/5,0),*quadpt(cel,k/5,1),W3)
for x0,x1,y0,y1 in ((1022,1134,48,196),(1186,1298,44,196),(1025,1134,324,455),(1188,1298,322,452)):
    sash(st,rect(x0,y0,x1,y1),2,3,0.36,side="left",reveal=0.1)
for x in (1153,1160): st.line(x,-8,x,404,W3)
st.curve("M1153 -8Q1153 -26 1170 -30M1160 -8Q1160 -20 1172 -24",W3)
for y in (60,200,350): st.poly([(1149,y),(1164,y),(1164,y+5),(1149,y+5)],W4,True)
st.poly([(819,620),(905,636)],W4)                                                     # plinth
shade(st,[(819,-8),(828,-8),(828,662),(819,661)],deep=True)                         # the shaded return of the corner
# ivy hanging over the garden wall
st.layer("ivy")
ivy=[(905,540),(930,508),(973,488),(1020,482),(1068,478),(1115,474),(1162,476),(1209,472),(1290,470),
     (1290,707),(1240,704),(1180,700),(1120,690),(1080,670),(1040,640),(1000,628),(960,612),(930,590)]
st.occ(ivy)
seg=[]
for (x0,y0),(x1,y1) in zip(ivy,ivy[1:]+ivy[:1]):
    if x0>=1289 and x1>=1289: continue
    n=max(1,int(math.hypot(x1-x0,y1-y0)/18))
    for k in range(n):
        a=mix((x0,y0),(x1,y1),k/n); b=mix((x0,y0),(x1,y1),(k+1)/n)
        ax,ay=st.T(*a); bx,by=st.T(*b); rr=math.hypot(bx-ax,by-ay)*0.62
        seg.append(f"M{f(ax)} {f(ay)}A{f(rr)} {f(rr)} 0 0 1 {f(bx)} {f(by)}")
st.d.path("".join(seg),W2)
shade(st,[(1000,612),(1290,590),(1290,707),(1240,704),(1180,700),(1120,690),(1080,670),(1040,640),(1000,628)])
st.layer("leaves")
def leaf(x,y,s,a):
    def P(r,ang): return (x+s*r*math.cos(a+ang),y+s*r*math.sin(a+ang))
    tip=[P(1.0,-math.pi/2),P(0.82,-math.pi/2-1.2),P(0.82,-math.pi/2+1.2)]
    nb=[P(0.42,-math.pi/2-0.6),P(0.42,-math.pi/2+0.6),P(0.32,math.pi/2-0.9),P(0.32,math.pi/2+0.9)]
    pts=[(x,y),nb[3],tip[1],nb[0],tip[0],nb[1],tip[2],nb[2]]
    T=[st.T(*p) for p in pts]; d=f"M{f(T[0][0])} {f(T[0][1])}"
    for i in range(1,len(T)+1):
        a_,b_=T[i-1],T[i%len(T)]; m=((a_[0]+b_[0])/2+(b_[1]-a_[1])*0.2,(a_[1]+b_[1])/2-(b_[0]-a_[0])*0.2)
        d+=f"Q{f(m[0])} {f(m[1])} {f(b_[0])} {f(b_[1])}"
    st.d.path(d,W4); st.d.occ_poly(T)
    st.line(x,y,*P(0.8,-math.pi/2),W4)
inI=inside(ivy)
pts=[]
for _ in range(400):
    x=R.uniform(905,1288); y=R.uniform(380,705)
    if inI(x,y) and all(math.hypot(x-a,y-b)>17 for a,b in pts): pts.append((x,y))
for x,y in sorted(pts,key=lambda p:p[1]): leaf(x,y,R.uniform(8,13),R.uniform(-0.8,0.8))
for x0,y0,n in ((975,618,3),(1065,660,4),(1150,690,3),(1235,702,2)):                  # trailing strands with small leaves
    pts_=[(x0+4*math.sin(k*1.3),y0+k*14) for k in range(n+1)]
    st.poly(pts_,W4)
    for k,(x,y) in enumerate(pts_[1:]): leaf(x+(4 if k%2 else -4),y,6.5-k*0.6,(0.6 if k%2 else -0.6))
st.poly([(905,560),(905,688),(1390,800)],W3)
save(st,"copenhagen")
