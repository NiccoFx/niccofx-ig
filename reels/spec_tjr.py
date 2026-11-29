# TJR-on-gold backtest reel. VO: ElevenLabs flow uGr1Kr055RvU0Xyd2Uub session qZm3XUoTRw8aI5F2GE9y. Music: quiz trap HUBJ1nsT09ecuOEEJPPg.
from cta import cs, Y
DUR = 35.6
MUSIC_VOL = 0.26
EQ = [0,-1.1,-2.1,-2.1,-2.1,-3.1,-4.1,-4.4,-4.8,-3.5,-4.6,-3.5,-3.1,-4.1,-5.2,-6.2,-7.3,-6.3,-6.5,-6.0,-7.1,-8.1,-6.2,-6.1,-7.1,-8.2,-6.2,-7.3,-8.3,-9.3,-8.2,-6.2,-6.3,-4.3,-5.3,-6.5,-4.6,-5.6,-3.6,-4.7,-5.7,-6.7,-7.7,-8.7,-9.8,-10.8,-10.3,-8.4,-9.4,-9.5,-10.6,-8.6,-6.6,-6.6,-4.7,-4.5,-2.6,-2.6,-3.6,-4.7,-4.3,-5.3,-3.3,-4.3,-5.1,-6.1,-7.2,-6.7,-7.7]
EL = []; SFX = []
EL += [dict(k="big", text="TJR", col="white", size=300, x=540, y=820, a=0.25, b=4.28),
       dict(k="big", text="vs GOLD", col="gold", size=190, x=540, y=1080, a=1.0, b=4.28),
       dict(k="label", text="68 trades · 2 years · real data", x=540, y=1250, size=38, col="gray", a=2.4, b=4.28)]
SFX += [("impact", 0.25), ("impact", 1.0), ("pop", 2.4)]
B1 = 10.9
data = [(40,46,38,45),(45,52,43,50),(50,56,48,54),(54,55,47,48),(48,58,47,57),(57,72,56,60),(60,61,44,45),(45,46,36,38),(38,51,37,50),(50,51,30,31)]
EL += cs(data, 170, 82, 4.3, B1, stag=0.07, extra={5:(5.5,0.4),6:(7.3,0.4),7:(7.62,0.3),8:(9.5,0.35),9:(10.15,0.3)})
xs = [170 + 82*j for j in range(10)]
EL += [dict(k="hline", p=66, x1=110, x2=980, col="gold", a=4.6, b=B1),
       dict(k="label", text="ASIA HIGH", x=900, y=Y(66)-26, size=26, col="gold", a=4.7, b=B1),
       dict(k="pill", text="SWEEP", col="red", size=40, x=xs[5], y=Y(80), a=5.7, b=B1),
       dict(k="hline", p=47, x1=xs[3]-40, x2=xs[7]+40, col="red", dash=False, a=7.35, b=B1),
       dict(k="pill", text="MSS", col="red", size=36, x=xs[3]-10, y=Y(47)+48, a=7.5, b=B1),
       dict(k="box", p1=46, p2=56, x1=xs[5]-30, x2=980, col="gold", a=9.0, b=B1),
       dict(k="pill", text="ENTRY @ 50% FVG", col="gold", size=34, fg=(20,20,20), x=760, y=Y(24), a=9.6, b=B1)]
SFX += [("pop", 4.7), ("impact", 5.6), ("pop", 5.7), ("impact", 7.35), ("pop", 7.5), ("pop", 9.0), ("pop", 9.6)]
B2 = 17.6
px = lambda j: 120 + j * (840 / (len(EQ) - 1)); pp = lambda r: 74 + 4 * r
EL += [dict(k="hline", p=74, x1=110, x2=980, col="gray", a=11.0, b=B2),
       dict(k="label", text="0R", x=80, y=Y(74), size=26, col="gray", a=11.0, b=B2)]
for j in range(len(EQ) - 1):
    EL.append(dict(k="seg", x1=px(j), x2=px(j+1), p1=pp(EQ[j]), p2=pp(EQ[j+1]), col="red", a=11.1 + j * 0.06, b=B2))
EL += [dict(k="pill", text="37% WIN RATE", col="orange", size=46, x=540, y=760, a=12.9, b=B2),
       dict(k="big", text="-7.7R", col="red", size=200, x=540, y=1400, a=15.2, b=B2),
       dict(k="label", text="Mechanical backtest · gold 5m · Nov 2024 – Oct 2026 · not affiliated with TJR", x=540, y=1530, size=22, col="gray", a=11.1, b=B2)]
