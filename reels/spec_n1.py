# N-Model long #1 (~65s): the whole model. CTA SMA. 3D tilt + AI clips
P = [9.8, 26.8, 37.4]
def T(x): return round(x + sum(1.0 for p in P if x >= p), 3)
DUR = T(59.4) + 3.4
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_n1/music.mp3'
VO_PAUSES = P
MODEL = ("N-MODEL", "CORE")
CY = 1100
CL = '/home/user/niccofx-ig/reels/clips/'
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
END = T(59.0)
MODEL_END = END
# ---- hook: messy lines -> golden N ----
PRE = [(0, 100.5, 100.8, 99.6, 99.8), (1, 99.8, 100.0, 98.7, 98.9), (2, 98.9, 99.2, 97.8, 98.0), (3, 98.0, 98.3, 97.0, 97.2),
       (4, 97.2, 97.6, 96.5, 96.8), (5, 96.8, 98.0, 96.7, 97.8), (6, 97.8, 99.5, 97.6, 99.2), (7, 99.2, 99.4, 98.3, 98.5),
       (8, 98.5, 98.7, 97.5, 97.7), (9, 97.7, 97.9, 96.9, 97.1)]
EL += [C(i, o, h, l, c, 0.0, 2.75) for (i, o, h, l, c) in PRE]
import random
random.seed(3)
for j in range(14):
    y = random.randint(700, 1500); EL.append(dict(k="sline", x1=60, y1=y, x2=1020, y2=y + random.randint(-120, 120), col=random.choice(["white", "red", "gold", "blue"]), alpha=0.7, a=0.1 + j * 0.1, b=2.75, dash=False, w=3))
EL += [dict(k="title", sub="", parts=[("LINES ", "white"), ("EVERYWHERE?", "red")], size=74, y=430, a=0.0, b=2.75)]
EL += [dict(k="clip", dir=CL + "nletter", a=2.75, b=5.7, zoom=0.08),
       dict(k="title", sub="I WAIT FOR ONE SHAPE", parts=[("THE LETTER ", "white"), ("N", "gold")], size=92, y=1500, a=3.3, b=5.7)]
# ---- what the model is ----
EL += [dict(k="title", sub="NICCOFX GOLD MODEL", parts=[("THE ", "white"), ("N-MODEL", "gold")], size=88, y=640, a=5.75, b=T(9.8))]
for j, (L, nm, col) in enumerate([("L", "LIQUIDITY", "blue"), ("S", "SWEEP", "blue"), ("D", "DISPLACEMENT", "green"), ("R", "RETEST", "gold"), ("T", "TARGET", "green")]):
    EL.append(dict(k="stag", text=f"{L} · {nm}", style="solid" if j % 2 == 0 else "outline", col=col, size=34, x=540, y=860 + j * 120, a=6.4 + j * 0.45, b=T(9.8)))
# ---- step 01 liquidity ----
BE = T(48.7)
S1 = T(9.88)
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S1 - 0.95, b=S1 - 0.05), dict(k="step", n="01", sub="FIND THE LIQUIDITY", col="blue", a=S1 - 0.95, b=S1 - 0.05)]
EL += [C(i, o, h, l, c, S1 + j * 0.07, BE) for j, (i, o, h, l, c) in enumerate(PRE)]
EL += [dict(k="hl", p=96.5, i1=3.5, i2=12, col="white", alpha=0.7, a=T(11.9), b=BE),
       dict(k="wtag", text="STOP LOSSES HERE", style="dark", size=22, i=4, p=96.5, dy=36, anchor="c", a=T(12.4), b=T(16.8))]
for j, (txt, t0) in enumerate([("EQUAL LOWS", 13.92), ("ASIA LOW", 14.8), ("YESTERDAY'S LOW", 15.64)]):
    EL.append(dict(k="stag", text=txt, style="solid", col="blue", size=30, x=540, y=1420 + j * 82, a=T(t0), b=T(16.8)))
EL += [dict(k="stag", text="DON'T BUY THERE", style="solid", col="red", size=40, x=540, y=1480, a=T(16.9), b=T(18.2))]
EL += [dict(k="clip", dir=CL + "trap", a=T(18.2), b=T(19.6), zoom=0.1),
       dict(k="title", sub="", parts=[("HERE'S THE ", "white"), ("TRAP", "red")], size=86, y=1500, a=T(18.25), b=T(19.6))]
EL += [C(10, 97.1, 97.3, 96.0, 96.4, T(21.6), BE, g=0.8),
       dict(k="ring", i=10, p=96.0, col="blue", r=26, a=T(22.5), b=T(26.8)),
       dict(k="wtag", text="STOPS TAKEN", style="outline", col="blue", size=24, i=10, p=96.0, dx=46, anchor="l", a=T(22.55), b=T(26.8)),
       dict(k="wtag", text="+ CLOSED BACK INSIDE", style="outline", col="green", size=22, i=10, p=96.6, dx=46, dy=-46, anchor="l", a=T(23.6), b=T(26.8)),
       dict(k="stag", text="LEG 1 OF THE N ✓", style="solid", col="blue", size=38, x=540, y=1500, a=T(25.1), b=T(26.8))]
