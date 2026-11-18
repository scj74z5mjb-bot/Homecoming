"""u03 · T4b: «Atrás» (ob_back) debajo de «Guardar» en la hoja de cada dato, y en Idioma y Tema (debajo del control). Sin cambios, «Atrás» vuelve a
Ajustes sin preguntar. En la hoja de un dato, el rótulo que repite el título se esconde a la vista y el lector de pantalla lo sigue leyendo.
T4a (Wilmer, 6 oct): «Atrás» en --text. Maqueta 06-ajustes-atras.png.
CONTROL: el título de la hoja es el rótulo del dato y «Guardar» está (pasa con 1ab6204).
Falla con 1ab6204: la hoja de un dato trae solo «Guardar» (q12: «un solo botón») y el rótulo del campo se ve, repetido bajo el título.
v7.66 (spec 6o.2 b): «Lo que te llega al mes» abre con cajitas; la prueba toca «Cambiar» para llegar a su campo y, al salir, el «Atrás» de los campos
vuelve a las cajitas y el de las cajitas a Ajustes (los dos sin preguntar si no cambiaste nada)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

# v8 · spec 6v8.4: el color --text tal como vale dentro de la hoja abierta (la hoja oscura lleva los tokens de noche); null sin hoja
TEXT_EN_HOJA = """()=>{const b=document.getElementById('sheetBody');if(!b)return null;const e=document.createElement('i');e.style.cssText='position:absolute;width:1px;height:1px;color:var(--text)';b.appendChild(e);const c=getComputedStyle(e).color;e.remove();return c}"""
DATOS = [('f_myname', 'sName'), ('f_salary', 'sSal'), ('f_hours_w', 'sHrs'), ('f_ess', 'sEss'), ('f_payday', 'sPay'), ('f_fundm', 'sFund')]
CONTROLES = ['set_lang', 'set_theme']

# v8 · spec 6v8.40 (fila 45), punto 4: Idioma y Tema viven en la pantalla «Preferencias», que se abre con su fila; los seis datos quedan a la vista.
# Si la fila no se ve en Ajustes y su grupo tiene la fila de su pantalla (.reac-ir), se toca esa fila y después la del dato, como una persona.
# Sin la capa 67 (window.__v8AjVista=false) no hay .reac-ir y se sigue por tocar_fila_ajuste, como antes.
PANT_DE = """(r)=>{const N=x=>x.textContent.replace(/\\s+/g,' ').trim();if([...document.querySelectorAll('#view button')].some(x=>x.getClientRects().length&&N(x).startsWith(r)))return null;
  const b=[...document.querySelectorAll('#view .aj-grupo button')].find(x=>N(x).startsWith(r)),g=b&&b.closest('.aj-grupo'),ir=g&&g.querySelector('.reac-ir');return ir?g.dataset.g:null}"""


async def tocar_dato(pg, tit):
    g = await pg.evaluate(PANT_DE, tit)
    if g:
        await pg.click(f'#view .aj-grupo[data-g={g}] .reac-ir'); await esperar(pg, 600)
        if not await pg.evaluate("()=>sheetOpen()&&!!document.querySelector('#sheet.open .reac-pant')"):
            return False, g
    return await tocar_fila_ajuste(pg, tit), g


# ¿Volvió a donde se tocó la fila? A Ajustes (en la v8 con la capa 67 «Tus números» es un rótulo y no un botón, 6v8.40 punto 1) o a la pantalla del grupo.
DONDE = """(g)=>{const ab=sheetOpen(),p=document.querySelector('#sheet.open .reac-pant');if(g)return !!p&&!!document.querySelector('#view .aj-grupo[data-g='+g+'] .reac-ir');
  const n=document.querySelector('#view .aj-grupo[data-g=num] .aj-rot');return !ab&&!!n&&n.getClientRects().length>0}"""


async def caso(nueva, motor):
    R = {}
    for tema in ('dark', 'light'):
        ctx, pg, errs = await nueva(oscuro=(tema == 'dark'))
        await inyectar(pg, estado(tres_deudas(), theme=tema))
        TXT = await token(pg, '--text')
        malos_atras, malos_vuelve, malos_rotulo, malos_lector, malos_color, malos_control, malos_lector_arbol = [], [], [], [], [], [], []
        for k, cid in DATOS + [(c, None) for c in CONTROLES]:
            tit = await pg.evaluate("(k)=>I18N.es[k]", k)
            await ajustes_abrir(pg)
            ok, grupo = await tocar_dato(pg, tit)
            if k == 'f_salary' and ok:   # v7.66 · spec 6o.2 b: la hoja del ingreso abre con cajitas; sus campos, «Guardar» y su «Atrás» están detrás de «Cambiar»
                await pg.click('#sheet [data-action=ing-edit]'); await esperar(pg, 500)
            d = await dato(pg, tit)
            R[f'{tema}_{k}'] = d
            if not ok or not d['titulo'] or (cid and d['guardar'] is None):
                malos_control.append(k)
            if not d['atras']:
                malos_atras.append(k)
            elif d['atras']['color'] != (await pg.evaluate(TEXT_EN_HOJA) or TXT):   # v8 · spec 6v8.4 «Hoja oscura = tokens de noche»: dentro de la hoja, --text es el de noche también de día
                malos_color.append(k)
            if cid:
                if d['rotuloVisibleRepetido'] or (d['label'] and d['label']['aLaVista']):
                    malos_rotulo.append(k)
                if not await nombre_accesible(pg, cid, tit):
                    malos_lector.append(k)
                # crítica: Chromium y Playwright dan nombre al campo aunque su <label> esté en display:none; VoiceOver no siempre. Si el nombre sale
                # del <label> (el campo no trae aria-label ni aria-labelledby), el rótulo tiene que seguir en el árbol de accesibilidad:
                # escondido a la vista (clip, 1 px), no con display:none, visibility:hidden ni aria-hidden.
                aria = await pg.evaluate("(id)=>{const e=document.getElementById(id);return !!e&&(!!(e.getAttribute('aria-label')||'').trim()||!!e.getAttribute('aria-labelledby'))}", cid)
                L = d['label']
                if not aria and (not L or L['display'] == 'none' or L['visibility'] == 'hidden' or L['ariaHidden'] == 'true'):
                    malos_lector_arbol.append(k)
            if d['atras']:
                await tocar_atras_dato(pg)
                if k == 'f_salary' and await pg.locator('#sheet #ingRows').count():   # v7.101 · spec 6ba.9 1 d: #ingRows (las filas) en lugar de #ingCajitas; v7.66 · 6o.2 b: el «Atrás» de los campos vuelve a las cajitas; el de las cajitas, a Ajustes
                    await pg.click('#sheet [data-action=sheet-back]'); await esperar(pg, 600)
                v = await pg.evaluate("(id)=>{const e=id&&document.getElementById(id);const c=document.getElementById('confirm');return {campo:!!e&&e.getClientRects().length>0,confirm:!!c&&c.classList.contains('open')}}", cid)
                mas = await fila_ajuste(pg, await pg.evaluate("I18N.es.aj_num||I18N.es.set_more"))   # v8 · spec 6v8.1 fila 24: Ajustes se reconoce por el rótulo «Tus números» (la fila «Más» ya no existe)
                if not mas and await pg.evaluate("()=>!!document.querySelector('#view .reac-ir')"):   # v8 · 6v8.40: con la capa 67, Ajustes o la pantalla de donde salió la fila
                    mas = await pg.evaluate(DONDE, grupo)
                R[f'{tema}_{k}_vuelve'] = {'pantalla': grupo, 'ok': bool(mas)}
                if v['campo'] or v['confirm'] or not mas:
                    malos_vuelve.append(k)
            await limpiar(pg)
            if await boton_por_texto(pg, r'^(Atrás|Back)$', '#view'):
                await pg.click('[data-tui="1"]'); await esperar(pg, 500)
        R[f'ok_{tema}_control_titulo_y_guardar'] = not malos_control
        R[f'ok_{tema}_atras_bajo_guardar_o_bajo_el_selector'] = not malos_atras
        R[f'ok_{tema}_atras_en_text'] = not malos_atras and not malos_color
        R[f'ok_{tema}_atras_sin_cambios_vuelve_a_ajustes'] = not malos_atras and not malos_vuelve
        R[f'ok_{tema}_rotulo_escondido_a_la_vista'] = not malos_rotulo
        R[f'ok_{tema}_control_lector_lee_el_rotulo'] = not malos_lector
        R[f'ok_{tema}_rotulo_sigue_para_el_lector'] = not malos_lector_arbol   # crítica: pasa con 1ab6204 (el label se ve); atrapa display:none
        R[f'{tema}_malos'] = dict(atras=malos_atras, color=malos_color, vuelve=malos_vuelve, rotulo=malos_rotulo, lector=malos_lector, arbol=malos_lector_arbol, control=malos_control)
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u03', caso)
