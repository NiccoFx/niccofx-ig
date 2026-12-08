# "Where your gold order really goes" (~78s). Documentary style in NiccoFX neon design. CTA TRADING (book).
import json
from kz_data import D as KD
DUR = 78.3
MUSIC_VOL = 0.16
MUSIC = '/home/user/niccofx-ig/reels/w_br/music.mp3'
WORDS = json.load(open(__file__.replace("spec_br.py", "br_words.json")))
EL = []
ST = lambda text, x, y, a, b, col="gold", style="solid", size=30: dict(k="stag", text=text, x=x, y=y, a=a, b=b, col=col, style=style, size=size)
NODE = lambda text, x, y, a, b, col="gold", style="solid": ST(text, x, y, a, b, col, style, 34)
# ---- captions (groups of <=3 words, break on punctuation) ----
ws = []
for t, w in WORDS:
    if w == "%" and ws: ws[-1] = (ws[-1][0], ws[-1][1] + "%"); continue
    ws.append((t, w))
groups, cur = [], []
for t, w in ws:
    if t >= 70.25: break
    cur.append((t, w))
    if len(cur) >= 3 or w[-1] in ".,?!": groups.append(cur); cur = []
if cur: groups.append(cur)
CAPS = dict(k="caps", groups=groups, y=300, size=62, a=0, b=70.25)

# 0-5.5 hook: ticket -> market X -> broker
EL += [dict(k="ticket", y=640, bid="2,836.4", ask="2,836.8", tc=0.6, a=0.0, b=13.0 - 0.02 if False else 7.85),
       NODE("THE MARKET", 300, 1380, 1.2, 4.0, col="white", style="outline"),
       dict(k="dot", x1=540, y1=1140, x2=300, y2=1340, a=1.2, dur=1.6, col="white", b=4.0),
       dict(k="xmark", x=300, y=1380, r=60, a=3.22, b=4.0),
       NODE("YOUR BROKER", 760, 1380, 4.1, 7.85, col="gold"),
       dict(k="dot", x1=540, y1=1140, x2=760, y2=1340, a=4.1, dur=0.9, col="gold", b=7.85),
       ST("WHO IS SELLING TO YOU?", 540, 1560, 6.18, 7.85, col="red", style="outline", size=40)]
# 7.9-12.95 CFTC quote
EL += [dict(k="card", y=620, w=940, head="CFTC · CUSTOMER ADVISORY", col="blue", ht=11.1,
            lines=[[("You are trading only against", False)], [("your dealer. ", False), ("When you buy,", True)],
                   [("your dealer is the seller.", True)], [("When you sell, your dealer", False)], [("is the buyer.", False)]],
            src="cftc.gov · Eight Things You Should Know Before Trading Forex", a=7.9, b=12.95)]
# 13-21.4 CPI click -> broker server
EL += [ST("US CPI · JUST RELEASED", 540, 560, 13.9, 21.35, col="red", style="solid", size=34),
       dict(k="ticket", y=660, bid="2,836.4", ask="2,836.8", tc=15.64, a=14.2, b=17.3),
       NODE("YOU", 540, 640, 17.3, 21.35, col="white", style="outline"),
       dict(k="dot", x1=540, y1=690, x2=540, y2=1150, a=17.4, dur=2.4, col="gold", b=21.35),
       NODE("BROKER'S SERVER", 540, 1200, 20.02, 26.18, col="gold"),
       ST("NOT AN EXCHANGE", 540, 1560, 21.4, 22.9, col="red", style="outline", size=38)]
# 22.96-26.2 OTC network
NET = [("BANK", 260, 760), ("DEALER", 820, 760), ("BANK", 820, 1000), ("DEALER", 260, 1000)]
for j, (lab, x, y) in enumerate(NET):
    EL.append(NODE(lab, x, y, 23.6 + j * 0.25, 26.18, col="blue", style="outline"))
EL += [dict(k="sline", x1=260, y1=760, x2=820, y2=760, col="blue", a=24.3, b=26.18, alpha=0.7),
       dict(k="sline", x1=820, y1=760, x2=820, y2=1000, col="blue", a=24.5, b=26.18, alpha=0.7),
       dict(k="sline", x1=820, y1=1000, x2=260, y2=1000, col="blue", a=24.7, b=26.18, alpha=0.7),
       dict(k="sline", x1=260, y1=1000, x2=260, y2=760, col="blue", a=24.9, b=26.18, alpha=0.7),
       ST("OVER THE COUNTER · NO CENTRAL PRICE", 540, 1560, 23.88, 26.18, col="blue", style="outline", size=30)]
# 26.2-34.8 real chart + illustrative slippage (broker node shown at top)
O = 0
for i in range(60, 92):
    o, h, l, c_ = KD[i]
    EL.append(dict(k="c", i=i, o=o, h=h, l=l, c=c_, a=26.3 + (i - 60) * 0.04, b=34.78, g=0.2))
EL += [ST("REAL CHART · GOLD 15M", 540, 1680, 26.4, 34.78, col="white", style="outline", size=24),
       dict(k="hl", p=2838, i1=74, i2=92, col="white", alpha=1.0, dash=False, a=29.56, b=34.78),
       dict(k="wtag", text="PRICE YOU SAW", style="solid", col="white", size=28, i=74, p=2838, dy=34, anchor="l", a=29.56, b=34.78),
       dict(k="hl", p=2841, i1=74, i2=92, col="red", alpha=1.0, dash=False, a=30.36, b=34.78),
       dict(k="wtag", text="YOUR FILL (ILLUSTRATIVE)", style="solid", col="red", size=28, i=91, p=2841, dy=-34, anchor="r", a=30.36, b=34.78),
       ST("SLIPPAGE", 540, 1560, 33.34, 34.78, col="red", style="solid", size=48)]
