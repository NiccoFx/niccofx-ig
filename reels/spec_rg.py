# YouTube long-form 16:9 "How to Read a Gold Chart in 3 Minutes" (~2:30). Real PAXG data. NO music, SFX only.
from kz_data import D as M15
from trend_data import D as D1
W, H = 1920, 1080
CY = 600
DUR = 150.0
MUSIC = None
MUSIC_VOL = 0.0
BRAND_XY = (130, 56)
EL = []
O = 300  # 15m candles live at world index O+i
DIM = lambda a, b: dict(k="sbox", x1=0, y1=0, x2=W, y2=H, col="dark", fill=0.9, a=a, b=b, g=0.01)
def C(i, row, a, b, g=0.2): o, h, l, c = row; return dict(k="c", i=i, o=o, h=h, l=l, c=c, a=a, b=b, g=g)
ST = lambda text, x, y, a, b, col="gold", style="solid", size=30: dict(k="stag", text=text, x=x, y=y, a=a, b=b, col=col, style=style, size=size)
WT = lambda text, i, p, a, b, col="gold", style="solid", size=22, **kw: dict(k="wtag", text=text, i=i, p=p, a=a, b=b, col=col, style=style, size=size, **kw)

# ---------- HOOK 0-17.3 ----------
HB = 17.3
EL += [C(O + i, r, 0.05 + i * 0.015, HB) for i, r in enumerate(M15)]
EL += [dict(k="title", sub="XAUUSD  ·  SMART MONEY", parts=[("HOW TO READ ", "white"), ("A GOLD CHART", "gold")], size=76, y=200, a=0.0, b=8.0),
       ST("REAL CHART · GOLD 15M · FEB 4, 2025", W / 2, 950, 0.5, 9.4, col="white", style="outline", size=26),
       dict(k="title", sub="EVERY CHART ANSWERS", parts=[("3 ", "gold"), ("QUESTIONS", "white")], size=80, y=200, a=8.1, b=HB),
       ST("1 · WHICH WAY?", 470, 950, 9.52, HB, col="gold", size=32),
       ST("2 · WHERE'S THE TRAP?", 960, 950, 10.3, HB, col="blue", size=32),
       ST("3 · WHERE DO I GET IN?", 1460, 950, 11.5, HB, col="green", size=32)]

# ---------- Q1 TREND (daily) 17.3-47.1 ----------
EL += [DIM(17.28, 19.86), dict(k="step", n="01", label="QUESTION 1", sub="WHICH WAY?", col="gold", y=380, a=17.28, b=19.86)]
DB = 50.0
EL += [C(i, r, 19.9 + i * 0.03, DB) for i, r in enumerate(D1)]
EL += [ST("REAL CHART · GOLD 1D · JAN–APR 2025", W / 2, 950, 20.2, 47.0, col="white", style="outline", size=26),
       WT("LOW", 0, 2630, 22.56, 47.0, col="blue", dy=34),
       dict(k="warrow", i1=0, p1=2630, i2=17, p2=2730, col="blue", a=23.2, b=47.0),
       WT("HIGHER LOW", 17, 2730, 23.44, 47.0, col="blue", dy=34),
       WT("HIGH", 28, 2950, 24.2, 47.0, col="gold", dy=-34),
       dict(k="warrow", i1=28, p1=2950, i2=38, p2=3000, col="gold", a=24.9, b=47.0),
       WT("HIGHER HIGH", 38, 3000, 25.12, 47.0, col="gold", dy=-34)]
for j, (lab, i, p) in enumerate([("HL", 41, 2821), ("HH", 53, 3163), ("HL", 67, 2988), ("HH", 78, 3523)]):
    EL.append(WT(lab, i, p, 28.66 + j * 0.4, 47.0, col="gold" if lab == "HH" else "blue", dy=-34 if lab == "HH" else 34))
EL += [dict(k="ring", i=17, p=2730, col="blue", r=26, a=31.66, b=33.3),
       WT("2,730", 17, 2730, 31.7, 33.3, col="blue", style="outline", size=24, dx=95),
       dict(k="ring", i=78, p=3523, col="gold", r=26, a=34.02, b=36.0),
       WT("3,523", 78, 3523, 34.05, 36.0, col="gold", style="outline", size=24, dx=-100),
       ST("HIGHER LOWS = ONLY BUYS", W / 2, 200, 37.64, 43.4, col="green", size=40),
       dict(k="hl", p=2988, i1=67, i2=84, col="red", alpha=0.95, dash=False, a=41.12, b=47.0),
       WT("LAST HIGHER LOW · 2,988", 84, 2988, 41.3, 47.0, col="red", style="outline", size=22, anchor="r", dy=34),
       ST("BREAKS = TREND OVER", 1500, 820, 42.1, 47.0, col="red", style="outline", size=30),
       ST("EVERY DROP = A CHANCE TO BUY", W / 2, 200, 43.54, 47.0, col="green", size=40)]

