# Reference photo: File:Amagertorv (37848125536).jpg by Jorge Láscar from Melbourne, Australia (CC BY 2.0), https://commons.wikimedia.org/wiki/File:Amagertorv_(37848125536).jpg
# Detail photo for the café ground floor: File:20190520 Cafe Norden Kopenhamn 0009 (47933993316).jpg by Johan Wessman / News Oresund (CC BY 2.0), https://commons.wikimedia.org/wiki/File:20190520_Cafe_Norden_Kopenhamn_0009_(47933993316).jpg
# Amagertorv on Strøget: the Stork Fountain on its octagonal basin, the white corner house on the left
# (its ground floor dressed after Café Norden: granite piers, awnings, globe lamps on brackets, iron
# railings), Strøget running away behind, the red Renaissance house with its curly gables and copper
# roof, and the white house with dormers on the right. Laid out after the photo (1280 x 853 pixels)
# and drawn as an ink illustration after the approved recipe. People, shop names, the van and the
# pigeons are left out; the sign bands are blank.
from streetlib import *
import random
st=Street(1280,x0=-10,x1=1290,top=16)
R=random.Random(11)
VP=(470,470)
op=OnePoint(st,VP)
def R4(x0,y0,x1,y1,w=W3,occ=False): st.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],w,True,occ)
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def bird(x,y,s=1): st.curve(f"M{x-9*s} {y-2*s}Q{x-4*s} {y-7*s} {x} {y}Q{x+4*s} {y-8*s} {x+10*s} {y-3*s}",W4)
def skew(q,sl):
    """A window on a facade whose horizontals slope sl px per px."""
    (x0,y0),(x1,_),(_,y1),_ = q
    return [(x0,y0),(x1,y0+sl*(x1-x0)),(x1,y1+sl*(x1-x0)),(x0,y1)]
def dormer(x,y,w,h,side="left"):
    fr=rect(x,y,x+w,y+h); st.poly(fr,W2,True,occ=True)
    st.poly([(x-4,y),(x+w/2,y-h*0.45),(x+w+4,y)],W2)
    sash(st,[quadpt(fr,0.15,0.15),quadpt(fr,0.85,0.15),quadpt(fr,0.85,0.92),quadpt(fr,0.15,0.92)],2,2,0.0,side=side,reveal=0.18,sill=False)
    shade(st,[(x,y),(x+w/2,y-h*0.45),(x+w,y),(x+w,y+h*0.1),(x,y+h*0.1)])
def lamp_on_wire(x,y,s=1.0):
    st.line(x,y-14*s,x,y,W4)
    st.poly([(x-9*s,y+12*s),(x-4*s,y),(x+4*s,y),(x+9*s,y+12*s)],W3,True,occ=True)
    st.curve(f"M{x-9*s} {y+12*s}Q{x} {y+16*s} {x+9*s} {y+12*s}",W4)

# ===================================================================== sky and the far end of Strøget
st.back()
bird(400,40,1.6); bird(440,64,1.2); bird(820,30,1.1)
def recede(x0,x1,top,base):
    """A house front on the left side of Strøget, receding toward the vanishing point."""
    k=(x1-x0)/(VP[0]-x0)
    return [(x0,top),(x1,top+(VP[1]-top)*k),(x1,base+(VP[1]-base)*k),(x0,base)]
