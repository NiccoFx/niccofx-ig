# N-Model #1: core (sweep -> gap -> retest). CTA SMA
DUR = 30.2
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_nm1/music.mp3'
MODEL = ("N-MODEL", "CORE")
MODEL_END = 27.95
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
HB = 5.4
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="NICCOFX GOLD MODEL", parts=[("THE ", "white"), ("N-MODEL", "gold")], size=84, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="SWEEP", style="solid", col="blue", size=28, x=180, y=570, a=0.1, b=HB),
       dict(k="stag", text="GAP", style="solid", col="green", size=28, x=540, y=570, a=1.2, b=HB),
       dict(k="stag", text="RETEST", style="solid", col="gold", size=28, x=900, y=570, a=2.3, b=HB)]
EL += [dict(k="sline", x1=80, y1=1095, x2=330, y2=1095, col="white", alpha=0.5, a=0.3, b=HB)]
P1 = [(95, 880, 940, 870, 950), (125, 940, 1000, 930, 1010), (155, 1000, 1070, 990, 1095), (185, 1070, 1030, 1020, 1080),
      (215, 1030, 1060, 1015, 1075), (245, 1060, 1080, 1050, 1090), (275, 1080, 1100, 1065, 1160), (305, 1100, 990, 975, 1110)]
EL += [SC(x, yo, yc, yh, yl, 0.2 + j * 0.08, g=0.6 if j == 6 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P1)]
EL += [dict(k="sring", x=275, y=1160, col="blue", r=18, a=0.95, b=HB),
       dict(k="stag", text="SWEPT", style="outline", col="blue", size=20, x=180, y=1370, a=1.0, b=HB)]
P2 = [(420, 1080, 1100, 1070, 1115), (455, 1100, 1020, 1010, 1110), (490, 1020, 880, 870, 1030), (525, 880, 820, 800, 890),
      (560, 820, 845, 810, 855), (595, 845, 800, 790, 855), (630, 800, 760, 750, 810)]
EL += [dict(k="sbox", x1=440, y1=890, x2=680, y2=1010, col="green", fill=0.18, a=1.7, b=HB)]
EL += [SC(x, yo, yc, yh, yl, 1.25 + j * 0.08, g=0.5 if j == 2 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P2)]
EL += [dict(k="stag", text="FVG", style="outline", col="green", size=20, x=540, y=1370, a=1.75, b=HB)]
EL += [dict(k="sbox", x1=790, y1=930, x2=1050, y2=1040, col="green", fill=0.16, a=2.6, b=HB)]
P3 = [(790, 1150, 1050, 1040, 1160), (825, 1050, 920, 910, 1060), (860, 920, 860, 850, 930), (895, 860, 900, 850, 910),
      (930, 900, 960, 890, 985), (965, 960, 890, 880, 970), (1000, 890, 830, 820, 900), (1035, 830, 780, 770, 840)]
