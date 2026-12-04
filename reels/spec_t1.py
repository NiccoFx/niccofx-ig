# Trend is your friend (~30s). Real gold daily candles Jan-Apr 2025 (PAXG/USDT proxy). CTA SMA. classic blueprint style
from trend_data import D
DUR = 30.3
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_t1/music.mp3'
EL = []
def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
BE = 24.4
EL += [C(i, o, h, l, c, 0.05 + i * 0.026, BE) for i, (o, h, l, c) in enumerate(D)]
# hook
EL += [dict(k="title", sub="GOLD · DAILY · JAN–APR 2025", parts=[("STOP SHORTING ", "white"), ("THE UPTREND", "red")], size=56, y=330, a=0.0, b=2.95),
       dict(k="stag", text="REAL CHART", style="outline", col="gold", size=26, x=540, y=1560, a=0.6, b=2.95),
       dict(k="title", sub="HOW TO READ IT IN 3 STEPS", parts=[("THE TREND IS ", "white"), ("YOUR FRIEND", "green")], size=56, y=330, a=3.0, b=6.95)]
TABS = ["HH / HL", "PULLBACK", "THE END"]
# step 1
PIV = [("HL", 17, 2730.0), ("HH", 38, 3000.0), ("HL", 41, 2821.0), ("HH", 53, 3163.0), ("HL", 67, 2988.0), ("HH", 78, 3523.0)]
EL += [dict(k="step", n="01", sub="HIGHER HIGHS + HIGHER LOWS", col="gold", a=7.0, b=7.9)]
EL += [dict(k="tabs", items=TABS, keys=[(7.95, 0)], a=7.95, b=12.95)]
for j, (lab, i, p) in enumerate(PIV):
    t0 = 8.15 + j * 0.3 if lab == "HH" else 9.0 + j * 0.3
    t0 = [8.2, 8.3, 9.1, 8.6, 9.4, 8.9][j]
    col = "gold" if lab == "HH" else "blue"
    EL += [dict(k="ring", i=i, p=p, col=col, r=16, a=t0, b=BE),
           dict(k="wtag", text=lab, style="solid", col=col, size=22, i=i, p=p, dy=-32 if lab == "HH" else 32, a=t0, b=BE)]
EL += [dict(k="stag", text="BOTH RISING = TREND IS UP", style="solid", col="green", size=34, x=540, y=1560, a=11.4, b=12.95)]
# step 2
EL += [dict(k="step", n="02", sub="BUY THE PULLBACK", col="blue", a=13.0, b=13.9)]
EL += [dict(k="tabs", items=TABS, keys=[(13.95, 0), (14.2, 1)], a=13.95, b=18.65),
       dict(k="wtag", text="PULLBACK TO A HIGHER LOW", style="outline", col="blue", size=22, i=67, p=2988, dy=74, a=15.6, b=18.65),
       dict(k="pos", i1=67.6, i2=79.5, entry=3003, tp=3380, sl=2972, a=16.9, b=18.65),
       dict(k="wtag", text="BUY", style="solid", col="green", size=24, i=79.5, p=3003, dx=10, anchor="l", a=16.95, b=18.65),
       dict(k="stag", text="NOT AT THE TOP", style="solid", col="red", size=38, x=540, y=1600, a=17.45, b=18.65)]
# step 3
EL += [dict(k="step", n="03", sub="WHEN DOES IT END?", col="red", a=18.7, b=19.55)]
EL += [dict(k="tabs", items=TABS, keys=[(19.6, 1), (19.85, 2)], a=19.6, b=BE),
       dict(k="hl", p=2988, i1=67, i2=84, col="red", alpha=0.95, a=20.0, b=BE),
       dict(k="wtag", text="LAST HIGHER LOW", style="dark", size=22, i=74, p=2988, dy=34, a=20.05, b=BE),
       dict(k="stag", text="BREAKS = TREND OVER", style="solid", col="red", size=36, x=540, y=1480, a=21.68, b=BE),
       dict(k="stag", text="UNTIL THEN: ONLY BUYS", style="solid", col="green", size=36, x=540, y=1580, a=22.4, b=BE)]
EL += [dict(k="cta", top="FREE GOLD PLAYBOOK", big="PDF", line='COMMENT "SMA"', a=24.45, b=27.95, dur=3.3, pct=100),
       dict(k="end", a=28.0, b=DUR + 1, tf=29.0)]
CAM = [(0, 41, 3075, 12, 0.95, 0),
       (2.9, 41, 3075, 12.4, 0.98, 4.0),
       (7.95, 41, 3075, 12, 0.95, 0.6),
       (13.95, 72, 3255, 32, 1.75, 1.0),
       (19.6, 52, 3110, 15.5, 1.15, 1.0)]
SHAKE = [(11.4, 8), (16.9, 10), (21.68, 12)]
WHIP = [2.95, 6.97, 12.97, 18.67, 24.42, 27.97]
GLOW = [(0, "red"), (2.95, "green"), (6.97, "gold"), (12.97, "blue"), (18.67, "red"), (24.42, "gold")]
SFX = [("whoosh", t) for t in (2.95, 6.97, 12.97, 18.67, 24.42)] + [("ding", 8.2), ("ding", 11.4), ("ding", 16.9), ("ding", 21.68), ("money", 26.9)]
