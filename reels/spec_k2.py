# Killzones short (~31s). Real gold 15m, Feb 3-4 2025 (PAXG/USDT). CTA TRADING. classic blueprint style
from kz_data import D
DUR = 30.9
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_k2/music.mp3'
EL = []
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
BE = 25.72
EL += [C(i, o, h, l, c, 0.05 + i * 0.022, BE, g=0.7 if i in (55, 83) else 0.2) for i, (o, h, l, c) in enumerate(D)]
# session windows (NY time): Asia 20:00-00:00 = i28-43, London 02:00-05:00 = i52-63, NY 07:30-10:30 = i74-85
EL += [dict(k="zone", p1=2808, p2=2853, i1=51.5, i2=63.5, col="blue", fill=0.07, a=1.0, b=BE),
       dict(k="zone", p1=2808, p2=2853, i1=73.5, i2=85.5, col="green", fill=0.07, a=1.2, b=BE),
       dict(k="wtag", text="LONDON", style="solid", col="blue", size=20, i=57.5, p=2853, dy=-22, a=1.0, b=BE),
       dict(k="wtag", text="NEW YORK", style="solid", col="green", size=20, i=79.5, p=2853, dy=-22, a=1.2, b=BE)]
EL += [dict(k="title", sub="NEW YORK TAKES LONDON'S HIGH OR LOW", parts=[("93% ", "gold"), ("OF DAYS", "white")], size=80, y=330, a=0.0, b=4.85),
       dict(k="stag", text="REAL CHART · GOLD 15M · FEB 4, 2025", style="outline", col="white", size=24, x=540, y=1560, a=0.5, b=4.85),
       dict(k="stag", text="I CHECKED 2 YEARS OF GOLD DATA", style="solid", col="gold", size=32, x=540, y=1560, a=4.9, b=8.05),
       dict(k="title", sub="HERE'S HOW TO USE IT", parts=[("2 ", "gold"), ("WINDOWS", "white")], size=80, y=330, a=4.9, b=8.05)]
TABS = ["ASIA", "LONDON", "NEW YORK"]
# step 1: Asia range -> London sweep
EL += [dict(k="step", n="01", sub="MARK THE ASIA RANGE", col="gold", a=8.1, b=8.95)]
EL += [dict(k="tabs", items=TABS, keys=[(9.0, 0), (10.5, 1)], a=9.0, b=13.75),
       dict(k="zone", p1=2821, p2=2838, i1=27.5, i2=43.5, col="gold", fill=0.12, a=9.36, b=BE),
       dict(k="wtag", text="ASIA RANGE", style="solid", col="gold", size=22, i=35.5, p=2838, dy=-30, a=9.4, b=13.75),
       dict(k="hl", p=2821, i1=27.5, i2=62, col="gold", alpha=0.9, a=9.8, b=BE),
       dict(k="ring", i=55, p=2812, col="blue", r=24, a=11.0, b=13.75),
       dict(k="wtag", text="LONDON SWEPT IT", style="outline", col="blue", size=22, i=55, p=2812, dy=44, a=11.05, b=13.75),
       dict(k="stag", text="81% OF DAYS", style="solid", col="gold", size=44, x=540, y=1560, a=12.08, b=13.75)]
# step 2: London range -> NY sweep
EL += [dict(k="step", n="02", sub="MARK LONDON'S HIGH & LOW", col="blue", a=13.8, b=14.65)]
EL += [dict(k="tabs", items=TABS, keys=[(14.7, 1), (16.6, 2)], a=14.7, b=18.55),
       dict(k="hl", p=2838, i1=51.5, i2=88, col="blue", alpha=0.95, a=15.44, b=BE),
       dict(k="wtag", text="LONDON HIGH", style="dark", size=22, i=51.5, p=2838, dy=-28, anchor="l", a=15.44, b=18.55),
       dict(k="hl", p=2812, i1=51.5, i2=88, col="blue", alpha=0.7, a=15.92, b=BE),
       dict(k="wtag", text="LONDON LOW", style="dark", size=22, i=51.5, p=2812, dy=28, anchor="l", a=15.92, b=18.55),
       dict(k="ring", i=83, p=2851, col="green", r=24, a=17.3, b=18.55),
       dict(k="wtag", text="NEW YORK TOOK IT", style="outline", col="green", size=22, i=83, p=2851, dx=-40, anchor="r", a=17.35, b=18.55)]
# step 3: only inside the windows
EL += [dict(k="step", n="03", sub="ONLY TRADE THE WINDOWS", col="green", a=18.6, b=19.45)]
EL += [dict(k="tabs", items=TABS, keys=[(19.5, 2)], a=19.5, b=BE),
       dict(k="stag", text="OUTSIDE THE WINDOWS = SKIP", style="outline", col="red", size=30, x=540, y=1400, a=21.0, b=BE),
       dict(k="stag", text="LONDON · 2–5 AM NY", style="solid", col="blue", size=34, x=540, y=1490, a=22.3, b=BE),
       dict(k="stag", text="NEW YORK · 7:30–10:30 AM NY", style="solid", col="green", size=34, x=540, y=1580, a=23.3, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=25.76, b=28.6, dur=2.6, pct=100),
       dict(k="end", a=28.65, b=DUR + 1, tf=29.6)]
CAM = [(0, 45.5, 2832, 11, 18.5, 0),
       (4.9, 46, 2832, 11.3, 19, 3.0),
       (9.0, 44, 2828, 20, 28, 1.0),
       (14.7, 70, 2832, 20, 24, 1.0),
       (19.5, 45.5, 2832, 11, 17, 1.0)]
SHAKE = [(11.0, 12), (12.08, 8), (17.3, 12)]
WHIP = [4.87, 8.07, 13.77, 18.57, 25.74, 28.62]
GLOW = [(0, "gold"), (8.07, "gold"), (13.77, "blue"), (18.57, "green"), (25.74, "gold")]
SFX = [("whoosh", t) for t in (4.87, 8.07, 13.77, 18.57, 25.74)] + [("ding", 0.45), ("ding", 11.0), ("ding", 12.08), ("ding", 17.3), ("money", 27.6)]
