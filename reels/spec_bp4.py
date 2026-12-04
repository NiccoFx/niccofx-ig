# Blueprint #4: Discount entry (range -> 50% line -> buy in discount at OB). CTA TRADING
DUR = 28.6
MUSIC_VOL = 0.22
MUSIC = '/home/user/niccofx-ig/reels/w_bp4/music.mp3'
EL = []

def C(i, o, h, l, c, a, b, g=0.22): return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)

# ---- hook: RANGE | 50% | ENTRY ----
HB = 6.14
def SC(x, yo, yc, yh, yl, a, w=18, g=0.2): return dict(k="sc", x=x, yo=yo, yc=yc, yh=yh, yl=yl, a=a, b=HB, w=w, g=g)
EL += [dict(k="title", sub="GOLD ENTRY BLUEPRINT", parts=[("DISCOUNT ", "white"), ("ENTRY", "gold")], size=80, y=420, a=0.0, b=HB),
       dict(k="sline", x1=360, y1=520, x2=360, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="sline", x1=720, y1=520, x2=720, y2=1420, col="white", alpha=0.25, a=0.0, b=HB),
       dict(k="stag", text="RANGE", style="solid", col="gold", size=28, x=180, y=570, a=0.05, b=HB),
       dict(k="stag", text="50%", style="solid", col="blue", size=28, x=540, y=570, a=1.4, b=HB),
       dict(k="stag", text="ENTRY", style="solid", col="green", size=28, x=900, y=570, a=2.6, b=HB)]
# panel 1: swing low -> swing high
EL += [dict(k="sbox", x1=70, y1=790, x2=330, y2=1160, col="gold", fill=0.07, a=0.9, b=HB)]
P1 = [(95, 1120, 1140, 1100, 1160), (125, 1140, 1080, 1070, 1150), (155, 1080, 1010, 1000, 1090), (185, 1010, 1030, 990, 1045),
      (215, 1030, 950, 940, 1040), (245, 950, 880, 870, 960), (275, 880, 900, 860, 915), (305, 900, 810, 790, 910)]
EL += [SC(x, yo, yc, yh, yl, 0.15 + j * 0.08) for j, (x, yo, yc, yh, yl) in enumerate(P1)]
EL += [dict(k="stag", text="HIGH", style="dark", size=16, x=105, y=768, a=1.0, b=HB),
       dict(k="stag", text="LOW", style="dark", size=16, x=100, y=1182, a=1.0, b=HB),
       dict(k="stag", text="DRAW", style="outline", col="gold", size=20, x=180, y=1370, a=1.1, b=HB)]
# panel 2: premium / discount
EL += [dict(k="sbox", x1=390, y1=790, x2=690, y2=975, col="red", fill=0.14, a=1.6, b=HB),
       dict(k="sbox", x1=390, y1=975, x2=690, y2=1160, col="green", fill=0.14, a=1.9, b=HB),
       dict(k="sline", x1=390, y1=975, x2=690, y2=975, col="white", alpha=0.9, a=1.5, b=HB),
       dict(k="stag", text="PREMIUM", style="outline", col="red", size=20, x=540, y=880, a=1.7, b=HB),
       dict(k="stag", text="50%", style="solid", col="blue", size=18, x=540, y=975, a=1.55, b=HB),
       dict(k="stag", text="DISCOUNT", style="outline", col="green", size=20, x=540, y=1070, a=2.0, b=HB),
       dict(k="stag", text="SPLIT", style="outline", col="blue", size=20, x=540, y=1370, a=2.1, b=HB)]
# panel 3: buy in discount at OB
EL += [dict(k="sbox", x1=840, y1=800, x2=1050, y2=1080, col="green", fill=0.16, g=0.5, a=3.3, b=HB),
       dict(k="sbox", x1=840, y1=1080, x2=1050, y2=1140, col="red", fill=0.2, a=3.3, b=HB)]
P3 = [(770, 880, 950, 870, 965), (800, 950, 1020, 940, 1035), (830, 1020, 1080, 1010, 1110)]
RUN = [(860, 1080, 1030, 1020, 1090), (890, 1030, 1050, 1015, 1060), (920, 1050, 980, 970, 1060), (950, 980, 920, 910, 990),
       (980, 920, 940, 905, 950), (1010, 940, 860, 850, 950), (1040, 860, 810, 800, 870)]
