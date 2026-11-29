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

def setts(st, near_l, near_r, far_l, far_r, rows=14, per_row=18, seed=1, w=None):
    """Cobblestones in perspective: each stone a small rounded top edge, rows get bigger toward the viewer."""
    import random; r=random.Random(seed)
    for i in range(rows):
        t0=(i/rows)**1.7; t1=((i+1)/rows)**1.7
        a0=mix(far_l,near_l,t0); b0=mix(far_r,near_r,t0); a1=mix(far_l,near_l,t1); b1=mix(far_r,near_r,t1)
        n=max(4,int(per_row*(0.5+t1))); off=r.random()
        for j in range(n):
            u0=(j+off*0.5+r.uniform(0.05,0.15))/n; u1=(j+off*0.5+r.uniform(0.8,0.95))/n
            if u1>=1: continue
            p0=mix(mix(a0,b0,u0),mix(a1,b1,u0),0.5); p1=mix(mix(a0,b0,u1),mix(a1,b1,u1),0.5)
            hgt=(a1[1]-a0[1])*0.45
            x0,y0=st.T(*p0); x1,y1=st.T(*p1)
            st.d.path(f"M{f(x0)} {f(y0)}q{f((x1-x0)/2)} {f(-hgt*st.S)} {f(x1-x0)} {f(y1-y0)}", w or W4)

def save(st, name):
    lib.save(st.d, name, OUT)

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