# ---- step 02 displacement ----
S2 = T(26.86)
DISP = [(11, 96.4, 98.6, 96.3, 98.4), (12, 98.4, 100.6, 98.3, 100.4), (13, 100.4, 101.4, 100.0, 101.2)]
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S2 - 0.95, b=S2 - 0.05), dict(k="step", n="02", sub="THE EXPLOSION", col="green", a=S2 - 0.95, b=S2 - 0.05)]
EL += [C(i, o, h, l, c, T(28.8) + j * 0.3, BE, g=0.6) for j, (i, o, h, l, c) in enumerate(DISP)]
EL += [dict(k="zone", p1=98.6, p2=100.0, i1=11.6, i2=19.5, col="green", fill=0.18, a=T(30.4), b=BE),
       dict(k="wtag", text="FAIR VALUE GAP", style="solid", col="green", size=24, i=16, p=99.3, a=T(30.5), b=T(37.4)),
       dict(k="stag", text="ONLY BUYERS TRADED HERE", style="outline", col="green", size=28, x=540, y=1500, a=T(31.3), b=T(33.4)),
       dict(k="hl", p=99.5, i1=6, i2=13.5, col="gold", alpha=0.9, a=T(33.5), b=BE),
       dict(k="wtag", text="BREAK ✓", style="solid", col="gold", size=24, i=9.5, p=99.5, dy=-36, a=T(34.2), b=BE),
       dict(k="stag", text="NO BREAK = NO TRADE", style="solid", col="red", size=38, x=540, y=1500, a=T(35.7), b=T(37.4))]
# ---- step 03 retest ----
S3 = T(37.5)
RET = [(14, 101.2, 101.3, 100.2, 100.4), (15, 100.4, 100.5, 99.3, 99.6)]
RALLY = [(16, 99.6, 101.0, 99.5, 100.8), (17, 100.8, 102.4, 100.6, 102.2), (18, 102.2, 103.8, 102.0, 103.6)]
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S3 - 0.95, b=S3 - 0.05), dict(k="step", n="03", sub="THE RETEST", col="gold", a=S3 - 0.95, b=S3 - 0.05)]
EL += [C(i, o, h, l, c, T(38.9) + j * 0.5, BE) for j, (i, o, h, l, c) in enumerate(RET)]
EL += [dict(k="ring", i=15, p=99.3, col="gold", r=24, a=T(40.1), b=T(42.4)),
       dict(k="pos", i1=15.5, i2=21, entry=99.6, tp=103.6, sl=95.8, a=T(41.9), b=BE),
       dict(k="wtag", text="ENTRY", style="solid", col="green", size=24, i=21, p=99.6, dx=12, anchor="l", a=T(42.0), b=BE),
       dict(k="wtag", text="SL · BELOW SWEEP", style="solid", col="red", size=20, i=21, p=95.8, dx=12, anchor="l", a=T(43.4), b=BE),
       dict(k="wtag", text="TP · NEXT LIQUIDITY", style="outline", col="green", size=20, i=21, p=103.6, dx=12, anchor="l", a=T(45.0), b=BE),
       dict(k="stag", text="AT LEAST 2R", style="solid", col="gold", size=40, x=540, y=1500, a=T(47.0), b=BE)]
EL += [C(i, o, h, l, c, T(45.9) + j * 0.35, BE) for j, (i, o, h, l, c) in enumerate(RALLY)]
# ---- N reveal ----
EL += [dict(k="clip", dir=CL + "zigzag", a=T(48.75), b=T(51.2), zoom=0.08),
       dict(k="title", sub="DOWN · UP · BACK · UP", parts=[("IT DRAWS AN ", "white"), ("N", "gold")], size=84, y=1480, a=T(49.0), b=T(51.2))]
EL += [dict(k="title", sub="ONCE YOU SEE IT", parts=[("YOU'LL SEE IT ", "white"), ("EVERYWHERE", "gold")], size=62, y=560, a=T(51.25), b=T(55.55)),
       dict(k="check", y=740, a=T(51.25), b=T(55.55), items=[("L·S", "blue", "SWEEP", "Liquidity taken, close back inside", T(51.3)),
                                                              ("D", "green", "GAP", "Explosion leaves an FVG + break", T(51.8)),
                                                              ("R·T", "gold", "RETEST", "Enter in the gap, target 2R+", T(52.3))])]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=T(55.6), b=END - 0.05, dur=END - T(55.6) - 0.2, pct=100),
       dict(k="end", a=END, b=DUR + 1, tf=END + 0.95)]
CAM = [(0, 5, 98.4, 64, 125, 0),
       (S1, 5, 98.4, 60, 118, 0.01),
       (S1 + 0.05, 5.5, 98.3, 56, 110, 2.0),
       (T(21.3), 9, 96.8, 80, 150, 0.6),
       (T(24.8), 8, 97.8, 58, 112, 0.9),
       (T(28.4), 10, 98.6, 54, 100, 1.2),
       (T(30.1), 12, 99.3, 72, 135, 0.6),
       (T(32.0), 10.5, 98.9, 52, 98, 1.0),
       (T(38.6), 13, 99.6, 64, 120, 1.0),
       (T(41.6), 14.5, 99.6, 46, 86, 1.2)]
TILT = [(0, 0.0, 0.0), (S1 - 0.1, 0.0, 0.0), (S1 + 0.6, 0.17, 0.10), (T(26.8), 0.17, -0.06), (T(37.4), 0.20, 0.08), (T(48.6), 0.15, -0.1), (T(48.7), 0.0, 0.0)]
SHAKE = [(T(22.5), 14), (T(30.4), 10), (T(34.2), 10), (T(40.1), 12)]
WHIP = [2.75, 5.7, S1 - 0.97, T(18.2), S2 - 0.97, S3 - 0.97, T(48.75), T(51.22), T(55.6), END]
GLOW = [(0, "red"), (2.75, "gold"), (S1 - 1, "blue"), (S2 - 1, "green"), (S3 - 1, "gold")]
SFX = [("whoosh", t) for t in (2.75, 5.7, S1 - 0.97, T(18.2), S2 - 0.97, S3 - 0.97, T(48.75), T(55.6))] + \
      [("ding", T(22.5)), ("ding", T(30.4)), ("ding", T(34.2)), ("ding", T(40.1)), ("money", END - 0.8)]