def farhouse(q,floors,cols,roof_h,seed,dormers=True,chimney=False,awning=False):
    """A far house drawn light: roof band with dormers and a chimney, cornice, a grid of small
    windows that shrink with the wall, a shop floor and one awning. Thin lines so it recedes."""
    r=random.Random(seed)
    tl,tr,br,bl=q
    rf=[(tl[0],tl[1]-roof_h),(tr[0],tr[1]-roof_h*(br[1]-tr[1])/(bl[1]-tl[1])),tr,tl]
    st.poly(rf,W3,True,occ=True)
    st.line(*mix(rf[0],rf[3],0.5),*mix(rf[1],rf[2],0.5),W4)
    st.poly(q,W3,True,occ=True)
    st.line(*quadpt(q,0,0.04),*quadpt(q,1,0.04),W4)                                      # cornice
    shop=0.78
    st.line(*quadpt(q,0,shop),*quadpt(q,1,shop),W4)
    us=[0]; 
    for c in range(cols): us.append(us[-1]+0.86**c)
    us=[u/us[-1] for u in us]
    for c in range(cols):
        u0=us[c]+(us[c+1]-us[c])*0.28; u1=us[c+1]-(us[c+1]-us[c])*0.28
        for f in range(floors):
            v0=0.1+f*(shop-0.14)/floors; v1=v0+(shop-0.14)/floors*0.62
            w_=[quadpt(q,u0,v0),quadpt(q,u1,v0),quadpt(q,u1,v1),quadpt(q,u0,v1)]
            st.poly(w_,W4,True)
            if abs(w_[1][0]-w_[0][0])*st.S>2.2: st.line(*quadpt(w_,0.5,0),*quadpt(w_,0.5,1),W4)
        if dormers and c%2==0:
            d0=mix(rf[3],rf[0],0.35); d1=mix(rf[2],rf[1],0.35)
            a_=mix(d0,d1,u0); b_=mix(d0,d1,u1); hh=roof_h*0.38*(1-u0*0.3)
            st.poly([a_,b_,(b_[0],b_[1]-hh),(a_[0],a_[1]-hh)],W4,True,occ=True)
            st.poly([(a_[0],a_[1]-hh),((a_[0]+b_[0])/2,(a_[1]+b_[1])/2-hh*1.5),(b_[0],b_[1]-hh)],W4)
        if awning and c==1:
            a_=quadpt(q,us[c],shop+0.03); b_=quadpt(q,us[c+1],shop+0.03)
            st.poly([a_,b_,(b_[0]+6,b_[1]+12),(a_[0]+6,a_[1]+14)],W4,True,occ=True)
    if chimney:
        p_=mix(rf[0],rf[1],0.3); st.poly([p_,(p_[0]+8,p_[1]),(p_[0]+8,p_[1]-22),(p_[0],p_[1]-22)],W4,True,occ=True)
    for c in range(cols):                                                                # shop bays
        a_=quadpt(q,us[c]+0.04,shop+0.04); b_=quadpt(q,us[c+1]-0.04,shop+0.04)
        st.poly([a_,b_,quadpt(q,us[c+1]-0.04,1),quadpt(q,us[c]+0.04,1)],W4,True)
# the houses down Strøget on the left, far to near so each hides the one behind
for n,(x0,x1,top,base,fl,cols,rh) in enumerate(((442,462,404,532,3,2,24),(410,442,360,540,4,3,34),(360,410,300,550,4,3,48))):
    st.layer(f"far{n}")
    farhouse(recede(x0,x1,top,base),fl,cols,rh,n,chimney=(n==1),awning=(n==2))
# the houses that close the street: three fronts with a stepped gable, a roof with dormers, a mansard
st.layer("end")
def endhouse(x0,x1,eave,gable=None,mans=False,seed=0):
    base=532
    st.poly([(x0,base),(x0,eave),(x1,eave),(x1,base)],W3,True,occ=True)
    if gable:
        m=(x0+x1)/2; st.poly([(x0,eave),(x0+(m-x0)*0.3,eave-gable*0.4),(x0+(m-x0)*0.3,eave-gable*0.6),(m-6,eave-gable),(m+6,eave-gable),(x1-(x1-m)*0.3,eave-gable*0.6),(x1-(x1-m)*0.3,eave-gable*0.4),(x1,eave)],W3)
        st.poly([(m-4,eave-gable*0.6),(m+4,eave-gable*0.6),(m+4,eave-gable*0.35),(m-4,eave-gable*0.35)],W4,True)
    elif mans:
        st.poly([(x0,eave),(x0+6,eave-22),(x1-6,eave-22),(x1,eave)],W3,True,occ=True)
        for x in range(int(x0)+12,int(x1)-8,18): st.poly([(x,eave-4),(x+7,eave-4),(x+7,eave-16),(x,eave-16)],W4,True)
    else:
        st.poly([(x0,eave),(x0+10,eave-26),(x1-10,eave-26),(x1,eave)],W3,True,occ=True)
        st.poly([(x1-28,eave-26),(x1-28,eave-40),(x1-20,eave-40),(x1-20,eave-26)],W4,True)
    st.line(x0,eave+4,x1,eave+4,W4)
    n=max(2,int((x1-x0)/18))
    for j in range(n):
        x=x0+(x1-x0)*(j+0.32)/n; ww=(x1-x0)/n*0.36
        for i in range(3):
            y=eave+12+i*(base-28-eave-12)/3; hh=(base-28-eave-12)/3*0.6
            st.poly([(x,y),(x+ww,y),(x+ww,y+hh),(x,y+hh)],W4,True)
    st.line(x0,base-24,x1,base-24,W4)
    for j in range(n): st.line(x0+(x1-x0)*j/n,base-24,x0+(x1-x0)*j/n,base,W4)
