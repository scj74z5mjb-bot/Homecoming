"""q10 · 6m.4 c y d (LENGUAJE 4; 8f 12 y 14; Q1, Q9; Revisión 1): «Tus deudas» en carrusel, «Ver todas en lista» y «Ver de a una».

Qué mide en Deudas (EST más «Celular», un préstamo ya en ₡0 con un pago de agosto; 320, 375, 390 y 440×956 en español, 390 de noche,
390 y 440 en inglés):
  - al abrir la pestaña, «Tus deudas» es un carrusel: un elemento que se desliza de lado (overflow-x auto o scroll, más ancho por dentro que
    por fuera) con una tarjeta por cada deuda que no es compra a cuotas (4);
  - cada tarjeta trae el nombre, el saldo (money), «toca pagar el {day}» (due_day) o, en ₡0, dh_zero, una barra de 4 px de alto y
    «{pct}% pagado» (e3_pct) con el modelo de la Revisión 1: capital pagado de sus pagos ÷ (eso + saldo). Los datos se eligieron para que
    redondear hacia abajo y al entero den lo mismo (Tarjeta BAC 3,1 → 3; Préstamo 3,2 → 3; Visa 0; Celular 100);
  - deslizar el carrusel hasta el final no mueve la página: ni de lado (scrollX 0, la página no es más ancha que la pantalla) ni para abajo;
  - tocar una tarjeta abre la hoja de esa deuda (la hoja trae su nombre);
  - debajo del carrusel, la fila «Ver todas en lista» (f2_list); al tocarla, las deudas van en lista (sin carrusel, una debajo de la otra) con
    «Ver de a una» (f2_one), que vuelve al carrusel; si se deja en lista y se va a Hoy y se vuelve, arranca otra vez en carrusel;
  - con una sola deuda no sale «Ver todas en lista» (Q1; la maqueta O: «con dos deudas o más»);
  - con dos compras a cuotas: no van en el carrusel, y debajo de él sale la fila «Tus cuotas · {amount} al mes» (cuo_group); con una, su fila
    (su nombre fuera del carrusel, debajo).
Control: Deudas se abre (your_debts a la vista) y los nombres de las deudas están en la pantalla.
Con la v7.63 falla: «Tus deudas» es una lista de filas (no hay nada que se deslice de lado), sin «{pct}% pagado» ni «Ver todas en lista».

Supuestos (el spec no los fija):
  - La tarjeta de una deuda es el hijo del carrusel (o de su único envoltorio) que trae su nombre.
  - Las filas de la lista y la de las compras a cuotas están en la misma pieza de la pantalla que el título «Tus deudas» (your_debts).
  - La barra de 4 px es un elemento de la tarjeta de 3,5 a 4,5 px de alto y al menos un 30 % del ancho de la tarjeta.
  - El {pct} se compara como entero; con saldo mayor que 0 no se acepta 100 (lo de la maqueta: tope de 99 %), pero aquí ningún dato cae ahí.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST, a_pestana, abierta, cerrar_hoja, deuda, dia_txt, esperar, js, money, pago, pct_pagado, solo_este, t,  # noqa: E402
                   texto_hoja, tocar_marcado, tocar_texto, tx)

CARR_JS = r"""
const nombres=arg.nombres;const scr=e=>{for(let x=e;x&&x.id!=='view';x=x.parentElement){if(/auto|scroll/.test(getComputedStyle(x).overflowX)&&x.scrollWidth>x.clientWidth+1)return x}return null};
let S0=null;const enC={};
for(const nm of nombres){for(const e of busca(view(),nm,'empieza')){const s=scr(e);if(s){S0=S0||s;if(s===S0){enC[nm]=e;break}}}}
const hd=busca(view(),arg.titulo,'igual')[0];const blk=hd?bloque(hd):null;
const fueraC={};for(const nm of nombres){const L=busca(view(),nm,'empieza').filter(e=>!(S0&&S0.contains(e))&&(!blk||blk.contains(e)));const e=L.find(x=>botonDe(x))||L[0];fueraC[nm]=e?R(botonDe(e)||e):null}
if(!S0)return {carrusel:false,fuera:fueraC};
let C=S0;for(let i=0;i<3;i++){const k=[...C.children].filter(vis);if(k.length===1&&k[0].children.length)C=k[0];else break}
const tarjetas={};window.__q10=window.__q10||{};for(const [nm,e] of Object.entries(enC)){let x=e;while(x&&x.parentElement!==C)x=x.parentElement;if(!x)continue;window.__q10[nm]=x;const w=x.getBoundingClientRect().width;
  const barra=[...x.querySelectorAll('*')].filter(b=>{const r=b.getBoundingClientRect();return r.height>=3.5&&r.height<=4.5&&r.width>=0.3*w&&(conFondo(b)||[...b.children].some(conFondo))}).map(b=>R(b))[0]||null;
  tarjetas[nm]={texto:n(x.textContent),rect:R(x),barra,boton:!!(x.matches('button,[role=button],a[href]')||x.querySelector('button,[role=button]'))}}
