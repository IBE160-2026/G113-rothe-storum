# Reference photo: File:Lancaster Mews, Paddington.jpg by Oxfordian Kissuth (CC BY-SA 3.0), https://commons.wikimedia.org/wiki/File:Lancaster_Mews,_Paddington.jpg
# Lancaster Mews: a cobbled mews of small two-storey houses with dormers, garage doors and pot
# plants, the backs of tall terraces with their chimneys rising behind. Traced in the photo's
# pixels (1280 x 854). The house number and satellite dish are left out.
from streetlib import *
import random
st=Street(1280)
VP=(1110,486)
def toward(p,t): return mix(p,VP,t)

# ---- behind: the backs of the tall terraces, and the block at the end of the mews
st.back()
roof=[(430,18),(470,10),(520,14),(560,62),(600,70),(640,104),(700,140),(740,164),(780,186),(812,206),(850,228),(890,252),(940,282),(968,302)]
st.poly(roof,W2)
r=random.Random(2)
for (x0,y0),(x1,y1) in zip(roof[2:],roof[3:]):                      # chimney stacks and pots
    cx=(x0+x1)/2; cy=(y0+y1)/2; h=24*(1-cx/1400)+6; wd=14*(1-cx/1500)+4
    st.poly([(cx-wd,cy),(cx-wd,cy-h),(cx+wd,cy-h),(cx+wd,cy)],W3,True)
    for k in (-1,0,1): st.line(cx+k*wd*0.6,cy-h,cx+k*wd*0.6,cy-h-6,W4)
for x in range(590,960,26):                                          # rows of small sash windows
    t=(x-560)/420
    for k in range(2):
        y=roof[0][1]+80+t*230+k*36*(1-t*0.6)
        st.poly([(x,y),(x+8*(1-t*.5),y),(x+8*(1-t*.5),y+18*(1-t*.5)),(x,y+18*(1-t*.5))],W4,True)
st.poly([(966,480),(966,306),(1112,296),(1150,330),(1150,480)],W2,True)  # the block at the end
for i in range(6):
    for j in range(6): st.poly([(980+j*25,322+i*25),(990+j*25,322+i*25),(990+j*25,338+i*25),(980+j*25,338+i*25)],W4,True)
st.line(1112,296,1112,290,W3); st.line(1084,300,1084,288,W3)
# far houses down the mews, and the parked cars at the end
st.poly([(850,346),(1060,424),(1060,500),(850,540)],W3)
for x in range(870,1050,30): st.line(x,346+(x-850)*0.37+20,x,540-(x-850)*0.19-10,W4)
for x0,y0,ln in ((968,522,48),(996,516,40),(1026,510,30),(1050,506,24)):
    st.poly([(x0,y0),(x0,y0-14*ln/48),(x0+ln*0.25,y0-24*ln/48),(x0+ln*0.8,y0-24*ln/48),(x0+ln,y0-12*ln/48),(x0+ln,y0)],W4,True)
    st.circle(x0+ln*0.22,y0,5*ln/48,W4); st.circle(x0+ln*0.8,y0,5*ln/48,W4)

# ---- the mews houses on the left, nearest last
st.layer("houses")
def win(x0,y0,x1,y1,w=W3,panes=(2,3)):
    st.poly([(x0,y0),(x1,y0+(x1-x0)*0.12),(x1,y1+(x1-x0)*0.05),(x0,y1)],w,True)
    for i in range(1,panes[0]): xi=x0+(x1-x0)*i/panes[0]; st.line(xi,y0+(xi-x0)*0.12,xi,y1+(xi-x0)*0.05,W4)
    for j in range(1,panes[1]): yj=y0+(y1-y0)*j/panes[1]; st.line(x0,yj,x1,yj+(x1-x0)*0.09,W4)
# 4: cream house with a garage block
st.poly([(725,240),(850,300),(850,570),(725,575)],W2,True,occ=True)
for x in (760,784,806): win(x,350+(x-760)*0.3,x+14,400+(x-760)*0.25,W4,(1,2))
st.poly([(700,430),(850,440),(850,560),(700,572)],W2,True,occ=True); st.line(700,442,850,452,W4)
st.poly([(740,464),(776,466),(776,566),(740,568)],W3,True); st.poly([(816,468),(848,470),(848,546),(816,548)],W3,True)
for x in (726,746,766,792): st.curve(f"M{x} 428 Q{x+8} 412 {x+16} 428",W4)                         # pot plants
for x in (826,846,866): st.curve(f"M{x} 436 Q{x+10} 420 {x+20} 436",W4)
st.poly([(816,470),(848,470)],W4)
# 3: cream house with a boarded balcony
st.poly([(604,220),(728,236),(728,575),(604,580)],W2,True,occ=True)
st.poly([(600,216),(728,236),(724,320),(604,300)],W2,True,occ=True)
for k in range(1,7): st.line(604,216+k*12,726,236+k*12,W4)
win(632,318,656,376,W3,(1,2)); win(676,330,695,386,W4,(1,2))
st.poly([(648,456),(690,458),(690,572),(648,574)],W3,True)
for y in range(470,570,14): st.line(648,y,690,y+1,W4)
# 2: the tiled house with dormers, a trellis and a timber garage door
st.poly([(345,130),(606,262),(606,580),(345,600)],W1,True,occ=True)
for x0,y0,x1,y1 in ((364,48,406,152),(448,90,486,186),(516,128,546,212)):
    st.poly([(x0,y1),(x0,y0),(x1,y0+10),(x1,y1)],W2,True); st.poly([(x0,y0),((x0+x1)/2,y0-14),(x1,y0+10)],W3)
    win(x0+6,y0+14,x1-6,y1-8,W4,(1,2))
