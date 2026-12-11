import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','neve'))
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','neve','gen.py')).read().split("P=[")[0]
exec(src)
PRICE='''<div style="margin-top:30px;display:flex;align-items:center;gap:24px;background:#5B4CF5;border-radius:26px;padding:24px 30px;box-shadow:0 10px 40px rgba(91,76,245,.45)">
<div><div style="font:800 21px Inter;letter-spacing:1px">NO PIX</div><div style="font:900 70px/1 Archivo"><sup style="font-size:30px;vertical-align:top;margin-right:6px">R$</sup>14.799</div></div>
<div style="font:800 24px Inter;opacity:.75">OU</div><div style="font:800 28px/1.2 Inter">10x sem juros<b style="display:block;font:900 42px Archivo">R$ 1.576</b></div></div>
<div style="margin-top:16px;font:700 23px Inter;opacity:.9">28/08 a 04/09 · 2 pessoas · outras datas sob consulta</div>'''
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# feed B
fb='<div class="pill">Patagônia completa · saindo de POA</div><h1>Glaciar, neve e o <span>Fim do Mundo</span> numa viagem só</h1><p class="lead">Buenos Aires + El Calafate + Ushuaia em 8 dias, com voos internos, hotéis, transfers e passeios</p>'+PRICE
open('feed.html','w').write(page(26988244,fb,None,HS=80,BOT=90))
# story 1080x1920 (zonas seguras)
st='<div class="pill">Patagônia completa</div><h1>Buenos Aires + <span>El Calafate + Ushuaia</span></h1>'+it('🧊','Dia inteiro no Glaciar Perito Moreno')+it('🌲','Parque Nacional Tierra del Fuego')+it('✈️','Aerolíneas saindo de Porto Alegre, com voos internos')+PRICE
s=page(31822185,st,None,W=1080,H=1920,BOT=330,HS=96).replace('top:56px','top:140px')
open('story.html','w').write(s)
# carrossel 1080x1080
cards=[
 (33534660,'<div class="pill">1 · Buenos Aires</div><h1>Tango, Caminito e <span>Plaza de Mayo</span></h1><p class="lead">2 noites perto do centro histórico, com city tour</p>'),
 (26988244,'<div class="pill">2 · El Calafate</div><h1>De frente pro <span>Perito Moreno</span></h1><p class="lead">2 noites e um dia inteiro nas passarelas do glaciar</p>'),
 (39485112,'<div class="pill">3 · Ushuaia</div><h1>A cidade do <span>Fim do Mundo</span></h1><p class="lead">2 noites e passeio ao Parque Nacional Tierra del Fuego</p>'),
 (31822185,'<h1>Tudo isso <span>em 8 dias</span></h1>'+PRICE),
]
for i,(f,b) in enumerate(cards,1):
    open(f'car{i}.html','w').write(page(f,b,None,W=1080,H=1080,BOT=80,HS=74))