return {carrusel:true,rect:R(S0),hijos:[...C.children].filter(vis).length,tarjetas,fuera:fueraC}"""


def EST_C(**k):
    e = EST(**k)
    e['debts'] = e['debts'] + [deuda('d', 'Celular', 'loan', 0, 20000, 20, apr=24)]
    e['payments'] = e['payments'] + [pago('pc', 'd', '2026-08-10', 60000, 10000)]
    return e


async def carrusel(pg, est):
    await a_pestana(pg, 'debts')
    return await pg.evaluate(js(CARR_JS), {'nombres': [d['name'] for d in est['debts']], 'titulo': await t(pg, 'your_debts')})


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((320, 568, 'es', 'light'), (375, 667, 'es', 'light'), (390, 844, 'es', 'light'), (440, 956, 'es', 'light'),
                             (390, 844, 'es', 'dark'), (390, 844, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        est = EST_C(lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        c = await carrusel(pg, est)
        R[f'info_{k}'] = c
        R[f'ok_control_{k}_deudas_a_la_vista'] = await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'your_debts'))
        R[f'ok_{k}_arranca_en_carrusel'] = c['carrusel']
        nh = [d for d in est['debts'] if d['type'] != 'cuotas']
        tj = c.get('tarjetas', {})
        R[f'ok_{k}_una_tarjeta_por_deuda'] = c['carrusel'] and sorted(tj) == sorted(d['name'] for d in nh) and c['hijos'] == len(nh)
        for d in nh:
            x = tj.get(d['name'])
            kd = f'{k}_{d["id"]}'
            txt = (x or {}).get('texto', '')
            R[f'ok_{kd}_saldo'] = bool(x) and money(d['balance']) in txt
            dia = (await t(pg, 'due_day', day=dia_txt(d['due'], lang))) if d['balance'] > .005 else await t(pg, 'dh_zero')
            R[f'ok_{kd}_dia_o_en_cero'] = bool(x) and dia in txt
            R[f'ok_{kd}_barra_de_4'] = bool(x and x['barra'])
            p = pct_pagado(d, est)
            esperado = 100 if d['balance'] <= .005 else min(99, int(p))
            R[f'info_{kd}_pct_modelo'] = round(p, 3)
            R[f'ok_{kd}_pct_pagado'] = bool(x) and tx(lang, 'e3_pct', pct=esperado) in txt
        if c['carrusel']:
            m = await pg.evaluate("""()=>{const y0=scrollY;const s=[...document.querySelectorAll('#view *')].find(x=>/auto|scroll/.test(getComputedStyle(x).overflowX)&&x.scrollWidth>x.clientWidth+1);
              s.scrollLeft=s.scrollWidth;return new Promise(r=>setTimeout(()=>r({mov:s.scrollLeft>0,scrollX,dy:scrollY-y0,ancho:document.documentElement.scrollWidth,W:innerWidth}),400))}""")
            R[f'info_{k}_deslizar'] = m
            R[f'ok_{k}_deslizar_no_mueve_la_pagina'] = m['mov'] and m['scrollX'] == 0 and m['dy'] == 0 and m['ancho'] <= m['W']
            await pg.evaluate("()=>{const s=[...document.querySelectorAll('#view *')].find(x=>/auto|scroll/.test(getComputedStyle(x).overflowX)&&x.scrollWidth>x.clientWidth+1);s.scrollLeft=0}")
            await esperar(pg, 300)
            await pg.evaluate(js(CARR_JS), {'nombres': [d['name'] for d in est['debts']], 'titulo': await t(pg, 'your_debts')})
            ok = await tocar_marcado(pg, "return (window.__q10||{})[arg]||null", est['debts'][0]['name'])
            # v7.81 · spec 6v.2 b/c: en una pantalla completa el título (el nombre de la deuda) está en la franja #fullT y el h3 va escondido; se lee de ahí
            tit_pantalla = await pg.evaluate("()=>{const s=document.getElementById('sheet'),t=document.getElementById('fullT');return s&&s.classList.contains('full')&&t?t.textContent:''}")
            R[f'ok_{k}_tocar_la_tarjeta_abre_la_deuda'] = ok and await abierta(pg) and est['debts'][0]['name'] in (tit_pantalla + ' ' + await texto_hoja(pg))
            await cerrar_hoja(pg)
        # lista y vuelta
        await a_pestana(pg, 'debts')
        fl = await pg.evaluate(js("const L=busca(view(),arg,'empieza');return L.length?R(botonDe(L[0])||L[0]):null"), tx(lang, 'f2_list'))
        R[f'ok_{k}_fila_ver_todas_en_lista'] = bool(fl)
        if fl and c['carrusel']:
            R[f'ok_{k}_ver_todas_debajo_del_carrusel'] = fl[1] >= c['rect'][3] - 1
        if await tocar_texto(pg, tx(lang, 'f2_list'), modo='empieza', donde='view'):
            l = await pg.evaluate(js(CARR_JS), {'nombres': [d['name'] for d in est['debts']], 'titulo': await t(pg, 'your_debts')})   # sin volver a tocar la pestaña
            R[f'info_{k}_lista'] = l
            tops = [l['fuera'][d['name']][1] for d in nh if l['fuera'].get(d['name'])]
            R[f'ok_{k}_lista_sin_carrusel_una_debajo_de_otra'] = not l['carrusel'] and len(tops) == len(nh) and tops == sorted(tops)
            await esperar(pg, 200)
            R[f'ok_{k}_fila_ver_de_a_una'] = await tocar_texto(pg, tx(lang, 'f2_one'), modo='empieza', donde='view')
            l2 = await pg.evaluate(js(CARR_JS), {'nombres': [d['name'] for d in est['debts']], 'titulo': await t(pg, 'your_debts')})
            R[f'ok_{k}_ver_de_a_una_vuelve_al_carrusel'] = l2['carrusel']
            await tocar_texto(pg, tx(lang, 'f2_list'), modo='empieza', donde='view')
            await a_pestana(pg, 'today')
            l3 = await carrusel(pg, est)
            R[f'ok_{k}_al_volver_arranca_en_carrusel'] = l3['carrusel']
        R[f'errores_{k}'] = errs; await ctx.close()
    # una sola deuda, y las compras a cuotas
    cuotas2 = [deuda('r', 'Refri', 'cuotas', 420000, 35000, 5, apr=0), deuda('l', 'Lentes', 'cuotas', 200000, 25000, 20, apr=0)]
    for var, est in (('una_deuda', EST(debts=[deuda('a', 'Tarjeta BAC', 'card', 310000, 15000, 5, apr=36)], budget=40000)),
                     ('dos_cuotas', EST(budget=150000, debts=EST()['debts'] + cuotas2)),
                     ('una_cuota', EST(budget=150000, debts=EST()['debts'] + cuotas2[:1]))):
        k = f'390_es_{var}'
        ctx, pg, errs = await nueva(W=390, H=844, est=est)
        c = await carrusel(pg, est)
        R[f'info_{k}'] = c
        await a_pestana(pg, 'debts')
        fl = await pg.evaluate(js("return busca(view(),arg,'empieza').length"), tx('es', 'f2_list'))
        if var == 'una_deuda':
            R[f'ok_{k}_sin_ver_todas_en_lista'] = fl == 0
            R[f'ok_control_{k}_la_deuda_se_ve'] = bool(c.get('tarjetas', {}).get('Tarjeta BAC') or c['fuera'].get('Tarjeta BAC'))
        else:
            R[f'ok_{k}_carrusel'] = c['carrusel']
            cu = [d['name'] for d in est['debts'] if d['type'] == 'cuotas']
            R[f'ok_{k}_cuotas_fuera_del_carrusel'] = c['carrusel'] and not any(n in c['tarjetas'] for n in cu)
            if var == 'dos_cuotas':
                g = await pg.evaluate(js("const L=busca(view(),arg,'empieza');return L.length?R(botonDe(L[0])||L[0]):null"), await t(pg, 'cuo_group', amount=money(60000)))
                R[f'info_{k}_tus_cuotas'] = g
                R[f'ok_{k}_fila_tus_cuotas_debajo_del_carrusel'] = bool(g) and c['carrusel'] and g[1] >= c['rect'][3] - 1
            else:
                f = c['fuera'].get('Refri')
                R[f'ok_{k}_su_fila_debajo_del_carrusel'] = bool(f) and c['carrusel'] and f[1] >= c['rect'][3] - 1
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q10', caso)
