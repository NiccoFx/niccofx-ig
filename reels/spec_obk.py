from cta import cs
DUR = 32.0
MUSIC_VOL = 0.24
MUSIC = '/home/user/niccofx-ig/reels/w_obk/music.mp3'
YS, OY = 22, 760
def Y(p): return 1560 - p * YS + OY
W = lambda els, w: [dict(e, w=w) for e in els]
EL = []
# hook
H = [(55,57,50,51),(51,52,46,47),(47,62,46,61),(61,70,60,69)]
EL += W(cs(H, 300, 160, 0.1, 4.5, stag=0.35), 90)
EL += [dict(k="box", p1=46, p2=52, x1=400, x2=990, col="green", a=1.8, b=4.5),
       dict(k="pill", text="FOOTPRINT", col="green", size=40, x=620, y=Y(40), a=3.3, b=4.5)]
EL += [dict(k="big", text="3", col="green", size=380, x=540, y=880, a=4.6, b=7.0),
       dict(k="big", text="BULLISH ORDER BLOCKS", col="white", size=96, x=540, y=1160, a=5.2, b=7.0)]
# 1 classic
A1, B1 = 7.04, 14.1
A = [(64,65,58,59),(59,60,54,55),(55,56,50,52),(52,53,47,48),(48,60,47,59),(59,68,58,67),(67,68,58,59),(59,60,50,52),(52,62,51,61),(61,70,60,69)]
EL += W(cs(A, 150, 85, A1 + 0.1, B1, stag=0.1, extra={6: (11.6, 0.3), 7: (12.0, 0.3), 8: (12.9, 0.35), 9: (13.3, 0.3)}), 56)
EL += [dict(k="box", p1=47, p2=53, x1=375, x2=990, col="green", a=9.3, b=B1),
       dict(k="pill", text="LAST RED CANDLE", col="red", size=32, x=405, y=Y(42), a=9.28, b=B1),
       dict(k="pill", text="BUYERS STEP IN", col="green", size=36, x=760, y=Y(76), a=12.88, b=B1)]
# 2 OB + FVG
A2, B2 = 14.16, 20.2
Bd = [(60,61,55,56),(56,57,50,51),(51,66,50,65),(65,72,62,70),(70,71,63,64),(64,65,58,60),(60,68,59,67),(67,75,66,74)]
EL += W(cs(Bd, 180, 100, A2 + 0.1, B2, stag=0.12, extra={5: (18.6, 0.3), 6: (19.0, 0.3), 7: (19.4, 0.3)}), 66)
EL += [dict(k="box", p1=50, p2=57, x1=240, x2=990, col="green", a=15.3, b=B2),
       dict(k="pill", text="ORDER BLOCK", col="green", size=30, x=330, y=Y(46), a=15.3, b=B2),
       dict(k="box", p1=57, p2=62, x1=340, x2=990, col="gold", a=17.0, b=B2),
       dict(k="pill", text="FVG", col="gold", size=34, fg=(20, 20, 20), x=870, y=Y(64) - 20, a=17.0, b=B2),
       dict(k="pill", text="WAY STRONGER", col="green", size=40, x=700, y=Y(80), a=19.3, b=B2)]
# 3 sweep block
A3, B3 = 20.28, 27.84
C = [(58,60,52,54),(54,56,50,55),(55,57,51,52),(52,53,44,46),(46,60,45,59),(59,70,58,69),(69,74,66,73)]
EL += W(cs(C, 200, 110, A3 + 0.1, B3, stag=0.15, extra={3: (22.7, 0.35), 4: (24.1, 0.35), 5: (24.5, 0.3), 6: (24.9, 0.3)}), 72)
EL += [dict(k="hline", p=50, x1=150, x2=990, col="red", a=21.0, b=B3),
       dict(k="pill", text="LOWS", col="red", size=30, x=880, y=Y(50) - 36, a=21.0, b=B3),
       dict(k="pill", text="SWEEP", col="red", size=38, x=530, y=Y(38), a=23.0, b=B3),
       dict(k="box", p1=46, p2=52, x1=480, x2=990, col="green", a=25.1, b=B3),
       dict(k="pill", text="STRONGEST", col="gold", size=44, fg=(20, 20, 20), x=700, y=Y(82), a=26.4, b=B3)]
# CTA SMA
EL += [dict(k="ui", ui="pdf", x=540, y=930, rot=-6, a=27.95, b=29.35),
       dict(k="ui", ui="profile", x=540, y=1010, a=29.4, b=DUR),
       dict(k="ui", ui="comment", x=540, y=1170, a=30.2, b=DUR, type="SMA")]
HEAD = [(0, "SMART MONEY", "LEAVES FOOTPRINTS", "gold"), (3.0, "AND THEY", "LOOK LIKE THIS", "green"),
        (4.56, "3 BULLISH", "ORDER BLOCKS", "green"),
        (7.04, "#1", "THE CLASSIC OB", "green"), (11.52, "PRICE COMES BACK", "BUYERS STEP IN", "green"),
        (14.16, "#2", "OB + FAIR VALUE GAP", "gold"), (18.56, "MAKES IT", "WAY STRONGER", "green"),
        (20.28, "#3", "THE SWEEP BLOCK", "red"), (24.0, "THEN IT RALLIES", "FROM THE LAST RED CANDLE", "green"),
        (26.35, "THAT'S", "THE STRONGEST ONE", "gold"),
        (27.92, "WANT MY", "FREE GOLD PLAYBOOK?", "orange"), (29.4, "FOLLOW & COMMENT", '"SMA"', "orange")]
BG = [(0, "orange"), (4.56, "green"), (7.04, "green"), (14.16, "orange"), (20.28, "red"), (24.0, "green"), (27.92, "orange")]
SFX = [("whoosh", t) for t in (4.56, 7.04, 14.16, 20.28, 27.92)] + [("ding", 12.88), ("ding", 18.56), ("ding", 26.35), ("money", 30.4)]
ZOOM = []
for e in EL:
    if e["k"] in ("candle", "hline", "box"):
        e.setdefault("ys", YS); e.setdefault("oy", OY)
