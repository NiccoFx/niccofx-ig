# Killzones short v3 (~34.6s). Real gold 15m Feb 3-4 2025 (PAXG). Teaching hook, no stats. CTA TRADING.
from kz_data import D
DUR = 34.6
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_k3/music.mp3'
EL = []
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
BE = 29.72
EL += [C(i, o, h, l, c, 0.05 + i * 0.022, BE, g=0.7 if i in (55, 83) else 0.2) for i, (o, h, l, c) in enumerate(D)]
EL += [dict(k="zone", p1=2808, p2=2853, i1=51.5, i2=63.5, col="blue", fill=0.07, a=1.0, b=BE),
       dict(k="zone", p1=2808, p2=2853, i1=73.5, i2=85.5, col="green", fill=0.07, a=1.2, b=BE),
       dict(k="wtag", text="LONDON", style="solid", col="blue", size=20, i=57.5, p=2853, dy=-22, a=1.0, b=BE),
       dict(k="wtag", text="NEW YORK", style="solid", col="green", size=20, i=79.5, p=2853, dy=-22, a=1.2, b=BE)]
EL += [dict(k="title", sub="GOLD ONLY REALLY MOVES IN", parts=[("2 ", "gold"), ("WINDOWS", "white")], size=84, y=330, a=0.0, b=5.2),
       dict(k="stag", text="REAL CHART · GOLD 15M · FEB 4, 2025", style="outline", col="white", size=24, x=540, y=1560, a=3.1, b=5.2)]
TABS = ["ASIA", "LONDON", "NEW YORK"]
EL += [dict(k="step", n="01", sub="MARK THE ASIA RANGE", col="gold", a=5.24, b=6.0)]
EL += [dict(k="tabs", items=TABS, keys=[(6.05, 0), (10.16, 1)], a=6.05, b=12.52),
       dict(k="zone", p1=2821, p2=2838, i1=27.5, i2=43.5, col="gold", fill=0.12, a=6.48, b=BE),
       dict(k="wtag", text="ASIA RANGE", style="solid", col="gold", size=22, i=35.5, p=2838, dy=-30, a=6.8, b=12.52),
       dict(k="hl", p=2821, i1=27.5, i2=62, col="gold", alpha=0.9, a=8.88, b=BE),
       dict(k="ring", i=55, p=2812, col="blue", r=24, a=11.16, b=12.52),
       dict(k="wtag", text="LONDON SWEPT IT", style="outline", col="blue", size=22, i=55, p=2812, dy=44, a=11.2, b=12.52),
       dict(k="stag", text="SIDEWAYS → SWEEP", style="solid", col="gold", size=40, x=540, y=1560, a=11.6, b=12.52)]
EL += [dict(k="step", n="02", sub="MARK LONDON'S HIGH & LOW", col="blue", a=12.56, b=13.42)]
EL += [dict(k="tabs", items=TABS, keys=[(13.45, 1), (15.52, 2)], a=13.45, b=19.52),
       dict(k="hl", p=2838, i1=51.5, i2=88, col="blue", alpha=0.95, a=14.36, b=BE),
       dict(k="wtag", text="LONDON HIGH", style="dark", size=22, i=51.5, p=2838, dy=-28, anchor="l", a=14.36, b=19.52),
       dict(k="hl", p=2812, i1=51.5, i2=88, col="blue", alpha=0.7, a=14.8, b=BE),
       dict(k="wtag", text="LONDON LOW", style="dark", size=22, i=51.5, p=2812, dy=28, anchor="l", a=14.8, b=19.52),
       dict(k="stag", text="NEW YORK COMES BACK FOR ONE", style="outline", col="green", size=30, x=540, y=1560, a=16.0, b=19.52),
       dict(k="ring", i=83, p=2851, col="green", r=24, a=18.48, b=19.52),
       dict(k="wtag", text="NEW YORK TOOK IT", style="outline", col="green", size=22, i=83, p=2851, dx=-40, anchor="r", a=18.5, b=19.52)]
EL += [dict(k="step", n="03", sub="ONLY TRADE THE WINDOWS", col="green", a=19.56, b=20.42)]
EL += [dict(k="tabs", items=TABS, keys=[(20.45, 2)], a=20.45, b=BE),
       dict(k="stag", text="LONDON · 2–5 AM NY", style="solid", col="blue", size=34, x=540, y=1400, a=22.88, b=BE),
       dict(k="stag", text="NEW YORK · 7:30–10:30 AM NY", style="solid", col="green", size=34, x=540, y=1490, a=25.44, b=BE),
       dict(k="stag", text="OUTSIDE THE WINDOWS = SKIP", style="outline", col="red", size=30, x=540, y=1580, a=28.04, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=29.76, b=32.55, dur=2.6, pct=100),
       dict(k="end", a=32.6, b=DUR + 1, tf=33.5)]
CAM = [(0, 45.5, 2832, 11, 18.5, 0),
       (3.1, 46, 2832, 11.3, 19, 2.0),
       (6.05, 44, 2828, 20, 28, 1.0),
       (13.45, 70, 2832, 20, 24, 1.0),
       (20.45, 45.5, 2832, 11, 17, 1.0)]
SHAKE = [(11.16, 12), (18.48, 12)]
WHIP = [5.22, 12.54, 19.54, 29.74, 32.57]
GLOW = [(0, "gold"), (5.22, "gold"), (12.54, "blue"), (19.54, "green"), (29.74, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 3.1), ("ding", 11.16), ("ding", 18.48), ("ding", 22.88), ("ding", 25.44), ("money", 31.2)]
