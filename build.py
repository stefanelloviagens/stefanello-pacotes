#!/usr/bin/env python3
"""Gera o site de pacotes da Stefanello Viagens a partir do pacotes.json.

Uso: python3 build.py   (gera index.html e <slug>.html na pasta do script)
Pacotes com data de ida já passada não entram no site.
"""
import json, html, datetime, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
cfg = json.loads((ROOT / "pacotes.json").read_text(encoding="utf-8"))
HOJE = datetime.date.today().isoformat()
WA = cfg["whatsapp"]
PIXEL = cfg["pixel"]
SITE = cfg["site"].rstrip("/")
GRUPO = cfg["grupo"]
INSTA = cfg["instagram"]

ativos = [p for p in cfg["pacotes"] if p.get("ida", "9999") >= HOJE and not p.get("esgotado")]
ativos.sort(key=lambda p: p["ida"])
# "inicial": false = pacote só por link (não aparece na tela inicial nem no Google)
vitrine = [p for p in ativos if p.get("inicial", True)]

e = lambda s: html.escape(str(s), quote=True)

import unicodedata
def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")

MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def wa_link(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)



def pix_payload(chave, nome="STEFANELLO VIAGENS", cidade="S J DO POLESINE", txid="***"):
    """BR Code (Pix copia e cola) estático, sem valor fixo."""
    f = lambda i, v: f"{i}{len(v):02d}{v}"
    mai = f("00", "br.gov.bcb.pix") + f("01", chave)
    pl = (f("00", "01") + f("26", mai) + f("52", "0000") + f("53", "986") + f("58", "BR")
          + f("59", nome[:25]) + f("60", cidade[:15]) + f("62", f("05", txid)) + "6304")
    crc = 0xFFFF
    for ch in pl.encode():
        crc ^= ch << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) if crc & 0x8000 else (crc << 1)
            crc &= 0xFFFF
    return pl + f"{crc:04X}"


def pixbox(p):
    k = p.get("pixChave")
    if not k:
        return ""
    pl = pix_payload(k)
    return (f'<div class="pixk"><span>🔑 Chave PIX (e-mail)</span><b id="pixk">{e(k)}</b>'
            f'<button type="button" onclick="navigator.clipboard.writeText(\'{e(k)}\').then(()=>{{this.textContent=\'Copiada ✓\';setTimeout(()=>this.textContent=\'Copiar\',2000)}})">Copiar</button></div>'
            f'<div class="pixqr"><div id="pixqr" aria-label="QR Code PIX"></div><div class="pixqr-t"><b>Pague com QR Code PIX</b>'
            f'<span>Abre o app do banco, escolhe <b>Pix › Ler QR Code</b> e digita o valor da tua opção de pagamento.</span>'
            f'<button type="button" onclick="navigator.clipboard.writeText(\'{pl}\').then(()=>{{this.textContent=\'Pix copia e cola copiado ✓\';setTimeout(()=>this.textContent=\'Copiar Pix copia e cola\',2500)}})">Copiar Pix copia e cola</button></div></div>'
            f'<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js"></script>'
            f'<script>(function(){{try{{var q=qrcode(0,"M");q.addData("{pl}");q.make();document.getElementById("pixqr").innerHTML=q.createSvgTag({{cellSize:5,margin:2,scalable:true}});}}catch(x){{}}}})();</script>'
            '<style>.pixqr{display:flex;gap:18px;align-items:center;margin:14px 0;padding:16px;border:1px solid rgba(0,0,0,.08);border-radius:16px;background:#fff}'
            '.pixqr #pixqr{width:170px;height:170px;flex:0 0 170px;background:#fff}.pixqr #pixqr svg{width:100%;height:100%}'
            '.pixqr-t{display:flex;flex-direction:column;gap:8px;font-size:15px;line-height:1.35;color:#1d1747}'
            '.pixqr-t button{align-self:flex-start;border:0;background:#5B4CF5;color:#fff;font-weight:700;padding:10px 16px;border-radius:999px;cursor:pointer}'
            '@media(max-width:520px){.pixqr{flex-direction:column;text-align:center}.pixqr-t button{align-self:center}}</style>')


def cod_txt(p):
    return f"#{p['cod']}" if p.get('cod') else ""


def orc_num(p):
    """Nº do orçamento no Infotravel, lido do token do link (ou do campo orcamentoNum)."""
    if p.get("orcamentoNum"):
        return str(p["orcamentoNum"])
    import base64, re as _re
    m = _re.search(r"token=([^&]+)", p.get("orcamento") or "")
    if not m:
        return ""
    t = m.group(1)[:24]
    try:
        d = base64.urlsafe_b64decode(t + "=" * (-len(t) % 4)).decode("latin1")
    except Exception:
        return ""
    m2 = _re.search(r"\d{6,8}", d)
    return m2.group(0) if m2 else ""


def cod_chips(p):
    out = f'<span class="cod-pk">Código do pacote <b>{cod_txt(p)}</b></span>' if p.get('cod') else ''
    n = orc_num(p)
    if n:
        out += f' <span class="cod-pk">Orçamento Nº <b>{n}</b></span>'
    return out


def msg_pacote(p):
    c = f" ({cod_txt(p)})" if p.get('cod') else ""
    return f"Oi! Vi no site o pacote{c} {p['titulo']} ({p['idaTxt'].split(' (')[0]} a {p['voltaTxt'].split(' (')[0]}) e quero saber mais."


STAR = '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 0C50 27.6 72.4 50 100 50 72.4 50 50 72.4 50 100 50 72.4 27.6 50 0 50 27.6 50 50 27.6 50 0Z"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'

