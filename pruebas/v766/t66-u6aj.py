"""t66-u6aj · spec 6o.3 c, d y e (C30, C31; U6 «Ajustes», prueba 12): las horas en Ajustes y sin salario.

Qué mide:
  12. Ajustes: con S.hours = 170, la fila dice 39 y abrir y guardar sin tocar deja 170; escribir 48 guarda 208; vacío guarda 173; «abc» guarda 173;
      113 y «0,4» no guardan: el campo se sacude (clase o animación) y la hoja sigue abierta.
      v7.116 · 6bu.2 d: «abc» ya no guarda (queda 208) y 113, «0,4» y «abc» dicen `hrs_range` en el `toast`, que reemplaza la sacudida; la hoja sigue abierta.
  C31. Horas viejas: 1000 al mes → la fila dice 231; 2 al mes → «0»; 0, −1, «abc» y null → «—» (nunca «−1» ni «NaN»); abrir la app no cambia S.hours.
  C30. Sin salario (0) o con S.hours en 0: la cajita de horas de Hoy dice «—», no «0 h»; control: con salario, un número con « h».
Con la v7.65 falla: la fila es por mes (170 → «170»), sin rango; Hoy dice «0 h».
Mutantes: Ajustes que guarda siempre (170 → 173 al guardar sin tocar); «0 h» sin salario; recortar a 112 al abrir.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v766 import (solo_este, estado, deuda, poner, tx, esperar, abrir_ajustes, tocar_texto, estado_app, campos_hoja, U6, cajita, t, abierta,  # noqa: E402
                   horas_semana)

TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
L = U6['es']['f_hours_w']
HRS_RANGE = 'Las horas a la semana van de 1 a 112.'   # v7.116 · 6bu.11 (`hrs_range`, Wil T2): el texto exacto, en el `toast` (6bu.2 c, d)
ULTIMO = {}   # v7.116 · 6bu.2 d: el `toast` que se ve justo después de «Guardar», antes de cerrar la hoja


def est(**k):
    e = estado([deuda('a', 'Tarjeta', 'card', 300000, 15000, 15)], [], name='Ana', tips=dict(TIPS), toured=True)
    e.update(k)
    return e


async def valor_fila(pg):
    return await pg.evaluate("(L)=>{for(const b of document.querySelectorAll('#view button')){const t=b.innerText.replace(/[\\u00a0\\u202f]/g,' ');if(t.startsWith(L))return t.slice(L.length).replace('›','').trim()}return null}", L)


async def guardar_con(pg, texto):
    """Abre la fila, escribe (None: no toca) y toca «Guardar». Devuelve (sacudió, hoja abierta después)."""
    await tocar_texto(pg, L, 'empieza', 'view', 500)
    cs = await campos_hoja(pg)
    if not cs:
        return None, None
    i = cs[0]['id']
    if texto is not None:
        await pg.fill('#' + i, texto)
    await pg.evaluate("(i)=>{const e=document.getElementById(i);window.__sac=false;if(e)e.addEventListener('animationstart',()=>{window.__sac=true});}", i)
    await tocar_texto(pg, tx('es', 'save'), 'igual', 'raiz', 450)
    sac = await pg.evaluate("(i)=>{const e=document.getElementById(i);return !!window.__sac||!!(e&&e.classList.contains('shake'))}", i)
    ULTIMO['toast'] = await pg.evaluate("()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent.trim():null}")   # v7.116 · 6bu.2 d
    ab = await abierta(pg)
    if ab:
        from _v766 import cerrar_hoja
        from _v764 import toca_afuera  # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 450)
    return sac, ab


async def caso(nueva):
    R = {}
    # 12
    ctx, pg, errs = await nueva(390, 844, est=est(hours=170))
    await abrir_ajustes(pg)
    R['ok_12_fila_39'] = await valor_fila(pg) == '39'
    R['info_12_fila'] = await valor_fila(pg)
    await guardar_con(pg, None)
    R['ok_12_sin_tocar_170'] = (await estado_app(pg)).get('hours') == 170
    await guardar_con(pg, '48')
    R['ok_12_48_208'] = (await estado_app(pg)).get('hours') == 208
    await guardar_con(pg, '')
    R['ok_12_vacio_173'] = (await estado_app(pg)).get('hours') == 173
    await guardar_con(pg, '48'); await guardar_con(pg, 'abc')
    # v7.116 · 6bu.2 d (Wil, T2 «No guardar y explicar»): «abc» ya no guarda 173 (6o.3 e cambia); queda lo de antes (48 → 208) y sale `hrs_range` en el `toast`
    R['ok_12_abc_no_guarda_208'] = (await estado_app(pg)).get('hours') == 208
    R['ok_12_abc_avisa_hrs_range'] = ULTIMO.get('toast') == HRS_RANGE
    R['info_12_abc_toast'] = ULTIMO.get('toast')
    await guardar_con(pg, '48')
    for v in ('113', '0,4'):
        sac, ab = await guardar_con(pg, v)
        R[f'ok_12_{v}_no_guarda'] = (await estado_app(pg)).get('hours') == 208
        # v7.116 · 6bu.2 d: `hrs_range` en el `toast` «reemplaza la sacudida sin texto de 66-Q7»; la hoja sigue abierta
        R[f'ok_12_{v}_avisa_hrs_range_y_sigue'] = ULTIMO.get('toast') == HRS_RANGE and bool(ab)
        R[f'info_12_{v}_toast_sacudio'] = (ULTIMO.get('toast'), sac)
    R['errores_12'] = errs; await ctx.close()
    # C31
    for hv, esp in ((1000, '231'), (2, '0'), (0, '—'), (-1, '—'), ('abc', '—'), (None, '—')):
        ctx, pg, errs = await nueva(390, 844, est=est(hours=hv))
        await abrir_ajustes(pg)
        v = await valor_fila(pg)
        S = await estado_app(pg)
        R[f'ok_c31_{hv}'] = v == esp and S.get('hours') == hv
        R[f'info_c31_{hv}'] = (v, S.get('hours'))
        R[f'errores_c31_{hv}'] = errs; await ctx.close()
    R['ok_c31_modelo'] = horas_semana(1000) == 231 and horas_semana(2) == 0
    # C30
    for k, e in (('sin_salario', est(salary=0)), ('horas_0', est(hours=0)), ('control', est())):
        ctx, pg, errs = await nueva(390, 844, est=e)
        c = await cajita(pg, await t(pg, 'eb_hours'))
        txt = c and c['texto']
        R[f'info_c30_{k}'] = txt
        if k == 'control':
            R['ok_control_c30_numero'] = bool(txt) and txt.rstrip(' ›').endswith(' h') and any(ch.isdigit() for ch in txt)
        else:
            R[f'ok_c30_{k}_raya'] = bool(txt) and '—' in txt and '0 h' not in txt
        R[f'errores_c30_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t66-u6aj', caso)
