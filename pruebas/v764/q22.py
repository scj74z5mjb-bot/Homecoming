"""q22 · 6m.1 k (6e8 C; 6l G; Q7) y el texto nuevo de ct_today3_b (aprobado el 17 oct): el recorrido de Hoy.

Qué mide, con EST (con lo básico), desde «¿Cómo funciona esta pantalla?» de Hoy (390 de día y de noche, 320 en español; 375 y 440×956 en inglés):
  - siguen siendo 4 tarjetas (se cuenta con «Siguiente» hasta que se cierra);
  - la 1 ilumina la cajita de las horas (eb_hours): la caja del recorrido (#tourHole) la contiene, con 12 px o menos de más por lado;
  - la 3 ilumina la cajita «Hasta tu día de pago» (eb_until), igual;
  - el texto de la 3 es el nuevo: «Es un cálculo: lo que te queda hasta tu día de pago.» / «It is an estimate: what you have left until your
    payday.»; en el diccionario y en la tarjeta del recorrido; ya no nombra «Ver de dónde sale» (until_open).
Control: el recorrido abre, y la tarjeta 1 trae el título ct_today1_t.
Con la v7.63 falla: no hay cajitas (la 1 ilumina #hoursCard y la 3 #untilCard), y ct_today3_b nombra «Ver de dónde sale».

Supuestos: el recorrido se abre con la fila ct_help de Hoy y avanza con #tourNext, y la caja iluminada es #tourHole, como en la v7.63 (el spec
dice que el recorrido sigue); la cajita se busca por su rótulo como en q02.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import CAJITA_JS, EST, TX, a_pestana, esperar, js, solo_este, t, tocar_marcado  # noqa: E402

PASO_JS = CAJITA_JS + r"""
const [L,nuevo]=arg;const h=document.getElementById('tourHole');const c=document.getElementById('tour');const caja=L?cajitaDe(L):null;
const cuerpo=c&&!c.hidden&&nuevo?[...c.querySelectorAll('*')].filter(x=>vis(x)&&lo(x.textContent).startsWith(lo(nuevo).slice(0,12))).map(x=>n(x.textContent)).pop()||null:null;
return {abierto:!!c&&!c.hidden,texto:c&&!c.hidden?n(c.innerText||c.textContent):'',cuerpo,hoyo:h&&!h.hidden?R(h):null,cajita:caja?caja.rect:null}"""


def contiene(ho, bo, mas=12):
    return bool(ho and bo) and ho[0] <= bo[0] + 1 and ho[1] <= bo[1] + 1 and ho[2] >= bo[2] - 1 and ho[3] >= bo[3] - 1 and \
        bo[0] - ho[0] <= mas and bo[1] - ho[1] <= mas and ho[2] - bo[2] <= mas and ho[3] - bo[3] <= mas


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
        await a_pestana(pg, 'today')
        nuevo = TX[lang]['ct_today3_b']
        R[f'ok_{k}_ct_today3_b_nuevo_en_el_diccionario'] = await t(pg, 'ct_today3_b') == nuevo
        await tocar_marcado(pg, "const L=busca(view(),arg,'igual');for(const e of L){const b=botonDe(e);if(b)return b}return null", await t(pg, 'ct_help'), espera=1000)
        rot = {1: await t(pg, 'eb_hours'), 3: await t(pg, 'eb_until')}
        pasos, i = [], 0
        while i < 8:
            d = await pg.evaluate(js(PASO_JS), [rot.get(i + 1), nuevo if i == 2 else None])
            if not d['abierto']:
                break
            pasos.append(d); i += 1
            await pg.click('#tourNext'); await esperar(pg, 1100)
        R[f'info_{k}_pasos'] = pasos
        R[f'ok_control_{k}_recorrido_abre'] = bool(pasos) and (await t(pg, 'ct_today1_t')) in pasos[0]['texto']
        R[f'ok_{k}_cuatro_tarjetas'] = len(pasos) == 4
        if len(pasos) >= 3:
            R[f'ok_{k}_la_1_ilumina_las_horas'] = contiene(pasos[0]['hoyo'], pasos[0]['cajita'])
            R[f'ok_{k}_la_3_ilumina_hasta_tu_dia_de_pago'] = contiene(pasos[2]['hoyo'], pasos[2]['cajita'])
            R[f'ok_{k}_la_3_dice_el_texto_nuevo'] = pasos[2]['cuerpo'] == nuevo
            R[f'ok_{k}_la_3_no_nombra_ver_de_donde_sale'] = (await t(pg, 'until_open') or '§').replace('›', '').strip() not in pasos[2]['texto']
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q22', caso)
