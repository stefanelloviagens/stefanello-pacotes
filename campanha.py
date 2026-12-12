# Páginas de campanha (anúncios): uma landing com várias datas do mesmo pacote.
# Importado pelo build.py: usa head, pixel, topo, rodape, wa_link, JS, e, SITE, WA_ICON.

CP_CSS = """
.cp-hero{position:relative;color:#fff;background:#111 center/cover no-repeat;border-radius:0 0 28px 28px;overflow:hidden}
.cp-hero::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,.15) 35%,rgba(0,0,0,.78) 100%)}
.cp-hero .wrap{position:relative;padding:56px 0 34px;min-height:min(78vh,640px);display:flex;flex-direction:column;justify-content:flex-end}
.cp-badge{display:inline-block;align-self:flex-start;background:var(--sun);color:var(--ink);font:800 13px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:8px 14px;border-radius:999px}
.cp-hero h1{font:800 clamp(34px,7vw,64px)/1.02 Archivo,sans-serif;margin:14px 0 10px;text-shadow:0 4px 24px rgba(0,0,0,.4)}
.cp-hero h1 em{font-style:normal;color:var(--sun)}
.cp-hero p.sub{font-size:clamp(16px,2.4vw,20px);max-width:640px;opacity:.95}
.cp-preco{margin:18px 0 4px;display:flex;gap:10px 18px;flex-wrap:wrap;align-items:baseline}
.cp-preco small{display:block;font-size:13px;opacity:.85;text-transform:uppercase;letter-spacing:.05em;font-weight:700}
.cp-preco b{font:800 clamp(30px,6vw,46px) Archivo,sans-serif;color:var(--sun)}
.cp-preco span{font-weight:700;font-size:17px}
.cp-ctas{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.cp-ctas .btn{font-size:17px;padding:16px 22px}
.btn-sun{background:var(--sun);color:var(--ink);border:0}
.cp-sec{padding:38px 0 8px}
.cp-sec h2{font:800 clamp(24px,4.4vw,34px)/1.1 Archivo,sans-serif;margin-bottom:6px}
.cp-sec .sub2{color:var(--muted);margin-bottom:18px}
.cp-datas{display:grid;gap:14px}@media(min-width:820px){.cp-datas{grid-template-columns:repeat(3,1fr)}}
.cp-dt{background:var(--card);border:2px solid var(--line);border-radius:22px;padding:20px;display:flex;flex-direction:column;gap:10px;position:relative}
.cp-dt.top{border-color:var(--ink);box-shadow:0 10px 30px rgba(0,0,0,.08)}
.cp-tag{position:absolute;top:-12px;left:18px;background:var(--ink);color:var(--sun);font:800 12px Inter,sans-serif;letter-spacing:.05em;text-transform:uppercase;padding:6px 12px;border-radius:999px}
.cp-dt h3{font:800 24px Archivo,sans-serif;margin-top:6px}
.cp-dt .q{color:var(--muted);font-size:14.5px}
.cp-dt .v{font:800 30px Archivo,sans-serif}
.cp-dt .v small{font:600 14px Inter,sans-serif;color:var(--muted)}
.cp-dt .p{font-weight:700}
.cp-dt .btn{justify-content:center}
.cp-dt .lk{font-weight:700;font-size:14.5px;text-align:center;color:var(--ink)}
.cp-dt.outra{background:#fff8d6;border-color:var(--sun)}
.cp-meses{display:flex;gap:8px;flex-wrap:wrap}
.cp-meses a{flex:1 1 40%;text-align:center;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:12px 8px;font-weight:800;color:var(--ink);text-decoration:none}
.cp-inc{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(230px,1fr))}
.cp-inc div{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;display:flex;gap:12px;align-items:center;font-weight:600}
.cp-inc span{font-size:28px}
.cp-dias{display:grid;gap:10px}
.cp-dia{display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:12px}
.cp-dia .n{width:64px;height:64px;border-radius:16px;background:var(--ink);color:var(--sun);display:grid;place-items:center;font:800 13px Inter,sans-serif;text-align:center;line-height:1.1}
.cp-dia .n b{display:block;font:800 24px Archivo,sans-serif}
.cp-dia h3{font-size:17px}.cp-dia p{color:var(--muted);font-size:14.5px}
.cp-fotos{display:grid;gap:10px;grid-template-columns:repeat(2,1fr)}@media(min-width:820px){.cp-fotos{grid-template-columns:repeat(4,1fr)}}
.cp-fotos img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:16px;display:block}
.cp-why{display:grid;gap:12px}@media(min-width:820px){.cp-why{grid-template-columns:repeat(3,1fr)}}
.cp-why div{background:var(--ink);color:#fff;border-radius:18px;padding:18px}.cp-why b{display:block;color:var(--sun);font-size:17px;margin:6px 0 4px}
.cp-faq details{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin-bottom:10px}
.cp-faq summary{font-weight:800;cursor:pointer}.cp-faq p{margin-top:8px;color:var(--muted)}
.cp-det .det{margin-top:34px}
.cp-vh{font:800 18px Archivo,sans-serif;margin:18px 0 10px}
.cp-final{margin:34px 0 10px;background:var(--ink);color:#fff;border-radius:26px;padding:28px 22px;text-align:center}
.cp-final h2{font:800 clamp(26px,5vw,38px)/1.1 Archivo,sans-serif}.cp-final h2 em{font-style:normal;color:var(--sun)}
.cp-final p{opacity:.9;margin:10px auto 18px;max-width:560px}
.cp-final .cp-ctas{justify-content:center}
.cp-mini{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.cp-mini span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:6px 12px;font-weight:700;font-size:14px}
"""

