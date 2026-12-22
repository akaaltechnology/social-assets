"""python3 render.py [still,times] : no argument renders reel.mp4. Needs voice.wav from voice.py beside it."""
import json,sys,os,pathlib,subprocess,tempfile
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).parent.resolve();T=json.load(open(H/'timed.json'));FPS=30
def run(a):
    ts,d=a
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920})
        g.goto((H/'index.html').as_uri())
        for i,t in ts:
            g.evaluate('([t,T])=>draw(t,T)',[t,T]);g.screenshot(path=f'{d}/{i:05d}.jpg',type='jpeg',quality=92)
        b.close()
if __name__=='__main__':
    if len(sys.argv)>1:
        os.makedirs('/tmp/stills',exist_ok=True);run(([(i,float(t)) for i,t in enumerate(sys.argv[1].split(','))],'/tmp/stills'));sys.exit()
    n=int(T['total']*FPS);d=tempfile.mkdtemp();f=[(i,i/FPS) for i in range(n)];k=os.cpu_count() or 4
    with Pool(k) as q:q.map(run,[(f[j*n//k:(j+1)*n//k],d) for j in range(k)])
    ring="sine=f=440:d=1.1[a];sine=f=480:d=1.1[b];[a][b]amix=2,volume=0.10,afade=t=out:st=1:d=0.1"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{d}/%05d.jpg','-i',str(H/'voice.wav'),'-filter_complex',ring+'[r];[1:a]volume=1.5[v];[v][r]amix=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5,aresample=48000[o]','-map','0:v','-map','[o]','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest','reel.mp4'],check=True)
