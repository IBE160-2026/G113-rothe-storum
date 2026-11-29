# Reference photo: File:McElhone Street, Woolloomooloo, New South Wales (25292359593).jpg by Jeremy from Sydney, Australia (CC BY 2.0), https://commons.wikimedia.org/wiki/File:McElhone_Street,_Woolloomooloo,_New_South_Wales_(25292359593).jpg
# McElhone Street, Woolloomooloo: a row of two-storey terrace houses with iron-lace verandas,
# chimneys and potted palms, a sandstone cutting and brick wall with grasses on the right,
# apartment towers and gum trees up the hill. Traced in the photo's pixels (1280 x 853).
# The two people far down the street and the number plates are left out.
from streetlib import *
import random
st=Street(1280)
def R(x0,y0,x1,y1,w=W3,occ=False): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True,occ)
def lace(pts,step=14,w=W4):
    """Cast-iron lace panel: a rail, a bottom rail, balusters and little loops between them."""
    st.poly(pts,W3,True)
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=pts
    n=int(abs(x1-x0)/step)
    for k in range(1,n):
        t=k/n; a=mix(pts[0],pts[1],t); b=mix(pts[3],pts[2],t); st.line(*a,*b,w)
        m=mix(a,b,0.5); st.circle(*m,step*0.28,w)
    st.line(*mix(pts[0],pts[3],0.15),*mix(pts[1],pts[2],0.15),w)
def gum(cx,cy,rx,ry,seed):
    lib.leafy(st.d,*st.T(cx,cy),rx*st.S,ry*st.S,seed=seed)

# ---- up the hill: apartment towers and gum trees
st.back()
for x0,y0,x1,y1,c,rw in ((205,405,245,480,2,6),(245,360,315,470,3,8),(318,298,430,420,5,10),(368,380,445,420,3,3)):
    R(x0,y0,x1,y1,W2)
    for i in range(rw):
        for j in range(c): R(x0+6+j*(x1-x0-8)/c,y0+8+i*(y1-y0-10)/rw,x0+6+j*(x1-x0-8)/c+(x1-x0)/c*0.5,y0+8+i*(y1-y0-10)/rw+(y1-y0)/rw*0.4,W4)
st.poly([(318,298),(374,292),(430,306)],W3)
gum(470,330,70,60,1); gum(610,245,80,60,2); gum(770,175,80,60,3); gum(140,510,90,40,4)
for x,y0,y1 in ((610,290,330),(770,220,280),(470,370,400)): st.line(x,y0,x,y1,W3)
# down the street: the far terraces and cars
st.poly([(150,650),(150,540),(230,500),(310,480),(310,650)],W3)
for x in range(160,300,24): R(x,560+(x-160)*-0.1,x+10,590+(x-160)*-0.1,W4)
st.poly([(230,500),(300,480),(306,486)],W4)
for x0,y0,ln in ((100,660,36),(132,656,32),(160,652,38)):
    st.poly([(x0,y0),(x0,y0-12),(x0+ln*0.2,y0-22),(x0+ln*0.75,y0-22),(x0+ln,y0-12),(x0+ln,y0)],W4,True)
lib.leafy(st.d,*st.T(28,550),30*st.S,100*st.S,seed=9)
st.line(92,640,92,550,W4); st.curve("M92 552Q80 540 62 544",W4)
# ---- the pale house with the hipped roof
st.layer("mid")
st.poly([(310,650),(310,456),(470,370),(505,376),(505,650)],W2,True,occ=True)
st.poly([(316,456),(470,370),(508,440)],W2)
for k in range(1,8): st.line(316+k*20,456-k*10.7,330+k*24,456-k*1,W4)
for x0,y0,x1,y1 in ((318,500,328,560),(356,486,372,558),(376,484,388,556),(318,586,330,640),(376,584,388,640)): R(x0,y0,x1,y1,W3)
st.poly([(320,588),(356,566),(366,590)],W3); R(404,582,442,644,W3)
for x in range(410,442,8): st.line(x,584,x,642,W4)
# ---- the terrace with verandas
st.layer("terrace")
front=[(500,750),(500,372),(720,236),(960,150),(1060,240),(1060,760)]
st.poly(front,W1,True,occ=True)
st.poly([(500,372),(560,350),(800,240),(980,160),(1010,200)],W2)
for k in range(1,10): st.line(560+k*24,350-k*11,600+k*24,370-k*11,W4)   # corrugated iron
for x0,y0,h in ((484,316,60),(708,192,50),(886,76,74)):                     # chimneys
    R(x0,y0,x0+40 if x0<700 else x0+52,y0+h,W2); st.line(x0-4,y0,x0+(44 if x0<700 else 56),y0,W3)
    for k in range(2): R(x0+8+k*16,y0-12,x0+16+k*16,y0,W4)
for x,y in ((575,352),(675,282),(815,226)): st.poly([(x,y+30),(x,y-20),(x+18,y-28),(x+18,y+24)],W2)   # party-wall parapets
st.line(688,50,688,262,W3); st.line(696,50,696,258,W3)                      # flagpole
lace([(512,468),(674,450),(674,522),(512,528)]); lace([(692,404),(820,392),(820,480),(692,484)]); lace([(836,372),(1024,354),(1024,468),(836,476)],16)
for y0,y1 in ((498,520),(484,496)): st.line(690,y1,1020,y0-34,W3)
for x0,x1,yt,yb in ((820,836,280,752),(1020,1060,240,762),(674,692,380,500)):
    st.poly([(x0,yb),(x0,yt),(x1,yt),(x1,yb)],W2,True)
