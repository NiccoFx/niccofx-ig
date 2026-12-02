from cta import cs
DUR = 30.8
MUSIC_VOL = 0.24
MUSIC = '/home/user/niccofx-ig/reels/w_ifvg/music.mp3'
YS, OY = 22, 760
def Y(p): return 1560 - p * YS + OY
W = lambda els, w: [dict(e, w=w) for e in els]
EL = []
# hook
H = [(50,56,49,55),(55,66,54,65),(65,70,62,68),(68,69,58,59),(59,60,50,51)]
EL += W(cs(H, 250, 140, 0.1, 3.6, stag=0.18, extra={3: (1.6, 0.35), 4: (2.0, 0.3)}), 84)
EL += [dict(k="box", p1=56, p2=62, x1=250, x2=990, col="gold", a=0.7, b=2.6),
       dict(k="box", p1=56, p2=62, x1=250, x2=990, col="red", a=2.6, b=3.6),
       dict(k="pill", text="FLIPPED", col="red", size=40, x=760, y=Y(72), a=2.7, b=3.6)]
EL += [dict(k="big", text="3", col="gold", size=380, x=540, y=880, a=3.7, b=7.4),
       dict(k="big", text="INVERSE FVGs", col="white", size=130, x=540, y=1160, a=4.2, b=7.4)]
# 1 bearish flip
A1, B1 = 7.52, 14.0
A = [(48,53,47,52),(52,62,51,61),(61,66,58,64),(64,65,55,56),(56,57,49,50),(50,56,49,55),(55,57,50,51),(51,52,44,45)]
EL += W(cs(A, 180, 100, A1 + 0.1, B1, stag=0.12, extra={4: (10.3, 0.35), 5: (12.6, 0.3), 6: (13.0, 0.3), 7: (13.3, 0.3)}), 66)
EL += [dict(k="box", p1=53, p2=58, x1=180, x2=990, col="green", a=8.6, b=12.88),
       dict(k="pill", text="BULLISH FVG", col="green", size=30, x=330, y=Y(66), a=8.6, b=12.88),
       dict(k="pill", text="CLOSED THROUGH", col="red", size=32, x=580, y=Y(42), a=10.4, b=B1),
       dict(k="box", p1=53, p2=58, x1=180, x2=990, col="red", a=12.88, b=B1),
       dict(k="pill", text="NOW RESISTANCE", col="red", size=36, x=760, y=Y(66), a=12.9, b=B1)]
# 2 bullish flip
A2, B2 = 14.04, 19.9
Bd = [(70,71,65,66),(66,67,56,57),(57,60,52,54),(54,63,53,62),(62,68,61,67),(67,68,61,62),(62,70,61,69),(69,75,68,74)]
EL += W(cs(Bd, 180, 100, A2 + 0.1, B2, stag=0.12, extra={4: (17.2, 0.35), 5: (18.8, 0.3), 6: (19.2, 0.3), 7: (19.5, 0.3)}), 66)
EL += [dict(k="box", p1=60, p2=65, x1=180, x2=990, col="red", a=15.0, b=19.0),
       dict(k="pill", text="BEARISH FVG", col="red", size=30, x=330, y=Y(50), a=15.0, b=19.0),
       dict(k="pill", text="BROKEN UP", col="green", size=32, x=580, y=Y(76), a=17.3, b=B2),
       dict(k="box", p1=60, p2=65, x1=180, x2=990, col="green", a=19.0, b=B2),
       dict(k="pill", text="NOW SUPPORT", col="green", size=36, x=760, y=Y(54), a=19.0, b=B2)]
# 3 sweep flip
A3, B3 = 20.0, 26.7
C = [(64,65,58,59),(59,60,52,53),(53,54,50,51),(51,52,45,47),(47,60,46,59),(59,66,58,65),(65,72,64,71)]
EL += W(cs(C, 200, 110, A3 + 0.1, B3, stag=0.15, extra={3: (22.1, 0.35), 4: (23.9, 0.35), 5: (24.4, 0.3), 6: (24.8, 0.3)}), 72)
EL += [dict(k="box", p1=54, p2=58, x1=200, x2=990, col="red", a=20.8, b=24.0),
       dict(k="hline", p=50, x1=150, x2=990, col="gold", a=21.2, b=B3),
       dict(k="pill", text="SWEEP", col="red", size=38, x=530, y=Y(38), a=22.3, b=B3),
       dict(k="box", p1=54, p2=58, x1=200, x2=990, col="green", a=24.0, b=B3),
       dict(k="pill", text="FLIPPED", col="green", size=36, x=780, y=Y(50), a=24.1, b=B3),
       dict(k="pill", text="HIGHEST QUALITY", col="gold", size=42, fg=(20, 20, 20), x=600, y=Y(80), a=25.0, b=B3)]
# CTA SMA
EL += [dict(k="ui", ui="pdf", x=540, y=930, rot=-6, a=26.85, b=28.2),
       dict(k="ui", ui="profile", x=540, y=1010, a=28.28, b=DUR),
       dict(k="ui", ui="comment", x=540, y=1170, a=28.9, b=DUR, type="SMA")]
HEAD = [(0, "WHEN A FAIR VALUE GAP", "FAILS...", "gold"), (2.6, "IT", "FLIPS", "red"),
        (3.68, "3 INVERSE FVGs", "YOU NEED TO KNOW", "gold"),
        (7.52, "#1", "THE BEARISH FLIP", "red"), (12.0, "THE GAP BECOMES", "RESISTANCE", "red"),
        (14.04, "#2", "THE BULLISH FLIP", "green"), (18.48, "IT TURNS INTO", "SUPPORT", "green"),
        (20.0, "#3", "THE SWEEP FLIP", "gold"), (22.04, "LIQUIDITY TAKEN FIRST", "THEN THE GAP FLIPS", "red"),
        (25.0, "THAT'S THE", "HIGHEST QUALITY ONE", "gold"),
        (26.8, "WANT MY", "FREE GOLD PLAYBOOK?", "orange"), (28.28, "FOLLOW & COMMENT", '"SMA"', "orange")]
BG = [(0, "orange"), (2.6, "red"), (3.68, "orange"), (7.52, "red"), (14.04, "green"), (20.0, "orange"), (22.04, "red"), (25.0, "orange"), (26.8, "orange")]
SFX = [("whoosh", t) for t in (3.68, 7.52, 14.04, 20.0, 26.8)] + [("ding", 12.88), ("ding", 19.0), ("ding", 25.0), ("money", 29.3)]
ZOOM = []
for e in EL:
    if e["k"] in ("candle", "hline", "box"):
        e.setdefault("ys", YS); e.setdefault("oy", OY)
