# Change of Character short (~28.2s). Real gold 1H Aug 31 - Sep 3 2026 (PAXG). CTA TRADING.
from ch_data import D
DUR = 28.2
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_ch/music.mp3'
EL = []
BE = 22.6
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 59: a, g = 0.05 + i * 0.02, 0.2
    elif i == 60: a, g = 11.3, 0.35
    elif i == 61: a, g = 12.0, 0.45
    elif i == 62: a, g = 13.6, 0.5
    elif i <= 67: a, g = 19.0 + (i - 63) * 0.15, 0.2
    else: a, g = 20.6 + (i - 68) * 0.08, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=g))
LH = 4343.7
EL += [dict(k="title", sub="WANT TO CATCH A GOLD", parts=[("REVERSAL ", "white"), ("EARLY?", "gold")], size=84, y=330, a=0.0, b=2.25),
       dict(k="title", sub="WATCH FOR A", parts=[("CHANGE OF ", "white"), ("CHARACTER", "green")], size=78, y=330, a=2.32, b=4.36),
       dict(k="stag", text="REAL CHART · GOLD 1H · SEP 2, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.4, b=4.36)]
EL += [dict(k="step", n="01", sub="MARK THE LAST LOWER HIGH", col="red", a=4.4, b=5.3)]
for j, (i, p, t) in enumerate([(25, 4460.1, 6.4), (40, 4380.0, 6.9), (46, 4353.8, 7.4), (56, 4343.7, 7.75)]):
    EL += [dict(k="ring", i=i, p=p, col="red", r=18, a=t, b=10.0),
           dict(k="wtag", text="LH", style="solid", col="red", size=20, i=i, p=p, dy=-42, a=t, b=10.0)]
EL += [dict(k="warrow", i1=25, p1=4470, i2=56, p2=4352, col="red", a=6.5, b=10.0),
       dict(k="hl", p=LH, i1=56, i2=89, col="gold", alpha=0.95, a=8.6, b=BE),
       dict(k="wtag", text="LAST LOWER HIGH", style="solid", col="gold", size=22, i=58, p=LH, dy=-30, anchor="l", a=8.7, b=16.5),
       dict(k="stag", text="DOWNTREND = LOWER HIGHS", style="solid", col="red", size=38, x=540, y=1560, a=6.4, b=10.0)]
EL += [dict(k="step", n="02", sub="WAIT FOR A CLOSE ABOVE IT", col="green", a=9.76, b=10.65)]
EL += [dict(k="ring", i=61, p=4345, col="green", r=24, a=12.5, b=16.5),
       dict(k="wtag", text="CLOSE ABOVE = CHoCH", style="solid", col="green", size=22, i=61, p=4320, dy=60, a=12.6, b=16.5),
       dict(k="stag", text="CHANGE OF CHARACTER", style="solid", col="green", size=40, x=540, y=1560, a=13.0, b=14.35),
       dict(k="stag", text="SELLERS LOST CONTROL", style="outline", col="green", size=36, x=540, y=1560, a=14.4, b=16.5)]
EL += [dict(k="step", n="03", sub="BUY THE PULLBACK", col="gold", a=16.52, b=17.4)]
EL += [dict(k="stag", text="DON'T CHASE THE BREAKOUT", style="outline", col="red", size=34, x=540, y=1560, a=17.45, b=19.9),
       dict(k="ring", i=65, p=4375.7, col="blue", r=22, a=19.9, b=BE),
       dict(k="wtag", text="PULLBACK", style="outline", col="blue", size=22, i=65, p=4375.7, dy=50, a=19.95, b=20.5),
       dict(k="pos", i1=65, i2=89, entry=4380, sl=4310, tp=4497, a=20.4, b=BE),
       dict(k="wtag", text="ENTRY 4,380", style="solid", col="white", size=22, i=65, p=4380, dx=-14, anchor="r", a=20.5, b=BE),
       dict(k="wtag", text="SL 4,310 · BELOW THE LOW", style="solid", col="red", size=22, i=65, p=4310, dx=-14, dy=24, anchor="r", a=21.3, b=BE),
       dict(k="wtag", text="TP 4,497", style="solid", col="green", size=22, i=65, p=4497, dx=-14, dy=-24, anchor="r", a=21.9, b=BE),
       dict(k="ring", i=85, p=4497, col="green", r=22, a=22.0, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=22.64, b=25.6, dur=2.8, pct=100),
       dict(k="end", a=25.65, b=DUR + 1, tf=26.6)]
CAM = [(0, 45, 4400, 11.5, 3.4, 0),
       (1.4, 45, 4400, 11.8, 3.5, 1.6),
       (4.4, 40, 4395, 14, 3.8, 1.0),
       (9.76, 57, 4345, 24, 6.5, 1.0),
       (16.52, 68, 4405, 14, 3.7, 1.0)]
SHAKE = [(12.5, 12), (13.6, 10), (22.0, 10)]
WHIP = [4.38, 9.74, 16.5, 22.62, 25.63]
GLOW = [(0, "gold"), (4.38, "red"), (9.74, "green"), (16.5, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 6.4), ("ding", 7.75), ("ding", 8.6), ("ding", 12.5), ("ding", 19.9), ("ding", 22.0), ("money", 24.0)]
