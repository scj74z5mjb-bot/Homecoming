"""v7100/pro-primera.py · spec 6az.4: el recorrido del PRO sale una vez, al guardar los montos de los grupos la primera vez.

Desde el texto de 6az.4 (sin leer el código nuevo) y la decisión de Wilmer del 4 nov 21:19Z («Pegar lo del banco» escondido en la beta:
solo existe con window.HC_PEGAR===true). Se corre de las dos formas:
  · sin la bandera (lo de la beta): 3 pasos, pro_t1 … pro_t3, y ningún paso habla de pegar;
  · con HC_PEGAR=true (claves *_pegar_*): 4 pasos, pro_t1 … pro_t4, como lo aprobado en 3A.
Estado: PRO prendido sin grupos (B0, _v780.est_base: salario ₡1,150,000, lo básico ₡800,000, todos los recorridos vistos).
Tu plata › «Repartí lo básico en grupos» › los montos de la maqueta A › «Guardar»:
  · ok_*_sale              al volver a Tu plata sale un recorrido
  · ok_*_pasos             3 pasos sin la bandera, 4 con ella, «1 de N» … «N de N»
  · ok_*_textos            pro_t1 … pro_t3 (o … pro_t4), exactos (3A, 29 oct), ES o EN
  · ok_*_no_habla_de_pegar sin la bandera, ningún título ni texto dice «peg…» ni «paste»
  · ok_*_p1_grupos         el marco del paso 1 es #bgCard (si no cabe con la tarjeta, el corte del motor; ver _v7100.ilumina)
  · ok_*_p2_comida         el marco del paso 2 es la cajita de Comida (#bgCard [data-g=comida])
  · ok_*_p3_cambiar        el marco del paso 3 es lo que abre «Cuánto va a cada grupo» desde Tu plata (#view [data-action=bg-split])
  · ok_*_pegar_p4_pegar    con la bandera, el marco del paso 4 es «Pegar lo del banco» (#view [data-action=pf-paste])
  · ok_*_distancia         en cada paso la tarjeta a 24 px o menos del marco, sin taparlo
  · ok_*_segunda_no_sale   guardar otra vez (Casa 310,000) no lo muestra
  · ok_*_recarga_no_sale   recargar y abrir Tu plata no lo muestra
  · ok_*_sin_boton         sin la bandera no hay [data-action=pf-paste] en la página (con ella sí: ok_control_*_pegar_boton_pegar)
  · ok_control_*           antes de guardar no hay grupos ni recorrido; después de guardar, S.pro.grp trae los montos
El latido (con movimiento, sin la bandera, a 390 en español y a 440 en inglés):
  · ok_*_p2_late                   en el paso 2 hay algo que late (animación infinita corriendo) dentro de la cajita de Comida o encima
  · ok_control_*_hoy_late          el mismo detector encuentra el latido de «Ya pagué» en el paso 2 de Hoy (la v7.99 ya lo tiene)
  · ok_control_*_sin_recorrido     fuera del recorrido, nada late en la cajita de Comida
Sin la bandera a 320, 390 y 440, de día, ES y EN; con ella a 390 ES, 320 EN y 440 ES. Uso: python v7100/pro-primera.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import (abrir, est_base, base_vacia, ejemplo, ir, sale, no_sale, recorrer, recargar, quieto, ilumina, dist_ok, resumen, pares,
                    cuenta, norm, late, guardar_grupos, TX, PEGA, MAQUETA_A, ok, combos, correr_uno, esperar)  # noqa: E402

CLAVES = [('pro_t1_t', 'pro_t1_b'), ('pro_t2_t', 'pro_t2_b'), ('pro_t3_t', 'pro_t3_b'), ('pro_t4_t', 'pro_t4_b')]
OBJ = [('p1_grupos', 'bg'), ('p2_comida', 'comida'), ('p3_cambiar', 'edit'), ('p4_pegar', 'paste')]
ANTES = """()=>({grupos:!!(S.pro&&Array.isArray(S.pro.grp)&&S.pro.grp.some(g=>g.a>0)),on:!!(S.pro&&S.pro.on),
  puerta:!!document.querySelector('#view [data-action=bg-split]'),cajitas:document.querySelectorAll('#bgCard [data-g]').length})"""


async def contenido(b, R, k, W, H, tema, lang, pegar=False):
    n = 4 if pegar else 3
    k = k + ('_pegar' if pegar else '')
    ctx, pg, errs = await abrir(b, W, H, est_base(), tema, lang, pegar=pegar)
    try:
        await ir(pg, 'savings')
        a = await pg.evaluate(ANTES)
        sin = await no_sale(pg, 1500)
        ok(R, f'control_{k}_antes', a['on'] and not a['grupos'] and a['puerta'] and a['cajitas'] == 0 and sin, {**a, 'sin_recorrido': sin})
        await guardar_grupos(pg)
        p0 = await sale(pg)
        g = await pg.evaluate("()=>S.pro&&S.pro.grp?S.pro.grp.map(x=>[x.id,x.a]):null")
        ok(R, f'control_{k}_guardo', bool(g) and dict(g) == MAQUETA_A, g)
        np = await pg.evaluate("()=>document.querySelectorAll('[data-action=pf-paste]').length")
        ok(R, f'control_{k}_boton_pegar' if pegar else f'{k}_sin_boton', (np > 0) == pegar, {'pf_paste': np, 'HC_PEGAR': pegar})
        ok(R, f'{k}_sale', p0 is not None)
        pasos = await recorrer(pg, p0) if p0 else []
        R[f'info_{k}_pasos'] = resumen(pasos)
        ok(R, f'{k}_pasos', len(pasos) == n and [p['n'] for p in pasos] == [cuenta(lang, i + 1, n) for i in range(n)], [p['n'] for p in pasos])
        vistos = [(norm(p['t']), norm(p['b'])) for p in pasos]
        ok(R, f'{k}_textos', vistos == pares(lang, CLAVES[:n]), {'vistos': vistos, 'esperados': pares(lang, CLAVES[:n])})
        if not pegar:
            ok(R, f'{k}_no_habla_de_pegar', bool(pasos) and not any(PEGA.search(p['t'] + ' ' + p['b']) for p in pasos), vistos)
        for i, (nombre, que) in enumerate(OBJ[:n]):
            p = pasos[i] if i < len(pasos) else None
            if p is None:
                ok(R, f'{k}_{nombre}', False, 'no hay paso'); continue
            bien, modo = ilumina(p, p['obj'][que])
            ok(R, f'{k}_{nombre}', bien, {'modo': modo, 'marco': p['hole'], 'objeto': p['obj'][que]})
            R[f'info_{k}_{nombre}_modo'] = modo
        ok(R, f'{k}_distancia', len(pasos) > 0 and all(dist_ok(p) for p in pasos), resumen(pasos))
        # la segunda vez
        await guardar_grupos(pg, {**{x: str(v) for x, v in MAQUETA_A.items()}, 'casa': '310000'})
        g2 = await pg.evaluate("()=>S.pro&&S.pro.grp?(S.pro.grp.find(x=>x.id==='casa')||{}).a:null")
        ok(R, f'control_{k}_guardo_otra_vez', g2 == 310000, g2)
        ok(R, f'{k}_segunda_no_sale', await no_sale(pg))
        await recargar(pg)
        await ir(pg, 'savings')
        ok(R, f'{k}_recarga_no_sale', await no_sale(pg))
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def latido(b, R, k, W, H, lang):
    # control: el detector ve el latido de «Ya pagué» en el paso 2 de Hoy
    ctx, pg, errs = await abrir(b, W, H, base_vacia(lang), 'light', lang, mov='no-preference')
    try:
        await ejemplo(pg, tips={'today': True, 'debts': True, 'money': True, 'progress': True})
        await pg.click('#view [data-action=tour][data-tt=today]')
        p0 = await sale(pg)
        hoy = None
        if p0:
            await pg.click('#tourNext'); await esperar(pg, 1500)
            hoy = await late(pg, '#view .focus-card [data-action=pay]')
        ok(R, f'control_{k}_hoy_late', bool(hoy) and len(hoy['late']) > 0, hoy)
    finally:
        R['errores'] += errs[:3]
        await ctx.close()
    ctx, pg, errs = await abrir(b, W, H, est_base(), 'light', lang, mov='no-preference')
    try:
        await ir(pg, 'savings')
        await guardar_grupos(pg)
        p0 = await sale(pg)
        visto = None
        if p0:
            for _ in range(3):
                x = await quieto(pg)
                if x and norm(x['t']) == norm(TX[lang]['pro_t2_t']):
                    await esperar(pg, 600)
                    visto = await late(pg, '#bgCard [data-g=comida]')
                    break
                if not x:
                    break
                await pg.click('#tourNext'); await esperar(pg, 1500)
        ok(R, f'{k}_p2_late', bool(visto) and visto['caja'] and len(visto['late']) > 0, visto if visto else 'no llegó al paso 2 (pro_t2_t)')
        R[f'info_{k}_p2_lo_que_late'] = visto and visto['late']
        # fuera del recorrido nada late ahí
        await pg.evaluate("()=>{const s=document.getElementById('tourSkip');if(s&&!document.getElementById('tour').hidden)s.click()}")
        await esperar(pg, 900)
        await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 900)
        fuera = await late(pg, '#bgCard [data-g=comida]')
        ok(R, f'control_{k}_sin_recorrido', fuera['caja'] and len(fuera['late']) == 0, fuera)
    finally:
        R['errores'] += errs[:3]
        await ctx.close()


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos():
        await contenido(b, R, f'{W}_{tema}_{lang}', W, H, tema, lang)
    for W, H, tema, lang in [(390, 844, 'light', 'es'), (320, 568, 'light', 'en'), (440, 956, 'light', 'es')]:
        if not os.environ.get('V7100_COMBOS') or f'{W}_{tema}_{lang}' in os.environ['V7100_COMBOS']:
            await contenido(b, R, f'{W}_{tema}_{lang}', W, H, tema, lang, pegar=True)
    for W, H, lang in [(390, 844, 'es'), (440, 956, 'en')]:
        if not os.environ.get('V7100_COMBOS') or f'{W}_light_{lang}' in os.environ['V7100_COMBOS']:
            await latido(b, R, f'{W}_{lang}_mov', W, H, lang)
    return R


if __name__ == '__main__':
    correr_uno('pro-primera', caso)
