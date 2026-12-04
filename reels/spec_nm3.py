# N-Model #3: the 3 liquidity pools (equal lows, Asia low, yesterday's low). CTA SMA
DUR = 25.2
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_nm3/music.mp3'
MODEL = ("N-MODEL", "LIQUIDITY")
MODEL_END = 22.95
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
HB = 5.36
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="N-MODEL · STEP 1", parts=[("3 LIQUIDITY ", "white"), ("POOLS", "gold")], size=78, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="EQUAL LOWS", style="solid", col="blue", size=24, x=180, y=570, a=0.1, b=HB),
       dict(k="stag", text="ASIA LOW", style="solid", col="gold", size=24, x=540, y=570, a=1.4, b=HB),
       dict(k="stag", text="YESTERDAY", style="solid", col="green", size=24, x=900, y=570, a=2.5, b=HB)]
EL += [dict(k="sline", x1=80, y1=1095, x2=330, y2=1095, col="blue", alpha=0.8, a=0.4, b=HB)]
P1 = [(95, 900, 980, 890, 990), (125, 980, 1060, 970, 1095), (155, 1060, 990, 980, 1070), (185, 990, 1010, 975, 1025),
      (215, 1010, 1080, 1000, 1095), (245, 1080, 1040, 1030, 1090), (275, 1040, 1075, 1030, 1150), (305, 1075, 980, 970, 1085)]
EL += [SC(x, yo, yc, yh, yl, 0.2 + j * 0.1, g=0.6 if j == 6 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P1)]
EL += [dict(k="sring", x=275, y=1150, col="blue", r=18, a=1.0, b=HB),
       dict(k="stag", text="SWEPT", style="outline", col="blue", size=20, x=180, y=1370, a=1.05, b=HB)]
EL += [dict(k="sbox", x1=395, y1=900, x2=595, y2=1060, col="gold", fill=0.1, a=1.5, b=HB),
       dict(k="sline", x1=395, y1=1060, x2=700, y2=1060, col="gold", alpha=0.8, a=1.5, b=HB)]
P2 = [(415, 980, 950, 920, 1000), (447, 950, 1010, 940, 1030), (479, 1010, 960, 935, 1050), (511, 960, 1000, 930, 1060),
      (543, 1000, 970, 950, 1040), (575, 970, 1000, 960, 1020), (620, 1000, 1050, 990, 1055), (650, 1050, 1090, 1040, 1130),
      (680, 1090, 1010, 1000, 1100)]
EL += [SC(x, yo, yc, yh, yl, 1.55 + j * 0.08, g=0.6 if j == 7 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P2)]
EL += [dict(k="sring", x=650, y=1130, col="gold", r=18, a=2.2, b=HB),
       dict(k="stag", text="SWEPT", style="outline", col="gold", size=20, x=540, y=1370, a=2.25, b=HB)]
EL += [dict(k="sbox", x1=742, y1=880, x2=900, y2=1100, col="white", fill=0.05, a=2.6, b=HB),
       dict(k="sline", x1=742, y1=1100, x2=1060, y2=1100, col="green", alpha=0.8, a=2.6, b=HB)]
P3 = [(760, 900, 960, 890, 980), (790, 960, 1020, 950, 1050), (820, 1020, 1060, 1010, 1100), (850, 1060, 1000, 990, 1080),
      (880, 1000, 1030, 980, 1050), (930, 1030, 1070, 1020, 1080), (960, 1070, 1110, 1060, 1160), (990, 1110, 1000, 990, 1120),
      (1020, 1000, 930, 920, 1010)]
