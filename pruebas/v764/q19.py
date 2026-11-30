"""q19 · L32 5c (P23; LENGUAJE 29; 8f 6; 6m.9, 6m.10; Revisión 3; Q21; P1): «Pagos de este mes»: elegir una fila, la flechita aparte, un solo
«Ya pagué» con el monto de la elegida y los estados «Por pagar», «Faltan {amount}» y «✓».

Qué mide, con EST_PAGOS (Tarjeta BAC pagada entera el 1, Préstamo pagado a medias el 1: le faltan ₡15,000; Visa sin pagar: ₡45,000), en la hoja
que abre «Ver los 3 pagos del mes» (focus_list) en Hoy (390 y 320 en español, 375 y 440×956 en inglés, 390 de noche):
  - una fila por deuda; a la derecha, el monto y el estado: BAC ₡15,000 y «✓» con «pagado el 1» (paid_on); Préstamo ₡15,000 (lo que falta) y
    «Faltan ₡15,000» / «₡15,000 to go» (mp_left, nuevo); Visa ₡45,000, «Por pagar» / «To pay» (mp_to_pay) y «toca pagar el 25» (due_on);
  - al abrir viene elegida la primera pendiente (el Préstamo: la pagada a medias no está pagada): borde --accent y fondo --accent-soft; las otras no;
  - tocar la fila de Visa la elige (y el Préstamo deja de estarlo); tocar la de BAC (pagada) no la elige y Visa sigue elegida;
  - hay un solo «Ya pagué» (paid_btn) en la hoja, albaricoque (--apricot); con el Préstamo elegido abre la hoja «Ya pagué» con ₡15,000 para
    el Préstamo (id b, igual que el botón de su fila en la v7.63); con Visa elegida, ₡45,000 para Visa (id c);
  - la flechita de cada fila es un botón aparte (no el que elige), de 44 × 44 o más, y abre la hoja de esa deuda (su título trae el nombre);
  - para el lector: el botón que elige lleva aria-label «Elegir {name} para anotar el pago» y la flechita «Abrir {name}» (mp_pick_row,
    mp_open_debt, aprobados el 17 oct), en los dos idiomas;
  - se quedan «Recordármelos en el calendario» (rem_btn) y su línea (rem_hint).
Control: la hoja abre (título this_month) con tres filas y rem_btn; los montos de mi modelo (escrito en EST_PAGOS) son 15,000, 15,000 y 45,000.
Con la v7.63 falla: cada fila trae su propio «Ya pagué», no se elige nada y no hay «Faltan».

Supuestos: la fila es el antepasado más cercano del nombre que trae un monto (sin otro nombre adentro: control); la flechita es el botón de la fila que trae «›»;
el que elige es el otro botón más grande de la fila (o la fila misma, si es botón); «elegida» = alguno de esos dos, o la fila, con borde
--accent y fondo --accent-soft; para elegir se toca el monto de la fila.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST_PAGOS, a_pestana, abierta, cerrar_hoja, color_token, dia_txt, esperar, js, mismo_color, money, numero, solo_este, t,  # noqa: E402
                   texto_hoja, titulo_hoja, tocar_marcado, tx)

NOMBRES = ['Tarjeta BAC', 'Préstamo', 'Visa']
MONTOS = {'Tarjeta BAC': 15000, 'Préstamo': 15000, 'Visa': 45000}
IDS = {'Préstamo': 'b', 'Visa': 'c'}

FILAS_JS = r"""
const [nombres,pb,acc,soft]=arg;const S_=document.getElementById('sheet');if(!S_||!S_.classList.contains('open'))return null;const W=S_.getBoundingClientRect().width;
const igual=(a,b)=>{const A=String(a).match(/[\d.]+/g),B=String(b).match(/[\d.]+/g);if(!A||!B)return false;return A.slice(0,3).every((x,i)=>Math.abs(+x-+B[i])<=2)&&(A[3]===undefined?1:+A[3])>0.02};
const marca=(x)=>{if(!x)return false;const q=getComputedStyle(x);return parseFloat(q.borderTopWidth)>0&&q.borderTopStyle!=='none'&&igual(q.borderTopColor,acc)&&igual(q.backgroundColor,soft)};
const out={};
nombres.forEach((nm,i)=>{const L=busca(S_,nm,'empieza');const e=L[0];if(!e){out[nm]=null;return}
  const conMonto=x=>[...x.querySelectorAll('*')].some(y=>vis(y)&&!y.children.length&&/[₡$€£]\s?\d/.test(y.textContent));
  let fila=e;while(fila.parentElement&&fila!==S_&&!conMonto(fila))fila=fila.parentElement;
  const otras=nombres.filter(o=>o!==nm&&busca(fila,o,'empieza').length).length;
  const bts=[...fila.querySelectorAll('button,[role=button],a[href]')].filter(vis);if(fila.matches('button,[role=button]'))bts.unshift(fila);
  const flecha=bts.find(b=>b!==fila&&/›/.test(b.textContent)&&!lo(b.textContent).includes(lo(pb)))||null;
  const resto=bts.filter(b=>b!==flecha&&!lo(b.textContent).includes(lo(pb))||b===fila&&b!==flecha);
  const elige=resto.sort((a,b)=>{const A=a.getBoundingClientRect(),B=b.getBoundingClientRect();return B.width*B.height-A.width*A.height})[0]||null;
  const fr=flecha?flecha.getBoundingClientRect():null;
  const sel=[elige,fila,fila.parentElement&&Math.abs(fila.parentElement.getBoundingClientRect().height-fila.getBoundingClientRect().height)<2?fila.parentElement:null].some(marca);
  const pbs=[...fila.querySelectorAll('button,[role=button]')].filter(b=>vis(b)&&lo(b.textContent)===lo(pb)).length;
  fila.setAttribute('data-q19f',String(i));if(flecha)flecha.setAttribute('data-q19a',String(i));
  const montos=[...fila.querySelectorAll('*')].filter(x=>vis(x)&&!x.children.length&&/^(MX)?[₡$€£]\s?[\d,]+$/.test(n(x.textContent)));
  if(montos[0])montos[0].setAttribute('data-q19m',String(i));
  out[nm]={hay_elige:!!elige,otras_dentro:otras,texto:n(fila.innerText||fila.textContent).replace(/\s+/g,' '),rect:R(fila),flecha:fr?[Math.round(fr.width),Math.round(fr.height)]:null,flecha_es_otra:!!flecha&&flecha!==elige,
    aria_elige:elige?elige.getAttribute('aria-label'):null,aria_flecha:flecha?flecha.getAttribute('aria-label'):null,elegida:sel,ya_pague_en_la_fila:pbs,monto:montos.length?n(montos[0].textContent):null}});
