# Yesterday's High/Low sweep short (~27.2s). Real gold 1H Jul 13-15 2026 (PAXG). CTA SMA.
from pd_data import D
DUR = 27.2
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_pd/music.mp3'
EL = []
BE = 21.3
PDH = max(d[1] for d in D[15:39]); PDL = min(d[2] for d in D[15:39])
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    if i <= 38: a, g = 0.05 + i * 0.022, 0.2
    elif i == 39: a, g = 13.2, 0.6
    else: a, g = 18.6 + (i - 40) * 0.06, 0.2
    EL.append(C(i, o, h, l, c, a, BE, g=g))
EL += [dict(k="title", sub="THE 2 MOST IMPORTANT", parts=[("LINES ", "white"), ("ON GOLD", "gold")], size=84, y=330, a=0.0, b=3.2),
       dict(k="title", sub="MARK THESE EVERY MORNING", parts=[("PDH ", "red"), ("& ", "white"), ("PDL", "green")], size=96, y=330, a=3.28, b=5.6),
       dict(k="stag", text="REAL CHART · GOLD 1H · JUL 14, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.4, b=5.6),
       dict(k="hl", p=PDH, i1=15, i2=79, col="red", alpha=0.95, a=3.5, b=BE),
       dict(k="wtag", text="YESTERDAY'S HIGH", style="solid", col="red", size=22, i=16, p=PDH, dy=-30, anchor="l", a=3.55, b=BE),
       dict(k="hl", p=PDL, i1=15, i2=79, col="green", alpha=0.95, a=4.3, b=BE),
       dict(k="wtag", text="YESTERDAY'S LOW", style="solid", col="green", size=22, i=16, p=PDL, dy=30, anchor="l", a=4.35, b=13.0)]
EL += [dict(k="step", n="01", sub="MARK THEM BEFORE THE OPEN", col="gold", a=5.64, b=6.55)]
EL += [dict(k="zone", p1=PDL, p2=PDH, i1=15, i2=38.5, col="gold", fill=0.07, a=6.7, b=BE),
       dict(k="wtag", text="YESTERDAY", style="outline", col="gold", size=22, i=27, p=PDH, dy=-70, a=6.8, b=11.3),
       dict(k="wtag", text="BUY STOPS ABOVE", style="outline", col="red", size=22, i=50, p=PDH, dy=-34, a=9.3, b=11.3),
       dict(k="wtag", text="SELL STOPS BELOW", style="outline", col="green", size=22, i=50, p=PDL, dy=34, a=10.1, b=11.3)]
EL += [dict(k="step", n="02", sub="WAIT FOR THE SWEEP", col="red", a=11.4, b=12.3)]
EL += [dict(k="ring", i=39, p=3983.5, col="red", r=24, a=13.6, b=17.0),
       dict(k="wtag", text="LOW SWEPT", style="solid", col="red", size=22, i=39, p=3983.5, dy=56, a=13.7, b=17.0),
       dict(k="stag", text="THAT'S THE TRAP", style="solid", col="red", size=42, x=540, y=1560, a=14.5, b=15.7)]
EL += [dict(k="step", n="03", sub="TRADE BACK INSIDE", col="green", a=15.72, b=16.6)]
EL += [dict(k="ring", i=39, p=4003.4, col="green", r=20, a=17.1, b=18.6),
       dict(k="wtag", text="CLOSED BACK INSIDE", style="solid", col="green", size=22, i=39, p=4003.4, dx=30, anchor="l", a=17.15, b=18.6),
       dict(k="pos", i1=39, i2=79, entry=4003.4, sl=3980, tp=PDH, a=18.5, b=BE),
       dict(k="wtag", text="ENTRY 4,003", style="solid", col="white", size=22, i=39, p=4003.4, dx=-14, anchor="r", a=18.6, b=BE),
       dict(k="wtag", text="SL 3,980 · BEYOND THE WICK", style="solid", col="red", size=22, i=39, p=3980, dx=-14, dy=24, anchor="r", a=19.9, b=BE),
       dict(k="ring", i=51, p=PDH, col="green", r=22, a=20.6, b=BE),
       dict(k="title", sub="TARGET: YESTERDAY'S HIGH", parts=[("+3.6R", "green")], size=110, y=330, a=20.7, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=21.36, b=24.6, dur=3.0, pct=100),
       dict(k="end", a=24.65, b=DUR + 1, tf=25.6)]
CAM = [(0, 24, 4040, 12, 6.0, 0),
       (1.4, 25, 4040, 12.3, 6.1, 1.6),
       (5.64, 30, 4040, 14, 6.2, 1.0),
       (11.4, 33, 4030, 17, 7.0, 1.0),
       (15.72, 45, 4040, 12.5, 6.0, 1.0)]
SHAKE = [(13.6, 12), (20.6, 10)]
WHIP = [5.62, 11.38, 15.7, 21.34, 24.63]
GLOW = [(0, "gold"), (5.62, "gold"), (11.38, "red"), (15.7, "green")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 3.5), ("ding", 4.3), ("ding", 13.6), ("ding", 17.1), ("ding", 20.6), ("money", 20.7)]
