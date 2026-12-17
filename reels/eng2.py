"""NiccoFX reel engine v6 "blueprint" style: pure black, world-space chart camera, timeframe tabs,
outlined tags, liquidity rings, step cards, position box, checklist recap, PDF CTA.
Usage: SPEC=<module> python3 eng2.py out.mp4 [--preview t1,t2,...]"""
import math, sys, os, subprocess, importlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
S = importlib.import_module(os.environ.get("SPEC", "spec"))
W, H, FPS = getattr(S, "W", 1080), getattr(S, "H", 1920), 30

GREEN = (0, 255, 98); RED = (255, 0, 0); GOLD = (250, 204, 21); BLUE = (37, 125, 245)
WHITE = (245, 246, 248); GRAY = (140, 146, 158); DARK = (28, 31, 38); ORANGE = (249, 146, 32)
COL = dict(green=GREEN, red=RED, gold=GOLD, blue=BLUE, white=WHITE, gray=GRAY, orange=ORANGE, dark=DARK)
def c(x): return COL[x] if isinstance(x, str) else tuple(x)

_fc = {}
def F(name, size, var=None):
    size = int(size); k = (name, size, var)
    if k not in _fc:
        f = ImageFont.truetype(f"{HERE}/fonts/{name}.ttf", int(size))
        if var:
            try: f.set_variation_by_name(var)
            except Exception: pass
        _fc[k] = f
    return _fc[k]
def MB(s, v="ExtraBold"): return F("Montserrat", s, v)

def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return 1 - (1 - x) ** 3
def inout(x): x = cl(x); return x * x * (3 - 2 * x)
def back(x):
    x = cl(x); s = 1.7; x -= 1
    return x * x * ((s + 1) * x + s) + 1
def win(t, a, b, fi=0.18, fo=0.18):
    if t < a or t > b: return 0.0
    return min(cl((t - a) / fi) if fi > 0 else 1, cl((b - t) / fo) if fo > 0 else 1)

CY = getattr(S, "CY", 1000)

# ---------- camera (world space) ----------
def cam(t):
    """S.CAM = [(t0, ci, cp, sx, sy, dur)] -> eased interpolation. returns ci, cp, sx, sy, dx, dy, whip"""
    keys = S.CAM; ci, cp, sx, sy = keys[0][1:5]
    for (t0, i1, p1, x1, y1, dur) in keys[1:]:
        if t >= t0:
            k = inout((t - t0) / max(dur, 0.01))
            ci += (i1 - ci) * k; cp += (p1 - cp) * k
            sx = sx * (x1 / sx) ** k; sy = sy * (y1 / sy) ** k
    dx = dy = 0.0; wk = 0.0
    for ts, amp in getattr(S, "SHAKE", []):
        if ts <= t <= ts + 0.45:
            e = math.exp(-(t - ts) * 9); dx += amp * e * math.sin((t - ts) * 70); dy += amp * 0.7 * e * math.cos((t - ts) * 55)
    for tw in getattr(S, "WHIP", []):
        d = 0.14
        if tw - d <= t < tw: k = ease((t - tw + d) / d); dx -= k * W * 0.5; wk = max(wk, k)
        elif tw <= t < tw + d: k = 1 - ease((t - tw) / d); dx += k * W * 0.5; wk = max(wk, k)
    return ci, cp, sx, sy, dx, dy, wk

class V:
    def __init__(s, t):
        s.ci, s.cp, s.sx, s.sy, s.dx, s.dy, s.wk = cam(t)
    def X(s, i): return W / 2 + (i - s.ci) * s.sx + s.dx
    def Y(s, p): return CY - (p - s.cp) * s.sy + s.dy

# ---------- background ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
GLOWMAP = np.exp(-(((xx - W / 2) / 520) ** 2 + ((yy - CY) / 620) ** 2))[..., None]
_bgc = {}
def glow_col(t):
    seq = getattr(S, "GLOW", [(0, "gold")]); cur = c(seq[0][1])
    for i, (t0, col) in enumerate(seq):
        if t >= t0:
            prev = c(seq[i - 1][1]) if i else c(col); k = ease((t - t0) / 0.6)
            cur = tuple(prev[j] + (c(col)[j] - prev[j]) * k for j in range(3))
    return cur
