# Blueprint #2: London trap (Asia range -> London sweep -> reclaim entry). CTA TRADING
DUR = 30.2
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_bp2/music.mp3'
EL = []

def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)

# ---- hook: ASIA | LONDON | ENTRY preview ----
HB = 5.36
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="GOLD SESSION BLUEPRINT", parts=[("THE LONDON ", "white"), ("TRAP", "gold")], size=80, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="ASIA", style="solid", col="gold", size=28, x=180, y=570, a=0.05, b=HB),
       dict(k="stag", text="LONDON", style="solid", col="blue", size=28, x=540, y=570, a=1.1, b=HB),
       dict(k="stag", text="ENTRY", style="solid", col="green", size=28, x=900, y=570, a=2.2, b=HB)]
# panel 1: range
EL += [dict(k="sbox", x1=70, y1=880, x2=330, y2=1120, col="gold", fill=0.08, a=0.6, b=HB)]
P1 = [(95, 1000, 960, 940, 1015), (125, 960, 1040, 950, 1060), (155, 1040, 990, 975, 1050), (185, 990, 920, 900, 1000),
      (215, 920, 1010, 910, 1030), (245, 1010, 1080, 1000, 1100), (275, 1080, 1020, 1005, 1090), (305, 1020, 980, 965, 1030)]
EL += [SC(x, yo, yc, yh, yl, 0.15 + j * 0.06) for j, (x, yo, yc, yh, yl) in enumerate(P1)]
EL += [dict(k="stag", text="HIGH", style="dark", size=16, x=105, y=858, a=0.7, b=HB),
       dict(k="stag", text="LOW", style="dark", size=16, x=100, y=1142, a=0.75, b=HB),
       dict(k="stag", text="MARK", style="outline", col="gold", size=20, x=180, y=1370, a=0.9, b=HB)]
# panel 2: sweep
EL += [dict(k="sline", x1=380, y1=880, x2=700, y2=880, col="gold", alpha=0.7, a=1.15, b=HB),
       dict(k="sline", x1=380, y1=1120, x2=700, y2=1120, col="white", alpha=0.35, a=1.15, b=HB)]
P2 = [(420, 1000, 960, 945, 1010), (450, 960, 1000, 950, 1015), (480, 1000, 930, 920, 1010), (510, 930, 900, 890, 945),
      (545, 900, 840, 820, 910), (580, 840, 800, 735, 850)]
EL += [SC(x, yo, yc, yh, yl, 1.2 + j * 0.08) for j, (x, yo, yc, yh, yl) in enumerate(P2)]
EL += [dict(k="sring", x=580, y=735, col="blue", r=18, a=1.8, b=HB),
       dict(k="stag", text="SWEEP", style="outline", col="blue", size=20, x=540, y=1370, a=1.85, b=HB)]
# panel 3: reclaim + drop
EL += [dict(k="sline", x1=740, y1=880, x2=1060, y2=880, col="gold", alpha=0.7, a=2.25, b=HB),
       dict(k="sline", x1=740, y1=1120, x2=1060, y2=1120, col="white", alpha=0.35, a=2.25, b=HB),
       dict(k="sbox", x1=820, y1=760, x2=1050, y2=930, col="red", fill=0.2, a=2.7, b=HB),
       dict(k="sbox", x1=820, y1=930, x2=1050, y2=1150, col="green", fill=0.16, g=0.5, a=2.7, b=HB)]
P3 = [(780, 820, 930, 760, 945)]
RUN = [(810, 930, 990, 920, 1000), (840, 990, 970, 960, 1005), (870, 970, 1040, 960, 1050), (900, 1040, 1080, 1030, 1095),
       (930, 1080, 1060, 1050, 1090), (960, 1060, 1110, 1050, 1120), (990, 1110, 1145, 1100, 1155)]
