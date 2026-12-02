from cta import cs
DUR = 31.6
MUSIC_VOL = 0.24
MUSIC = '/home/user/niccofx-ig/reels/w_liq/music.mp3'
YS, OY = 22, 760
def Y(p): return 1560 - p * YS + OY
EL = []; SFX = []
W = lambda els, w: [dict(e, w=w) for e in els]
# hook: stopped out
H = [(50,55,49,54),(54,58,53,57),(57,66,56,58)]
EL += W(cs(H, 330, 200, 0.1, 4.88, stag=0.25, extra={2: (1.5, 0.35)}), 90)
EL += [dict(k="hline", p=62, x1=150, x2=930, col="red", dash=False, a=0.3, b=4.88),
       dict(k="pill", text="YOUR STOP LOSS", col="red", size=34, x=760, y=Y(62) - 42, a=0.35, b=4.88),
       dict(k="pill", text="STOPPED OUT", col="red", size=64, x=540, y=Y(40), rot=-6, a=1.9, b=4.88)]
SFX += [("pop", 0.35), ("impact", 1.6), ("impact", 1.9)]
# title
EL += [dict(k="big", text="3", col="gold", size=380, x=540, y=900, a=5.0, b=7.7),
       dict(k="big", text="LIQUIDITY SWEEPS", col="white", size=120, x=540, y=1180, a=5.6, b=7.7)]
SFX += [("impact", 5.0), ("whoosh", 5.6)]
# 1 equal highs
A1, B1 = 7.76, 15.8
A = [(50,56,49,55),(55,63,54,62),(62,70,61,66),(66,67,58,60),(60,64,59,63),(63,70,62,67),(67,68,62,64),(64,76,63,65),(65,66,56,57),(57,58,48,50)]
EL += W(cs(A, 150, 85, A1 + 0.1, B1, stag=0.12, extra={7: (13.8, 0.4), 8: (14.6, 0.3), 9: (14.95, 0.3)}), 56)
EL += [dict(k="hline", p=70, x1=170, x2=990, col="gold", a=9.0, b=B1),
       dict(k="pill", text="EQUAL HIGHS", col="gold", size=34, fg=(20, 20, 20), x=420, y=Y(70) - 46, a=9.0, b=B1),
       dict(k="pill", text="STOPS STACKED HERE", col="red", size=32, x=760, y=Y(74) - 30, a=12.4, b=13.8),
       dict(k="pill", text="SWEPT", col="red", size=40, x=745, y=Y(80), a=14.0, b=B1)]
SFX += [("pop", 9.0), ("pop", 12.4), ("impact", 13.8), ("pop", 14.0), ("whoosh", 14.6)]
# 2 asia high
A2, B2 = 15.84, 20.3
Bd = [(54,57,52,56),(56,59,55,57),(57,60,53,54),(54,56,50,52),(52,58,51,57),(57,59,54,55),(55,68,54,61),(61,62,52,53),(53,54,46,47),(47,48,42,43)]
EL += W(cs(Bd, 170, 80, A2 + 0.1, B2, stag=0.08, extra={6: (18.2, 0.35), 7: (19.0, 0.3), 8: (19.3, 0.3), 9: (19.6, 0.3)}), 52)
EL += [dict(k="box", p1=50, p2=60, x1=130, x2=610, col="gold", a=16.8, b=B2),
       dict(k="pill", text="ASIA RANGE", col="gold", size=30, fg=(20, 20, 20), x=370, y=Y(60) - 40, a=16.8, b=B2),
       dict(k="hline", p=60, x1=610, x2=990, col="gold", a=17.1, b=B2),
       dict(k="pill", text="LONDON RUNS IT", col="red", size=36, x=700, y=Y(72), a=18.3, b=B2),
       dict(k="pill", text="REAL MOVE", col="green", size=32, x=880, y=Y(38), a=19.6, b=B2)]
SFX += [("pop", 16.8), ("impact", 18.2), ("pop", 18.3), ("whoosh", 19.0), ("ding", 19.6)]
# 3 yesterday's high
A3, B3 = 20.32, 26.1
C = [(50,56,49,55),(55,60,54,59),(59,64,58,63),(63,67,62,66),(66,74,65,68),(68,69,60,61),(61,62,54,55),(55,56,50,51)]
EL += W(cs(C, 180, 100, A3 + 0.1, B3, stag=0.15, extra={4: (22.9, 0.4), 5: (24.2, 0.3), 6: (24.6, 0.3), 7: (25.0, 0.3)}), 66)
EL += [dict(k="hline", p=70, x1=130, x2=990, col="gold", a=21.2, b=B3),
       dict(k="pill", text="YESTERDAY'S HIGH", col="gold", size=32, fg=(20, 20, 20), x=360, y=Y(70) - 42, a=21.2, b=B3),
       dict(k="pill", text="CLOSED BACK BELOW", col="red", size=34, x=700, y=Y(80), a=24.0, b=B3),
       dict(k="pill", text="= SWEEP", col="green", size=44, x=820, y=Y(44), a=25.1, b=B3)]
SFX += [("pop", 21.2), ("impact", 22.9), ("pop", 24.0), ("ding", 25.1)]
# save
EL += [dict(k="big", text="SAVE THIS", col="green", size=210, x=540, y=960, a=26.2, b=27.84)]
SFX += [("impact", 26.2)]
# CTA
EL += [dict(k="ui", ui="card", x=540, y=900, a=27.84, b=28.96, border="gold",
            lines=[["THE ULTIMATE COMPLETE", 48, "white"], ["TRADING A TO Z", 110, "gold"], ["320 pages · 15 parts · 250 chapters", 34, "gray"]]),
       dict(k="ui", ui="profile", x=540, y=1010, a=28.96, b=DUR),
       dict(k="ui", ui="comment", x=540, y=1170, a=29.1, b=DUR, type="TRADING")]
SFX += [("whoosh", 27.84), ("whoosh", 28.96), ("pop", 29.6), ("ding", 30.4)]
HEAD = [(0, "MOST GOLD TRADERS", "GET STOPPED HERE", "red"), (3.28, "AND IT'S NOT", "BAD LUCK", "orange"),
        (4.9, "3 LIQUIDITY SWEEPS", "YOU NEED TO KNOW", "gold"),
        (7.76, "#1", "EQUAL HIGHS", "gold"), (13.76, "PRICE TAKES THEM", "THEN DROPS", "red"),
        (15.84, "#2", "THE ASIA HIGH", "orange"), (17.76, "LONDON RUNS IT", "BEFORE THE REAL MOVE", "red"),
        (20.32, "#3", "YESTERDAY'S HIGH", "gold"), (22.32, "TRADES THROUGH IT", "CLOSES BACK BELOW", "red"),
        (25.04, "THAT'S", "YOUR SWEEP", "green"), (26.2, "SAVE THIS FOR", "YOUR NEXT SESSION", "green"),
        (27.84, "WANT", "THE FULL MODEL?", "orange"), (28.96, "COMMENT", '"TRADING"', "orange")]
BG = [(0, "red"), (4.9, "orange"), (7.76, "orange"), (13.76, "red"), (15.84, "orange"), (17.76, "red"),
      (20.32, "orange"), (25.04, "green"), (27.84, "orange"), (28.96, "green")]
SFX += [("whoosh", t) for t in (4.9, 7.76, 15.84, 20.32)]
ZOOM = []
for e in EL:
    if e["k"] in ("candle", "hline", "box"):
        e.setdefault("ys", YS); e.setdefault("oy", OY)
