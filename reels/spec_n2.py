# N-Model long #2 (~65s): the gap retest. CTA TRADING. macro camera, right-yaw 3D, AI clips
P = [8.78, 15.98, 31.74, 41.52]
def T(x): return round(x + sum(1.0 for p in P if x >= p), 3)
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_n2/music.mp3'
VO_PAUSES = P
MODEL = ("N-MODEL", "GAP RETEST")
CY = 1080
CL = '/home/user/niccofx-ig/reels/clips/'
END = T(56.9)
DUR = END + 3.4
MODEL_END = END
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
# ---- hook ----
EL += [dict(k="clip", dir=CL + "crack", a=0.0, b=3.0, zoom=0.1),
       dict(k="title", sub="FAIR VALUE GAP", parts=[("YOU'RE ENTERING ", "white"), ("TOO EARLY", "red")], size=58, y=1480, a=0.0, b=3.0)]
# early entry demo (screen candles)
HB = 5.15
def SC(x, yo, yc, yh, yl, a, w=34, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="sbox", x1=200, y1=820, x2=960, y2=1020, col="green", fill=0.16, a=3.05, b=HB),
       dict(k="sline", x1=200, y1=820, x2=960, y2=820, col="red", alpha=0.95, a=3.1, b=HB, dash=False, w=4),
       dict(k="stag", text="EARLY ENTRY", style="solid", col="red", size=24, x=330, y=785, a=3.15, b=HB)]
Q = [(240, 1250, 1050, 1030, 1270), (330, 1050, 800, 780, 1070), (420, 800, 680, 650, 820), (510, 680, 720, 660, 740),
     (600, 720, 880, 700, 900), (690, 880, 1060, 860, 1090), (780, 1060, 1240, 1040, 1290)]
EL += [SC(x, yo, yc, yh, yl, 3.05 + j * 0.16) for j, (x, yo, yc, yh, yl) in enumerate(Q)]
EL += [dict(k="sline", x1=200, y1=1230, x2=960, y2=1230, col="red", alpha=0.9, a=3.2, b=HB),
       dict(k="stag", text="STOPPED OUT  −1R", style="solid", col="red", size=40, x=540, y=1460, a=4.25, b=HB)]
EL += [dict(k="title", sub="N-MODEL ENTRY", parts=[("THE GAP ", "white"), ("RETEST", "gold")], size=90, y=760, a=5.2, b=T(8.78)),
       dict(k="stag", text="STEP BY STEP", style="outline", col="blue", size=34, x=540, y=1000, a=7.5, b=T(8.78))]
BE = T(53.9)
PRE = [(0, 100.5, 100.8, 99.6, 99.8), (1, 99.8, 100.0, 98.7, 98.9), (2, 98.9, 99.2, 97.8, 98.0), (3, 98.0, 98.3, 97.0, 97.2),
       (4, 97.2, 97.6, 96.5, 96.8), (5, 96.8, 98.0, 96.7, 97.8), (6, 97.8, 99.5, 97.6, 99.2), (7, 99.2, 99.4, 98.3, 98.5),
       (8, 98.5, 98.7, 97.5, 97.7), (9, 97.7, 97.9, 96.9, 97.1)]
DISP = [(11, 96.4, 98.6, 96.3, 98.4), (12, 98.4, 100.6, 98.3, 100.4), (13, 100.4, 101.4, 100.0, 101.2)]
TABS = ["SWEEP", "GAP", "50%", "STOP/TP"]
S1, S2, S3, S4 = T(8.78), T(15.98), T(31.74), T(41.52)
# step 1
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S1 - 0.95, b=S1 - 0.05), dict(k="step", n="01", sub="WAIT FOR THE SWEEP", col="blue", a=S1 - 0.95, b=S1 - 0.05)]
EL += [C(i, o, h, l, c, S1 + j * 0.06, BE) for j, (i, o, h, l, c) in enumerate(PRE)]
EL += [dict(k="tabs", items=TABS, keys=[(S1, 0)], a=S1, b=S2 - 1),
       dict(k="hl", p=96.5, i1=3.5, i2=12, col="white", alpha=0.6, a=S1 + 0.4, b=BE),
       C(10, 97.1, 97.3, 96.0, 96.4, T(11.1), BE, g=0.8),
       dict(k="ring", i=10, p=96.0, col="blue", r=26, a=T(11.4), b=S2 - 1),
       dict(k="wtag", text="LOW TAKEN", style="outline", col="blue", size=24, i=10, p=96.0, dx=46, anchor="l", a=T(11.45), b=S2 - 1),
       dict(k="wtag", text="SNAPS BACK", style="outline", col="green", size=22, i=10, p=96.6, dx=46, dy=-46, anchor="l", a=T(12.3), b=S2 - 1),
       dict(k="stag", text="NO SWEEP = DON'T LOOK", style="solid", col="red", size=36, x=540, y=1560, a=T(13.6), b=S2 - 1)]