CSS = """
.opc{display:block;margin:14px 0 4px;background:#fff8d6;border:2px solid #ffd400;border-radius:16px;padding:12px 14px}.opc span{display:block;font-weight:800;font-size:14px;margin-bottom:8px}.opc select{width:100%;max-width:100%;min-width:0;text-overflow:ellipsis;font:inherit;font-weight:700;font-size:15px;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:#fff}
[hidden]{display:none!important}
.cp-link{display:block;text-decoration:none;color:inherit;border:2px solid var(--ink)}.cp-link b{display:block;margin-top:4px}


/* rota (mapa interativo), itinerário e vários hotéis */
.rota{display:grid;gap:14px}@media(min-width:900px){.rota{grid-template-columns:1.35fr .65fr;align-items:stretch}}
#mapa-rota{height:min(70vh,520px);min-height:360px;border-radius:20px;border:1px solid var(--line);z-index:0;background:#dfe9ee}
.paradas{list-style:none;display:grid;gap:8px;align-content:start}
.paradas li{display:grid;grid-template-columns:38px 1fr;gap:10px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 12px;cursor:pointer}
.paradas li:hover,.paradas li.on{border-color:var(--ink)}
.paradas b{display:block;font-size:15.5px}.paradas small{display:block;color:#555;font-size:13px}
.pn,.pin-n{width:34px;height:34px;border-radius:50%;background:var(--sun);color:var(--ink);font:800 15px Archivo,sans-serif;display:grid;place-items:center;border:3px solid var(--ink)}
.pin-n.d{background:#fff}
.pin{background:none;border:0}
.leaflet-popup-content{font:14px/1.4 Inter,system-ui,sans-serif}.leaflet-popup-content b{font-size:15px}
.dia-txt{padding:14px 18px 18px;line-height:1.55}
.dia .dia-img{display:block}
.hoteis{display:grid;gap:16px}
.hc{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden}
.hc-h{display:flex;gap:12px;align-items:center;padding:14px 16px;background:var(--ink);color:#fff}
.hc-h .pn{flex:none;display:grid;font-size:15px;opacity:1}.hc-h h3{font-size:18px}.hc-h span{display:block;font-size:13.5px;opacity:.85}
.hc-b{padding:14px 16px}.hc-b p{margin-top:8px}
/* roteiro (tipo "roteiro") */
.rt-hero{position:relative;border-radius:22px;overflow:hidden;margin:16px 0 22px;min-height:min(62vh,520px);display:flex;align-items:flex-end;background:#222 center/cover no-repeat}
.rt-hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(0,0,0,.78))}
.rt-hero .in{position:relative;z-index:1;color:#fff;padding:22px}
.rt-hero h1{font-size:clamp(28px,5vw,46px);margin:10px 0 8px}.rt-hero p{max-width:640px;opacity:.95}
.rt-hero .chip{background:rgba(255,255,255,.92);color:var(--ink)}
.rt-grid{display:grid;gap:16px}@media(min-width:900px){.rt-grid{grid-template-columns:1.1fr .9fr;align-items:start}}
.vids{display:grid;gap:14px}@media(min-width:760px){.vids{grid-template-columns:1fr 1fr}}
.vid{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden}.vid video{width:100%;display:block;background:#000;aspect-ratio:16/9}.vid p{padding:12px 14px;font-weight:600;font-size:14.5px}
.dias{display:grid;gap:16px}
.dia{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden}
.dia-h{display:flex;gap:14px;align-items:center;padding:16px 18px;background:var(--ink);color:#fff}
.dia-n{background:var(--sun);color:var(--ink);font-family:Archivo,sans-serif;font-weight:800;border-radius:14px;padding:8px 12px;text-align:center;line-height:1}.dia-n small{display:block;font:700 11px Inter,sans-serif;letter-spacing:.06em}
.dia-h h3{font-size:19px}.dia-h span{display:block;font-size:13.5px;opacity:.85}
.dia-img{width:100%;height:clamp(170px,28vw,300px)!important;object-fit:cover}
.tl{list-style:none;padding:8px 18px 16px}.tl li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:10px 0;border-bottom:1px dashed var(--line)}.tl li:last-child{border-bottom:0}
.tl b{font-family:Archivo,sans-serif;font-size:15px}.tl .tg{display:inline-block;font-size:11.5px;font-weight:700;background:#E8F4F1;color:var(--sea);border-radius:999px;padding:2px 8px;margin-left:6px;vertical-align:1px}.tl .tg.ref{background:#F2EDE2;color:var(--muted)}
.atr{display:grid;gap:14px}@media(min-width:760px){.atr{grid-template-columns:repeat(3,1fr)}}
.at{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}.at img{width:100%;height:220px!important;object-fit:cover}.at div{padding:14px 16px;display:grid;gap:6px}.at h3{font-size:17px}.at p{font-size:14.5px;color:var(--muted)}.at a{font-weight:700;font-size:14px;color:var(--sea)}
.pay{background:var(--ink);color:#fff;border-radius:22px;padding:24px}.pay h2{margin-bottom:14px}
.pay .op{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:16px;margin-bottom:12px}.pay .op .v{font-family:Archivo,sans-serif;font-size:30px;color:var(--sun)}.pay .op small{display:block;opacity:.85}.pay .ou{text-align:center;font-weight:800;opacity:.7;margin:4px 0 12px}
.reemb{background:var(--sun);color:var(--ink);border-radius:14px;padding:12px 14px;margin:14px 0 4px;border:2px solid var(--ink)}
.reemb b.t{display:block;font-family:Archivo,sans-serif;font-size:16px;line-height:1.25;margin-bottom:4px}.reemb p{margin:0;font-size:14px;line-height:1.45}
.pay .reemb{margin:4px 0 14px}
.pixk{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;background:#fff;color:#141414;border:2px dashed #ffd400;border-radius:14px;padding:12px 14px;margin:12px 0}.pixk span{font-size:13px;font-weight:700;width:100%}.pixk b{font-size:17px;word-break:break-all;flex:1;min-width:0}.pixk button{background:#141414;color:#fff;border:0;border-radius:999px;padding:8px 16px;font-weight:800;cursor:pointer}
.pay ul{margin:12px 0 0 18px;opacity:.9;font-size:14.5px;display:grid;gap:4px}
.nao{color:var(--muted);font-size:14px;margin-top:10px}
.po{display:none;text-align:center;font-weight:700;margin-top:14px}
@media print{*{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{background:#fff}.top,.sticky,#videos,.ctas,.back,.lb{display:none!important}
.rt-grid{grid-template-columns:1.1fr .9fr!important}.atr{grid-template-columns:repeat(3,1fr)!important}.voos{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.gal{display:grid!important;grid-template-columns:repeat(4,1fr);gap:8px;overflow:visible!important;margin:0!important;padding:8px 0!important}.ft{width:auto!important}
.dia,.at,.voo,.box,.pay,.hot,.det h2{break-inside:avoid}.det h2{break-after:avoid}.dia-h{break-after:avoid}
footer{display:none!important}.po{display:block!important}.rt-hero{min-height:300px!important}.rt-hero h1{font-size:30px}.dia-img{height:190px!important}.at img{height:150px!important}.facts{margin:0 0 12px}footer{break-inside:avoid}}
.cod{font-weight:800;color:var(--ink)}.cod-pk{display:inline-block;margin-top:10px;font-size:13px;color:var(--muted);background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 12px}.cod-pk b{color:var(--ink)}
:root{--ink:#111111;--paper:#FAF7F0;--card:#FFFFFF;--muted:#5d5a54;--line:#E7E1D4;--sun:#FFD400;--wa:#1FA855;--wa-d:#178a45;--sea:#0E6E7E}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{font-family:'Inter',system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--paper);color:var(--ink);line-height:1.5;font-size:16px}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
h1,h2,h3,.display{font-family:'Archivo',Inter,sans-serif;letter-spacing:-.01em;line-height:1.1}
/* topo */
.top{position:sticky;top:0;z-index:20;background:rgba(250,247,240,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
.brand{display:flex;align-items:center;gap:8px;text-decoration:none;font-family:'Archivo',sans-serif;font-weight:800;font-size:18px}
.logo{height:40px;width:auto}.logo-ft{height:36px;width:auto;margin-bottom:4px}
.brand small{display:block;font:500 11px Inter,sans-serif;color:var(--muted);letter-spacing:.04em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 20px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15px;border:0;cursor:pointer;transition:transform .15s,background .15s}
.btn:active{transform:scale(.98)}
.btn svg{width:20px;height:20px;fill:currentColor}
.btn-wa{background:var(--wa);color:#fff}.btn-wa:hover{background:var(--wa-d)}
.btn-ghost{background:transparent;color:var(--ink);border:2px solid var(--ink)}
.btn-ghost:hover{background:var(--ink);color:#fff}
.btn-sm{min-height:40px;padding:0 14px;font-size:14px}
/* hero */
.hero{background:var(--ink);color:#fff;padding:40px 0 44px}
.hero .tag{display:inline-block;background:var(--sun);color:var(--ink);font-weight:800;font-size:13px;letter-spacing:.06em;padding:6px 14px;border-radius:999px;text-transform:uppercase}
.hero h1{font-size:clamp(32px,6vw,56px);font-weight:800;margin:16px 0 12px;max-width:760px}
.hero h1 em{font-style:normal;color:var(--sun)}
.hero p{color:#d9d6cf;max-width:620px;font-size:17px}
.hero .cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.hero .btn-ghost{color:#fff;border-color:#fff}.hero .btn-ghost:hover{background:#fff;color:var(--ink)}
.trust{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:26px;color:#bdb9b0;font-size:14px}
.trust b{color:#fff}
/* grade */
.sec{padding:40px 0}
.sec h2{font-size:clamp(24px,4vw,34px);font-weight:800;margin-bottom:6px}
.sec .sub{color:var(--muted);margin-bottom:24px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none;transition:transform .2s,box-shadow .2s}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 34px rgba(17,17,17,.10)}
.card .art{aspect-ratio:4/5;background:#eee;object-fit:cover;width:100%;height:auto}
.fake-art{aspect-ratio:4/5;background:radial-gradient(120% 80% at 80% 0%,#1d5f6b 0%,#111 70%);background-size:cover;background-position:center;color:#fff;display:flex;flex-direction:column;justify-content:space-between;padding:22px}
.fake-art .bf{align-self:center;background:var(--sun);color:var(--ink);font-weight:800;font-size:14px;padding:6px 16px;border-radius:999px}
.fake-art .d{font-family:Archivo,sans-serif;font-weight:800;font-size:44px;color:var(--sun);text-align:center;line-height:1}
.fake-art .s{text-align:center;font-weight:700;font-size:15px;margin-top:10px}
.fake-art.has-foto .d,.fake-art.has-foto .s{text-shadow:0 2px 14px rgba(0,0,0,.55)}
.fake-art .pr{background:rgba(0,0,0,.72);backdrop-filter:blur(4px);border:1px solid rgba(255,255,255,.18);border-radius:16px;padding:14px;text-align:center}
.fake-art .pr b{font-family:Archivo,sans-serif;font-size:30px;color:var(--sun);display:block}
.fake-art .pr span{font-size:13px;color:#ddd}
.card .body{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{font-size:19px;font-weight:800}
.meta{display:flex;flex-wrap:wrap;gap:6px}
.chip{font-size:12.5px;font-weight:600;background:#F2EDE2;border-radius:999px;padding:4px 10px}
.chip.bf{background:var(--ink);color:var(--sun)}
.price{margin-top:auto;padding-top:8px;border-top:1px dashed var(--line)}
.price .p1{font-size:14px;color:var(--muted)}
.price .p1 b{font-size:22px;color:var(--ink);font-family:Archivo,sans-serif}
.price .p2{font-size:13.5px;color:var(--muted)}
.more{font-weight:700;font-size:14px;color:var(--sea)}
/* faixa grupo */
.band{background:var(--sun);border-radius:24px;padding:28px 24px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px}
.band h2{font-size:clamp(22px,3.4vw,30px)}
.band p{max-width:560px}
/* página do pacote */
.pk{padding:28px 0 40px;display:grid;grid-template-columns:minmax(0,1fr);gap:28px}.pk>*{min-width:0}
@media(min-width:900px){.pk{grid-template-columns:minmax(0,460px) 1fr;gap:44px;align-items:start}.pk .media{position:sticky;top:84px}}
.pk .media img,.pk .media .fake-art{border-radius:20px;box-shadow:0 18px 40px rgba(17,17,17,.14)}
.back{display:inline-block;margin-top:18px;font-size:14px;font-weight:600;color:var(--muted);text-decoration:none}
.pk h1{font-size:clamp(28px,4.6vw,44px);font-weight:800;margin:12px 0 10px}
.pk .lead{font-size:17px;color:var(--muted)}
.selo{display:inline-block;margin-left:6px;background:#E53935;color:#fff;font-weight:700;font-size:12.5px;border-radius:999px;padding:4px 10px}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:22px 0}
.fact{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px;text-align:center}
.fact b{display:block;font-family:Archivo,sans-serif;font-size:18px}
.fact span{font-size:12.5px;color:var(--muted)}
.box{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;margin-bottom:16px}
.box h2{font-size:18px;margin-bottom:12px}
.datas p{display:flex;gap:10px;padding:6px 0}
.inc{list-style:none;display:grid;gap:10px}
.inc li{display:flex;gap:12px;align-items:flex-start}
.inc li span:first-child{font-size:20px;line-height:1.3}
.pbox{background:var(--ink);color:#fff;border-radius:20px;padding:22px;margin-bottom:16px;position:relative}
.pbox .lbl{position:absolute;top:-13px;left:22px;background:var(--sun);color:var(--ink);font-weight:800;font-size:13px;padding:4px 14px;border-radius:999px;letter-spacing:.04em}
.pbox .row{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center;text-align:center}
.pbox .v{font-family:Archivo,sans-serif;font-weight:800;font-size:clamp(19px,5.2vw,30px);color:var(--sun);line-height:1.1;white-space:nowrap}
.pbox small{display:block;font-size:12.5px;color:#cfcac0;margin-top:4px}
.pg-link{display:block;text-align:center;margin-top:14px;color:var(--sun);font-weight:700;font-size:14px;text-decoration:underline}
.pbox .ou{width:40px;height:40px;border-radius:50%;background:var(--sun);color:var(--ink);font-weight:800;display:grid;place-items:center;font-size:14px}
.outras{background:#FFF4BF;border:1px solid #F1DC6A;border-radius:14px;padding:12px 14px;font-weight:600;margin-bottom:16px}
.ctas{display:grid;gap:10px}
.ctas .btn{width:100%;min-height:54px;font-size:16px}
.aviso{font-size:13px;color:var(--muted);margin-top:14px}
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:30;background:rgba(250,247,240,.96);border-top:1px solid var(--line);padding:10px 16px calc(10px + env(safe-area-inset-bottom));display:flex;gap:10px;align-items:center}
.sticky .t{flex:1;font-size:13px;line-height:1.25}
.sticky .t b{font-size:16px;font-family:Archivo,sans-serif}
@media(min-width:900px){.sticky{display:none}}
.has-sticky{padding-bottom:84px}
@media(min-width:900px){.has-sticky{padding-bottom:0}}
/* rodapé */
footer{background:var(--ink);color:#bdb9b0;padding:32px 0;font-size:14px;margin-top:20px}
footer .wrap{display:grid;gap:10px}
footer a{color:#fff}
.filtros{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:16px;margin-bottom:22px;display:grid;gap:14px}
.f-busca{display:flex;align-items:center;gap:10px;border:2px solid var(--ink);border-radius:999px;padding:0 16px;min-height:52px;background:#fff}
.f-busca svg{width:20px;height:20px;fill:var(--muted);flex:none}
.f-busca input{border:0;outline:0;font:inherit;font-size:16px;width:100%;background:transparent;min-height:48px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.f-linha{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:flex-end}
.f-rot{display:block;font-size:12.5px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px;width:100%}
.fchips{display:flex;flex-wrap:wrap;gap:8px}
.fchip{border:1.5px solid var(--line);background:#F7F3EA;border-radius:999px;padding:8px 14px;font:600 14px Inter,sans-serif;cursor:pointer;min-height:40px}
.fchip.on{background:var(--ink);color:var(--sun);border-color:var(--ink)}
.f-datas label{display:flex;flex-direction:column;flex:1 1 150px}
.f-dest{max-width:420px}
.f-datas input,.f-datas select{font:inherit;font-size:15px;border:1.5px solid var(--line);border-radius:12px;padding:0 12px;min-height:44px;background:#fff;color:var(--ink)}
.f-datas .btn{flex:0 0 auto}
.f-din{display:flex;align-items:center;border:1.5px solid var(--line);border-radius:12px;background:#fff;min-height:44px;padding-left:12px}
.f-din i{font-style:normal;font-weight:700;color:var(--muted);font-size:14px}
.f-datas .f-din input{border:0;min-height:40px;width:100%;padding:0 10px 0 6px;outline:0}
.f-din:focus-within{border-color:var(--ink)}
.f-res{font-size:14px;color:var(--muted)}
.card .foot{display:flex;justify-content:space-between;align-items:center;gap:8px}
.card .pub{font-size:12px;color:var(--muted)}
.banner{display:grid;gap:16px;margin-top:22px}
@media(min-width:900px){.banner{grid-template-columns:1fr 1fr}}
.bn{position:relative;border-radius:24px;overflow:hidden;min-height:440px;background:#1d2a33 center/cover no-repeat;display:flex;flex-direction:column;justify-content:space-between;padding:20px;color:#fff;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.bn-link{position:absolute;inset:0;z-index:1}
.bn-top,.bn-info{position:relative;z-index:2;pointer-events:none}
.bn-top{display:flex;flex-wrap:wrap;gap:8px}
.bn-top span{font-size:12.5px;font-weight:800;border-radius:999px;padding:5px 12px;letter-spacing:.02em}
.b-novo{background:#fff;color:var(--ink)}.b-bf{background:var(--sun);color:var(--ink)}.b-selo{background:#E53935;color:#fff}
.hero .bn-dest{max-width:none;font-family:Archivo,sans-serif;font-weight:800;font-size:clamp(34px,6vw,48px);color:var(--sun);line-height:1;text-transform:uppercase;text-shadow:0 2px 16px rgba(0,0,0,.5)}
.bn h2{font-size:clamp(18px,2.4vw,22px);font-weight:800;margin:8px 0 6px;text-shadow:0 2px 10px rgba(0,0,0,.5)}
.hero .bn-meta{max-width:none;font-size:14px;color:#eee}
.hero .bn-preco{max-width:none;margin:10px 0 14px;font-size:14px;color:#eee}
.bn-preco b{font-family:Archivo,sans-serif;font-size:26px;color:#fff}
.bn-preco span{display:block}
.bn-ctas{display:flex;flex-wrap:wrap;gap:8px;pointer-events:auto}
.bn-ctas .btn{min-height:46px;padding:0 16px;font-size:14.5px}
.btn-sun{background:var(--sun);color:var(--ink)}.btn-sun:hover{background:#ffe34d}
.btn-glass{background:rgba(255,255,255,.14);color:#fff;border:1.5px solid rgba(255,255,255,.7);backdrop-filter:blur(6px)}.btn-glass:hover{background:#fff;color:var(--ink)}
.det{margin:8px 0 34px}
.btn-mapa{display:inline-flex;align-items:center;gap:6px;margin-left:8px;padding:5px 12px;border-radius:999px;border:1.5px solid var(--ink);background:var(--card);color:var(--ink);font:800 13px/1.2 inherit;cursor:pointer;vertical-align:middle;white-space:nowrap}
.btn-mapa:hover{background:var(--ink);color:var(--sun)}
dialog.dmapa{margin:auto;inset:0;position:fixed;color:var(--ink);background:var(--card);border:0;padding:0;border-radius:20px;width:min(920px,94vw);max-height:90vh;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.35)}
dialog.dmapa::backdrop{background:rgba(0,0,0,.6)}
.dmapa header{position:static!important;background:var(--card)!important;box-shadow:none!important;backdrop-filter:none!important;height:auto!important;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 16px;border-bottom:1px solid var(--line)}
.dmapa header b{font-size:15px}.dmapa header button{border:0;background:var(--ink);color:#fff;border-radius:999px;width:34px;height:34px;font-size:18px;cursor:pointer}
.dmapa iframe{display:block;width:100%;height:min(70vh,560px);border:0}
.dmapa footer{background:var(--card)!important;color:var(--ink)!important;padding:0!important;margin:0!important;border:0!important;text-align:left!important}.dmapa footer a{display:block;padding:12px 16px;font-weight:800;color:var(--ink);text-decoration:none;font-size:14.5px}
.reg{margin:16px 0 4px;border-radius:18px;padding:18px;border:2px solid var(--ink);background:var(--card)}
.reg.ai{background:#111;color:#fff;border-color:#111}.reg.ai h3{color:var(--sun)}
.reg h3{font-size:19px;margin-bottom:6px}.reg p.rs{margin:0 0 10px;opacity:.85}
.reg-g{display:grid;gap:14px}@media(min-width:760px){.reg-g{grid-template-columns:1fr 1fr}}
.reg ul{list-style:none;margin:0;padding:0}.reg li{padding:5px 0 5px 26px;position:relative;line-height:1.4}
.reg .ok li:before{content:"✅";position:absolute;left:0}.reg .no li:before{content:"➖";position:absolute;left:0}
.reg h4{font-size:14px;text-transform:uppercase;letter-spacing:.04em;margin:0 0 4px;opacity:.8}
.cmp{overflow-x:auto;margin:0 0 34px}.cmp table{width:100%;border-collapse:collapse;background:var(--card);border-radius:16px;overflow:hidden;font-size:14.5px;min-width:620px}
.cmp th,.cmp td{padding:11px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}.cmp th{background:var(--ink);color:var(--sun);font-size:12.5px;text-transform:uppercase;letter-spacing:.04em}
.cmp tr.atual td{background:#FFF6C7}.cmp a{font-weight:800;color:var(--ink)}.cmp .rg{display:inline-block;border-radius:999px;padding:2px 10px;font-weight:800;font-size:12.5px;background:var(--line)}.cmp .rg.ai{background:#111;color:var(--sun)}.cmp .rg.pess{margin-top:4px;background:#FFF1B8}.cmp .rg.intl{background:#0E6E7E;color:#fff;margin-top:4px}
@media(max-width:700px){.cmp{overflow:visible}.cmp table{min-width:0;background:none;border-radius:0}.cmp thead{display:none}.cmp table,.cmp tbody,.cmp tr,.cmp td{display:block;width:auto}.cmp tr{background:var(--card);border:1px solid var(--line);border-radius:16px;margin-bottom:12px;overflow:hidden}.cmp td{border:0;padding:6px 14px}.cmp td.c-op{background:var(--ink);color:#fff;padding:10px 14px}.cmp td.c-op br{display:none}.cmp td.c-op b{color:var(--sun);margin-right:6px}.cmp td.c-op .rg.intl{margin:0 0 0 6px}.cmp td[data-l]::before{content:attr(data-l);display:block;font-size:11.5px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:#8a8478;margin-bottom:2px}.cmp td.c-ver{padding:8px 14px 14px}.cmp tr.atual td{background:#FFF6C7}.cmp tr.atual td.c-op{background:var(--ink)}.cmp tr.atual{border:2px solid var(--sun)}}
@media(max-width:420px){.pbox{padding:20px 14px}.pbox .row{gap:6px}.pbox .v{font-size:clamp(16px,5vw,22px)}.pbox .ou{width:32px;height:32px;font-size:12px}.pbox small{font-size:11.5px}}
.det>h2{font-size:clamp(22px,3.4vw,28px);margin-bottom:14px}
.voos{display:grid;gap:16px}
@media(min-width:900px){.voos{grid-template-columns:1fr 1fr}}
@media(min-width:900px){.voos.jogo3{grid-template-columns:1fr minmax(170px,.55fr) 1fr;align-items:stretch}}
.jogo-card{background:var(--ink);color:#fff;border-radius:22px;padding:18px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.jogo-card .jg-ic{font-size:34px;line-height:1}
.jogo-card .tag-voo{background:var(--sun);color:var(--ink)}
.jogo-card b{font-size:17px;line-height:1.25}
.jogo-card ul{list-style:none;margin:0;padding:0;display:grid;gap:4px;font-size:14px;opacity:.92}
.voo{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}
.voo header{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.tag-voo{background:var(--ink);color:var(--sun);font-weight:800;font-size:12.5px;border-radius:999px;padding:4px 12px;text-transform:uppercase;letter-spacing:.04em}
.voo .cia{margin-left:auto;font-weight:700;font-size:14px;color:var(--muted)}
.resumo{color:var(--muted);font-size:14px;margin:6px 0 12px}
.trecho{display:grid;grid-template-columns:1fr 90px 1fr;gap:8px;align-items:center;padding:12px 0;border-top:1px dashed var(--line)}
.pt{display:flex;flex-direction:column;min-width:0}.pt.fim{text-align:right;align-items:flex-end}
.pt b{font-family:Archivo,sans-serif;font-size:24px;line-height:1}
.quebra{grid-column:1/-1;background:#fff7ed;border:2px dashed #fb923c;color:#9a3412;border-radius:14px;padding:12px 16px;font-weight:700;font-size:15px;text-align:center}
.voos.linear{display:flex!important;flex-direction:column;gap:18px}
.vrow{display:grid;grid-template-columns:1fr 150px 1fr;gap:10px;align-items:center}
.vrow.solo{grid-template-columns:1fr}
.vrow .voo{padding:14px 16px}
.vrow .pt b{font-size:20px}.vrow .pt small{font-size:11px}
.vrow .quebra{grid-column:auto;white-space:pre-line;font-size:13px;padding:12px 10px;line-height:1.35}
@media(max-width:820px){.vrow{grid-template-columns:1fr}}
.pt .dia{border:0!important;background:none!important;padding:0!important;align-self:auto;width:auto;font-style:normal;font-size:12px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.3px;margin-bottom:3px}.pt .dia.mud{color:#c2410c}
.pt .iata{font-weight:800;color:var(--sea);font-size:14px;margin-top:2px}
.pt span{font-size:14px}.pt small{font-size:12px;color:var(--muted);line-height:1.3}
.linha{text-align:center;color:var(--muted);font-size:11.5px;line-height:1.3;position:relative}
.linha span{display:block;border-top:2px dotted var(--line);margin:0 4px 6px;position:relative;height:0}
.linha svg{width:20px;height:20px;fill:var(--ink);position:absolute;left:50%;top:-11px;transform:translateX(-50%) rotate(90deg);background:var(--card)}
.conex{background:#FFF4BF;border-radius:10px;padding:8px 12px;font-size:13.5px;font-weight:600;margin:4px 0}
.bag{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.bag li{background:#F2EDE2;border-radius:999px;padding:4px 10px;font-size:12.5px;font-weight:600}
.hot h3,.quarto h3{font-size:22px;margin:4px 0}
.hmeta{color:var(--muted);font-size:14px}
.hfacts{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.hfacts span.refs{background:#FFF1B8;border:2px solid #F2C200;color:#3a2e00;font-size:15px;padding:7px 14px}
.hfacts span{background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:13.5px}
.hot p{max-width:70ch}
.gal{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:12px 0 6px;margin:0 -16px;padding-left:16px;padding-right:16px}
.ft{flex:0 0 auto;width:min(78vw,340px);aspect-ratio:4/3;border:0;padding:0;border-radius:14px;overflow:hidden;cursor:zoom-in;scroll-snap-align:start;background:#eee}
.ft img{width:100%;height:100%;object-fit:cover}
.quarto{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;margin-top:16px}
.quarto .gal{margin:6px -18px 0;padding-left:18px;padding-right:18px}
.quarto .ft{width:min(70vw,280px)}
.com{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.com li{background:#F2EDE2;border-radius:999px;padding:4px 10px;font-size:12.5px}
.lb{position:fixed;inset:0;z-index:50;background:rgba(0,0,0,.9);display:flex;align-items:center;justify-content:center;padding:16px}
.lb[hidden]{display:none!important}
.lb img{max-width:100%;max-height:85vh;border-radius:10px}
.lb button{position:absolute;background:rgba(255,255,255,.15);color:#fff;border:0;width:48px;height:48px;border-radius:50%;font-size:26px;cursor:pointer}
.lb-x{top:16px;right:16px}.lb-p{left:12px;top:50%}.lb-n{right:12px;top:50%}
@media(max-width:899px){.pk .media .fake-art{aspect-ratio:16/10;padding:16px}.pk .media .fake-art .d{font-size:36px}.pk .media .fake-art .pr{padding:10px}.pk .media .fake-art .pr b{font-size:24px}.pk{gap:18px;padding-top:16px}}
.mq{background:var(--ink);color:var(--sun);overflow:hidden;margin:6px calc(50% - 50vw) 26px;width:100vw;border-top:2px solid var(--sun);border-bottom:2px solid var(--sun)}
.mq-t{display:flex;width:max-content;gap:12px;padding:6px 0;font-family:Archivo,sans-serif;font-weight:800;font-size:clamp(11px,1.4vw,14px);letter-spacing:.04em;white-space:nowrap;animation:mq 80s linear infinite}
.mq-t span:nth-of-type(even){color:#fff}
.mq-t i{font-style:normal;color:var(--sun)}
.mq + .sec{padding-top:6px}
@keyframes mq{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.mq-t{animation:none}}
html,body{overflow-x:clip}
.hero{position:relative;overflow:hidden;isolation:isolate}
.hero .wrap{position:relative;z-index:2}
.hero-bg{position:absolute;inset:0;z-index:0}
.hero-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,12,.92) 0%,rgba(10,10,12,.72) 45%,rgba(10,10,12,.35) 100%),linear-gradient(0deg,rgba(10,10,12,.6),transparent 40%)}
.hs{position:absolute;inset:0;background:#1d2a33 center/cover no-repeat;opacity:0;transition:opacity 1.8s ease}
.hs.on{opacity:1;animation:kb 9s ease-out forwards}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.08)}}
@media(prefers-reduced-motion:reduce){.hs.on{animation:none}.hs{transition:none}}
.hero-cap{position:absolute;z-index:3;right:max(16px,env(safe-area-inset-right,0px));bottom:14px;background:rgba(0,0,0,.55);color:#fff;text-decoration:none;font-size:13px;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:6px 12px;backdrop-filter:blur(6px)}
.hero-cap:hover{background:#fff;color:var(--ink)}
@media(max-width:600px){.hero{padding-bottom:56px}}
.navdet{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0 4px;padding:12px;background:#FFF4BF;border:1px solid #F1DC6A;border-radius:14px}
.navdet span{font-weight:700;font-size:14px;width:100%}
.navdet a{background:var(--card);border:1.5px solid var(--ink);border-radius:999px;padding:7px 12px;font-weight:700;font-size:13.5px;text-decoration:none}
.navdet a:hover{background:var(--ink);color:#fff}
.role{display:block;text-align:center;margin-top:16px;padding:12px;border-radius:12px;background:var(--ink);color:var(--sun);font-weight:800;text-decoration:none}
html{scroll-behavior:smooth}.det{scroll-margin-top:80px}
.srvs{display:grid;gap:14px}
.srv.com-foto{padding-top:0;overflow:hidden}
.srv-capa{margin:0 -18px 14px}
.h-dest{display:inline-block;margin:4px 0 12px;background:#16a34a;color:#fff;font-weight:800;border-radius:12px;padding:8px 14px;font-size:15px;letter-spacing:.2px}
.hfacts .tarifa.ok{background:#e7f6ec;color:#17643a}.hfacts .tarifa.nr{background:#fdecea;color:#9b1c1c}
.srv-capa .ft{display:block;width:100%;padding:0;border:0;cursor:zoom-in;position:relative;background:#eee}
.srv-capa .ft{aspect-ratio:16/9;overflow:hidden}
.srv-capa img{display:block;width:100%;height:100%;aspect-ratio:16/9;object-fit:cover;object-position:center 30%}
.srv-n{position:absolute;right:10px;bottom:10px;background:rgba(17,17,17,.78);color:#fff;font-size:12.5px;font-weight:700;padding:5px 10px;border-radius:999px}
.pgs{display:grid;gap:14px}
.ptabs{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 10px;margin-bottom:4px;scrollbar-width:none}
.ptabs::-webkit-scrollbar{display:none}
.ptab{flex:none;border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:9px 16px;font:700 14px Inter,sans-serif;cursor:pointer;min-height:42px;white-space:nowrap;color:var(--ink)}
.ptab.on{background:var(--ink);color:var(--sun);border-color:var(--ink)}
.mtabs{display:grid;grid-template-columns:1fr 1fr;gap:6px;background:#efe9dc;border-radius:16px;padding:5px;margin:0 0 12px}
.mtab{border:0;background:transparent;border-radius:12px;padding:12px 8px;font:800 15px Inter,sans-serif;cursor:pointer;color:var(--ink);min-height:48px}
.mtab.on{background:var(--ink);color:var(--sun);box-shadow:0 4px 14px rgba(0,0,0,.15)}
.mt-leg{font-size:14.5px;opacity:.8;margin:0 0 10px}
.ni-t{font-weight:800;margin:14px 0 6px;font-size:14px;letter-spacing:.04em;text-transform:uppercase;opacity:.75}
.inc.ni li{opacity:.9}
.pp .pg{max-width:760px}
.parc{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:6px;margin:12px 0 0;padding:0}
.parc li{background:#F7F3EA;border-radius:10px;padding:7px 10px;font-size:14px;line-height:1.25}
.parc li b{display:inline-block;min-width:28px}
.parc li.ac{background:#FFF1D6;border:1px dashed #E0B44A}
.parc li small{display:block;font-size:11.5px;color:var(--muted)}
.parc-leg{font-size:12.5px;color:var(--muted);margin:8px 0 0;display:flex;align-items:center;gap:6px}
.parc-leg span{width:14px;height:14px;border-radius:4px;background:#FFF1D6;border:1px dashed #E0B44A;display:inline-block}
@media(min-width:900px){.pgs{grid-template-columns:1fr 1fr;align-items:start}}
.pg{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px}
.pg-pix{background:var(--ink);color:#fff;border-color:var(--ink)}
.pg-pix h3{color:var(--sun)}.pg-pix h3 s{color:#9b968c;font-size:.7em;font-weight:600}.pg-pix p{color:#d8d3c9}
.pg-h{display:flex;gap:12px;align-items:flex-start;margin-bottom:6px}
.pg-i{font-size:24px;width:48px;height:48px;border-radius:12px;background:#F2EDE2;display:grid;place-items:center;flex:none}
.pg-pix .pg-i{background:var(--sun)}
.pg h3{font-size:20px;margin:6px 0 0;font-family:Archivo,sans-serif}
.bands{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 4px}
.band{border:1.5px solid var(--line);border-radius:8px;padding:4px 10px;font-size:13px;font-weight:700;background:#fff}
.pg-tab{margin-top:10px}.pg-tab summary{cursor:pointer;font-weight:700;font-size:14px;color:var(--ink);padding:6px 0}
.pg-tab table{width:100%;border-collapse:collapse;font-size:14px;margin-top:6px}
.pg-tab th,.pg-tab td{text-align:left;padding:7px 6px;border-bottom:1px solid var(--line)}
.pg-tab th{font-size:12px;text-transform:uppercase;color:var(--muted);letter-spacing:.04em}
.pg-tab td:nth-child(3){color:var(--muted);font-size:12.5px}
@media(max-width:520px){.pg-tab td:nth-child(3),.pg-tab th:nth-child(3){display:none}}
.srvs{align-items:stretch}
.pg-info{margin:14px 0 0 18px;font-size:14px;color:var(--muted);display:grid;gap:4px}
@media(min-width:700px){.srvs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:1000px){.srvs{grid-template-columns:repeat(3,minmax(0,1fr))}}
.srv{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;display:flex;flex-direction:column;min-width:0}
.srv h3{overflow-wrap:anywhere}
.srv-capa-vazia{aspect-ratio:16/9;background:linear-gradient(135deg,#F2EDE2,#E7E1D4);display:grid;place-items:center}
.srv-capa-vazia span{font-size:56px;line-height:1}
.srv-h{display:flex;gap:12px;align-items:flex-start;margin-bottom:8px}
.srv-i{font-size:28px;line-height:1;width:48px;height:48px;border-radius:12px;background:#F2EDE2;display:grid;place-items:center;flex:none}
.srv h3{font-size:18px;margin:6px 0 2px}
.quando{font-size:13.5px;color:var(--muted)}
.srv-l{margin:10px 0 0 18px;font-size:14px;color:var(--muted);display:grid;gap:4px}
.empty{background:var(--card);border:1px dashed var(--line);border-radius:20px;padding:28px;text-align:center;color:var(--muted)}
"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'


def pixel(extra=""):
    return f"""<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL}');fbq('track','PageView');{extra}
