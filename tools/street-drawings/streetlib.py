"""Shared helpers for the street drawings (issue #106), on top of tools/sight-drawings/lib.py.

A street script traces its reference photo in the photo's own pixel coordinates.
Street() maps them onto the 375 x 520 canvas: the photo is scaled to the full
width and placed at the top, so the street sits in the part of the canvas that
shows above the Arrival sheet. Strokes are drawn at half the sight drawings'
weight (scale=0.5), because the canvas is about half as wide.
"""
import math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sight-drawings"))
import lib
from lib import D, W1, W2, W3, W4, f, inside
OUT=os.path.join(HERE, "..", "..", "public", "assets", "streets")
CW, CH = 375, 520

def mix(a, b, t): return (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)

class Street:
    def __init__(s, photo_w, x0=0, y0=0, x1=None, top=0, scale=0.5):
        """Photo columns x0..x1 fill the canvas width; photo row y0 lands at canvas y=top."""
        x1 = photo_w if x1 is None else x1
        s.S = CW/(x1-x0); s.x0, s.y0, s.top = x0, y0, top
        s.d = D(CW, CH, scale=scale)
    # --- coordinates
    def T(s, x, y): return ((x-s.x0)*s.S, (y-s.y0)*s.S+s.top)
    def Ts(s, pts): return [s.T(*p) for p in pts]
    # --- layers
    def layer(s, name): s.d.new_layer(name)
    def back(s): s.d.layer='back'
    # --- primitives in photo coordinates
    def line(s, x1, y1, x2, y2, w=W3): s.d.line(*s.T(x1,y1), *s.T(x2,y2), w)
    def poly(s, pts, w=W2, close=False, occ=False):
        s.d.poly(s.Ts(pts), w, close)
        if occ: s.d.occ_poly(s.Ts(pts))
    def occ(s, pts): s.d.occ_poly(s.Ts(pts))
    def circle(s, cx, cy, r, w=W3):
        x, y = s.T(cx, cy); s.d.circle(x, y, r*s.S, w)
    def curve(s, d, w=W3):
        """Raw path in photo coordinates, absolute commands only (M L Q C Z), e.g. 'M1 2Q3 4 5 6'."""
        import re
        bad=re.sub(r"[MLQCZ]|-?\d+(?:\.\d+)?|[\s,]", "", d)
        if bad:
            raise ValueError(f"curve() takes absolute M L Q C Z commands and plain numbers only; "
                             f"found {bad[:20]!r} in {d[:60]!r} (relative commands, arcs or exponents "
                             f"would otherwise be misread and draw stray lines)")
        out=[]; nums=[]
        for t in re.findall(r"[MLQCZ]|-?\d+(?:\.\d+)?", d):
            if t.isalpha(): out.append(t)
            else:
                nums.append(float(t))
                if len(nums)==2:
                    x, y = s.T(*nums); out.append(("" if out[-1].isalpha() else " ")+f"{f(x)} {f(y)}"); nums=[]
        s.d.path("".join(out), w)
    def hatch(s, pts, gap=4, w=W4, angle=45):
        lib.hatch_poly(s.d, s.Ts(pts), gap=gap, w=w, angle=angle)
    def wire(s, x1, y1, x2, y2, sag=10, w=W4):
        mx, my = (x1+x2)/2, (y1+y2)/2+sag
        a, b, c = s.T(x1,y1), s.T(mx,my), s.T(x2,y2)
        s.d.path(f"M{f(a[0])} {f(a[1])}Q{f(b[0])} {f(b[1])} {f(c[0])} {f(c[1])}", w)
    # --- facades in perspective
    def quad(s, q, u, v):
        """Point at (u, v) in a facade quad (top-near, top-far, bottom-far, bottom-near); u along, v down."""
        tn, tf, bf, bn = q
        return mix(mix(tn, tf, u), mix(bn, bf, u), v)
    def facade(s, q, w=W2, occ=True):
        s.poly(list(q), w, True, occ)
    def band(s, q, v, w=W4):
        s.line(*s.quad(q,0,v), *s.quad(q,1,v), w)
    def vline(s, q, u, v0=0, v1=1, w=W3):
        s.line(*s.quad(q,u,v0), *s.quad(q,u,v1), w)
    def windows(s, q, cols, rows, uw=0.5, vh=0.5, u0=0, u1=1, v0=0, v1=1, w=W4, bars=False, sill=False, skip=(), persp=1.0):
        """A grid of windows in the facade quad. Columns get narrower toward u=1 when persp<1."""
        edges=[0]
        for c in range(cols): edges.append(edges[-1]+persp**c)
        tot=edges[-1]
        for c in range(cols):
            a=u0+(u1-u0)*edges[c]/tot; b=u0+(u1-u0)*edges[c+1]/tot; m=(a+b)/2; hw=(b-a)*uw/2
            for r in range(rows):
                if (c, r) in skip: continue
                ra=v0+(v1-v0)*r/rows; rb=v0+(v1-v0)*(r+1)/rows; mv=(ra+rb)/2; hh=(rb-ra)*vh/2
                pts=[s.quad(q,m-hw,mv-hh), s.quad(q,m+hw,mv-hh), s.quad(q,m+hw,mv+hh), s.quad(q,m-hw,mv+hh)]
                s.poly(pts, w, True)
                if bars:
                    s.line(*mix(pts[0],pts[1],0.5), *mix(pts[3],pts[2],0.5), W4)
                    s.line(*mix(pts[0],pts[3],0.45), *mix(pts[1],pts[2],0.45), W4)
                if sill:
                    s.line(*s.quad(q,m-hw*1.25,mv+hh*1.08), *s.quad(q,m+hw*1.25,mv+hh*1.08), W3)
    # --- street furniture
    def bike(s, x, y, size, facing=1, w=W3):
        """A parked bicycle seen from the side; (x, y) is the rear wheel's ground point."""
        r=size*0.32; rx, fx = x, x+facing*size
        s.circle(rx, y-r, r, w); s.circle(fx, y-r, r, w)
        hub=(rx, y-r); bb=(x+facing*size*0.42, y-r); seat=(x+facing*size*0.32, y-r-size*0.55)
        head=(x+facing*size*0.82, y-r-size*0.5)
        for a, b in ((hub,bb),(bb,seat),(seat,hub),(bb,head),(seat,head),(head,(fx,y-r))):
            s.line(*a, *b, w)
        s.line(seat[0]-facing*size*0.08, seat[1]-size*0.04, seat[0]+facing*size*0.08, seat[1]-size*0.04, w)
        s.line(head[0], head[1], head[0]-facing*size*0.08, head[1]-size*0.1, w)
        s.line(head[0]-facing*size*0.16, head[1]-size*0.1, head[0]+facing*size*0.02, head[1]-size*0.1, w)
    def cobbles(s, near_l, near_r, far_l, far_r, rows=10, cols=9, seed=1):
        """Cobbled roadway between two kerb lines, in perspective: courses get taller toward the viewer."""
        import random; r=random.Random(seed)
        for i in range(1, rows):
            t=(i/rows)**1.8
            a=mix(far_l, near_l, t); b=mix(far_r, near_r, t)
            s.line(*a, *b, W4)
            prev=(i-1)/rows; t0=prev**1.8
            a0=mix(far_l, near_l, t0); b0=mix(far_r, near_r, t0)
            k=r.random()*0.5
            for j in range(cols):
                u=(j+k)/cols
                if 0.02<u<0.98: s.line(*mix(a0,b0,u), *mix(a,b,u), W4)

