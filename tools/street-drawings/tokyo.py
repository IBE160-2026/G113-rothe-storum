# Reference photo: File:Evening view - Kagurazaka, Tokyo - DSC04447.jpg by Daderot (CC0), https://commons.wikimedia.org/wiki/File:Evening_view_-_Kagurazaka,_Tokyo_-_DSC04447.jpg
# A Kagurazaka back lane in the evening: a narrow stone-paved alley between low houses, utility
# poles and wires, pipes and meters on the walls, an air-conditioner, small lanterns along the
# path and a tower block rising behind. Traced in the photo's pixels (1280 x 853). The person in
# the lane and all lettering (the bar sign is drawn as a blank light box) are left out.
from streetlib import *
import random
st=Street(1280)
def R(x0,y0,x1,y1,w=W3,occ=False): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True,occ)
def pole(x0,x1,y0,y1,w=W2):
    st.poly([(x0,y1),(x0+2,y0),(x1-2,y0),(x1,y1)],w,True,occ=True)
    for y in range(int(y0)+60,int(y1),110): st.line(x0+1,y,x1-1,y,W4)
def pipe(pts,gap=10,w=W3):
    st.poly(pts,w); st.poly([(x+gap,y) for x,y in pts],w)

# ---- far: the tower block, the houses down the lane, the street lamps
st.back()
R(380,-10,552,250,W2)
for i in range(13):
    for j in range(7): R(392+j*22,8+i*18,404+j*22,18+i*18,W4)
st.poly([(526,110),(600,110),(600,300)],W3)
for x0,y0,x1,y1 in ((530,290,560,410),(556,250,600,420),(470,300,520,380)): R(x0,y0,x1,y1,W4)
for x,y,a in ((540,160,-1),(480,266,-1),(506,286,1)):
    st.curve(f"M{x+30*a} {y-4}Q{x+12*a} {y-14} {x} {y}",W4); st.poly([(x-10,y),(x+10,y),(x+6,y+6),(x-6,y+6)],W4,True)
for x in (470,520): st.line(x,262,x,390,W4)
# ---- left: the houses and the fence along the lane
st.layer("left")
st.poly([(0,200),(0,0),(220,0),(80,150),(0,200)],W2,True,occ=True)
for k in range(1,5): st.line(0,200-k*40,220-k*40,0,W4)
st.poly([(230,40),(300,30),(380,60),(420,140),(440,330),(440,520)],W3)
for x0,y0,x1,y1 in ((316,90,360,180),(318,230,356,320),(330,330,350,520)): R(x0,y0,x1,y1,W4)
pipe([(376,100),(386,90),(392,130),(392,260)],10,W4); pipe([(400,130),(408,160),(408,280)],8,W4)
st.poly([(316,170),(370,230),(370,290)],W4)
R(0,250,186,376,W3,True)
for x in range(10,186,14): st.line(x,252,x,374,W4)
st.poly([(232,180),(236,520),(268,540)],W3); st.poly([(250,230),(250,520)],W4)
st.poly([(355,330),(380,330),(380,520),(355,520)],W3,True)
r=random.Random(4)
plant=[(380,290),(400,300),(436,330),(442,420),(430,430),(400,440),(384,400)]
st.poly(plant,W3,True,occ=True)
for _ in range(40):
    x=r.uniform(384,440); y=r.uniform(296,436)
    if inside(plant)(x,y): st.curve(f"M{x-6} {y}Q{x} {y-8} {x+6} {y}",W4)
# tiled wall, the yellow gas pipe and the near pole
st.layer("leftnear")
wall=[(0,376),(110,376),(110,853),(0,853)]
st.poly(wall,W2,True,occ=True)
for y in range(400,853,40): st.line(0,y,110,y,W4)
for i,y in enumerate(range(376,853,40)):
    for x in range(0 if i%2 else 28,110,56): st.line(x,y,x,y+40,W4)
