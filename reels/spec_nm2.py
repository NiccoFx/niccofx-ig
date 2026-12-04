# N-Model #2: the gap retest (CE entry, stop, target). CTA TRADING
DUR = 26.2
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_nm2/music.mp3'
MODEL = ("N-MODEL", "GAP RETEST")
MODEL_END = 23.95
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
HB = 5.06
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="N-MODEL ENTRY", parts=[("THE GAP ", "white"), ("RETEST", "gold")], size=80, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="TOO EARLY", style="solid", col="red", size=26, x=180, y=570, a=0.1, b=HB),
       dict(k="stag", text="50% LINE", style="solid", col="blue", size=26, x=540, y=570, a=1.4, b=HB),
       dict(k="stag", text="TARGET", style="solid", col="green", size=26, x=900, y=570, a=2.5, b=HB)]
# panel 1: entry at the top of the gap, price runs through
EL += [dict(k="sbox", x1=85, y1=930, x2=330, y2=1040, col="green", fill=0.14, a=0.5, b=HB),
       dict(k="sline", x1=85, y1=930, x2=330, y2=930, col="red", alpha=0.9, a=0.6, b=HB)]
Q1 = [(100, 1150, 1050, 1040, 1160), (135, 1050, 920, 910, 1060), (170, 920, 860, 850, 930), (205, 860, 880, 850, 890),
      (240, 880, 960, 870, 970), (275, 960, 1060, 950, 1080), (310, 1060, 1150, 1050, 1190)]