def background(t):
    if getattr(S, "PLAIN_BG", None) is not None:
        return Image.new("RGBA", (W, H), tuple(S.PLAIN_BG) + (255,))
    col = tuple(int(v) for v in glow_col(t)); key = tuple(v // 4 for v in col)
    if key not in _bgc:
        arr = np.array([3, 3, 5], np.float32) + GLOWMAP * np.array(col, np.float32) * 0.075
        _bgc[key] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
        if len(_bgc) > 300: _bgc.clear()
    return _bgc[key].copy()

# ---------- primitives ----------
def dashed(d, x1, y1, x2, y2, col, w=3, dash=14, gap=10):
    L = math.hypot(x2 - x1, y2 - y1)
    if L < 1: return
    n = int(L / (dash + gap)) + 1
    for q in range(n):
        a0 = q * (dash + gap) / L; a1 = min(1, a0 + dash / L)
        if a0 >= 1: break
        d.line([x1 + (x2 - x1) * a0, y1 + (y2 - y1) * a0, x1 + (x2 - x1) * a1, y1 + (y2 - y1) * a1], fill=col, width=w)

_tc = {}
def tag_tile(text, style="outline", col="gold", size=26):
    """outline: dark fill + coloured border/text; solid: coloured fill; dark: grey chip"""
    key = (text, style, str(col), size)
    if key in _tc: return _tc[key]
    cc = c(col); f = MB(size, "ExtraBold"); chk = text.startswith("✓")
    if chk: text = text[1:].strip()
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1))); tw = tmp.textlength(text, font=f) + (size * 1.1 if chk else 0)
    px, py = int(size * 0.75), int(size * 0.42); w, h = int(tw + 2 * px), int(size + 2 * py)
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    box = [20, 20, 20 + w, 20 + h]; r = h // 2 if style != "dark" else 10
    if style == "solid":
        d.rounded_rectangle(box, radius=r, fill=cc + (255,)); fg = (10, 10, 12) if sum(cc) > 450 else WHITE
    elif style == "dark":
        d.rounded_rectangle(box, radius=r, fill=(26, 29, 36, 245)); fg = (215, 219, 226)
    else:
        d.rounded_rectangle(box, radius=r, fill=(8, 9, 12, 235), outline=cc + (255,), width=max(2, size // 9)); fg = cc
    tx = 20 + w / 2 + (size * 0.55 if chk else 0)
    d.text((tx, 20 + h / 2 + 1), text, font=f, fill=fg + (255,), anchor="mm")
    if chk:
        cx0 = tx - (tw - size * 1.1) / 2 - size * 0.95; cy0 = 20 + h / 2; q = size * 0.32
        d.line([cx0, cy0, cx0 + q * 0.8, cy0 + q * 0.8, cx0 + q * 2.1, cy0 - q * 0.9], fill=fg + (255,), width=max(3, size // 7), joint="curve")
    if style != "dark":
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.rounded_rectangle(box, radius=r, outline=cc + (140,), width=6); g = g.filter(ImageFilter.GaussianBlur(9))
        g.alpha_composite(im); im = g
    _tc[key] = im
    return im

def paste(img, tile, cx, cy, scale=1.0, alpha=1.0, anchor="c"):
    if alpha <= 0.01 or scale <= 0.01: return
    t = tile
    if abs(scale - 1) > 0.01:
        t = tile.resize((max(1, int(tile.width * scale)), max(1, int(tile.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        a = np.array(t); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); t = Image.fromarray(a)
    x = cx - t.width / 2 if anchor == "c" else (cx - 20 * scale if anchor == "l" else cx - t.width + 20 * scale)
    img.alpha_composite(t, (int(x), int(cy - t.height / 2)))

def pop(t, a): return 0.55 + 0.45 * back((t - a) / 0.32)

# ---------- world layer ----------
def draw_world(t, v):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(base)
    els = [e for e in S.EL if e["k"] in ("c", "hl", "zone", "ring", "warrow", "pos", "tline") and win(t, e["a"], e.get("b", 1e9)) > 0]
    els.sort(key=lambda e: {"zone": 0, "pos": 0, "hl": 1, "tline": 1, "warrow": 2, "c": 3, "ring": 4}[e["k"]])
    for e in els:
        A = win(t, e["a"], e.get("b", 1e9)); al = int(255 * A * e.get("op", 1)); k = e["k"]
        d = db if k in ("zone", "pos") else dl
        if k == "c":
            g = ease((t - e["a"]) / e.get("g", 0.22)); o, h, l, cc = e["o"], e["h"], e["l"], e["c"]
            col = c(e.get("col", "green" if cc >= o else "red"))
            cur = o + (cc - o) * g; hi = max(o, cur) + (h - max(o, cc)) * g; lo = min(o, cur) - (min(o, cc) - l) * g
            x = v.X(e["i"]); bw = max(4, v.sx * e.get("bw", 0.62)); ww = max(3, min(7, bw * 0.16))
            d.line([x, v.Y(hi), x, v.Y(lo)], fill=col + (al,), width=int(ww))
            y1, y2 = sorted([v.Y(o), v.Y(cur)])
            d.rectangle([x - bw / 2, y1, x + bw / 2, max(y2, y1 + 3)], fill=col + (al,))
        elif k == "hl":
            g = ease((t - e["a"]) / 0.45); x1 = v.X(e["i1"]); x2 = x1 + (v.X(e["i2"]) - x1) * g; y = v.Y(e["p"])
            col = c(e.get("col", "white")); aa = int(al * e.get("alpha", 0.55))
            if e.get("dash", True): dashed(d, x1, y, x2, y, col + (aa,), w=3)
            else: d.line([x1, y, x2, y], fill=col + (aa,), width=3)
        elif k == "zone":
            col = c(e["col"]); y1, y2 = sorted([v.Y(e["p1"]), v.Y(e["p2"])]); x1, x2 = v.X(e["i1"]), v.X(e["i2"])
            g = ease((t - e["a"]) / 0.4); x2 = x1 + (x2 - x1) * g
            d.rectangle([x1, y1, x2, y2], fill=col + (int(al * e.get("fill", 0.16)),), outline=col + (int(al * 0.85),), width=3)
        elif k == "pos":
            x1, x2 = v.X(e["i1"]), v.X(e["i2"]); ye, yt, ys = v.Y(e["entry"]), v.Y(e["tp"]), v.Y(e["sl"])
            g = ease((t - e["a"]) / 0.5); yt2 = ye + (yt - ye) * g
            d.rectangle([x1, min(ye, yt2), x2, max(ye, yt2)], fill=GREEN + (int(al * 0.2),), outline=GREEN + (int(al * 0.8),), width=3)
            d.rectangle([x1, min(ye, ys), x2, max(ye, ys)], fill=RED + (int(al * 0.2),), outline=RED + (int(al * 0.8),), width=3)
            d.line([x1, ye, x2, ye], fill=WHITE + (al,), width=3)
        elif k == "ring":
            x, y = v.X(e["i"]), v.Y(e["p"]); col = c(e.get("col", "gold")); r = e.get("r", 30) * (0.5 + 0.5 * back((t - e["a"]) / 0.35))
            d.ellipse([x - r * 2.1, y - r * 2.1, x + r * 2.1, y + r * 2.1], outline=col + (int(al * 0.18),), width=2)
            d.ellipse([x - r, y - r, x + r, y + r], outline=col + (al,), width=5)
        elif k == "tline":
            g = ease((t - e["a"]) / 0.6); x1, y1 = v.X(e["i1"]), v.Y(e["p1"]); x2, y2 = v.X(e["i2"]), v.Y(e["p2"])
            xe, ye = x1 + (x2 - x1) * g, y1 + (y2 - y1) * g; col = c(e.get("col", "gold")) + (int(al * e.get("alpha", 1)),)
            if e.get("dash"): dashed(d, x1, y1, xe, ye, col, w=e.get("w", 4))
            else: d.line([x1, y1, xe, ye], fill=col, width=e.get("w", 5))
        elif k == "warrow":
            g = ease((t - e["a"]) / 0.6); x1, y1 = v.X(e["i1"]), v.Y(e["p1"]); x2, y2 = v.X(e["i2"]), v.Y(e["p2"])
            xe, ye = x1 + (x2 - x1) * g, y1 + (y2 - y1) * g; col = c(e.get("col", "green")) + (al,)
            dashed(d, x1, y1, xe, ye, col, w=4); ang = math.atan2(ye - y1, xe - x1)
            for s in (-1, 1): d.line([xe, ye, xe - 26 * math.cos(ang + s * 0.5), ye - 26 * math.sin(ang + s * 0.5)], fill=col, width=4)
    GL = getattr(S, "GLOW_K", 1.0)
    wide = lay.resize((W // 6, H // 6), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    tight = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    a = np.array(wide); a[..., 3] = np.clip(a[..., 3].astype(np.float32) * 2.6 * GL, 0, 255).astype(np.uint8)
    b = np.array(tight); b[..., 3] = np.clip(b[..., 3].astype(np.float32) * 2.2 * GL, 0, 255).astype(np.uint8)
    out = base; out.alpha_composite(Image.fromarray(a)); out.alpha_composite(Image.fromarray(b)); out.alpha_composite(lay)
    # world-anchored tags
    for e in S.EL:
        if e["k"] != "wtag": continue
        A = win(t, e["a"], e.get("b", 1e9))
        if A <= 0: continue
        tl = tag_tile(e["text"], e.get("style", "outline"), e.get("col", "gold"), e.get("size", 26))
        x = v.X(e["i"]) + e.get("dx", 0); y = v.Y(e["p"]) + e.get("dy", 0)
        paste(out, tl, x, y, pop(t, e["a"]), A, e.get("anchor", "c"))
    return out

# ---------- screen layer ----------
_logo = {}
def logo(size):
    if size not in _logo:
        im = Image.open(f"{HERE}/logo_tile.png").convert("RGBA"); im.thumbnail((size, size), Image.LANCZOS); _logo[size] = im
    return _logo[size]

def draw_tabs(img, t, e, A):
    d = ImageDraw.Draw(img); items = e["items"]; f = MB(24, "Bold"); iw = max(104, max(d.textlength(it, font=f) for it in items) + 48); h = 54; w = iw * len(items) + 12
    x0 = e.get("x", W / 2) - w / 2; y0 = e.get("y", 236) - h / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=h // 2, fill=(18, 20, 26, int(240 * A)), outline=(44, 48, 58, int(255 * A)), width=2)
    act = 0; ta = -10
    for (t0, idx) in e["keys"]:
        if t >= t0: prev, act, ta = act, idx, t0
    k = ease((t - ta) / 0.35) if ta > 0 else 1
    prev_i = [i for (t0, i) in e["keys"] if t0 < ta][-1] if any(t0 < ta for (t0, i) in e["keys"]) else act
    px = x0 + 6 + (prev_i + (act - prev_i) * k) * iw
    d.rounded_rectangle([px, y0 + 6, px + iw, y0 + h - 6], radius=(h - 12) // 2, fill=BLUE + (int(255 * A),))
    for j, it in enumerate(items):
        col = WHITE if j == act and k > 0.5 else (130, 136, 148)
        d.text((x0 + 6 + j * iw + iw / 2, y0 + h / 2 + 1), it, font=f, fill=col + (int(255 * A),), anchor="mm")

def text_tile(parts, size, var="Black", gap=0):
    f = MB(size, var); tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    ws = [tmp.textlength(p, font=f) for p, _ in parts]; tw = sum(ws)
    im = Image.new("RGBA", (int(tw + 60), int(size * 1.5 + 40)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    for (p, col), w in zip(parts, ws):
        d.text((x, im.height / 2), p, font=f, fill=c(col) + (255,), anchor="lm"); x += w
    return im

def spaced(d, x, y, text, f, fill, sp, anchor="mm"):
    ws = [d.textlength(ch, font=f) for ch in text]; tw = sum(ws) + sp * (len(text) - 1)
    cx = x - tw / 2
    for ch, w in zip(text, ws):
        d.text((cx, y), ch, font=f, fill=fill, anchor="lm"); cx += w + sp

def draw_screen(img, t):
    d = ImageDraw.Draw(img)
    # translucent screen primitives go on an overlay first (boxes under candles)
    for e in S.EL:
        if e["k"] == "bgimg":
            A = win(t, e["a"], e.get("b", 1e9))
            if A > 0: draw_bgimg(img, t, e, A)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov); used = False
    for e in sorted([e for e in S.EL if e["k"] in ("sbox", "sline", "sring")], key=lambda e: 0 if e["k"] == "sbox" else 1):
        A = win(t, e["a"], e.get("b", 1e9))
        if A <= 0: continue
        used = True; k = e["k"]
        if k == "sline":
            g = ease((t - e["a"]) / 0.4); x2 = e["x1"] + (e["x2"] - e["x1"]) * g; y2 = e["y1"] + (e["y2"] - e["y1"]) * g
            col = c(e.get("col", "white")) + (int(255 * A * e.get("alpha", 0.5)),)
            if e.get("dash", True): dashed(od, e["x1"], e["y1"], x2, y2, col, w=e.get("w", 2), dash=10, gap=8)
            else: od.line([e["x1"], e["y1"], x2, y2], fill=col, width=e.get("w", 2))
        elif k == "sring":
            col = c(e.get("col", "gold")); r = e.get("r", 22) * (0.5 + 0.5 * back((t - e["a"]) / 0.35)); x, y = e["x"], e["y"]
            od.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], outline=col + (int(45 * A),), width=2)
            od.ellipse([x - r, y - r, x + r, y + r], outline=col + (int(255 * A),), width=4)
        elif k == "sbox":
            col = c(e["col"]); g = ease((t - e["a"]) / e.get("g", 0.4)); y1, y2 = e["y1"], e["y2"]
            if e.get("up"): y1 = y2 + (y1 - y2) * g
            od.rectangle([e["x1"], y1, e["x2"], y2], fill=col + (int(255 * A * e.get("fill", 0.18)),), outline=col + (int(220 * A),), width=2)
    if used: img.alpha_composite(ov)
    for e in S.EL:
        k = e["k"]
        if k in ("c", "hl", "zone", "ring", "warrow", "pos", "tline", "wtag", "sbox", "sline", "sring"): continue
        A = win(t, e["a"], e.get("b", 1e9))
        if A <= 0: continue
        if k == "clip": draw_clip(img, t, e, A)
        elif k == "caps": draw_caps(img, t, e)
        elif k == "caps2": draw_caps2(img, t, e)
        elif k == "mt5": draw_mt5(img, t, e, A)
        elif k == "doc": draw_doc(img, t, e, A)
        elif k == "srv": draw_srv(img, t, e, A)
        elif k == "src": draw_src(img, t, e, A)
        elif k == "mtchart": draw_mtchart(img, t, e, A)
        elif k == "photo": draw_photo(img, t, e, A)
        elif k == "card": draw_card(img, t, e, A)
        elif k == "ticket": draw_ticket(img, t, e, A)
        elif k == "dot": draw_dot(img, t, e, A)
        elif k == "count": draw_count(img, t, e, A)
        elif k == "xmark": draw_xmark(img, t, e, A)
        elif k == "tabs": draw_tabs(img, t, e, A)
        elif k == "sc":
            g = ease((t - e["a"]) / e.get("g", 0.2)); yo, yh, yl, yc = e["yo"], e["yh"], e["yl"], e["yc"]
            col = c(e.get("col", "green" if yc <= yo else "red")); al = int(255 * A)
            cur = yo + (yc - yo) * g; top = min(yo, cur) - (min(yo, yc) - yh) * g; bot = max(yo, cur) + (yl - max(yo, yc)) * g
            x = e["x"]; bw = e.get("w", 18)
            d.line([x, top, x, bot], fill=col + (al,), width=3)
            d.rectangle([x - bw / 2, min(yo, cur), x + bw / 2, max(max(yo, cur), min(yo, cur) + 3)], fill=col + (al,))
        elif k == "stag":
            paste(img, tag_tile(e["text"], e.get("style", "outline"), e.get("col", "gold"), e.get("size", 28)), e["x"], e["y"], pop(t, e["a"]), A, e.get("anchor", "c"))
        elif k == "title":
            y = e.get("y", 560); sl = 30 * (1 - ease((t - e["a"]) / 0.4))
            if e.get("sub"): spaced(d, W / 2, y - 62 + sl, e["sub"], MB(28, "Bold"), (190, 196, 208, int(255 * A)), 2)
            paste(img, text_tile(e["parts"], e.get("size", 78)), W / 2, y + sl, 1.0, A)
        elif k == "step":
            y = e.get("y", 820); col = c(e.get("col", "blue")); s = 0.85 + 0.15 * ease((t - e["a"]) / 0.4)
            num = Image.new("RGBA", (700, 420), (0, 0, 0, 0)); nd = ImageDraw.Draw(num)
            nd.text((350, 210), e["n"], font=MB(300, "Black"), fill=(0, 0, 0, 0), anchor="mm", stroke_width=6, stroke_fill=col + (255,))
            g = num.filter(ImageFilter.GaussianBlur(14)); g.alpha_composite(num)
            paste(img, g, W / 2, y, s, A)
            d.text((W / 2, y + 230), e.get("label", "STEP " + e["n"]), font=MB(44, "Black"), fill=WHITE + (int(255 * A),), anchor="mm")
            d.text((W / 2, y + 290), e["sub"], font=MB(30, "ExtraBold"), fill=col + (int(255 * A),), anchor="mm")
        elif k == "check":
            y0 = e.get("y", 760)
            for j, (tf, tcol, ttl, sub, ta) in enumerate(e["items"]):
                aj = A * cl((t - ta) / 0.3)
                if aj <= 0: continue
                yy_ = y0 + j * 190; act = t >= ta and (j == len(e["items"]) - 1 or t < e["items"][j + 1][4])
                ox = W / 2 - 540; bx = [ox + 110, yy_, ox + 970, yy_ + 160]
                d.rounded_rectangle(bx, radius=22, fill=(14, 16, 21, int(250 * aj)), outline=(GOLD if act else (50, 54, 64)) + (int(255 * aj),), width=4 if act else 2)
                d.rounded_rectangle([ox + 150, yy_ + 52, ox + 250, yy_ + 108], radius=12, fill=c(tcol) + (int(255 * aj),))
                d.text((ox + 200, yy_ + 81), tf, font=MB(28, "Black"), fill=(12, 12, 14, int(255 * aj)), anchor="mm")
                d.text((ox + 290, yy_ + 62), ttl, font=MB(32, "ExtraBold"), fill=WHITE + (int(255 * aj),), anchor="lm")
                d.text((ox + 290, yy_ + 108), sub, font=F("Inter", 25, "Medium"), fill=(150, 156, 168, int(255 * aj)), anchor="lm")
        elif k == "cta":
            sl = 30 * (1 - ease((t - e["a"]) / 0.4)); y = e.get("y", 640) + sl
            spaced(d, W / 2, y, e.get("top", "FREE GOLD PLAYBOOK"), MB(48, "ExtraBold"), WHITE + (int(255 * A),), 10)
            d.line([W / 2 - 340, y + 52, W / 2 + 340, y + 52], fill=GOLD + (int(255 * A),), width=4)
            big = text_tile([(e.get("big", "PDF"), "gold")], 210, "Black")
            g = big.filter(ImageFilter.GaussianBlur(18)); g.alpha_composite(big); paste(img, g, W / 2, y + 200, 1.0, A)
            d.text((W / 2, y + 360), e.get("line", 'COMMENT "SMA"'), font=MB(40, "ExtraBold"), fill=WHITE + (int(255 * A),), anchor="mm")
            pr = cl((t - e["a"]) / e.get("dur", 2.4)); cx, cy, r = W / 2, y + 520, 78
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(40, 44, 54, int(255 * A)), width=10)
            if pr > 0: d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * pr, fill=GOLD + (int(255 * A),), width=10)
            d.text((cx, cy), f"{int(pr * e.get('pct', 100))}%", font=MB(40, "Black"), fill=WHITE + (int(255 * A),), anchor="mm")
        elif k == "end":
            s = 0.8 + 0.2 * back((t - e["a"]) / 0.4); L = logo(260); oy = e.get("y", 780) - 780
            paste(img, L, W / 2, 780 + oy, s, A)
            d.text((W / 2, 990 + oy), "NiccoFX", font=MB(92, "Black"), fill=WHITE + (int(255 * A),), anchor="mm")
            d.text((W / 2, 1075 + oy), "@niccofx  ·  Gold, made simple", font=MB(32, "Bold"), fill=(180, 186, 198, int(255 * A)), anchor="mm")
            fol = t >= e.get("tf", e["a"] + 1.2)
            bx = [W / 2 - 150, 1140 + oy, W / 2 + 150, 1210 + oy]
            d.rounded_rectangle(bx, radius=35, fill=((40, 44, 54) if fol else BLUE) + (int(255 * A),))
            d.text((W / 2, 1175 + oy), e.get("btn2", "FOLLOWING") if fol else e.get("btn", "FOLLOW"), font=MB(32, "ExtraBold"), fill=WHITE + (int(255 * A),), anchor="mm")



# ---------- documentary elements (captions, cards, ticket, packets, counters) ----------
def _wrap_words(d, words, f, maxw):
    lines, cur = [], []
    for w in words:
        test = " ".join(x for x in cur + [w])
        if cur and d.textlength(test, font=f) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    if cur: lines.append(cur)
    return lines

def draw_caps(img, t, e):
    groups = e["groups"]  # list of [(t, word), ...]
    gi = None
    for k, g in enumerate(groups):
        if g[0][0] - 0.05 <= t: gi = k
    if gi is None: return
    g = groups[gi]; nxt = groups[gi + 1][0][0] if gi + 1 < len(groups) else 1e9
    if t > nxt - 0.05 or t > e.get("b", 1e9): return
    d = ImageDraw.Draw(img); f = MB(e.get("size", 60), "Black"); y0 = e.get("y", 300)
    ws = [w for _, w in g]; lines = _wrap_words(d, ws, f, 960); idx = 0; lh = e.get("size", 60) * 1.25
    act = max(k for k, (tw, _) in enumerate(g) if tw - 0.05 <= t) if any(tw - 0.05 <= t for tw, _ in g) else -1
    for li, line in enumerate(lines):
        sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=f) for w in line) + sp * (len(line) - 1)
        x = W / 2 - tw / 2; y = y0 + li * lh
        for w in line:
            ww = d.textlength(w, font=f); ts = g[idx][0]
            if ts - 0.05 <= t:
                k = cl((t - ts + 0.05) / 0.12); yy = y + 14 * (1 - k)
                if idx == act:
                    pad = 12; d.rounded_rectangle([x - pad, yy - lh * 0.42, x + ww + pad, yy + lh * 0.42], radius=12, fill=GOLD + (255,))
                    d.text((x, yy), w, font=f, fill=(10, 10, 12, 255), anchor="lm")
                else:
                    d.text((x, yy), w, font=f, fill=WHITE + (int(255 * k),), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0, int(200 * k)))
            x += ww + sp; idx += 1

def draw_card(img, t, e, A):
    sl = 40 * (1 - ease((t - e["a"]) / 0.35)); x0 = e.get("x", 540) - e.get("w", 900) / 2; y0 = e["y"] + sl; w = e.get("w", 900)
    fb = F("Inter", e.get("fs", 36), "SemiBold"); lh = e.get("fs", 36) * 1.45
    rows = e["lines"]; h = 110 + lh * len(rows) + (60 if e.get("src") else 20)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); col = c(e.get("col", "gold"))
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=26, fill=(13, 15, 20, int(245 * A)), outline=col + (int(200 * A),), width=3)
    d.ellipse([x0 + 34, y0 + 40, x0 + 52, y0 + 58], fill=col + (int(255 * A),))
    d.text((x0 + 68, y0 + 49), e["head"], font=MB(26, "ExtraBold"), fill=col + (int(255 * A),), anchor="lm")
    d.line([x0 + 30, y0 + 86, x0 + w - 30, y0 + 86], fill=(50, 54, 64, int(255 * A)), width=2)
    ht = e.get("ht", 1e9)
    for i, segs in enumerate(rows):
        x = x0 + 40; y = y0 + 110 + lh * i + lh / 2
        for txt, hl in segs:
            tw = d.textlength(txt, font=fb)
            if hl and t >= ht:
                k = ease((t - ht) / 0.3)
                d.rounded_rectangle([x - 6, y - lh * 0.42, x - 6 + (tw + 12) * k, y + lh * 0.42], radius=8, fill=c(e.get("hcol", "gold")) + (int(255 * A),))
                d.text((x, y), txt, font=fb, fill=(10, 10, 12, int(255 * A)) if k > 0.5 else WHITE + (int(255 * A),), anchor="lm")
            else:
                d.text((x, y), txt, font=fb, fill=(225, 228, 235, int(255 * A)), anchor="lm")
            x += tw
    if e.get("src"): d.text((x0 + 40, y0 + h - 34), e["src"], font=F("Inter", 22, "Medium"), fill=(120, 126, 138, int(255 * A)), anchor="lm")
    img.alpha_composite(ov)

def draw_ticket(img, t, e, A):
    sl = 40 * (1 - ease((t - e["a"]) / 0.35)); cx = e.get("x", 540); y0 = e["y"] + sl; w = 760; x0 = cx - w / 2; h = 420
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); al = int(255 * A)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=28, fill=(16, 18, 24, int(250 * A)), outline=(60, 66, 80, al), width=3)
    d.text((x0 + 40, y0 + 52), e.get("sym", "XAUUSD"), font=MB(40, "Black"), fill=WHITE + (al,), anchor="lm")
    d.text((x0 + w - 40, y0 + 52), e.get("mode", "Market Execution"), font=F("Inter", 26, "Medium"), fill=(140, 146, 158, al), anchor="rm")
    d.text((x0 + 40, y0 + 118), "Volume", font=F("Inter", 26, "Medium"), fill=(140, 146, 158, al), anchor="lm")
    d.rounded_rectangle([x0 + 170, y0 + 92, x0 + 330, y0 + 144], radius=10, fill=(28, 31, 38, al))
    d.text((x0 + 250, y0 + 118), e.get("vol", "0.10"), font=MB(30, "ExtraBold"), fill=WHITE + (al,), anchor="mm")
    tc = e.get("tc", 1e9); bw = (w - 100) / 2
    for side, k in (("SELL", 0), ("BUY", 1)):
        bx = x0 + 40 + k * (bw + 20); by = y0 + 180; col = RED if side == "SELL" else GREEN
        s_ = 1.0
        if side == "BUY" and tc <= t < tc + 0.3: s_ = 0.93 + 0.07 * ease((t - tc) / 0.3)
        bw2, bh2 = bw * s_, 200 * s_; ox, oy = bx + (bw - bw2) / 2, by + (200 - bh2) / 2
        fill = col + (al,) if side == "BUY" and t >= tc else (28, 31, 38, al)
        d.rounded_rectangle([ox, oy, ox + bw2, oy + bh2], radius=20, fill=fill, outline=col + (al,), width=4)
        tcol = (10, 10, 12, al) if side == "BUY" and t >= tc else col + (al,)
        d.text((ox + bw2 / 2, oy + 50), side, font=MB(34, "Black"), fill=tcol, anchor="mm")
        d.text((ox + bw2 / 2, oy + 130), e["bid"] if side == "SELL" else e["ask"], font=MB(64, "Black"), fill=tcol, anchor="mm")
    if t >= tc + 0.15:
        k = ease((t - tc - 0.15) / 0.3)
        d.text((cx, y0 + h + 50), e.get("sent", "ORDER SENT"), font=MB(30, "ExtraBold"), fill=GOLD + (int(al * k),), anchor="mm")
    g = ov.filter(ImageFilter.GaussianBlur(12)); img.alpha_composite(g); img.alpha_composite(ov)

