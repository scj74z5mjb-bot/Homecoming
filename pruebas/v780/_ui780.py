"""_ui780.py · tocar y leer las hojas por lo que dicen (6u.6 solo da ids para la tarjeta; las hojas se reconocen por sus textos de 6u.5). No es una prueba."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import esperar, norm, toca_afuera  # noqa: E402,F401

HOJA_JS = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const R=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10]};
  const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
  const sh=document.getElementById('sheet');const abierta=!!sh&&sh.classList.contains('open');
  const cf=document.getElementById('confirm');
  if(!abierta)return {abierta:false,confirmacion:!!cf&&cf.classList.contains('open')};
  const h=sh.querySelector('h3,h2');
  const bot=[...sh.querySelectorAll('button,[role=button],[data-action],a')].filter(vis).map(b=>({texto:N(b.textContent),aria:b.getAttribute('aria-label')||'',pressed:b.getAttribute('aria-pressed'),r:R(b),tag:b.tagName,
    borde:getComputedStyle(b).borderTopWidth,borde_color:getComputedStyle(b).borderTopColor,fondo:getComputedStyle(b).backgroundColor,clase:b.className}));
  const cam=[...sh.querySelectorAll('input,textarea')].filter(vis).map(i=>({id:i.id,valor:i.value,ph:i.placeholder||'',r:R(i),amt:i.hasAttribute('data-amt'),modo:i.inputMode}));
  return {abierta:true,titulo:h?N(h.textContent):'',texto:N(sh.innerText),botones:bot,campos:cam,r:R(sh),scroll:sh.scrollHeight,alto:sh.clientHeight,
    filas:[...sh.querySelectorAll('.row-btn')].filter(vis).map(b=>({texto:N(b.textContent),monto:N((b.querySelector('.amt')||{}).textContent),r:R(b)})),
    text:getComputedStyle(document.documentElement).getPropertyValue('--text').trim()}}"""


async def hoja(pg):
    return await pg.evaluate(HOJA_JS)


async def tarjeta_fuera(pg):
    """v8, fila 35 (spec 6v8.1): True si #bgCard está fuera de la pantalla (.tp-fuera); sus cajitas, «Otros» y las puertas viven en la hoja «Lo básico»."""
    return await pg.evaluate("()=>{const b=document.getElementById('bgCard');return !!b&&b.classList.contains('tp-fuera')}")


async def tocar(pg, texto, exacto=True, dentro='#sheet', espera=500):
    """Toca, dentro de `dentro`, lo más chico que se puede tocar y dice `texto` (igual si exacto, o que lo contiene). True si lo encontró.
    v8, fila 35: con dentro='#bgCard' y la tarjeta fuera de la pantalla, lo busca donde lo ve la persona: en la hoja «Lo básico» que abre «Tu mes»."""
    if dentro.startswith('#bgCard') and await tarjeta_fuera(pg):
        if not await abrir_lo_basico(pg):
            return False
        dentro = '#sheet'
    ok = await pg.evaluate("""([T,ex,dentro])=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const raiz=document.querySelector(dentro)||document;
      const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
      const c=[...raiz.querySelectorAll('button,[role=button],[data-action],[data-bg],a,label')].filter(b=>vis(b)&&(ex?N(b.textContent)===T:N(b.textContent).includes(T)));
      const m=c.filter(b=>!c.some(o=>o!==b&&b.contains(o)));document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));
      if(!m.length)return false;m[0].setAttribute('data-v780','1');m[0].scrollIntoView({block:'center'});return true}""", [texto, exacto, dentro])
    if ok:
        await pg.click('[data-v780="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'))")
        await esperar(pg, espera)
    return ok


async def escribir(pg, i, valor, espera=150):
    """Escribe en el campo número i (de los visibles de la hoja)."""
    ok = await pg.evaluate("""(i)=>{const sh=document.getElementById('sheet');const c=[...sh.querySelectorAll('input,textarea')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0});
      document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(!c[i])return false;c[i].setAttribute('data-v780','1');c[i].scrollIntoView({block:'center'});return true}""", i)
    if ok:
        await pg.fill('[data-v780="1"]', str(valor))
        await pg.evaluate("()=>document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'))")
        await esperar(pg, espera)
    return ok