def quadpt(q, u, v):
    """Point (u along, v down) in a quad given as (top-left, top-right, bottom-right, bottom-left)."""
    tl, tr, br, bl = q
    return mix(mix(tl, tr, u), mix(bl, br, u), v)

def window(st, q, cols=2, rows=3, transom=0.34, frame=0.12, sill=True, w=None, glaze=True):
    """A framed window in a quad: outer frame, inner sash line, mullions and a transom, a sill.
    Line weights fall off with size so far windows stay clean."""
    size=abs(q[1][0]-q[0][0])+abs(q[3][1]-q[0][1])
    w = w or (W3 if size>60 else W4)
    st.poly(list(q), w, True)
    if size>40:
        f=frame/2
        inner=[quadpt(q,f,f*0.6),quadpt(q,1-f,f*0.6),quadpt(q,1-f,1-f*0.6),quadpt(q,f,1-f*0.6)]
        st.poly(inner, W4, True); q=inner
    if glaze and size>24:
        for c in range(1,cols): st.line(*quadpt(q,c/cols,0),*quadpt(q,c/cols,1),W4)
        if transom: st.line(*quadpt(q,0,transom),*quadpt(q,1,transom),W4)
        if rows>2 and size>70:
            for r in range(1,rows-1):
                v=transom+(1-transom)*r/(rows-1); st.line(*quadpt(q,0,v),*quadpt(q,1,v),W4)
    if sill:
        a=quadpt(q,-0.12,1.06); b=quadpt(q,1.12,1.06); st.line(*a,*b,W3 if size>60 else W4)

