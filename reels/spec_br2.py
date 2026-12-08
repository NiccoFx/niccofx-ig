# "Where your gold order really goes" v2 — reference documentary look (photoreal scenes, light MT5 UI, paper docs, selection-box captions). CTA TRADING.
import json, os
from kz_data import D as KD
DUR = 78.3
MUSIC_VOL = 0.14
MUSIC = '/home/user/niccofx-ig/reels/w_br/music.mp3'
PLAIN_BG = (10, 10, 11)
FOOT = "Education only · Not financial advice"
BGD = os.environ.get("BGDIR", "/home/user/bg")
BG = lambda i: f"{BGD}/bg{i}.png"
WORDS = json.load(open(__file__.replace("spec_br2.py", "br_words.json")))
ws = []
for t, w in WORDS:
    if w == "%" and ws: ws[-1] = (ws[-1][0], ws[-1][1] + "%"); continue
    ws.append((t, w))
groups, cur = [], []
for t, w in ws:
    cur.append((t, w))
    if len(cur) >= 3 or w[-1] in ".,?!": groups.append(cur); cur = []
if cur: groups.append(cur)
CAPS = dict(k="caps2", groups=groups, y=230, size=60, a=0, b=75.9)
BID, ASK = "2836.4", "2836.8"
EL = []
# ---------- background scenes (drawn first) ----------
EL += [dict(k="bgimg", path=BG(0), a=4.02, b=7.86, z0=1.0, z1=1.12, dark=0.25),
       dict(k="bgimg", path=BG(1), a=21.4, b=22.94, z0=1.05, z1=1.12, dark=0.2),
       dict(k="bgimg", path=BG(2), a=22.96, b=26.18, z0=1.0, z1=1.08, dark=0.1),
       dict(k="bgimg", path=BG(4), a=46.24, b=49.0, z0=1.0, z1=1.18, dark=0.25),
       dict(k="bgimg", path=BG(3), a=66.08, b=70.25, z0=1.0, z1=1.1, dark=0.3)]
# 0-4 chart window + order window, click Buy
EL += [dict(k="mtchart", y=520, data=KD[40:80], a=0.0, b=4.0, title="XAUUSD, M15 · Gold vs US Dollar", rev=0.6),
       dict(k="mt5", x=640, y=1080, scale=0.9, bid=BID, ask=ASK, tc=0.6, a=0.3, b=4.0)]
# 4-7.9 server corridor + floating order window
EL += [dict(k="mt5", x=540, y=1000, scale=0.62, bid=BID, ask=ASK, a=4.05, b=7.86, label="Buy 0.10 XAUUSD")]
# 7.9-12.95 CFTC
EL += [dict(k="doc", y=600, w=940, fs=46, head="Customer Advisory: Eight Things You Should Know Before Trading Forex", ht=10.14,
            lines=[[("You are not trading in an open market,", False)], [("you are trading only against your", False)],
                   [("dealer. ", False), ("When you buy, your dealer is", True)], [("the seller", True), ("; when you sell, your", False)], [("dealer is the buyer.", False)]],
            src="CFTC Customer Advisory, 2022 · cftc.gov", a=7.9, b=12.95)]
# 12.95-17.3 CPI release + click
EL += [dict(k="doc", y=560, w=940, fs=40, head="Economic Calendar · USD", ht=13.9,
            lines=[[("08:30   USD   ", False), ("CPI m/m", True), ("   Actual  ·  Forecast", False)]], a=13.0, b=17.3),
       dict(k="mt5", x=540, y=1150, scale=0.95, bid=BID, ask=ASK, tc=15.64, a=13.3, b=17.3)]
# 17.3-21.4 server pipeline
EL += [dict(k="mt5", x=540, y=820, scale=0.7, bid=BID, ask=ASK, a=17.3, b=21.38, label="your order"),
       dict(k="srv", y=1180, stages=[("Started", 18.0), ("Placed", 19.18), ("Filled", 20.66)], a=17.6, b=21.38),
       dict(k="src", text="Order states as shown in MetaTrader 5 help", y=1400, a=17.6, b=21.38)]
# 21.4-22.96 exchange hall + small window
EL += [dict(k="mt5", x=640, y=1320, scale=0.42, bid=BID, ask=ASK, a=21.45, b=22.94)]
# 22.96-26.2 desks network
NET = [(330, 640, "bank"), (760, 560, "dealer"), (820, 980, "bank"), (300, 1140, "dealer"), (600, 1400, "bank")]
for i, (x, y, lab) in enumerate(NET):
    EL.append(dict(k="stag", text=lab, x=x, y=y - 70, a=23.2 + i * 0.2, b=26.18, style="dark", size=24))