# step 2
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S2 - 0.95, b=S2 - 0.05), dict(k="step", n="02", sub="MARK THE GAP", col="green", a=S2 - 0.95, b=S2 - 0.05)]
EL += [C(i, o, h, l, c, T(18.9) + j * 0.3, BE, g=0.6) for j, (i, o, h, l, c) in enumerate(DISP)]
EL += [dict(k="tabs", items=TABS, keys=[(S2, 0), (S2 + 0.3, 1)], a=S2, b=S3 - 1)]
for j, (i, t0, p) in enumerate([(11, 20.9, 98.6), (12, 21.2, 100.6), (13, 21.5, 101.4)]):
    EL.append(dict(k="wtag", text=str(j + 1), style="solid", col="gold", size=26, i=i, p=p, dy=-40, a=T(t0), b=T(26.0)))
EL += [dict(k="zone", p1=98.6, p2=100.0, i1=11.6, i2=19.5, col="green", fill=0.18, a=T(22.0), b=BE),
       dict(k="wtag", text="1 HIGH", style="dark", size=22, i=10.4, p=98.6, dx=-6, anchor="r", a=T(23.8), b=T(29.9)),
       dict(k="wtag", text="3 LOW", style="dark", size=22, i=13.6, p=100.0, dx=8, dy=-30, anchor="l", a=T(24.86), b=T(29.9)),
       dict(k="hl", p=100.0, i1=11.6, i2=19.5, col="red", alpha=0.95, a=T(27.5), b=T(29.9)),
       dict(k="stag", text="DON'T BUY THE TOP", style="solid", col="red", size=40, x=540, y=1560, a=T(27.5), b=T(29.9))]
EL += [dict(k="clip", dir=CL + "canyon", a=T(29.9), b=T(31.7), zoom=0.12),
       dict(k="title", sub="", parts=[("PRICE DIGS ", "white"), ("DEEPER", "blue")], size=80, y=1480, a=T(30.0), b=T(31.7))]
# step 3
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S3 - 0.95, b=S3 - 0.05), dict(k="step", n="03", sub="THE 50% LINE", col="blue", a=S3 - 0.95, b=S3 - 0.05)]
EL += [dict(k="tabs", items=TABS, keys=[(S3, 1), (S3 + 0.3, 2)], a=S3, b=S4 - 1),
       dict(k="hl", p=99.3, i1=11.6, i2=19.5, col="blue", alpha=1.0, a=T(33.0), b=BE),
       dict(k="wtag", text="50% · CE", style="solid", col="blue", size=26, i=19.5, p=99.3, dx=12, anchor="l", a=T(33.1), b=BE),
       C(14, 101.2, 101.3, 100.2, 100.4, T(34.0), BE)]
EL += [dict(k="clip", dir=CL + "crosshair", a=T(35.4), b=T(37.1), zoom=0.08),
       dict(k="title", sub="", parts=[("MY LIMIT ", "white"), ("ORDER", "blue")], size=80, y=1480, a=T(35.5), b=T(37.1))]
EL += [C(15, 100.4, 100.5, 99.3, 99.6, T(37.2), BE, g=0.6),
       dict(k="ring", i=15, p=99.3, col="gold", r=24, a=T(37.6), b=S4 - 1),
       dict(k="stag", text="NEVER COMES BACK? DON'T CHASE", style="outline", col="gold", size=30, x=540, y=1560, a=T(38.6), b=S4 - 1)]