st.poly([(330,40),(606,250)],W2)                                          # roof slope behind the dormers
win(400,252,442,330,W3); win(483,276,519,336,W3); win(548,296,574,346,W4,(2,2))
trel=[(365,345),(600,392),(600,420),(365,412)]
st.poly(trel,W3,True); st.hatch(trel,gap=7,angle=45); st.hatch(trel,gap=7,angle=135)
st.poly([(535,436),(601,438),(601,576),(535,578)],W2,True); st.line(568,437,568,577,W3)
for x0 in (540,573):
    for y0 in (446,514): st.poly([(x0,y0),(x0+22,y0),(x0+22,y0+52),(x0,y0+52)],W4,True)
r=random.Random(5)                                                     # the climbing shrub in front
bush=[(340,470),(360,400),(400,356),(450,350),(500,380),(520,450),(515,540),(490,600),(400,610),(350,580)]
st.poly(bush,W2,True,occ=True)
for _ in range(70):
    x=r.uniform(345,515); y=r.uniform(355,605)
    if inside(bush)(x,y): a=st.T(x-7,y); st.d.path(f"M{f(a[0])} {f(a[1])}a{f(7*st.S)} {f(5*st.S)} 0 0 1 {f(14*st.S)} 0",W4)
# 1: the white house with its painted brick and big ground-floor windows
st.layer("near")
st.poly([(0,64),(350,150),(350,640),(0,600)],W1,True,occ=True)
st.poly([(0,0),(345,50),(350,150),(0,64)],W2,True,occ=True)
for k in range(1,4): st.line(0,k*18,345,50+k*30,W4)
win(52,166,140,302,W2,(2,1)); win(212,212,278,326,W2,(2,1))
for x0,x1,y0,y1 in ((56,80,174,296),(102,134,176,296),(216,240,220,320),(248,274,224,322)):
    for y in range(int(y0)+8,int(y1),8): st.line(x0,y,x1,y,W4)         # shutters
for y0,y1 in ((298,304),(328,336)): st.line(40,y0,150,y0+10,W4); st.line(200,y1,290,y1+6,W4)
st.poly([(0,300),(350,356),(350,382),(0,330)],W3,True); st.poly([(0,388),(350,418)],W3)
for x0,x1 in ((0,78),(188,232),(237,285),(290,327)): win(x0,396 if x0 else 394,x1,585,W3,(2,6))
st.poly([(98,466),(176,470),(176,660),(98,656)],W2,True)
for y0,y1 in ((480,560),(570,648)): st.poly([(108,y0),(166,y0+2),(166,y1),(108,y1)],W4,True)
st.poly([(96,400),(178,404),(178,456),(96,452)],W3,True); st.line(137,402,137,454,W4)
r=random.Random(9)
for k in range(90):                                                    # painted brick courses
    x=r.uniform(6,340); y=r.uniform(80,290)
    if not (46<x<146 and 160<y<310) and not (206<x<284 and 206<y<334): st.line(x,y,x+r.uniform(10,22),y+2,W4)
st.poly([(0,600),(350,640)],W2)
# bench, pots and a planter on the pavement
st.poly([(250,608),(360,596)],W3); st.poly([(250,580),(355,570),(358,596)],W3); st.line(254,606,270,662,W3); st.line(350,600,366,646,W3)
st.line(270,624,350,614,W4)
for cx,cy,rw,h in ((50,700,24,40),(410,640,16,26),(228,664,20,50)):
    st.poly([(cx-rw,cy-h),(cx+rw,cy-h),(cx+rw*0.8,cy),(cx-rw*0.8,cy)],W3,True)
    st.curve(f"M{cx-rw} {cy-h} Q{cx-rw*0.6} {cy-h-30} {cx} {cy-h-34} Q{cx+rw*0.7} {cy-h-30} {cx+rw} {cy-h}",W3)
st.poly([(84,660),(140,654),(144,700),(86,704)],W3,True); st.hatch([(84,660),(140,654),(144,700),(86,704)],gap=6,angle=90)

# ---- the cobbled roadway, the pavement and the yellow-brick house on the right
st.layer("street")
st.poly([(0,720),(500,640),(860,548),(1110,512)],W3)
st.poly([(960,854),(1052,640),(1124,516)],W3)
st.cobbles((0,854),(960,854),(1080,516),(1124,516),rows=14,cols=22,seed=4)
st.poly([(1148,530),(1160,854)],W3); st.poly([(1136,534),(1148,854)],W4)
for y in (600,680,760,840): st.line(1124-(y-516)*0.485+8,y,1140+(y-530)*0.04,y,W4)   # paving slabs
st.layer("right")
rw=[(1168,0),(1280,0),(1280,800),(1168,600)]
st.poly(rw,W1,True,occ=True)
for x,yt in ((1200,330),(1238,350)):
    st.poly([(x,yt),(x+26,yt+8),(x+26,780),(x,760)],W2,True)
st.poly([(1194,70),(1258,78),(1258,172),(1194,166)],W2,True); st.hatch([(1194,70),(1258,78),(1258,172),(1194,166)],gap=8,angle=0)
st.line(1186,180,1186,400,W3); st.circle(1186,402,9,W3); st.line(1176,392,1196,392,W4)
st.curve("M1222 30 Q1240 10 1262 24 Q1270 40 1250 44",W4)
st.poly([(1146,606),(1194,604),(1186,690),(1156,694)],W3,True); st.poly([(1196,820),(1280,812),(1280,854),(1196,854)],W3,True)
save(st,"london")