const todos=[...S_.querySelectorAll('button,[role=button]')].filter(b=>vis(b)&&lo(b.textContent)===lo(pb));
if(todos.length===1)todos[0].setAttribute('data-q19p','1');
return {filas:out,ya_pague:todos.length,fondo_ya_pague:todos[0]?getComputedStyle(todos[0]).backgroundColor:null}"""


async def abrir_mes(pg):
    await a_pestana(pg, 'today')
    return await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null",
                               await t(pg, 'focus_list', n=3), espera=800)


async def filas(pg):
    # 6v8.4: la hoja oscura tiene sus propios colores, también cuando la página de atrás es de día
    acc, soft = await pg.evaluate("""()=>{const h=document.getElementById('sheet');const medir=v=>{const e=document.createElement('div');e.style.cssText='position:absolute;width:4px;height:4px;background:var('+v+')';h.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c};return [medir('--accent'),medir('--accent-soft')]}""")
    return await pg.evaluate(js(FILAS_JS), [NOMBRES, await t(pg, 'paid_btn'), acc, soft])


async def hoja_pago(pg):
    return await pg.evaluate("""()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const i=s.querySelector('input[data-amt],input[inputmode=decimal]');
      const c=s.querySelector('[data-action=pay-confirm]');return {monto:i?i.value:null,id:c?c.dataset.id:null}}""")


async def tocar_en(pg, sel, espera=500):
    """Un toque de verdad en el centro de lo marcado: lo recibe lo que esté encima en ese punto, como en el teléfono."""
    loc = pg.locator(sel).first
    if not await loc.count():
        return False
    await loc.scroll_into_view_if_needed(); b = await loc.bounding_box()
    await pg.mouse.click(b['x'] + b['width'] / 2, b['y'] + b['height'] / 2); await esperar(pg, espera)
    return True


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST_PAGOS(lang=lang, theme=tema))
        ok = await abrir_mes(pg)
        R[f'ok_control_{k}_abre_pagos_del_mes'] = ok and await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'this_month')
        txt = await texto_hoja(pg)
        R[f'ok_control_{k}_rem_btn'] = (await t(pg, 'rem_btn')) in txt
        R[f'ok_{k}_rem_hint'] = (await t(pg, 'rem_hint')) in txt
        d = await filas(pg) or {'filas': {}, 'ya_pague': 0}
        f = d['filas']
        R[f'info_{k}_filas'] = d
        R[f'ok_control_{k}_tres_filas'] = all(f.get(x) and f[x]['otras_dentro'] == 0 for x in NOMBRES)
        if all(f.get(x) for x in NOMBRES):
            b, p, v = f['Tarjeta BAC'], f['Préstamo'], f['Visa']
            for nm in NOMBRES:
                R[f'ok_{k}_{nm}_monto'] = f[nm]['monto'] == money(MONTOS[nm])
            R[f'ok_{k}_bac_pagada_con_check'] = '✓' in b['texto'] and (await t(pg, 'paid_on', day=dia_txt(1, lang))) in b['texto']
            R[f'ok_{k}_prestamo_faltan'] = tx(lang, 'mp_left', amount=money(15000)) in p['texto']
            R[f'ok_{k}_visa_por_pagar'] = tx(lang, 'mp_to_pay') in v['texto'] and (await t(pg, 'due_on', day=dia_txt(25, lang))) in v['texto']
            R[f'ok_{k}_al_abrir_elegida_la_primera_pendiente'] = p['elegida'] and not b['elegida'] and not v['elegida']
            R[f'ok_{k}_un_solo_ya_pague'] = d['ya_pague'] == 1 and not any(f[x]['ya_pague_en_la_fila'] for x in NOMBRES)
            R[f'ok_{k}_ya_pague_albaricoque'] = bool(d.get('fondo_ya_pague')) and mismo_color(d['fondo_ya_pague'], await color_token(pg, '--apricot'))
            for nm in NOMBRES:
                fl = f[nm]
                R[f'ok_{k}_{nm}_flechita_aparte'] = fl['flecha_es_otra']
                R[f'ok_{k}_{nm}_flechita_44'] = bool(fl['flecha']) and fl['flecha'][0] >= 44 and fl['flecha'][1] >= 44
                R[f'ok_{k}_{nm}_aria_flechita'] = fl['aria_flecha'] == tx(lang, 'mp_open_debt', name=nm)
            for nm in ('Préstamo', 'Visa'):
                R[f'ok_{k}_{nm}_hay_boton_que_elige'] = f[nm]['hay_elige']
                R[f'ok_{k}_{nm}_aria_elige'] = f[nm]['aria_elige'] == tx(lang, 'mp_pick_row', name=nm)
            # «Ya pagué» con el Préstamo elegido
            if d['ya_pague'] == 1:
                await tocar_marcado(pg, "return document.querySelector('#sheet [data-q19p=\"1\"]')", espera=800)
                h = await hoja_pago(pg)
                R[f'info_{k}_pago_prestamo'] = h
                R[f'ok_{k}_ya_pague_del_prestamo'] = await titulo_hoja(pg) == await t(pg, 'sh_pay_h') and bool(h) and numero(h['monto']) == 15000 and h['id'] == 'b'
            await cerrar_hoja(pg); await cerrar_hoja(pg)
            # elegir Visa, y tocar la pagada
            R[f'info_{k}_reabre'] = await abrir_mes(pg) and bool(await filas(pg))
            await tocar_en(pg, '#sheet [data-q19m="2"]')
            d2 = ((await filas(pg)) or {}).get('filas') or {}
            R[f'ok_{k}_tocar_visa_la_elige'] = bool(d2.get('Visa') and d2.get('Préstamo')) and d2['Visa']['elegida'] and not d2['Préstamo']['elegida']
            await tocar_en(pg, '#sheet [data-q19m="0"]')
            d3 = await filas(pg)
            f3 = (d3 or {}).get('filas') or {}
            R[f'ok_{k}_la_pagada_no_se_elige'] = bool(f3.get('Tarjeta BAC') and f3.get('Visa')) and not f3['Tarjeta BAC']['elegida'] and f3['Visa']['elegida']
            if d3 and d3['ya_pague'] == 1:
                await tocar_marcado(pg, "return document.querySelector('#sheet [data-q19p=\"1\"]')", espera=800)
                h = await hoja_pago(pg)
                R[f'info_{k}_pago_visa'] = h
                R[f'ok_{k}_ya_pague_de_visa'] = bool(h) and numero(h['monto']) == 45000 and h['id'] == 'c'
            await cerrar_hoja(pg); await cerrar_hoja(pg)
            # la flechita abre la deuda
            await abrir_mes(pg); await filas(pg)
            if await tocar_marcado(pg, "return document.querySelector('#sheet [data-q19a=\"1\"]')", espera=800):
                tit = await titulo_hoja(pg)
                R[f'info_{k}_flechita_abre'] = tit
                R[f'ok_{k}_flechita_abre_la_deuda'] = bool(tit) and 'Préstamo' in tit and tit != await t(pg, 'this_month')
            else:
                R[f'ok_{k}_flechita_abre_la_deuda'] = False
            await cerrar_hoja(pg); await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q19', caso)
