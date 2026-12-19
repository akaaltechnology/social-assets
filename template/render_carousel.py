"""Render a carousel: python3 template/render_carousel.py slides.json out/ -> out/slide-01.jpg ..."""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
slides=json.load(open(sys.argv[1])); out=pathlib.Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
src=pathlib.Path(__file__).with_name('carousel.html').resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for i,s in enumerate(slides,1):
        s['i']=i; pg=b.new_page(viewport={'width':1080,'height':1350})
        pg.add_init_script('window.SLIDE='+json.dumps(s)+';window.TOTAL='+str(len(slides)))
        pg.goto(src); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out/f'slide-{i:02d}.jpg'),type='jpeg',quality=92); pg.close()
    b.close()