EL += [SC(x, yo, yc, yh, yl, 2.35 + j * 0.1, g=0.5 if j == 4 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [dict(k="sring", x=930, y=985, col="gold", r=18, a=2.85, b=HB),
       dict(k="stag", text="ENTRY", style="outline", col="gold", size=20, x=900, y=1370, a=2.9, b=HB),
       dict(k="stag", text="SWEEP  >  GAP  >  RETEST", style="outline", col="white", size=24, x=540, y=1500, a=3.6, b=HB),
       dict(k="stag", text="✓ IT DRAWS AN N ON THE CHART", style="outline", col="green", size=24, x=540, y=1590, a=4.3, b=HB)]

BE = 20.68
PRE = [(0, 100.5, 100.8, 99.6, 99.8), (1, 99.8, 100.0, 98.7, 98.9), (2, 98.9, 99.2, 97.8, 98.0), (3, 98.0, 98.3, 97.0, 97.2),
       (4, 97.2, 97.6, 96.5, 96.8), (5, 96.8, 98.0, 96.7, 97.8), (6, 97.8, 99.5, 97.6, 99.2), (7, 99.2, 99.4, 98.3, 98.5),
       (8, 98.5, 98.7, 97.5, 97.7), (9, 97.7, 97.9, 96.9, 97.1)]
DISP = [(11, 96.4, 98.6, 96.3, 98.4), (12, 98.4, 100.6, 98.3, 100.4), (13, 100.4, 101.4, 100.0, 101.2)]
RET = [(14, 101.2, 101.3, 100.2, 100.4), (15, 100.4, 100.5, 99.3, 99.6)]
RALLY = [(16, 99.6, 101.0, 99.5, 100.8), (17, 100.8, 102.4, 100.6, 102.2), (18, 102.2, 103.8, 102.0, 103.6)]
TABS = ["SWEEP", "GAP", "RETEST"]
EL += [dict(k="step", n="01", sub="WAIT FOR LIQUIDITY", col="blue", a=5.46, b=6.4)]
EL += [C(i, o, h, l, c, 6.45 + j * 0.07, BE) for j, (i, o, h, l, c) in enumerate(PRE)]
EL += [dict(k="tabs", items=TABS, keys=[(6.4, 0)], a=6.4, b=10.36),
       dict(k="hl", p=96.5, i1=3.5, i2=12, col="white", alpha=0.6, a=6.95, b=BE),
       dict(k="wtag", text="LIQUIDITY", style="dark", size=22, i=4, p=96.5, dy=34, anchor="c", a=6.95, b=10.3),
       C(10, 97.1, 97.3, 96.0, 96.4, 8.5, BE, g=0.8),
       dict(k="ring", i=10, p=96.0, col="blue", r=24, a=9.0, b=10.3),
       dict(k="wtag", text="SWEPT", style="outline", col="blue", size=24, i=10, p=96.0, dx=46, anchor="l", a=9.05, b=10.3)]
EL += [dict(k="step", n="02", sub="THE GAP", col="green", a=10.4, b=11.24)]
EL += [C(i, o, h, l, c, 11.9 + j * 0.3, BE, g=0.6) for j, (i, o, h, l, c) in enumerate(DISP)]
EL += [dict(k="tabs", items=TABS, keys=[(11.24, 0), (11.5, 1)], a=11.24, b=14.85),
       dict(k="zone", p1=98.6, p2=100.0, i1=11.6, i2=19.5, col="green", fill=0.16, a=13.52, b=BE),
       dict(k="wtag", text="FAIR VALUE GAP", style="solid", col="green", size=22, i=16, p=99.3, a=13.6, b=16.6)]
EL += [dict(k="step", n="03", sub="THE RETEST", col="gold", a=14.88, b=15.62)]
EL += [C(i, o, h, l, c, 16.5 + j * 0.6, BE) for j, (i, o, h, l, c) in enumerate(RET)]
EL += [dict(k="tabs", items=TABS, keys=[(15.65, 1), (15.95, 2)], a=15.65, b=BE),
       dict(k="ring", i=15, p=99.3, col="gold", r=22, a=17.9, b=19.0),
       dict(k="pos", i1=15.5, i2=21, entry=99.6, tp=103.6, sl=95.8, a=18.3, b=BE),
       dict(k="wtag", text="BUY ENTRY", style="outline", col="green", size=22, i=21, p=99.6, dx=12, anchor="l", a=18.35, b=BE),
       dict(k="wtag", text="SL · BELOW SWEEP", style="solid", col="red", size=20, i=21, p=95.8, dx=12, anchor="l", a=19.3, b=BE),
       dict(k="wtag", text="TP", style="outline", col="green", size=22, i=21, p=103.6, dx=12, anchor="l", a=20.1, b=BE)]
EL += [C(i, o, h, l, c, 19.6 + j * 0.25, BE) for j, (i, o, h, l, c) in enumerate(RALLY)]
EL += [dict(k="title", sub="SWEEP · GAP · RETEST", parts=[("IT DRAWS AN ", "white"), ("N", "gold")], size=76, y=560, a=20.72, b=24.4),
       dict(k="check", y=740, a=20.72, b=24.4, items=[("01", "blue", "SWEEP", "Wait for a clear low to be taken", 20.72),
                                                       ("02", "green", "GAP", "The push up leaves a fair value gap", 21.44),
                                                       ("03", "gold", "RETEST", "Enter in the gap, stop below the sweep", 22.0)]),
       dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=24.44, b=27.9, dur=3.0, pct=100),
       dict(k="end", a=27.95, b=DUR + 1, tf=28.9)]
CAM = [(0, 5, 98.4, 60, 120, 0),
       (6.4, 5, 98.4, 60, 120, 0.01),
       (6.45, 5.5, 98.3, 56, 112, 2.0),
       (8.7, 9, 96.8, 80, 150, 0.6),
       (9.7, 8, 97.8, 58, 112, 0.9),
       (11.5, 10, 98.6, 54, 100, 1.2),
       (13.3, 12, 99.3, 72, 135, 0.6),
       (14.2, 11, 98.9, 52, 98, 1.0),
       (16.2, 13, 99.6, 64, 120, 1.0),
       (18.2, 14.5, 99.6, 46, 86, 1.2)]
SHAKE = [(9.0, 14), (13.52, 10), (17.9, 12)]
WHIP = [5.44, 10.36, 14.85, 20.7, 24.42, 27.93]
GLOW = [(0, "gold"), (5.44, "blue"), (10.36, "green"), (14.85, "gold")]
SFX = [("whoosh", t) for t in (5.44, 10.36, 14.85, 20.7, 24.42)] + [("ding", 9.0), ("ding", 13.52), ("ding", 17.9), ("money", 26.8)]
TILT=[(0,0.16,0.08),(30,0.16,-0.08)]