st.poly([(60,376),(110,376),(110,400),(60,400)],W3,True)
st.poly([(110,380),(170,380),(170,853),(110,853)],W2,True,occ=True)
for x in (122,142): st.line(x,380,x,853,W4)
st.poly([(190,190),(220,190),(222,240),(188,853),(140,853),(196,240)],W1,True,occ=True)
for y in (300,500,660): st.line(196-(y-240)*0.07,y,222-(y-240)*0.06,y,W3)
pole(268,316,0,766,W1)
st.poly([(268,620),(300,620),(300,650),(268,650)],W3,True)
st.poly([(300,0),(240,80),(212,190)],W4)
# ---- the stone-paved lane, with the step on the left and the little lanterns
st.layer("lane")
st.poly([(230,853),(320,650),(380,580),(440,450),(470,400)],W2)
st.poly([(880,853),(800,680),(660,560),(600,500),(520,400)],W2)
setts(st,(240,853),(870,853),(470,402),(518,402),rows=18,per_row=16,seed=2)
st.poly([(316,570),(390,570),(380,662),(316,662)],W3,True); st.line(316,600,386,600,W4)
for x0,y0,x1,y1 in ((380,540,440,550),(390,640,474,620),(388,584,434,596),(546,560,570,566)): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],W4,True)
st.poly([(588,512),(626,510),(646,548),(604,550)],W3,True)
for x,y,s in ((406,474,1.0),(462,420,0.7),(398,404,0.6)):
    st.poly([(x-7*s,y),(x+7*s,y),(x+8*s,y+18*s),(x-8*s,y+18*s)],W3,True); st.line(x-9*s,y,x+9*s,y,W4); st.line(x,y-4*s,x,y,W4)
# ---- right: the house fronts with their pipes, meters, the air-conditioner and the doorway
st.layer("right")
st.poly([(620,0),(700,0),(700,600),(640,560),(620,500)],W2,True,occ=True)
pole(576,622,0,502,W2)
pipe([(650,560),(650,150),(668,118),(780,40),(780,0)],10,W3)
pipe([(700,170),(760,100),(772,10)],8,W4)
R(664,364,712,446,W3); R(704,392,744,464,W3)
for x in (690,710,728): st.line(x,450,x,480,W4)
for y in (412,430): st.line(704,y,744,y,W4)
R(780,200,985,700,W2,True)
r=random.Random(8)
for _ in range(120):                                       # rough rendered wall
    x=r.uniform(790,975); y=r.uniform(220,690)
    if not (820<x<900 and 270<y<660): st.line(x,y,x+r.uniform(4,10),y+r.uniform(-1,1),W4)
st.poly([(828,282),(894,282),(894,652),(828,652)],W2,True); st.poly([(836,290),(886,290),(886,470),(836,470)],W4,True)
for x in range(844,886,10): st.line(x,292,x,468,W4)
R(838,488,886,560,W4); st.line(836,580,886,580,W4)
st.curve("M748 200Q752 120 810 122L912 120L916 156Q860 146 830 160Q810 176 806 200Z",W2)
st.circle(740,260,13,W3); st.line(740,236,740,247,W4)
st.poly([(706,264),(720,264),(720,302),(706,302)],W4,True)
ac=[(662,520),(738,520),(746,640),(670,646)]
st.poly(ac,W2,True,occ=True); st.circle(688,580,24,W4); st.circle(688,580,14,W4)
for y in (540,610): st.line(716,y,736,y,W4)
st.poly([(672,646),(746,640),(746,656),(676,656)],W3,True)
pipe([(746,600),(754,560),(754,420),(760,300)],0,W4)
st.poly([(588,510),(614,500)],W4)
# the far right wall and the light box
st.layer("rightnear")
rw=[(985,0),(1280,0),(1280,853),(985,853)]
st.poly(rw,W1,True,occ=True)
pipe([(1006,0),(1012,300),(1012,853)],14,W3)
R(1050,176,1080,240,W3); st.curve("M1030 0Q1048 60 1036 120Q1024 170 1046 230",W4)
st.curve("M1040 0Q1180 40 1170 80Q1200 120 1230 70",W4); st.poly([(1040,0),(1180,0),(1180,60),(1050,90)],W3)
for _ in range(60):
    x=r.uniform(1050,1270); y=r.uniform(260,840); st.line(x,y,x+r.uniform(4,10),y,W4)
st.poly([(1100,812),(1260,790),(1280,820),(1120,853)],W3,True)
box=[(832,590),(900,600),(994,580),(994,816),(900,830),(832,806)]
st.poly(box,W1,True,occ=True); st.poly([(900,600),(900,830)],W2)
st.poly([(844,610),(892,620),(892,812),(844,800)],W4,True); st.poly([(908,616),(984,598),(984,806),(908,818)],W4,True)
st.poly([(832,590),(866,578),(994,578),(994,580)],W3)
for x in (850,890,964): st.line(x,814,x,853,W3)
# ---- overhead wires from the poles
st.layer("wires")
for (x1,y1,x2,y2,sag) in ((316,40,576,60,30),(316,90,600,30,40),(300,10,440,0,10),(620,40,780,0,10),(622,90,960,10,40),(576,120,420,160,20)):
    st.wire(x1,y1,x2,y2,sag,W4)
st.wire(470,140,520,120,8,W4); st.wire(600,200,540,160,10,W4)
save(st,"tokyo")
