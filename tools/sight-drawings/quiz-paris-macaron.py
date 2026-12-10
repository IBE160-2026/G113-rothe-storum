# Reference photo: File:Stacked macarons, Paris 2010.jpg by Betsy Weber (CC BY 2.0), https://commons.wikimedia.org/wiki/File:Stacked_macarons,_Paris_2010.jpg
from lib import *
# Quiz picture for paris-q07 (Story 5.2, D1/D3). Three French macarons stacked a little off-axis on a pale table, as in
# the photo: each one two smooth domed shells with a ruffled "foot" (pied) at the edge, the dark seam of filling between
# the feet, and the small cracks in the top and bottom macarons' lower shells. The stack is moved to the middle of the
# page (photo pixels x 0.7, plus 152 across and 40 down, give the traced coordinates); the whole stack is then drawn
# at 0.82 of that size round its centre, a little left of the middle, so there is table and wall round it.
# Each macaron is a solid of revolution seen from just above (one eye level for all three: circles squash to 0.24),
# tilted a little as in the photo. Light from the upper left: shade is 45-degree hatching, denser in deeper shade.
# The three are told apart by tone: the top one (pink-orange) lightest, the middle (raspberry) mid, the bottom
# (chocolate-blackcurrant) darkest.
import random
QUIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz")
d=D()
SN,CS=0.24,0.97                      # sin and cos of the eye's angle above the table
def rel(pts):
    """Path data for a polyline in relative steps between rounded points: much shorter than absolute pairs."""
    q=[(int(round(x)),int(round(y))) for x,y in pts]; o=f"M{q[0][0]} {q[0][1]}l"
    for (x0,y0),(x1,y1) in zip(q,q[1:]):
        if (x1,y1)!=(x0,y0): o+=(f"{x1-x0}" if o[-1]=="l" or x1-x0<0 else f" {x1-x0}")+(f"{y1-y0}" if y1-y0<0 else f" {y1-y0}")
    return o
def thin(pts,step=3.0):
    out=[pts[0]]
    for p in pts[1:-1]:
        if math.hypot(p[0]-out[-1][0],p[1]-out[-1][1])>=step: out.append(p)
    out.append(pts[-1]); return out
def pl(pts,w,close=False):
    if len(pts)>=2: d.path(rel(thin(pts))+("z" if close else ""),w)
def occ(pts): d.occlude(rel(thin(list(pts)+[pts[0]],5))+"z")
def shift(poly,dx,dy): return [(x+dx,y+dy) for x,y in poly]
def ivs(poly,c):
    xs=[]
    for i in range(len(poly)):
        (x0,y0),(x1,y1)=poly[i-1],poly[i]; s0=x0+y0-c; s1=x1+y1-c
        if (s0>0)!=(s1>0): xs.append(x0+(x1-x0)*s0/(s0-s1))
    xs.sort(); return [(xs[k],xs[k+1]) for k in range(0,len(xs)-1,2)]
def union(iv):
    out=[]
    for a,b in sorted(iv):
        if out and a<=out[-1][1]: out[-1]=(out[-1][0],max(out[-1][1],b))
        else: out.append((a,b))
    return out
def minus(A,B):
    out=[]
    for a,b in A:
        cur=a
        for c,e in B:
            if e<=cur or c>=b: continue
            if c>cur: out.append((cur,c))
            cur=max(cur,e)
        if cur<b: out.append((cur,b))
    return out
def hatch45(ins,outs=(),gap=5,w=W4,minlen=2.5,ph=0.5):
    """45-degree hatching (lower left to upper right) inside the union of polygons `ins`, outside those in `outs`."""
    pts=[p for q in ins for p in q]
    if not pts: return
    c0=min(x+y for x,y in pts); c1=max(x+y for x,y in pts); c=c0+gap*ph; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)]); B=union([v for q in outs for v in ivs(q,c)])
        for a,b in minus(A,B):
            if b-a>minlen/1.41:
                x0,y0,x1,y1=int(round(a)),int(round(c-a)),int(round(b)),int(round(c-b))
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)

def within(A,C):
    out=[]
    for a,b in A:
        for c,e in C:
            lo,hi=max(a,c),min(b,e)
            if hi>lo: out.append((lo,hi))
    return out