endhouse(462,548,416,gable=46,seed=1); endhouse(548,632,422,seed=2); endhouse(632,708,412,mans=True,seed=3)
# the narrow house between the fountain and the red house
st.layer("far-r")
st.poly([(708,548),(708,356),(758,350),(758,548)],W3,True,occ=True)
st.poly([(708,356),(716,334),(752,330),(758,350)],W3,True,occ=True)
st.line(708,362,758,356,W4)
for y0 in (372,412,452):
    for x0 in (716,738): st.poly([(x0,y0),(x0+10,y0),(x0+10,y0+24),(x0,y0+24)],W4,True)
st.line(708,500,758,500,W4)

# the paving: the zigzag stone mosaic, drawn first so the house fronts and the fountain hide it
ys=[]; t=0.0
while t<1.0: ys.append(470+(853-470)*t**1.9); t+=0.06
for i,(y0,y1) in enumerate(zip(ys,ys[1:])):
    if y1<540: continue
    st.line(-10,y1,1290,y1,W4)
    k=(y1-470)/383; step=60+220*k; off=(i%2)*step/2
    x=-10-off
    while x<1290:
        st.line(x,y1,x+step/2,y0,W4); st.line(x+step/2,y0,x+step,y1,W4)
        if i%3==0 and k>0.5:
            lib.hatch_poly(st.d,st.Ts([(x+step*0.08,y1-0.6),(x+step/2,y0+1.2),(x+step*0.92,y1-0.6)]),gap=3.4,w=W4,angle=0)
        x+=step
# a drain grate in front of the fountain on the right
dg=[(815,755),(930,748),(975,800),(845,808)]; st.poly(dg,W3,True)
for u in range(1,8): st.line(*quadpt(dg,u/8,0),*quadpt(dg,u/8,1),W4)

# ===================================================================== the right: red Renaissance house, white house, yellow house
st.layer("right")
# white house with dormers (Georg Jensen's building), its front sloping up to the right
WH=[(885,292),(1188,122),(1240,128),(1240,572),(885,560)]
st.poly(WH,W1,True,occ=True)
# the roof: a slate plane from the eaves (885,292)-(1188,122) back to the ridge
roof=[(885,292),(1188,122),(1240,128),(1240,64),(1180,58),(875,228)]
st.poly(roof,W2,True,occ=True)
for t in (0.35,0.7): st.line(*mix((885,292),(875,228),t),*mix((1188,122),(1180,58),t),W4)
eave=lambda x: 292+(x-885)*(122-292)/(1188-885)
st.layer("rdormers")
for x in (958,1030,1102):                                                            # three dormers sitting on the roof
    w_,h_=30,34; dormer(x,eave(x+w_/2)-4-h_,w_,h_)
st.layer("right2")
sl=-0.53
def wq(x0,x1,y0,y1): return skew(rect(x0,y0,x1,y1),sl*0.22)
cols=[(895,915),(930,952),(965,985),(1000,1024),(1048,1078),(1130,1170)]
rows=[(330,378),(358,410),(376,440)]
for i,(x0,x1) in enumerate(cols):
    k=(x0-885)/(1188-885)
    y_top=300-(300-160)*k
    for r_ in range(3):
        y0=y_top+40+r_*(560-y_top-170)/3*1.0; y1=y0+(560-y_top-170)/3*0.72
        q=rect(x0,y0,x1,y1); sash(st,q,2,3,0.3,side="left",reveal=0.16,sill=(r_!=1))
        if r_==1:                                                                   # a French balcony rail
            rl=[quadpt(q,-0.06,0.62),quadpt(q,1.06,0.62),quadpt(q,1.06,1.02),quadpt(q,-0.06,1.02)]
            st.poly(rl,W3,True)
            for u in range(1,7): st.line(*quadpt(rl,u/7,0),*quadpt(rl,u/7,1),W4)
