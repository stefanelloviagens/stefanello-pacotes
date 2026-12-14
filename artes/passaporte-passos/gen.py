import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','passaporte','gen.py')).read().split('P=[')[0]
exec(src)
N=8
def pg(f,b,n,**k):
    return page(f,b,None,**k).replace('<div class="top"><div class="b">'+STAR+'Stefanello Viagens</div></div>','<div class="top"><div class="b">'+STAR+'Stefanello Viagens</div><span class="cnt">%d/%d</span></div>'%(n,N))
def ben(ic,t): return f'<div class="ben"><div class="ic">{ic}</div>{t}</div>'
P=[
 (6050136,'<div class="pill">Passaporte 2027</div><h1>Como tirar teu passaporte <span>passo a passo</span></h1><p class="lead">Mudou o jeito de pedir. A gente te mostra tudo, do formulário até a retirada 👉</p><div class="bens">'+ben('📝','Formulário no gov.br')+ben('💳','Taxa e agendamento')+ben('🛂','Atendimento na PF')+'</div>'),
 (7821283,'<div class="pill">Antes de começar</div><h1>Agora é tudo <span>pelo gov.br</span></h1>'+it('🆕','Desde 14/12, o formulário do passaporte é integrado à conta gov.br')+it('🥉','A conta precisa ser nível bronze ou superior')+it('👧','Cada pessoa precisa ter a sua própria conta, inclusive crianças e adolescentes')),
 (4173211,'<div class="pill">Passo 1</div><h1>Preenche o <span>formulário</span></h1>'+it('🔐','Entra no site da Polícia Federal com a tua conta gov.br')+it('📝','Preenche dados pessoais, documentos e endereço (parte já vem preenchida)')+it('🔎','Confere tudo antes de enviar')),
 (16340997,'<div class="pill">Passo 2</div><h1>Paga a <span>taxa</span></h1><p class="lead">Depois de enviar o formulário, a taxa de emissão é gerada.</p><div style="font:900 96px Archivo;margin-top:18px">R$ 257,25</div>'+it('💳','Dá pra pagar no PIX, cartão de crédito ou boleto')+it('⚠️','Em casos específicos, como perda do passaporte anterior, pode chegar a R$ 514,50')),
 (37669288,'<div class="pill">Passo 3</div><h1>Agenda o <span>atendimento</span></h1>'+it('✅','Com a taxa paga, escolhe o posto da Polícia Federal, a data e o horário')+it('⏳','Espera a compensação do pagamento pra liberar a agenda')+it('🗓️','Em época de férias a agenda lota: vai com antecedência')),
 (6050139,'<div class="pill">Passo 4</div><h1>Vai até a <span>Polícia Federal</span></h1>'+it('📂','Leva os documentos originais que tu informou no formulário')+it('📸','Lá eles conferem tudo e fazem a foto e as digitais')+it('👶','A presença é obrigatória, inclusive pra menores de idade')),
 (4922086,'<div class="pill">Passo 5</div><h1>Acompanha e <span>retira</span></h1>'+it('💻','Acompanha a solicitação no site da Polícia Federal')+it('⏱️','O passaporte costuma ficar pronto de 6 a 10 dias úteis depois do atendimento')+it('🚨','Tu tem até 90 dias pra retirar no mesmo posto. Depois disso, ele pode ser cancelado')),
 (30782813,'<h1>Passaporte em mãos? <span>Agora é só planejar a viagem</span> ✈️</h1><p class="lead">Salva este passo a passo e manda pra quem vai viajar contigo. Na hora de montar o roteiro, a gente cuida do resto.</p><div class="btn">Me chama no WhatsApp 📲</div>'),
]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for i,(f,b) in enumerate(P,1):
    open(f'c{i}.html','w').write(pg(f,b,i,HS=84))
