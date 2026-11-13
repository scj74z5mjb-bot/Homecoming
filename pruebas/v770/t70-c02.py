"""t70-c02 · spec 6q.4 4–7, R2, R2b, R11, N1, N11, 70-Q9, 70-Q10, al día con 6u.3 y 6u.4 (v7.80): anotar un gasto tocando la pantalla.

Cambios con 6u: los grupos de la hoja del gasto y de «Anotar a mano» son los 5 y «Otros» al final (2 × 3, 6u.3); sin grupo es «Otros» (B3) y tocar el marcado lo deja en
«Otros»; la pista sin grupo es la nueva pf_a_hint (6u.3, copiada del spec); «Esta semana» salió y la lista de los gastos de «Otros» (6u.4 pantalla 2b, la fila #bgOther) la
reemplaza: del más nuevo al más viejo, con el título «Otros», el total, y cada fila abre la hoja del gasto. Los k son los nuevos (B3). El estado trae los grupos guardados (B0).

  - «Pegar lo del banco» con un aviso copiado (navigator.clipboard.readText de prueba): se anota el monto de R2, se abre la hoja del gasto con el
    comercio de título (con esc(): «<img onerror>» se ve como texto y no corre), el monto, la fecha y los cuatro grupos; el grupo marcado es el
    del último gasto de ese comercio (proLastK); «Ya cuenta.» con grupo y «Ya cuenta, sin grupo.» sin grupo; tocar el marcado lo deja Sin grupo.
  - «Quitar» pregunta «¿Quitar este gasto de {amount}?» y al decir que sí lo quita; «Cancelar» no.
  - Un aviso sin monto abre «Anotar a mano» con «No encontramos el monto…»; con la app en $ no lee nada y abre «Anotar a mano» con pf_onlycrc.
  - Sin permiso para leer lo copiado (readText falla), la hoja de P5 con su frase; lo pegado en el cuadro pasa por R2.
  - Desde la v7.80.2 (spec 6u.8 a): el botón abre siempre la hoja de P5 y no llama readText (ok_sin_leer); el aviso se pega en el cuadro.
  - «Anotar a mano»: «6450» con «Comida» guarda 6450 en Comida, se cierra y sale «Anotado: ₡6,450»; «0.40» con la app en $ no se anota (el campo se sacude).
  - La lista de «Otros» (6u.4 pantalla 2b): las filas del más nuevo al más viejo; tocar una abre su hoja.
Falla con la v7.70.4 (los grupos de la hoja del gasto son otros y no hay #bgOther). Mutantes: m47 (sin esc() en el título), m48 (el grupo no viene marcado), m49 (Quitar sin
preguntar), b14 (tocar el marcado no lo deja en «Otros»).
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, money

H = datetime.date(2026, 10, 20)
CLIP = r"""(x)=>{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{readText:()=>{window.__rt=(window.__rt||0)+1;return x===null?Promise.reject(new Error('no')):Promise.resolve(x);}}});}"""
HOJA = r"""()=>{const b=document.getElementById('sheetBody'),q=s=>b.querySelector(s);return {open:document.getElementById('sheet').classList.contains('open'),
  h3:q('h3')?q('h3').textContent:null,img:!!b.querySelector('img'),txt:b.innerText.replace(/\s+/g,' ').trim(),on:[...b.querySelectorAll('.pf-grid .chip.on')].map(x=>x.dataset.k),
  hint:q('.pf-ghint')?q('.pf-ghint').textContent:null,n:S.pro&&S.pro.g?S.pro.g.length:0,last:S.pro&&S.pro.g&&S.pro.g.length?S.pro.g[S.pro.g.length-1]:null,
  confirm:document.getElementById('confirm').classList.contains('open'),ctext:document.getElementById('confirmText').textContent,toast:document.getElementById('toast').textContent,
  chips:[...b.querySelectorAll('.pf-grid .chip')].map(x=>x.dataset.k),T:{hg:t('pf_a_hint_g'),h:t('pf_a_hint'),noread:t('pf_noread'),crc:t('pf_onlycrc'),ph:t('pf_paste_hint'),hand:t('pf_hand')}};}"""
HINT_OTROS = {'es': 'Si no elegís grupo, va a «Otros».', 'en': "If you don't pick a group, it goes to Other."}   # 6u.3, «Textos que cambian» (pf_a_hint)
SEIS = ['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros']
AVISO = 'Compra aprobada el 05/10/2026 CRC 6,450.00 en SODA <img src=x onerror="window.__x=1">. Gracias'


PERDIDOS = []


async def tocar(pg, sel, ms=600):
    # un toque que no encuentra su botón (la pantalla no quedó como debía) se anota en ok_toques en vez de tumbar el caso: así un mutante lo agarra por un valor, no por una excepción
    try:
        await pg.click(sel, timeout=4000)
    except Exception:
        PERDIDOS.append(sel)
    await pg.wait_for_timeout(ms)


async def caso(nueva):
    R = {}
    del PERDIDOS[:]
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    prev = gasto(9, '2026-10-01', 1000, 'gustos', 'SODA <IMG SRC=X ONERROR="WINDOW.__X=1">')
    await poner(pg, est_pro([prev], grp='auto'))
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(600)
    if not await pg.evaluate("()=>typeof proOn==='function'"):
        R['ok_hay'] = False; await ctx.close(); return R
    await pg.evaluate(CLIP, AVISO)
    await tocar(pg, '#view [data-action=pf-paste]', 900)
    await pg.fill('#pfTxt', AVISO)   # 6u.8 a (v7.80.2): el botón abre la hoja de P5 directo; lo pegado entra por el cuadro
    await tocar(pg, '#sheetBody [data-action=pf-paste-add]', 900)
    a = await pg.evaluate(HOJA)
    R['info_pegar'] = {k: a[k] for k in ('h3', 'txt', 'on', 'hint', 'last')}
    R['ok_pegar'] = (a['open'] and a['n'] == 2 and a['last']['a'] == 6450 and a['last']['src'] == 'pegado' and a['last']['k'] == 'gustos'
                     and a['h3'] == 'SODA <IMG SRC=X ONERROR="WINDOW.__X=1">' and not a['img'] and money(6450) in a['txt'] and a['on'] == ['gustos'] and a['hint'] == a['T']['hg'])
    R['ok_seis_grupos_en_orden'] = a['chips'] == SEIS      # 6u.3: los 5 y «Otros» al final
    R['ok_esc'] = not a['img'] and await pg.evaluate("()=>!window.__x")
    await tocar(pg, '#sheetBody [data-action=pf-k][data-k=gustos]')
    b = await pg.evaluate(HOJA)
    R['ok_desmarcar'] = b['on'] == ['otros'] and b['hint'] == HINT_OTROS['es'] and b['last']['k'] == 'otros'      # 6u.3: tocar el marcado lo deja en «Otros»
    await tocar(pg, '#sheetBody [data-action=pf-k][data-k=comida]')
    c = await pg.evaluate(HOJA)
    R['ok_comida'] = c['on'] == ['comida'] and c['last']['k'] == 'comida' and c['hint'] == c['T']['hg']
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
    await pg.fill('#pfTxt', 'Hola, sin monto aquí')
    await tocar(pg, '#sheetBody [data-action=pf-paste-add]', 900)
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
    R['ok_sin_leer'] = await pg.evaluate("()=>!window.__rt")   # 6u.8 a: la app ya no llama readText (la burbuja de iOS)
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # a mano
    await pg.evaluate("()=>document.querySelector('#view [data-action=pf-hand]').click()"); await pg.wait_for_timeout(600)   # en la v8 la fila está escondida (6v8.1 fila 26)
    await pg.fill('#pfAmt', '6450')
    await tocar(pg, '#sheetBody [data-action=pf-hk][data-k=comida]', 200)
    await tocar(pg, '#sheetBody [data-action=pf-hand-add]', 500)
    i = await pg.evaluate(HOJA)
    R['ok_mano'] = i['n'] == 3 and i['last']['a'] == 6450 and i['last']['k'] == 'comida' and i['last']['src'] == 'mano' and not i['open'] and money(6450) in i['toast']
    # la lista de «Otros» (6u.4 pantalla 2b): del más nuevo al más viejo, con el título y el total; tocar una fila abre la hoja del gasto, donde se cambia el grupo
    await pg.evaluate("()=>{S.pro.g.push({id:'gz',d:'2026-10-19',a:777,k:'otros',m:'',src:'mano'});S.pro.g.push({id:'gy',d:'2026-10-20',a:333,k:'otros',m:'',src:'mano'});save();render();}")
    await pg.wait_for_timeout(500)
    await tocar(pg, '#view #bgOther')
    orden = await pg.evaluate("()=>[...document.querySelectorAll('#bgList [data-action=pf-g]')].map(b=>b.dataset.id)")
    # lo que debe salir: los gastos de «Otros» del período (día de pago 30: desde el 30 set hasta hoy), sacados del estado
    quiero = await pg.evaluate("()=>S.pro.g.filter(x=>x.k==='otros'&&x.d>='2026-09-30'&&x.d<='2026-10-20').map(x=>({id:x.id,d:x.d,a:x.a}))")
    fechas = {x['id']: x['d'] for x in quiero}
    lista = await pg.evaluate("""()=>{const b=document.getElementById('sheetBody');return {h3:(b.querySelector('h3')||{}).textContent,big:(b.querySelector('.big')||{}).textContent,
      otros:t('bg_other'),paste:!!b.querySelector('[data-action=pf-paste]')};}""")
    total = sum(x['a'] for x in quiero)
    R['info_otros_lista'] = {'orden': orden, 'lista': lista, 'quiero': quiero}
    R['ok_otros_lista'] = (len(orden) == len(quiero) >= 3 and set(orden) == set(fechas) and orden[-1] == 'gz'
                           and [fechas[i] for i in orden] == sorted((fechas[i] for i in orden), reverse=True)      # del más nuevo al más viejo (el orden dentro de un mismo día no se mide)
                           and lista['h3'] == lista['otros'] and lista['big'] == money(total) and not lista['paste'])      # 2b: título «Otros», el total y sin «Pegar lo del banco»
    await tocar(pg, '#bgList [data-action=pf-g]')
    j = await pg.evaluate(HOJA)
    R['ok_otros_toca'] = j['open'] and j['chips'] == SEIS and j['on'] == ['otros'] and j['hint'] == HINT_OTROS['es']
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
    R['ok_toques'] = PERDIDOS == []
    if PERDIDOS:
        R['info_toques_perdidos'] = PERDIDOS[:6]
    R['errores'] = errs + e2
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-c02', caso)
