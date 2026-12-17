# Breaker Block short (~27.6s). Real gold 1H Aug 19-23 2026 (PAXG). CTA SMA.
from bb_data import D
DUR = 27.6
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_bb/music.mp3'
EL = []
BE = 21.8
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 45: a, g = 0.05 + i * 0.02, 0.2
    elif i <= 47: a, g = 9.4 + (i - 46) * 0.3, 0.35
    elif i <= 57: a, g = 12.15 + (i - 48) * 0.12, 0.2
    else: a, g = 17.6 + (i - 58) * 0.1, 0.2
    EL.append(C(i, o, h, l, c, a, BE))
EL += [dict(k="title", sub="MOST GOLD TRADERS GET", parts=[("TRAPPED ", "white"), ("HERE", "red")], size=84, y=330, a=0.0, b=3.2),
       dict(k="title", sub="THE ZONE THAT FLIPS", parts=[("BREAKER ", "white"), ("BLOCK", "gold")], size=88, y=330, a=3.28, b=5.08),
       dict(k="stag", text="REAL CHART · GOLD 1H · AUG 20, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.4, b=5.08)]
# step 1
EL += [dict(k="step", n="01", sub="FIND THE SUPPLY THAT FAILED", col="red", a=5.12, b=6.0)]
EL += [dict(k="zone", p1=4496.4, p2=4519.4, i1=27.5, i2=89.5, col="red", fill=0.18, a=6.5, b=14.4),
       dict(k="wtag", text="SUPPLY ZONE", style="solid", col="red", size=24, i=28, p=4519.4, dy=-30, anchor="r", dx=-10, a=6.6, b=11.0),
       dict(k="warrow", i1=30, p1=4512, i2=43.5, p2=4450, col="red", a=8.2, b=11.0),
       dict(k="wtag", text="DROPPED FROM IT", style="outline", col="red", size=22, i=37, p=4462, dy=50, a=8.4, b=11.0),
       dict(k="warrow", i1=44.5, p1=4450, i2=47, p2=4526, col="green", a=9.4, b=11.0),
       dict(k="ring", i=47, p=4530, col="gold", r=26, a=9.9, b=11.0),
       dict(k="stag", text="THEN SMASHED THROUGH IT", style="solid", col="gold", size=38, x=540, y=1560, a=9.6, b=11.0)]
# step 2
EL += [dict(k="step", n="02", sub="WAIT FOR PRICE TO COME BACK", col="blue", a=11.08, b=11.95)]
EL += [dict(k="ring", i=48, p=4496, col="blue", r=24, a=12.9, b=16.5),
       dict(k="wtag", text="BACK IN THE ZONE", style="outline", col="blue", size=22, i=48, p=4494, dy=56, a=13.0, b=16.5),
       dict(k="zone", p1=4496.4, p2=4519.4, i1=27.5, i2=89.5, col="green", fill=0.18, a=14.2, b=BE),
       dict(k="stag", text="RESISTANCE → SUPPORT", style="solid", col="green", size=40, x=540, y=1560, a=14.3, b=16.5)]
# step 3
EL += [dict(k="step", n="03", sub="BUY THE RETEST", col="gold", a=16.6, b=17.45)]
EL += [dict(k="pos", i1=52, i2=89, entry=4515, sl=4490, tp=4617, a=17.6, b=BE),
       dict(k="wtag", text="ENTRY 4,515", style="solid", col="white", size=22, i=52, p=4515, dx=-14, anchor="r", a=17.7, b=BE),
       dict(k="wtag", text="SL 4,490 · BELOW THE ZONE", style="solid", col="red", size=22, i=52, p=4490, dx=-14, dy=24, anchor="r", a=18.9, b=BE),
       dict(k="hl", p=4617.4, i1=60, i2=89, col="green", alpha=0.9, a=20.4, b=BE),
       dict(k="wtag", text="TP 4,617 · NEXT HIGH", style="solid", col="green", size=22, i=62, p=4617.4, dy=-30, anchor="r", a=20.5, b=BE),
       dict(k="ring", i=72, p=4617, col="green", r=22, a=20.8, b=BE),
       dict(k="title", sub="ONE REAL EXAMPLE", parts=[("+4.1R", "green")], size=110, y=330, a=20.9, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=21.84, b=25.0, dur=2.9, pct=100),
       dict(k="end", a=25.05, b=DUR + 1, tf=26.0)]
CAM = [(0, 44, 4475, 11.5, 2.9, 0),
       (1.4, 45, 4478, 11.8, 3.0, 1.6),
       (5.12, 36, 4488, 21, 7.5, 1.0),
       (11.08, 47, 4500, 20, 8.0, 1.0),
       (16.6, 64, 4545, 13.5, 4.9, 1.0)]
SHAKE = [(9.9, 12), (14.2, 10), (20.9, 10)]
WHIP = [5.1, 11.06, 16.58, 21.82, 25.03]
GLOW = [(0, "gold"), (5.1, "red"), (11.06, "blue"), (16.58, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 6.5), ("ding", 9.9), ("ding", 12.9), ("ding", 14.2), ("ding", 20.8), ("ding", 20.9)]
