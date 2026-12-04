# N-Model long #3 (~64s): 3 liquidity pools. CTA SMA. steep floor 3D, separate scenes, AI clips
P = [6.58, 16.86, 27.28, 33.5]
def T(x): return round(x + sum(1.0 for p in P if x >= p), 3)
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_n3/music.mp3'
VO_PAUSES = P
MODEL = ("N-MODEL", "LIQUIDITY")
CY = 1240
CL = '/home/user/niccofx-ig/reels/clips/'
END = T(55.5)
DUR = END + 3.4
MODEL_END = END
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
EL += [dict(k="clip", dir=CL + "shark", a=0.0, b=3.9, zoom=0.1),
       dict(k="title", sub="GOLD DOESN'T MOVE RANDOMLY", parts=[("IT HUNTS ", "white"), ("STOP LOSSES", "red")], size=70, y=1480, a=0.0, b=3.9)]
EL += [dict(k="title", sub="WHERE IT HUNTS FIRST", parts=[("3 LIQUIDITY ", "white"), ("POOLS", "gold")], size=82, y=700, a=3.95, b=T(6.58))]
for j, (txt, col) in enumerate([("1 · EQUAL LOWS", "blue"), ("2 · ASIA LOW", "gold"), ("3 · YESTERDAY'S LOW", "green")]):
    EL.append(dict(k="stag", text=txt, style="solid", col=col, size=36, x=540, y=930 + j * 120, a=4.4 + j * 0.35, b=T(6.58)))
TABS = ["EQL", "ASIA", "PDL"]
S1, S2, S3, S4 = T(6.58), T(16.86), T(27.28), T(33.5)
A = [(0, 99.0, 99.2, 98.2, 98.4), (1, 98.4, 98.6, 97.2, 97.4), (2, 97.4, 97.6, 96.4, 96.6), (3, 96.6, 97.2, 96.0, 97.0),
     (4, 97.0, 98.2, 96.9, 98.0), (5, 98.0, 98.4, 97.3, 97.5), (6, 97.5, 97.7, 96.5, 96.7), (7, 96.7, 97.3, 96.0, 97.1),
     (8, 97.1, 97.6, 96.8, 97.3)]
B = [(20, 99.0, 99.6, 98.6, 99.3), (21, 99.3, 99.9, 99.0, 99.2), (22, 99.2, 99.4, 98.4, 98.6), (23, 98.6, 99.1, 98.0, 98.9),
     (24, 98.9, 99.7, 98.7, 99.5), (25, 99.5, 100.0, 99.2, 99.4), (26, 99.4, 99.5, 98.6, 98.8), (27, 98.8, 99.3, 98.2, 99.1),
     (28, 99.1, 99.6, 98.9, 99.3), (29, 99.3, 99.4, 98.7, 98.9)]
LDN = [(30, 98.9, 99.0, 98.3, 98.4), (31, 98.4, 98.5, 97.4, 97.9)]
REV = [(32, 97.9, 99.0, 97.8, 98.8), (33, 98.8, 99.8, 98.6, 99.6)]
CYD = [(40, 97.5, 97.8, 96.8, 97.0), (41, 97.0, 97.2, 96.0, 96.3), (42, 96.3, 96.8, 95.6, 96.6), (43, 96.6, 96.7, 95.4, 95.6),
       (44, 95.6, 96.2, 95.0, 96.0), (45, 96.0, 96.9, 95.8, 96.7), (46, 96.7, 97.0, 96.2, 96.5)]
TD = [(47, 96.5, 96.6, 95.6, 95.8)]
TD2 = [(49, 95.3, 96.9, 95.2, 96.7), (50, 96.7, 98.0, 96.6, 97.9), (51, 97.9, 98.6, 97.5, 98.4)]
# pool 1
E1 = S2 - 1
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S1 - 0.95, b=S1 - 0.05), dict(k="step", n="01", sub="EQUAL LOWS", col="blue", a=S1 - 0.95, b=S1 - 0.05)]
EL += [C(i, o, h, l, c, S1 + j * 0.08, E1) for j, (i, o, h, l, c) in enumerate(A)]
EL += [dict(k="tabs", items=TABS, keys=[(S1, 0)], a=S1, b=E1),
       dict(k="ring", i=3, p=96.0, col="blue", r=22, a=T(9.0), b=E1), dict(k="ring", i=7, p=96.0, col="blue", r=22, a=T(9.44), b=E1),
       dict(k="hl", p=96.0, i1=2, i2=11, col="blue", alpha=0.95, a=T(10.38), b=E1),
       dict(k="wtag", text="SAME LEVEL", style="solid", col="blue", size=22, i=5, p=96.0, dy=34, a=T(10.4), b=T(11.6)),
       dict(k="wtag", text="STOPS JUST BELOW", style="outline", col="red", size=24, i=5, p=96.0, dy=40, a=T(11.68), b=E1)]
