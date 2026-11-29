# Reference photo: File:Lower bushwick ave.jpg by Noremacmada at English Wikipedia (Public domain), https://commons.wikimedia.org/wiki/File:Lower_bushwick_ave.jpg
# Lower Bushwick Avenue, Brooklyn: brick and painted-brick apartment houses with round corner
# towers, arched windows and iron fire escapes, a row of brownstones behind a street tree, a
# traffic signal and parked cars. Traced in the photo's pixels (1280 x 958). Signs and plates are left out.
from streetlib import *
import random
st=Street(1280)
def R(x0,y0,x1,y1,w=W3,occ=False): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True,occ)
def awin(x0,y0,x1,y1,w=W3):
    """Round-headed window with a hood moulding."""
    r=(x1-x0)/2
    st.curve(f"M{x0} {y1}L{x0} {y0+r}Q{x0} {y0} {x0+r} {y0}Q{x1} {y0} {x1} {y0+r}L{x1} {y1}Z",w)
    st.curve(f"M{x0-5} {y0+r+4}Q{x0-5} {y0-6} {x0+r} {y0-6}Q{x1+5} {y0-6} {x1+5} {y0+r+4}",W4)
    st.line(x0,y0+(y1-y0)*0.55,x1,y0+(y1-y0)*0.55,W4); st.line(x0-4,y1+4,x1+4,y1+4,W4)
def cornice(pts,h=16,w=W2):
    st.poly(pts,w); st.poly([(x,y+h) for x,y in pts],W4)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=int(abs(x1-x0)/10)
        for k in range(n): x=x0+(x1-x0)*(k+0.5)/n; y=y0+(y1-y0)*(k+0.5)/n; st.line(x,y+4,x,y+h-3,W4)
def escape(x0,x1,ys,w=W4):
    """An iron fire escape: a balcony at each floor, a zigzag of stairs between them."""
    for i,y in enumerate(ys):
        R(x0,y-22,x1,y,w); st.line(x0,y-14,x1,y-14,W4)
        for x in range(int(x0)+6,int(x1),8): st.line(x,y-22,x,y,W4)
        if i+1<len(ys):
            y2=ys[i+1]-22
            a,b=(x0+8,x1-8) if i%2==0 else (x1-8,x0+8)
            st.line(a,y,b,y2,W3); st.line(a+4,y,b+4,y2,W4)
            for k in range(1,8): t=k/8; st.line(a+(b-a)*t,y+(y2-y)*t,a+4+(b-a)*t,y+(y2-y)*t,W4)

# ---- behind: the brownstones down the avenue
st.back()
st.poly([(110,700),(110,450),(150,440),(380,560),(380,700)],W2)
for x0,y0 in ((130,456),(170,452),(210,468)):
    for k in range(4): R(x0+k*2,y0+k*58,x0+k*2+14,y0+k*58+34,W4)
for x0 in (230,300): st.poly([(x0,600),(x0+10,572),(x0+70,572),(x0+80,600)],W3); st.poly([(x0,700),(x0+30,620),(x0+60,620),(x0+80,700)],W3)
for x0 in (240,312):
    for k in range(6): st.line(x0+k*5,700-k*13,x0+k*5+40,700-k*13,W4)
st.poly([(380,700),(380,580),(470,566),(470,700)],W2,True)
for x in (392,420,446): R(x,600,x+14,650,W4)
st.poly([(470,700),(470,566),(630,540),(630,700)],W2,True)
for x in (490,518,546,576,600): R(x,566,x+14,610,W4); R(x,630,x+14,680,W4)
# ---- the red brick house with two towers and its fire escape
st.layer("red")
st.poly([(636,760),(636,240),(745,236),(770,196),(875,192),(875,760)],W1,True,occ=True)
cornice([(636,226),(690,216),(745,222)],22,W1); cornice([(770,186),(820,174),(872,184)],26,W1)
st.line(745,236,745,760,W2); st.line(770,196,770,760,W3)
for y in (320,440,570,700): st.line(636,y,745,y-4,W3); st.line(770,y-10,875,y-8,W3); st.line(745,y-4,770,y-10,W4)
for x0,x1 in ((656,676),(700,720)):
    for y0 in (300,404,512,626): awin(x0,y0,x1,y0+58,W3 if x0<690 else W4)
for x0,x1 in ((814,846),(784,800)):
    for y0 in (256,372,492,620): awin(x0,y0,x1,y0+64,W3)
