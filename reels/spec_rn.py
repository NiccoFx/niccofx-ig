# Round numbers short (~26.2s). Real gold 1H Jul 20-24 2026 (PAXG). CTA SMA.
from rn_data import D
DUR = 26.2
MUSIC_VOL = 0.2
MUSIC = '/home/user/niccofx-ig/reels/w_rn/music.mp3'
EL = []
BE = 20.3
def C(i, o, h, l, c, a, b, g=0.2): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
for i, (o, h, l, c) in enumerate(D):
    EL.append(C(i, o, h, l, c, 0.05 + i * 0.018, BE))
EL += [dict(k="title", sub="GOLD LOVES", parts=[("ROUND ", "gold"), ("NUMBERS", "white")], size=92, y=330, a=0.0, b=3.62),
       dict(k="stag", text="REAL CHART · GOLD 1H · JUL 20–23, 2026", style="outline", col="white", size=24, x=540, y=1560, a=1.6, b=3.62)]
EL += [dict(k="step", n="01", sub="MARK EVERY $50 LEVEL", col="gold", a=3.68, b=4.6)]
for j, lv in enumerate([4000, 4050, 4100, 4150]):
    t = 5.0 + j * 0.35
    EL += [dict(k="hl", p=lv, i1=0, i2=94, col="gold", alpha=0.85, a=t, b=BE),
           dict(k="wtag", text=f"{lv // 1000},{lv % 1000:03d}", style="solid", col="gold", size=22, i=94, p=lv, dx=6, anchor="l", a=t, b=BE)]
EL += [dict(k="step", n="02", sub="WATCH THE REACTION", col="blue", a=7.28, b=8.2)]
EL += [dict(k="ring", i=56, p=4158.1, col="red", r=22, a=10.48, b=13.0),
       dict(k="wtag", text="STALLS", style="solid", col="red", size=22, i=56, p=4158.1, dy=-40, a=10.5, b=13.0),
       dict(k="ring", i=63, p=4097.7, col="blue", r=22, a=11.44, b=13.0),
       dict(k="wtag", text="WICKS", style="solid", col="blue", size=22, i=63, p=4097.7, dy=46, a=11.46, b=13.0),
       dict(k="ring", i=16, p=3999.2, col="green", r=22, a=12.0, b=13.0),
       dict(k="wtag", text="TURNS", style="solid", col="green", size=22, i=16, p=3999.2, dy=46, a=12.02, b=13.0),
       dict(k="stag", text="IT STALLS · IT WICKS · IT TURNS", style="solid", col="blue", size=34, x=540, y=1560, a=10.4, b=13.0)]
EL += [dict(k="step", n="03", sub="WAIT FOR THE REJECTION", col="green", a=13.0, b=13.88)]
EL += [dict(k="stag", text="DON'T GUESS THE TOP", style="outline", col="red", size=36, x=540, y=1560, a=13.92, b=15.4),
       dict(k="ring", i=7, p=3998.1, col="green", r=22, a=15.8, b=BE),
       dict(k="wtag", text="REJECTION AT 4,000", style="solid", col="green", size=22, i=7, p=3998.1, dy=50, a=15.85, b=17.3),
       dict(k="pos", i1=7, i2=49, entry=4006.8, sl=3994, tp=4100, a=17.4, b=BE),
       dict(k="wtag", text="ENTRY 4,007", style="solid", col="white", size=22, i=7, p=4006.8, dx=-14, anchor="r", a=17.5, b=BE),
       dict(k="wtag", text="SL 3,994 · BEYOND THE WICK", style="solid", col="red", size=22, i=7, p=3994, dx=-14, dy=24, anchor="r", a=18.6, b=BE),
       dict(k="ring", i=49, p=4100, col="green", r=22, a=19.3, b=BE),
       dict(k="title", sub="TARGET: NEXT ROUND NUMBER", parts=[("+7.3R", "green")], size=110, y=330, a=19.4, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=20.32, b=23.6, dur=3.0, pct=100),
       dict(k="end", a=23.65, b=DUR + 1, tf=24.6)]
CAM = [(0, 47, 4078, 10.4, 4.7, 0),
       (1.6, 47, 4078, 10.6, 4.8, 1.6),
       (3.68, 45, 4078, 9.8, 4.6, 1.0),
       (13.0, 26, 4050, 15, 5.4, 1.0)]
SHAKE = [(10.48, 8), (11.44, 8), (12.0, 8), (19.3, 10)]
WHIP = [3.66, 7.26, 12.98, 20.3, 23.63]
GLOW = [(0, "gold"), (7.26, "blue"), (12.98, "green")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", 0.45), ("ding", 5.0), ("ding", 5.35), ("ding", 5.7), ("ding", 6.05), ("ding", 10.48), ("ding", 11.44), ("ding", 12.0), ("ding", 15.8), ("money", 19.4)]
