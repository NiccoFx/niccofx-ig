# Blueprint style #1: 3-step gold sniper entry (1H sweep -> 15M confirmation -> 5M FVG entry)
DUR = 40.6
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_bp1/music.mp3'
BRAND = "NiccoFX"
EL = []

def C(i, o, h, l, c, a, b, g=0.22, **kw):
    return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g, **kw)

# ---- hook: 3-panel preview (1H | 15M | 5M) ----
HB = 4.4
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="GOLD ENTRY BLUEPRINT", parts=[("3-STEP ", "white"), ("SNIPER ENTRY", "gold")], size=70, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="1H", style="solid", col="gold", size=30, x=180, y=570, a=0.05, b=HB),
       dict(k="stag", text="15M", style="solid", col="blue", size=30, x=540, y=570, a=0.95, b=HB),
       dict(k="stag", text="5M", style="solid", col="green", size=30, x=900, y=570, a=1.85, b=HB)]
# 1H panel
EL += [SC(140, 720, 1150, 690, 1200, 0.1, w=44, g=0.3), SC(230, 1130, 980, 950, 1265, 0.45, w=44, g=0.4),
       dict(k="sline", x1=95, y1=690, x2=300, y2=690, col="gold", alpha=0.8, a=0.3, b=HB),
       dict(k="stag", text="TARGET", style="outline", col="gold", size=16, x=262, y=665, a=0.35, b=HB),
       dict(k="sline", x1=95, y1=1200, x2=300, y2=1200, col="white", alpha=0.45, a=0.4, b=HB),
       dict(k="sring", x=230, y=1265, col="gold", r=18, a=0.75, b=HB),
       dict(k="stag", text="SWEEP", style="outline", col="gold", size=20, x=180, y=1370, a=0.8, b=HB)]
# 15M panel
P2 = [(410, 820, 900, 800, 910), (440, 900, 960, 890, 975), (470, 960, 1040, 950, 1050), (500, 1040, 1090, 1030, 1110), (530, 1090, 1060, 1050, 1100),
      (560, 1060, 1130, 1050, 1145), (590, 1130, 1000, 990, 1270), (620, 1000, 930, 920, 1010), (650, 930, 960, 915, 970), (680, 960, 915, 905, 975)]
EL += [SC(x, yo, yc, yh, yl, 1.0 + j * 0.07) for j, (x, yo, yc, yh, yl) in enumerate(P2)]
EL += [dict(k="sline", x1=545, y1=1200, x2=700, y2=1200, col="white", alpha=0.45, a=1.3, b=HB),
       dict(k="sring", x=590, y=1270, col="blue", r=18, a=1.55, b=HB),
       dict(k="stag", text="CONFIRM", style="outline", col="blue", size=20, x=540, y=1370, a=1.6, b=HB)]
# 5M panel
P3 = [(760, 1080, 1120, 1070, 1130), (788, 1120, 1100, 1090, 1130), (816, 1100, 1170, 1095, 1180), (844, 1170, 1205, 1160, 1225),
      (872, 1205, 1135, 1125, 1215), (900, 1135, 1060, 1050, 1145)]