def clip_hatch(st, poly, holes=(), gap=5, angle=45, w=None):
    """Hatch a polygon (photo coordinates), leaving out the holes (windows, doors)."""
    P=st.Ts(poly); H=[inside(st.Ts(h)) for h in holes]; inP=inside(P)
    xs=[p[0] for p in P]; ys=[p[1] for p in P]
    st.d.hatch(min(xs),min(ys),max(xs),max(ys),gap=gap,w=w or W4,angle=angle,
               clip=lambda x,y: inP(x,y) and not any(h(x,y) for h in H))

def setts(st, near_l, near_r, far_l, far_r, rows=14, per_row=18, seed=1, w=None):
    """Cobblestones in perspective: slightly wavy, broken courses that get deeper toward the viewer,
    with staggered joints of uneven spacing, so the paving does not read as a grid."""
    import random; r=random.Random(seed)
    def course(t):
        return mix(far_l,near_l,t), mix(far_r,near_r,t)
    ts=[(i/rows)**1.7 for i in range(rows+1)]
    for i,t in enumerate(ts[1:],1):
        a,b=course(t); n=int(per_row*(0.6+t)*1.6); u=0
        while u<1:
            ln=r.uniform(1.5,4)/n; u1=min(1,u+ln)
            p0=mix(a,b,u); p1=mix(a,b,u1); m=mix(p0,p1,0.5)
            dy=(ts[i]-ts[i-1])*abs(near_l[1]-far_l[1])*r.uniform(-0.12,0.12)
            x0,y0=st.T(*p0); x1,y1=st.T(*p1); xm,ym=st.T(m[0],m[1]+dy)
            st.d.path(f"M{f(x0)} {f(y0)}Q{f(xm)} {f(ym)} {f(x1)} {f(y1)}", w or W4)
            u=u1+r.uniform(0.1,0.6)/n
    for i in range(rows):
        a0,b0=course(ts[i]); a1,b1=course(ts[i+1]); n=int(per_row*(0.45+ts[i+1]))
        u=r.uniform(0,1)/n
        while u<0.98:
            jt=r.uniform(-0.15,0.15)/n
            p0=mix(a0,b0,u); p1=mix(a1,b1,u+jt)
            st.line(*mix(p0,p1,0.12),*mix(p0,p1,0.88),w or W4)
            u+=r.uniform(0.7,1.3)/n

# ------------------------------------------------------------------ ink-illustration helpers
# One light direction for every drawing: light from the upper left, so shadows fall to the right and
# below. Shadow is always the same 45-degree hatch, at one of two densities.
SHADE=dict(angle=45, gap=2.2)
DEEP=dict(angle=45, gap=1.4)

def shade(st, poly, holes=(), deep=False):
    clip_hatch(st, poly, holes, **(DEEP if deep else SHADE))

