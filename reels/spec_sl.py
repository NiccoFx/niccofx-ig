# Stop loss placement short (~27.6s). Real gold 1H Oct 5-6 2026 (PAXG). CTA TRADING.
from sl_data import D as _D
D = _D[:66]
DUR = 27.6
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_sl/music.mp3'
EL = []
BE = 21.8
LOW = 4132.5
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 41: a, g = 0.05 + i * 0.022, 0.2
    elif i == 42: a, g = 12.3, 0.6
    else: a, g = 14.6 + (i - 43) * 0.05, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=g))
EL += [dict(k="title", sub="WHY DOES YOUR", parts=[("STOP ", "red"), ("GET HIT?", "white")], size=92, y=330, a=0.0, b=4.7),
       dict(k="stag", text="REAL CHART · GOLD 1H · OCT 6, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.6, b=4.7)]
EL += [dict(k="step", n="01", sub="WHERE EVERYONE PUTS THEIR STOP", col="red", a=4.8, b=5.7)]
EL += [dict(k="ring", i=20, p=4136.5, col="gold", r=20, a=7.8, b=9.75),
       dict(k="ring", i=31, p=4132.5, col="gold", r=20, a=8.1, b=9.75),
       dict(k="hl", p=LOW, i1=18, i2=65, col="gold", alpha=0.9, a=8.0, b=17.0),
       dict(k="wtag", text="OBVIOUS LOW", style="solid", col="gold", size=22, i=25, p=LOW, dy=-34, a=8.2, b=17.0),
       dict(k="hl", p=4128, i1=18, i2=65, col="red", alpha=0.8, a=8.6, b=17.0),
       dict(k="wtag", text="EVERYONE'S STOP", style="outline", col="red", size=22, i=25, p=4128, dy=30, a=8.7, b=9.75),
       dict(k="stag", text="RIGHT BELOW THE OBVIOUS LOW", style="solid", col="red", size=34, x=540, y=1560, a=7.8, b=9.75)]
EL += [dict(k="step", n="02", sub="BIG PLAYERS KNOW IT", col="blue", a=9.8, b=10.7)]
EL += [dict(k="ring", i=42, p=4116.4, col="red", r=24, a=12.8, b=15.85),
       dict(k="wtag", text="STOPS TAKEN", style="solid", col="red", size=22, i=42, p=4116.4, dy=56, a=13.6, b=15.85),
       dict(k="warrow", i1=43, p1=4128, i2=56, p2=4172, col="green", a=14.7, b=15.85),
       dict(k="stag", text="THEN IT FLIES", style="solid", col="green", size=42, x=540, y=1560, a=14.6, b=15.85)]
EL += [dict(k="step", n="03", sub="STOP BELOW THE WHOLE ZONE", col="green", a=15.88, b=16.75)]
EL += [dict(k="zone", p1=4112, p2=4140, i1=18, i2=65, col="green", fill=0.12, a=16.9, b=BE),
       dict(k="wtag", text="BAD SL · 4,128", style="solid", col="red", size=22, i=50, p=4128, dy=-26, a=17.0, b=BE),
       dict(k="hl", p=4108, i1=18, i2=65, col="green", alpha=0.95, dash=False, a=17.6, b=BE),
       dict(k="wtag", text="GOOD SL · 4,108", style="solid", col="green", size=22, i=50, p=4108, dy=30, a=17.7, b=BE),
       dict(k="stag", text="WIDER STOP = SMALLER LOT", style="solid", col="gold", size=38, x=540, y=1560, a=19.95, b=BE)]
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=21.84, b=24.95, dur=2.9, pct=100),
       dict(k="end", a=25.0, b=DUR + 1, tf=26.0)]
CAM = [(0, 33, 4152, 15, 8.5, 0),
       (1.6, 33, 4152, 15.3, 8.7, 1.6),
       (4.8, 28, 4145, 20, 11, 1.0),
       (9.8, 42, 4142, 20, 10, 1.0),
       (15.88, 42, 4138, 17, 10, 1.0)]
SHAKE = [(12.8, 12), (14.7, 10)]
WHIP = [4.78, 9.78, 15.86, 21.82, 24.98]
GLOW = [(0, "red"), (4.78, "red"), (9.78, "blue"), (15.86, "green")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 7.8), ("ding", 8.1), ("ding", 12.8), ("ding", 17.6), ("ding", 19.95), ("money", 14.7)]