def _n(v):
    return float(v.replace('.', '').replace(',', '.'))

def pagina_campanha(c, pacs):
    ps = sorted(pacs, key=lambda p: p['ida'])
    menor = min(ps, key=lambda p: _n(p['pix']))
    base = ps[0]
    url = f"{SITE}/{c['slug']}"
    foto = c.get('foto') or base.get('foto')
    fh = f"https://images.pexels.com/photos/{foto}/pexels-photo-{foto}.jpeg?auto=compress&cs=tinysrgb&w=1800"
    msg_geral = c['msgGeral']
    datas = ""
    for p in ps:
        tag = c.get('tags', {}).get(str(p['cod']), '')
        if p is menor and not tag:
            tag = 'Melhor preço'
        msg = f"Oi! Vi o anúncio de {c['nomeCurto']} e quero a data de {p['idaTxt'].split(', ')[-1]} a {p['voltaTxt'].split(', ')[-1]} (pacote #{p['cod']})."
        datas += f"""<div class="cp-dt{' top' if tag else ''}">{f'<span class="cp-tag">{e(tag)}</span>' if tag else ''}
<h3>{e(p['idaTxt'].split(', ')[-1])} a {e(p['voltaTxt'].split(', ')[-1])}</h3><div class="q">{e(p['idaTxt'].split(',')[0].capitalize())} a {e(p['voltaTxt'].split(',')[0])} · {p['noites']} noites · 2 pessoas</div>
<div class="q">✈️ {e(p['voos'][0]['cia'])} direto · ida às {e(p['voos'][0]['trechos'][0]['saida']['hora'])}</div><div class="v">R$ {e(p['pix'])} <small>no PIX</small></div><div class="p">ou {p['parcelas']}x de R$ {e(p['parcela'])} sem juros</div>
<a class="btn btn-wa" data-wa="{e(c['slug'])}-{p['cod']}" href="{e(wa_link(msg))}" target="_blank" rel="noopener">{WA_ICON}Quero essa data</a>
<a class="lk" href="/{e(p['slug'])}">Ver todos os detalhes →</a></div>"""
    meses = "".join(f'<a data-wa="{e(c["slug"])}-mes-{m.lower()}" href="{e(wa_link(f"Oi! Vi o anúncio de {c[chr(110)+"omeCurto"]} e quero ver datas em {m.lower()}."))}" target="_blank" rel="noopener">{m}</a>' for m in c['meses'])
    datas += f"""<div class="cp-dt outra"><span class="cp-tag">Sob medida</span><h3>Outra data?</h3><div class="q">{e(c['outrasTxt'])}</div>
<div class="cp-meses">{meses}</div><a class="btn btn-wa" data-wa="{e(c['slug'])}-outra" href="{e(wa_link(f"Oi! Vi o anúncio de {c['nomeCurto']} e quero ver outras datas."))}" target="_blank" rel="noopener">{WA_ICON}Montar minha data</a></div>"""
    import copy as _cp
    det_p = _cp.deepcopy(base)
    for _k in ("pagamento", "black", "grupo", "rota", "itinerario"):
        det_p.pop(_k, None)
    grupos = {}
    for x in ps:
        k = tuple(t.get("voo", "") for v in x.get("voos", []) for t in v["trechos"])
        grupos.setdefault(k, []).append(x)
    voos_html = ""
    for k, xs in grupos.items():
        vv = _cp.deepcopy(xs[0]["voos"])
        for v in vv:
            v["data"] = " ou ".join((x['idaTxt'] if v["tipo"] == "Ida" else x['voltaTxt']).split(', ')[-1] for x in xs)
            for t in v["trechos"]:
                t["saida"].pop("data", None); t["chegada"].pop("data", None)
        quando = " e ".join(x['idaTxt'].split(', ')[-1] for x in xs)
        voos_html += f'<h3 class="cp-vh">✈️ {e(vv[0]["cia"])} · saída{"s" if len(xs) > 1 else ""} {e(quando)}</h3><div class="voos">' + "".join(bloco_voo(v) for v in vv) + '</div>'
    voos_html = '<section class="det" id="voos"><h2>✈️ Voos diretos de Porto Alegre</h2>' + voos_html + '<p class="aviso">Horários e números de voo da cotação atual. A companhia pode alterar até o embarque; a gente te avisa qualquer mudança.</p></section>'
    det_p.pop("voos", None)
    det_p["hotel"]["noites"] = " ou ".join(sorted({str(x["noites"]) for x in ps}))
    det_p["hotel"]["checkin"] = det_p["hotel"].get("checkin", "").split("(")[-1].rstrip(")") or ""
    det_p["hotel"]["checkout"] = det_p["hotel"].get("checkout", "").split("(")[-1].rstrip(")") or ""
    detalhes_html = voos_html + detalhes(det_p)
    inc = "".join(f'<div><span>{i}</span>{e(t)}</div>' for i, t in base['inclui'])
    dias = "".join(f'<div class="cp-dia"><div class="n">DIA<b>{d[0]}</b></div><div><h3>{e(d[1])}</h3><p>{e(d[2])}</p></div></div>' for d in c['dias'])
    fotos = "".join(f'<img loading="lazy" src="https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=700" alt="{e(a)}">' for i, a in c['fotos'])
    why = "".join(f'<div><span style="font-size:26px">{i}</span><b>{e(t)}</b>{e(x)}</div>' for i, t, x in c['porque'])
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in c['faq'])
    mini = "".join(f'<span>{e(x)}</span>' for x in c['mini'])
    vc = f"fbq('track','ViewContent',{{content_name:{json.dumps(c['titulo'])},content_ids:[{json.dumps(c['slug'])}],content_type:'product'}});"
    body = f"""<body class="has-sticky">{topo()}
<section class="cp-hero" style="background-image:url('{fh}')"><div class="wrap">
<span class="cp-badge">{e(c['badge'])}</span><h1>{c['h1']}</h1><p class="sub">{e(c['sub'])}</p>
<div class="cp-preco"><div><small>A partir de · 2 pessoas</small><b>R$ {e(menor['pix'])}</b></div><span>no PIX ou {menor['parcelas']}x de R$ {e(menor['parcela'])} sem juros</span></div>
<div class="cp-mini">{mini}</div>
<div class="cp-ctas"><a class="btn btn-sun" href="#datas">📅 Ver as datas</a><a class="btn btn-wa" data-wa="{e(c['slug'])}-hero" href="{e(wa_link(msg_geral))}" target="_blank" rel="noopener">{WA_ICON}Falar no WhatsApp</a></div>
</div></section>
<main class="wrap">
<section class="cp-sec" id="datas"><h2>📅 Escolhe a tua data</h2><p class="sub2">{e(c['datasSub'])}</p><div class="cp-datas">{datas}</div></section>
<section class="cp-sec"><h2>✅ O que já está incluso</h2><p class="sub2">Tu só escolhe a data. O resto a gente organiza.</p><div class="cp-inc">{inc}</div></section>
<section class="cp-sec"><h2>🗓️ Como é a semana</h2><p class="sub2">{e(c['diasSub'])}</p><div class="cp-dias">{dias}</div></section>
<div class="cp-det">{detalhes_html}</div>
<section class="cp-sec"><h2>🤝 Por que fechar com a Stefanello</h2><div class="cp-why">{why}</div></section>
<section class="cp-sec cp-faq"><h2>❓ Perguntas frequentes</h2>{faq}</section>
<div class="cp-final"><h2>{c['finalH2']}</h2><p>{e(c['finalP'])}</p><div class="cp-ctas"><a class="btn btn-wa" data-wa="{e(c['slug'])}-final" href="{e(wa_link(msg_geral))}" target="_blank" rel="noopener">{WA_ICON}Quero minha cotação</a><a class="btn btn-sun" href="#datas">Ver as datas de novo</a></div></div>
<p class="aviso">*Valores para 2 pessoas, sujeitos a disponibilidade e alteração a qualquer momento. O valor só fica garantido na reserva.</p>
</main>
<div class="sticky"><div class="t">{e(c['nomeCurto'])}<br><b>R$ {e(menor['pix'])}</b> no PIX</div><a class="btn btn-wa" data-wa="{e(c['slug'])}-barra" href="{e(wa_link(msg_geral))}" target="_blank" rel="noopener">{WA_ICON}Quero</a></div>
{rodape()}{JS}{LB_JS}{PT_JS}</body></html>"""
    h = head(f"{c['titulo']} | Stefanello Viagens", c['desc'], url, fh.replace('w=1800', 'w=1200&h=630&fit=crop'))
    h = h.replace('</style>', CP_CSS + '</style>', 1)
    return h + pixel(vc) + "</head>" + body
