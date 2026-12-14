import os
F='../../fotos/'
STAR='<svg viewBox="0 0 100 100"><path d="M50 0C50 27.6 72.4 50 100 50 72.4 50 50 72.4 50 100 50 72.4 27.6 50 0 50 27.6 50 50 27.6 50 0Z"/></svg>'
CSS='''*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;position:relative;background:radial-gradient(120% 80% at 80% 0%,#2a2380 0%,#0f0c33 60%)}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.blur{filter:blur(28px) brightness(.45);transform:scale(1.15)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,10,40,.55) 0%,rgba(12,10,40,.05) 25%,rgba(12,10,40,.35) 46%,rgba(12,10,40,.92) 66%,rgba(12,10,40,.98) 100%)}
.top{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center;font:800 30px Archivo;z-index:5}
.top .b{display:flex;gap:14px;align-items:center}.top svg{width:38px;height:38px;fill:#fff}
.cnt{font:700 26px Inter;opacity:.85}
.ct{position:absolute;left:64px;right:64px;bottom:110px;z-index:4}
.pill{display:inline-block;background:#5B4CF5;color:#fff;font:800 24px Inter;letter-spacing:1.5px;padding:12px 22px;border-radius:999px;text-transform:uppercase}
h1{font:900 84px/1.0 Archivo;margin-top:22px}h1 span{color:#B7ADFF}
.lead{font:600 32px/1.35 Inter;margin-top:20px;opacity:.95}
.it{display:flex;gap:20px;align-items:center;margin-top:24px;font:600 31px/1.3 Inter}
.ic{flex:none;width:66px;height:66px;border-radius:50%;background:#5B4CF5;display:grid;place-items:center;font-size:32px}
.bens{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:34px}
.ben{text-align:center;font:700 24px/1.25 Inter}.ben .ic{margin:0 auto 12px}
.btn{display:inline-block;margin-top:34px;background:#fff;color:#2a2380;font:800 32px Inter;padding:22px 40px;border-radius:999px}
.ln{position:absolute;left:64px;right:64px;bottom:44px;height:6px;border-radius:6px;background:#5B4CF5;z-index:4}
.card{position:absolute;z-index:3;border-radius:28px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);border:6px solid rgba(255,255,255,.9)}
.card img{display:block;width:100%}
.tile{background:rgba(91,76,245,.28);border:2px solid rgba(183,173,255,.55);border-radius:30px;padding:50px 18px;text-align:center;font:800 30px/1.25 Inter}
.tile b{display:block;font-size:110px;margin-bottom:12px}
.chips{display:flex;gap:16px;margin-top:26px;flex-wrap:wrap}
.chip{background:#fff;color:#2a2380;font:800 28px Inter;padding:14px 26px;border-radius:999px}
'''
HEAD='<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@800;900&family=Inter:wght@600;700;800&display=swap" rel="stylesheet"><style>'+CSS+'</style></head><body>'
N=8
def pg(n,bg,body,extra=''):
    return HEAD+bg+'<div class="sh"></div>'+extra+f'<div class="top"><div class="b">{STAR}Stefanello Viagens</div><span class="cnt">{n}/{N}</span></div><div class="ct">{body}</div><div class="ln"></div></body></html>'
