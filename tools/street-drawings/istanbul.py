# Reference photo: File:Balat houses.jpg by Antoloji (CC BY-SA 4.0), https://commons.wikimedia.org/wiki/File:Balat_houses.jpg
# Balat: a row of narrow, tall town houses with projecting bay windows (cumba), moulded window
# frames, iron balconies and roof terraces with potted trees. Traced in the photo's pixels
# (1280 x 960). The flag, house numbers, meters and the car in the corner are left out.
from streetlib import *
import random
st=Street(1280)
def R(x0,y0,x1,y1,w=W3,occ=False): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True,occ)
def win(x0,y0,x1,y1,w=W3,ped=False,grille=False,arch=False):
    """Window with a moulded frame, a sash cross, and optionally a pediment or an iron grille."""
    R(x0-6,y0-6,x1+6,y1+6,W4); R(x0,y0,x1,y1,w)
    if grille:
        for x in range(int(x0)+8,int(x1),9): st.line(x,y0,x,y1,W4)
        for y in range(int(y0)+14,int(y1),16): st.line(x0,y,x1,y,W4)
        if arch: st.curve(f"M{x0} {y0+30}Q{(x0+x1)/2} {y0-6} {x1} {y0+30}",W4)
    else:
        xm=(x0+x1)/2; st.line(xm,y0,xm,y1,W4); st.line(x0,y0+(y1-y0)*0.3,x1,y0+(y1-y0)*0.3,W4)
    st.line(x0-12,y1+10,x1+12,y1+10,W3)
    if ped: st.curve(f"M{x0-8} {y0-8}Q{(x0+x1)/2} {y0-34} {x1+8} {y0-8}",W3); st.circle((x0+x1)/2,y0-18,4,W4)
def band(x0,x1,y,h=16,w=W3): st.line(x0,y,x1,y,w); st.line(x0,y+h,x1,y+h,W4)
def bay(x0,x1,y0,y1,w=W2):
    """A projecting bay: its front, the sloping underside and small brackets."""
    st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True)
    st.poly([(x0,y1),(x0+20,y1+34),(x1-20,y1+34),(x1,y1)],W3)
    for x in (x0+30,(x0+x1)/2,x1-30): st.poly([(x-6,y1+34),(x-6,y1+54),(x+6,y1+54),(x+6,y1+34)],W4)
def rail(x0,x1,y0,y1,ornate=True):
    R(x0,y0,x1,y1,W3); st.line(x0,y0+6,x1,y0+6,W4)
    for x in range(int(x0)+8,int(x1),12):
        st.line(x,y0+6,x,y1,W4)
        if ornate: st.curve(f"M{x} {y1-6}Q{x+6} {y1-18} {x+12} {y1-6}",W4)
def treelets(x0,x1,y,n,seed):
    r=random.Random(seed)
    for k in range(n):
        x=x0+(k+0.5)*(x1-x0)/n; h=r.uniform(40,70)
        st.line(x,y,x+r.uniform(-6,6),y-h,W4)
        for j in range(5):
            yy=y-h*(0.3+j*0.14); s=r.choice((-1,1))
            st.curve(f"M{x} {yy}Q{x+s*10} {yy-10} {x+s*16} {yy-4}",W4)

# ---- A: the dark green house on the left, with an ivy-covered ground floor
st.poly([(20,860),(20,150),(50,135),(160,112),(275,145),(232,170),(232,860)],W2,True)
st.poly([(40,150),(160,124),(262,152)],W3); st.poly([(58,156),(260,158)],W4)
for x0,x1 in ((66,104),(132,184),(206,246)): win(x0,182,x1,250,W3)
rail(66,190,204,256,False)
band(20,232,276); bay(20,228,296,405); band(20,228,440)
win(66,306,134,400,W3); win(180,302,224,400,W4); win(36,320,54,400,W4)
win(40,496,100,610,W3); win(150,504,200,610,W3)
r=random.Random(11)
ivy=[(0,470),(70,470),(140,520),(200,610),(210,700),(180,800),(120,850),(0,860)]
for _ in range(160):
    x=r.uniform(0,210); y=r.uniform(470,860)
    if inside(ivy)(x,y): st.curve(f"M{x-6} {y}Q{x} {y-7} {x+6} {y}",W4)