def draw_dot(img, t, e, A):
    k = ease((t - e["a"]) / e.get("dur", 0.8))
    x = e["x1"] + (e["x2"] - e["x1"]) * k; y = e["y1"] + (e["y2"] - e["y1"]) * k; col = c(e.get("col", "gold"))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    dashed(d, e["x1"], e["y1"], x, y, col + (int(150 * A),), w=4)
    r = e.get("r", 16); d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(255 * A),))
    g = ov.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(ov)

def draw_count(img, t, e, A):
    k = ease((t - e["a"]) / e.get("dur", 0.8)); v = e["v0"] + (e["v1"] - e["v0"]) * k
    txt = e.get("fmt", "{:.0f}%").format(v)
    tl = text_tile([(e.get("pre", ""), "white"), (txt, e.get("col", "red"))] if e.get("pre") else [(txt, e.get("col", "red"))], e.get("size", 160))
    g = tl.filter(ImageFilter.GaussianBlur(16)); g.alpha_composite(tl); paste(img, g, e.get("x", 540), e["y"], 0.85 + 0.15 * back((t - e["a"]) / 0.35), A)

def draw_xmark(img, t, e, A):
    d = ImageDraw.Draw(img); r = e.get("r", 70) * ease((t - e["a"]) / 0.25); x, y = e["x"], e["y"]; col = c(e.get("col", "red")) + (int(255 * A),)
    d.line([x - r, y - r, x + r, y + r], fill=col, width=14); d.line([x - r, y + r, x + r, y - r], fill=col, width=14)