# ---------- Q2 TRAP (15m) 47.1-84.2 ----------
EL += [DIM(47.08, 48.3), dict(k="step", n="02", label="QUESTION 2", sub="WHERE'S THE TRAP?", col="blue", y=380, a=47.08, b=48.3)]
EL += [dict(k="ring", i=23, p=2833, col="gold", r=60, a=48.4, b=49.86), WT("FEB 4", 23, 2860, 48.45, 49.86, col="gold", size=26, dy=-60)]
MB_ = 139.84
for i, r in enumerate(M15):
    if i <= 54: a, g = 50.0 + i * 0.02, 0.2
    elif i == 55: a, g = 70.6, 0.7
    elif i == 56: a, g = 90.02, 0.7
    elif i == 57: a, g = 92.9, 0.3
    elif i == 58: a, g = 104.82, 0.3
    elif i == 59: a, g = 105.44, 0.3
    else: a, g = 116.2 + (i - 60) * 0.08, 0.2
    EL.append(C(O + i, r, a, MB_, g))
TABS = ["ASIA", "LONDON", "NEW YORK"]
EL += [dict(k="tabs", items=TABS, keys=[(53.68, 0), (68.4, 1), (117.42, 2)], x=W / 2, y=100, a=50.0, b=122.6),
       ST("REAL CHART · GOLD 15M · FEB 4, 2025", W / 2, 950, 51.42, 59.8, col="white", style="outline", size=26),
       dict(k="zone", p1=2821, p2=2838, i1=O + 27.5, i2=O + 43.5, col="gold", fill=0.12, a=53.7, b=MB_),
       WT("ASIA RANGE", O + 35.5, 2838, 53.9, 84.2, col="gold", dy=-30),
       WT("2,821", O + 27.5, 2821, 55.82, 84.2, col="gold", style="dark", anchor="r", dx=-12),
       WT("2,838", O + 27.5, 2838, 57.64, 84.2, col="gold", style="dark", anchor="r", dx=-12),
       dict(k="hl", p=2821, i1=O + 27.5, i2=O + 62, col="gold", alpha=0.95, a=59.9, b=MB_)]
EL += [WT("SL", O + 31 + j * 4, 2816, 62.24 + j * 0.25, 70.6, col="red", size=20) for j in range(4)]
EL += [ST("STOPS UNDER THE LOW = LIQUIDITY", W / 2, 950, 65.1, 70.5, col="gold", size=32),
       dict(k="zone", p1=2808, p2=2853, i1=O + 51.5, i2=O + 63.5, col="blue", fill=0.06, a=68.4, b=MB_),
       WT("LONDON", O + 57.5, 2853, 68.45, 122.6, col="blue", size=20, dy=-22),
       dict(k="ring", i=O + 55, p=2812, col="red", r=26, a=70.94, b=84.2),
       WT("2,812", O + 55, 2812, 71.0, 84.2, col="red", style="outline", size=24, dy=50),
       ST("STOPS HIT", 560, 950, 72.92, 77.7, col="red", style="outline", size=32),
       ST("SELLERS JUMP IN", 960, 950, 73.94, 77.7, col="red", style="outline", size=32),
       ST("CRASHING?", 1360, 950, 76.52, 77.7, col="red", style="outline", size=32),
       dict(k="title", sub="IN AN UPTREND", parts=[("IT'S A ", "white"), ("TRAP", "red")], size=80, y=245, a=77.82, b=83.0),
       dict(k="title", sub="A SWEEP OF AN OBVIOUS LOW", parts=[("IT'S ", "white"), ("FUEL", "green")], size=80, y=245, a=83.06, b=84.2)]

