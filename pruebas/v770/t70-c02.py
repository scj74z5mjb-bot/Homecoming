"""t70-c02 · spec 6q.4 4–7, R2, R2b, R11, N1, N11, 70-Q9, 70-Q10: anotar un gasto tocando la pantalla.

  - «Pegar lo del banco» con un aviso copiado (navigator.clipboard.readText de prueba): se anota el monto de R2, se abre la hoja del gasto con el
    comercio de título (con esc(): «<img onerror>» se ve como texto y no corre), el monto, la fecha y los cuatro grupos; el grupo marcado es el
    del último gasto de ese comercio (proLastK); «Ya cuenta.» con grupo y «Ya cuenta, sin grupo.» sin grupo; tocar el marcado lo deja Sin grupo.
  - «Quitar» pregunta «¿Quitar este gasto de {amount}?» y al decir que sí lo quita; «Cancelar» no.
  - Un aviso sin monto abre «Anotar a mano» con «No encontramos el monto…»; con la app en $ no lee nada y abre «Anotar a mano» con pf_onlycrc.
  - Sin permiso para leer lo copiado (readText falla), la hoja de P5 con su frase; lo pegado en el cuadro pasa por R2.
  - «Anotar a mano»: «6450» con «Comida» guarda 6450 en Comida, se cierra y sale «Anotado: ₡6,450»; «0.40» con la app en $ no se anota (el campo se sacude).
  - «Esta semana»: las filas del más nuevo al más viejo; tocar una abre su hoja.
Falla con la v7.66 (no hay PRO). Mutantes: m47 (sin esc() en el título), m48 (el grupo no viene marcado), m49 (Quitar sin preguntar).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, money

H = datetime.date(2026, 10, 20)
CLIP = r"""(x)=>{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{readText:()=>x===null?Promise.reject(new Error('no')):Promise.resolve(x)}});}"""
HOJA = r"""()=>{const b=document.getElementById('sheetBody'),q=s=>b.querySelector(s);return {open:document.getElementById('sheet').classList.contains('open'),
  h3:q('h3')?q('h3').textContent:null,img:!!b.querySelector('img'),txt:b.innerText.replace(/\s+/g,' ').trim(),on:[...b.querySelectorAll('.pf-grid .chip.on')].map(x=>x.dataset.k),
  hint:q('.pf-ghint')?q('.pf-ghint').textContent:null,n:S.pro&&S.pro.g?S.pro.g.length:0,last:S.pro&&S.pro.g&&S.pro.g.length?S.pro.g[S.pro.g.length-1]:null,
  confirm:document.getElementById('confirm').classList.contains('open'),ctext:document.getElementById('confirmText').textContent,toast:document.getElementById('toast').textContent,
  T:{hg:t('pf_a_hint_g'),h:t('pf_a_hint'),noread:t('pf_noread'),crc:t('pf_onlycrc'),ph:t('pf_paste_hint'),hand:t('pf_hand')}};}"""
AVISO = 'Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA <img src=x onerror="window.__x=1">. Gracias'


async def tocar(pg, sel, ms=600):
    await pg.click(sel); await pg.wait_for_timeout(ms)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    prev = gasto(9, '2026-10-01', 1000, 'gus', 'SODA <IMG SRC=X ONERROR="WINDOW.__X=1">')
    await poner(pg, est_pro([prev]))
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(600)
    if not await pg.evaluate("()=>typeof proOn==='function'"):
        R['ok_hay'] = False; await ctx.close(); return R
    await pg.evaluate(CLIP, AVISO)
    await tocar(pg, '#view [data-action=pf-paste]', 900)
    a = await pg.evaluate(HOJA)
    R['info_pegar'] = {k: a[k] for k in ('h3', 'txt', 'on', 'hint', 'last')}
    R['ok_pegar'] = (a['open'] and a['n'] == 2 and a['last']['a'] == 6450 and a['last']['src'] == 'pegado' and a['last']['k'] == 'gus'
                     and a['h3'] == 'SODA <IMG SRC=X ONERROR="WINDOW.__X=1">' and not a['img'] and money(6450) in a['txt'] and a['on'] == ['gus'] and a['hint'] == a['T']['hg'])
    R['ok_esc'] = not a['img'] and await pg.evaluate("()=>!window.__x")
    await tocar(pg, '#sheetBody [data-action=pf-k][data-k=gus]')
    b = await pg.evaluate(HOJA)
    R['ok_desmarcar'] = b['on'] == [] and b['hint'] == b['T']['h'] and b['last']['k'] == '' and b['last']['g'] == 'q'
    await tocar(pg, '#sheetBody [data-action=pf-k][data-k=com]')
    c = await pg.evaluate(HOJA)
    R['ok_comida'] = c['on'] == ['com'] and c['last']['g'] == 'b'
    await tocar(pg, '#sheetBody [data-action=pf-rm]')
    d = await pg.evaluate(HOJA)
    R['ok_quitar_pregunta'] = d['confirm'] and money(6450) in d['ctext'] and d['n'] == 2
    await tocar(pg, '[data-action=confirm-no]')
    R['ok_quitar_no'] = (await pg.evaluate(HOJA))['n'] == 2
    await tocar(pg, '#sheetBody [data-action=pf-rm]'); await tocar(pg, '[data-action=confirm-yes]', 800)
    e = await pg.evaluate(HOJA)
    R['ok_quitar_si'] = e['n'] == 1 and not e['open']
    # sin monto
    await pg.evaluate(CLIP, 'Hola, sin monto aquí')
    await tocar(pg, '#view [data-action=pf-paste]', 900)
    f = await pg.evaluate(HOJA)
    R['ok_sin_monto'] = f['open'] and f['h3'] == f['T']['hand'] and f['T']['noread'] in f['txt'] and f['n'] == 1
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # sin permiso: la hoja de P5 y lo pegado pasa por R2
    await pg.evaluate(CLIP, None)
    await tocar(pg, '#view [data-action=pf-paste]', 900)
    g = await pg.evaluate(HOJA)
    R['ok_p5'] = g['open'] and g['T']['ph'] in g['txt'] and await pg.evaluate("()=>!!document.getElementById('pfTxt')")
    await pg.fill('#pfTxt', '₡3 200 en BUS')
    await tocar(pg, '#sheetBody [data-action=pf-paste-add]', 800)
    h = await pg.evaluate(HOJA)
    R['ok_p5_anota'] = h['n'] == 2 and h['last']['a'] == 3200 and h['h3'] == 'BUS'
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # a mano
    await tocar(pg, '#view [data-action=pf-hand]')
    await pg.fill('#pfAmt', '6450')
    await tocar(pg, '#sheetBody [data-action=pf-hk][data-k=com]', 200)
    await tocar(pg, '#sheetBody [data-action=pf-hand-add]', 500)
    i = await pg.evaluate(HOJA)
    R['ok_mano'] = i['n'] == 3 and i['last']['a'] == 6450 and i['last']['k'] == 'com' and i['last']['src'] == 'mano' and not i['open'] and money(6450) in i['toast']
    # «Esta semana»: del más nuevo al más viejo; tocar abre la hoja
    await pg.evaluate("()=>{S.pro.g.push({id:'gz',d:'2026-10-19',a:777,k:'',g:'q',m:'',src:'mano'});save();render();}"); await pg.wait_for_timeout(500)
    await tocar(pg, '#view [data-action=pf-wk]')
    orden = await pg.evaluate("()=>[...document.querySelectorAll('#pfWkList [data-action=pf-g]')].map(b=>b.dataset.id)")
    R['info_semana'] = orden
    R['ok_semana'] = len(orden) == 3 and orden[-1] == 'gz'
    await tocar(pg, '#pfWkList [data-action=pf-g]')
    j = await pg.evaluate(HOJA)
    R['ok_semana_toca'] = j['open'] and bool(j['on'] or j['hint'])
    await ctx.close()
    # en dólares: no lee nada; «0.40» no se anota, «3.75» guarda 4
    ctx, pg, e2 = await nueva(390, 844, reloj=reloj_de(H))
    await poner(pg, est_pro([], cur='$', salary=2000, essentials=800))
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(600)
    await pg.evaluate(CLIP, 'CRC 6,450.00 en SODA')
    await tocar(pg, '#view [data-action=pf-paste]', 900)
    k = await pg.evaluate(HOJA)
    R['ok_dolares'] = k['open'] and k['T']['crc'] in k['txt'] and k['n'] == 0
    await pg.fill('#pfAmt', '0.40'); await tocar(pg, '#sheetBody [data-action=pf-hand-add]', 400)
    R['ok_dolares_040'] = (await pg.evaluate(HOJA))['n'] == 0 and await pg.evaluate("()=>document.getElementById('pfAmt').classList.contains('shake')")
    await pg.fill('#pfAmt', '3.75'); await tocar(pg, '#sheetBody [data-action=pf-hand-add]', 400)
    l = await pg.evaluate(HOJA)
    R['ok_dolares_375'] = l['n'] == 1 and l['last']['a'] == 4
    R['errores'] = errs + e2
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-c02', caso)
