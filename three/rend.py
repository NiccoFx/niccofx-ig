import sys, os
from playwright.sync_api import sync_playwright
scene, dur, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
ts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.on("console", lambda m: print("console:", m.text))
    pg.goto(f"file://{os.getcwd()}/scene.html?s={scene}"); pg.wait_for_function("window.ready === true"); pg.wait_for_timeout(500)
    frames = ts if ts else [i / 30 for i in range(int(dur * 30))]
    for i, t in enumerate(frames):
        pg.evaluate(f"window.renderAt({t})")
        pg.locator("canvas").screenshot(path=f"{out}/f_{i+1:04d}.jpg", type="jpeg", quality=88)
    b.close()