# ---------- reference ("doc") style elements ----------
_imgc = {}
def _bgimg(path):
    if path not in _imgc:
        try:
            im = Image.open(path).convert("RGB")
        except Exception:
            im = Image.new("RGB", (W, H), (40, 44, 52))
        sc = max(W / im.width, H / im.height); im = im.resize((int(im.width * sc) + 2, int(im.height * sc) + 2), Image.LANCZOS)
        _imgc[path] = im
    return _imgc[path]

def draw_bgimg(img, t, e, A):
    im = _bgimg(e["path"]); a, b = e["a"], e.get("b", e["a"] + 5)
    k = cl((t - a) / max(0.1, b - a)); z = e.get("z0", 1.0) + (e.get("z1", 1.08) - e.get("z0", 1.0)) * k
    w, h = int(im.width * z), int(im.height * z); im2 = im.resize((w, h), Image.BILINEAR)
    x0 = (w - W) // 2 + int(e.get("dx", 0) * k); y0 = (h - H) // 2 + int(e.get("dy", 0) * k)
    im2 = im2.crop((x0, y0, x0 + W, y0 + H))
    if e.get("blur"): im2 = im2.filter(ImageFilter.GaussianBlur(e["blur"]))
    dk = e.get("dark", 0.35)
    arr = np.asarray(im2).astype(np.float32) * (1 - dk)
    yy_ = np.linspace(0, 1, H)[:, None, None]; vig = 1 - 0.55 * np.clip((0.35 - yy_) / 0.35, 0, 1) - 0.6 * np.clip((yy_ - 0.75) / 0.25, 0, 1)
    arr = arr * vig
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    if A < 0.999: out.putalpha(int(255 * A))
    img.alpha_composite(out)

