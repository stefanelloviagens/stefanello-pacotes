import os
PX=lambda i: f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=1600&h=2400&fit=crop"
STAR='<svg viewBox="0 0 100 100"><path d="M50 0C50 27.6 72.4 50 100 50 72.4 50 50 72.4 50 100 50 72.4 27.6 50 0 50 27.6 50 50 27.6 50 0Z"/></svg>'
CSS='''*{margin:0;padding:0;box-sizing:border-box}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:Inter,sans-serif;color:#fff;position:relative;background:#0f0c33}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,10,40,.55) 0%%,rgba(12,10,40,.1) 28%%,rgba(12,10,40,.35) 48%%,rgba(12,10,40,.9) 72%%,rgba(12,10,40,.97) 100%%)}
.top{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;font:800 30px Archivo}
.top .b{display:flex;gap:14px;align-items:center}.top svg{width:38px;height:38px;fill:#fff}
.cnt{font:700 26px Inter;opacity:.85}
.ct{position:absolute;left:64px;right:64px;bottom:%(BOT)dpx}
.pill{display:inline-block;background:#5B4CF5;color:#fff;font:800 24px Inter;letter-spacing:1.5px;padding:12px 22px;border-radius:999px;text-transform:uppercase}
h1{font:900 %(HS)dpx/1.0 Archivo;margin-top:22px}h1 span{color:#B7ADFF}
.lead{font:600 32px/1.35 Inter;margin-top:20px;opacity:.95}
.it{display:flex;gap:20px;align-items:center;margin-top:24px;font:600 31px/1.3 Inter}
.ic{flex:none;width:66px;height:66px;border-radius:50%%;background:#5B4CF5;display:grid;place-items:center;font-size:32px}
.bens{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:34px}
.ben{text-align:center;font:700 24px/1.25 Inter}.ben .ic{margin:0 auto 12px}
.btn{display:inline-block;margin-top:34px;background:#fff;color:#2a2380;font:800 32px Inter;padding:22px 40px;border-radius:999px}
.ln{position:absolute;left:64px;right:64px;bottom:44px;height:6px;border-radius:6px;background:#5B4CF5}
'''
HEAD='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Inter:wght@600;700;800&display=swap" rel="stylesheet"><style>'
def page(foto,body,n=None,W=1080,H=1350,BOT=110,HS=88,pos='center'):
    cnt=f'<span class="cnt">{n}/6</span>' if n else ''
    return HEAD+(CSS%dict(W=W,H=H,BOT=BOT,HS=HS))+f'</style></head><body><div class="bg" style="background-image:url({PX(foto)});background-position:{pos}"></div><div class="sh"></div><div class="top"><div class="b">{STAR}Stefanello Viagens</div>{cnt}</div><div class="ct">{body}</div><div class="ln"></div></body></html>'
def it(ic,t): return f'<div class="it"><div class="ic">{ic}</div><div>{t}</div></div>'
P=[
 (39436878, '<div class="pill">Salva esse post</div><h1>Neve em 2027: <span>quando ir e pra onde</span></h1><div class="bens"><div class="ben"><div class="ic">📅</div>Melhor época</div><div class="ben"><div class="ic">🏔️</div>Santiago ou Bariloche</div><div class="ben"><div class="ic">✈️</div>Saindo de POA</div></div>'),
 (38347828, '<div class="pill">Quando ir</div><h1>Neve é de <span>junho a setembro</span></h1>'+it('❄️','A temporada nos Andes costuma ir de junho a setembro, conforme o clima do ano')+it('⛷️','No Chile, a melhor neve costuma ser de meados de julho a meados de setembro')+it('🌡️','Junho ainda depende das primeiras nevadas')),
 (39436814, '<div class="pill">Opção 1</div><h1>Santiago + <span>Valle Nevado</span></h1>'+it('🏔️','Valle Nevado fica a cerca de 60 km de Santiago: dá pra ir e voltar no mesmo dia')+it('🍷','Combina neve com vinícolas e a cidade')+it('✈️','Voo direto saindo de Porto Alegre')),
 (35237656, '<div class="pill">Opção 2</div><h1>Bariloche e o <span>Cerro Catedral</span></h1>'+it('⛷️','O maior centro de esqui da América do Sul')+it('🏞️','Lagos, montanhas e a cidade com cara de vilarejo')+it('🍫','Chocolate, fondue e passeios mesmo pra quem não esquia')),
 (29423321, '<div class="pill">Fica a dica</div><h1>Julho <span>enche primeiro</span></h1>'+it('🎒','Julho é férias escolares: voos e hotéis esgotam antes')+it('📆','Agosto e setembro costumam ser mais tranquilos')+it('✅','Quem fecha antes escolhe voo, hotel e paga com calma')),
 (6699201, '<h1>Já sabe com quem <span>vai ver neve?</span></h1><p class="lead">Manda esse post pra pessoa que vai contigo 👇</p><div class="btn">Compartilha com quem vai junto ❄️</div>'),
]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for i,(f,b) in enumerate(P,1):
    open(f'c{i}.html','w').write(page(f,b,i,pos='center 30%' if i==6 else 'center'))
story='<div class="pill">Enquete</div><h1>Neve em 2027: <span>Santiago ou Bariloche?</span></h1><p class="lead">Vota aqui em cima 👆</p>'
s=page(39437003,story,None,W=1080,H=1920,BOT=260,HS=104).replace('top:56px','top:120px')
s=s.replace('<div class="sh"></div>','<div class="sh" style="background:linear-gradient(180deg,rgba(12,10,40,.6) 0%,rgba(12,10,40,.05) 30%,rgba(12,10,40,.05) 50%,rgba(12,10,40,.92) 75%,rgba(12,10,40,.97) 100%)"></div>')
open('story.html','w').write(s)