</script><noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id={PIXEL}&ev=PageView&noscript=1"/></noscript><script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script>"""


# Script comum: origem do anúncio na mensagem do WhatsApp + evento Lead + esconder vencidos
JS = """<script>
(function(){
  var q=new URLSearchParams(location.search);var camp=q.get('utm_campaign')||q.get('utm_source')||'';
  document.querySelectorAll('a[data-wa]').forEach(function(a){
    if(camp){try{var u=new URL(a.href);var t=u.searchParams.get('text')||'';u.searchParams.set('text',t+' (origem: '+camp+')');a.href=u.toString();}catch(e){}}
    a.addEventListener('click',function(){if(window.fbq){fbq('track','Lead',{content_name:a.getAttribute('data-wa')||'geral'});}});
  });
  document.querySelectorAll('a[data-grupo]').forEach(function(a){a.addEventListener('click',function(){if(window.fbq){fbq('trackCustom','EntrarGrupo');}});});
  var hoje=new Date().toISOString().slice(0,10);
  document.querySelectorAll('[data-ida]').forEach(function(c){if(c.getAttribute('data-ida')<hoje){c.remove();}});
})();
</script>"""


FILTRO_JS = r"""<script>
(function(){
  var g=document.getElementById('grade');if(!g)return;
  var cards=[].slice.call(g.querySelectorAll('.card'));
  var q=document.getElementById('q'),de=document.getElementById('de'),ate=document.getElementById('ate'),ord=document.getElementById('ord'),vmin=document.getElementById('vmin'),vmax=document.getElementById('vmax'),res=document.getElementById('res'),vazio=document.getElementById('vazio'),dest=document.getElementById('dest');
  var mes='';
  function num(i){var v=(i.value||'').replace(/[^0-9,]/g,'').split(',')[0];return v?parseFloat(v):NaN;}
  function norm(t){return (t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();}
  function aplica(){
    var termos=norm(q.value).split(/\s+/).filter(Boolean),n=0;
    cards.forEach(function(c){
      var ida=c.dataset.ida,volta=c.dataset.volta,ok=true;
      termos.forEach(function(t){if(c.dataset.busca.indexOf(t)<0)ok=false;});
      if(dest&&dest.value&&(c.dataset.dest||'').indexOf('|'+dest.value+'|')<0)ok=false;
      if(mes&&ida.slice(0,7)!==mes)ok=false;
      if(de.value&&ida<de.value)ok=false;
      if(ate.value&&volta>ate.value)ok=false;
      var pr=parseFloat(c.dataset.preco),mi=num(vmin),ma=num(vmax);
      if(!isNaN(mi)&&pr<mi)ok=false;
      if(!isNaN(ma)&&pr>ma)ok=false;
      c.hidden=!ok;if(ok)n++;
    });
    var k=ord.value;
    cards.slice().sort(function(a,b){
      if(k==='pub')return (b.dataset.pub||'').localeCompare(a.dataset.pub||'')||a.dataset.ida.localeCompare(b.dataset.ida);
      if(k==='preco')return parseFloat(a.dataset.preco)-parseFloat(b.dataset.preco);
      if(k==='precod')return parseFloat(b.dataset.preco)-parseFloat(a.dataset.preco);
      return a.dataset.ida.localeCompare(b.dataset.ida);
    }).forEach(function(c){g.appendChild(c);});
    var filtrando=termos.length||(dest&&dest.value)||mes||de.value||ate.value||vmin.value||vmax.value;
    res.textContent=filtrando?(n+(n===1?' pacote encontrado':' pacotes encontrados')):'';
    vazio.hidden=n>0;
    try{var u=new URL(location.href);['q','destino','mes','de','ate','ord','min','max'].forEach(function(p){u.searchParams.delete(p);});
      if(q.value)u.searchParams.set('q',q.value);if(dest&&dest.value)u.searchParams.set('destino',dest.value);if(mes)u.searchParams.set('mes',mes);if(de.value)u.searchParams.set('de',de.value);if(ate.value)u.searchParams.set('ate',ate.value);if(!isNaN(num(vmin)))u.searchParams.set('min',num(vmin));if(!isNaN(num(vmax)))u.searchParams.set('max',num(vmax));if(k!=='ida')u.searchParams.set('ord',k);
      history.replaceState(null,'',u.toString());}catch(e){}
  }
  function setMes(m){mes=m;document.querySelectorAll('.fchip').forEach(function(b){b.classList.toggle('on',b.dataset.mes===m);});}
  document.querySelectorAll('.fchip').forEach(function(b){b.addEventListener('click',function(){setMes(b.dataset.mes===mes?'':b.dataset.mes);if(mes){de.value='';ate.value='';}aplica();});});
  [de,ate].forEach(function(i){i.addEventListener('change',function(){if(i.value)setMes('');aplica();});});
  q.addEventListener('input',aplica);[vmin,vmax].forEach(function(i){i.addEventListener('input',aplica);i.addEventListener('blur',function(){var n=num(i);i.value=isNaN(n)?'':n.toLocaleString('pt-BR');});});ord.addEventListener('change',aplica);if(dest)dest.addEventListener('change',aplica);
  function limpar(ev){if(ev)ev.preventDefault();q.value='';if(dest)dest.value='';de.value='';ate.value='';vmin.value='';vmax.value='';ord.value='ida';setMes('');aplica();}
  document.getElementById('limpar').addEventListener('click',limpar);document.getElementById('limpar2').addEventListener('click',limpar);
  var p=new URLSearchParams(location.search);
  if(p.get('q'))q.value=p.get('q');if(p.get('de'))de.value=p.get('de');if(p.get('ate'))ate.value=p.get('ate');if(p.get('ord'))ord.value=p.get('ord');if(p.get('min'))vmin.value=parseFloat(p.get('min')).toLocaleString('pt-BR');if(p.get('max'))vmax.value=parseFloat(p.get('max')).toLocaleString('pt-BR');
  if(p.get('mes'))setMes(p.get('mes'));
  if(p.get('destino')&&dest){var dv=norm(p.get('destino'));if([].some.call(dest.options,function(o){return o.value===dv}))dest.value=dv;else q.value=p.get('destino');}
  aplica();
})();
</script>"""


