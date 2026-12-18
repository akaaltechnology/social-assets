import json, sys
from playwright.sync_api import sync_playwright
from PIL import Image
posts = json.load(open(sys.argv[1]))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, data in posts.items():
        pg = b.new_page(viewport={'width':1080,'height':1350})
        pg.add_init_script('window.POST=' + json.dumps(data))
        pg.goto('file:///home/claude/post1/template.html'); pg.wait_for_timeout(300)
        pg.screenshot(path=name + '.png'); pg.close()
        Image.open(name + '.png').convert('RGB').save(name + '.jpg', quality=92)
    b.close()