EL += [SC(x, yo, yc, yh, yl, 2.65 + j * 0.08, g=0.6 if j == 6 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [dict(k="sring", x=960, y=1160, col="green", r=18, a=3.3, b=HB),
       dict(k="stag", text="SWEPT", style="outline", col="green", size=20, x=900, y=1370, a=3.35, b=HB),
       dict(k="stag", text="EQUAL LOWS  ·  ASIA LOW  ·  YESTERDAY'S LOW", style="outline", col="white", size=22, x=540, y=1500, a=3.6, b=HB),
       dict(k="stag", text="✓ NO LIQUIDITY, NO TRADE", style="outline", col="green", size=24, x=540, y=1590, a=4.2, b=HB)]

BE = 19.7
A = [(0, 99.0, 99.2, 98.2, 98.4), (1, 98.4, 98.6, 97.2, 97.4), (2, 97.4, 97.6, 96.4, 96.6), (3, 96.6, 97.2, 96.0, 97.0),
     (4, 97.0, 98.2, 96.9, 98.0), (5, 98.0, 98.4, 97.3, 97.5), (6, 97.5, 97.7, 96.5, 96.7), (7, 96.7, 97.3, 96.0, 97.1),
     (8, 97.1, 97.6, 96.8, 97.3)]
B = [(20, 99.0, 99.6, 98.6, 99.3), (21, 99.3, 99.9, 99.0, 99.2), (22, 99.2, 99.4, 98.4, 98.6), (23, 98.6, 99.1, 98.0, 98.9),
     (24, 98.9, 99.7, 98.7, 99.5), (25, 99.5, 100.0, 99.2, 99.4), (26, 99.4, 99.5, 98.6, 98.8), (27, 98.8, 99.3, 98.2, 99.1),
     (28, 99.1, 99.6, 98.9, 99.3), (29, 99.3, 99.4, 98.7, 98.9)]
LDN = [(30, 98.9, 99.0, 98.3, 98.4), (31, 98.4, 98.5, 97.4, 97.9), (32, 97.9, 99.0, 97.8, 98.8)]
CY_ = [(40, 97.5, 97.8, 96.8, 97.0), (41, 97.0, 97.2, 96.0, 96.3), (42, 96.3, 96.8, 95.6, 96.6), (43, 96.6, 96.7, 95.4, 95.6),
       (44, 95.6, 96.2, 95.0, 96.0), (45, 96.0, 96.9, 95.8, 96.7), (46, 96.7, 97.0, 96.2, 96.5)]
TD = [(47, 96.5, 96.6, 95.6, 95.8), (48, 95.8, 95.9, 94.5, 95.3)]
TD2 = [(49, 95.3, 96.9, 95.2, 96.7), (50, 96.7, 98.0, 96.6, 97.9), (51, 97.9, 98.6, 97.5, 98.4)]
TABS = ["EQL", "ASIA", "PDL"]
EL += [dict(k="step", n="01", sub="EQUAL LOWS", col="blue", a=5.44, b=6.4)]
EL += [C(i, o, h, l, c, 6.45 + j * 0.08, 11.0) for j, (i, o, h, l, c) in enumerate(A)]
EL += [dict(k="tabs", items=TABS, keys=[(6.4, 0)], a=6.4, b=11.04),
       dict(k="ring", i=3, p=96.0, col="blue", r=20, a=7.44, b=11.0),
       dict(k="ring", i=7, p=96.0, col="blue", r=20, a=7.6, b=11.0),
       dict(k="hl", p=96.0, i1=2, i2=11, col="blue", alpha=0.9, a=7.0, b=11.0),
       dict(k="wtag", text="EQUAL LOWS", style="solid", col="blue", size=22, i=5, p=96.0, dy=34, a=7.0, b=9.2),
       dict(k="wtag", text="STOPS STACKED BELOW", style="outline", col="red", size=22, i=5, p=96.0, dy=40, a=9.28, b=11.0),
       C(9, 97.3, 97.4, 95.4, 96.4, 10.0, 11.0, g=0.8),
       dict(k="ring", i=9, p=95.4, col="gold", r=24, a=10.3, b=11.0)]
EL += [dict(k="step", n="02", sub="THE ASIA LOW", col="gold", a=11.08, b=11.9)]
EL += [C(i, o, h, l, c, 11.95 + j * 0.05, 14.7) for j, (i, o, h, l, c) in enumerate(B)]
EL += [C(i, o, h, l, c, 13.3 + j * 0.35, 14.7, g=0.7 if i == 31 else 0.22) for j, (i, o, h, l, c) in enumerate(LDN)]
EL += [dict(k="tabs", items=TABS, keys=[(11.9, 0), (12.2, 1)], a=11.9, b=14.75),
       dict(k="zone", p1=98.0, p2=100.0, i1=19.5, i2=29.5, col="gold", fill=0.08, a=12.1, b=14.7),
       dict(k="hl", p=98.0, i1=19.5, i2=33.5, col="gold", alpha=0.9, a=12.4, b=14.7),
       dict(k="wtag", text="ASIA LOW", style="dark", size=22, i=19.5, p=98.0, dy=34, anchor="l", a=12.4, b=14.7),
       dict(k="ring", i=31, p=97.4, col="gold", r=24, a=14.0, b=14.7),
       dict(k="wtag", text="LONDON RUNS IT", style="outline", col="gold", size=22, i=31, p=97.4, dy=44, a=14.0, b=14.7)]
EL += [dict(k="step", n="03", sub="YESTERDAY'S LOW", col="green", a=14.76, b=15.6)]
EL += [C(i, o, h, l, c, 15.65 + j * 0.05, BE) for j, (i, o, h, l, c) in enumerate(CY_)]
EL += [C(i, o, h, l, c, 16.6 + j * 0.3, BE, g=0.7 if i == 48 else 0.22) for j, (i, o, h, l, c) in enumerate(TD)]
EL += [C(i, o, h, l, c, 18.1 + j * 0.25, BE, g=0.5) for j, (i, o, h, l, c) in enumerate(TD2)]
EL += [dict(k="tabs", items=TABS, keys=[(15.6, 1), (15.9, 2)], a=15.6, b=BE),
       dict(k="zone", p1=94.8, p2=98.0, i1=39.5, i2=46.5, col="white", fill=0.04, a=15.7, b=BE),
       dict(k="wtag", text="YESTERDAY", style="dark", size=22, i=43, p=98.0, dy=-30, a=15.7, b=BE),
       dict(k="hl", p=95.0, i1=39.5, i2=52, col="green", alpha=0.9, a=16.28, b=BE),
       dict(k="wtag", text="PDL", style="solid", col="green", size=22, i=52, p=95.0, dx=12, anchor="l", a=16.3, b=BE),
       dict(k="ring", i=48, p=94.5, col="green", r=24, a=17.2, b=BE),
       dict(k="wtag", text="SWEPT", style="outline", col="green", size=22, i=48, p=94.5, dy=44, a=17.25, b=BE),
       dict(k="zone", p1=95.9, p2=96.6, i1=48.6, i2=52.5, col="green", fill=0.2, a=19.04, b=BE),
       dict(k="wtag", text="NOW THE GAP", style="solid", col="gold", size=22, i=50.5, p=96.25, dx=60, anchor="l", a=19.04, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=19.76, b=22.9, dur=2.9, pct=100),
       dict(k="end", a=22.95, b=DUR + 1, tf=23.9)]
CAM = [(0, 5, 97.4, 62, 120, 0),
       (6.4, 5, 97.4, 62, 120, 0.01),
       (6.45, 5, 97.4, 58, 112, 1.6),
       (9.9, 8, 96.2, 78, 140, 0.5),
       (11.7, 26, 99.0, 56, 115, 0.8),
       (13.6, 30, 98.2, 76, 140, 0.5),
       (15.3, 45.5, 96.3, 54, 100, 0.8),
       (16.9, 47.5, 95.2, 74, 130, 0.5),
       (17.9, 47, 96.0, 56, 100, 0.8)]
SHAKE = [(10.3, 14), (14.0, 12), (17.2, 12)]
WHIP = [5.4, 11.04, 14.72, 19.72, 22.93]
GLOW = [(0, "gold"), (5.4, "blue"), (11.04, "gold"), (14.72, "green")]
SFX = [("whoosh", t) for t in (5.4, 11.04, 14.72, 19.72)] + [("ding", 10.3), ("ding", 14.0), ("ding", 17.2), ("money", 21.8)]
