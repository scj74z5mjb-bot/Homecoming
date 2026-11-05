"""u04 · T4b: si el campo cambió, «Atrás» pregunta «¿Salir sin guardar?» con «Salir» y «Seguir aquí» (EN: «Leave without saving?», «Leave», «Stay»;
textos nuevos, no se reusa sy_go). «Seguir aquí» deja el campo como lo escribiste; «Salir» vuelve a Ajustes sin guardar. Si no cambió, sale directo
(u03). Maqueta 07-ajustes-salir-sin-guardar.png; textos en para-wilmer.md (tabla de textos nuevos).
CONTROL: «Guardar» sigue guardando (el valor nuevo sale en la fila) — pasa con 1ab6204.
Falla con 1ab6204: no hay «Atrás» en la hoja del dato, así que no hay pregunta ni textos (y el diccionario no los trae).
v7.66 (spec 6o.2 b): el dato de la prueba es «Lo que te llega al mes», que ahora abre con cajitas: se toca «Cambiar» para llegar al campo; «Salir» y
«Guardar» vuelven a las cajitas, y su «Atrás» a Ajustes."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

TXT = {'es': ('¿Salir sin guardar?', 'Salir', 'Seguir aquí'), 'en': ('Leave without saving?', 'Leave', 'Stay')}

PREG = """()=>{const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>1&&r.height>1&&cs.visibility!=='hidden'&&cs.display!=='none'};
  const c=document.getElementById('confirm');const abierta=!!c&&c.classList.contains('open');
  const txt=e=>e.innerText.replace(/\\s+/g,' ').trim();
  return {abierta,texto:abierta?txt(document.getElementById('confirmText')||c):null,botones:abierta?[...c.querySelectorAll('button')].filter(vis).map(txt):[]}}"""


async def caso(nueva, motor):
    R = {}
    for idioma in ('es', 'en'):
        P, SAL, SEG = TXT[idioma]
        ctx, pg, errs = await nueva()
        await inyectar(pg, estado(tres_deudas(), lang=idioma, theme='dark'))
        dic = await pg.evaluate("(l)=>Object.values(I18N[l])", idioma)
        R[f'ok_{idioma}_textos_en_diccionario'] = all(x in dic for x in (P, SAL, SEG))
        rot = await pg.evaluate("(l)=>I18N[l].f_salary", idioma)
        await ajustes_abrir(pg); await tocar_fila_ajuste(pg, rot)
        await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)   # v7.66 · spec 6o.2 b: los campos del ingreso están detrás de «Cambiar»
        await pg.fill('#sSal', '1600000'); await esperar(pg, 200)
        hay = await tocar_atras_dato(pg)
        Q = await pg.evaluate(PREG); R[f'{idioma}_pregunta'] = Q
        R[f'ok_{idioma}_pregunta_salir_sin_guardar'] = hay and Q['abierta'] and Q['texto'] == P
        R[f'ok_{idioma}_botones_salir_y_seguir_aqui'] = hay and Q['abierta'] and sorted(Q['botones']) == sorted([SAL, SEG])
        # «Seguir aquí»: el campo sigue con lo escrito
        seg = hay and Q['abierta'] and await tocar_texto(pg, '^' + re.escape(SEG) + '$', '#confirm')
        # crítica: se compara el número, no el texto: con M (coma de miles al escribir, 6l S) el campo puede mostrar «1,600,000»
        v = await pg.evaluate("()=>{const e=document.getElementById('sSal');if(!e||!e.getClientRects().length)return null;return {txt:e.value,num:typeof num==='function'?num('sSal'):null}}")
        R[f'{idioma}_campo_tras_seguir'] = v
        R[f'ok_{idioma}_seguir_aqui_deja_lo_escrito'] = bool(seg) and bool(v) and (v['num'] == 1600000 or re.sub(r'[^0-9]', '', v['txt'] or '') == '1600000') and not await confirm_abierta(pg)
        # «Salir»: vuelve a Ajustes sin guardar
        hay2 = await tocar_atras_dato(pg)
        sal = hay2 and await tocar_texto(pg, '^' + re.escape(SAL) + '$', '#confirm')
        if await pg.locator('#sheet #ingRows').count():   # v7.101 · spec 6ba.9 1 d: #ingRows (las filas) en lugar de #ingCajitas; v7.66 · 6o.2 b: «Salir» vuelve a las cajitas sin guardar; su «Atrás» vuelve a Ajustes
            await pg.click('#sheet [data-action=sheet-back]'); await esperar(pg, 600)
        f = await fila_ajuste(pg, rot)
        s = await pg.evaluate("()=>S.salary")
        campo = await pg.evaluate("()=>{const e=document.getElementById('sSal');return !!e&&e.getClientRects().length>0}")
        R[f'{idioma}_tras_salir'] = dict(fila=f, salary=s, campo=campo)
        R[f'ok_{idioma}_salir_no_guarda_y_vuelve'] = bool(sal) and s == 1450000 and not campo and bool(f) and '1,450,000' in (f['texto'] or '')
        # CONTROL: Guardar guarda
        await limpiar(pg)
        if await boton_por_texto(pg, r'^(Atrás|Back)$', '#view'):
            await pg.click('[data-tui="1"]'); await esperar(pg, 500)
        await ajustes_abrir(pg); await tocar_fila_ajuste(pg, rot)
        await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)
        await pg.fill('#sSal', '1600000'); await tocar_texto(pg, r'^(Guardar|Save)$'); await esperar(pg, 400)
        if await pg.locator('#sheet #ingRows').count():   # v7.101 · spec 6ba.9 1 d: #ingRows (las filas) en lugar de #ingCajitas; v7.66 · 6o.2 b: «Guardar» vuelve a las cajitas; su «Atrás», a Ajustes
            await pg.click('#sheet [data-action=sheet-back]'); await esperar(pg, 600)
        f2 = await fila_ajuste(pg, rot)
        R[f'ok_{idioma}_control_guardar_guarda'] = await pg.evaluate("()=>S.salary") == 1600000 and bool(f2) and '1,600,000' in f2['texto']
        R[f'errores_{idioma}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u04', caso)