# 34.8-40.1 the choice
EL += [NODE("BROKER", 540, 640, 34.82, 46.2, col="gold"),
       dict(k="dot", x1=540, y1=690, x2=260, y2=1060, a=36.7, dur=0.9, col="blue", b=40.08),
       NODE("PASS TO A BANK", 260, 1110, 37.0, 40.08, col="blue", style="outline"),
       dict(k="dot", x1=540, y1=690, x2=820, y2=1060, a=38.28, dur=0.9, col="red", b=40.08),
       NODE("KEEP IT", 820, 1110, 38.5, 40.08, col="red"),
       ST("THEY TAKE THE OTHER SIDE", 820, 1200, 39.2, 40.08, col="red", style="outline", size=24)]
# 40.1-46.2 loss = profit + FINRA
EL += [dict(k="title", parts=[("YOUR LOSS", "white")], size=96, y=800, a=41.18, b=43.1),
       dict(k="title", parts=[("= THEIR PROFIT", "red")], size=96, y=920, a=41.88, b=43.1),
       dict(k="card", y=820, w=940, head="FINRA · REGULATORY NOTICE 08-66", col="red", ht=44.62, hcol="red",
            lines=[[("The dealer acts as counterparty", False)], [("and establishes the price, which", False)],
                   [("means that the dealer has a", False)], [("conflict of interest", True), (".", False)]],
            src="finra.org · Regulatory Notice 08-66", a=43.14, b=46.2)]
# 46.2-51.7 last look
EL += [NODE("YOUR TRADE", 540, 640, 46.24, 51.7, col="gold"),
       dict(k="dot", x1=540, y1=690, x2=540, y2=1000, a=47.0, dur=1.0, col="gold", b=51.7),
       NODE("BANK", 540, 1050, 48.2, 51.7, col="blue"),
       ST("LAST LOOK", 540, 1200, 49.0, 51.7, col="blue", style="outline", size=44),
       ST("✓ ACCEPT", 330, 1380, 50.16, 51.7, col="green", style="solid", size=36),
       ST("REJECT", 750, 1380, 50.78, 51.7, col="red", style="solid", size=36),
       ST("FX GLOBAL CODE · PRINCIPLE 17", 540, 1560, 49.3, 51.7, col="white", style="outline", size=22)]
# 51.7-59.4 ESMA warning
EL += [dict(k="count", v0=0, v1=74, x=540, y=760, a=54.38, dur=0.6, size=170, col="red", b=59.45),
       dict(k="title", parts=[("TO", "white")], size=60, y=900, a=55.06, b=59.45),
       dict(k="count", v0=74, v1=89, x=540, y=1040, a=55.36, dur=0.6, size=170, col="red", b=59.45),
       dict(k="card", y=1200, w=940, head="ESMA · CFD RISK WARNING", col="red", ht=57.24, hcol="red",
            lines=[[("of retail investor accounts ", False), ("lose", True)], [("money", True), (" when trading CFDs.", False)]],
            src="ESMA Decision (EU) 2018/796", a=55.0, b=59.45)]
# 59.5-70.2 check yours
EL += [dict(k="card", y=620, w=940, head="YOUR BROKER · ORDER EXECUTION POLICY", col="gold", ht=63.76, fs=48,
            lines=[[("Search:  ", False), ("counterparty", True)], [("Search:  ", False), ("principal", True)]],
            src="Search your broker's own policy document", a=61.08, b=66.05),
       dict(k="title", parts=[("THE COMPANY YOU TRADE ", "white"), ("WITH", "green")], size=50, y=800, a=66.7, b=70.25),
       dict(k="title", parts=[("CAN BE THE ONE", "white")], size=56, y=920, a=67.78, b=70.25),
       dict(k="title", parts=[("YOU TRADE ", "white"), ("AGAINST", "red")], size=72, y=1050, a=68.9, b=70.25)]
# 70.3-78.3 CTA + end
EL += [dict(k="cta", top="TRADING A TO Z", big="BOOK", line='COMMENT "TRADING"', a=70.3, b=75.9, dur=5.4, pct=100),
       dict(k="end", a=75.95, b=DUR + 1, tf=77.0)]
EL.append(CAPS)
CAM = [(0, 76, 2838, 28, 34, 0)]
SHAKE = [(3.22, 10), (33.34, 12), (41.18, 10), (54.38, 12)]
WHIP = [7.86, 12.96, 26.2, 34.8, 46.22, 51.72, 59.47, 70.28, 75.93]
GLOW = [(0, "gold"), (7.86, "blue"), (12.96, "gold"), (26.2, "gold"), (34.8, "red"), (46.22, "blue"), (51.72, "red"), (59.47, "gold"), (70.28, "gold")]
SFX = [("whoosh", t) for t in WHIP] + [("click", 0.6), ("click", 15.64), ("ding", 3.22), ("ding", 11.1), ("ding", 20.02), ("ding", 33.34), ("ding", 44.62), ("ding", 50.16), ("ding", 54.38), ("ding", 55.36), ("ding", 63.76), ("money", 72.38)]