for (a_, b_) in [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4), (0, 2)]:
    EL.append(dict(k="sline", x1=NET[a_][0], y1=NET[a_][1], x2=NET[b_][0], y2=NET[b_][1], col="white", alpha=0.55, dash=False, w=2, a=23.6, b=26.18))
EL += [dict(k="doc", y=1560, w=940, fs=34, head=None, ht=24.0, lines=[[("Spot gold trades ", False), ("over the counter (OTC)", True)]], a=24.0, b=26.18)]
# 26.2-34.8 chart: price you saw vs fill
EL += [dict(k="mtchart", y=520, h=900, data=KD[60:92], a=26.2, b=34.78, title="XAUUSD, M15 · REAL CHART", rev=0.8,
            lines=[dict(t=29.56, p=2838.0, label="price you saw", col=(40, 110, 235), up=False), dict(t=30.36, p=2841.0, label="your fill (illustrative)", col=(214, 64, 64))]),
       dict(k="stag", text="slippage", x=540, y=1520, a=33.34, b=34.78, style="solid", col="white", size=46)]
# 34.8-40.1 choice: bank or keep
EL += [dict(k="photo", path=BG(3), x=70, y=480, w=440, h=520, a=36.7, b=40.08, label="pass it to a bank"),
       dict(k="photo", path=BG(5), x=570, y=480, w=440, h=520, a=38.28, b=40.08, label="keep it"),
       dict(k="mt5", x=540, y=1380, scale=0.7, bid=BID, ask=ASK, a=34.85, b=40.08)]
# 40.1-46.2 FINRA
EL += [dict(k="doc", y=620, w=940, fs=46, head="FINRA Regulatory Notice 08-66", ht=44.62,
            lines=[[("Most retail trading occurs online", False)], [("through electronic platforms provided", False)], [("by the dealer, who acts as ", False), ("counterparty", True)],
                   [("... the dealer has a ", False), ("conflict of interest", True)], [("in the transaction.", False)]],
            src="FINRA Regulatory Notice 08-66 · finra.org", a=40.1, b=46.2)]
# 46.2-51.7 passed on (road) + last look
EL += [dict(k="mt5", x=540, y=1350, y2=880, scale=0.6, s2=0.22, bid=BID, ask=ASK, a=46.25, b=49.0),
       dict(k="doc", y=600, w=940, fs=42, head="FX Global Code · Principle 17", ht=49.6,
            lines=[[("Last look is a practice ... whereby a", False)], [("Market Participant receiving a trade", False)], [("request has a final opportunity to", False)], [("accept or reject", True), (" the request", False)], [("against its quoted price.", False)]],
            src="FX Global Code, Principle 17 · globalfxc.org", a=49.0, b=51.72)]
# 51.7-59.5 ESMA warning
EL += [dict(k="doc", y=640, w=960, fs=58, head="ESMA Decision (EU) 2018/796 · Annex II", ht=54.38,
            lines=[[("Between ", False), ("74-89 %", True), (" of retail", False)], [("investor accounts ", False), ("lose money", True)], [("when trading CFDs.", False)]],
            src="ESMA Decision (EU) 2018/796, Official Journal of the EU", a=51.74, b=59.46)]
# 59.5-66.05 check your policy
EL += [dict(k="doc", y=560, w=940, fs=44, head="Order Execution Policy  (illustrative example)", ht=63.76, hc=(255, 224, 80),
            lines=[[("Search:  ", False), ("counterparty", True)], [("Search:  ", False), ("principal", True)], [("", False)],
                   [("\"The Company acts as ", False), ("principal", True), (" to", False)], [("your trades.\"", False)]],
            src="Find this in your own broker's documents", a=59.5, b=66.05)]
# 70.3-75.9 book promo
EL += [dict(k="bgimg", path=f"{BGD}/book.png", a=70.28, b=75.92, z0=1.0, z1=1.1, dark=0.15),
       dict(k="stag", text='Comment "TRADING"', x=540, y=1540, a=73.96, b=75.92, style="solid", col="white", size=48),
       dict(k="src", text="The Ultimate Complete Trading A to Z", y=1640, size=30, a=72.38, b=75.92),
       dict(k="end", a=75.95, b=DUR + 1, tf=77.0)]
EL.append(CAPS)
CAM = [(0, 50, 2838, 20, 20, 0)]
SHAKE = []
WHIP = []
SFX = [("whoosh", t) for t in (4.02, 7.9, 12.98, 17.3, 21.4, 22.96, 26.2, 34.82, 40.1, 46.24, 49.0, 51.74, 59.48, 66.08, 70.3, 75.95)] + \
      [("click", 0.6), ("click", 15.64), ("ding", 10.14), ("ding", 20.66), ("ding", 33.34), ("ding", 44.62), ("ding", 54.38), ("ding", 63.76), ("money", 73.96)]
