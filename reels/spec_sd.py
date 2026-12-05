# Supply & Demand short (~31.6s). Real gold 1H Jun 28 - Jul 2 2026 (PAXG). CTA TRADING.
from sd_data import D
DUR = 31.6
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_sd/music.mp3'
EL = []
BE = 26.68
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 60: a, g = 0.05 + i * 0.022, 0.2
    elif i <= 71: a, g = 14.48 + (i - 61) * 0.08, 0.2
    elif i == 72: a, g = 17.84, 0.4
    elif i == 73: a, g = 18.3, 0.5
    else: a, g = 21.5 + (i - 74) * 0.13, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=0.6 if i == 48 else g))
EL += [dict(k="title", sub="EVERY BIG MOVE LEAVES A FOOTPRINT", parts=[("SUPPLY ", "white"), ("& ", "gold"), ("DEMAND", "green")], size=80, y=330, a=0.0, b=4.45),
       dict(k="stag", text="REAL CHART · GOLD 1H · JUN 30, 2026", style="outline", col="white", size=24, x=540, y=1560, a=3.12, b=4.45)]
# step 1: find the base
EL += [dict(k="step", n="01", sub="FIND THE BASE", col="green", a=4.48, b=5.35)]
EL += [dict(k="ring", i=44.5, p=3962, col="gold", r=40, a=5.88, b=10.5),
       dict(k="wtag", text="PRICE STALLS", style="outline", col="gold", size=22, i=44.5, p=3945, dy=70, a=6.8, b=10.5),
       dict(k="warrow", i1=45.5, p1=3975, i2=48.5, p2=4034, col="green", a=8.52, b=13.2),
       dict(k="wtag", text="THEN EXPLODES UP", style="solid", col="green", size=22, i=49, p=4040, dy=-40, a=8.6, b=13.2),
       dict(k="zone", p1=3953, p2=3972, i1=43.5, i2=95, col="green", fill=0.18, a=10.6, b=BE),
       dict(k="wtag", text="DEMAND ZONE", style="solid", col="green", size=24, i=50, p=3953, dy=34, anchor="l", a=10.65, b=BE),
       dict(k="stag", text="BIG BUYERS WERE HERE", style="solid", col="green", size=40, x=540, y=1560, a=11.52, b=13.2)]
# step 2: wait for the return
EL += [dict(k="step", n="02", sub="WAIT FOR PRICE TO COME BACK", col="blue", a=13.24, b=14.12)]
EL += [dict(k="stag", text="DON'T CHASE THE MOVE", style="outline", col="red", size=34, x=540, y=1560, a=15.76, b=20.12),
       dict(k="ring", i=73, p=3957, col="blue", r=26, a=18.8, b=20.12),
       dict(k="wtag", text="BACK IN THE ZONE · 1 DAY LATER", style="outline", col="blue", size=22, i=73, p=3957, dy=56, anchor="r", dx=40, a=19.28, b=20.12)]
# step 3: buy the zone
EL += [dict(k="step", n="03", sub="BUY THE ZONE", col="gold", a=20.16, b=21.08)]
EL += [dict(k="pos", i1=73, i2=95, entry=3972, sl=3940, tp=4060, a=21.12, b=BE),
       dict(k="wtag", text="ENTRY 3,972", style="solid", col="white", size=22, i=73, p=3972, dx=-14, anchor="r", a=21.2, b=BE),
       dict(k="wtag", text="SL 3,940 · BELOW THE BASE", style="solid", col="red", size=22, i=73, p=3940, dx=-14, dy=24, anchor="r", a=22.16, b=BE),
       dict(k="hl", p=4060, i1=56, i2=95, col="green", alpha=0.9, a=23.44, b=BE),
       dict(k="wtag", text="TP 4,060 · LAST HIGH", style="solid", col="green", size=22, i=56, p=4060, dy=-30, anchor="l", a=23.5, b=BE),
       dict(k="ring", i=79, p=4060, col="green", r=24, a=24.24, b=BE),
       dict(k="title", sub="ONE REAL EXAMPLE", parts=[("+2.7R", "green")], size=110, y=330, a=25.04, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=26.72, b=29.5, dur=2.6, pct=100),
       dict(k="end", a=29.55, b=DUR + 1, tf=30.4)]
CAM = [(0, 31, 4028, 14, 5.0, 0),
       (3.1, 32, 4025, 14.5, 5.2, 1.3),
       (5.35, 47, 3995, 22, 8.5, 1.0),
       (14.12, 52, 4025, 10.8, 5.1, 1.0),
       (21.08, 62, 4015, 13, 5.6, 1.0)]
SHAKE = [(8.52, 10), (18.8, 12), (25.04, 10)]
WHIP = [4.46, 13.22, 20.14, 26.7, 29.52]
GLOW = [(0, "gold"), (4.46, "green"), (13.22, "blue"), (20.14, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 5.88), ("ding", 10.6), ("ding", 18.8), ("ding", 24.24), ("money", 25.04)]