def og_foto(p):
    """Foto da prévia do link (WhatsApp, Facebook): nunca a arte do post.
    All inclusive -> foto do hotel/resort; senão foto do destino. Sempre tem uma."""
    def ok(u):
        return u and not u.lower().split("?")[0].endswith(".webp")
    hotel = p.get("hotel") or {}
    fotos_hotel = [u for u in (hotel.get("fotos") or []) if ok(u)]
    ai = "all inclusive" in (str(hotel.get("regime", "")) + " " + p.get("titulo", "")).lower()
    f = str(p.get("fotoOg") or p.get("foto", "")).strip()
    destino = ""
    if f and not f.startswith("http"):
        destino = f"https://images.pexels.com/photos/{f}/pexels-photo-{f}.jpeg?auto=compress&cs=tinysrgb&w=1200&h=630&fit=crop"
    elif ok(f):
        destino = f
    # hosts que bloqueiam servidor (WhatsApp/proxy) vão pro fim; foto do quarto conta como foto do hotel
    bloqueados = ("apiimg.iberostar.com",)
    quarto = [u for u in ((hotel.get("quarto") or {}).get("fotos") or []) if ok(u)]
    boas = [u for u in fotos_hotel + quarto if not any(b in u for b in bloqueados)]
    ordem = (boas[:4] if boas and ai else []) + [destino] + boas[:1]
    global OG_CANDS
    OG_CANDS = [u for u in ordem if u]
    for u in ordem:
        if u:
            return u
    return f"{SITE}/{p['img']}" if p.get("img") else ""


OG_MAP = {}
OG_CANDS = []