def draw_caps2(img, t, e):
    groups = e["groups"]; gi = None
    for k, g in enumerate(groups):
        if g[0][0] - 0.05 <= t: gi = k
    if gi is None: return
    g = groups[gi]; nxt = groups[gi + 1][0][0] if gi + 1 < len(groups) else 1e9
    if t > nxt - 0.05 or t > e.get("b", 1e9): return
    d = ImageDraw.Draw(img); fs = e.get("size", 58); f = F("Inter", fs, "SemiBold"); fb = F("Inter", fs, "Bold"); y0 = e.get("y", 300)
    ws = [w for _, w in g]; lines = _wrap_words(d, ws, fb, 940); lh = fs * 1.3
    act = max([k for k, (tw, _) in enumerate(g) if tw - 0.05 <= t], default=-1); idx = 0
    for li, line in enumerate(lines):
        sp = d.textlength(" ", font=f); tw = sum(d.textlength(w, font=fb) for w in line) + sp * (len(line) - 1)
        x = W / 2 - tw / 2; y = y0 + li * lh
        for w in line:
            ww = d.textlength(w, font=fb); ts = g[idx][0]
            if ts - 0.05 <= t:
                k = cl((t - ts + 0.05) / 0.12)
                if idx == act:
                    pad = 8; bx = [x - pad, y - fs * 0.62, x + ww + pad, y + fs * 0.62]
                    d.rectangle(bx, outline=(235, 238, 245, int(255 * k)), width=3)
                    for cx_, cy_ in ((bx[0], bx[1]), (bx[2], bx[1]), (bx[0], bx[3]), (bx[2], bx[3])):
                        d.ellipse([cx_ - 6, cy_ - 6, cx_ + 6, cy_ + 6], fill=(10, 10, 12, 255), outline=(235, 238, 245, int(255 * k)), width=3)
                    d.text((x, y), w, font=fb, fill=(255, 255, 255, int(255 * k)), anchor="lm")
                else:
                    d.text((x, y), w, font=fb, fill=(150, 154, 162, int(255 * k)), anchor="lm")
            x += ww + sp; idx += 1

