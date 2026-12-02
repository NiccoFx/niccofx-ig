from cta import cs
DUR = 26.6
MUSIC_VOL = 0.24
MUSIC = '/home/user/niccofx-ig/reels/w_star/music.mp3'
YS, OY = 22, 760
def Y(p): return 1560 - p * YS + OY
W = lambda els, w: [dict(e, w=w) for e in els]
EL = []
# hook: hammer vs shooting star
EL += [dict(k="candle", ohlc=(60, 63, 44, 62), x=330, a=0.2, b=4.7, g=0.4, w=110, ys=YS, oy=OY),
       dict(k="candle", ohlc=(62, 80, 59, 60), x=750, a=1.6, b=4.7, g=0.45, w=110, ys=YS, oy=OY),
       dict(k="pill", text="BULLISH HAMMER", col="green", size=32, x=330, y=Y(38), a=0.4, b=4.7),
       dict(k="pill", text="EVIL TWIN", col="red", size=38, x=750, y=Y(52), a=1.9, b=4.7)]
# anatomy
A1, B1 = 4.8, 9.55
EL += [dict(k="candle", ohlc=(57, 82, 52, 53), x=540, a=5.0, b=B1, g=0.6, w=170, ys=YS, oy=OY),
       dict(k="bracket", p1=57, p2=82, x=700, col="orange", a=8.16, b=B1, ys=YS, oy=OY),
       dict(k="pill", text="LONG WICK", col="orange", size=36, x=850, y=Y(70), a=8.2, b=B1),
       dict(k="pill", text="SMALL BODY", col="red", size=36, x=540, y=Y(44), a=6.72, b=B1)]
# story
A2, B2 = 9.6, 13.3
EL += [dict(k="candle", ohlc=(57, 82, 52, 53), x=540, a=A2, b=B2, g=0.01, w=170, ys=YS, oy=OY),
       dict(k="arrow", x1=330, y1=Y(55), x2=330, y2=Y(80), col="green", a=9.7, b=B2),
       dict(k="pill", text="BUYERS PUSHED UP", col="green", size=32, x=330, y=Y(48), a=9.7, b=B2),
       dict(k="arrow", x1=760, y1=Y(80), x2=760, y2=Y(55), col="red", a=11.2, b=B2),
       dict(k="pill", text="SELLERS SLAMMED IT", col="red", size=32, x=760, y=Y(48), a=11.2, b=B2)]
# location
A3, B3 = 13.32, 18.8
D = [(45,50,44,49),(49,55,48,54),(54,60,53,59),(59,66,58,65),(65,77,64,63)]
EL += W(cs(D, 220, 140, A3 + 0.1, B3, stag=0.2, extra={4: (17.3, 0.4)}), 84)
EL += [dict(k="box", p1=68, p2=76, x1=150, x2=990, col="red", a=15.6, b=B3),
       dict(k="pill", text="SUPPLY ZONE", col="red", size=32, x=330, y=Y(68) + 40, a=15.6, b=B3),
       dict(k="hline", p=70, x1=150, x2=990, col="gold", a=16.6, b=B3),
       dict(k="pill", text="SWEEP OF THE HIGHS", col="gold", size=32, fg=(20, 20, 20), x=680, y=Y(79.5), a=17.5, b=B3)]
# confirmation
A4, B4 = 18.84, 22.7
E = [(55,60,54,59),(59,62,58,61),(61,75,60,59),(59,60,49,50),(50,51,44,45)]
EL += W(cs(E, 220, 140, A4 + 0.1, B4, stag=0.15, extra={3: (20.4, 0.4), 4: (21.0, 0.3)}), 84)
EL += [dict(k="hline", p=59, x1=430, x2=990, col="red", dash=False, a=19.6, b=B4),
       dict(k="pill", text="CLOSED LOWER", col="red", size=34, x=640, y=Y(40), a=20.6, b=B4),
       dict(k="pill", text="CONFIRMED", col="green", size=46, x=540, y=Y(80), a=21.3, b=B4)]
# CTA TRADING
EL += [dict(k="ui", ui="card", x=540, y=900, a=22.72, b=23.9, border="gold",
            lines=[["THE ULTIMATE COMPLETE", 48, "white"], ["TRADING A TO Z", 110, "gold"], ["320 pages · 15 parts · 250 chapters", 34, "gray"]]),
       dict(k="ui", ui="profile", x=540, y=1010, a=23.92, b=DUR),
       dict(k="ui", ui="comment", x=540, y=1170, a=24.1, b=DUR, type="TRADING")]
HEAD = [(0, "THE BULLISH HAMMER", "HAS AN EVIL TWIN", "red"), (2.88, "AND IT", "MARKS THE TOP", "red"),
        (4.8, "THIS IS", "THE SHOOTING STAR", "red"), (6.72, "SMALL BODY", "LONG WICK ON TOP", "orange"),
        (9.6, "BUYERS PUSHED UP", "SELLERS SLAMMED IT", "red"),
        (13.32, "IT ONLY MATTERS", "IN THE RIGHT PLACE", "gold"), (15.4, "AT SUPPLY", "OR AFTER A SWEEP", "red"),
        (18.84, "WAIT FOR THE NEXT CANDLE", "TO CLOSE LOWER", "red"), (21.24, "THAT'S YOUR", "CONFIRMATION", "green"),
        (22.72, "WANT", "THE FULL MODEL?", "orange"), (23.92, "COMMENT", '"TRADING"', "orange")]
BG = [(0, "red"), (4.8, "red"), (6.72, "orange"), (9.6, "red"), (13.32, "orange"), (18.84, "red"), (21.24, "green"), (22.72, "orange")]
SFX = [("whoosh", t) for t in (4.8, 9.6, 13.32, 18.84, 22.72)] + [("ding", 8.16), ("ding", 17.4), ("ding", 21.24), ("money", 24.3)]
ZOOM = []
for e in EL:
    if e["k"] in ("candle", "hline", "box", "bracket"):
        e.setdefault("ys", YS); e.setdefault("oy", OY)