def head(title, desc, url, img):
    og_img = img if str(img).startswith("http") else (f"{SITE}/{img}" if img else f"{SITE}/img/og.jpg")
    if og_img.startswith("http") and not og_img.startswith(SITE):
        # fotos de hotel (omnibees etc.) são pesadas demais pro WhatsApp: reduz pra 1200x630 jpg leve
        # servida pelo próprio domínio (/og/<slug>.jpg -> api/og.js), já reduzida pra 1200x630
        from urllib.parse import quote
        chave = url.rstrip("/").rsplit("/", 1)[-1].split(".")[0] or "home"
        if chave.startswith("pacotes") or chave == SITE.rsplit("/", 1)[-1]:
            chave = "home"
        cands = [og_img] + [u for u in OG_CANDS if u != og_img]
        lista = []
        for u in cands:
            # pexels bloqueia o servidor: passa tudo pelo weserv (reduz e converte pra jpg)
            lista.append("https://images.weserv.nl/?url=" + quote(u, safe="") + "&w=1200&h=630&fit=cover&output=jpg&q=80")
        lista += cands[:2]
        OG_MAP[chave] = lista
        import hashlib
        og_img = f"{SITE}/og/{chave}--" + hashlib.md5(lista[0].encode()).hexdigest()[:8] + ".jpg"
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(og_img)}"><meta property="og:image:secure_url" content="{e(og_img)}"><meta property="og:image:type" content="image/jpeg">{'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if ('pexels' in og_img or '/og/' in og_img) else ''}<meta property="og:image:alt" content="{e(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{e(og_img)}"><meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#111111"><link rel="icon" type="image/png" href="/img/icone.png"><link rel="apple-touch-icon" href="/img/icone.png">
{FONTS}<style>{CSS}</style>"""


def topo():
    return f"""<header class="top"><div class="wrap"><a class="brand" href="/" aria-label="Stefanello Viagens - início"><img src="/img/logo.png" alt="Stefanello Viagens" width="178" height="40" class="logo"></a>
<a class="btn btn-wa btn-sm" data-wa="topo" href="{e(wa_link('Oi! Vim pelo site de pacotes da Stefanello Viagens e quero ajuda com uma viagem.'))}" target="_blank" rel="noopener">{WA_ICON}<span>WhatsApp</span></a></div></header>"""


def rodape():
    return f"""<footer><div class="wrap"><img src="/img/logo-branca.png" alt="Stefanello Viagens" width="160" height="36" class="logo-ft">
<p>Stefanello Viagens LTDA · CNPJ 54.630.293/0001-10 · Rua José Felice, nº 30, Centro, São João do Polêsine - RS</p>
<p><a href="{e(INSTA)}" target="_blank" rel="noopener">Instagram @stefanelloviagens</a> · <a href="https://stefanelloviagens.com.br/">stefanelloviagens.com.br</a> · <a href="{e(GRUPO)}" data-grupo target="_blank" rel="noopener">Grupo de promoções</a></p>
<p>*Valores sujeitos a disponibilidade e alteração a qualquer momento.</p></div></footer>"""


def destaque_hotel(h):
    t = (h.get('destaque') or '').strip()
    return f'<div class="h-dest">🔥 {e(t)}</div>' if t else ''


def tarifa_chip(h):
    t = (h.get('tarifa') or '').strip()
    if not t:
        return ''
    if 'não reembols' in t.lower():
        return '<span class="tarifa nr">⚠️ Tarifa do hotel não reembolsável</span>'
    data = t.split('até')[-1].strip() if 'até' in t else ''
    txt = f'✅ Hotel reembolsável: cancelamento até {data}' if data else f'✅ {t}'
    return f'<span class="tarifa ok">{e(txt)}</span>'


def dn(p, sep=' / '):
    return 'Passagem ida e volta' if p.get('noites') is None else f"{p['dias']} dias{sep}{p['noites']} noite{'s' if p['noites'] != 1 else ''}"

def pess(p):
    return p.get('pessoasTxt') or f"{p['pessoas']} pessoas"


def foto_url(p, w=1200):
    f = str(p.get("foto", "")).strip()
    if not f:
        return ""
    if f.startswith("http"):
        return f
    return f"https://images.pexels.com/photos/{f}/pexels-photo-{f}.jpeg?auto=compress&cs=tinysrgb&w={w}"


def bg_style(p, w=1200):
    u = foto_url(p, w)
    return f' style="background-image:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.15) 38%,rgba(0,0,0,.55) 70%,rgba(0,0,0,.88) 100%),url(\'{e(u)}\')"' if u else ""


def fake_art(p, w=900):
    selo = f'<span class="bf">✨ FECHA ANO DE OFERTAS</span>' if p.get("black") else '<span class="bf">PACOTE</span>'
    return f"""<div class="fake-art{' has-foto' if p.get('foto') else ''}" role="img" aria-label="{e(p['titulo'])}"{bg_style(p, w)}>{selo}<div><div class="d">{e(p['destino'].upper())}</div><div class="s">{dn(p, ' · ')} · {pess(p)}</div></div><div class="pr"><b>R$ {e(p['pix'])}</b><span>{(UN(p)+" no PIX") if UN(p) else "no PIX"} ou {p['parcelas']}x de R$ {e(p['parcela'])}</span></div></div>"""


def pub_key(p):
    return (p.get("publicado", ""), cfg["pacotes"].index(p))


def banner(ps):
    if not ps:
        return ""
    itens = []
    for p in ps:
        pub = p.get("publicado", "")
        quando = f"Postado em {pub[8:10]}/{pub[5:7]}" if pub else "Novo"
        datas = f"{p['idaTxt'].split(' (')[0]} → {p['voltaTxt'].split(' (')[0]}"
        selo = f'<span class="b-selo">{e(p["selo"])}</span>' if p.get("selo") else ""
        itens.append(f"""<article class="bn"{bg_style(p, 1600)}>
<a class="bn-link" href="/{e(p['slug'])}" aria-label="Ver o pacote {e(p['titulo'])}"></a>
<div class="bn-top"><span class="b-novo">✨ {quando}</span>{'<span class="b-bf">FECHA ANO DE OFERTAS</span>' if p.get('black') else ''}{selo}</div>
<div class="bn-info"><p class="bn-dest">{e(p['destino'])}</p><h2>{e(p['titulo'])}</h2>
<p class="bn-meta">📅 {e(datas)} · {p['dias']} dias / {p['noites']} noite{'s' if p['noites'] != 1 else ''} · {pess(p)}</p>
<p class="bn-preco"><b>R$ {e(p['pix'])}</b> no PIX <span>ou {p['parcelas']}x de R$ {e(p['parcela'])} sem juros</span></p>
<div class="bn-ctas"><a class="btn btn-sun" href="/{e(p['slug'])}">Ver o pacote →</a><a class="btn btn-wa" data-wa="banner-{e(p['slug'])}" href="{e(wa_link(msg_pacote(p)))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a><a class="btn btn-glass" href="{e(GRUPO)}" data-grupo target="_blank" rel="noopener">Entrar no grupo</a></div></div></article>""")
    return '<div class="banner">' + "".join(itens) + "</div>"


def dest_lista(p):
    import re as _r
    return [x.strip() for x in _r.split(r",\s*|\s+e\s+", p["destino"]) if x.strip()]


def card(p):
    art = fake_art(p)
    chips = (['<span class="chip bf">FECHA ANO DE OFERTAS</span>'] if p.get("black") else []) + [f'<span class="chip">{dn(p)}</span>', f'<span class="chip">{pess(p)}</span>']
    busca = sem_acento(" ".join([p["destino"], p["titulo"], p.get("chamada", "")] + [t for _, t in p["inclui"]])).lower()
    pub = p.get("publicado", "")
    pub_txt = f"{pub[8:10]}/{pub[5:7]}" if pub else ""
    return f"""<a class="card" href="/{e(p['slug'])}" data-ida="{e(p['ida'])}" data-volta="{e(p['volta'])}" data-pub="{e(pub)}" data-busca="{e(busca)}" data-dest="|{e('|'.join(sem_acento(x).lower() for x in dest_lista(p)))}|" data-preco="{e(p['pix'].replace('.','').replace(',','.'))}">{art}<div class="body"><div class="meta">{''.join(chips)}</div><h3>{e(p['titulo'])}</h3>
<p style="font-size:14px;color:var(--muted)">{f'<span class="cod">{cod_txt(p)}</span> · ' if p.get('cod') else ''}📅 {e(p['idaTxt'])} → {e(p['voltaTxt'].split(' (')[0])}</p>
<div class="price"><div class="p1"><b>R$ {e(p['pix'])}</b> {(UN(p)+" no PIX") if UN(p) else "no PIX"}</div><div class="p2">ou {p['parcelas']}x de R$ {e(p['parcela'])} sem juros</div></div><div class="foot"><span class="more">Ver o pacote →</span>{f'<span class="pub">Postado em {pub_txt}</span>' if pub_txt else ''}</div></div></a>"""


def hero_bg(ps):
    if not ps:
        return ""
    slides = []
    for i, p in enumerate(ps):
        u = foto_url(p, 1600)
        attr = f' style="background-image:url(\'{e(u)}\')"' if i == 0 else f' data-bg="{e(u)}"'
        slides.append(f'<div class="hs{" on" if i == 0 else ""}"{attr} data-dest="{e(p["destino"])}" data-href="/{e(p["slug"])}"></div>')
    first = ps[0]
    cap = f'<a class="hero-cap" id="hcap" href="/{e(first["slug"])}">📍 <b>{e(first["destino"])}</b> · ver pacote →</a>'
    return '<div class="hero-bg" aria-hidden="true">' + "".join(slides) + '</div>' + cap


HERO_JS = """<script>
(function(){var s=[].slice.call(document.querySelectorAll('.hero .hs'));if(s.length<2)return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
addEventListener('load',function(){s.forEach(function(d){if(d.dataset.bg){d.style.backgroundImage="url('"+d.dataset.bg+"')"}})});
var i=0,cap=document.getElementById('hcap');
setInterval(function(){s[i].classList.remove('on');i=(i+1)%s.length;var d=s[i];d.classList.remove('on');void d.offsetWidth;d.classList.add('on');
if(cap){cap.href=d.dataset.href;cap.querySelector('b').textContent=d.dataset.dest}},6500);
})();
</script>"""


def index():
    cards = "".join(card(p) for p in vitrine) or '<div class="empty">Novos pacotes chegando. Me chama no WhatsApp que eu te mando as ofertas de hoje.</div>'
    tem_black = any(p.get("black") for p in vitrine)
    ultimos = [x for x in sorted(vitrine, key=pub_key, reverse=True) if x.get("foto")][:3]
    meses = sorted({p["ida"][:7] for p in vitrine})
    chips_mes = "".join(f'<button type="button" class="fchip" data-mes="{m}">{MESES[int(m[5:7])-1]}/{m[2:4]}</button>' for m in meses)
    cont = {}
    for p in vitrine:
        for x in dest_lista(p):
            cont[x] = cont.get(x, 0) + 1
    opts = "".join(f'<option value="{e(sem_acento(x).lower())}">{e(x)} ({n})</option>' for x, n in sorted(cont.items(), key=lambda kv: sem_acento(kv[0]).lower()))
    filtros = f"""<form class="filtros" id="filtros" onsubmit="return false" role="search">
<label class="f-busca"><span class="sr">Buscar destino</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 2a8 8 0 0 1 6.3 12.9l5.4 5.4-1.4 1.4-5.4-5.4A8 8 0 1 1 10 2Zm0 2a6 6 0 1 0 0 12 6 6 0 0 0 0-12Z"/></svg><input id="q" type="search" placeholder="Pra onde tu quer ir? (ex.: Maceió)" autocomplete="off"></label>
<div class="f-linha f-datas"><label class="f-dest"><span class="f-rot">Destino</span><select id="dest"><option value="">Todos os destinos</option>{opts}</select></label></div>
<div class="f-linha"><span class="f-rot">Mês da viagem</span><div class="fchips"><button type="button" class="fchip on" data-mes="">Todos</button>{chips_mes}</div></div>
<div class="f-linha f-datas"><label><span class="f-rot">Viajar a partir de</span><input id="de" type="date"></label><label><span class="f-rot">Voltar até</span><input id="ate" type="date"></label>
<label class="f-rs"><span class="f-rot">Valor mínimo (PIX)</span><span class="f-din"><i>R$</i><input id="vmin" type="text" inputmode="numeric" placeholder="ex.: 3.000" autocomplete="off"></span></label><label class="f-rs"><span class="f-rot">Valor máximo (PIX)</span><span class="f-din"><i>R$</i><input id="vmax" type="text" inputmode="numeric" placeholder="ex.: 8.000" autocomplete="off"></span></label>
<label><span class="f-rot">Ordenar por</span><select id="ord"><option value="ida">Data da viagem</option><option value="pub">Postados mais recentes</option><option value="preco">Menor preço</option><option value="precod">Maior preço</option></select></label>
<button type="button" class="btn btn-ghost btn-sm" id="limpar">Limpar</button></div>
<p class="f-res" id="res" aria-live="polite"></p></form>"""
    desc = "Pacotes com aéreo, hotel e transfer saindo de Porto Alegre, com preço no PIX e parcelamento sem juros. Atendimento direto pelo WhatsApp."
    body = f"""<body>{topo()}
<section class="hero">{hero_bg(ultimos)}<div class="wrap">{'<span class="tag">✨ Fecha Ano de Ofertas</span>' if tem_black else ''}
<h1>Pacotes de viagem saindo de <em>Porto Alegre</em></h1>
<p>Aéreo, hotel e transfer no mesmo pacote, com preço no PIX ou parcelado sem juros no cartão. Tu escolhe, me chama no WhatsApp e eu cuido do resto.</p>
<div class="cta"><a class="btn btn-wa" data-wa="hero" href="{e(wa_link('Oi! Vi os pacotes no site da Stefanello Viagens e quero saber mais.'))}" target="_blank" rel="noopener">{WA_ICON}Falar no WhatsApp</a><a class="btn btn-ghost" href="{e(GRUPO)}" data-grupo target="_blank" rel="noopener">Entrar no grupo de promoções</a></div>
<div class="trust"><span>✔ <b>CNPJ</b> 54.630.293/0001-10</span><span>✔ Agência do <b>RS</b></span><span>✔ Atendimento <b>humano</b> do começo ao fim</span></div></div></section>
<main>{marquee() if tem_black else ""}<section class="sec"><div class="wrap"><h2>Pacotes com desconto</h2><p class="sub">Valores para o número de pessoas indicado em cada pacote. Tem outras datas? Me pergunta.</p>
{filtros}
<div class="grid" id="grade">{cards}</div><div class="empty" id="vazio" hidden>Nenhum pacote com esse filtro. <a href="#" id="limpar2">Limpar filtros</a> ou me chama no WhatsApp que eu procuro pra ti.</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="band"><div><h2>Quer receber as promoções primeiro?</h2><p>Entra no grupo de WhatsApp da Stefanello Viagens. Só ofertas, sem spam.</p></div><a class="btn" style="background:var(--ink);color:#fff" href="{e(GRUPO)}" data-grupo target="_blank" rel="noopener">Entrar no grupo</a></div></div></section></main>
{rodape()}{JS}{FILTRO_JS}{HERO_JS}</body></html>"""
    return head("Pacotes de viagem saindo de Porto Alegre | Stefanello Viagens", desc, SITE + "/", og_foto(vitrine[0]) if vitrine else "") + pixel() + "</head>" + body


PLANE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5Z"/></svg>'


def ano_voo(p, v):
    ida = str(p.get("ida") or "")[:4]
    volta = str(p.get("volta") or ida)[:4]
    try:
        m = int(str(v["trechos"][0]["saida"]["data"]).split("/")[1])
        mi = int(str(p.get("ida"))[5:7])
        return int(ida) if m >= mi else int(volta)
    except Exception:
        return ida or None


def dia_txt(dd, ano):
    import datetime
    try:
        d_, m_ = [int(x) for x in str(dd).split("/")[:2]]
        dt = datetime.date(int(ano), m_, d_)
        return ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"][dt.weekday()] + ", " + f"{d_:02d}/{m_:02d}"
    except Exception:
        return str(dd or "")


def voos_html(p):
    vs = p["voos"]
    ev = p.get("entreVoos")
    if ev and len(vs) == 2:
        li = "".join(f"<li>{e(x)}</li>" for x in ev.get("linhas", []))
        meio = f'<aside class="jogo-card"><span class="jg-ic">{e(ev.get("icone","⚽"))}</span><span class="tag-voo">{e(ev.get("rotulo","O JOGO"))}</span><b>{e(ev["titulo"])}</b><ul>{li}</ul></aside>'
        return '<div class="voos jogo3">' + bloco_voo(vs[0], ano_voo(p, vs[0])) + meio + bloco_voo(vs[1], ano_voo(p, vs[1])) + '</div>'
    if not any(v.get("conexaoAntes") for v in vs):
        return '<div class="voos">' + "".join(bloco_voo(v, ano_voo(p, v)) for v in vs) + '</div>'
    out, i = [], 0
    while i < len(vs):
        v = vs[i]
        if i + 1 < len(vs) and vs[i + 1].get("conexaoAntes"):
            w = vs[i + 1]
            out.append(f'<div class="vrow">{bloco_voo(v, ano_voo(p, v))}<div class="quebra">🔁 {e(w["conexaoAntes"])}</div>{bloco_voo(w, ano_voo(p, w))}</div>')
            i += 2
        else:
            out.append(f'<div class="vrow solo">{bloco_voo(v, ano_voo(p, v))}</div>')
            i += 1
    return '<div class="voos linear">' + "".join(out) + '</div>'


def bloco_voo(v, ano=None):
    trechos = []
    for i, t in enumerate(v["trechos"]):
        if i > 0 and i - 1 < len(v.get("conexoes", [])):
            trechos.append(f'<div class="conex">⏱ {e(v["conexoes"][i-1])}</div>')
        s, c = t["saida"], t["chegada"]
        ds = f'<em class="dia">{e(dia_txt(s.get("data"), ano))}</em>' if s.get("data") and ano else ""
        dc = f'<em class="dia{" mud" if c.get("data") != s.get("data") else ""}">{e(dia_txt(c.get("data"), ano))}</em>' if c.get("data") and ano else (f' <small>({e(c["data"])})</small>' if c.get("data") and c["data"] != s.get("data") else "")
        trechos.append(f"""<div class="trecho"><div class="pt">{ds}<b>{e(s['hora'])}</b><span class="iata">{e(s['iata'])}</span><span>{e(s['cidade'])}</span><small>{e(s['aeroporto'])}</small></div>
<div class="linha"><span>{PLANE}</span><small>{e(t['duracao'])}<br>{e(t.get('voo',''))}</small></div>
<div class="pt fim">{dc}<b>{e(c['hora'])}</b><span class="iata">{e(c['iata'])}</span><span>{e(c['cidade'])}</span><small>{e(c['aeroporto'])}</small></div></div>""")
    bag = "".join(f"<li>🧳 {e(b)}</li>" for b in v.get("bagagem", []))
    return f"""<article class="voo"><header><span class="tag-voo">{e(v['tipo'])}</span><b>{e(v['data'])}</b><span class="cia">{e(v['cia'])}</span></header>
<p class="resumo">{e(v.get('resumo',''))}</p>{''.join(trechos)}<ul class="bag">{bag}</ul></article>"""


def galeria(fotos, alt, gid):
    if not fotos:
        return ""
    itens = "".join(f'<button type="button" class="ft" data-g="{gid}" data-i="{i}" aria-label="Ver foto {i+1} de {e(alt)}"><img src="{e(u)}" alt="{e(alt)} - foto {i+1}" loading="lazy"></button>' for i, u in enumerate(fotos))
    return f'<div class="gal" data-fotos="{e(json.dumps(fotos))}" id="{gid}">{itens}</div>'


def marquee():
    item = '<span>FECHA ANO DE OFERTAS</span><i>✦</i><span>STEFANELLO VIAGENS</span><i>✦</i>'
    return '<div class="mq" aria-label="Fecha Ano de Ofertas Stefanello Viagens"><div class="mq-t" aria-hidden="true">' + item * 12 + '</div></div>'


def nav_det(p):
    itens = []
    if p.get("rota"): itens.append('<a href="#mapa">🗺️ Mapa</a>')
    if p.get("itinerario"): itens.append('<a href="#roteiro">🗓️ Dia a dia</a>')
    if p.get("voos"): itens.append('<a href="#voos">✈️ Voos</a>')
    if p.get("hotel"): itens.append('<a href="#hotel">🏨 Hotel e quarto</a>')
    if p.get("hoteis"): itens.append('<a href="#hotel">🏨 Hotéis</a>')
    if p.get("servicos"): itens.append('<a href="#servicos">🚐 Transfer e passeios</a>')
    if p.get("pagamento"): itens.append('<a href="#pagamento">💳 Pagamento</a>')
    if not itens: return ""
    return '<div class="navdet"><span>Veja os detalhes abaixo:</span>' + "".join(itens) + '</div>'


def UN(p):
    return p.get("precoUnid") or ("por pessoa" if p.get("precoPorPessoa") else "")

import re as _re
def _num(t): return float(t.replace('.','').replace(',','.'))
def _br(v): return f"{v:,.2f}".replace(',','X').replace('.',',').replace('X','.')
def _div_rs(txt, n):
    return _re.sub(r'R\$ ?([\d.]+(?:,\d{2})?)', lambda m: 'R$ ' + _br(_num(m.group(1)) / n), txt)

def nao_inclui_html(p):
    ni = p.get("naoInclui")
    if not ni or isinstance(ni, str): return ""
    return '<p class="ni-t">Não inclui</p><ul class="inc ni">' + "".join(f"<li><span>❌</span><span>{e(x)}</span></li>" for x in ni) + "</ul>"

def pagamento_por_pessoa(pg, n):
    import copy as _c
    q = _c.deepcopy(pg)
    px = q.get("pix")
    if px and px.get("descontoPorPessoa"):
        por = _num(px["por"]); de = _num(px["de"]) if px.get("de") else None
        px["por"] = _br(por / n)
        if de: px["de"] = _br(de / n)
        px["texto"] = f"Cada pessoa paga R$ {px['por']} no PIX ou depósito, já com desconto, à vista." + (f" No cartão, a parte de cada pessoa fica em R$ {px['de']}." if de else "")
    elif px:
        cheio = _num(px["de"]) if px.get("de") else _num(px["por"])
        px["por"] = _br(cheio / n)
        px.pop("de", None)
        px["texto"] = (f"No pagamento por pessoa não tem desconto no PIX: cada pessoa paga a sua parte pelo valor cheio, R$ {px['por']}, igual ao parcelado no cartão. "
                       "O desconto no PIX vale só no pagamento único, com o pacote todo pago de uma vez.")
    for c in q.get("cartoes", []):
        c["resumo"] = _div_rs(c.get("resumo", ""), n)
        for x in c.get("parcelas", []):
            x["valor"] = _br(_num(x["valor"]) / n)
            if x.get("total"): x["total"] = _br(_num(x["total"]) / n)
    for o in q.get("outras", []):
        o["resumo"] = _div_rs(o.get("resumo", ""), n)
        if o.get("texto"): o["texto"] = _div_rs(o["texto"], n)
    return q

def bloco_pagamento(pg, n=1, pessoas_txt=""):
    if n and n > 1:
        un = _paineis_pg(pg, "u")
        pp = _paineis_pg(pagamento_por_pessoa(pg, n), "p")
        info = "".join(f"<li>{e(x)}</li>" for x in pg.get("info", []))
        return ('<section class="det" id="pagamento"><h2>💳 Formas de pagamento</h2>'
                '<div class="mtabs" role="tablist" aria-label="Como pagar">'
                '<button type="button" role="tab" class="mtab on" id="mtu" aria-controls="mpu" aria-selected="true">💰 Pagamento único</button>'
                '<button type="button" role="tab" class="mtab" id="mtp" aria-controls="mpp" aria-selected="false">👥 Pagamento por pessoa</button></div>'
                f'<div role="tabpanel" id="mpu" aria-labelledby="mtu"><p class="mt-leg">Valor total do pacote ({e(pessoas_txt or str(n) + " pessoas")}), pago por uma pessoa só.</p>{un}</div>'
                f'<div role="tabpanel" id="mpp" aria-labelledby="mtp" hidden><p class="mt-leg">Cada uma das {n} pessoas paga a sua parte, do jeito que preferir.</p>{pp}</div>'
                + (f'<ul class="pg-info">{info}</ul>' if info else '')
                + '<p class="aviso">Condições da cotação atual. Na hora da reserva eu te confirmo tudo pelo WhatsApp.</p></section>')
    return ('<section class="det" id="pagamento"><h2>💳 Formas de pagamento</h2>' + _paineis_pg(pg, "")
            + (f'<ul class="pg-info">' + "".join(f"<li>{e(x)}</li>" for x in pg.get("info", [])) + '</ul>' if pg.get("info") else '')
            + '<p class="aviso">Condições da cotação atual. Na hora da reserva eu te confirmo tudo pelo WhatsApp.</p></section>')

def _paineis_pg(pg, px_id):
    tabs, paineis = [], []
    def add(rotulo, html):
        i = len(tabs)
        tabs.append(f'<button type="button" role="tab" class="ptab{" on" if i == 0 else ""}" id="pt{px_id}{i}" aria-controls="pp{px_id}{i}" aria-selected="{"true" if i == 0 else "false"}">{rotulo}</button>')
        paineis.append(f'<div class="pp" role="tabpanel" id="pp{px_id}{i}" aria-labelledby="pt{px_id}{i}"{"" if i == 0 else " hidden"}>{html}</div>')
    px = pg.get("pix")
    if px:
        de = f'<s>R$ {e(px["de"])}</s> ' if px.get("de") else ""
        add("⚡ PIX", f"""<div class="pg pg-pix"><div class="pg-h"><span class="pg-i">⚡</span><div><span class="tag-voo">PIX à vista</span><h3>{de}R$ {e(px['por'])}</h3></div></div>{f'<p>{e(px["texto"])}</p>' if px.get('texto') else ''}</div>""")
    for c in pg.get("cartoes", []):
        bands = "".join(f'<span class="band">{e(b)}</span>' for b in c.get("bandeiras", []))
        ps = c.get("parcelas", [])
        celulas = "".join(f'<li class="{"ac" if x.get("obs","").startswith("com") else ""}"><b>{x["n"]}x</b> R$ {e(x["valor"])}{"<small>total R$ " + e(x["total"]) + "</small>" if x.get("obs","").startswith("com") else ""}</li>' for x in ps)
        tem_ac = any(x.get("obs","").startswith("com") for x in ps)
        tabela = (f'<ul class="parc">{celulas}</ul>' + ('<p class="parc-leg"><span></span> com acréscimo</p>' if tem_ac else '')) if celulas else ""
        rot = c.get("nome", "Cartão").replace(" e ", " / ")
        add(f"💳 {e(rot)}", f"""<div class="pg"><div class="pg-h"><span class="pg-i">💳</span><div><span class="tag-voo">{e(c.get('nome','Cartão de crédito'))}</span><h3>{e(c.get('resumo',''))}</h3></div></div>{f'<div class="bands">{bands}</div>' if bands else ''}{tabela}</div>""")
    for o in pg.get("outras", []):
        add(f"{o.get('icone','💰')} {e(o.get('nome',''))}", f"""<div class="pg"><div class="pg-h"><span class="pg-i">{o.get('icone','💰')}</span><div><span class="tag-voo">{e(o.get('nome',''))}</span><h3>{e(o.get('resumo',''))}</h3></div></div>{f'<p>{e(o["texto"])}</p>' if o.get('texto') else ''}</div>""")
    return '<div class="ptabs" role="tablist" aria-label="Formas de pagamento">' + "".join(tabs) + '</div>' + "".join(paineis)


def mapa_hotel(h):
    """Botão 'Abrir mapa' ao lado do endereço; o mapa abre num modal (iframe só carrega ao abrir)."""
    from urllib.parse import quote
    q = h.get("mapa") or (h.get("nome", "") + ", " + (h.get("endereco", "") or "").replace(" · ", ", "))
    if not q.strip(", "):
        return ("", "")
    qq = quote(q)
    nome = e(h.get("nome", ""))
    return (f'<button type="button" class="btn-mapa" onclick="var d=document.getElementById(\'dmapa\');var f=d.querySelector(\'iframe\');if(!f.src)f.src=f.dataset.src;d.showModal()">📍 Abrir mapa</button>', f'<dialog class="dmapa" id="dmapa" onclick="if(event.target===this)this.close()"><header><b>📍 {nome}</b><button type="button" aria-label="Fechar" onclick="this.closest(\'dialog\').close()">✕</button></header>'
            f'<iframe title="Localização de {nome}" referrerpolicy="no-referrer-when-downgrade" data-src="https://maps.google.com/maps?q={qq}&z=14&output=embed"></iframe>'
            f'<footer><a href="https://www.google.com/maps/search/?api=1&query={qq}" target="_blank" rel="noopener">Abrir no app do Google Maps →</a></footer></dialog>')

def regime_box(h):
    r = h.get("regimeDetalhe")
    if not r:
        return ""
    ok = "".join(f"<li>{e(x)}</li>" for x in r.get("inclui", []))
    no = "".join(f"<li>{e(x)}</li>" for x in r.get("naoInclui", []))
    cls = "reg ai" if r.get("ai") else "reg"
    return (f'<div class="{cls}"><h3>🍽️ {e(r.get("titulo",""))}</h3>' + (f'<p class="rs">{e(r["resumo"])}</p>' if r.get("resumo") else '')
            + f'<div class="reg-g"><div><h4>Está incluso</h4><ul class="ok">{ok}</ul></div>'
            + (f'<div><h4>Não está incluso</h4><ul class="no">{no}</ul></div>' if no else '') + '</div></div>')


def comparativo(p):
    g = p.get("grupo")
    if not g or not p.get("comparar"):
        return ""
    sib = sorted([x for x in cfg["pacotes"] if x.get("grupo") == g], key=lambda x: x.get("opcao", 0))
    varia = len({x.get("pessoasTxt") for x in sib}) > 1
    rows = []
    for x in sib:
        h = x.get("hotel") or {}
        ai = (h.get("regimeDetalhe") or {}).get("ai")
        atual = ' class="atual"' if x["slug"] == p["slug"] else ''
        ver = "📍 vendo agora" if atual else f'<a href="/{e(x["slug"])}">Ver opção →</a>'
        rows.append(f'<tr{atual}><td class="c-op"><b>Opção {x.get("opcao")}</b><br>{e(x["destino"])}{'<br><span class="rg intl">🌎 Internacional</span>' if x.get("internacional") else ''}</td><td class="c-ho" data-l="Hotel">{e(h.get("nome",""))}</td><td class="c-rg" data-l="Alimentação"><span class="rg{" ai" if ai else ""}">{e(h.get("regime",""))}</span></td><td class="c-dt" data-l="Datas">{e(x["idaTxt"])} → {e(x["voltaTxt"])}<br><small>{x["noites"]} noite{"s" if x["noites"] != 1 else ""}</small></td><td class="c-vl" data-l="Valor"><b>R$ {e(x["pix"])}</b><br><small>no PIX · ou {x["parcelas"]}x R$ {e(x["parcela"])}</small>{f'<br><span class="rg pess">👥 {e(x.get("pessoasTxt",""))}</span>' if varia else ''}</td><td class="c-ver">{ver}</td></tr>')
    return ('<section class="det" id="comparar"><h2>⚖️ Compare as opções</h2><div class="cmp"><table><thead><tr><th>Opção</th><th>Hotel</th><th>Alimentação</th><th>Datas</th><th>Valor (' + ("total" if varia else e(p.get("pessoasTxt") or "total")) + ')</th><th></th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></div></section>')


def bloco_rota(p):
    r = p.get("rota")
    if not r:
        return ""
    pts = [{"n": x["n"], "nome": x["nome"], "lat": x["lat"], "lng": x["lng"], "quando": x.get("quando", ""), "noites": x.get("noites", 0), "txt": x.get("txt", "")} for x in r]
    lis = "".join(f'<li data-i="{i}"><span class="pn">{x["n"]}</span><div><b>{e(x["nome"])}</b><small>{e(x.get("quando",""))}{" · " + str(x["noites"]) + (" noite" if x["noites"] == 1 else " noites") if x.get("noites") else " · passeio"}</small></div></li>' for i, x in enumerate(r))
    js = ("<script>(function(){var P=" + json.dumps(pts, ensure_ascii=False) + ";"
          "function go(){if(!window.L){return setTimeout(go,150)}var m=L.map('mapa-rota',{scrollWheelZoom:false,dragging:!L.Browser.mobile,tap:false});"
          "L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:18,attribution:'&copy; OpenStreetMap'}).addTo(m);"
          "var ll=P.map(function(p){return[p.lat,p.lng]});L.polyline(ll,{color:'#141414',weight:4,dashArray:'8 8',opacity:.85}).addTo(m);"
          "var mk=P.map(function(p){var ic=L.divIcon({className:'pin',html:'<div class=\"pin-n'+(p.noites?'':' d')+'\">'+p.n+'</div>',iconSize:[34,34],iconAnchor:[17,17]});"
          "return L.marker([p.lat,p.lng],{icon:ic}).addTo(m).bindPopup('<b>'+p.n+'. '+p.nome+'</b><br>'+p.quando+(p.noites?' · '+p.noites+(p.noites>1?' noites':' noite'):'')+'<br>'+p.txt)});"
          "m.fitBounds(L.latLngBounds(ll).pad(.12));"
          "document.querySelectorAll('.paradas li').forEach(function(li){li.addEventListener('click',function(){var i=+li.dataset.i;document.querySelectorAll('.paradas li').forEach(function(x){x.classList.remove('on')});li.classList.add('on');m.flyTo(ll[i],11,{duration:.8});mk[i].openPopup();document.getElementById('mapa-rota').scrollIntoView({behavior:'smooth',block:'center'})})})}"
          "go()})();</script>")
    return ('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">'
            '<script defer src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>'
            '<section class="det" id="mapa"><h2>🗺️ O caminho da viagem</h2><p>Toque nos números pra ver cada parada no mapa. Amarelo é onde o grupo dorme; branco é passeio.</p>'
            f'<div class="rota"><div id="mapa-rota" role="img" aria-label="Mapa do roteiro"></div><ol class="paradas">{lis}</ol></div></section>' + js)


def bloco_itinerario(p):
    it = p.get("itinerario")
    if not it:
        return ""
    dias = []
    for d in it:
        img = f'<img class="dia-img" src="{e(d["foto"])}" alt="{e(d["titulo"])}" loading="lazy">' if d.get("foto") else ""
        dias.append(f'<article class="dia"><div class="dia-h"><div class="dia-n"><small>DIA</small>{d["dia"]}</div><div><h3>{e(d["titulo"])}</h3><span>{e(d["data"])} · {e(d["cidade"])}</span></div></div>{img}<p class="dia-txt">{e(d["texto"])}</p></article>')
    return ('<section class="det" id="roteiro"><h2>🗓️ Roteiro dia a dia</h2><div class="dias">' + "".join(dias)
            + '</div><p class="aviso">Roteiro de referência da operadora. A ordem dos passeios pode mudar conforme a maré e a organização do guia.</p></section>')


def bloco_hoteis(p):
    hs = p.get("hoteis")
    if not hs:
        return ""
    cards = []
    for i, h in enumerate(hs):
        cards.append(f'<article class="hc"><div class="hc-h"><span class="pn">{i+1}</span><div><h3>{e(h["nome"])}</h3><span>{e(h["cidade"])} · {h["noites"]} {"noite" if h["noites"] == 1 else "noites"} · {e(h["checkin"])} a {e(h["checkout"])}</span></div></div>'
                     f'<div class="hc-b"><div class="hfacts"><span>🍽️ {e(h.get("regime",""))}</span><span>🛏️ {e(h.get("quarto",""))}</span></div><p>{e(h.get("descricao",""))}</p></div>{galeria(h.get("fotos", []), h["cidade"], "gh" + str(i))}</article>')
    return ('<section class="det" id="hotel"><h2>🏨 Onde o grupo fica</h2><div class="hoteis">' + "".join(cards)
            + f'</div><p class="aviso">{e(p.get("hoteisAviso",""))} As fotos mostram o destino.</p></section>')

def detalhes(p):
    out = []
    if p.get("black"):
        out.append(marquee())
    out.append(comparativo(p))
    out.append(bloco_rota(p))
    out.append(bloco_itinerario(p))
    if p.get("voos"):
        out.append('<section class="det" id="voos"><h2>✈️ Voos do pacote</h2>' + voos_html(p) + '<p class="aviso">Horários e números de voo da cotação atual. A companhia pode alterar até o embarque; a gente te avisa qualquer mudança.</p></section>')
    out.append(bloco_hoteis(p))
    h = p.get("hotel")
    if h:
        q = h.get("quarto") or {}
        com = "".join(f"<li>{e(c)}</li>" for c in q.get("comodidades", []))
        out.append(f"""<section class="det" id="hotel"><h2>🏨 Hospedagem</h2>
<div class="hot"><div><h3>{e(h['nome'])}</h3><p class="hmeta">{e(h.get('endereco',''))}{mapa_hotel(h)[0]}</p>{mapa_hotel(h)[1]}
<div class="hfacts"><span><b>{h.get('noites','')}</b> noites</span><span>🍽️ {e(h.get('regime',''))}</span><span>Check-in {e(h.get('checkin',''))}</span><span>Check-out {e(h.get('checkout',''))}</span>{tarifa_chip(h)}</div>{destaque_hotel(h)}
<p>{e(h.get('descricao',''))}</p>{regime_box(h)}</div></div>
{galeria(h.get('fotos', []), h['nome'], 'gh')}
<div class="quarto"><div><span class="tag-voo">Quarto</span><h3>{e(q.get('nome',''))}</h3><p>{e(q.get('descricao',''))}</p><ul class="com">{com}</ul></div>
{galeria(q.get('fotos', []), q.get('nome','quarto'), 'gq')}</div></section>""")
    if p.get("servicos"):
        cards = []
        algum_foto = any(sv.get("fotos") for sv in p["servicos"])
        for si, sv in enumerate(p["servicos"]):
            info = "".join(f"<li>{e(x)}</li>" for x in sv.get("info", []))
            fts = sv.get("fotos") or []
            capa = ""
            if fts:
                mais = f'<span class="srv-n">📷 {len(fts)} fotos</span>' if len(fts) > 1 else ""
                capa = f'<div class="srv-capa" id="gs{si}" data-fotos="{e(json.dumps(fts))}"><button type="button" class="ft" data-g="gs{si}" data-i="0" aria-label="Ver fotos de {e(sv["nome"])}"><img src="{e(fts[0])}" alt="{e(sv["nome"])}" loading="lazy">{mais}</button></div>'
            elif algum_foto:
                # capa neutra pra manter os cards alinhados quando outro serviço tem foto
                capa = f'<div class="srv-capa srv-capa-vazia" aria-hidden="true"><span>{sv.get("icone","")}</span></div>'
            cards.append(f"""<article class="srv{' com-foto' if capa else ''}">{capa}<div class="srv-h"><span class="srv-i">{sv.get('icone','')}</span><div><span class="tag-voo">{e(sv['tipo'])}</span><h3>{e(sv['nome'])}</h3>{f'<p class="quando">🗓️ {e(sv["quando"])}</p>' if sv.get('quando') else ''}</div></div><p>{e(sv.get('descricao',''))}</p>{f'<ul class="srv-l">{info}</ul>' if info else ''}</article>""")
        out.append('<section class="det" id="servicos"><h2>🚐 Transfer, passeios e mais</h2><div class="srvs">' + "".join(cards) + '</div><p class="aviso">Dias e horários dos passeios conforme a programação do receptivo. Confirmamos tudo contigo antes da viagem.</p></section>')
    pg = p.get("pagamento")
    if pg:
        _n = 1 if (p.get('precoPorPessoa') or 'crian' in (p.get('pessoasTxt') or '').lower()) else (p.get('pessoas') or 1)
        out.append(bloco_pagamento(pg, _n, p.get('pessoasTxt', '')))
    if out:
        out.append('<div id="lb" class="lb" hidden><button type="button" class="lb-x" aria-label="Fechar">✕</button><button type="button" class="lb-p" aria-label="Foto anterior">‹</button><img alt=""><button type="button" class="lb-n" aria-label="Próxima foto">›</button></div>')
    return "".join(out)


PT_JS = """<script>
(function(){[].slice.call(document.querySelectorAll('.ptabs,.mtabs')).forEach(function(g){var ts=[].slice.call(g.querySelectorAll(':scope > [role=tab]'));
function sel(t){ts.forEach(function(x){var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});}
ts.forEach(function(t,i){t.addEventListener('click',function(){sel(t);});t.addEventListener('keydown',function(ev){var k=ev.key==='ArrowRight'?1:ev.key==='ArrowLeft'?-1:0;if(k){var n=ts[(i+k+ts.length)%ts.length];n.focus();sel(n);}});});});
})();
</script>"""


LB_JS = """<script>
(function(){var lb=document.getElementById('lb');if(!lb)return;var img=lb.querySelector('img'),fotos=[],i=0;
function show(){img.src=fotos[i];}
document.addEventListener('click',function(ev){var b=ev.target.closest('.ft');if(b){fotos=JSON.parse(document.getElementById(b.dataset.g).dataset.fotos);i=+b.dataset.i;show();lb.hidden=false;return;}
if(ev.target.closest('.lb-x')||ev.target===lb){lb.hidden=true;img.src='';}
if(ev.target.closest('.lb-n')){i=(i+1)%fotos.length;show();}
if(ev.target.closest('.lb-p')){i=(i-1+fotos.length)%fotos.length;show();}});
document.addEventListener('keydown',function(ev){if(lb.hidden)return;if(ev.key==='Escape'){lb.hidden=true}if(ev.key==='ArrowRight'){i=(i+1)%fotos.length;show()}if(ev.key==='ArrowLeft'){i=(i-1+fotos.length)%fotos.length;show()}});
})();
(function(){
function ruim(im){return !im.naturalWidth||(im.naturalWidth<=300&&im.naturalHeight<=300&&im.naturalWidth===im.naturalHeight);}
function testa(u){return new Promise(function(r){var im=new Image();im.onload=function(){r(!ruim(im))};im.onerror=function(){r(false)};im.src=u;});}
document.querySelectorAll('[data-fotos]').forEach(function(box){
  var fotos=JSON.parse(box.dataset.fotos||'[]');
  Promise.all(fotos.map(testa)).then(function(ok){
    var boas=fotos.filter(function(_,k){return ok[k]});
    if(boas.length===fotos.length)return;
    box.dataset.fotos=JSON.stringify(boas);
    if(!boas.length){box.remove();return;}
    if(box.classList.contains('srv-capa')){
      var im=box.querySelector('img');if(im)im.src=boas[0];
      var n=box.querySelector('.srv-n');if(n){if(boas.length>1)n.textContent='📷 '+boas.length+' fotos';else n.remove();}
      return;
    }
    var k=0;box.querySelectorAll('.ft').forEach(function(b){var im=b.querySelector('img');var j=boas.indexOf(im?im.getAttribute('src'):'');if(j<0){b.remove();}else{b.dataset.i=k++;}});
  });
});
})();
</script>"""


def seletor_opcoes(p):
    g = p.get("grupo")
    if not g:
        return ""
    sib = sorted([x for x in cfg["pacotes"] if x.get("grupo") == g], key=lambda x: x.get("opcao", 0))
    opts = "".join(f'<option value="/{e(x["slug"])}"{" selected" if x["slug"] == p["slug"] else ""}>Opção {x.get("opcao")}: {e(x.get("opcaoNome", ""))} · R$ {e(x["pix"])} {"por pessoa no PIX" if x.get("precoPorPessoa") else "no PIX"}</option>' for x in sib)
    return f'<label class="opc"><span>📋 Este orçamento tem {len(sib)} opções. Escolhe qual ver:</span><select onchange="location.href=this.value" aria-label="Opções do orçamento">{opts}</select></label>'


def pagina_roteiro(p):
    """Página de roteiro personalizado (dia a dia, vídeos, atrações) com pagamento só no fim."""
    url = f"{SITE}/{p['slug']}"
    msg = msg_pacote(p)
    inc = "".join(f"<li><span>{i}</span><span>{e(t)}</span></li>" for i, t in p["inclui"])
    vids = "".join(f'<div class="vid"><video controls playsinline preload="none" poster="/{e(v["poster"])}"><source src="/{e(v["src"])}" type="video/mp4"></video><p>🎬 {e(v["titulo"])}</p></div>' for v in p.get("videos", []))
    def tag(g):
        cls = "tg ref" if g.startswith("Refei") else "tg"
        return f' <span class="{cls}">{e(g)}</span>'
    def item(it):
        hora, txt, tags = it[0], it[1], it[2:]
        return f"<li><b>{e(hora)}</b><span>{e(txt)}{''.join(tag(g) for g in tags)}</span></li>"
    dias = []
    for d in p["roteiro"]:
        itens = "".join(item(it) for it in d["itens"])
        img = f'<img class="dia-img" src="/{e(d["foto"])}" alt="{e(d["titulo"])}" loading="lazy">' if d.get("foto") else ""
        dias.append(f'<article class="dia"><div class="dia-h"><div class="dia-n"><small>DIA</small>{d["n"]}</div><div><h3>{e(d["titulo"])}</h3><span>{e(d["data"])}</span></div></div>{img}<ul class="tl">{itens}</ul></article>')
    FALLBACK = "this.onerror=null;this.src='/img/aparecida/santuario-entrada.jpg'"
    def card_at(a):
        link = f'<a href="{e(a["link"])}" target="_blank" rel="noopener">Saiba mais →</a>' if a.get("link") else ""
        return f'<article class="at"><img src="{e(a["foto"])}" alt="{e(a["nome"])}" loading="lazy" onerror="{FALLBACK}"><div><h3>📍 {e(a["nome"])}</h3><p>{e(a["texto"])}</p>{link}</div></article>'
    atr = "".join(card_at(a) for a in p.get("atracoes", []))
    h = p["hotel"]
    pg = p["pagamento"]
    ops = []
    for i, o in enumerate(pg["opcoes"]):
        if i: ops.append('<div class="ou">OU</div>')
        ops.append(f'<div class="op"><span class="tag-voo">{e(o["rotulo"])}</span><div class="v">{e(o["valor"])}</div><small>{e(o["obs"])}</small></div>')
    info = "".join(f"<li>{e(x)}</li>" for x in pg.get("info", []))
    rb = p.get("reembolso")
    reemb = f'<div class="reemb"><b class="t">🔁 {e(rb["titulo"])}</b><p>{e(rb["texto"])}</p></div>' if rb else ""
    desc = f"{p['titulo']}: {p['dias']} dias / {p['noites']} noite{'s' if p['noites'] != 1 else ''}, {p['idaTxt']} a {p['voltaTxt']}, saindo de Porto Alegre."
    vc = f"fbq('track','ViewContent',{{content_name:{json.dumps(p['titulo'])},content_ids:[{json.dumps(p['slug'])}],content_type:'product'}});"
    body = f"""<body>{topo()}
<main class="wrap"><a class="back" href="/">← Todos os pacotes</a>
<section class="rt-hero" style="background-image:url('/{e(p['capa'])}')"><div class="in"><span class="chip">{e(p.get('etiqueta','ROTEIRO PERSONALIZADO'))}</span>{f'<span class="selo">{e(p["selo"])}</span>' if p.get('selo') else ''}
<h1>{e(p['titulo'])}</h1><p>{e(p['chamada'])}</p>{cod_chips(p)}</div></section>
<div class="rt-grid"><div>
<div class="facts"><div class="fact"><b>{p['dias']} dias</b><span>{p['noites']} noite{'s' if p['noites'] != 1 else ''}</span></div><div class="fact"><b>{e(p['datasCurto'])}</b><span>{e(p['ano'])}</span></div><div class="fact"><b>Saída</b><span>{e(p.get('saida') or 'Porto Alegre')}</span></div></div>
<div class="box"><h2>O roteiro inclui</h2><ul class="inc">{inc}</ul><p class="nao">{e(p.get('naoInclui',''))}</p></div></div>
<div><div class="box datas"><h2>Datas</h2><p>📅 <span><b>Ida:</b> {e(p['idaTxt'])}</span></p><p>📅 <span><b>Retorno:</b> {e(p['voltaTxt'])}</span></p></div>
<div class="ctas"><a class="btn btn-wa" data-wa="{e(p['slug'])}" href="{e(wa_link(msg))}" target="_blank" rel="noopener">{WA_ICON}Quero esse roteiro</a></div></div></div>
{f'<section class="det" id="videos"><h2>🎬 Veja como é</h2><div class="vids">{vids}</div></section>' if vids else ''}
<section class="det" id="roteiro"><h2>🗓️ Roteiro dia a dia</h2><div class="dias">{''.join(dias)}</div><p class="aviso">Horários de referência; podem ser ajustados conforme o agendamento das visitas.</p></section>
<section class="det" id="atracoes"><h2>⛪ Os passeios do roteiro</h2><div class="atr">{atr}</div></section>
<section class="det" id="galeria"><h2>📸 Visitas monitoradas no Santuário</h2><p>{e(p.get('galeriaTxt',''))}</p>{galeria(p.get('galeria', []), 'Visita monitorada no Santuário Nacional', 'gv')}</section>
<section class="det" id="voos"><h2>✈️ Voos</h2>{voos_html(p)}<p class="aviso">Horários da cotação atual. A companhia pode alterar até o embarque; a gente te avisa qualquer mudança.</p></section>
<section class="det" id="hotel"><h2>🏨 Hospedagem</h2><div class="hot"><div><h3>{e(h['nome'])}</h3><p class="hmeta">{e(h.get('endereco',''))}{mapa_hotel(h)[0]}</p>{mapa_hotel(h)[1]}
<div class="hfacts"><span><b>{h['noites']}</b> noites</span>{f'<span>🛏️ {e(h["acomodacao"])}</span>' if h.get('acomodacao') else ''}<span>Check-in {e(h['checkin'])}</span><span>Check-out {e(h['checkout'])}</span>{f'<span class="refs">🍽️ <b>{e(h["refeicoes"])}</b></span>' if h.get('refeicoes') else ''}</div><p>{e(h.get('descricao',''))}</p></div></div>{galeria(h.get('fotos', []), h['nome'], 'gh')}</section>
{f'<section class="det" id="info"><div class="box"><h2>ℹ️ Informações importantes das visitas</h2><ul class="pg-info">{"".join(f"<li>{e(x)}</li>" for x in p["infoVisitas"])}</ul></div></section>' if p.get('infoVisitas') else ''}
<section class="det" id="pagamento"><div class="pay"><h2>💳 Investimento</h2>{''.join(ops)}{pixbox(p)}{reemb}<ul>{info}</ul></div>
<div class="ctas" style="margin-top:16px"><a class="btn btn-wa" data-wa="{e(p['slug'])}-fim" href="{e(wa_link(msg))}" target="_blank" rel="noopener">{WA_ICON}Quero reservar</a></div>
<p class="aviso">*Valores sujeitos a disponibilidade e alteração a qualquer momento. O valor só fica garantido na reserva.</p>
<p class="po">Stefanello Viagens · 📲 WhatsApp bit.ly/stefanelloviagenswhats · 📸 instagram.com/stefanelloviagens<br><span style="font-weight:400">Roteiro completo: {e(url)}</span></p></section>
</main>{rodape()}{JS}{LB_JS}</body></html>"""
    robots = '<meta name="robots" content="noindex">' if not p.get("inicial", True) else ""
    return head(f"{p['titulo']} | Stefanello Viagens", desc, url, p.get("fotoOg", "")) + robots + pixel(vc) + "</head>" + body


def pagina(p):
    if p.get("tipo") == "roteiro":
        return pagina_roteiro(p)
    url = f"{SITE}/{p['slug']}"
    msg = msg_pacote(p)
    media = fake_art(p, 1400)
    inc = "".join(f"<li><span>{i}</span><span>{e(t)}</span></li>" for i, t in p["inclui"])
    selo = f'<span class="selo">{e(p["selo"])}</span>' if p.get("selo") else ""
    outras = (f'<a class="outras cp-link" href="/{e(p["campanha"])}#datas">📆 {e(p["outrasDatas"])} <b>Ver todas as datas →</b></a>' if p.get("campanha") else f'<div class="outras">📆 {e(p["outrasDatas"])} Me chama que eu te mando as opções.</div>') if p.get("outrasDatas") else ""
    desc = f"{p['titulo']}: {dn(p)} para {pess(p)}. Saindo de Porto Alegre, com atendimento da Stefanello Viagens."
    vc = f"fbq('track','ViewContent',{{content_name:{json.dumps(p['titulo'])},content_ids:[{json.dumps(p['slug'])}],content_type:'product'}});"
    body = f"""<body class="has-sticky">{topo()}
<main class="wrap"><a class="back" href="/">← Todos os pacotes</a>
<div class="pk"><div class="media">{media}</div>
<div><span class="chip bf">{'✨ FECHA ANO DE OFERTAS' if p.get('black') else 'PACOTE'}</span>{selo}
{cod_chips(p)}{seletor_opcoes(p)}<h1>{e(p['titulo'])}</h1><p class="lead">{e(p['chamada'])}</p>{nav_det(p)}
<div class="facts"><div class="fact"><b>{p['pessoas']}</b><span>{e(p.get('pessoasTxt') or 'pessoas')}</span></div><div class="fact"><b>{(str(p['dias'])+' dias') if p.get('noites') is not None else 'Ida e volta'}</b><span>{(str(p['noites'])+(' noite' if p['noites']==1 else ' noites')) if p.get('noites') is not None else 'só passagem'}</span></div>{f'<div class="fact"><b>Saída</b><span>{e(p.get("saida") or "Porto Alegre")}</span></div>' if p.get('voos') else '<div class="fact"><b>Só</b><span>hospedagem</span></div>'}</div>
<div class="box datas"><h2>Datas</h2><p>📅 <span><b>{'Ida' if p.get('voos') else 'Check-in'}:</b> {e(p['idaTxt'])}</span></p><p>📅 <span><b>{'Retorno' if p.get('voos') else 'Check-out'}:</b> {e(p['voltaTxt'])}</span></p></div>
<div class="box"><h2>O pacote inclui</h2><ul class="inc">{inc}</ul>{nao_inclui_html(p)}</div>
<div class="pbox"><span class="lbl">{'PREÇO FECHA ANO' if p.get('black') else 'INVESTIMENTO'}</span><div class="row"><div><div class="v">R$ {e(p['pix'])}</div><small>{(UN(p)+", ") if UN(p) else ""}já com desconto no PIX</small></div><div class="ou">OU</div><div><div class="v">{p['parcelas']}x R$ {e(p['parcela'])}</div><small>{(UN(p)+", ") if UN(p) else ""}sem juros no cartão</small></div></div>{'<a class="pg-link" href="#pagamento">Ver todas as formas de pagamento →</a>' if p.get('pagamento') else ''}</div>
{outras}
<div class="ctas"><a class="btn btn-wa" data-wa="{e(p['slug'])}" href="{e(wa_link(msg))}" target="_blank" rel="noopener">{WA_ICON}Quero esse pacote</a>
<a class="btn btn-ghost" href="{e(GRUPO)}" data-grupo target="_blank" rel="noopener">Entrar no grupo de promoções</a></div>
<p class="aviso">*Valores sujeitos a disponibilidade e alteração a qualquer momento. O valor só fica garantido na reserva.</p><a class="role" href="#voos">👇 Role pra baixo: tem todos os detalhes do pacote</a></div></div>{detalhes(p)}</main>
<div class="sticky"><div class="t">{e(p['destino'])}<br><b>R$ {e(p['pix'])}</b> {UN(p) or "no PIX"}</div><a class="btn btn-wa" data-wa="{e(p['slug'])}-barra" href="{e(wa_link(msg))}" target="_blank" rel="noopener">{WA_ICON}Quero</a></div>
{rodape()}{JS}{LB_JS}{PT_JS}</body></html>"""
    robots = '<meta name="robots" content="noindex">' if not p.get("inicial", True) else ""
    return head(f"{p['titulo']} | Stefanello Viagens", desc, url, og_foto(p) or p.get("img", "")) + robots + pixel(vc) + "</head>" + body


# limpa páginas antigas geradas
for f in ROOT.glob("*.html"):
    f.unlink()
(ROOT / "index.html").write_text(index(), encoding="utf-8")
for p in ativos:
    (ROOT / f"{p['slug']}.html").write_text(pagina(p), encoding="utf-8")
for _c in cfg.get("campanhas", []):
    _ps = [p for p in ativos if p.get("cod") in _c["pacotes"]]
    if _ps:
        exec(open(ROOT / "campanha.py", encoding="utf-8").read())
        (ROOT / f"{_c['slug']}.html").write_text(pagina_campanha(_c, _ps), encoding="utf-8")
(ROOT / "api" / "og-map.json").write_text(json.dumps(OG_MAP, ensure_ascii=False, indent=0), encoding="utf-8")
print("ativos:", [p["slug"] for p in ativos])
print("so por link:", [p["slug"] for p in ativos if not p.get("inicial", True)])