def _shadow(img, box, r=18, blur=30, alpha=200):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle(box, radius=r, fill=(0, 0, 0, alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def draw_mt5(img, t, e, A):
    s = e.get("scale", 1.0); fl = 6 * math.sin(t * 1.3); yb = e.get("y", 900)
    if "y2" in e:
        kk = inout((t - e["a"]) / max(0.1, e.get("b", e["a"] + 3) - e["a"])); yb = yb + (e["y2"] - yb) * kk; s = s + (e.get("s2", s) - s) * kk
    w, h = 720 * s, 560 * s; cx, cy = e.get("x", 540), yb + fl + 30 * (1 - ease((t - e["a"]) / 0.4))
    x0, y0 = cx - w / 2, cy - h / 2; al = int(255 * A)
    _shadow(img, [x0, y0 + 20, x0 + w, y0 + h + 20], alpha=int(180 * A))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10 * s, fill=(250, 250, 251, al), outline=(200, 204, 210, al), width=2)
    d.rectangle([x0, y0, x0 + w, y0 + 40 * s], fill=(240, 241, 244, al))
    f1 = F("Inter", 17 * s, "Medium"); f2 = F("Inter", 19 * s, "Medium"); fb = F("Inter", 30 * s, "Bold"); fp = F("Inter", 46 * s, "SemiBold")
    d.text((x0 + 14 * s, y0 + 20 * s), "Order: " + e.get("sym", "XAUUSD") + ", Gold vs US Dollar", font=f1, fill=(40, 44, 52, al), anchor="lm")
    d.text((x0 + w - 18 * s, y0 + 20 * s), "—   ☐   ✕", font=f1, fill=(90, 94, 100, al), anchor="rm")
    items = ["Market Execution", "Limit Order", "Stop Order", "Stop Limit Order", "", "One Click Trading", "Tick Chart", "Depth of Market"]
    for i, it in enumerate(items):
        if not it: continue
        yy = y0 + (70 + i * 34) * s
        if i == 0: d.rectangle([x0 + 8 * s, yy - 15 * s, x0 + 200 * s, yy + 15 * s], fill=(226, 234, 248, al))
        d.text((x0 + 22 * s, yy), it, font=f1, fill=(50, 54, 62, al), anchor="lm")
    fx = x0 + 230 * s
    rows = [("Symbol:", e.get("sym", "XAUUSD")), ("Volume:", "0.10"), ("Stop Loss:", "0.00"), ("Take Profit:", "0.00"), ("Fill policy:", "Fill or Kill")]
    for i, (k_, v) in enumerate(rows):
        yy = y0 + (70 + i * 34) * s
        d.text((fx, yy), k_, font=f2, fill=(70, 74, 82, al), anchor="lm")
        d.rectangle([fx + 130 * s, yy - 13 * s, fx + 330 * s, yy + 13 * s], fill=(255, 255, 255, al), outline=(190, 194, 200, al))
        d.text((fx + 140 * s, yy), v, font=f1, fill=(30, 34, 40, al), anchor="lm")
    d.text((fx + 225 * s, y0 + 330 * s), e["bid"] + " / " + e["ask"], font=fp, fill=(25, 28, 34, al), anchor="mm")
    tc = e.get("tc", 1e9); by = y0 + 410 * s; bh = 46 * s
    d.rectangle([fx, by, fx + 220 * s, by + bh], fill=(214, 64, 64, al)); d.text((fx + 110 * s, by + bh / 2), "Sell by Market", font=f2, fill=(255, 255, 255, al), anchor="mm")
    bc = (40, 110, 235) if not (tc <= t < tc + 0.35) else (20, 70, 190)
    d.rectangle([fx + 240 * s, by, fx + 460 * s, by + bh], fill=bc + (al,)); d.text((fx + 350 * s, by + bh / 2), "Buy by Market", font=f2, fill=(255, 255, 255, al), anchor="mm")
    if e.get("label"): d.text((cx, y0 + h + 40 * s), e["label"], font=F("Inter", 24, "Medium"), fill=(150, 154, 162, al), anchor="mm")
    if t >= tc:  # cursor
        k = ease((t - tc + 0.4) / 0.4); px, py = fx + 350 * s + 60 * (1 - k), by + bh / 2 + 40 * (1 - k)
        d.polygon([(px, py), (px, py + 34), (px + 10, py + 25), (px + 22, py + 30)], fill=(255, 255, 255, al), outline=(0, 0, 0, al))
    img.alpha_composite(ov)

def draw_doc(img, t, e, A):
    w = e.get("w", 900); x0 = e.get("x", 540) - w / 2; y0 = e["y"] + 30 * (1 - ease((t - e["a"]) / 0.45))
    fs = e.get("fs", 40); f = F("CrimsonPro-Regular", fs); fbd = F("CrimsonPro-Bold", fs); lh = fs * 1.35
    rows = e["lines"]; h = 80 + lh * len(rows) + 60
    _shadow(img, [x0, y0 + 10, x0 + w, y0 + h + 10], r=4, alpha=int(200 * A))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); al = int(255 * A)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(242, 240, 234, al))
    if e.get("head"):
        d.text((x0 + 40, y0 + 42), e["head"], font=F("CrimsonPro-Bold", 26), fill=(60, 60, 60, al), anchor="lm")
        d.line([x0 + 40, y0 + 64, x0 + w - 40, y0 + 64], fill=(170, 168, 160, al), width=1)
    ht = e.get("ht", 1e9)
    for i, segs in enumerate(rows):
        x = x0 + 44; y = y0 + 100 + lh * i
        for txt, hl in segs:
            ff = fbd if hl else f; tw = d.textlength(txt, font=ff)
            if hl and t >= ht:
                k = ease((t - ht) / 0.35); d.rectangle([x - 4, y - fs * 0.5, x - 4 + (tw + 8) * k, y + fs * 0.55], fill=e.get("hc", (255, 224, 80)) + (al,))
            d.text((x, y), txt, font=ff, fill=(25, 25, 28, al), anchor="lm"); x += tw
    img.alpha_composite(ov)
    # soft fade on top & bottom edges for "scan" feel
    if e.get("src"):
        ImageDraw.Draw(img).text((e.get("x", 540), y0 + h + 40), e["src"], font=F("Inter", 24, "Medium"), fill=(140, 144, 152, al), anchor="mm")

