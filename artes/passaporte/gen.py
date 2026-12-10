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
    cnt=f'<span class="cnt">{n}/5</span>' if n else ''
    return HEAD+(CSS%dict(W=W,H=H,BOT=BOT,HS=HS))+f'</style></head><body><div class="bg" style="background-image:url({PX(foto)});background-position:{pos}"></div><div class="sh"></div><div class="top"><div class="b">{STAR}Stefanello Viagens</div>{cnt}</div><div class="ct">{body}</div><div class="ln"></div></body></html>'
def it(ic,t): return f'<div class="it"><div class="ic">{ic}</div><div>{t}</div></div>'
P=[
 (30782813,'<div class="pill">Novidade no passaporte</div><h1>Pedido de passaporte <span>agora no gov.br</span></h1><p class="lead">O formulário de solicitação mudou e ficou mais fácil e seguro. Arrasta pro lado que a gente te explica 👉</p>'),
 (7821283,'<div class="pill">Mais facilidade</div><h1>Formulário <span>mais simples</span></h1>'+it('🧭','Navegação mais simples, passo a passo')+it('♿','Recursos de acessibilidade')+it('💻','Funciona em todos os navegadores, no computador ou no celular')),
 (4173211,'<div class="pill">Atenção</div><h1>Confere o <span>nível da tua conta</span></h1>'+it('🥉','A conta gov.br precisa ser nível bronze ou superior pra pedir o passaporte')+it('👧','A exigência vale também pras crianças')+it('✅','Confere antes, no app gov.br, pra não travar na hora do pedido')),
 (37669288,'<div style="display:inline-block;background:#fff;border-radius:28px;overflow:hidden;text-align:center;width:220px;margin-bottom:28px;box-shadow:0 20px 50px rgba(0,0,0,.4)"><div style="background:#5B4CF5;color:#fff;font:800 34px Inter;padding:14px 0;letter-spacing:3px">DEZ</div><div style="color:#0f0c33;font:900 120px/1.1 Archivo;padding:6px 0 14px">14</div></div><br><div class="pill">Anota a data</div><h1>A partir de <span>14 de dezembro</span></h1>'+it('🆕','O novo formulário fica disponível e integrado ao gov.br')+it('✈️','Vai viajar pra fora em 2027? Deixa o passaporte em dia com antecedência')+'<p class="lead" style="font-size:24px;opacity:.75;margin-top:26px">Fonte: Polícia Federal</p>'),
 (37669246,'<h1>Conhece alguém que <span>vai tirar passaporte?</span></h1><p class="lead">Manda esse post pra essa pessoa não ser pega de surpresa 👇</p><div class="btn">Compartilha com quem vai viajar ✈️</div>'),
]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for i,(f,b) in enumerate(P,1):
    open(f'c{i}.html','w').write(page(f,b,i,HS=84))
