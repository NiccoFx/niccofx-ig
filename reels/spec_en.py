# Bullish engulfing short (~25.8s). Real gold 1H Nov 2-4 2026 (PAXG). CTA SMA.
from en_data import D
DUR = 25.8
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_en/music.mp3'
EL = []
BE = 19.95
LV = 3906.1
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 44: a, g = 0.05 + i * 0.022, 0.2
    elif i == 45: a, g = 11.4, 0.4
    elif i == 46: a, g = 12.6, 0.6
    else: a, g = 16.5 + (i - 47) * 0.07, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=g))
EL += [dict(k="title", sub="ONE CANDLE SAYS", parts=[("BUYERS ", "green"), ("ARE BACK", "white")], size=86, y=330, a=0.0, b=3.7),
       dict(k="title", sub="IT'S CALLED A", parts=[("BULLISH ", "green"), ("ENGULFING", "white")], size=80, y=330, a=3.76, b=5.96),
       dict(k="stag", text="REAL CHART · GOLD 1H · NOV 3, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.6, b=5.96)]
EL += [dict(k="step", n="01", sub="MARK A KEY LEVEL", col="gold", a=6.0, b=6.9)]
EL += [dict(k="hl", p=LV, i1=18, i2=89, col="gold", alpha=0.95, a=7.36, b=BE),
       dict(k="wtag", text="KEY LEVEL", style="solid", col="gold", size=22, i=30, p=LV, dy=-30, a=7.4, b=15.4),
       dict(k="ring", i=21, p=LV, col="gold", r=22, a=8.5, b=9.7),
       dict(k="wtag", text="BOUNCED HERE", style="outline", col="gold", size=22, i=21, p=LV, dy=50, a=8.55, b=9.7)]
EL += [dict(k="step", n="02", sub="WAIT FOR THE ENGULFING", col="green", a=9.72, b=10.6)]
EL += [dict(k="zone", p1=3904.5, p2=3920.2, i1=44.5, i2=46.5, col="gold", fill=0.1, a=13.5, b=15.4),
       dict(k="wtag", text="GREEN SWALLOWS RED", style="solid", col="green", size=22, i=45.5, p=3920.2, dy=-34, a=13.5, b=15.4),
       dict(k="stag", text="BUYERS ARE BACK", style="solid", col="green", size=42, x=540, y=1560, a=13.6, b=15.4)]
EL += [dict(k="step", n="03", sub="ENTER ON THE CLOSE", col="gold", a=15.4, b=16.3)]
EL += [dict(k="pos", i1=46, i2=89, entry=3918.3, sl=3903, tp=3973, a=16.4, b=BE),
       dict(k="wtag", text="ENTRY 3,918", style="solid", col="white", size=22, i=46, p=3918.3, dx=-14, anchor="r", a=16.5, b=BE),
       dict(k="wtag", text="SL 3,903 · BELOW THE WICK", style="solid", col="red", size=22, i=46, p=3903, dx=-14, dy=24, anchor="r", a=17.5, b=BE),
       dict(k="hl", p=3973, i1=30, i2=89, col="green", alpha=0.9, a=18.56, b=BE),
       dict(k="wtag", text="TP 3,973 · LAST HIGH", style="solid", col="green", size=22, i=30, p=3973, dy=-30, a=18.6, b=BE),
       dict(k="ring", i=30, p=3973, col="green", r=20, a=18.7, b=BE),
       dict(k="title", sub="ONE REAL EXAMPLE", parts=[("+3.6R", "green")], size=110, y=330, a=19.3, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=20.0, b=23.2, dur=2.9, pct=100),
       dict(k="end", a=23.25, b=DUR + 1, tf=24.2)]
CAM = [(0, 26, 3935, 16, 7.5, 0),
       (1.6, 27, 3935, 16.3, 7.7, 1.6),
       (6.0, 30, 3935, 15, 7.5, 1.0),
       (9.72, 41, 3925, 22, 9.0, 1.0),
       (15.4, 60, 4005, 12, 3.4, 1.0)]
SHAKE = [(12.6, 12), (19.3, 10)]
WHIP = [5.98, 9.7, 15.38, 19.98, 23.23]
GLOW = [(0, "green"), (5.98, "gold"), (9.7, "green"), (15.38, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 7.36), ("ding", 8.5), ("ding", 12.6), ("ding", 13.5), ("ding", 18.7), ("money", 19.3)]