EL += [dict(k="clip", dir=CL + "cubes", a=T(13.3), b=E1, zoom=0.1),
       dict(k="title", sub="TO THE MARKET", parts=[("A PILE OF ", "white"), ("ORDERS", "blue")], size=78, y=1480, a=T(13.35), b=E1)]
# pool 2
E2 = S3 - 1
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S2 - 0.95, b=S2 - 0.05), dict(k="step", n="02", sub="THE ASIA LOW", col="gold", a=S2 - 0.95, b=S2 - 0.05)]
EL += [C(i, o, h, l, c, S2 + j * 0.06, E2) for j, (i, o, h, l, c) in enumerate(B)]
EL += [dict(k="tabs", items=TABS, keys=[(S2, 0), (S2 + 0.3, 1)], a=S2, b=E2),
       dict(k="zone", p1=98.0, p2=100.0, i1=19.5, i2=29.5, col="gold", fill=0.1, a=T(19.1), b=E2),
       dict(k="wtag", text="SLOW · TIGHT RANGE", style="dark", size=22, i=24.5, p=100.0, dy=-34, a=T(20.6), b=E2),
       dict(k="hl", p=98.0, i1=19.5, i2=34, col="gold", alpha=0.9, a=T(18.0), b=E2),
       dict(k="wtag", text="ASIA LOW", style="solid", col="gold", size=22, i=19.5, p=98.0, dy=34, anchor="l", a=T(18.0), b=E2)]
EL += [C(i, o, h, l, c, T(22.4) + j * 0.5, E2, g=0.7 if i == 31 else 0.22) for j, (i, o, h, l, c) in enumerate(LDN)]
EL += [dict(k="ring", i=31, p=97.4, col="gold", r=24, a=T(23.9), b=E2),
       dict(k="wtag", text="LONDON RUNS IT", style="outline", col="gold", size=22, i=31, p=97.4, dy=44, a=T(23.95), b=E2)]
EL += [C(i, o, h, l, c, T(25.9) + j * 0.3, E2, g=0.6) for j, (i, o, h, l, c) in enumerate(REV)]
EL += [dict(k="stag", text="THEN REVERSE", style="solid", col="green", size=38, x=540, y=1560, a=T(26.0), b=E2)]
# pool 3 + the key (same chart)
BE = T(48.3)
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S3 - 0.95, b=S3 - 0.05), dict(k="step", n="03", sub="YESTERDAY'S LOW", col="green", a=S3 - 0.95, b=S3 - 0.05)]
EL += [C(i, o, h, l, c, S3 + j * 0.06, BE) for j, (i, o, h, l, c) in enumerate(CYD)]
EL += [dict(k="tabs", items=TABS, keys=[(S3, 1), (S3 + 0.3, 2)], a=S3, b=BE),
       dict(k="zone", p1=94.8, p2=98.0, i1=39.5, i2=46.5, col="white", fill=0.05, a=S3 + 0.2, b=BE),
       dict(k="wtag", text="YESTERDAY", style="dark", size=22, i=43, p=98.0, dy=-30, a=S3 + 0.2, b=BE),
       dict(k="hl", p=95.0, i1=39.5, i2=53, col="green", alpha=0.9, a=T(28.8), b=BE),
       dict(k="wtag", text="PDL", style="solid", col="green", size=22, i=50.5, p=95.0, dy=-30, a=T(28.85), b=BE),
       dict(k="stag", text="THOUSANDS OF STOPS UNDER IT", style="outline", col="red", size=30, x=540, y=1560, a=T(31.2), b=S4 - 1)]
EL += [dict(k="sbox", x1=-20, y1=-20, x2=1100, y2=1940, col="dark", fill=0.9, a=S4 - 0.95, b=S4 - 0.05), dict(k="step", n="!", sub="THE KEY", col="gold", a=S4 - 0.95, b=S4 - 0.05),
       dict(k="stag", text="NEVER BUY AT THE POOL", style="solid", col="red", size=38, x=540, y=1560, a=T(34.6), b=T(36.4))]