def hatchc(ins,clip,outs=(),gap=5,w=W4,minlen=2.5,ph=0.5):
    """hatch45 limited to the inside of every polygon in clip as well."""
    pts=[p for q in ins for p in q]
    c0=min(x+y for x,y in pts); c1=max(x+y for x,y in pts); c=c0+gap*ph; o=""; cur=None
    while c<c1:
        A=union([v for q in ins for v in ivs(q,c)])
        for q in clip: A=within(A,union(ivs(q,c)))
        B=union([v for q in outs for v in ivs(q,c)])
        for a,b in minus(A,B):
            if b-a>minlen/1.41:
                x0,y0,x1,y1=int(round(a)),int(round(c-a)),int(round(b)),int(round(c-b))
                o+=(f"M{x0} {y0}" if cur is None else f"m{x0-cur[0]} {y0-cur[1]}")+f"l{x1-x0} {y1-y0}"; cur=(x1,y1)
        c+=gap
    if o: d.path(o.replace(" -","-"),w)
def ell(cx,cy,rx,ry,n=48): return [(cx+rx*math.cos(2*math.pi*k/n),cy+ry*math.sin(2*math.pi*k/n)) for k in range(n)]

class Mac:
    """One macaron as a solid of revolution. Heights h and radii in units of R, h=0 at the side of the underside;
    t is the angle round the axis (0 = right, pi/2 = nearest the eye). sn is how much its circles are squashed: a
    little more for the lower macarons, which lie further below the eye (one eye level, in perspective)."""
    def __init__(s,cx,cy,R,roll,sn,prof,seed):
        s.cx,s.cy,s.R=cx,cy,R; s.ca,s.sa=math.cos(math.radians(roll)),math.sin(math.radians(roll))
        s.SN=sn; s.CS=math.sqrt(1-sn*sn)
        s.A1,s.A2,s.A3,s.A4,s.H=prof            # lower shell | lower foot | seam | upper foot | upper shell
        s.rg=random.Random(seed); s.ph=[s.rg.uniform(0,6.3) for _ in range(16)]
    def ruff(s,t,k):
        """Irregular bumps of a foot along the angle t (k picks a different pattern)."""
        p=s.ph
        return 0.5*math.sin(9*t+p[k])+0.3*math.sin(23*t+p[k+1])+0.2*math.sin(41*t+p[k+2])
    def rad(s,h,t=None):
        A1,A2,A3,A4,H=s.A1,s.A2,s.A3,s.A4,s.H
        if h<A1: u=(A1-h)/A1; return 0.99*max(0,1-u**2.3)**(1/2.3)   # the lower shell: a dome upside down
        if h<A2 or A3<=h<A4:
            lo,hi=(A1,A2) if h<A2 else (A3,A4)
            b=0.99+0.012*math.sin(math.pi*(h-lo)/(hi-lo))
            return b+(0.008*s.ruff(t,0 if h<A2 else 3) if t is not None else 0)
        if h<A3: return 0.97
        u=min(1,(h-A4)/(H-A4)); return 0.99*max(0,1-u**2.3)**(1/2.3)
    def P(s,x,y):
        """Local (x across, y down, in R) to canvas, with the macaron's tilt."""
        x*=s.R; y*=s.R; return (s.cx+x*s.ca-y*s.sa, s.cy+x*s.sa+y*s.ca)
    def pt(s,h,t,r=None):
        r=s.rad(h,t) if r is None else r
        return s.P(r*math.cos(t),-h*s.CS+r*s.SN*math.sin(t))
    def ring(s,h,t0=0.0,t1=math.pi,n=120,dh=None,dr=0.0):
        """A line round the macaron at height h (front half by default); dh(t) pushes it up or down."""
        out=[]
        for k in range(n+1):
            t=t0+(t1-t0)*k/n; hh=h+(dh(t) if dh else 0); out.append(s.pt(hh,t,s.rad(hh,t)+dr))
        return out
    def region(s,h0,h1,n=220):
        """Outline of everything between heights h0 and h1 as seen (the union of its squashed circles)."""
        sl=[-(h0+(h1-h0)*k/40)*s.CS for k in range(41)]; hs=[h0+(h1-h0)*k/40 for k in range(41)]
        cy=-(h0+h1)/2*s.CS; out=[]
        for k in range(n):
            a=2*math.pi*k/n; ca,sa=math.cos(a),math.sin(a); lo,hi=0.0,2.0
            for _ in range(16):
                m=(lo+hi)/2; x=m*ca; y=cy+m*sa; ok=False
                for yc,h in zip(sl,hs):
                    v=(y-yc)/s.SN
                    if x*x+v*v<=s.rad(h,math.atan2(v,x))**2: ok=True; break
                if ok: lo=m
                else: hi=m
            out.append(s.P(lo*ca,cy+lo*sa))
        return out
    def band(s,h0,h1,t0=0.02,t1=math.pi-0.02,dh0=None,dh1=None):
        """The visible front face between two height lines, as a polygon."""
        return s.ring(h0,t0,t1,60,dh0)+s.ring(h1,t0,t1,60,dh1)[::-1]

