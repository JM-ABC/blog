import sys, pathlib
from playwright.sync_api import sync_playwright
d=pathlib.Path(sys.argv[1]).resolve()
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':1080,'height':1080},device_scale_factor=1)
    for n in ['C']:
        pg.goto((d/f'thumb-{n}.html').as_uri()); pg.wait_for_timeout(1500)
        pg.screenshot(path=str(d.parent/f'thumbnail-{n}.png'))
    b.close()
