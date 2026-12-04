# Killzones (~62s): the only 2 windows. CTA TRADING. three.js 3D clips + tilted chart
P = [9.6, 20.78, 31.18, 41.6]
PL = 1.2
VO_PAUSES = P
VO_PAUSE_LEN = PL
def T(x): return round(x + sum(PL for p in P if x >= p), 3)
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_k1/music.mp3'
MODEL = ("N-MODEL", "KILLZONES")
CY = 1180
CL = '/home/user/niccofx-ig/reels/clips/'
END = T(52.9)
DUR = END + 3.4
MODEL_END = END
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
def DIM(a, b): return dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=a, b=b)
# ---- hook ----
EL += [dict(k="clip", dir=CL + "clock", a=0.0, b=4.75, zoom=0.06),
       dict(k="title", sub="NEW YORK TAKES LONDON'S HIGH OR LOW", parts=[("93% ", "gold"), ("OF DAYS", "white")], size=96, y=1470, a=0.0, b=4.75),
       dict(k="clip", dir=CL + "nlogo3d", a=4.75, b=T(9.6) - 0.02, zoom=0.05),
       dict(k="stag", text="2 YEARS OF GOLD DATA", style="outline", col="white", size=30, x=540, y=1330, a=4.8, b=6.9),
       dict(k="title", sub="", parts=[("I ONLY TRADE ", "white"), ("2 WINDOWS", "blue")], size=72, y=1440, a=6.95, b=T(9.6) - 0.02),
       dict(k="stag", text="LONDON 2–5 AM", style="solid", col="gold", size=30, x=540, y=1590, a=7.7, b=T(9.6) - 0.02),
       dict(k="stag", text="NEW YORK 7:30–10:30 AM", style="solid", col="blue", size=30, x=540, y=1670, a=8.2, b=T(9.6) - 0.02)]
# ---- window 1: London ----
S1 = T(9.64)
EL += [DIM(S1 - 0.95, S1 - 0.05), dict(k="step", n="01", sub="THE LONDON OPEN", col="gold", a=S1 - 0.95, b=S1 - 0.05)]
B1 = T(18.0)
ASIA = [(0, 98.0, 98.6, 97.8, 98.4), (1, 98.4, 98.5, 97.7, 97.9), (2, 97.9, 98.8, 97.8, 98.6), (3, 98.6, 99.3, 98.4, 98.9),
        (4, 98.9, 99.1, 98.1, 98.3), (5, 98.3, 100.0, 98.2, 99.1), (6, 99.1, 99.3, 98.3, 98.5), (7, 98.5, 98.6, 97.5, 97.8),
        (8, 97.8, 98.4, 97.4, 98.2), (9, 98.2, 98.3, 97.2, 97.5), (10, 97.5, 97.7, 96.8, 97.2), (11, 97.2, 98.0, 96.0, 97.8),
        (12, 97.8, 98.5, 97.6, 98.3), (13, 98.3, 98.6, 97.8, 98.0)]
LDN = [(14, 98.0, 99.2, 97.9, 99.0), (15, 99.0, 100.4, 98.8, 100.2), (16, 100.2, 101.2, 99.9, 99.8), (17, 99.8, 99.9, 98.6, 98.8)]
EL += [C(i, o, h, l, c, S1 + 0.1 + j * 0.05, B1) for j, (i, o, h, l, c) in enumerate(ASIA)]
EL += [dict(k="zone", p1=96, p2=100, i1=-0.6, i2=13.6, col="gold", fill=0.08, a=T(13.6), b=B1),
       dict(k="wtag", text="ASIA · QUIET RANGE", style="dark", size=24, i=6.5, p=100, dy=-36, a=T(13.6), b=B1),
       dict(k="hl", p=100, i1=-0.6, i2=19, col="gold", alpha=0.85, a=T(13.7), b=B1),
       dict(k="stag", text="LONDON · 2–5 AM NEW YORK TIME", style="solid", col="gold", size=28, x=540, y=1560, a=T(10.6), b=T(13.5))]