async def teclear(pg, i, texto, espera=150):
    """Escribe en el campo número i como una persona: lo toca, borra lo que traiga y teclea tecla por tecla (pg.keyboard.type), no de un golpe."""
    ok = await pg.evaluate("""(i)=>{const sh=document.getElementById('sheet');const c=[...sh.querySelectorAll('input,textarea')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0});
      document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(!c[i])return false;c[i].setAttribute('data-v780','1');c[i].scrollIntoView({block:'center'});return true}""", i)
    if ok:
        await pg.click('[data-v780="1"]')
        await pg.keyboard.press('Control+A')
        await pg.keyboard.press('Backspace')
        await pg.keyboard.type(str(texto))
        await pg.evaluate("()=>document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'))")
        await esperar(pg, espera)
    return ok


async def afuera(pg, espera=500):
    await toca_afuera(pg, position={'x': 100, 'y': 8})
    await esperar(pg, espera)


async def cerrar_todo(pg, espera=250):
    """Cierra lo que haya abierto (hojas y confirmación) sin tocar nada de la pantalla."""
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}")
    await esperar(pg, espera)


async def tocar_fila(pg, i=0, espera=500):
    """Toca la fila número i (.row-btn visible) de la hoja abierta."""
    ok = await pg.evaluate("""(i)=>{const sh=document.getElementById('sheet');const f=[...sh.querySelectorAll('.row-btn')].filter(e=>e.getBoundingClientRect().width>0);
      document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(!f[i])return false;f[i].setAttribute('data-v780','1');f[i].scrollIntoView({block:'center'});return true}""", i)
    if ok:
        await pg.click('[data-v780="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'))")
        await esperar(pg, espera)
    return ok


async def tocar_48(pg, n=0, espera=500):
    """Toca el botón número n de 48 × 48 px de la hoja (el del color de «Cuánto va a cada grupo»; el círculo de «Color de…»)."""
    ok = await pg.evaluate("""(n)=>{const sh=document.getElementById('sheet');const f=[...sh.querySelectorAll('button,[role=button],[data-action]')].filter(e=>{const r=e.getBoundingClientRect();return Math.abs(r.width-48)<1.6&&Math.abs(r.height-48)<1.6});
      document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(!f[n])return false;f[n].setAttribute('data-v780','1');f[n].scrollIntoView({block:'center'});return true}""", n)
    if ok:
        await pg.click('[data-v780="1"]')
        await pg.evaluate("()=>document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'))")
        await esperar(pg, espera)
    return ok


async def confirmar(pg, espera=500):
    """Acepta la pregunta de confirmación de la app (#confirmYes)."""
    await pg.click('#confirmYes')
    await esperar(pg, espera)


async def abrir_lo_basico(pg, espera=500):
    """v8, fila 35 (spec 6v8.1): #bgCard sale de la pantalla y sus cajitas viven en la hoja «Lo básico». La abre como la persona: Tu plata › «Tu mes» ›
    la fila «Lo básico». True si quedó abierta con las filas de las cajitas."""
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}if(tab!=='savings'){tab='savings';render(true)}}")
    await esperar(pg, 200)
    sel = '#payOrder > button.row-btn[data-action="ess"], #payOrder > button.row-btn[data-action="bg-go"]'
    if not await pg.locator(sel).count():
        return False
    await pg.locator(sel).first.scroll_into_view_if_needed()
    await pg.locator(sel).first.click()
    await esperar(pg, espera)
    return await pg.evaluate("()=>sheetOpen()&&!!document.querySelector('#sheetBody .tp-rows > .row-btn[data-tp-src]')")


async def tocar_en_tarjeta(pg, sel, espera=500):
    """Toca `sel` (algo de #bgCard, por ejemplo '#bgOther'). Con la tarjeta fuera de la pantalla (v8, fila 35), la fila de la hoja «Lo básico» que lo
    copia (data-tp-src = sel; su toque pasa al original)."""
    if await tarjeta_fuera(pg):
        assert await abrir_lo_basico(pg), 'fila 35: tocar «Lo básico» en «Tu mes» no abrió la hoja con las cajitas'
        fila = pg.locator(f'#sheetBody [data-tp-src="{sel}"]')
        assert await fila.count() == 1, f'fila 35: la hoja «Lo básico» no tiene la fila de {sel}'
        await fila.scroll_into_view_if_needed()
        await fila.click()
    else:
        await pg.locator(sel).scroll_into_view_if_needed()
        await pg.click(sel)
    await esperar(pg, espera)


