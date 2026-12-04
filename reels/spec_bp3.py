# Blueprint #3: Valid order block, 3 checks (sweep, FVG, BOS). CTA SMA
DUR = 31.8
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_bp3/music.mp3'
EL = []

def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)

# ---- hook: SWEEP | FVG | BOS ----
HB = 5.26
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="ORDER BLOCK BLUEPRINT", parts=[("VALID OB ", "white"), ("3 CHECKS", "gold")], size=78, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="SWEEP", style="solid", col="blue", size=28, x=180, y=570, a=0.05, b=HB),
       dict(k="stag", text="FVG", style="solid", col="green", size=28, x=540, y=570, a=1.3, b=HB),
       dict(k="stag", text="BOS", style="solid", col="gold", size=28, x=900, y=570, a=2.4, b=HB)]
# panel 1: sweep of a previous low
EL += [dict(k="sline", x1=80, y1=1095, x2=330, y2=1095, col="white", alpha=0.5, a=0.3, b=HB)]
P1 = [(95, 880, 940, 870, 950), (125, 940, 1000, 930, 1010), (155, 1000, 1070, 990, 1095), (185, 1070, 1030, 1020, 1080),
      (215, 1030, 1060, 1015, 1075), (245, 1060, 1080, 1050, 1090), (275, 1080, 1100, 1065, 1160), (305, 1100, 990, 975, 1110)]
EL += [SC(x, yo, yc, yh, yl, 0.2 + j * 0.08, g=0.6 if j == 6 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P1)]
EL += [dict(k="sring", x=275, y=1160, col="blue", r=18, a=0.95, b=HB),
       dict(k="stag", text="SWEEP", style="outline", col="blue", size=20, x=180, y=1370, a=1.0, b=HB)]
# panel 2: displacement leaves a gap
P2 = [(420, 1080, 1100, 1070, 1115), (455, 1100, 1020, 1010, 1110), (490, 1020, 880, 870, 1030), (525, 880, 820, 800, 890),
      (560, 820, 845, 810, 855), (595, 845, 800, 790, 855), (630, 800, 760, 750, 810)]
EL += [dict(k="sbox", x1=440, y1=890, x2=680, y2=1010, col="green", fill=0.18, a=1.9, b=HB)]
EL += [SC(x, yo, yc, yh, yl, 1.35 + j * 0.08, g=0.5 if j == 2 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P2)]
EL += [dict(k="stag", text="GAP", style="outline", col="green", size=20, x=540, y=1370, a=1.95, b=HB)]
# panel 3: break of structure
EL += [dict(k="sline", x1=750, y1=900, x2=1060, y2=900, col="gold", alpha=0.75, a=2.45, b=HB)]
P3 = [(770, 1000, 960, 950, 1010), (805, 960, 920, 900, 975), (840, 920, 990, 910, 1000), (875, 990, 1040, 980, 1050),
      (910, 1040, 960, 950, 1060), (945, 960, 870, 860, 970), (980, 870, 820, 800, 880), (1015, 820, 780, 770, 830)]