def draw_srv(img, t, e, A):
    x0, y0, w, h = e.get("x", 120), e["y"], 840, 170; al = int(255 * A)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=14, fill=(20, 22, 26, int(235 * A)), outline=(70, 74, 82, al), width=2)
    d.text((x0 + w / 2, y0 + 38), e.get("title", "Broker's MT5 Server"), font=F("Inter", 28, "SemiBold"), fill=(220, 222, 228, al), anchor="mm")
    st = e["stages"]; xs = [x0 + 150, x0 + w / 2 + 40, x0 + w - 110]
    for i, (lab, ts) in enumerate(st):
        on = t >= ts; col = (60, 200, 110) if on else (110, 114, 122)
        d.text((xs[i], y0 + 110), lab, font=F("Inter", 32, "Bold" if on else "Medium"), fill=col + (al,), anchor="mm")
        if i < len(st) - 1:
            xa, xb = xs[i] + 75, xs[i + 1] - 75; k = ease((t - ts) / 0.4) if on else 0
            d.line([xa, y0 + 110, xb, y0 + 110], fill=(80, 84, 92, al), width=3)
            if k > 0: d.line([xa, y0 + 110, xa + (xb - xa) * k, y0 + 110], fill=(60, 200, 110, al), width=4)
    img.alpha_composite(ov)

def draw_src(img, t, e, A):
    ImageDraw.Draw(img).text((e.get("x", 540), e["y"]), e["text"], font=F("Inter", e.get("size", 24), "Medium"), fill=(140, 144, 152, int(255 * A)), anchor="mm")

def draw_mtchart(img, t, e, A):
    x0, y0, w, h = e.get("x0", 40), e["y"], e.get("w", 1000), e.get("h", 760); al = int(255 * A)
    _shadow(img, [x0, y0 + 16, x0 + w, y0 + h + 16], alpha=int(180 * A))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255, al), outline=(190, 194, 200, al), width=2)
    d.rectangle([x0, y0, x0 + w, y0 + 38], fill=(240, 241, 244, al))
    d.text((x0 + 14, y0 + 19), e.get("title", "XAUUSD, M15"), font=F("Inter", 18, "Medium"), fill=(40, 44, 52, al), anchor="lm")
    D_ = e["data"]; n = len(D_); lo = min(r[2] for r in D_); hi = max(r[1] for r in D_); pad = (hi - lo) * 0.12; lo -= pad; hi += pad
    pw = w - 110; ph = h - 80; px0 = x0 + 10; py0 = y0 + 50
    Y = lambda p: py0 + (hi - p) / (hi - lo) * ph
    for gi in range(6):
        p = lo + (hi - lo) * gi / 5; yy = Y(p); d.line([px0, yy, px0 + pw, yy], fill=(232, 234, 238, al), width=1)
        d.text((x0 + w - 8, yy), f"{p:.1f}", font=F("Inter", 16, "Medium"), fill=(110, 114, 122, al), anchor="rm")
    cw = pw / n; nshow = int(cl((t - e["a"]) / e.get("rev", 1.2)) * n + 0.999)
    for i, (o, hh, l, c_) in enumerate(D_[:nshow]):
        xx = px0 + cw * (i + 0.5); col = (38, 166, 91) if c_ >= o else (214, 64, 64)
        d.line([xx, Y(hh), xx, Y(l)], fill=col + (al,), width=2)
        y1, y2 = sorted([Y(o), Y(c_)]); d.rectangle([xx - cw * 0.35, y1, xx + cw * 0.35, max(y2, y1 + 2)], fill=col + (al,))
    for ln in e.get("lines", []):
        if t >= ln["t"]:
            k = ease((t - ln["t"]) / 0.4); yy = Y(ln["p"]); col = ln.get("col", (30, 30, 30))
            d.line([px0, yy, px0 + pw * k, yy], fill=col + (al,), width=3)
            d.rectangle([x0 + w - 104, yy - 14, x0 + w - 2, yy + 14], fill=col + (al,))
            d.text((x0 + w - 53, yy), f"{ln['p']:.1f}", font=F("Inter", 17, "Bold"), fill=(255, 255, 255, al), anchor="mm")
            d.text((px0 + 14, yy - 22 if ln.get("up", True) else yy + 22), ln["label"], font=F("Inter", 22, "Bold"), fill=col + (al,), anchor="lm")
    img.alpha_composite(ov)