for y,w_ in ((462,W2),(470,W4)): st.line(885,y,1262,y+6,w_)                       # shop-floor band
for x0,x1 in ((900,940),(950,985),(995,1048),(1078,1135),(1152,1208)):              # shop windows and doors
    q=[(x0,480),(x1,480),(x1,565),(x0,565)]; st.poly(q,W2,True)
    if x1-x0>45:
        st.line(*quadpt(q,0,0.2),*quadpt(q,1,0.2),W4); st.line(*quadpt(q,0.5,0.2),*quadpt(q,0.5,1),W4)
    else:
        shade(st,[quadpt(q,0,0),quadpt(q,0.3,0),quadpt(q,0.3,1),quadpt(q,0,1)],deep=True)
        st.poly([quadpt(q,0.4,0.1),quadpt(q,0.9,0.1),quadpt(q,0.9,0.5),quadpt(q,0.4,0.5)],W4,True)
st.poly([(1048,510),(1060,510),(1060,565),(1048,565)],W4,True)
for x in (1060,1070): st.circle(x,545,6,W3)                                         # two clipped box trees in pots
# the yellow house at the right edge
YH=[(1240,30),(1290,24),(1290,580),(1240,576)]
st.poly(YH,W1,True,occ=True)
st.line(1240,40,1290,34,W3); shade(st,[(1240,40),(1290,34),(1290,44),(1240,50)],deep=True)
for y0 in (70,200,330): sash(st,[(1252,y0),(1290,y0),(1290,y0+90),(1252,y0+90)],2,3,0.3,side="left",reveal=0.14)
st.line(1240,30,1240,576,W2)
# the red Renaissance house: brick, sandstone bands, curly stepped gables, copper roof
st.layer("redhouse")
RH=[(757,330),(768,312),(778,312),(778,280),(788,270),(788,240),(800,228),(808,208),(818,218),(824,240),(842,226),(852,212),(862,230),(870,244),(885,256),(885,560),(757,566)]
st.poly(RH,W1,True,occ=True)
cu=[(800,228),(848,222),(900,240),(912,272),(885,300),(885,256),(870,244),(862,230),(852,212),(842,226),(824,240),(818,218)]
st.poly([(805,226),(850,222),(905,244),(912,270)],W2)                                # copper roof behind the gables
st.poly([(905,165),(935,165),(935,240),(905,248)],W2,True,occ=True)                   # chimney
shade(st,[(922,165),(935,165),(935,240),(922,243)]); st.poly([(901,160),(939,160),(939,166),(901,166)],W3,True)
cu=[(805,226),(850,222),(905,244),(912,270),(885,300),(885,256),(862,230),(852,212),(842,226),(824,240),(818,218)]
lib.hatch_poly(st.d,st.Ts([(812,224),(850,222),(905,244),(912,270),(886,292),(886,258),(864,232)]),gap=2.6,w=W4,angle=70)   # copper roof
for (x,y) in ((808,208),(852,212)):                                                  # obelisk finials
    st.poly([(x-3,y),(x+3,y),(x+1.5,y-16),(x-1.5,y-16)],W3,True); st.circle(x,y-18,2,W4)
for x,y,F in ((778,300,-1),(788,262,-1),(824,240,1),(870,246,1),(800,232,-1),(862,232,1)):   # curly volutes on the gable steps
    st.curve(f"M{x} {y+12}Q{x+F*10} {y+4} {x+F*4} {y-4}Q{x-F*2} {y-8} {x-F*4} {y-2}Q{x-F*4} {y+4} {x+F*1} {y+3}",W3)