R(60,712,170,832,W3); st.hatch([(60,712),(170,712),(170,832),(60,832)],gap=9,angle=90)
# ---- B: the orange house with two bays and a roof terrace
st.poly([(232,900),(232,260),(478,260),(478,900)],W2,True)
rail(262,416,206,252); st.poly([(416,232),(478,232),(478,252)],W3)
band(288,482,252,14,W2)
bay(242,482,290,420); win(306,300,376,400,W3,ped=True); win(424,326,470,414,W3); win(252,326,290,414,W4)
band(222,488,438)
bay(222,476,480,630); win(290,492,360,604,W3); win(410,506,460,610,W3); win(230,510,270,614,W4)
st.circle(332,470,10,W4)
R(196,708,276,900,W2); st.hatch([(204,716),(268,716),(268,892),(204,892)],gap=10,angle=90)
win(306,716,366,826,W3,grille=True,arch=True); win(396,716,450,826,W3,grille=True,arch=True)
R(280,840,392,900,W3)
for k in range(8): st.line(280,846+k*7,392,846+k*7,W4)                  # brick plinth
st.curve("M290 850Q312 830 334 850Q350 834 366 850",W4)
# ---- C: the blue house, the tallest, with a balustraded roof terrace
st.poly([(476,960),(476,148),(498,140),(796,140),(808,148),(808,960)],W1,True)
rail(504,788,88,126); treelets(510,740,90,6,3); band(498,796,126,16,W2)
win(526,168,584,238,W3); win(612,170,680,238,W3); win(702,168,770,236,W3); rail(588,200,698,246)
band(580,708,248,24,W3)
win(522,330,580,430,W3,ped=True); win(606,298,680,410,W3,ped=True); win(710,322,776,430,W3,ped=True)
band(490,800,460); bay(580,708,470,738)
win(512,548,578,664,W3,ped=True); win(604,518,688,664,W3,ped=True); win(716,548,780,664,W3,ped=True)
band(476,808,736,14,W2)
R(498,806,568,960,W2); st.hatch([(504,812),(562,812),(562,956),(504,956)],gap=9,angle=90); st.line(533,806,533,960,W3)
win(602,822,690,934,W3,grille=True); win(738,822,800,934,W3,grille=True)
for x in (492,800): st.line(x,140,x,800,W4)                              # downpipes
# ---- D: the yellow house with the corner balcony
st.poly([(808,960),(808,212),(1016,212),(1016,240),(1032,240),(1100,960)],W2,True)
rail(800,1010,170,206); treelets(806,990,172,5,5); band(800,1016,206,14,W2)
win(852,238,906,304,W3); win(922,238,974,304,W3); st.curve("M876 296Q882 288 890 296M944 296Q950 288 958 296",W4)
win(826,392,876,490,W3); win(898,386,954,490,W3); win(972,392,1024,490,W3); rail(878,456,996,518)
st.circle(918,370,9,W4); band(816,1066,530); bay(830,1070,560,700)
win(836,584,886,698,W3); win(918,572,1000,698,W3); win(1012,584,1056,698,W3)
band(820,1090,754,14,W3); st.circle(968,734,9,W4)
st.curve("M840 960L840 840Q878 790 916 840L916 960Z",W2); st.hatch([(846,850),(910,850),(910,956),(846,956)],gap=9,angle=90)
win(936,804,1004,920,W3,grille=True); win(1018,804,1086,920,W3,grille=True)
# ---- E: the pale green house on the right, with a gable and a box balcony
st.poly([(1100,960),(1032,240),(1030,236),(1155,176),(1272,214),(1280,240),(1280,960)],W2,True)
st.poly([(1040,240),(1155,188),(1262,222)],W3); st.poly([(1090,226),(1218,226)],W4)
win(1052,268,1090,340,W3); win(1116,268,1176,354,W3); win(1186,268,1230,340,W3); rail(1088,306,1254,362)
bay(1086,1268,362,380)
for x0,y0,x1,y1 in ((1076,418,1116,500),(1136,412,1166,514),(1180,402,1230,500),(1240,416,1270,520)): win(x0,y0,x1,y1,W3)
band(1076,1280,552,20,W2)
for x0,y0,x1,y1 in ((1100,612,1150,726),(1172,612,1200,726),(1216,602,1264,720)): win(x0,y0,x1,y1,W3)
band(1100,1280,766,18,W2)
R(1126,820,1210,960,W2); win(1226,830,1268,940,W3,grille=True)
st.line(1100,620,1106,960,W4); st.line(1258,240,1262,620,W4)
# ---- the pavement
st.line(0,940,1280,948,W3)
save(st,"istanbul")