SFX += [("pop", 11.1), ("pop", 12.9), ("impact", 15.2)]
B3 = 23.6
EL += [dict(k="label", text="TJR MODEL", x=540, y=700, size=40, col="gray", a=18.0, b=B3),
       dict(k="big", text="-7.7R", col="red", size=200, x=540, y=830, a=18.0, b=B3),
       dict(k="label", text="COIN FLIP · same days, same stops", x=540, y=1050, size=40, col="gray", a=18.7, b=B3),
       dict(k="big", text="-5.9R", col="red", size=200, x=540, y=1180, a=19.7, b=B3),
       dict(k="pill", text="BASICALLY THE SAME", col="gold", size=46, fg=(20,20,20), x=540, y=1400, a=21.75, b=B3)]
SFX += [("impact", 18.0), ("pop", 18.7), ("impact", 19.7), ("ding", 21.75)]
B4 = 28.8
EL += [dict(k="big", text="INDICES", col="white", size=170, x=540, y=820, a=24.0, b=26.5),
       dict(k="big", text="vs GOLD", col="gold", size=170, x=540, y=1020, a=25.4, b=26.5)]
d2 = [(50,58,49,56),(56,66,55,58),(58,59,40,42),(42,44,30,34),(34,55,33,54),(54,63,53,61)]
EL += cs(d2, 230, 124, 26.55, B4, stag=0.06, extra={1:(27.5,0.3),3:(27.95,0.3),4:(28.25,0.25)})
x2 = [230 + 124*j for j in range(6)]
EL += [dict(k="hline", p=62, x1=150, x2=980, col="gold", a=26.6, b=B4),
       dict(k="hline", p=36, x1=150, x2=980, col="gold", a=26.6, b=B4),
       dict(k="pill", text="SWEEP", col="red", size=34, x=x2[1], y=Y(73), a=27.55, b=B4),
       dict(k="pill", text="SWEEP AGAIN", col="red", size=34, x=x2[3], y=Y(24), a=28.0, b=B4)]
SFX += [("impact", 24.0), ("impact", 25.4), ("whoosh", 26.55), ("pop", 27.55), ("pop", 28.0)]
EL += [dict(k="ui", ui="card", x=540, y=900, a=28.82, b=32.56, border="gold",
            lines=[["THE ULTIMATE COMPLETE", 48, "white"], ["TRADING A TO Z", 110, "gold"], ["320 pages · 15 parts · 250 chapters", 34, "gray"]]),
       dict(k="pill", text="THE FILTERS THAT HELD UP", col="green", size=42, x=540, y=1230, a=29.6, b=32.56),
       dict(k="ui", ui="profile", x=540, y=1010, a=32.56, b=DUR),
       dict(k="ui", ui="comment", x=540, y=1170, a=32.7, b=DUR, type="TRADING")]
SFX += [("whoosh", 28.82), ("impact", 28.9), ("pop", 29.6), ("whoosh", 32.56), ("pop", 33.0), ("ding", 34.1)]
HEAD = [(0, "I CODED", "TJR'S STRATEGY", "white"), (2.3, "AND TESTED IT ON", "2 YEARS OF GOLD", "gold"),
        (4.28, "RULE 1", "LIQUIDITY SWEEP", "red"), (7.24, "RULE 2", "STRUCTURE SHIFT", "red"), (8.94, "RULE 3", "ENTER AT THE FVG", "gold"),
        (10.9, "THE RESULT", "68 TRADES LATER", "orange"), (17.6, "THEN I TESTED", "A COIN FLIP", "gold"), (21.68, "THE COIN FLIP DID", "ALMOST THE SAME", "red"),
        (23.84, "TJR ISN'T WRONG", "HE TRADES INDICES", "white"), (26.58, "GOLD", "SWEEPS THE SWEEP", "orange"),
        (28.82, "THE FILTERS THAT WORK", "ARE IN MY BOOK", "orange"), (32.56, "WANT THE LINK? COMMENT", '"TRADING"', "orange")]
BG = [(0, "orange"), (4.28, "red"), (10.9, "red"), (17.6, "orange"), (23.84, "green"), (26.58, "orange"), (28.82, "orange")]
SFX += [("whoosh", t) for t in (4.28, 10.9, 17.6, 23.84)]
ZOOM = []