for y in (338,380,420,462,505): st.line(757,y,885,y-3,W3); st.line(757,y+5,885,y+2,W4)   # sandstone bands
for r_,(y0,y1) in enumerate(((344,374),(386,416),(426,456),(468,500))):
    for x0 in (765,795,826,856):
        sash(st,[(x0,y0),(x0+20,y0-0.5),(x0+20,y1-0.5),(x0,y1)],2,2,0.4,side="left",reveal=0.16,sill=False)
        st.poly([(x0+7,y0-1),(x0+13,y0-1),(x0+12,y0-6),(x0+8,y0-6)],W4,True)                     # keystone
for x0,y0 in ((770,290),(830,262)):                                                   # gable windows with arched heads
    st.curve(f"M{x0} {y0+28}L{x0} {y0+6}Q{x0+8} {y0-4} {x0+16} {y0+6}L{x0+16} {y0+28}Z",W3)
    st.line(x0+8,y0+2,x0+8,y0+28,W4)
for i in range(30):                                                                  # brick courses along both corners
    y=338+i*7.4
    for x in ((757,766) if i%2 else (757,762)),((876,885) if i%2 else (880,885)):
        st.line(x[0],y,x[1],y,W4)
    st.line(762 if i%2 else 766,y,762 if i%2 else 766,y+7.4,W4)
q=[(770,515),(800,515),(800,562),(770,562)]; st.poly(q,W2,True); shade(st,[(770,515),(780,515),(780,562),(770,562)],deep=True)
st.poly([(812,515),(875,515),(875,560),(812,560)],W2,True); st.line(843,515,843,560,W4)

# ===================================================================== the left corner house, ground floor after Café Norden
st.layer("left")
# front face toward the square, and the side running down Strøget
FR=[(-10,130),(225,145),(225,592),(-10,600)]
SD=[(225,145),(360,292),(360,560),(225,592)]
st.poly(FR,W1,True,occ=True); st.poly(SD,W1,True,occ=True)
# a hipped roof: the front plane toward the square and the side plane along Strøget meet at the hip
froof=[(-10,131),(225,145),(204,70),(24,58),(-10,62)]
sroof=[(225,145),(360,292),(356,254),(204,70)]
st.poly(sroof,W2,True,occ=True); st.poly(froof,W2,True,occ=True)
for t in (0.33,0.66): st.line(*mix((-10,131),(-10,62),t),*mix((225,145),(204,70),t),W4)       # slate courses
for t in (0.33,0.66): st.line(*mix((225,145),(204,70),t),*mix((360,292),(356,254),t),W4)
shade(st,sroof)
ch=[(150,30),(174,30),(174,64),(150,62)]; st.poly(ch,W2,True,occ=True)                      # chimney on the ridge
shade(st,[(164,30),(174,30),(174,64),(164,63)]); st.poly([(146,24),(178,24),(178,30),(146,30)],W3,True)
st.layer("dormers")
dormer(36,86,34,36,"right"); dormer(116,90,34,36,"right")
for x,y,w,h in ((248,148,18,26),(300,198,15,22)):                                          # two small dormers on the side
    dormer(x,y,w,h,"right")
for y,w_ in ((145,W2),(156,W4)): st.line(-10,y-14,225,y,w_)                          # eaves cornice
shade(st,[(-10,131),(225,146),(225,158),(-10,143)],deep=True)
# upper floors: tall sash windows on the front, receding ones on the side
for y0,y1 in ((170,232),(272,334),(368,430)):
    for x0,x1 in ((2,44),(68,112),(138,182)):
        sash(st,[(x0,y0+x0*0.06),(x1,y0+x1*0.06),(x1,y1+x1*0.03),(x0,y1+x0*0.03)],2,3,0.3,side="right",reveal=0.16)
SDq=[(225,145),(360,292),(360,560),(225,592)]
us=[0,0.2,0.38,0.54,0.68,0.8,0.9]
for a_,b_ in zip(us[:-1],us[1:]):
    u0=a_+(b_-a_)*0.2; u1=b_-(b_-a_)*0.2
    for v0,v1 in ((0.08,0.2),(0.32,0.44),(0.55,0.66)):
        sash(st,[quadpt(SDq,u0,v0),quadpt(SDq,u1,v0),quadpt(SDq,u1,v1),quadpt(SDq,u0,v1)],2,3,0.3,side="right",reveal=0.16)
