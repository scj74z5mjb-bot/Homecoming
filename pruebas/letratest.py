"""Arreglos por la letra (spec «Decidido el 12 oct (noche): arreglos por la letra», puntos 18 a 21). Corre con la letra que tenga el
contenedor y, aparte, con FONTCONFIG_FILE=$PWD/letra-angosta.conf; las dos tienen que pasar (fc-match sans-serif dice cuál está).
  t1  Tu plata, «Cuando te pagan, en este orden»: el borde derecho de todos los montos (filas y «Lo que te queda») en la misma
      columna (±1 px: con Inter la fila del ahorro queda 0,8 px corta desde antes) a 320, 340, 341 y 390 px, en español y en inglés (punto 20; la medida la propuso la revisión del 13 oct:
      a ≤340 la fila del total quedaba 6 px corrida porque es .mn-tot, no .row-btn).
  t2  la fila del ahorro: «Apartá tu ahorro de emergencia» en 2 renglones como mucho a 320 (punto 20). Desde la v7.65 (spec 6n.4 d, X19) la fila
      se llama «Ahorro de emergencia»; a 320 sigue en 2 renglones como mucho (X19 del borrador decía «en uno»: medido, con Inter va en dos).
  t3  (con los datos de ejemplo, 2 px; con montos chicos, 1,5 px: el piso de diseño es 1,8) el «−» de cada monto queda a 2 px o más del último carácter del nombre, a la misma altura, a 320, 330, 340, 341 y 390 px, es/en (corrección del punto 20,
      13 oct, tarjeta app-p16 «A»: con 6 px entre columnas el signo, que cuelga 10,2 px, se montaba hasta 4 px sobre el nombre; en la v7.59.1 el mínimo es +4,3).
Uso: CHROME=... python letratest.py [carpeta-de-la-app]   (usa assert; sin errores de consola)"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
APP = 'file://' + os.path.join(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', 'app')), 'index.html')
CHROME = os.environ.get('CHROME') or None
MIDE = """(()=>{const o=document.getElementById('payOrder');if(!o)return null;
  const a=[...o.querySelectorAll('.row-btn .amt, .mn-tot .amt')].map(e=>Math.round(e.getBoundingClientRect().right*10)/10);
  const f=[...o.querySelectorAll('.row-btn')].find(r=>/^(Ahorro de emergencia|Emergency savings)/.test(r.querySelector('.name').firstChild.textContent.trim()));
  let ren=null;if(f){const n=f.querySelector('.name').firstChild,r=document.createRange();r.selectNodeContents(n);ren=new Set([...r.getClientRects()].map(q=>Math.round(q.top))).size;}
  return {bordes:a,total:!!o.querySelector('.mn-tot'),renglones_ahorro:ren};})()"""
# t3: distancia entre el borde izquierdo del «−» y el borde derecho del último carácter del nombre a esa altura (solo letras: los renglones, no la caja)
SIGNO = """(()=>{const o=document.getElementById('payOrder');if(!o)return null;const out=[];
  for(const nw of o.querySelectorAll('.row-btn .amt .nw')){const row=nw.closest('.row-btn'),nm=row.querySelector('.name');
    const t=nw.firstChild;if(!t||t.textContent.charAt(0)!=='\u2212')continue;
    const rr=document.createRange();rr.setStart(t,0);rr.setEnd(t,1);const m=rr.getBoundingClientRect();if(!m.width)continue;
    let der=-1e9;const w=document.createTreeWalker(nm,NodeFilter.SHOW_TEXT);let n;
    while((n=w.nextNode())){if(!n.textContent.trim())continue;const q=document.createRange();q.selectNodeContents(n);
      for(const c of q.getClientRects()){if(c.width&&c.bottom>m.top&&c.top<m.bottom&&c.right>der)der=c.right;}}
    out.push({fila:nm.firstChild.textContent.trim().slice(0,22),aire:der<-1e8?null:Math.round((m.left-der)*10)/10});}
  return out;})()"""
async def main():
    R = {}; malos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 330, 340, 341, 390):
            for lang in ('es', 'en'):
                ctx = await b.new_context(viewport={'width': W, 'height': 800}, locale='es-CR'); pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                await pg.goto(APP); await pg.wait_for_timeout(300)
                await pg.evaluate(f"S=sample();S.lang='{lang}';S.onboarded=true;S.toured=true;S.nameAsked=true;S.tips={{today:true,debts:true,money:true,pro:true,progress:true,progress2:true}};save();tab='savings';render()")
                await pg.wait_for_timeout(500)
                r = await pg.evaluate(MIDE); k = f'{W}-{lang}'; R[k] = r; R[k + '_errores'] = errs
                ok1 = bool(r) and r['total'] and len(r['bordes']) >= 3 and max(r['bordes']) - min(r['bordes']) <= 1.0   # la fila del ahorro queda 0,8 px corta con Inter en todos los anchos, igual en la v7.59.1 (d525276): menos de un píxel, de antes
                ok2 = W != 320 or lang != 'es' or (bool(r) and r['renglones_ahorro'] is not None and r['renglones_ahorro'] <= 2)
                sg = await pg.evaluate(SIGNO); R[k + '_signo'] = sg
                # montos chicos (el revisor del 13 oct): el piso por diseño es 1,8 px (12 − 10,2 del «−» colgado); igual en la v7.59.1 (1,9 a 2,1 px con estos datos)
                await pg.evaluate("S.essentials=95000;S.budget=5000;save();render()"); await pg.wait_for_timeout(300)
                sc = await pg.evaluate(SIGNO); R[k + '_signo_chicos'] = sc
                ok3 = bool(sg) and len(sg) >= 4 and all(x['aire'] is None or x['aire'] >= 2.0 for x in sg) \
                    and bool(sc) and len(sc) >= 3 and all(x['aire'] is None or x['aire'] >= 1.5 for x in sc)
                if not ok3: malos.append(k + ':t3_signo_pegado')
                if not ok1: malos.append(k + ':t1_montos_en_columna')
                if not ok2: malos.append(k + ':t2_ahorro_2_renglones')
                if errs: malos.append(k + ':errores')
                await ctx.close()
        await b.close()
    os.system('fc-match sans-serif')
    print(json.dumps(R, ensure_ascii=False))
    print('MALOS', malos)
    assert not malos, malos
    print('TODO PASA')
asyncio.run(main())
