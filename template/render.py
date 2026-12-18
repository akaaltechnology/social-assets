import json, sys, os, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
posts = json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    jobs = [(n, d, 'post', 1350) for n, d in posts.items()] + [(n + '-story', d, 'story', 1920) for n, d in posts.items()]
    for name, data, fmt, h in jobs:
        pg = b.new_page(viewport={'width':1080,'height':h})
        pg.add_init_script('window.POST=' + json.dumps(data) + ';window.FORMAT=' + json.dumps(fmt))
        pg.goto(pathlib.Path(__file__).with_name('template.html').resolve().as_uri()); pg.wait_for_timeout(300)
        out=sys.argv[2] if len(sys.argv)>2 else '.'; os.makedirs(out,exist_ok=True); pg.screenshot(path=os.path.join(out,name + '.png')); pg.close()
        Image.open(os.path.join(out,name + '.png')).convert('RGB').save(os.path.join(out,name + '.jpg'), quality=92); os.remove(os.path.join(out,name + '.png'))
    b.close()