for y in (448,456): st.line(-10,y,225,y+6,W3 if y==448 else W4); st.line(225,y+6,360,y-20+(y-448)*0.4,W3 if y==448 else W4)
# Café Norden ground floor: granite piers, iron railings above, awnings, globe lamps, blank sign band
for x0,x1 in ((-10,8),(92,112),(204,225)):
    pier=[(x0,462),(x1,462),(x1,594),(x0,596)]; st.poly(pier,W2,True)
    for y in range(476,592,14): st.line(x0,y,x1,y,W4)
    shade(st,[quadpt(pier,0.55,0),quadpt(pier,1,0),quadpt(pier,1,1),quadpt(pier,0.55,1)])
for x0,x1 in ((8,92),(112,204)):
    band=[(x0,462),(x1,463),(x1,478),(x0,477)]; st.poly(band,W3,True)                   # blank sign band with scrolls
    for cx in (x0+10,x1-10): st.curve(f"M{cx-6} {470}Q{cx} {463} {cx+6} {470}Q{cx} {477} {cx-6} {470}",W4)
    aw=[(x0+2,480),(x1-2,480),(x1+6,502),(x0-6,502)]
    st.poly(aw,W2,True,occ=True)
    st.line(x0-6,502,x1+6,502,W3); st.line(x0-6,506,x1+6,506,W4)
    gl=[(x0+4,510),(x1-4,510),(x1-4,592),(x0+4,592)]; st.poly(gl,W2,True)
    for u in (0.33,0.66): st.line(*quadpt(gl,u,0),*quadpt(gl,u,1),W4)
    st.line(*quadpt(gl,0,0.3),*quadpt(gl,1,0.3),W4)
    shade(st,[quadpt(gl,0,0),quadpt(gl,1,0),quadpt(gl,1,0.12),quadpt(gl,0,0.12)],deep=True)
st.layer("cafe-lamps")
for x in (102,214):                                                                   # globe lamps on curled brackets, on the piers
    st.curve(f"M{x-6} 478Q{x-8} 468 {x} 466Q{x+8} 468 {x+6} 478",W3)
    st.line(x,478,x,486,W4); st.circle(x,494,7,W2)
    st.d.occ_circle(*st.T(x,494),7*st.S+0.4)
    st.curve(f"M{x-4} 491Q{x-2} 488 {x+1} 489",W4)
for x0,x1 in ((8,92),(112,204)):                                                      # iron railings on the first floor
    rl=[(x0+6,438+x0*0.05),(x1-6,438+x1*0.05),(x1-6,452+x1*0.05),(x0+6,452+x0*0.05)]
    st.poly(rl,W3,True)
    for u in range(1,10): st.line(*quadpt(rl,u/10,0),*quadpt(rl,u/10,1),W4)
# the side of the café down Strøget: two arched windows and an awning
for x0,x1 in ((236,272),(288,318)):
    tl=(x0,478+(x0-225)*0.2); tr=(x1,478+(x1-225)*0.2); bl=(x0,588-(x0-225)*0.2); br=(x1,588-(x1-225)*0.2)
    m_=mix(tl,tr,0.5)
    st.curve(f"M{bl[0]} {bl[1]}L{tl[0]} {tl[1]+10}Q{tl[0]} {m_[1]-6} {m_[0]} {m_[1]-6}Q{tr[0]} {m_[1]-6} {tr[0]} {tr[1]+10}L{br[0]} {br[1]}",W2)
    st.line(m_[0],m_[1],m_[0],(bl[1]+br[1])/2,W4)
st.line(225,145,225,592,W1)
# hanging lamps on the wires across the square
st.layer("wires")
st.curve("M225 300Q600 330 905 312",W4); lamp_on_wire(236,312,1.2)
st.curve("M885 330Q930 336 975 338",W4); lamp_on_wire(975,340,1.2)