RUN3 = [(928, 1060, 965, 955, 1070), (956, 965, 880, 870, 975), (984, 880, 790, 780, 890), (1012, 790, 708, 700, 800)]
EL += [SC(x, yo, yc, yh, yl, 1.9 + j * 0.07) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [dict(k="sbox", x1=860, y1=1150, x2=1040, y2=1235, col="red", fill=0.2, a=2.3, b=HB),
       dict(k="sbox", x1=860, y1=700, x2=1040, y2=1150, col="green", fill=0.16, up=True, g=0.5, a=2.3, b=HB),
       dict(k="sbox", x1=800, y1=1105, x2=1040, y2=1150, col="blue", fill=0.22, a=2.15, b=HB),
       dict(k="stag", text="SL", style="solid", col="red", size=14, x=1024, y=1250, a=2.4, b=HB)]
EL += [SC(x, yo, yc, yh, yl, 2.5 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(RUN3)]
EL += [dict(k="stag", text="TP HIT", style="solid", col="green", size=18, x=990, y=670, a=3.0, b=HB),
       dict(k="stag", text="FVG + TP", style="outline", col="green", size=20, x=900, y=1370, a=3.0, b=HB),
       dict(k="stag", text="1H SWEEP  >  15M CONFIRM  >  5M FVG ENTRY", style="outline", col="white", size=24, x=540, y=1500, a=3.2, b=HB),
       dict(k="stag", text="✓ NEVER MISS A SNIPER ENTRY AGAIN", style="outline", col="green", size=24, x=540, y=1590, a=3.5, b=HB)]

# ---- step 01 ----
EL += [dict(k="step", n="01", sub="1H LIQUIDITY SWEEP", col="gold", a=4.45, b=5.25)]
B1 = 13.72
EL += [dict(k="tabs", items=["1H", "15M", "5M"], keys=[(0, 0)], a=5.3, b=B1),
       C(0, 101, 104, 88, 90, 5.35, B1, g=0.5),
       C(1, 90, 95, 84, 94, 7.2, B1, g=1.3),
       dict(k="hl", p=104, i1=-1.4, i2=2.4, col="white", a=6.3, b=B1),
       dict(k="wtag", text="PREV HIGH", style="dark", size=24, i=-1.4, p=104, dx=0, dy=-34, anchor="l", a=6.3, b=B1),
       dict(k="hl", p=88, i1=-1.4, i2=2.4, col="white", a=6.8, b=B1),
       dict(k="wtag", text="PREV LOW", style="dark", size=24, i=-1.4, p=88, dx=0, dy=-34, anchor="l", a=6.8, b=B1),
       dict(k="ring", i=1, p=84, col="gold", r=30, a=8.0, b=B1),
       dict(k="wtag", text="LIQUIDITY GRAB", style="outline", col="gold", size=26, i=1, p=84, dx=90, dy=0, anchor="l", a=8.1, b=B1),
       dict(k="wtag", text="+ CLOSED INSIDE", style="outline", col="green", size=26, i=1, p=93, dx=80, dy=0, anchor="l", a=9.15, b=B1),
       dict(k="wtag", text="PREVIOUS 1H", style="dark", size=22, i=0, p=84, dx=0, dy=40, a=6.0, b=B1),
       dict(k="stag", text="✓ SETUP READY", style="solid", col="green", size=34, x=540, y=1520, a=12.64, b=B1)]

# ---- step 02 ----
EL += [dict(k="step", n="02", sub="15M CONFIRMATION", col="blue", a=13.8, b=15.15)]
B2 = 21.78
M = [(10, 101, 101.6, 98.6, 99), (11, 99, 99.5, 97.2, 97.5), (12, 97.5, 98.8, 97.1, 98.2), (13, 98.2, 98.5, 95.2, 95.5),
     (14, 95.5, 96.1, 93.7, 94), (15, 94, 95.3, 93.6, 94.8), (16, 94.8, 95, 91.8, 92), (17, 92, 92.4, 89.7, 90),
     (18, 90, 91.2, 89.1, 90.6), (19, 90.6, 90.9, 88.5, 88.8), (20, 88.8, 89.9, 88.6, 89.6)]
EL += [C(i, o, h, l, c, 15.3 + j * 0.1, B2) for j, (i, o, h, l, c) in enumerate(M)]
EL += [C(21, 89.6, 90.3, 86.2, 90.4, 17.6, B2, g=1.0), C(22, 90.4, 92.5, 90.1, 92.2, 20.3, B2), C(23, 92.2, 94, 91.9, 93.8, 20.5, B2), C(24, 93.8, 94.2, 92.9, 93.2, 20.7, B2)]
EL += [dict(k="tabs", items=["1H", "15M", "5M"], keys=[(15.2, 0), (15.5, 1)], a=15.2, b=B2),
       dict(k="hl", p=104, i1=8.5, i2=26, col="gold", alpha=0.8, a=15.5, b=B2),
       dict(k="wtag", text="1H TARGET", style="outline", col="gold", size=22, i=26, p=104, dx=0, dy=-30, anchor="r", a=15.6, b=B2),
       dict(k="hl", p=88.5, i1=17, i2=24.5, col="white", a=17.0, b=B2),
       dict(k="ring", i=21, p=86.2, col="gold", r=26, a=18.3, b=B2),
       dict(k="wtag", text="15M LIQUIDITY SWEEP", style="outline", col="gold", size=24, i=21, p=86.2, dx=70, dy=0, anchor="l", a=18.35, b=B2),
       dict(k="wtag", text="+ CLOSED INSIDE", style="outline", col="green", size=24, i=22, p=90.4, dx=70, dy=0, anchor="l", a=19.4, b=B2),
       dict(k="stag", text="✓ DIRECTION CONFIRMED", style="solid", col="blue", size=32, x=540, y=1520, a=20.0, b=B2)]

# ---- step 03 ----
EL += [dict(k="step", n="03", sub="5M FVG ENTRY", col="green", a=21.84, b=23.25)]
B3 = 32.3
F5 = [(40, 89, 89.3, 87.7, 88), (41, 88, 88.2, 86.2, 86.6), (42, 86.6, 87.7, 86.4, 87.4), (43, 87.4, 90.4, 87.2, 90.1),
      (44, 90.1, 92.7, 89.5, 92.4), (45, 92.4, 92.6, 91.4, 91.6), (46, 91.6, 91.8, 89.5, 90.0)]
EL += [C(i, o, h, l, c, 23.35 + j * 0.13, B3) for j, (i, o, h, l, c) in enumerate(F5)]
RUN = [(47, 90.0, 91.8, 89.8, 91.5), (48, 91.5, 94.2, 91.3, 94), (49, 94, 96.8, 93.7, 96.5), (50, 96.5, 99.3, 96.2, 99), (51, 99, 102.6, 98.7, 102.4), (52, 102.4, 104.3, 102, 104)]
EL += [C(i, o, h, l, c, 28.9 + j * 0.25, B3) for j, (i, o, h, l, c) in enumerate(RUN)]
EL += [dict(k="tabs", items=["1H", "15M", "5M"], keys=[(23.3, 1), (23.6, 2)], a=23.3, b=B3),
       dict(k="zone", p1=87.7, p2=89.5, i1=42, i2=48.5, col="blue", fill=0.22, a=24.6, b=B3),
       dict(k="wtag", text="FVG", style="outline", col="blue", size=24, i=42, p=88.6, dx=-14, dy=0, anchor="r", a=24.7, b=B3),
       dict(k="pos", i1=46.5, i2=52.6, entry=89.6, tp=104, sl=86.0, a=26.75, b=B3),
       dict(k="wtag", text="BUY ENTRY", style="outline", col="green", size=24, i=52.6, p=89.6, dx=14, dy=0, anchor="l", a=26.8, b=B3),
       dict(k="wtag", text="SL", style="solid", col="red", size=22, i=52.6, p=86.0, dx=14, dy=0, anchor="l", a=27.6, b=B3),
       dict(k="wtag", text="TP · 1H HIGH", style="outline", col="gold", size=22, i=52.6, p=104, dx=14, dy=0, anchor="l", a=29.2, b=B3),
       dict(k="wtag", text="1:4 RR", style="solid", col="green", size=30, i=50, p=106.2, dx=0, dy=0, a=30.96, b=B3)]

# ---- recap ----
EL += [dict(k="title", sub="BEFORE YOUR NEXT ENTRY", parts=[("REMEMBER ", "white"), ("3 STEPS", "gold")], size=70, y=560, a=32.36, b=34.66),
       dict(k="check", y=740, a=32.36, b=34.66, items=[("1H", "gold", "LIQUIDITY SWEEP", "Close back inside the previous 1H", 32.36),
                                                        ("15M", "blue", "SWEEP CONFIRMATION", "Same sweep on 15M = direction", 33.24),
                                                        ("5M", "green", "FVG ENTRY", "Buy the gap, stop below the sweep", 34.04)])]
# ---- CTA + end ----
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=34.72, b=38.3, dur=3.0, pct=100),
       dict(k="end", a=38.35, b=DUR + 1, tf=39.4)]

