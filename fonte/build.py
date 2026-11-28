"""Geometric reconstruction of the mini wordmark.

Coordinates in reference pixels (the 1792x1008 source image).
y grows downward; y=0 is the top of the arches (overshoot line),
stems start at y=3 (x-height line), baseline at y=168.
"""
import math, sys

S = 49          # stem width
OV = 3          # arch overshoot above x-height
BASE = 168      # baseline
XH = BASE - OV  # x-height (stem top to baseline) = 165
DOT_W, DOT_H, DOT_GAP = 49, 42, 17
GAP = 25        # letter spacing between visible edges

CY, RY = 70, 70  # outer arch ellipse centre height / vertical radius


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def ell_y_at_x(cx, cy, rx, ry, x):
    """upper y of ellipse at x"""
    d = (x - cx) / rx
    return cy - ry * math.sqrt(max(0.0, 1 - d * d))


def intersect(c1, rx1, c2, rx2):
    """x where right side of ellipse1 (centre c1) meets left side of ellipse2 (upper halves)."""
    lo, hi = c1, c2
    for _ in range(80):
        m = (lo + hi) / 2
        f = ell_y_at_x(c1, CY, rx1, RY, m) - ell_y_at_x(c2, CY, rx2, RY, m)
        # left of the crossing, ellipse1 is higher (smaller y): f<0
        if f < 0:
            lo = m
        else:
            hi = m
    x = (lo + hi) / 2
    return x, ell_y_at_x(c1, CY, rx1, RY, x)


def counter(xr, xl, cx, rxl, rxr, cy, ry):
    """inner counter, drawn right-to-left: from right stem inner edge up over the top and down to left stem."""
    top = cy - ry
    return (f"V{fmt(cy)} A{fmt(rxr)} {fmt(ry)} 0 0 0 {fmt(cx)} {fmt(top)} "
            f"A{fmt(rxl)} {fmt(ry)} 0 0 0 {fmt(xl)} {fmt(cy)} ")


def letter_n(x0):
    W = 169
    cx, rxl, rxr = 100, 73, W - 100
    yc = ell_y_at_x(cx, CY, rxl, RY, S)
    p = (f"M{fmt(x0)} {BASE} V{OV} H{fmt(x0+S)} V{fmt(yc)} "
         f"A{rxl} {RY} 0 0 1 {fmt(x0+cx)} 0 A{rxr} {RY} 0 0 1 {fmt(x0+W)} {CY} "
         f"V{BASE} H{fmt(x0+W-S)} ")
    p += counter(x0 + W - S, x0 + S, x0 + 86.5, 86.5 - S, (W - S) - 86.5, 85, 41)
    p += f"V{BASE} Z"
    return p, W


def letter_m(x0):
    W = 270
    s2l, s2r = 110, 110 + S          # middle stem
    c1, rxl1, rxr1 = 94, 68, s2r - 94
    c2, rxl2, rxr2 = 202.5, 74, W - 202.5
    yc = ell_y_at_x(c1, CY, rxl1, RY, S)
    vx, vy = intersect(c1, rxr1, c2, rxl2)
    p = (f"M{fmt(x0)} {BASE} V{OV} H{fmt(x0+S)} V{fmt(yc)} "
         f"A{rxl1} {RY} 0 0 1 {fmt(x0+c1)} 0 "
         f"A{fmt(rxr1)} {RY} 0 0 1 {fmt(x0+vx)} {fmt(vy)} "
         f"A{rxl2} {RY} 0 0 1 {fmt(x0+c2)} 0 "
         f"A{fmt(rxr2)} {RY} 0 0 1 {fmt(x0+W)} {CY} "
         f"V{BASE} H{fmt(x0+W-S)} ")
    p += counter(x0 + W - S, x0 + s2r, x0 + 190.5, 190.5 - s2r, (W - S) - 190.5, 80, 36)
    p += f"V{BASE} H{fmt(x0+s2l)} "
    p += counter(x0 + s2l, x0 + S, x0 + 82.5, 82.5 - S, s2l - 82.5, 80, 36)
    p += f"V{BASE} Z"
    return p, W


def letter_i(x0):
    dot_top = OV - DOT_GAP - DOT_H
    p = (f"M{fmt(x0)} {BASE} V{OV} H{fmt(x0+S)} V{BASE} Z "
         f"M{fmt(x0)} {fmt(dot_top)} H{fmt(x0+DOT_W)} V{fmt(dot_top+DOT_H)} H{fmt(x0)} Z")
    return p, S


def wordmark():
    parts, x = [], 0
    for fn in (letter_m, letter_i, letter_n, letter_i):
        p, w = fn(x)
        parts.append((fn.__name__[-1], x, w, p))
        x += w + GAP
    return parts, x - GAP


TOP = OV - DOT_GAP - DOT_H   # -56


if __name__ == "__main__":
    parts, width = wordmark()
    print(width, BASE - TOP)
    for name, x, w, p in parts:
        print(name, x, w)