escape(706,792,[350,468,586],W4)
st.curve("M732 724L732 640Q756 612 780 640L780 724Z",W2); st.hatch([(736,650),(776,650),(776,722),(736,722)],gap=7,angle=90)
for k in range(5): st.line(680+k*4,724+k*8,770,724+k*8,W4)
st.line(672,700,672,760,W3); st.line(796,690,796,780,W3)
# ---- the white painted-brick house with the round corner tower
st.layer("white")
st.poly([(875,760),(875,180),(1000,160),(1120,130),(1120,96),(1240,96),(1280,140),(1280,760)],W1,True,occ=True)
cornice([(875,172),(1000,152),(1120,126)],16,W2); cornice([(1120,90),(1180,82),(1240,92)],20,W1)
st.line(1240,96,1240,760,W2); st.line(1120,126,1120,760,W3)
for y in (318,438,560): st.line(875,y,1120,y-30,W3); st.line(1120,y-30,1280,y-20,W3); st.line(875,y+10,1120,y-20,W4)
for i,y0 in enumerate((236,354,480)):
    for x0,x1 in ((900,924),(958,976),(1012,1030),(1040,1060)): awin(x0,y0-i*0-(x0-900)*0.08,x1,y0+62-(x0-900)*0.08,W3)
    awin(1136,y0-58+i*2,1166,y0+20+i*4,W2); awin(1236,y0-40,1252,y0+24,W3)
st.line(1100,200,1100,560,W4)
escape(966,1104,[300,412,524],W4)
for k in range(6): st.line(940+k*4,740+k*8,1030,740+k*8,W4)
R(1100,720,1280,760,W4)
# ---- trees in front: the big one in the middle, one on the left, one on the right
st.layer("trees")
d=st.d
lib.leafy(d,*st.T(430,430),170*st.S,180*st.S,seed=3)
lib.leafy(d,*st.T(70,520),90*st.S,120*st.S,seed=5)
lib.leafy(d,*st.T(1080,620),190*st.S,90*st.S,seed=7)
for x,y0,y1 in ((412,600,752),(30,600,660),(1042,690,790)):
    st.poly([(x-6,y1),(x-4,y0),(x+4,y0),(x+6,y1)],W2,occ=True)
# ---- the street: kerb, lane lines, the signal pole, a lamp and two cars
st.layer("street")
st.poly([(190,706),(600,760),(1010,840)],W2); st.poly([(100,702),(190,706)],W3)
st.poly([(0,722),(430,808)],W3); st.poly([(0,730),(420,812)],W3)
st.poly([(0,800),(560,804)],W3); st.poly([(0,826),(760,818)],W3); st.poly([(0,900),(1000,842)],W3)
st.poly([(0,930),(80,958)],W3)
for x0 in range(520,780,60): st.line(x0,796,x0+30,796,W4)
R(440,690,540,738,W3); st.line(440,700,540,700,W4)
for x in (548,566,584,602,620): R(x,708,x+14,738,W4)
R(678,756,720,800,W3); R(364,728,410,756,W4)
st.poly([(864,815),(866,440),(880,440),(880,815)],W2,True,occ=True); st.poly([(846,815),(898,815)],W3)
st.poly([(880,450),(990,358)],W3); st.poly([(880,470),(990,370)],W4)
for x0 in (946,990): R(x0,388,x0+30,454,W2)
for x0 in (946,990):
    for k in range(3): st.circle(x0+15,400+k*20,7,W4)
R(884,646,916,676,W3); R(866,598,896,618,W3)
st.poly([(0,90),(60,92),(140,100),(196,120)],W2); st.poly([(180,118),(228,128),(222,146),(186,140)],W2,True)
def car(x0,y0,x1,y1,w=W2):
    h=y1-y0; L=x1-x0
    st.poly([(x0,y1-h*0.25),(x0+L*0.04,y0+h*0.42),(x0+L*0.3,y0+h*0.38),(x0+L*0.42,y0),(x0+L*0.78,y0),(x0+L*0.92,y0+h*0.38),(x1,y0+h*0.48),(x1,y1-h*0.25)],w,True,occ=True)
    st.poly([(x0+L*0.34,y0+h*0.38),(x0+L*0.45,y0+h*0.08),(x0+L*0.6,y0+h*0.08),(x0+L*0.6,y0+h*0.38)],W4,True)
    st.poly([(x0+L*0.64,y0+h*0.38),(x0+L*0.64,y0+h*0.08),(x0+L*0.76,y0+h*0.08),(x0+L*0.86,y0+h*0.38)],W4,True)
    for u in (0.2,0.8): st.circle(x0+L*u,y1-h*0.22,h*0.22,w); st.circle(x0+L*u,y1-h*0.22,h*0.1,W4)
st.layer("cars"); car(48,668,196,742,W3); car(1000,764,1380,900,W2)
save(st,"new-york")