CAM = [(0, 0.5, 96, 230, 40, 0),
       (5.32, 0.5, 96, 230, 40, 0.01),
       (5.4, 0.5, 94.5, 200, 33, 4.2),
       (11.0, 0.5, 94, 175, 30, 1.6),
       (15.2, 18.5, 95, 56, 40, 0.01),
       (15.25, 18.5, 95, 44, 29, 2.4),
       (17.9, 20.5, 90, 66, 38, 0.7),
       (19.9, 18.5, 94, 44, 28, 1.0),
       (23.3, 44.5, 90, 92, 50, 0.01),
       (23.35, 45, 90, 80, 44, 1.6),
       (26.3, 48.0, 95.5, 56, 27, 1.8)]
SHAKE = [(8.0, 14), (18.3, 12), (26.8, 10), (30.96, 12)]
WHIP = [4.42, 13.78, 21.82, 32.34, 34.7, 38.33]
GLOW = [(0, "gold"), (13.78, "blue"), (21.82, "green"), (32.34, "gold")]
SFX = [("whoosh", t) for t in (4.42, 13.78, 21.82, 32.34, 34.7)] + [("ding", 8.0), ("ding", 12.64), ("ding", 18.3), ("ding", 26.8), ("ding", 30.96), ("money", 37.2)]

MODEL = ("N-MODEL", "TRIPLE LOCK")
MODEL_END = 38.35
