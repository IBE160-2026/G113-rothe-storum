# Reference photo: File:Via della Scala Trastevere.jpg by Jensens (Public domain), https://commons.wikimedia.org/wiki/File:Via_della_Scala_Trastevere.jpg
# Via della Scala in Trastevere: a narrow cobbled lane between ochre houses with wooden
# shutters, window boxes, iron lanterns on brackets and big potted plants by the doors.
# Traced in the photo's pixels (1000 x 978), cropped from row 80. The person in the lane and
# the shop sign are left out.
from streetlib import *
import random
st=Street(1000,y0=80)
op=OnePoint(st,(652,690))
def shutters(x, xl, xr, yt, yb, w=W3, slats=True):
    pts,(z0,z1,h0,h1)=op.wall_win(x,xl,xr,yt,yb,w)
    zm=(z0+z1)/2; op.vline(x,zm,h0,h1,W4)
    if slats:
        n=int((yb-yt)/12)
        for k in range(1,n): op.hline(x,z0,z1,h0+(h1-h0)*k/n,W4)
    return z0,z1,h0,h1
def plant_hang(x0,y0,n=6,ln=90,seed=1):
    r=random.Random(seed)
    for k in range(n):
        x=x0+r.uniform(-14,14); ln_=ln*r.uniform(0.5,1)
        st.curve(f"M{x} {y0}Q{x+r.uniform(-12,12)} {y0+ln_/2} {x+r.uniform(-8,8)} {y0+ln_}",W4)
        for j in range(3): yy=y0+ln_*(j+1)/4; st.curve(f"M{x} {yy}Q{x+7} {yy-6} {x+12} {yy+2}",W4)

# ---- far end: the house that closes the lane, distant houses, café umbrellas
st.back()
st.poly([(606,700),(606,452),(640,448),(640,520),(690,530),(690,700)],W2,True)
st.poly([(606,518),(654,514),(690,530)],W3)
for i in range(3):
    for j in range(3): st.poly([(614+j*24,545+i*42),(622+j*24,545+i*42),(622+j*24,568+i*42),(614+j*24,568+i*42)],W4,True)
st.poly([(690,690),(690,460),(722,452),(722,690)],W3)
st.curve("M656 662Q690 646 722 662Z",W3); st.line(690,662,690,700,W4)

# ---- left: the row of ochre houses
st.layer("left")
st.poly([op.P(0,1.0,890),op.P(0,op.z_at(0,606),890)],W2)                       # foot of the wall
st.poly([(375,80),(400,100),(462,180),(526,214),(560,300),(600,396),(606,420)],W1)  # eaves against the sky
for x,y in ((290,80),(450,80)): st.line(x,y,x+4,890-(x-0)*0.31,W3)              # house divisions
st.line(530,214,532,700,W3)
for x,xl,xr,yt,yb in ((0,36,84,0,212),(0,122,164,62,266),(0,252,280,186,340),(0,340,360,46,198),(0,346,362,326,470),
                      (0,388,404,140,252),(0,390,408,388,500),(0,416,430,410,520),(0,436,446,430,530)):
    shutters(x,xl,xr,yt,yb,W3 if xl<300 else W4)
for xl,xr,yt in ((450,460,250),(466,476,262),(482,490,272),(498,506,282),(456,466,420),(472,480,428),(488,496,436)):
    op.wall_win(0,xl,xr,yt,yt+90,W4)
    z=op.z_at(0,xl); st.curve(f"M{xl} {yt}Q{(xl+xr)/2} {yt-14} {xr} {yt+(xr-xl)*0.3}",W4)
for xl in range(536,600,14): op.wall_win(0,xl,xl+7,330+(xl-536)*0.8,380+(xl-536)*0.7,W4)
for xl in range(536,600,14): op.wall_win(0,xl,xl+7,440+(xl-536)*0.6,490+(xl-536)*0.5,W4)
op.wall_win(0,42,76,466,636,W3); st.hatch([(44,470),(74,474),(74,632),(44,636)],gap=8,angle=90)
st.curve("M128 800L128 500Q166 430 206 500L206 800",W2); st.curve("M138 800L138 690Q166 670 196 690L196 800",W4)
op.wall_win(0,254,272,640,790,W3); op.wall_win(0,342,358,690,760,W4); op.wall_win(0,410,424,630,720,W4)
for x,y in ((52,250),(132,296),(262,372)):                                        # window boxes with trailing plants
    st.poly([(x,y),(x+38,y+6),(x+36,y+22),(x+2,y+18)],W3,True); plant_hang(x+18,y+20,6,100 if x<100 else 70,x)
    st.curve(f"M{x} {y}Q{x+10} {y-24} {x+20} {y}Q{x+30} {y-26} {x+38} {y+6}",W4)