# ---------- Q3 ENTRY 84.2-122.7 ----------
EL += [DIM(84.24, 85.62), dict(k="step", n="03", label="QUESTION 3", sub="WHERE DO I GET IN?", col="green", y=380, a=84.24, b=85.62)]
EL += [ST("AFTER THE SWEEP: A STRONG MOVE UP", W / 2, 950, 88.28, 95.6, col="green", size=32),
       dict(k="warrow", i1=O + 57.6, p1=2814, i2=O + 57.6, p2=2831, col="green", a=90.94, b=95.6),
       WT("2,814", O + 56, 2814, 90.94, 95.6, col="white", style="dark", dy=40),
       WT("2,831", O + 56, 2831, 92.72, 95.6, col="white", style="dark", dy=-40),
       dict(k="zone", p1=2821, p2=2826, i1=O + 55, i2=O + 66, col="blue", fill=0.3, a=95.74, b=MB_),
       WT("2,821", O + 66, 2821, 97.14, 107.7, col="blue", style="dark", anchor="l", dx=14),
       WT("2,826", O + 66, 2826, 98.9, 107.7, col="blue", style="dark", anchor="l", dx=14),
       ST("FAIR VALUE GAP", W / 2, 950, 101.36, 107.7, col="blue", size=36),
       ST("PRICE OFTEN COMES BACK TO FILL IT", W / 2, 200, 102.6, 107.7, col="white", style="outline", size=30),
       dict(k="ring", i=O + 58, p=2826, col="gold", r=24, a=106.14, b=109.5),
       dict(k="pos", i1=O + 58, i2=O + 88, entry=2826, sl=2811, tp=2851, a=109.56, b=MB_),
       WT("ENTRY 2,826", O + 58, 2826, 109.56, 122.6, col="white", style="solid", size=22, anchor="r", dx=-14),
       WT("SL 2,811", O + 58, 2811, 112.18, 122.6, col="red", style="solid", size=22, anchor="r", dx=-14),
       ST("RISK: $15", W / 2, 950, 113.86, 117.3, col="red", style="outline", size=34),
       dict(k="zone", p1=2808, p2=2853, i1=O + 73.5, i2=O + 85.5, col="green", fill=0.06, a=117.42, b=MB_),
       WT("NEW YORK", O + 79.5, 2853, 117.45, 122.6, col="green", size=20, dy=-22),
       dict(k="ring", i=O + 83, p=2851, col="green", r=26, a=118.68, b=122.6),
       WT("TP 2,851", O + 88, 2851, 118.7, 122.6, col="green", style="solid", size=22, anchor="l", dx=14),
       dict(k="title", sub="ONE REAL EXAMPLE", parts=[("+1.6R", "green")], size=110, y=250, a=120.94, b=122.6)]

# ---------- RECAP 122.7-139.8 ----------
EL += [DIM(122.68, 139.84),
       dict(k="check", y=210, a=122.7, b=139.84, items=[
           ("1D", "gold", "TREND", "Higher lows = only buys", 124.36),
           ("15M", "blue", "TRAP", "Wait for a sweep of an obvious low", 127.08),
           ("15M", "green", "ENTRY", "Retest of the gap · stop below the sweep", 130.8)]),
       dict(k="title", parts=[("TREND", "gold"), ("  ·  TRAP", "blue"), ("  ·  ENTRY", "green")], size=64, y=900, a=134.46, b=137.0),
       dict(k="title", parts=[("ONE MISSING? ", "white"), ("WAIT.", "red")], size=64, y=900, a=137.1, b=139.84)]

# ---------- CTA + END ----------
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line="LINK IN THE DESCRIPTION", y=250, a=139.86, b=145.95, dur=4.5, pct=100),
       dict(k="end", y=380, a=146.0, b=DUR + 1, tf=147.4, btn="SUBSCRIBE", btn2="SUBSCRIBED")]

CAM = [(0, O + 45.5, 2831, 17, 11, 0),
       (1.5, O + 45.5, 2831, 18.5, 12, 15.0),
       (19.86, 40.5, 3075, 21, 0.72, 0.01),
       (22.0, 40.5, 3075, 21.5, 0.74, 24.0),
       (48.3, 23, 2833, 70, 4.0, 1.3),
       (49.86, O + 45.5, 2833, 19, 12, 0.01),
       (51.0, O + 45.5, 2833, 19.5, 12.2, 17.0),
       (68.4, O + 44, 2833, 21, 12.6, 2.0),
       (85.62, O + 62, 2831, 30, 15.5, 0.01),
       (86.0, O + 62, 2831, 31, 16, 22.0),
       (115.76, O + 45.5, 2833, 19, 12, 1.4)]
SHAKE = [(70.94, 14), (77.82, 10), (120.94, 10)]
WHIP = [17.26, 19.86, 47.06, 49.86, 84.24, 85.62, 122.68, 139.84, 145.98]
GLOW = [(0, "gold"), (47.06, "blue"), (84.24, "green"), (122.68, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("ding", t) for t in (9.52, 10.3, 11.5, 23.44, 25.12, 31.66, 34.02, 70.94, 77.82, 101.36, 109.56, 118.68, 124.36, 127.08, 130.8)] + [("money", 120.94), ("money", 141.3)]