def draw_photo(img, t, e, A):
    im = _bgimg(e["path"]); w, h = e["w"], e["h"]; sc = max(w / im.width, h / im.height)
    p = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1), Image.BILINEAR); ox, oy = (p.width - w) // 2, (p.height - h) // 2
    p = p.crop((ox, oy, ox + w, oy + h)).convert("RGBA"); p.putalpha(int(255 * A))
    y = e["y"] + 30 * (1 - ease((t - e["a"]) / 0.4)); _shadow(img, [e["x"], y + 12, e["x"] + w, y + h + 12], r=6, alpha=int(170 * A))
    img.alpha_composite(p, (int(e["x"]), int(y)))
    if e.get("label"): ImageDraw.Draw(img).text((e["x"] + w / 2, y + h + 30), e["label"], font=F("Inter", 26, "SemiBold"), fill=(200, 204, 212, int(255 * A)), anchor="mm")

# ---- 3D helpers ----
import numpy as _np
from functools import lru_cache
def _coeffs(dst, src):
    m = []
    for (x, y), (X, Y) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); m.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    A = _np.array(m, dtype=float); B = _np.array([p for q in src for p in q], dtype=float)
    return _np.linalg.solve(A, B).tolist()
def tilt_at(t):
    K = getattr(S, "TILT", None)
    if not K: return 0.0, 0.0
    if t <= K[0][0]: return K[0][1], K[0][2]
    for (t0, k0, y0), (t1, k1, y1) in zip(K, K[1:]):
        if t < t1:
            g = inout((t - t0) / max(1e-6, t1 - t0)); return k0 + (k1 - k0) * g, y0 + (y1 - y0) * g
    return K[-1][1], K[-1][2]
def persp(lay, k, yaw):
    kl, kr = k * (1 + yaw), k * (1 - yaw); kt = k * 0.30
    dst = [(W * kl, H * kt), (W * (1 - kr), H * kt), (W * 1.06, H * 1.02), (-W * 0.06, H * 1.02)]
    src = [(0, 0), (W, 0), (W, H), (0, H)]
    return lay.transform((W, H), Image.PERSPECTIVE, _coeffs(dst, src), Image.BILINEAR)
def _fwd(k, yaw):
    kl, kr = k * (1 + yaw), k * (1 - yaw); kt = k * 0.30
    dst = [(W * kl, H * kt), (W * (1 - kr), H * kt), (W * 1.06, H * 1.02), (-W * 0.06, H * 1.02)]
    src = [(0, 0), (W, 0), (W, H), (0, H)]
    a, b, c_, d, e, f, g, h = _coeffs(src, dst)
    return lambda x, y: ((a * x + b * y + c_) / (g * x + h * y + 1), (d * x + e * y + f) / (g * x + h * y + 1))
def floor_grid(img, t, k, yaw):
    if k < 0.02: return
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    col = tuple(int(v) for v in glow_col(t)[:3]); a = int(48 * min(1, k / 0.18))
    P = _fwd(k * 1.15, yaw)
    for i in range(-6, 17):
        x = i * W / 10; d.line([P(x, 0), P(x, H)], fill=col + (a,), width=2)
    off = (t * 60) % 80
    for j in range(0, 26):
        y = j * 80 - off
        if 0 <= y <= H: d.line([P(-W * 0.6, y), P(W * 1.6, y)], fill=col + (a,), width=2)
    img.alpha_composite(g)
@lru_cache(maxsize=64)
def clip_frame(path, idx):
    import glob
    fs = sorted(glob.glob(path + "/f_*.jpg")); idx = max(0, min(len(fs) - 1, idx))
    if not fs: return Image.new("RGB", (W, H), (20, 40, 80))
    im = Image.open(fs[idx]).convert("RGB"); s = max(W / im.width, H / im.height)
    return im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.BICUBIC)
def draw_clip(img, t, e, A):
    im = clip_frame(e["dir"], int((t - e["a"]) * FPS * e.get("speed", 1.0)))
    z = 1.0 + e.get("zoom", 0.06) * cl((t - e["a"]) / max(0.1, e.get("b", t + 1) - e["a"]))
    w, h = int(im.width * z), int(im.height * z); im2 = im.resize((w, h), Image.BILINEAR)
    x0, y0 = (w - W) // 2, (h - H) // 2; im2 = im2.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
    # vignette for text legibility
    v = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(v)
    for i in range(38): vd.rectangle([0, H - 620 + i * 16, W, H], fill=(0, 0, 0, 6))
    im2.alpha_composite(v)
    if A < 1: im2.putalpha(Image.eval(im2.getchannel("A"), lambda p: int(p * A)))
    img.alpha_composite(im2)

def frame(t):
    img = background(t); v = V(t)
    lay = draw_world(t, v)
    tk, ty = tilt_at(t)
    if tk > 0.002:
        floor_grid(img, t, tk, ty); lay = persp(lay, tk, ty)
    if v.wk > 0.05:
        f = max(2, int(2 + 24 * v.wk)); lay = lay.resize((W // f, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
    img.alpha_composite(lay)
    draw_screen(img, t)
    d = ImageDraw.Draw(img)
    d.text(getattr(S, "BRAND_XY", (W / 2, 118)), getattr(S, "BRAND", "NiccoFX"), font=MB(28, "Bold"), fill=(120, 126, 138, 255), anchor="mm")
    md = getattr(S, "MODEL", None)
    if md and t < getattr(S, "MODEL_END", S.DUR):
        fa, fb = MB(22, "ExtraBold"), MB(22, "Bold")
        a_, b_ = md[0], "  ·  " + md[1]
        wa, wb = d.textlength(a_, font=fa), d.textlength(b_, font=fb); x0 = W / 2 - (wa + wb) / 2
        d.text((x0, 160), a_, font=fa, fill=(240, 180, 41, 255), anchor="lm")
        d.text((x0 + wa, 160), b_, font=fb, fill=(150, 156, 168, 255), anchor="lm")
    foot = getattr(S, "FOOT", "Education only · Not financial advice")
    if foot: d.text((W / 2, H - 70), foot, font=F("Inter", 22, "Medium"), fill=(80, 86, 98, 255), anchor="mm")
    return img.convert("RGB")

def _r(k): return frame(k / FPS).tobytes()

if __name__ == "__main__":
    out = sys.argv[1]
    if "--preview" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
        for i, t in enumerate(ts): frame(t).save(f"pv_{i}.png")
        sys.exit()
    n = int(S.DUR * FPS); f0 = 0
    if "--range" in sys.argv:
        k = sys.argv.index("--range"); f0, n = int(sys.argv[k + 1]), min(n, int(sys.argv[k + 2]))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-crf", "16", "-preset", "medium", out], stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(os.cpu_count()) as pool:
        for b in pool.imap(_r, range(f0, n), chunksize=8): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", out, S.DUR)