# ===================================================================== the paving: the zigzag stone mosaic
# ===================================================================== the Stork Fountain
st.layer("basin")
rim=[(358,612),(445,582),(855,582),(948,610),(905,652),(395,658)]
st.poly(rim,W1,True,occ=True)
inner=[(380,612),(455,590),(845,590),(925,611),(890,645),(408,650)]; st.poly(inner,W3,True)
front=[(395,658),(905,652),(912,700),(392,708)]
side_l=[(358,612),(395,658),(392,708),(362,660)]; side_r=[(905,652),(948,610),(946,660),(912,700)]
for f_ in (front,side_l,side_r): st.poly(f_,W2,True,occ=True)
shade(st,side_l); shade(st,front)
for x in (520,650,780): st.line(x,656,x,704,W4)
step=[(362,660),(392,708),(912,700),(946,660),(960,690),(918,752),(380,758),(350,700)]
st.poly(step,W2,True,occ=True)
st.line(392,708,380,758,W3); st.line(912,700,918,752,W3)
shade(st,[(380,758),(918,752),(912,700),(392,708)],deep=False)
# water in the basin: ripples and the falls from the pedestal
for y in (600,610,620,632):
    x=440+(y-600)*1.2
    while x<850-(y-600)*1.4:
        ln=R.uniform(14,34); st.line(x,y,x+ln,y,W4); x+=ln+R.uniform(14,30)
st.layer("fountain")
# the pedestal: a bulging drum on a moulded foot, relief panels between ribs, water running down
st.curve("M582 630Q566 560 578 492L732 492Q744 560 728 630Z",W1)
st.d.occ_poly(st.Ts([(582,630),(570,560),(578,492),(732,492),(740,560),(728,630)]))
st.curve("M574 630Q655 642 736 630",W2); st.curve("M570 620Q655 632 740 620",W4)       # foot moulding
for x in (610,655,700): st.curve(f"M{x} 496Q{x+(x-655)*0.12} 560 {x+(x-655)*0.04} 626",W3)   # ribs
for x0 in (588,632,678):                                                                      # relief panels
    st.curve(f"M{x0+4} 600Q{x0+18} 540 {x0+32} 600",W4); st.curve(f"M{x0+10} 600Q{x0+18} 562 {x0+26} 600",W4)
    st.curve(f"M{x0+18} 520Q{x0+10} 532 {x0+18} 544Q{x0+26} 532 {x0+18} 520",W4)
shade(st,[(700,494),(732,494),(742,560),(728,628),(700,632)])
for x in range(598,714,9): st.curve(f"M{x} 558Q{x+3} 590 {x} 622",W4)                          # falling water
st.curve("M588 556Q655 548 722 556",W3)
st.curve("M566 492Q560 474 584 466L726 466Q750 474 744 492Z",W2)                            # ring moulding
st.d.occ_poly(st.Ts([(566,492),(562,476),(584,466),(726,466),(748,476),(744,492)]))
st.curve("M568 482Q655 490 742 482",W4)
st.curve("M604 466Q596 420 610 374L700 374Q714 420 706 466Z",W2)                            # column
st.d.occ_poly(st.Ts([(604,466),(598,420),(610,374),(700,374),(712,420),(706,466)]))
for x in (626,646,666,686): st.curve(f"M{x} 464Q{x+(x-655)*0.08} 420 {x+(x-655)*0.02} 376",W4)
shade(st,[(686,376),(700,376),(712,420),(706,464),(688,464)])
st.curve("M594 376Q590 360 612 356L698 356Q720 360 716 376Z",W2)
# the three storks taking off, wings spread
st.layer("storks")
def stork(bx,by,F,s=1.0):
    """A stork taking off, side-on: body, raised wing with long primaries, S-neck, long bill and
    trailing legs. F=1 faces right; (bx, by) is the middle of the body."""
    P=lambda dx,dy:(bx+F*dx*s,by+dy*s)
    def path(cmds,w):
        d=""
        for c,*pts in cmds:
            d+=c+" ".join(f"{P(*p)[0]:.1f} {P(*p)[1]:.1f}" for p in pts)
        st.curve(d,w)
    # wing: leading edge up and back, primaries as fingers, trailing edge back to the body
    lead=[(10,-6),(34,-40),(62,-74)]
    tips=[(62,-74),(48,-84),(46,-70),(28,-80),(30,-64),(10,-72),(14,-54),(-6,-58),(0,-40)]
    outline=[(-34,6),(-30,-4)]+lead+tips[1:]+[(-30,-12),(-24,-4),(30,-8),(46,-22),(54,-36),(100,-28),(58,-28),(40,10)]
    st.d.occ_poly([st.T(*P(*p)) for p in outline])
    path([("M",(-36,6)),("Q",(-4,-14),(32,-6)),("Q",(24,16),(-36,6))],W2)               # body
    path([("M",(10,-6)),("Q",(34,-40),(62,-74))],W2)                                     # leading edge
    for i in range(1,len(tips)-1,2):
        path([("M",tips[i-1]),("Q",tips[i],tips[i+1])],W3)                              # primaries
    path([("M",tips[-1]),("Q",(-6,-20),(-14,-4))],W3)                                      # trailing edge
    path([("M",(14,-8)),("Q",(30,-30),(52,-60))],W4)                                         # wing bar
    for k in range(4): path([("M",(6-k*6,-12)),("Q",(14-k*8,-34),(26-k*10,-52-k*2))],W4)    # secondaries
    for k in range(4):                                                                         # small coverts along the bar
        p0=(20+k*8,-18-k*10); st.curve(f"M{P(*p0)[0]:.1f} {P(*p0)[1]:.1f}Q{P(p0[0]+5,p0[1]-2)[0]:.1f} {P(p0[0]+5,p0[1]-2)[1]:.1f} {P(p0[0]+2,p0[1]-8)[0]:.1f} {P(p0[0]+2,p0[1]-8)[1]:.1f}",W4)
    path([("M",(30,-6)),("Q",(44,-10),(44,-22)),("Q",(44,-34),(56,-36))],W2)            # neck
    path([("M",(46,-30)),("Q",(52,-40),(60,-37))],W3)
    st.line(*P(60,-37),*P(100,-28),W2); st.line(*P(60,-32),*P(100,-28),W3)               # bill
    st.circle(*P(54,-34),1.4*s,W4)
    st.line(*P(-6,8),*P(-12,34),W3); st.line(*P(2,8),*P(-2,34),W3)                       # legs down to the column