EL += [C(i, o, h, l, c, T(35.6), BE) for (i, o, h, l, c) in TD]
EL += [C(48, 95.8, 95.9, 94.5, 95.3, T(37.3), BE, g=0.8),
       dict(k="ring", i=48, p=94.5, col="green", r=26, a=T(38.3), b=BE),
       dict(k="wtag", text="WICK BELOW", style="outline", col="green", size=22, i=48, p=94.5, dy=46, a=T(38.35), b=BE),
       dict(k="wtag", text="+ CLOSE BACK ABOVE", style="outline", col="green", size=22, i=48, p=95.3, dx=40, anchor="l", a=T(39.2), b=T(43.8)),
       dict(k="stag", text="STOPS TAKEN · FUEL USED UP", style="solid", col="gold", size=32, x=540, y=1560, a=T(40.6), b=T(46.5))]
EL += [C(i, o, h, l, c, T(43.9) + j * 0.3, BE, g=0.5) for j, (i, o, h, l, c) in enumerate(TD2)]
EL += [dict(k="zone", p1=95.9, p2=96.6, i1=48.6, i2=53, col="green", fill=0.22, a=T(45.18), b=BE),
       dict(k="wtag", text="NOW THE GAP", style="solid", col="gold", size=22, i=50.5, p=96.25, dx=70, anchor="l", a=T(45.2), b=BE),
       dict(k="stag", text="NO SWEEP = NO TRADE", style="solid", col="red", size=38, x=540, y=1560, a=T(46.6), b=BE)]
EL += [dict(k="title", sub="BEFORE EVERY SESSION", parts=[("MARK THE ", "white"), ("3 POOLS", "gold")], size=70, y=560, a=T(48.35), b=T(50.4)),
       dict(k="check", y=740, a=T(48.35), b=T(50.4), items=[("1", "blue", "EQUAL LOWS", "Two bottoms, one level", T(48.4)),
                                                             ("2", "gold", "ASIA LOW", "London's favourite target", T(48.7)),
                                                             ("3", "green", "YESTERDAY'S LOW", "Everyone's stops sit here", T(49.0))])]
EL += [dict(k="clip", dir=CL + "hook", a=T(50.4), b=T(52.5), zoom=0.1),
       dict(k="title", sub="", parts=[("DON'T BE THE ", "white"), ("LIQUIDITY", "blue")], size=74, y=1480, a=T(50.5), b=T(52.5))]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=T(52.5), b=END - 0.05, dur=END - T(52.5) - 0.2, pct=100),
       dict(k="end", a=END, b=DUR + 1, tf=END + 0.95)]
CAM = [(0, 4.5, 97.6, 64, 120, 0),
       (S1, 4.5, 97.6, 64, 120, 0.01),
       (S1 + 0.05, 5, 97.4, 60, 112, 1.6),
       (T(9.0), 5, 96.6, 76, 140, 0.8),
       (S2 - 0.05, 24.5, 99.0, 62, 125, 0.01),
       (S2, 25, 99.0, 58, 118, 1.2),
       (T(23.6), 30.5, 98.2, 76, 140, 0.6),
       (T(25.8), 28, 98.8, 58, 115, 0.8),
       (S3 - 0.05, 44, 96.3, 58, 108, 0.01),
       (S3, 45.5, 96.3, 56, 104, 1.2),
       (T(37.0), 47.5, 95.2, 78, 140, 0.6),
       (T(43.6), 47.5, 96.2, 56, 100, 1.0)]
CAM = [(a, b, c, d * 1.4, e * 1.4, f) for (a, b, c, d, e, f) in CAM]
TILT = [(0, 0.0, 0.0), (S1 - 0.1, 0.0, 0.0), (S1 + 0.6, 0.22, 0.0), (E1, 0.22, 0.05), (S2, 0.2, 0.15), (E2, 0.2, -0.1), (S3, 0.22, -0.12), (BE - 0.1, 0.2, 0.12), (BE, 0.0, 0.0)]
SHAKE = [(T(9.44), 10), (T(23.9), 12), (T(38.3), 14), (T(45.18), 10)]
WHIP = [3.9, S1 - 0.97, T(13.3), S2 - 0.97, S3 - 0.97, S4 - 0.97, T(48.35), T(50.4), T(52.5), END]
GLOW = [(0, "red"), (3.9, "gold"), (S1 - 1, "blue"), (S2 - 1, "gold"), (S3 - 1, "green"), (S4 - 1, "gold")]
SFX = [("whoosh", t) for t in (3.9, S1 - 0.97, T(13.3), S2 - 0.97, S3 - 0.97, S4 - 0.97, T(48.35), T(50.4), T(52.5))] + \
      [("ding", T(9.44)), ("ding", T(23.9)), ("ding", T(38.3)), ("ding", T(45.18)), ("money", END - 0.8)]
