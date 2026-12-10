// node artes/render.js  -> renderiza cada linha de artes/pedido.txt ("arquivo.html saida.png")
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
const linhas=fs.readFileSync(path.join(__dirname,'pedido.txt'),'utf8').split('\n').map(s=>s.trim()).filter(s=>s&&!s.startsWith('#'));
for(const l of linhas){const [src,out,h]=l.split(/\s+/); await pg.setViewportSize({width:1080,height:parseInt(h||'1350')});
 await pg.goto('file://'+path.join(__dirname,src),{waitUntil:'networkidle',timeout:60000}).catch(e=>console.log('goto',e.message));
 await pg.evaluate(()=>document.fonts.ready);
 await pg.waitForFunction(()=>!document.getElementById('map')||window.MAP_OK,{timeout:30000}).catch(()=>console.log('mapa sem load'));
 await pg.waitForTimeout(2500);
 await pg.screenshot({path:path.join(__dirname,'..','carrosseis',out)});console.log('ok',out);}
await b.close();})();