for x in (372,388,404,420): st.curve(f"M{x} 610Q{x+6} 600 {x+12} 610",W4); st.line(x+6,600,x+6,596,W4)   # small wall lamps
# the café awning (no lettering) and its table
st.poly([(456,640),(462,618),(552,626),(560,650)],W2,True); st.line(456,640,560,650,W3)
st.line(508,656,508,750,W3); st.poly([(500,712),(540,712),(540,750),(500,750)],W4,True)

# ---- potted plants by the doors
st.layer("plants")
r=random.Random(4)
def pot(x0,y0,x1,y1):
    st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],W2,True,occ=True); st.line(x0,y0+8,x1,y0+8,W4)
def leaves(cx,cy,n,rx,ry,seed):
    rr=random.Random(seed)
    for _ in range(n):
        a=rr.uniform(3.4,6.0); ln=rr.uniform(0.5,1)
        x1=cx+rx*ln*math.cos(a); y1=cy+ry*ln*math.sin(a)
        st.curve(f"M{cx} {cy}Q{(cx+x1)/2} {min(cy,y1)-20} {x1} {y1}",W3 if rx>80 else W4)
pot(124,808,198,870); pot(216,812,278,872); pot(436,750,494,772)
leaves(160,800,22,120,240,1); leaves(250,800,14,70,100,2); leaves(300,760,18,120,260,3); leaves(465,748,12,40,90,4)
for _ in range(40):
    x=r.uniform(290,390); y=r.uniform(790,880); st.curve(f"M{x-6} {y}Q{x} {y-8} {x+6} {y}",W4)

# ---- right: the near house with shutters, an iron gate and the lanterns
st.layer("right")
rq=[(840,80),(1000,80),(1000,978),(850,978)]
st.poly(rq,W1,True,occ=True)
st.poly([(760,80),(840,80)],W3); st.poly([(780,190),(830,140)],W4)
for x0,x1,y0,y1 in ((826,860,80,240),(886,920,80,110)):
    st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],W2,True)
    for y in range(int(y0)+10,int(y1),10): st.line(x0,y,x1,y,W4)
st.poly([(864,576),(918,560),(918,960),(864,940)],W2,True); st.hatch([(866,580),(916,566),(916,956),(866,938)],gap=7,angle=90)
for y in range(620,940,40): st.line(864,y,918,y-12,W4)
st.poly([(866,528),(916,526),(918,560),(864,576)],W3)
st.poly([(972,378),(1000,376),(1000,660),(972,660)],W2,True); st.hatch([(974,380),(998,380),(998,656),(974,656)],gap=7,angle=90); st.hatch([(974,380),(998,380),(998,656),(974,656)],gap=9,angle=0)
# far right houses toward the end
st.poly([(760,80),(760,770),(840,780)],W2)
for xl,yt in ((798,310),(798,470)): st.poly([(xl,yt),(812,yt-6),(812,yt+110),(xl,yt+116)],W3,True)
st.curve("M790 640Q804 560 820 640L820 770L790 770Z",W3)
st.poly([(722,600),(760,592)],W4)
for x0,y0 in ((730,650),(796,650)): st.poly([(x0,y0+40),(x0+10,y0),(x0+36,y0-6),(x0+48,y0+30),(x0+40,y0+100),(x0+4,y0+104)],W3,True,occ=False)
# lanterns on scrolled iron brackets
st.poly([(650,30),(658,20),(702,20),(710,30),(700,100),(660,100)],W2,True); st.poly([(650,30),(710,30)],W3); st.line(680,100,680,112,W3)
st.curve("M706 106Q760 96 826 104",W3); st.curve("M720 104Q740 130 760 112Q780 96 800 122Q812 134 826 128",W4)
st.poly([(690,412),(712,412),(708,444),(694,444)],W3,True); st.curve("M712 432Q736 444 762 452",W4)
st.poly([(698,520),(712,520),(710,538),(700,538)],W4,True)

# ---- the cobbled lane
st.layer("street")
st.poly([(0,900),(400,790),(620,712)],W2); st.poly([(910,978),(840,790),(740,712),(700,702)],W2)
setts(st,(0,960),(900,978),(620,706),(710,704),rows=16,per_row=20,seed=7)
st.poly([(648,846),(736,846),(744,860),(652,862)],W3,True)
save(st,"rome")