# the bowl, its rim, the finial and the reeds
st.layer("bowl")
st.curve("M618 360Q634 312 636 252L674 252Q676 312 692 360Z",W2)
st.d.occ_poly(st.Ts([(618,360),(632,312),(636,252),(674,252),(678,312),(692,360)]))
for y in (290,322): st.curve(f"M{636-(y-252)*0.12} {y}Q655 {y+4} {674+(y-252)*0.12} {y}",W4)
shade(st,[(660,252),(674,252),(678,312),(692,360),(664,360)])
st.curve("M568 194Q646 168 726 194Q722 240 646 254Q572 240 568 194Z",W1)
st.d.occ_poly(st.Ts([(568,194),(646,170),(726,194),(722,240),(646,256),(572,240)]))
st.curve("M568 194Q646 216 726 194",W3)
shade(st,[(646,214),(726,194),(722,240),(646,254)])
st.poly([(628,156),(664,156),(668,170),(624,170)],W2,True,occ=True)
st.curve("M630 156Q646 134 662 156",W2)
for dx,h,bend in ((-12,96,-10),(-4,112,-3),(6,104,8),(14,88,16),(0,124,2)):
    st.curve(f"M{646+dx} 150Q{646+dx+bend*0.4} {150-h*0.6} {646+dx+bend} {150-h}",W3)
    st.poly([(646+dx+bend-2.5,150-h+4),(646+dx+bend+2.5,150-h+4),(646+dx+bend+2,150-h-12),(646+dx+bend-2,150-h-12)],W3,True)
for x,y,a in ((616,120,-1),(676,128,1)): st.curve(f"M{x} {y}Q{x+a*14} {y-14} {x+a*22} {y-6}",W4)

st.layer("stork-left"); stork(594,330,-1,1.15)
st.layer("stork-right"); stork(708,326,1,1.15)
# ===================================================================== two bikes by the café
st.layer("bikes-far")
for x in (900,938,976,1014):                                                          # a row along the white house
    citybike(st,x,570,9,1,basket=(x%2==0))
st.layer("bikes-cafe")
for x,y,r_ in ((132,597,12),(182,595,12),(232,592,11)):
    st.layer(f"bike{x}"); citybike(st,x,y,r_,1,basket=(x!=182))
st.layer("bike-near")
citybike(st,30,820,34,1)
save(st,"copenhagen")