EL += [C(i, o, h, l, c, T(15.8) + j * 0.3, B1, g=0.7 if i == 16 else 0.22) for j, (i, o, h, l, c) in enumerate(LDN)]
EL += [dict(k="ring", i=16, p=101.2, col="gold", r=26, a=T(16.7), b=B1),
       dict(k="wtag", text="ONE SIDE TAKEN", style="outline", col="gold", size=24, i=16, p=101.2, dx=50, anchor="l", a=T(16.75), b=B1),
       dict(k="stag", text="81% OF DAYS", style="solid", col="gold", size=44, x=540, y=1560, a=T(17.5), b=B1)]
EL += [dict(k="clip", dir=CL + "candles", a=B1, b=T(20.78) - 0.02, zoom=0.05),
       dict(k="title", sub="WINDOW 1", parts=[("THE FIRST ", "white"), ("SWEEP", "gold")], size=80, y=1500, a=T(19.4), b=T(20.78) - 0.02)]
# ---- window 2: New York ----
S2 = T(20.82)
B2 = T(27.7)
LR = [(40, 100.0, 100.6, 99.6, 100.4), (41, 100.4, 101.0, 100.1, 100.8), (42, 100.8, 100.9, 100.0, 100.2), (43, 100.2, 100.7, 99.0, 99.4),
      (44, 99.4, 100.1, 99.2, 99.9), (45, 99.9, 100.8, 99.7, 100.6), (46, 100.6, 100.7, 99.8, 100.0), (47, 100.0, 100.3, 99.3, 99.6)]
NY = [(48, 99.6, 99.8, 98.6, 98.8), (49, 98.8, 99.0, 98.2, 98.9), (50, 98.9, 100.4, 98.8, 100.2), (51, 100.2, 101.6, 100.0, 101.4)]
EL += [DIM(S2 - 0.95, S2 - 0.05), dict(k="step", n="02", sub="THE NEW YORK OPEN", col="blue", a=S2 - 0.95, b=S2 - 0.05)]
EL += [C(i, o, h, l, c, S2 + 0.1 + j * 0.06, B2) for j, (i, o, h, l, c) in enumerate(LR)]
EL += [dict(k="zone", p1=99.0, p2=101.0, i1=39.5, i2=47.5, col="blue", fill=0.08, a=S2 + 0.4, b=B2),
       dict(k="wtag", text="LONDON RANGE", style="dark", size=24, i=43.5, p=101.0, dy=-34, a=S2 + 0.4, b=B2),
       dict(k="hl", p=99.0, i1=39.5, i2=53, col="blue", alpha=0.9, a=S2 + 0.5, b=B2),
       dict(k="stag", text="NEW YORK · 7:30–10:30 AM", style="solid", col="blue", size=28, x=540, y=1560, a=T(22.0), b=T(24.4)),
       dict(k="stag", text="VOLUME FLOODS IN", style="outline", col="blue", size=34, x=540, y=1560, a=T(24.4), b=B2)]
EL += [C(i, o, h, l, c, T(25.8) + j * 0.35, B2, g=0.7 if i == 49 else 0.22) for j, (i, o, h, l, c) in enumerate(NY)]
EL += [dict(k="ring", i=49, p=98.2, col="blue", r=26, a=T(26.7), b=B2),
       dict(k="wtag", text="LONDON LOW TAKEN", style="outline", col="blue", size=24, i=49, p=98.2, dy=46, a=T(26.75), b=B2)]
EL += [dict(k="clip", dir=CL + "candles2", a=B2, b=T(31.18) - 0.02, zoom=0.05),
       dict(k="title", sub="WINDOW 2", parts=[("THE SECOND ", "white"), ("SWEEP", "blue")], size=78, y=1500, a=T(28.4), b=T(29.9)),
       dict(k="title", sub="USUALLY", parts=[("THE BIGGER ", "white"), ("MOVE", "green")], size=78, y=1500, a=T(29.9), b=T(31.18) - 0.02)]
