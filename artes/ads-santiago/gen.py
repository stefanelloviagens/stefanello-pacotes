import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','neve','gen.py')).read().split("P=[")[0]
exec(src)
PRICE='''<div style="margin-top:28px;display:flex;align-items:center;gap:24px;background:#5B4CF5;border-radius:26px;padding:22px 30px;box-shadow:0 10px 40px rgba(91,76,245,.45)">
<div><div style="font:800 21px Inter;letter-spacing:1px">A PARTIR DE · NO PIX</div><div style="font:900 68px/1 Archivo"><sup style="font-size:30px;vertical-align:top;margin-right:6px">R$</sup>14.495</div></div>
<div style="font:800 24px Inter;opacity:.75">OU</div><div style="font:800 28px/1.2 Inter">10x sem juros<b style="display:block;font:900 42px Archivo">R$ 1.552</b></div></div>
<div style="margin-top:16px;font:700 23px Inter;opacity:.92">📅 18/07, 26/07 ou 01/08 · 2 pessoas · outras datas de junho a setembro</div>'''
os.chdir(os.path.dirname(os.path.abspath(__file__)))
fb='<div class="pill">❄️ Temporada de neve 2027</div><h1>Neve em Santiago com <span>voo direto</span> de POA</h1><p class="lead">6 ou 7 noites + Parque Farellones + Ski Day no Valle Nevado + city tour e transfers</p>'+PRICE
open('feed.html','w').write(page(39436814,fb,None,HS=84,BOT=90))
st='<div class="pill">❄️ Temporada de neve 2027</div><h1>Neve em Santiago com <span>voo direto</span> de POA</h1>'+it('⛄','Parque Farellones')+it('⛷️','Ski Day no Valle Nevado')+it('🏙️','City tour e transfers inclusos')+PRICE
open('story.html','w').write(page(38347828,st,None,W=1080,H=1920,BOT=330,HS=100).replace('top:56px','top:140px'))
cards=[
 (39436814,'<div class="pill">❄️ Temporada de neve 2027</div><h1>Neve em Santiago: <span>escolhe a tua data</span> 👉</h1><p class="lead">Voo direto de POA + Farellones + Ski Day no Valle Nevado + city tour + transfers</p>'),
 (30097424,'<div class="pill">Férias de julho</div><h1>18 a 25 de <span>julho</span></h1><p class="lead">7 noites · LATAM direto · Farellones + Ski Day + city tour</p><div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:#5B4CF5;border-radius:24px;padding:20px 28px"><div><div style="font:800 20px Inter;letter-spacing:1px">NO PIX · 2 PESSOAS</div><div style="font:900 62px/1 Archivo"><sup style="font-size:28px;vertical-align:top;margin-right:6px">R$</sup>15.130</div></div><div style="font:800 22px Inter;opacity:.75">OU</div><div style="font:800 26px/1.2 Inter">10x sem juros<b style="display:block;font:900 40px Archivo">R$ 1.619</b></div></div>'),
 (37309391,'<div class="pill">6 noites</div><h1>26/07 a <span>1º de agosto</span></h1><p class="lead">Sky Airline direto · Farellones + Ski Day + city tour</p><div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:#5B4CF5;border-radius:24px;padding:20px 28px"><div><div style="font:800 20px Inter;letter-spacing:1px">NO PIX · 2 PESSOAS</div><div style="font:900 62px/1 Archivo"><sup style="font-size:28px;vertical-align:top;margin-right:6px">R$</sup>14.495</div></div><div style="font:800 22px Inter;opacity:.75">OU</div><div style="font:800 26px/1.2 Inter">10x sem juros<b style="display:block;font:900 40px Archivo">R$ 1.552</b></div></div>'),
 (38347828,'<div class="pill">7 noites</div><h1>1º a 8 de <span>agosto</span></h1><p class="lead">LATAM direto · Farellones + Ski Day + city tour</p><div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:#5B4CF5;border-radius:24px;padding:20px 28px"><div><div style="font:800 20px Inter;letter-spacing:1px">NO PIX · 2 PESSOAS</div><div style="font:900 62px/1 Archivo"><sup style="font-size:28px;vertical-align:top;margin-right:6px">R$</sup>14.913</div></div><div style="font:800 22px Inter;opacity:.75">OU</div><div style="font:800 26px/1.2 Inter">10x sem juros<b style="display:block;font:900 40px Archivo">R$ 1.595</b></div></div>'),
 (33606787,'<div class="pill">Sob medida</div><h1>Outra data? <span>Junho a setembro</span></h1><p class="lead">Me diz o mês e quantas pessoas que eu monto a tua viagem de neve</p><div class="btn">Toca em Saiba mais 👆</div>'),
]
for i,(f,b) in enumerate(cards,1):
    open(f'car{i}.html','w').write(page(f,b,None,W=1080,H=1080,BOT=80,HS=74))