EL += [SC(x, yo, yc, yh, yl, 0.2 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(Q1)]
EL += [dict(k="stag", text="ENTRY", style="solid", col="red", size=14, x=120, y=905, a=0.7, b=HB),
       dict(k="stag", text="STOPPED", style="outline", col="red", size=20, x=180, y=1370, a=1.1, b=HB)]
# panel 2: wait for 50%
EL += [dict(k="sbox", x1=410, y1=930, x2=690, y2=1040, col="green", fill=0.14, a=1.5, b=HB),
       dict(k="sline", x1=410, y1=985, x2=690, y2=985, col="blue", alpha=0.95, a=1.6, b=HB)]
Q2 = [(430, 1150, 1050, 1040, 1160), (465, 1050, 920, 910, 1060), (500, 920, 860, 850, 930), (535, 860, 900, 850, 910),
      (570, 900, 960, 890, 985), (605, 960, 890, 880, 970), (640, 890, 830, 820, 900), (675, 830, 790, 780, 840)]
EL += [SC(x, yo, yc, yh, yl, 1.45 + j * 0.1, g=0.5 if j == 4 else 0.2) for j, (x, yo, yc, yh, yl) in enumerate(Q2)]
EL += [dict(k="sring", x=570, y=985, col="blue", r=18, a=1.95, b=HB),
       dict(k="stag", text="ENTRY", style="outline", col="blue", size=20, x=540, y=1370, a=2.0, b=HB)]
# panel 3: target liquidity
EL += [dict(k="sbox", x1=820, y1=800, x2=1050, y2=1040, col="green", fill=0.12, a=2.6, b=HB),
       dict(k="sbox", x1=820, y1=1040, x2=1050, y2=1110, col="red", fill=0.2, a=2.6, b=HB),
       dict(k="sline", x1=740, y1=800, x2=1060, y2=800, col="green", alpha=0.8, a=2.55, b=HB)]
Q3 = [(760, 1100, 1060, 1050, 1110), (790, 1060, 1020, 1000, 1070), (820, 1020, 1040, 1010, 1050), (850, 1040, 960, 950, 1050),
      (880, 960, 920, 900, 970), (910, 920, 870, 860, 930), (940, 870, 880, 850, 890), (970, 880, 830, 820, 890), (1000, 830, 805, 790, 840)]
EL += [SC(x, yo, yc, yh, yl, 2.65 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(Q3)]
EL += [dict(k="stag", text="TP HIT", style="solid", col="green", size=18, x=990, y=775, a=3.7, b=HB),
       dict(k="stag", text="LIQUIDITY", style="outline", col="green", size=20, x=900, y=1370, a=3.7, b=HB),
       dict(k="stag", text="SWEEP  >  GAP  >  50% RETEST", style="outline", col="white", size=24, x=540, y=1500, a=3.9, b=HB),
       dict(k="stag", text="✓ NO RETEST, NO TRADE", style="outline", col="green", size=24, x=540, y=1590, a=4.4, b=HB)]

BE = 20.98
PRE = [(0, 100.5, 100.8, 99.6, 99.8), (1, 99.8, 100.0, 98.7, 98.9), (2, 98.9, 99.2, 97.8, 98.0), (3, 98.0, 98.3, 97.0, 97.2),
       (4, 97.2, 97.6, 96.5, 96.8), (5, 96.8, 98.0, 96.7, 97.8), (6, 97.8, 99.5, 97.6, 99.2), (7, 99.2, 99.4, 98.3, 98.5),
       (8, 98.5, 98.7, 97.5, 97.7), (9, 97.7, 97.9, 96.9, 97.1), (10, 97.1, 97.3, 96.0, 96.4)]
DISP = [(11, 96.4, 98.6, 96.3, 98.4), (12, 98.4, 100.6, 98.3, 100.4), (13, 100.4, 101.4, 100.0, 101.2)]
RALLY = [(16, 99.6, 101.2, 99.5, 101.0), (17, 101.0, 102.6, 100.8, 102.4), (18, 102.4, 103.8, 102.2, 103.6)]
TABS = ["GAP", "50%", "STOP/TP"]
EL += [dict(k="step", n="01", sub="MARK THE GAP", col="gold", a=5.12, b=5.95)]
EL += [C(i, o, h, l, c, 6.0 + j * 0.06, BE, g=0.8 if i == 10 else 0.22) for j, (i, o, h, l, c) in enumerate(PRE)]
EL += [C(i, o, h, l, c, 6.8 + j * 0.15, BE, g=0.6) for j, (i, o, h, l, c) in enumerate(DISP)]
EL += [dict(k="tabs", items=TABS, keys=[(6.0, 0)], a=6.0, b=8.9),
       dict(k="ring", i=10, p=96.0, col="blue", r=22, a=6.56, b=8.9),
       dict(k="wtag", text="SWEEP", style="outline", col="blue", size=22, i=10, p=96.0, dx=40, anchor="l", a=6.6, b=8.9),
       dict(k="zone", p1=98.6, p2=100.0, i1=11.6, i2=19.5, col="green", fill=0.16, a=8.16, b=BE),
       dict(k="wtag", text="FVG", style="solid", col="green", size=24, i=17, p=99.3, a=8.2, b=11.2)]
EL += [dict(k="step", n="02", sub="WAIT FOR THE 50% LINE", col="blue", a=8.92, b=9.76)]
EL += [C(14, 101.2, 101.3, 100.2, 100.4, 10.2, BE), C(15, 100.4, 100.5, 99.3, 99.6, 12.6, BE, g=0.6)]
EL += [dict(k="tabs", items=TABS, keys=[(9.8, 0), (10.1, 1)], a=9.8, b=14.75),
       dict(k="hl", p=99.3, i1=11.6, i2=19.5, col="blue", alpha=0.95, a=11.3, b=BE),
       dict(k="wtag", text="50% · CE", style="solid", col="blue", size=22, i=19.5, p=99.3, dx=12, anchor="l", a=11.35, b=14.75),
       dict(k="ring", i=15, p=99.3, col="gold", r=22, a=13.0, b=14.7),
       dict(k="wtag", text="ENTRY", style="solid", col="gold", size=24, i=15, p=99.3, dy=44, a=14.1, b=14.75)]
EL += [dict(k="step", n="03", sub="STOP & TARGET", col="green", a=14.76, b=15.6)]
EL += [dict(k="tabs", items=TABS, keys=[(15.65, 1), (15.95, 2)], a=15.65, b=BE),
       dict(k="pos", i1=15.5, i2=21, entry=99.3, tp=103.6, sl=95.8, a=15.7, b=BE),
       dict(k="wtag", text="SL · BELOW SWEEP", style="solid", col="red", size=20, i=21, p=95.8, dx=12, anchor="l", a=16.0, b=BE),
       dict(k="hl", p=103.6, i1=0, i2=21, col="green", alpha=0.8, a=17.4, b=BE),
       dict(k="wtag", text="NEXT LIQUIDITY", style="outline", col="green", size=22, i=21, p=103.6, dx=12, anchor="l", a=17.4, b=BE),
       dict(k="stag", text="NO RETEST = NO TRADE", style="solid", col="red", size=32, x=540, y=1520, a=19.3, b=BE)]
EL += [C(i, o, h, l, c, 17.8 + j * 0.3, BE) for j, (i, o, h, l, c) in enumerate(RALLY)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=21.0, b=23.9, dur=2.7, pct=100),
       dict(k="end", a=23.95, b=DUR + 1, tf=24.9)]
CAM = [(0, 8, 98.6, 54, 100, 0),
       (6.0, 8, 98.6, 54, 100, 0.01),
       (6.05, 8.5, 98.6, 50, 96, 1.6),
       (8.0, 12, 99.3, 70, 130, 0.5),
       (9.8, 12.5, 99.2, 58, 110, 0.8),
       (12.4, 14, 99.4, 80, 150, 0.6),
       (15.6, 14, 99.6, 46, 84, 1.2)]
SHAKE = [(8.16, 10), (13.0, 12), (17.4, 8)]
WHIP = [5.08, 8.88, 14.72, 20.98, 23.93]
GLOW = [(0, "gold"), (8.88, "blue"), (14.72, "green"), (20.98, "gold")]
SFX = [("whoosh", t) for t in (5.08, 8.88, 14.72, 20.98)] + [("ding", 8.16), ("ding", 13.0), ("ding", 17.4), ("money", 22.9)]