def sash(st, q, cols=2, rows=3, transom=0.33, reveal=0.14, side="right", glint=True, sill=True, lintel=True):
    """A window drawn as an illustrator would: the opening, a shaded reveal on one jamb and under the
    head, the sash frame inset, glazing bars, a stone sill with thickness, and two glints on the glass."""
    size=abs(q[1][0]-q[0][0])+abs(q[3][1]-q[0][1])
    big=size>70; mid=size>35
    st.poly(list(q), W2 if big else W3, True)
    if not mid:
        st.line(*quadpt(q,0.5,0),*quadpt(q,0.5,1),W4); return
    r=reveal
    u0,u1=(0,r) if side=="left" else (1-r,1)
    jamb=[quadpt(q,u0,0),quadpt(q,u1,0),quadpt(q,u1,1),quadpt(q,u0,1)]
    head=[quadpt(q,0,0),quadpt(q,1,0),quadpt(q,1,r*0.6),quadpt(q,0,r*0.6)]
    shade(st,jamb); shade(st,head)
    a,b=(r,1) if side=="left" else (0,1-r)
    fr=[quadpt(q,a+0.02,r*0.6+0.01),quadpt(q,b-0.02,r*0.6+0.01),quadpt(q,b-0.02,0.99),quadpt(q,a+0.02,0.99)]
    st.poly(fr,W3 if big else W4,True)
    f_=0.09
    gl=[quadpt(fr,f_,f_*0.6),quadpt(fr,1-f_,f_*0.6),quadpt(fr,1-f_,1-f_*0.6),quadpt(fr,f_,1-f_*0.6)]
    st.poly(gl,W4,True)
    for c in range(1,cols): st.line(*quadpt(gl,c/cols,0),*quadpt(gl,c/cols,1),W4 if not big else W3)
    if transom: st.line(*quadpt(gl,0,transom),*quadpt(gl,1,transom),W3 if big else W4)
    if rows>2 and big:
        for k in range(1,rows-1):
            v=transom+(1-transom)*k/(rows-1); st.line(*quadpt(gl,0,v),*quadpt(gl,1,v),W4)
    if glint and big:
        for k,(u,v) in enumerate(((0.62,0.42),(0.7,0.47))):
            c=quadpt(gl,u/ (cols if cols>1 else 1)+ (0 if cols==1 else 0),v)
            st.line(*quadpt(gl,0.18+0.08*k,0.5+0.06*k),*quadpt(gl,0.3+0.08*k,0.38+0.06*k),W4)
    if sill:
        s0=[quadpt(q,-0.1,1.0),quadpt(q,1.1,1.0),quadpt(q,1.1,1.05),quadpt(q,-0.1,1.05)]
        st.poly(s0,W3 if big else W4,True)
        drip=[quadpt(q,-0.06,1.05),quadpt(q,1.1,1.05),quadpt(q,1.1,1.1),quadpt(q,-0.06,1.1)]
        shade(st,drip,deep=True)
    if lintel and big:
        l0=[quadpt(q,-0.06,-0.07),quadpt(q,1.06,-0.07),quadpt(q,1.06,0),quadpt(q,-0.06,0)]
        st.poly(l0,W4,True)

def stones(st, near_l, near_r, far_l, far_r, rows=16, per_row=14, seed=1, min_h=1.2):
    """Cobbles as separate rounded stones laid in courses; rows grow toward the viewer and the stones
    of each course are offset half a stone. Courses too thin to draw stones get a plain line."""
    import random; r=random.Random(seed)
    ts=[(i/rows)**1.8 for i in range(rows+1)]
    for i in range(rows):
        a0,b0=mix(far_l,near_l,ts[i]),mix(far_r,near_r,ts[i]); a1,b1=mix(far_l,near_l,ts[i+1]),mix(far_r,near_r,ts[i+1])
        hgt=(st.T(*a1)[1]-st.T(*a0)[1])
        if hgt<min_h:
            st.line(*a1,*b1,W4); continue
        n=max(3,int(per_row*(0.5+ts[i+1]))); off=(i%2)*0.5
        for j in range(-1,n+1):
            u0=(j+off)/n; u1=(j+off+1)/n
            if u1<=0 or u0>=1: continue
            u0=max(u0,0); u1=min(u1,1)
            g=0.08/n; v0,v1=0.1,0.9
            q=[mix(mix(a0,b0,u0+g),mix(a1,b1,u0+g),v0),mix(mix(a0,b0,u1-g),mix(a1,b1,u1-g),v0),
               mix(mix(a0,b0,u1-g),mix(a1,b1,u1-g),v1),mix(mix(a0,b0,u0+g),mix(a1,b1,u0+g),v1)]
            T=[st.T(*p) for p in q]; j1=r.uniform(-0.15,0.15)
            # rounded stone: corners cut by quadratic curves
            def m(p,q_,t): return (p[0]+(q_[0]-p[0])*t,p[1]+(q_[1]-p[1])*t)
            k=0.3
            d=f"M{f(m(T[0],T[1],k)[0])} {f(m(T[0],T[1],k)[1])}"
            for c in range(4):
                p0,p1,p2=T[c],T[(c+1)%4],T[(c+2)%4]
                e=m(p0,p1,1-k); s2=m(p1,p2,k)
                d+=f"L{f(e[0])} {f(e[1]+j1)}Q{f(p1[0])} {f(p1[1])} {f(s2[0])} {f(s2[1])}"
            st.d.path(d+"Z",W4)