st.poly([(500,384),(690,290),(1010,210)],W3); st.poly([(500,400),(690,306),(1010,224)],W4)
st.curve("M960 300L962 360L1004 360L1004 300Z",W3); st.line(982,300,982,360,W4)
R(770,546,810,646,W3); st.hatch([(772,548),(808,548),(808,644),(772,644)],gap=7,angle=90)
R(908,518,950,652,W2); st.hatch([(910,550),(948,550),(948,650),(910,650)],gap=6,angle=45); st.hatch([(910,550),(948,550),(948,650),(910,650)],gap=6,angle=135)
R(998,534,1026,658,W3); for_=[st.line(998,y,1026,y,W4) for y in range(546,656,10)]
st.circle(962,578,6,W4)
for x0,x1,y0,y1 in ((890,1026,650,746),(760,822,650,726)):
    st.line(x0,y0+10,x1,y0+10,W3); st.line(x0,y1-6,x1,y1-6,W3)
    for x in range(x0,x1,8): st.line(x,y0+4,x,y1,W4)
st.line(842,640,846,730,W3); st.line(1028,486,1032,782,W3)
# palms and pot plants in front of the terrace
st.layer("plants")
r=random.Random(6)
def palm(cx,cy,n,ln,seed):
    rr=random.Random(seed)
    for _ in range(n):
        a=rr.uniform(3.3,6.1); x1=cx+ln*math.cos(a); y1=cy+ln*0.7*math.sin(a)
        st.curve(f"M{cx} {cy}Q{(cx+x1)/2} {min(cy,y1)-24} {x1} {y1}",W3)
        for k in range(1,6):
            t=k/6; px=cx+(x1-cx)*t; py=cy+(y1-cy)*t-14*math.sin(t*math.pi)
            st.line(px,py,px+rr.uniform(-10,10),py+rr.uniform(8,16),W4)
palm(600,470,10,90,1); palm(700,540,9,80,2); palm(820,480,6,50,3)
for x,y in ((600,470),(700,540)): st.line(x,y,x+6,700,W3)
for x0 in range(556,780,30):
    h=r.uniform(26,40); st.poly([(x0,742),(x0+4,742-h),(x0+22,742-h),(x0+26,742)],W3,True,occ=True)
    for _ in range(5):
        x=x0+13+r.uniform(-14,14); st.curve(f"M{x0+13} {742-h}Q{x} {742-h-30} {x+r.uniform(-12,12)} {742-h-r.uniform(30,70)}",W4)
for _ in range(40):
    x=r.uniform(520,580); y=r.uniform(540,700); st.curve(f"M{x-6} {y}Q{x} {y-8} {x+6} {y}",W4)
st.poly([(912,682),(970,678),(972,772),(916,772)],W2,True,occ=True); st.line(908,690,974,686,W3)
# ---- right: brick wall, sandstone cutting and overhanging grasses
st.layer("cutting")
wall=[(1060,240),(1280,190),(1280,700),(1060,720)]
st.poly(wall,W1,True,occ=True)
for y in range(250,700,16):
    st.line(1064,y+6,1280,y-(1280-1060)*0.05,W4)
    off=(y//16)%2*14
    for x in range(1070+off,1280,28): st.line(x,y+6-(x-1060)*0.05,x,y+22-(x-1060)*0.05,W4)
rock=[(1060,760),(1080,730),(1100,600),(1150,550),(1220,530),(1280,540),(1280,810),(1200,800),(1100,790)]
st.poly(rock,W1,True,occ=True)
for pts in (((1110,640),(1170,610),(1240,640)),((1100,720),(1160,690),(1230,720),(1280,700)),((1150,560),(1180,600),(1170,680))):
    st.poly(list(pts),W3)
st.hatch([(1180,600),(1280,580),(1280,700),(1200,720)],gap=8,angle=60)
grass=[(960,0),(1280,0),(1280,250),(1220,300),(1160,250),(1080,240),(1000,200),(970,100)]
st.poly(grass,W2,True,occ=True)
for _ in range(110):
    x=r.uniform(970,1280); y=r.uniform(10,260)
    if inside(grass)(x,y):
        ln=r.uniform(30,70); dx=r.uniform(-30,30)
        st.curve(f"M{x} {y}Q{x+dx*0.3} {y-ln*0.6} {x+dx} {y-ln}",W4)
# ---- the street: kerb, gutter and the two parked cars
st.layer("street")
st.poly([(486,726),(900,766),(1150,820),(1280,834)],W2); st.poly([(486,736),(900,776),(1150,830)],W4)
st.poly([(0,662),(150,654),(330,708),(486,726)],W3)
st.poly([(820,826),(870,826)],W4); st.poly([(1020,826),(1080,832)],W4)
def car(x0,y0,x1,y1,w):
    L=x1-x0; h=y1-y0
    st.poly([(x0,y1-h*0.2),(x0+L*0.04,y0+h*0.45),(x0+L*0.22,y0+h*0.38),(x0+L*0.34,y0+h*0.04),(x0+L*0.8,y0),(x0+L*0.92,y0+h*0.4),(x1,y0+h*0.5),(x1,y1-h*0.2)],w,True,occ=True)
    st.poly([(x0+L*0.28,y0+h*0.38),(x0+L*0.38,y0+h*0.1),(x0+L*0.78,y0+h*0.08),(x0+L*0.86,y0+h*0.38)],W4,True)
    st.line(x0+L*0.1,y0+h*0.62,x0+L*0.32,y0+h*0.6,W4); st.line(x0+L*0.68,y0+h*0.6,x0+L*0.92,y0+h*0.62,W4)
    for u in (0.12,0.86): st.circle(x0+L*u,y1-h*0.14,h*0.15,w)
car(236,650,330,706,W3); car(338,642,488,742,W2)
save(st,"sydney")
