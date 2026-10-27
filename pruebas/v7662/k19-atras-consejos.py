"""k19-atras-consejos · spec 6r.15 (v7.66.7): atrás cierra los consejos de una pestaña y no vuelven solos (spec 6l A, F2).

Qué mide, con los datos de EST (recorrido de Hoy ya visto, consejos de Tu plata sin ver), a 390 × 844, con y sin «reducir movimiento»:
  · a) se abren los consejos de Tu plata con startTour('savings') y, al rato, atrás (el del navegador);
  · b) se toca la pestaña Tu plata, se espera a que los consejos salgan solos y, apenas salen, atrás;
  en los dos: justo después de atrás los consejos están cerrados (control), y 3 s después siguen cerrados, la página no queda trabada
  (body sin position fixed), no se dieron por vistos (S.tips sin «money») y quedan guardados en el paso donde estaban (S.tourStep = money, 0).
Con 76b2d4e falla: el aviso que la app se dejaba pendiente al abrirlos los vuelve a abrir unos 0,7 s después de atrás.
Escrita por quien construye (regla 12): lo esperado sale del spec 6l A (F2) y 6r.15, no del código.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402

ESTADO = "(()=>({tourI,tourTab,tab,fijo:document.body.style.position==='fixed',vistos:S.tips?Object.keys(S.tips).filter(k=>S.tips[k]):null,paso:S.tourStep||null}))()"


async def caso(nueva):
    R = {}
    for reducir in (True, False):
        for modo in ('a', 'b'):
            k = f'{modo}_{"reducir" if reducir else "movimiento"}'
            ctx, pg, errs = await nueva(est=EST(toured=True, tips={}), reducir=reducir)
            await pg.evaluate("tab='today';render()"); await esperar(pg, 500)
            if modo == 'a':
                await pg.evaluate("startTour('savings')")
                await esperar(pg, 250)
            else:
                await pg.evaluate("document.querySelector('.tabs [data-tab=savings]').click()")
                await pg.wait_for_function("tourI===0&&tourTab==='savings'", timeout=6000, polling=20)
            a = await pg.evaluate(ESTADO)
            R[f'ok_control_{k}_abiertos'] = a['tourI'] == 0 and a['tourTab'] == 'savings'
            await pg.go_back(); await esperar(pg, 150)
            b = await pg.evaluate(ESTADO)
            R[f'ok_control_{k}_atras_los_cierra'] = b['tourI'] < 0
            await esperar(pg, 3000)
            c = await pg.evaluate(ESTADO)
            R[f'info_{k}'] = {'antes': a, 'atras': b, 'despues_3s': c}
            R[f'ok_{k}_siguen_cerrados'] = c['tourI'] < 0
            R[f'ok_{k}_pagina_suelta'] = not c['fijo']
            R[f'ok_{k}_no_se_dan_por_vistos'] = c['vistos'] is not None and 'money' not in c['vistos']
            R[f'ok_{k}_quedan_en_su_paso'] = bool(c['paso']) and c['paso'].get('t') == 'money' and c['paso'].get('i') == 0
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k19-atras-consejos', caso)