def bricks(st, quad, courses, per_course, near=lambda u,v: 1.0, seed=1):
    """Brick courses on a wall quad, drawn only where near(u, v) (0..1) says: dense at the edges the
    caller names, fading out across the wall, so the texture frames the wall rather than covering it."""
    import random; r=random.Random(seed)
    for i in range(courses):
        v0=i/courses; v1=(i+1)/courses; off=(i%2)*0.5
        for j in range(-1,per_course+1):
            u0=(j+off)/per_course; u1=(j+off+1)/per_course
            if u1<=0 or u0>=1: continue
            u0=max(u0,0); u1=min(u1,1)
            if r.random()<near((u0+u1)/2,(v0+v1)/2):
                st.poly([quadpt(quad,u0,v0),quadpt(quad,u1,v0),quadpt(quad,u1,v1),quadpt(quad,u0,v1)],W4,True)

def citybike(st, x, yg, r, facing=1, basket=True):
    """A Danish city bike seen side-on: rear hub at x, wheels of radius r standing on the ground yg.
    Spokes, mudguards, carrier, sprung saddle, swept-back bars, basket, chain guard and kickstand;
    small bikes drop the finest parts so they stay clean."""
    F=facing
    def P(dx,dy): return (x+F*dx*r, yg-r+dy*r)
    rw=P(0,0); fw=P(2.5,0); bb=P(1.06,0.19); seat=P(0.62,-1.81); head=P(2.19,-1.94)
    big=r*st.S>5
    for c in (rw,fw):
        st.circle(*c,r,W2 if big else W3); st.circle(*c,r*0.9,W4)
        if big:
            st.circle(*c,r*0.12,W4)
            for k in range(16):
                a_=k*math.pi/8; b_=a_+0.5
                st.line(c[0]+r*0.1*math.cos(a_),c[1]+r*0.1*math.sin(a_),c[0]+r*0.88*math.cos(b_),c[1]+r*0.88*math.sin(b_),W4)
        st.d.occ_circle(*st.T(*c),r*st.S+0.5)
    w2=W2 if big else W3
    for a_,b_ in ((rw,bb),(bb,seat),(seat,rw),(bb,head),(P(0.72,-1.25),P(2.12,-1.44)),(head,fw)): st.line(*a_,*b_,w2)
    mg=W3 if big else W4
    st.curve(f"M{rw[0]-F*r*1.1} {rw[1]+r*0.15}Q{rw[0]-F*r*1.0} {rw[1]-r*1.12} {rw[0]+F*r*0.2} {rw[1]-r*1.14}",mg)
    st.curve(f"M{fw[0]-F*r*0.3} {fw[1]-r*1.14}Q{fw[0]+F*r*1.0} {fw[1]-r*1.0} {fw[0]+F*r*1.1} {fw[1]+r*0.1}",mg)
    st.poly([P(-0.75,-1.19),P(0.5,-1.19),P(0.5,-1.06),P(-0.75,-1.06)],mg,True)              # carrier
    st.line(*P(-0.6,-1.06),*rw,W4); st.line(*P(0.38,-1.06),*rw,W4)
    st.poly([P(0.31,-1.88),P(1.0,-1.97),P(1.06,-2.09),P(0.41,-2.03)],w2,True)              # saddle
    if big: st.line(*P(0.5,-1.85),*P(0.45,-1.7),W4); st.line(*P(0.85,-1.9),*P(0.8,-1.75),W4)
    hb=P(1.6,-2.56); st.curve(f"M{head[0]} {head[1]}Q{head[0]-F*r*0.12} {head[1]-r*0.56} {hb[0]} {hb[1]}",w2)   # bars
    st.line(*P(1.31,-2.56),*P(1.69,-2.6),W1 if big else W2)
    if basket:
        bk=[P(2.12,-2.0),P(3.12,-2.0),P(3.03,-1.12),P(2.22,-1.12)]
        st.poly(bk,w2,True,occ=True)
        if big:
            for k in range(1,6): st.line(*quadpt(bk,k/6,0),*quadpt(bk,k/6,1),W4)
            for v in (0.33,0.66): st.line(*quadpt(bk,0,v),*quadpt(bk,1,v),W4)
    cg=[P(0.88,-0.12),P(0.12,-0.06),P(0.12,0.12),P(1.0,0.44)]
    st.poly(cg,mg,True); st.circle(*bb,r*0.22,mg)
    st.line(*bb,*P(1.37,0.63),mg); st.line(*P(1.22,0.69),*P(1.56,0.6),w2)                   # crank, pedal
    st.line(*bb,*P(0.68,1.06),mg)                                                            # kickstand
    if big: st.circle(*P(2.0,-2.13),r*0.08,W4)                                              # bell

