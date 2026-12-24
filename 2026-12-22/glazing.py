#!/usr/bin/env python3
"""Winter-solstice night, painted the slow way in code.

Parrish's method, translated literally: resolve the whole picture first as a
blue-and-white underpainting, then lay transparent colour glazes over it,
with a 'varnish' pass (a faint glow/blur composite) between glazes so a later
layer does not dull the one beneath. No single layer carries the colour;
the luminosity is supposed to come from light passing through the stack.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

W, H = 1600, 1100
random.seed(20261222)

def lerp(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

# ---------- 1. blue-and-white underpainting (tonal structure only) ----------
under = Image.new("RGB", (W, H), (240, 244, 250))
d = ImageDraw.Draw(under, "RGBA")
# sky: deep cobalt at top to near-white at horizon (stipple-graded in spirit)
for y in range(0, 700):
    t = y/700
    d.line([(0, y), (W, y)], fill=lerp((16, 34, 96), (214, 228, 246), t**1.6))
# distant hills, three receding bands
for base, amp, col in [(560, 60, (120, 150, 205)), (610, 46, (88, 120, 182)), (655, 34, (58, 92, 156))]:
    pts = [(x, base - amp*math.sin(x/W*math.pi*1.7 + base) - amp*0.4*math.sin(x/W*math.pi*5.3)) for x in range(0, W+40, 40)]
    d.polygon(pts + [(W, 720), (0, 720)], fill=col)
# pool
for y in range(700, H):
    t = (y-700)/(H-700)
    d.line([(0, y), (W, y)], fill=lerp((150, 178, 222), (30, 58, 122), t))
# terrace edge: stone lip with two steps down to the pool, not a white band
d.polygon([(0, 700), (W, 700), (W, 736), (0, 736)], fill=(104, 126, 172))
d.line([(0, 700), (W, 700)], fill=(206, 220, 240), width=3)
d.line([(0, 718), (W, 718)], fill=(70, 92, 142), width=3)
for sx in range(0, W, 128):
    d.line([(sx, 702), (sx, 734)], fill=(78, 100, 150), width=3)
# colonnade: two piers + arch, silhouetted against sky, framing the view
stone, stone_hi, stone_lo = (74, 96, 148), (150, 172, 212), (40, 60, 108)
for x0 in (150, 1250):
    d.rectangle([x0, 300, x0+200, 736], fill=stone)
    d.rectangle([x0, 300, x0+26, 736], fill=stone_hi)          # lit edge
    d.rectangle([x0+160, 300, x0+200, 736], fill=stone_lo)     # shadow edge
    d.rectangle([x0-24, 268, x0+224, 306], fill=stone_hi)      # capital
    d.rectangle([x0-24, 700, x0+224, 740], fill=stone_lo)      # base
    for fx in range(x0+48, x0+152, 26):                         # vertical fluting
        d.line([(fx, 330), (fx, 686)], fill=stone_lo, width=5)
        d.line([(fx+7, 330), (fx+7, 686)], fill=(112, 134, 184), width=3)
# architrave + arch
d.rectangle([126, 196, 1474, 272], fill=stone)
d.rectangle([126, 196, 1474, 222], fill=stone_hi)
d.arc([318, 104, 1282, 572], start=180, end=360, fill=stone, width=44)
d.arc([318, 104, 1282, 572], start=180, end=360, fill=stone_hi, width=12)
d.arc([356, 140, 1244, 572], start=180, end=360, fill=stone_lo, width=8)
# fountain in the pool: basin, stem, upper bowl
cx = W//2
d.ellipse([cx-330, 880, cx+330, 1010], outline=(210, 224, 244), width=10)
d.ellipse([cx-330, 880, cx+330, 1010], fill=(96, 130, 190))
d.ellipse([cx-296, 896, cx+296, 994], fill=(60, 96, 164))
d.rectangle([cx-26, 760, cx+26, 920], fill=stone)
d.polygon([(cx-150, 800), (cx+150, 800), (cx+96, 856), (cx-96, 856)], fill=stone_hi)
d.ellipse([cx-150, 782, cx+150, 820], fill=(226, 236, 250))
d.rectangle([cx-8, 706, cx+8, 790], fill=stone_hi)
d.ellipse([cx-20, 684, cx+20, 712], fill=(240, 246, 252))
# bare winter tree, right side, branches reaching into the arch
branch_tips = []
def branch(dr, x, y, ang, length, width, depth):
    if depth == 0 or length < 8:
        branch_tips.append((x, y)); return
    x2, y2 = x + length*math.cos(ang), y + length*math.sin(ang)
    dr.line([(x, y), (x2, y2)], fill=(30, 44, 84), width=max(1, int(width)))
    for da, f in ((-0.42, 0.74), (0.10, 0.82), (0.48, 0.68)):
        branch(dr, x2, y2, ang+da+random.uniform(-0.08, 0.08), length*f, width*0.66, depth-1)
branch(d, 1408, 736, -math.pi/2+0.24, 210, 17, 7)
branch(d, 196, 736, -math.pi/2-0.30, 150, 12, 6)
# moon, low and pale, left of centre; occluder matched to local sky tone
d.ellipse([520, 330, 612, 422], fill=(248, 250, 252))
d.ellipse([550, 320, 642, 412], fill=lerp((16,34,96), (214,228,246), (366/700)**1.6))
# shrubs along the terrace: clustered overlapping masses, not single eggs
for sx, sr in [(70, 90), (430, 64), (1130, 70), (1520, 96), (660, 44), (950, 48)]:
    for _ in range(26):
        ox = random.gauss(0, sr*0.55); oy = random.gauss(0, sr*0.16)
        r = random.uniform(sr*0.28, sr*0.52)
        d.ellipse([sx+ox-r, 712+oy-r*0.78, sx+ox+r, 712+oy+r*0.78], fill=(34, 56, 104))
    for _ in range(40):  # frosted tips catching the last light
        ox = random.gauss(0, sr*0.6); oy = -abs(random.gauss(0, sr*0.30))
        d.ellipse([sx+ox-3, 700+oy-2, sx+ox+3, 700+oy+2], fill=(140, 168, 216))
under.save("underpainting.png")

# ---------- 2. glazes (transparent, unmixed colour, varnish between) ----------
img = under.convert("RGBA")
stages = [img.convert("RGB").resize((800, 550))]

def glaze(draw_fn, varnish=True):
    global img
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(layer, "RGBA"))
    img = Image.alpha_composite(img, layer)
    if varnish:  # dammar pass: a breath of glow so layers stay luminous
        glow = img.filter(ImageFilter.GaussianBlur(6))
        img = Image.blend(img, glow, 0.16)
    stages.append(img.convert("RGB").resize((800, 550)))

def sky_glaze(col, alpha, y1=700):
    def f(dr):
        for y in range(0, y1, 2):
            a = int(alpha * (1 - y/y1)**1.3)
            dr.line([(0, y), (W, y)], fill=col + (a,), width=2)
    return f

glaze(sky_glaze((24, 52, 168), 120))                 # cobalt
glaze(sky_glaze((64, 40, 150), 70))                  # violet depth
glaze(sky_glaze((20, 110, 140), 46))                 # teal near horizon band via falloff
# warm horizon: the day that just left, one band of amber
def amber(dr):
    for y in range(520, 712, 2):
        a = int(120 * math.exp(-((y-648)/66)**2))
        dr.line([(0, y), (W, y)], fill=(255, 166, 66, a), width=2)
glaze(amber)
# pool glazes: deepen blue, then a gold path under the moon/fountain axis
def pool_blue(dr):
    for y in range(736, H, 2):
        dr.line([(0, y), (W, y)], fill=(18, 44, 128, int(90*((y-736)/(H-736))**0.8)), width=2)
glaze(pool_blue)
def gold_path(dr):
    # broken reflection below the basin only; dashes, not a solid wedge
    for i in range(64):
        y = 952 + i*2.3
        half = 90 + i*3.4
        wob = 16*math.sin(i*0.55)
        a = max(0, int(120*(1-i/70)))
        x = cx - half + wob
        while x < cx + half + wob:
            seg = random.uniform(18, 54)
            dr.line([(x, y), (min(x+seg, cx+half+wob), y)], fill=(255, 190, 92, a), width=3)
            x += seg + random.uniform(14, 40)
glaze(gold_path)
# reflections of the piers in the pool: vertical shimmer under each pier
def pier_reflections(dr):
    for x0 in (150, 1250):
        for i in range(46):
            y = 744 + i*7.6
            inset = i*1.1
            a = max(0, int(66*(1-i/52)))
            dr.line([(x0+inset+random.uniform(-6, 6), y), (x0+200-inset+random.uniform(-6, 6), y)],
                    fill=(150, 178, 228, a), width=4)
glaze(pier_reflections)
# stone warmed on lit edges, cooled in shadow
def stone_warm(dr):
    for x0 in (150, 1250):
        dr.rectangle([x0, 300, x0+26, 736], fill=(255, 176, 92, 66))
        dr.rectangle([x0+160, 300, x0+200, 736], fill=(30, 40, 120, 80))
    dr.rectangle([126, 196, 1474, 222], fill=(255, 190, 110, 70))
glaze(stone_warm)
# fountain water: falling threads, pale cyan over blue
def water(dr):
    for i in range(46):
        x = cx - 140 + i*6.2
        sway = 10*math.sin(i*1.7)
        dr.line([(x, 806), (x+sway*2.2, 918)], fill=(190, 232, 255, 92), width=2)
    for i in range(26):
        x = cx - 30 + i*2.4
        dr.line([(x, 700), (x + (i-13)*3.4, 792)], fill=(220, 244, 255, 110), width=2)
    for r in (120, 200, 282):
        dr.ellipse([cx-r, 930-r*0.16, cx+r, 930+r*0.16], outline=(200, 232, 255, 70), width=3)
    # stone rim of the lower basin, re-stated after the blue glazes
    dr.ellipse([cx-330, 880, cx+330, 1010], outline=(226, 236, 250, 150), width=7)
    dr.arc([cx-330, 880, cx+330, 1010], start=15, end=165, fill=(255, 196, 120, 110), width=6)
glaze(water)
# a few gold leaves still on the bare branches (winter, but not quite empty)
def leaves(dr):
    # only a few leaves left, and only where branches actually end
    for (bx, by) in branch_tips:
        if random.random() < 0.07:
            for _ in range(random.randint(1, 2)):
                x = bx + random.gauss(0, 9); y = by + random.gauss(0, 9)
                c = random.choice([(255,176,66),(240,140,52),(255,205,110),(214,110,60)])
                r = random.uniform(3, 6)
                dr.ellipse([x-r, y-r*0.6, x+r, y+r*0.6], fill=c + (random.randint(130, 215),))
glaze(leaves)
# stars, only where the sky is deep; and their faint pool reflections
def stars(dr):
    for _ in range(520):
        x = random.uniform(0, W); y = random.uniform(0, 560)
        a = int(230*(1-y/620)**1.4 * random.uniform(0.35, 1))
        r = random.choice([1, 1, 1, 2])
        dr.ellipse([x-r, y-r, x+r, y+r], fill=(255, 250, 235, a))
        if random.random() < 0.30:
            ry = 760 + (560-y)*0.62
            dr.line([(x-6, ry), (x+6, ry)], fill=(255, 244, 214, int(a*0.35)), width=2)
glaze(stars, varnish=False)
# final varnish: overall saturation lift + gentle vignette
out = img.convert("RGB")
out = ImageEnhance.Color(out).enhance(1.14)
vig = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vig)
vd.ellipse([-W*0.22, -H*0.30, W*1.22, H*1.30], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160))
out = Image.composite(out, ImageEnhance.Brightness(out).enhance(0.62), vig)
# paper grain: faint monochrome noise so flat digital fills read as a surface
import numpy as _np
_rng = _np.random.default_rng(7)
grain = _rng.normal(0, 5.5, (H, W, 1))
arr = _np.clip(_np.asarray(out).astype(float) + grain, 0, 255).astype("uint8")
out = Image.fromarray(arr)
out.save("longest-night.png")
stages.append(out.resize((800, 550)))
# hold the underpainting and the finished piece longer than the glazes
durations = [1400] + [650]*(len(stages)-2) + [2600]
stages[0].save("glazing-process.gif", save_all=True, append_images=stages[1:],
               duration=durations, loop=0)
print("saved underpainting.png, longest-night.png, glazing-process.gif",
      out.size, len(stages), "stages")
