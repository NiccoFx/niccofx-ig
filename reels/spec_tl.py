# Trendline liquidity short (~25.7s). Real gold 15M Dec 9 2026 (PAXG). CTA TRADING.
from tl_data import D
DUR = 25.7
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_tl/music.mp3'
EL = []
BE = 20.1
M = 0.441; P0 = 3736.0; I0 = 49
def line(i): return P0 + M * (i - I0)
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 91: a, g = 0.05 + i * 0.016, 0.2
    elif i == 92: a, g = 10.0, 0.5
    elif i == 93: a, g = 11.0, 0.3
    elif i == 94: a, g = 16.5, 0.35
    elif i == 95: a, g = 17.3, 0.4
    else: a, g = 18.2 + (i - 96) * 0.11, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=g))
EL += [dict(k="title", sub="THAT PERFECT", parts=[("TRENDLINE?", "gold")], size=92, y=330, a=0.0, b=2.55),
       dict(k="title", sub="ON GOLD", parts=[("IT'S A ", "white"), ("TRAP", "red")], size=100, y=330, a=2.6, b=3.52),
       dict(k="stag", text="REAL CHART · GOLD 15M · DEC 9, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.4, b=3.52)]
EL += [dict(k="step", n="01", sub="EVERY TOUCH ATTRACTS BUYERS", col="gold", a=3.56, b=4.45)]
EL += [dict(k="tline", i1=I0, p1=line(I0), i2=105, p2=line(105), col="gold", a=4.5, b=BE),
       dict(k="ring", i=49, p=line(49), col="gold", r=18, a=4.8, b=8.9),
       dict(k="ring", i=68, p=line(68), col="gold", r=18, a=5.2, b=8.9),
       dict(k="ring", i=89, p=line(89), col="gold", r=18, a=5.6, b=8.9),
       dict(k="stag", text="EVERY TOUCH = MORE BUYERS", style="solid", col="gold", size=36, x=540, y=1560, a=5.0, b=6.9),
       dict(k="tline", i1=I0, p1=line(I0) - 7, i2=105, p2=line(105) - 7, col="red", dash=True, w=3, a=7.0, b=14.0),
       dict(k="wtag", text="THEIR STOPS", style="solid", col="red", size=22, i=62, p=line(62) - 7, dy=30, a=7.2, b=14.0),
       dict(k="stag", text="STOPS SIT BELOW THE LINE", style="outline", col="red", size=34, x=540, y=1560, a=7.0, b=8.9)]
EL += [dict(k="step", n="02", sub="PRICE GRABS THE STOPS", col="red", a=8.92, b=9.8)]
EL += [dict(k="ring", i=92, p=3700.3, col="red", r=24, a=11.2, b=14.1),
       dict(k="wtag", text="STOPS GRABBED", style="solid", col="red", size=22, i=92, p=3700.3, dy=56, a=11.25, b=14.1),
       dict(k="stag", text="EVERYONE PANICS", style="solid", col="red", size=42, x=540, y=1560, a=12.7, b=14.1)]
EL += [dict(k="step", n="03", sub="BUY THE RECLAIM", col="green", a=14.12, b=15.0)]
EL += [dict(k="stag", text="THAT'S YOUR ENTRY", style="solid", col="gold", size=40, x=540, y=1560, a=15.1, b=16.4),
       dict(k="ring", i=95, p=3768.5, col="green", r=22, a=17.5, b=BE),
       dict(k="wtag", text="BACK ABOVE THE LINE", style="solid", col="green", size=22, i=95, p=3768.5, dx=30, anchor="l", a=17.55, b=18.3),
       dict(k="wtag", text="BUY 3,768", style="solid", col="white", size=22, i=95, p=3768.5, dx=-30, anchor="r", a=18.0, b=BE),
       dict(k="hl", p=3696, i1=88, i2=105, col="red", alpha=0.95, a=18.8, b=BE),
       dict(k="wtag", text="SL 3,696 · BELOW THE SWEEP", style="solid", col="red", size=22, i=95, p=3696, dy=28, a=18.85, b=BE),
       dict(k="warrow", i1=95.5, p1=3772, i2=100, p2=3826, col="green", a=18.3, b=BE),
       dict(k="ring", i=100, p=3829.9, col="green", r=20, a=19.4, b=BE),
       dict(k="wtag", text="+$61 IN 75 MIN", style="solid", col="green", size=22, i=100, p=3829.9, dy=-36, a=19.45, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=20.16, b=23.1, dur=2.8, pct=100),
       dict(k="end", a=23.15, b=DUR + 1, tf=24.1)]
CAM = [(0, 47, 3742, 10.5, 9, 0),
       (1.4, 48, 3742, 10.8, 9.2, 1.6),
       (3.56, 66, 3748, 13, 10, 1.0),
       (8.92, 82, 3735, 15, 6.5, 1.0),
       (14.12, 88, 3762, 15, 5.6, 1.0)]
SHAKE = [(10.0, 16), (11.2, 10), (17.5, 10)]
WHIP = [3.54, 8.9, 14.1, 20.14, 23.13]
GLOW = [(0, "gold"), (3.54, "gold"), (8.9, "red"), (14.1, "green")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 4.8), ("ding", 5.2), ("ding", 5.6), ("ding", 11.2), ("ding", 17.5), ("money", 19.4)]