EL += [SC(x, yo, yc, yh, yl, 2.5 + j * 0.08, g=0.5 if j == 5 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [dict(k="stag", text="BOS", style="solid", col="gold", size=16, x=840, y=872, a=3.15, b=HB),
       dict(k="stag", text="BREAK", style="outline", col="gold", size=20, x=900, y=1370, a=3.2, b=HB),
       dict(k="stag", text="SWEEP  >  GAP  >  BREAK", style="outline", col="white", size=24, x=540, y=1500, a=3.85, b=HB),
       dict(k="stag", text="✓ ALL 3 = VALID ORDER BLOCK", style="outline", col="green", size=24, x=540, y=1590, a=4.4, b=HB)]

# ---- world chart ----
BE = 20.56
PRE = [(0, 100.5, 100.8, 99.6, 99.8), (1, 99.8, 100.0, 98.7, 98.9), (2, 98.9, 99.2, 97.8, 98.0), (3, 98.0, 98.3, 97.0, 97.2),
       (4, 97.2, 97.6, 96.5, 96.8), (5, 96.8, 98.0, 96.7, 97.8), (6, 97.8, 99.5, 97.6, 99.2), (7, 99.2, 99.4, 98.3, 98.5),
       (8, 98.5, 98.7, 97.5, 97.7), (9, 97.7, 97.9, 96.9, 97.1)]
DISP = [(11, 96.4, 98.6, 96.3, 98.4), (12, 98.4, 100.6, 98.3, 100.4), (13, 100.4, 101.4, 100.0, 101.2)]
RET = [(14, 101.2, 101.3, 100.2, 100.4), (15, 100.4, 100.5, 99.2, 99.4), (16, 99.4, 100.8, 99.1, 100.6), (17, 100.6, 102.0, 100.4, 101.8)]
TABS = ["SWEEP", "FVG", "BOS"]

# check 01: sweep
EL += [dict(k="step", n="01", sub="IT SWEPT LIQUIDITY", col="blue", a=5.32, b=6.2)]
EL += [C(i, o, h, l, c, 6.25 + j * 0.07, BE) for j, (i, o, h, l, c) in enumerate(PRE)]
EL += [dict(k="tabs", items=TABS, keys=[(6.2, 0)], a=6.2, b=10.56),
       dict(k="hl", p=96.5, i1=3.5, i2=12, col="white", alpha=0.6, a=7.6, b=BE),
       dict(k="wtag", text="PREVIOUS LOW", style="dark", size=22, i=4, p=96.5, dy=34, anchor="c", a=7.6, b=10.5),
       C(10, 97.1, 97.3, 96.0, 96.4, 8.4, BE, g=0.8),
       dict(k="ring", i=10, p=96.0, col="blue", r=24, a=8.96, b=10.5),
       dict(k="wtag", text="SWEPT", style="outline", col="blue", size=24, i=10, p=96.0, dx=46, anchor="l", a=9.0, b=10.5),
       dict(k="zone", p1=96.0, p2=97.3, i1=9.6, i2=18.5, col="gold", fill=0.12, a=9.7, b=BE),
       dict(k="wtag", text="ORDER BLOCK", style="solid", col="gold", size=22, i=13, p=97.3, dy=-30, a=9.75, b=10.5)]

# check 02: FVG
EL += [dict(k="step", n="02", sub="IT LEFT A FAIR VALUE GAP", col="green", a=10.6, b=11.4)]
EL += [C(i, o, h, l, c, 11.5 + j * 0.35, BE, g=0.6) for j, (i, o, h, l, c) in enumerate(DISP)]
EL += [dict(k="tabs", items=TABS, keys=[(11.4, 0), (11.7, 1)], a=11.4, b=16.0),
       dict(k="zone", p1=98.6, p2=100.0, i1=11.6, i2=18.5, col="green", fill=0.16, a=12.64, b=BE),
       dict(k="wtag", text="FVG", style="solid", col="green", size=24, i=15.5, p=99.3, a=12.7, b=16.0),
       dict(k="stag", text="DISPLACEMENT", style="solid", col="gold", size=34, x=540, y=1520, a=13.4, b=16.0)]

# check 03: BOS
EL += [dict(k="step", n="03", sub="IT BROKE STRUCTURE", col="gold", a=16.04, b=16.85)]
EL += [dict(k="tabs", items=TABS, keys=[(16.9, 1), (17.2, 2)], a=16.9, b=BE),
       dict(k="hl", p=99.5, i1=6, i2=13.5, col="gold", alpha=0.9, a=17.1, b=BE),
       dict(k="wtag", text="LAST HIGH", style="dark", size=22, i=6, p=99.5, dy=-34, anchor="c", a=17.1, b=18.8),
       dict(k="ring", i=12, p=100.4, col="gold", r=22, a=18.9, b=19.9),
       dict(k="wtag", text="BOS", style="solid", col="gold", size=26, i=9.5, p=99.5, dy=-36, a=18.9, b=BE)]
EL += [C(i, o, h, l, c, 19.3 + j * 0.25, BE) for j, (i, o, h, l, c) in enumerate(RET)]
EL += [dict(k="stag", text="✓ VALID ORDER BLOCK", style="solid", col="green", size=34, x=540, y=1520, a=19.9, b=BE)]

# ---- recap / CTA / end ----
EL += [dict(k="title", sub="BEFORE YOU TRUST AN OB", parts=[("3 ", "white"), ("CHECKS", "gold")], size=70, y=560, a=20.6, b=25.62),
       dict(k="check", y=740, a=20.6, b=25.62, items=[("01", "blue", "SWEEP", "Took out a previous low", 20.6),
                                                        ("02", "green", "GAP", "Left a fair value gap", 21.36),
                                                        ("03", "gold", "BREAK", "Closed above the last high", 21.76)]),
       dict(k="stag", text="ALL 3 = VALID", style="solid", col="green", size=32, x=540, y=1480, a=23.36, b=25.62),
       dict(k="stag", text="MISS ONE = SKIP", style="solid", col="red", size=32, x=540, y=1580, a=24.3, b=25.62),
       dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=25.66, b=29.4, dur=3.3, pct=100),
       dict(k="end", a=29.45, b=DUR + 1, tf=30.4)]

CAM = [(0, 5, 98.4, 60, 120, 0),
       (6.2, 5, 98.4, 60, 120, 0.01),
       (6.25, 5.5, 98.3, 56, 112, 2.2),
       (8.6, 9, 96.8, 80, 150, 0.6),
       (9.6, 8, 97.8, 58, 112, 0.9),
       (11.4, 10, 98.6, 54, 100, 1.2),
       (12.5, 12, 99.3, 72, 135, 0.6),
       (13.6, 10.5, 98.8, 52, 98, 1.4),
       (16.9, 9.5, 99.2, 56, 104, 1.0),
       (18.6, 10, 99.6, 70, 128, 0.5),
       (19.2, 11, 99.0, 50, 94, 1.2)]
SHAKE = [(8.96, 14), (12.64, 10), (18.9, 12)]
WHIP = [5.28, 10.56, 16.0, 20.58, 25.62, 29.43]
GLOW = [(0, "gold"), (5.28, "blue"), (10.56, "green"), (16.0, "gold")]
SFX = [("whoosh", t) for t in (5.28, 10.56, 16.0, 20.58, 25.62)] + [("ding", 8.96), ("ding", 12.64), ("ding", 18.9), ("money", 28.3)]

MODEL = ("N-MODEL", "3-CHECK BLOCK")
MODEL_END = 29.45