def flat_svg(d):
    """Same picture as lib.D.svg(), with flat masks instead of nested ones.

    lib.D.svg() wraps everything drawn so far in a new mask for every layer with
    occluders, so a street with many layers nests its masks that deep
    (Copenhagen: 77). WebKit without a GPU (CI, Linux) renders each nesting level
    offscreen, and an Arrival card then took 5-14 s to settle (#112, 2026-11-30).
    Here each layer's strokes get one mask: the occluders of every layer drawn
    after it. Masking with their union equals the nested masks (each hides the
    same shapes), so the picture is the same. Each layer's occluders are
    defined once in <defs> (id o<layer>) and used by every mask that needs
    them, so the files grow by 5-27 % instead of up to 11 times.
    """
    def strokes(name):
        out = ""
        for w in (W1, W2, W3, W4):
            ps = d.layers[name].get(w)
            if ps:
                out += (f'<g fill="none" stroke="currentColor" stroke-width="{f(w*d.k)}" '
                        f'stroke-linecap="round" stroke-linejoin="round"><path d="{"".join(ps)}"/></g>')
        return out
    defs, content = [], ""
    for j, name in enumerate(d.order):
        if d.occs[name]:
            defs.append(f'<path id="o{j}" d="{"".join(d.occs[name])}" fill="#000" stroke="#000" stroke-width="{f(6*d.k)}"/>')
    for i, name in enumerate(d.order):
        body = strokes(name)
        if not body:
            continue
        later = [j for j in range(i+1, len(d.order)) if d.occs[d.order[j]]]
        if later:
            defs.append(f'<mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{d.W}" height="{d.H}">'
                        f'<rect width="{d.W}" height="{d.H}" fill="#fff"/>'
                        + "".join(f'<use href="#o{j}"/>' for j in later) + '</mask>')
            body = f'<g mask="url(#m{i})">{body}</g>'
        content += body
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {d.W} {d.H}" width="{d.W}" height="{d.H}">' + lib.THEME
    return head + (f"<defs>{''.join(defs)}</defs>" if defs else "") + content + "</svg>"

def save(st, name):
    with open(os.path.join(OUT, name + ".svg"), "w") as fh:
        fh.write(flat_svg(st.d))

class OnePoint:
    """One-point perspective toward a vanishing point VP, in photo pixels.
    A point is given by the plane it lies in (the photo x where that plane meets the near
    picture plane), its depth z (1 = the near picture plane, larger = farther away) and its
    height h (the photo y it would have at z = 1)."""
    def __init__(s, st, vp): s.st, s.vx, s.vy = st, vp[0], vp[1]
    def P(s, x, z, h): return (s.vx+(x-s.vx)/z, s.vy+(h-s.vy)/z)
    def z_at(s, x, px):
        """Depth at which the plane x reaches photo column px."""
        return (x-s.vx)/(px-s.vx)
    def rect(s, x, z0, z1, h0, h1, w=W4, occ=False):
        """A rectangle lying in the wall plane x, from depth z0 to z1 and height h0 (top) to h1."""
        pts=[s.P(x,z0,h0), s.P(x,z1,h0), s.P(x,z1,h1), s.P(x,z0,h1)]
        s.st.poly(pts, w, True, occ); return pts
    def hline(s, x, z0, z1, h, w=W4): s.st.line(*s.P(x,z0,h), *s.P(x,z1,h), w)
    def vline(s, x, z, h0, h1, w=W4): s.st.line(*s.P(x,z,h0), *s.P(x,z,h1), w)
    def wall_win(s, x, xl, xr, yt, yb, w=W4, occ=False):
        """A window on wall plane x, given by its near edge (photo column xl, rows yt..yb) and far edge column xr."""
        z0=s.z_at(x,xl); z1=s.z_at(x,xr)
        h0=s.vy+(yt-s.vy)*z0; h1=s.vy+(yb-s.vy)*z0
        return s.rect(x,z0,z1,h0,h1,w,occ), (z0,z1,h0,h1)
    def front(s, x0, x1, z, h0, h1, w=W4, occ=False):
        """A rectangle facing the viewer at depth z, between planes x0 and x1."""
        pts=[s.P(x0,z,h0), s.P(x1,z,h0), s.P(x1,z,h1), s.P(x0,z,h1)]
        s.st.poly(pts, w, True, occ); return pts