# step 4
RALLY = [(16, 99.6, 101.2, 99.5, 101.0), (17, 101.0, 102.6, 100.8, 102.4), (18, 102.4, 103.8, 102.2, 103.6)]
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S4 - 0.95, b=S4 - 0.05), dict(k="step", n="04", sub="STOP & TARGET", col="green", a=S4 - 0.95, b=S4 - 0.05)]
EL += [dict(k="tabs", items=TABS, keys=[(S4, 2), (S4 + 0.3, 3)], a=S4, b=BE),
       dict(k="pos", i1=15.5, i2=21, entry=99.3, tp=103.6, sl=95.8, a=T(42.4), b=BE),
       dict(k="wtag", text="SL · BELOW SWEEP", style="solid", col="red", size=20, i=21, p=95.8, dx=12, anchor="l", a=T(42.5), b=BE),
       dict(k="stag", text="NOT INSIDE THE GAP", style="solid", col="red", size=34, x=540, y=1560, a=T(43.96), b=T(45.5)),
       dict(k="hl", p=103.6, i1=0, i2=21, col="green", alpha=0.85, a=T(45.5), b=BE),
       dict(k="wtag", text="NEXT HIGH", style="outline", col="green", size=22, i=21, p=103.6, dx=12, anchor="l", a=T(45.55), b=BE),
       dict(k="stag", text="MIN 2 : 1", style="solid", col="gold", size=44, x=540, y=1560, a=T(47.4), b=T(49.0))]
EL += [C(i, o, h, l, c, T(46.0) + j * 0.35, BE) for j, (i, o, h, l, c) in enumerate(RALLY)]
EL += [dict(k="stag", text="ONE MORE RULE", style="outline", col="white", size=34, x=540, y=1560, a=T(49.05), b=T(50.1)),
       dict(k="stag", text="CLOSE THROUGH THE GAP = CANCEL", style="solid", col="red", size=32, x=540, y=1560, a=T(50.1), b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=T(53.9), b=END - 0.05, dur=END - T(53.9) - 0.2, pct=100),
       dict(k="end", a=END, b=DUR + 1, tf=END + 0.95)]
CAM = [(0, 5, 98.4, 60, 118, 0),
       (S1, 5, 98.4, 60, 118, 0.01),
       (S1 + 0.05, 6.5, 98.0, 62, 120, 1.6),
       (T(10.9), 9.5, 96.8, 90, 170, 0.6),
       (T(13.3), 8, 97.8, 58, 112, 0.9),
       (T(18.6), 11, 99.0, 70, 125, 1.0),
       (T(21.8), 12.2, 99.3, 92, 180, 0.8),
       (T(33.0), 13, 99.4, 80, 150, 0.8),
       (T(37.4), 15, 99.3, 96, 190, 0.6),
       (T(41.9), 14.5, 99.6, 46, 86, 1.2)]
TILT = [(0, 0.0, 0.0), (S1 - 0.1, 0.0, 0.0), (S1 + 0.6, 0.13, -0.22), (S3, 0.16, -0.12), (S4, 0.14, 0.18), (BE - 0.1, 0.12, 0.2), (BE, 0.0, 0.0)]
SHAKE = [(4.25, 14), (T(11.4), 12), (T(22.0), 10), (T(37.6), 12), (T(50.1), 14)]
WHIP = [3.0, 5.15, S1 - 0.97, S2 - 0.97, T(29.9), S3 - 0.97, T(35.4), T(37.15), S4 - 0.97, T(53.9), END]
GLOW = [(0, "red"), (5.15, "blue"), (S2 - 1, "green"), (S3 - 1, "blue"), (S4 - 1, "green"), (T(50.1), "red"), (T(53.9), "gold")]
SFX = [("whoosh", t) for t in (3.0, 5.15, S1 - 0.97, S2 - 0.97, T(29.9), S3 - 0.97, T(35.4), S4 - 0.97, T(53.9))] + \
      [("ding", 4.25), ("ding", T(11.4)), ("ding", T(22.0)), ("ding", T(37.6)), ("ding", T(50.1)), ("money", END - 0.8)]