EL += [SC(x, yo, yc, yh, yl, 2.3 + j * 0.1, g=0.35) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [SC(x, yo, yc, yh, yl, 2.9 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(RUN)]
EL += [dict(k="stag", text="SL", style="solid", col="red", size=14, x=1034, y=745, a=2.8, b=HB),
       dict(k="stag", text="TP HIT", style="solid", col="green", size=18, x=990, y=1180, a=3.8, b=HB),
       dict(k="stag", text="RECLAIM", style="outline", col="green", size=20, x=900, y=1370, a=3.8, b=HB),
       dict(k="stag", text="ASIA RANGE  >  LONDON SWEEP  >  RECLAIM ENTRY", style="outline", col="white", size=23, x=540, y=1500, a=4.0, b=HB),
       dict(k="stag", text="✓ LONDON SWEPT ASIA ON 81% OF DAYS", style="outline", col="green", size=24, x=540, y=1590, a=4.3, b=HB)]

# ---- step 01: mark the range ----
EL += [dict(k="step", n="01", sub="MARK THE ASIA RANGE", col="gold", a=5.42, b=6.38)]
BE = 22.78
ASIA = [(0, 98.0, 98.6, 97.8, 98.4), (1, 98.4, 98.5, 97.7, 97.9), (2, 97.9, 98.8, 97.8, 98.6), (3, 98.6, 99.3, 98.4, 98.9),
        (4, 98.9, 99.1, 98.1, 98.3), (5, 98.3, 100.0, 98.2, 99.1), (6, 99.1, 99.3, 98.3, 98.5), (7, 98.5, 98.6, 97.5, 97.8),
        (8, 97.8, 98.4, 97.4, 98.2), (9, 98.2, 98.3, 97.2, 97.5), (10, 97.5, 97.7, 96.8, 97.2), (11, 97.2, 98.0, 96.0, 97.8),
        (12, 97.8, 98.5, 97.6, 98.3), (13, 98.3, 98.6, 97.8, 98.0), (14, 98.0, 98.8, 97.9, 98.6), (15, 98.6, 98.8, 98.0, 98.2)]
EL += [C(i, o, h, l, c, 6.45 + j * 0.06, BE) for j, (i, o, h, l, c) in enumerate(ASIA)]
EL += [dict(k="tabs", items=["ASIA", "LONDON", "NY"], keys=[(6.4, 0)], a=6.4, b=10.3),
       dict(k="zone", p1=96, p2=100, i1=-0.6, i2=15.6, col="gold", fill=0.07, a=7.0, b=BE),
       dict(k="hl", p=100, i1=-0.6, i2=26, col="gold", alpha=0.85, a=7.1, b=BE),
       dict(k="hl", p=96, i1=-0.6, i2=26, col="white", alpha=0.6, a=7.5, b=BE),
       dict(k="wtag", text="ASIA HIGH", style="dark", size=24, i=-0.6, p=100, dy=-34, anchor="l", a=7.1, b=BE),
       dict(k="wtag", text="ASIA LOW", style="dark", size=24, i=-0.6, p=96, dy=34, anchor="l", a=7.5, b=BE),
       dict(k="wtag", text="STOPS ABOVE", style="outline", col="red", size=22, i=11, p=100, dy=-40, a=9.2, b=10.3),
       dict(k="wtag", text="STOPS BELOW", style="outline", col="red", size=22, i=4, p=96, dy=40, a=9.4, b=10.3)]

# ---- step 02: London sweep ----
EL += [dict(k="step", n="02", sub="WAIT FOR THE LONDON SWEEP", col="blue", a=10.36, b=11.28)]
LDN = [(16, 98.2, 99.4, 98.0, 99.2), (17, 99.2, 100.5, 99.0, 100.3), (18, 100.3, 101.25, 100.0, 100.8)]
EL += [C(i, o, h, l, c, 11.4 + j * 0.4, BE, g=0.35 if j < 2 else 0.8) for j, (i, o, h, l, c) in enumerate(LDN)]
EL += [dict(k="tabs", items=["ASIA", "LONDON", "NY"], keys=[(11.3, 0), (11.6, 1)], a=11.3, b=15.75),
       dict(k="ring", i=18, p=101.25, col="blue", r=26, a=12.4, b=15.75),
       dict(k="wtag", text="LONDON SWEEP", style="outline", col="blue", size=24, i=18, p=101.25, dx=60, anchor="l", a=12.45, b=15.75),
       dict(k="stag", text="81% OF DAYS", style="solid", col="gold", size=34, x=540, y=1520, a=13.6, b=15.75)]

# ---- step 03: reclaim entry ----
EL += [dict(k="step", n="03", sub="RECLAIM ENTRY", col="green", a=15.8, b=16.58)]
DROP = [(20, 99.7, 99.9, 98.9, 99.0), (21, 99.0, 99.2, 98.0, 98.1), (22, 98.1, 98.6, 97.9, 98.4), (23, 98.4, 98.5, 97.1, 97.2),
        (24, 97.2, 97.4, 96.3, 96.4), (25, 96.4, 96.6, 95.8, 95.9)]
EL += [C(19, 100.8, 101.0, 99.5, 99.7, 17.3, BE, g=0.8)]
EL += [C(i, o, h, l, c, 20.9 + j * 0.22, BE) for j, (i, o, h, l, c) in enumerate(DROP)]
EL += [dict(k="tabs", items=["ASIA", "LONDON", "NY"], keys=[(16.6, 1)], a=16.6, b=BE),
       dict(k="wtag", text="+ CLOSED BACK INSIDE", style="outline", col="green", size=24, i=19, p=99.6, dx=50, anchor="l", a=19.2, b=20.7),
       dict(k="pos", i1=19.5, i2=26.5, entry=99.7, tp=96.0, sl=101.5, a=20.3, b=BE),
       dict(k="wtag", text="SELL ENTRY", style="outline", col="red", size=22, i=26.5, p=99.7, dx=14, anchor="l", a=20.35, b=BE),
       dict(k="wtag", text="SL", style="solid", col="red", size=20, i=26.5, p=101.5, dx=14, anchor="l", a=20.5, b=BE),
       dict(k="wtag", text="TP · ASIA LOW", style="outline", col="green", size=22, i=26.5, p=96.0, dx=14, anchor="l", a=21.2, b=BE),
       dict(k="wtag", text="1:2 RR", style="solid", col="green", size=28, i=23, p=94.9, a=22.1, b=BE)]

# ---- recap / CTA / end ----
EL += [dict(k="title", sub="BEFORE THE LONDON OPEN", parts=[("REMEMBER ", "white"), ("3 STEPS", "gold")], size=70, y=560, a=22.84, b=24.84),
       dict(k="check", y=740, a=22.84, b=24.84, items=[("ASIA", "gold", "MARK THE RANGE", "Asia high & low = where stops sit", 22.84),
                                                        ("LDN", "blue", "WAIT FOR THE SWEEP", "London takes one side first", 23.32),
                                                        ("GO", "green", "RECLAIM ENTRY", "Close back inside, target the other side", 24.0)]),
       dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=24.88, b=27.9, dur=2.6, pct=100),
       dict(k="end", a=27.95, b=DUR + 1, tf=28.9)]

CAM = [(0, 7.5, 98, 54, 115, 0),
       (6.4, 7.5, 98, 54, 115, 0.01),
       (6.45, 7.5, 98, 48, 105, 3.6),
       (11.3, 13, 99, 50, 100, 0.01),
       (11.35, 14.5, 99.2, 48, 95, 1.0),
       (12.2, 16.5, 99.6, 70, 125, 0.6),
       (13.8, 14, 99, 48, 95, 1.2),
       (16.6, 17.5, 99.4, 72, 135, 0.01),
       (16.65, 17.5, 99.2, 64, 120, 1.4),
       (20.2, 19.5, 98.6, 44, 82, 1.6)]
SHAKE = [(12.4, 14), (19.2, 10), (21.2, 10)]
WHIP = [5.38, 10.32, 15.76, 22.8, 24.86, 27.93]
GLOW = [(0, "gold"), (10.32, "blue"), (15.76, "green"), (22.8, "gold")]
SFX = [("whoosh", t) for t in (5.38, 10.32, 15.76, 22.8, 24.86)] + [("ding", 12.4), ("ding", 19.2), ("ding", 21.2), ("money", 27.0)]

MODEL = ("N-MODEL", "LONDON TRAP")
MODEL_END = 27.95