def foot(M,lo,hi,dlo,dhi,k):
    """The ruffled foot between heights lo and hi (edges pushed by dlo(t), dhi(t)): a crisp frilled band of crumb.
    Short crinkles run across it, hanging from the top edge and standing on the bottom one, closer together toward the
    sides where the band turns away."""
    r=M.rg; t=0.05
    while t<math.pi-0.05:
        a,b=lo+dlo(t),hi+dhi(t); up=r.random()<0.5; f=r.uniform(0.35,0.75); tt=t+r.uniform(-0.01,0.01)
        h0,h1=(b,b-(b-a)*f) if up else (a,a+(b-a)*f)
        bend=r.uniform(-0.012,0.012)
        pl([M.pt(h0+(h1-h0)*u,tt+bend*math.sin(math.pi*u)) for u in (0,0.35,0.7,1)],W4)
        t+=max(0.025,r.uniform(4.5,8.0)/(M.R*max(0.12,math.sin(t))))

def crack(M,t,lo,hi,wig):
    """A hairline crack down a shell, from height hi to lo at the angle t, slightly jagged."""
    pts=[M.pt(hi+(lo-hi)*u,t+wig[k]) for k,u in enumerate([k/(len(wig)-1) for k in range(len(wig))])]
    pl(pts,W3)

# the three macarons, bottom to top (traced: width, base, tilt, offset and the heights of shell, foot and seam)
ZS=0.82
def T(x,y): return (378+ZS*(x-390),335+ZS*(y-315))            # traced coordinates to the page
def mac(cx,cy,R,*a): return Mac(*T(cx,cy),R*ZS,*a)
MB=mac(410,535,160,-3.75,0.17,(0.23,0.38,0.41,0.56,0.985),3)
MM=mac(394,394,162,-4.7,0.17,(0.155,0.395,0.425,0.645,0.955),2)
MT=mac(368.5,255.5,161,-6.9,0.17,(0.29,0.44,0.47,0.63,1.04),1)
HL={k:T(x,y)+(l*ZS,w*ZS) for k,(x,y,l,w) in
    {'bottom':(310,447,36,5),'middle':(300,288,34,4.5),'top':(250,145,24,5)}.items()}   # highlight: centre, half length, half width
STACK=[(MB,'bottom',3.6),(MM,'middle',6.0),(MT,'top',12)]   # tone: gap of the all-over hatching

# ======================================================================== the table: its far edge and the stack's shadow
d.layer='back'
rb=random.Random(5)
EDGE=168
d.path(f"M0 {EDGE}H800",W3)                                    # the table's far edge, passing behind the top dome
d.path(f"M0 {EDGE+5}H800",W4)
# a faint band of shade on the wall just above the edge, fading out to the right
hatchc([[(0,EDGE-18),(800,EDGE-18),(800,EDGE-4),(0,EDGE-4)]],
       [[(300+rb.uniform(-40,40),y) for y in range(EDGE-30,EDGE+1,6)]+[(-10,EDGE),(-10,EDGE-30)]],gap=14)
d.path("M-5 300H330",W4); d.path("M805 430H440",W4)            # two boards' grain, each ending behind the stack
SIL_B=MB.region(0,MB.H)
YB=max(p[1] for p in SIL_B); XB=MB.cx
# contact shade right under the bottom macaron, densest where it touches, then the cast shadow: a long wedge to the
# right made of many layers of wide hatching, each a little shorter, so it fades smoothly
hatch45([ell(XB+6,YB-3,0.80*MB.R,7)],[SIL_B],gap=1.6)
hatch45([ell(XB+14,YB-2,1.0*MB.R,12)],[SIL_B],gap=3.2,ph=0.0)
for k,ph in enumerate((0,4,2,6,1,5,3,7)):                       # spread phases: what is left stays even
    e=1-k/8; x1=XB+80+250*e+rb.uniform(-10,10)
    SH=[(XB-0.9*MB.R,YB-6),(XB,YB-24),(XB+0.6*MB.R,YB-34),(x1-30,YB-30+12*(1-e)),(x1,YB-20+6*(1-e)),(x1-30,YB-8),
        (XB+0.6*MB.R,YB+6),(XB,YB+8)]
    hatch45([SH],[SIL_B],gap=18,ph=ph/8)