# ---- the rule ----
S3 = T(31.22)
EL += [dict(k="clip", dir=CL + "clock", a=S3 - 0.05, b=T(41.6) - 0.02, zoom=0.04, speed=0.42),
       dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.55, a=S3 + 0.2, b=T(41.6) - 0.02),
       dict(k="title", sub="NOW HERE'S MY RULE", parts=[("OUTSIDE = ", "white"), ("NO TRADE", "red")], size=78, y=520, a=S3, b=T(41.6) - 0.02),
       dict(k="stag", text="LUNCHTIME SWEEP  →  SKIP", style="solid", col="red", size=34, x=540, y=1240, a=T(35.76), b=T(41.6) - 0.02),
       dict(k="stag", text="LATE-NIGHT SWEEP  →  SKIP", style="solid", col="red", size=34, x=540, y=1360, a=T(37.56), b=T(41.6) - 0.02),
       dict(k="stag", text="THIN VOLUME = FAKE MOVES", style="outline", col="white", size=34, x=540, y=1500, a=T(39.56), b=T(41.6) - 0.02)]
# ---- alarms + recap ----
S4 = T(41.64)
EL += [dict(k="title", sub="SET", parts=[("2 ", "gold"), ("ALARMS", "white")], size=96, y=560, a=S4, b=T(46.3)),
       dict(k="stag", text="LONDON · 2:00 AM NY", style="solid", col="gold", size=36, x=540, y=820, a=T(42.1), b=T(46.3)),
       dict(k="stag", text="NEW YORK · 7:30 AM NY", style="solid", col="blue", size=36, x=540, y=940, a=T(42.35), b=T(46.3)),
       dict(k="stag", text="ALARM RINGS → OPEN THE CHART", style="outline", col="green", size=30, x=540, y=1140, a=T(43.38), b=T(46.3)),
       dict(k="stag", text="WINDOW ENDS → CLOSE IT", style="outline", col="red", size=30, x=540, y=1250, a=T(44.56), b=T(46.3)),
       dict(k="check", y=700, a=T(46.35), b=T(50.25), items=[("1", "blue", "FEWER TRADES", "Only two windows a day", T(46.38)),
                                                             ("2", "gold", "CLEANER SETUPS", "Sweeps with real volume behind them", T(47.24)),
                                                             ("3", "green", "NO DEAD HOURS", "Stop bleeding in thin markets", T(48.14))])]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=T(50.28), b=END - 0.05, dur=END - T(50.28) - 0.2, pct=100),
       dict(k="end", a=END, b=DUR + 1, tf=END + 0.95)]
CAM = [(0, 7, 98.5, 64, 120, 0),
       (S1, 7, 98.5, 64, 120, 0.01),
       (S1 + 0.05, 8, 98.4, 58, 112, 2.5),
       (T(16.4), 13, 99.5, 72, 130, 0.6),
       (S2 - 0.05, 44, 99.9, 70, 150, 0.01),
       (S2, 45, 99.9, 66, 140, 1.5),
       (T(26.4), 48, 99.2, 80, 160, 0.6)]
TILT = [(0, 0.0, 0.0), (S1 - 0.1, 0.0, 0.0), (S1 + 0.6, 0.18, 0.12), (B1 - 0.1, 0.18, -0.08), (S2, 0.2, -0.12), (B2 - 0.1, 0.2, 0.1), (B2, 0.0, 0.0)]
SHAKE = [(T(16.7), 12), (T(17.5), 8), (T(26.7), 12), (T(35.76), 8), (T(37.56), 8)]
WHIP = [4.75, S1 - 0.97, B1, S2 - 0.97, B2, S3 - 0.05, S4, T(46.35), T(50.28), END]
GLOW = [(0, "gold"), (S1 - 1, "gold"), (S2 - 1, "blue"), (S3, "red"), (S4, "gold"), (T(46.35), "green"), (T(50.28), "gold")]
SFX = [("whoosh", t) for t in (4.75, S1 - 0.97, B1, S2 - 0.97, B2, S3 - 0.05, S4, T(50.28))] + \
      [("ding", 0.3), ("ding", T(16.7)), ("ding", T(17.5)), ("ding", T(26.7)), ("ding", T(35.76)), ("ding", T(37.56)), ("money", END - 0.8)]