def it(ic,t): return f'<div class="it"><div class="ic">{ic}</div><div>{t}</div></div>'
def ben(ic,t): return f'<div class="ben"><div class="ic">{ic}</div>{t}</div>'
G=F+'passaporte-govbr.jpg';M=F+'passaporte-brasil-mao.jpg';FORM=F+'pf-formulario-passaporte.png'
full=lambda img,pos='center':f'<div class="bg" style="background-image:url({img});background-position:{pos}"></div>'
blur=lambda img:f'<div class="bg blur" style="background-image:url({img})"></div>'
top=lambda img,w=1080,t=0,l=0,h=None,pos='center':f'<div class="card" style="top:{t}px;left:{l}px;width:{w}px;{"height:%dpx;"%h if h else ""}border:none;border-radius:0;box-shadow:none"><img src="{img}" style="{"height:100%%;object-fit:cover;object-position:%s;-webkit-mask-image:linear-gradient(180deg,#000 70%%,transparent)"%pos if h else ""}"></div>'
P=[
 (blur(G),'<div class="pill">Passaporte 2027</div><h1>Como tirar teu passaporte <span>passo a passo</span></h1><p class="lead">Mudou o jeito de pedir. A gente te mostra tudo, do formulário até a retirada 👉</p><div class="bens">'+ben('📝','Formulário no gov.br')+ben('💳','Taxa e agendamento')+ben('🛂','Atendimento na PF')+'</div>',
  top(G,1080,0,0,760,'center')),
 (full(G,'right center'),'<div class="pill">Antes de começar</div><h1>Agora é tudo <span>pelo gov.br</span></h1>'+it('🆕','Desde 14/12, o formulário do passaporte é integrado à conta gov.br')+it('🥉','A conta precisa ser nível bronze ou superior')+it('👧','Cada pessoa precisa ter a sua própria conta, inclusive crianças e adolescentes'),''),
 ('','<div class="pill">Passo 1</div><h1>Preenche o <span>formulário</span></h1>'+it('🔐','Entra no site da Polícia Federal com a tua conta gov.br')+it('📝','Preenche dados pessoais, documentos e endereço (parte já vem preenchida)')+it('🔎','Confere tudo antes de enviar'),
  f'<div class="card" style="top:150px;left:230px;width:620px;transform:rotate(-2deg)"><img src="{FORM}"></div>'),
 (blur(M),'<div class="pill">Passo 2</div><h1>Paga a <span>taxa</span></h1><p class="lead">Depois de enviar o formulário, a taxa de emissão é gerada.</p><div style="font:900 120px Archivo;margin-top:14px">R$ 257,25</div><div class="chips"><span class="chip">PIX</span><span class="chip">Cartão de crédito</span><span class="chip">Boleto</span></div>'+it('⚠️','Em casos específicos, como perda do passaporte anterior, pode chegar a R$ 514,50'),
  '<div style="position:absolute;top:170px;left:170px;width:740px;background:#fff;color:#0f0c33;border-radius:28px;padding:34px 40px;transform:rotate(-2deg);box-shadow:0 30px 80px rgba(0,0,0,.55);z-index:3"><div style="font:800 24px Inter;letter-spacing:2px;color:#5B4CF5">TAXA DE EMISSÃO</div><div style="font:900 44px/1.15 Archivo;margin-top:10px">Passaporte comum</div><div style="border-top:3px dashed #d9d4ff;margin:22px 0"></div><div style="display:flex;justify-content:space-between;font:700 30px Inter"><span>Valor</span><span>R$ 257,25</span></div><div style="display:flex;justify-content:space-between;font:700 30px Inter;margin-top:12px;color:#7d79a0"><span>Gerada após</span><span>enviar o formulário</span></div><div style="height:70px;margin-top:24px;background:repeating-linear-gradient(90deg,#0f0c33 0 4px,#fff 4px 7px,#0f0c33 7px 9px,#fff 9px 14px)"></div></div>'),
 (blur(G),'<div class="pill">Passo 3</div><h1>Agenda o <span>atendimento</span></h1>'+it('✅','Com a taxa paga, escolhe o posto da Polícia Federal, a data e o horário')+it('⏳','Espera a compensação do pagamento pra liberar a agenda')+it('🗓️','Em época de férias a agenda lota: vai com antecedência'),
  '<div style="position:absolute;top:170px;left:0;right:0;display:flex;justify-content:center;gap:36px;z-index:3"><div style="background:#fff;border-radius:32px;overflow:hidden;text-align:center;width:300px;box-shadow:0 24px 60px rgba(0,0,0,.5)"><div style="background:#5B4CF5;color:#fff;font:800 36px Inter;padding:16px 0;letter-spacing:3px">AGENDA</div><div style="color:#0f0c33;font:900 110px/1.25 Archivo;padding:10px 0 0">PF</div><div style="color:#2a2380;font:800 30px Inter;padding:0 0 24px">Escolhe o posto</div></div><div style="background:#fff;border-radius:32px;overflow:hidden;text-align:center;width:300px;box-shadow:0 24px 60px rgba(0,0,0,.5)"><div style="background:#5B4CF5;color:#fff;font:800 36px Inter;padding:16px 0;letter-spacing:3px">HORÁRIO</div><div style="color:#0f0c33;font:900 110px/1.25 Archivo;padding:10px 0 0">✓</div><div style="color:#2a2380;font:800 30px Inter;padding:0 0 24px">Data e hora</div></div></div>'),
 (blur(M),'<div class="pill">Passo 4</div><h1>Vai até a <span>Polícia Federal</span></h1><p class="lead">No dia marcado, presença obrigatória, inclusive pra menores de idade.</p>',
  '<div style="position:absolute;top:250px;left:64px;right:64px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;z-index:3"><div class="tile"><b>📂</b>Documentos originais</div><div class="tile"><b>📸</b>Foto na hora</div><div class="tile"><b>🖐️</b>Coleta das digitais</div></div>'),
 (blur(M),'<div class="pill">Passo 5</div><h1>Acompanha e <span>retira</span></h1>'+it('💻','Acompanha a solicitação no site da Polícia Federal')+it('⏱️','O passaporte costuma ficar pronto de 6 a 10 dias úteis depois do atendimento')+it('🚨','Tu tem até 90 dias pra retirar no mesmo posto. Depois disso, ele pode ser cancelado'),
  f'<div class="card" style="top:150px;left:150px;width:780px;transform:rotate(2deg)"><img src="{M}"></div>'),
 (blur(G),'<h1>Passaporte em mãos? <span>Agora é só planejar a viagem</span> ✈️</h1><p class="lead">Salva este passo a passo e manda pra quem vai viajar contigo. Na hora de montar o roteiro, a gente cuida do resto.</p><div class="btn">Me chama no WhatsApp 📲</div>',
  f'<div class="card" style="top:150px;left:110px;width:860px;height:560px;transform:rotate(-2deg)"><img src="{G}" style="height:100%;object-fit:cover;object-position:left center"></div>'),
]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for i,(bg,b,ex) in enumerate(P,1):
    open(f'c{i}.html','w').write(pg(i,bg,b,ex))