async def textos_cajitas(pg):
    """El texto de cada cajita de grupo como lo ve la persona: en la tarjeta (v7.114) o, con la tarjeta fuera (v8, fila 35), en las filas de la hoja
    «Lo básico» (la abre desde «Tu mes» y la cierra)."""
    if not await tarjeta_fuera(pg):
        return await pg.evaluate("()=>[...document.querySelectorAll('#bgCard [data-g]')].map(c=>c.innerText)")
    if not await abrir_lo_basico(pg):
        return []
    t = await pg.evaluate("""()=>[...document.querySelectorAll('#bgCard .bg-caj > button.cajita[data-g]')].map(c=>{const f=document.querySelector('#sheetBody .tp-rows > .row-btn[data-tp-src="#'+c.id+'"]');return f?f.innerText:''})""")
    await cerrar_todo(pg)
    return t


async def tocar_caja(pg, gid, espera=500):
    """Toca la cajita del grupo `gid`. Con la tarjeta a la vista (v7.114, o el recorrido del PRO), en la tarjeta; con la tarjeta fuera (v8, fila 35),
    por donde la toca la persona: la hoja «Lo básico» y la fila que copia esa cajita (su toque pasa a la cajita escondida)."""
    fuera = await pg.evaluate("()=>{const b=document.getElementById('bgCard');return !!b&&b.classList.contains('tp-fuera')}")
    if not fuera:
        await pg.locator(f'#bgCard [data-g="{gid}"]').scroll_into_view_if_needed()
        await pg.click(f'#bgCard [data-g="{gid}"]')
        await esperar(pg, espera)
        return
    assert await abrir_lo_basico(pg), 'fila 35: tocar «Lo básico» en «Tu mes» no abrió la hoja con las cajitas'
    cid = await pg.evaluate("(g)=>{const c=document.querySelector('#bgCard [data-g=\"'+g+'\"]');return c?c.id:null}", gid)
    assert cid, f'fila 35: la tarjeta no tiene la cajita {gid}'
    fila = pg.locator(f'#sheetBody .tp-rows > .row-btn[data-tp-src="#{cid}"]')
    assert await fila.count() == 1, f'fila 35: la hoja «Lo básico» no tiene la fila de {gid}'
    await fila.scroll_into_view_if_needed()
    await fila.click()
    await esperar(pg, espera)


async def estado_s(pg):
    """Lo que hay guardado en S (copia plana)."""
    return await pg.evaluate("()=>JSON.parse(JSON.stringify({ess:S.essentials,pro:S.pro||null,cur:S.cur,payday:S.payday}))")


async def restaurar_archivo(pg, cambios, tocar_texto=None, espera=700):
    """Restaura un archivo de respaldo como lo hace la persona: Ajustes → el archivo → la confirmación. El archivo parte de sample() de la app
    (ya sirve para okFile) con `cambios` encima; `tocar_texto(texto_json)` puede cambiar el JSON ya escrito (por ejemplo para meter un «__proto__»
    propio, que json.dumps de un dict no puede escribir). Devuelve {'aviso': el toast, 'confirmo': si la app pidió confirmar}."""
    import json, tempfile
    d = await pg.evaluate("()=>{const d=sample();d.onboarded=true;d.toured=true;d.tips={today:1,debts:1,money:1,progress:1,savings:1};return d}")
    d.update(cambios)
    texto = json.dumps(d, ensure_ascii=False)
    if tocar_texto:
        texto = tocar_texto(texto)
    f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8')
    f.write(texto); f.close()
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}shSettings()}"); await esperar(pg, 400)
    await pg.evaluate("()=>{const t=document.getElementById('toast');if(t){t.textContent=''}}")
    await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 500)
    confirmo = await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
    if confirmo:
        await confirmar(pg, espera)
    aviso = await pg.evaluate("()=>{const t=document.getElementById('toast');return t?t.textContent.trim():''}")
    os.unlink(f.name)
    return {'aviso': aviso, 'confirmo': confirmo}