SILS=[M.region(0,M.H) for M,_,_ in STACK]
for i,(M,name,tone) in enumerate(STACK):
    d.new_layer(name)
    sil=SILS[i]; occ(sil)
    dome=M.region(M.A4,M.H); low=M.region(0,M.A1)
    def j(k,a=0.014,sc=0.0,n=31):
        """Edge of a foot: lumpy (ruff) plus small scallops (sc) where the crumb frills."""
        return lambda t:a*M.ruff(t,k)+sc*abs(math.sin(n*t+M.ph[k]))
    e_rim,e_fb=j(6),j(9)
    e_st,e_sb=j(2,0.008,0.012,37),j(12,0.008,-0.012,33)
    pl(sil,W1,True)
    pl(M.ring(M.A4,dh=e_rim),W2); pl(M.ring(M.A1,dh=e_fb),W2)      # the smooth shells' lips over and under the feet
    st=M.ring(M.A3,dh=e_st); sb=M.ring(M.A2,dh=e_sb)
    pl(st,W3); pl(sb,W3)
    hatch45([st+sb[::-1]],gap=1.6)                                   # the dark seam of filling between the feet
    foot(M,M.A3,M.A4,e_st,e_rim,1); foot(M,M.A1,M.A2,e_fb,e_sb,4)
    uf=M.band(M.A3,M.A4,dh0=e_st,dh1=e_rim); lf=M.band(M.A1,M.A2,dh0=e_fb,dh1=e_sb)
    # the dome's highlight, where the photo has it: a thin lens on its lit upper left, left free of hatching
    hx,hy,hL,hT=HL[name]
    hl=[(hx+hL*(2*u-1)*M.ca-v*M.sa, hy+hL*(2*u-1)*M.sa+v*M.ca)
        for u,v in [(k/12,-hT*math.sin(math.pi*k/12)-0.3*hT*math.sin(math.pi*k/12)) for k in range(13)]+
                   [(1-k/12,hT*math.sin(math.pi*k/12)*0.6) for k in range(1,12)]]
    # tone on the shells: none on the light top macaron, more on the darker ones
    if tone: hatch45([dome,low],[hl,uf,lf],gap=tone)
    if tone and tone<5: hatch45([uf,lf],gap=7,ph=0.1)   # the dark macaron's feet carry a light tone too
    # form shade: the dome turns away from the light toward the right: hatch it outside two lit ovals on its upper left
    dy=[p[1] for p in dome]; dh_=max(dy)-min(dy); dc=M.P(-0.30,0)[0],min(dy)+0.40*dh_
    hatch45([dome],[ell(dc[0],dc[1],0.98*M.R,0.80*dh_),hl],gap=4,ph=0.0)
    hatch45([dome],[ell(dc[0]-6,dc[1]-2,1.16*M.R,0.95*dh_)],gap=4)
    hatch45([low],[shift(low,-20,-12)],gap=3.5 if name!='top' else 3); hatch45([low],[shift(low,-8,-6)],gap=3.5,ph=0.0)
    for f in (uf,lf):                           # the feet, too, darken toward the right
        for x0,ph in ((0.2,0.5),(0.6,0.0)):     # ragged left edges, so the shade fades in
            edge=[(M.cx+x0*M.R+M.rg.uniform(-14,14),y) for y in range(0,601,5)]
            hatchc([f],[edge+[(800,600),(800,0)]],gap=4.5,ph=ph)
    hatch45([M.ring(M.A4,dh=e_rim)+M.ring(M.A4-0.035,dh=e_rim)[::-1]],gap=2.4)   # under the overhanging lip of the upper shell
    if name=='top': crack(M,2.08,0.10,M.A1-0.005,[0,0.006,-0.004,0.008,0.002,0.012])
    if name=='bottom': crack(M,1.50,0.06,M.A1-0.005,[0,-0.004,0.005,-0.002,0.006,0.010])
    if i<2:                                     # the shade the macaron above casts on this one's dome
        up=SILS[i+1]
        hatchc([shift(up,11,7)],[dome],[hl],gap=2.2); hatchc([shift(up,25,11)],[dome],[hl],gap=4.5)
save(d,"paris-macaron",QUIZ)