EL += [SC(x, yo, yc, yh, yl, 2.65 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(P3)]
EL += [SC(x, yo, yc, yh, yl, 3.5 + j * 0.12) for j, (x, yo, yc, yh, yl) in enumerate(RUN)]
EL += [dict(k="stag", text="SL", style="solid", col="red", size=14, x=1030, y=1160, a=3.35, b=HB),
       dict(k="stag", text="TP HIT", style="solid", col="green", size=18, x=990, y=775, a=4.4, b=HB),
       dict(k="stag", text="BUY LOW", style="outline", col="green", size=20, x=900, y=1370, a=4.4, b=HB),
       dict(k="stag", text="RANGE  >  50% LINE  >  BUY IN DISCOUNT", style="outline", col="white", size=23, x=540, y=1500, a=4.6, b=HB),
       dict(k="stag", text="✓ SAME SETUP, BETTER PRICE", style="outline", col="green", size=24, x=540, y=1590, a=5.0, b=HB)]

# ---- world chart ----
BE = 20.7
IMP = [(0, 98.0, 98.3, 97.0, 97.2), (1, 97.2, 97.5, 96.0, 96.2), (2, 96.2, 96.6, 95.3, 95.5), (3, 95.5, 96.0, 95.0, 95.8),
       (4, 95.8, 96.9, 95.6, 96.6), (5, 96.6, 96.8, 95.8, 96.0), (6, 96.0, 97.8, 95.9, 97.6), (7, 97.6, 99.4, 97.4, 99.2),
       (8, 99.2, 100.2, 98.8, 99.9), (9, 99.9, 101.8, 99.7, 101.6), (10, 101.6, 102.2, 100.9, 101.2), (11, 101.2, 103.6, 101.0, 103.4),
       (12, 103.4, 105.0, 103.2, 104.6)]
RET = [(13, 104.6, 104.8, 103.3, 103.5), (14, 103.5, 103.7, 102.0, 102.2), (15, 102.2, 102.6, 100.6, 100.9), (16, 100.9, 101.2, 99.2, 99.5),
       (17, 99.5, 99.8, 97.8, 98.1), (18, 98.1, 98.3, 96.3, 96.8)]
RALLY = [(19, 96.8, 98.6, 96.6, 98.4), (20, 98.4, 100.4, 98.2, 100.2), (21, 100.2, 102.4, 100.0, 102.1), (22, 102.1, 104.0, 101.8, 103.8)]
TABS = ["RANGE", "50%", "ENTRY"]

# step 01: draw the range
EL += [dict(k="step", n="01", sub="DRAW THE RANGE", col="gold", a=6.2, b=7.0)]
EL += [C(i, o, h, l, c, 7.05 + j * 0.11, BE) for j, (i, o, h, l, c) in enumerate(IMP)]
EL += [dict(k="tabs", items=TABS, keys=[(7.0, 0)], a=7.0, b=10.08),
       dict(k="ring", i=3, p=95.0, col="gold", r=22, a=8.5, b=10.0),
       dict(k="wtag", text="SWING LOW", style="outline", col="gold", size=22, i=3, p=95.0, dy=40, a=8.5, b=BE),
       dict(k="ring", i=12, p=105.0, col="gold", r=22, a=9.36, b=10.0),
       dict(k="wtag", text="SWING HIGH", style="outline", col="gold", size=22, i=12, p=105.0, dy=-40, a=9.36, b=BE),
       dict(k="hl", p=105.0, i1=2.5, i2=24, col="gold", alpha=0.8, a=9.4, b=BE),
       dict(k="hl", p=95.0, i1=2.5, i2=24, col="gold", alpha=0.8, a=9.4, b=BE)]

# step 02: 50% line
EL += [dict(k="step", n="02", sub="FIND THE 50% LINE", col="blue", a=10.12, b=10.9)]
EL += [dict(k="tabs", items=TABS, keys=[(10.95, 0), (11.2, 1)], a=10.95, b=15.52),
       dict(k="hl", p=100.0, i1=2.5, i2=24, col="white", alpha=0.95, a=11.7, b=BE),
       dict(k="wtag", text="50%", style="solid", col="blue", size=26, i=18, p=100.0, a=12.0, b=BE),
       dict(k="zone", p1=100.0, p2=105.0, i1=2.5, i2=24, col="red", fill=0.10, a=13.2, b=BE),
       dict(k="wtag", text="PREMIUM", style="outline", col="red", size=24, i=18, p=103.2, a=13.2, b=15.52),
       dict(k="zone", p1=95.0, p2=100.0, i1=2.5, i2=24, col="green", fill=0.10, a=14.56, b=BE),
       dict(k="wtag", text="DISCOUNT", style="outline", col="green", size=24, i=18, p=97.0, a=14.56, b=15.52)]

# step 03: buy in discount at OB
EL += [dict(k="step", n="03", sub="BUY IN DISCOUNT", col="green", a=15.56, b=16.35)]
EL += [C(i, o, h, l, c, 16.4 + j * 0.17, BE) for j, (i, o, h, l, c) in enumerate(RET)]
EL += [dict(k="tabs", items=TABS, keys=[(16.4, 1), (16.7, 2)], a=16.4, b=BE),
       dict(k="zone", p1=95.8, p2=96.8, i1=4.6, i2=18.6, col="gold", fill=0.22, a=18.2, b=BE),
       dict(k="wtag", text="ORDER BLOCK", style="solid", col="gold", size=22, i=10, p=96.3, a=18.2, b=19.0),
       dict(k="pos", i1=18.6, i2=23.5, entry=96.8, tp=104.8, sl=94.6, a=19.1, b=BE),
       dict(k="wtag", text="BUY ENTRY", style="outline", col="green", size=22, i=23.5, p=96.8, dx=12, anchor="l", a=19.15, b=BE),
       dict(k="wtag", text="SL · BELOW LOW", style="solid", col="red", size=20, i=23.5, p=94.6, dx=12, anchor="l", a=19.4, b=BE),
       dict(k="wtag", text="TP", style="outline", col="green", size=22, i=23.5, p=104.8, dx=12, anchor="l", a=20.2, b=BE)]
EL += [C(i, o, h, l, c, 19.6 + j * 0.2, BE) for j, (i, o, h, l, c) in enumerate(RALLY)]

# ---- recap / CTA / end ----
EL += [dict(k="title", sub="SAME SETUP", parts=[("BETTER ", "white"), ("PRICE", "gold")], size=70, y=560, a=20.76, b=23.52),
       dict(k="check", y=740, a=20.76, b=23.52, items=[("01", "gold", "RANGE", "Swing low to swing high", 20.76),
                                                         ("50%", "blue", "SPLIT IT", "Above premium, below discount", 21.3),
                                                         ("BUY", "green", "DISCOUNT + OB", "Stop below the low", 21.9)]),
       dict(k="stag", text="BIGGER REWARD", style="solid", col="green", size=34, x=540, y=1500, a=22.6, b=23.52),
       dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=23.56, b=26.35, dur=2.6, pct=100),
       dict(k="end", a=26.4, b=DUR + 1, tf=27.4)]

CAM = [(0, 7, 100, 50, 88, 0),
       (7.0, 7, 100, 50, 88, 0.01),
       (7.05, 7.5, 100, 46, 80, 1.4),
       (8.3, 4, 96.5, 64, 108, 0.4),
       (8.85, 8, 100, 46, 80, 0.5),
       (11.55, 10, 100, 54, 95, 0.5),
       (12.6, 11, 100, 44, 76, 1.0),
       (16.4, 13, 99.8, 42, 74, 1.0),
       (17.9, 10, 98.4, 48, 84, 0.6),
       (19.0, 15.5, 99.8, 38, 68, 1.2)]
SHAKE = [(12.0, 10), (18.2, 12), (20.0, 8)]
WHIP = [6.16, 10.08, 15.52, 20.72, 23.52, 26.38]
GLOW = [(0, "gold"), (10.08, "blue"), (15.52, "green"), (20.72, "gold")]
SFX = [("whoosh", t) for t in (6.16, 10.08, 15.52, 20.72, 23.52)] + [("ding", 12.0), ("ding", 18.2), ("ding", 20.0), ("money", 25.4)]

MODEL = ("N-MODEL", "DISCOUNT DIVE")
MODEL_END = 26.4
