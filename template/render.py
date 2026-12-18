import json, sys, os, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
posts = json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, data in posts.items():
        pg = b.new_page(viewport={'width':1080,'height':1350})
        pg.add_init_script('window.POST=' + json.dumps(data))
        pg.goto(pathlib.Path(__file__).with_name('template.html').resolve().as_uri()); pg.wait_for_timeout(300)
        out=sys.argv[2] if len(sys.argv)>2 else '.'; os.makedirs(out,exist_ok=True); pg.screenshot(path=os.path.join(out,name + '.png')); pg.close()
        Image.open(os.path.join(out,name + '.png')).convert('RGB').save(os.path.join(out,name + '.jpg'), quality=92); os.remove(os.path.join(out,name + '.png'))
    b.close()
