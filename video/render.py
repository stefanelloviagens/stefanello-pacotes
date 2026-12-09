# Monta reel 1080x1920 a partir de clipes do Pexels com transições (ffmpeg xfade) e textos (PNG via Playwright).
import json, subprocess, sys, os, urllib.request
cfg=json.load(open(sys.argv[1])); W,H,FPS=1080,1920,30
os.makedirs('/tmp/rv',exist_ok=True)
def run(c): print(' '.join(c)); subprocess.run(c,check=True)
# 1) baixa e normaliza cada clipe
parts=[]
for i,c in enumerate(cfg['clipes']):
    raw=f'/tmp/rv/raw{i}.mp4'; out=f'/tmp/rv/c{i}.mp4'
    req=urllib.request.Request(c['url'],headers={'User-Agent':'Mozilla/5.0'})
    open(raw,'wb').write(urllib.request.urlopen(req,timeout=120).read())
    vf=f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p,eq=saturation=1.12:contrast=1.04"
    run(['ffmpeg','-y','-ss',str(c['ini']),'-i',raw,'-t',str(c['dur']),'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','18',out])
    parts.append(out)
# 2) encadeia com xfade
T=cfg['transicao']; inputs=[]; 
for p in parts: inputs+=['-i',p]
f=[]; prev='0:v'; acc=cfg['clipes'][0]['dur']
for i in range(1,len(parts)):
    tr=cfg['clipes'][i-1]['tr'] or 'fade'
    off=acc-T; lab=f'v{i}'
    f.append(f"[{prev}][{i}:v]xfade=transition={tr}:duration={T}:offset={off:.3f}[{lab}]")
    prev=lab; acc=off+cfg['clipes'][i]['dur']
total=acc
# 3) textos
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':W,'height':H})
    pg.goto('file://'+os.path.abspath(os.path.join(os.path.dirname(sys.argv[1]),'textos.html')),wait_until='networkidle')
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(1500)
    for t in cfg['textos']:
        pg.evaluate(f"document.querySelectorAll('.c').forEach(x=>x.classList.toggle('on',x.id=='{t['html']}'))")
        pg.screenshot(path=f"/tmp/rv/{t['html']}.png",omit_background=True)
    b.close()
n=len(parts)
for j,t in enumerate(cfg['textos']):
    inputs+=['-loop','1','-i',f"/tmp/rv/{t['html']}.png"]
    fim=min(t['fim'],total); lab=f'o{j}'
    f.append(f"[{n+j}:v]format=rgba,fade=t=in:st={t['ini']}:d=0.35:alpha=1,fade=t=out:st={max(fim-0.35,t['ini']+0.4):.2f}:d=0.35:alpha=1[p{j}]")
    f.append(f"[{prev}][p{j}]overlay=0:0:enable='between(t,{t['ini']},{fim:.2f})'[{lab}]"); prev=lab
f.append(f"[{prev}]fade=t=out:st={total-0.6:.2f}:d=0.6,format=yuv420p[vout]")
run(['ffmpeg','-y']+inputs+['-filter_complex',';'.join(f),'-map','[vout]','-t',f'{total:.2f}','-r',str(FPS),'-c:v','libx264','-preset','slow','-crf','20','-movflags','+faststart',cfg['saida']])
print('duracao',total)
