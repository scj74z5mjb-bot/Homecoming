"""v7100/prog-sin-basico.py · spec 6az.3, paso 3 sin lo básico: el cuerpo es ct_prog_fdn_b.

Datos de ejemplo (PRO apagado) con lo básico en 0 (S.essentials=0, como quien no lo anotó). El recorrido de Progreso sale solo y tiene 5 pasos:
ct_prog1 (#jarHero), ct_prog_int (#intCard; v7.111 · spec 6cb.4), ct_prog_tl (#tuLista), ct_prog_fd_t + ct_prog_fdn_b (la tarjeta del ahorro, del rótulo a «Agregué»/«Usé») y ct_prog2b
(#stkCard; el paso 2 con ct_prog_int_b, porque la tarjeta muestra «Con tu plan te ahorrás», 6cb.4 corrección; v7.111 · spec 6cb.3: el paso 4 es siempre «Tu álbum», antes era ct_prog2 en «Deshacer el último pago»). Mismas comprobaciones que prog-ejemplo (ok_*_sale, ok_*_4_pasos, ok_*_textos, ok_*_pN_*, ok_*_distancia).
  · ok_control_*   lo básico en 0, con deudas y pagos, y la tarjeta del ahorro con «Agregué» y «Usé»
A 320, 390 y 440, de día, ES y EN. Uso: python v7100/prog-sin-basico.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import base_vacia, combos, correr_uno  # noqa: E402
from _prog import variante, TAM_VAR  # noqa: E402
import _prog  # noqa: E402
_prog.INIT = ('window.__v8Logros=true',)  # K233: mide «Tus logros», así que corre con logros (6v8.85 punto 6, «Las pruebas que miden la fila, el álbum o el aviso corren con `true`»)

ESPERADO = [('ct_prog1_t', 'ct_prog1_b', 'jar'), ('ct_prog_int_t', 'ct_prog_int_b', 'int'), ('ct_prog_tl_t', 'ct_prog_tl_b', 'tl'), ('ct_prog_fd_t', 'ct_prog_fdn_b', 'fund'),
            ('ct_prog2b_t', 'ct_prog2b_b', 'stk')]   # 6cb.3
CONTROL = """()=>({basico:S.essentials,deudas:S.debts.length,pagos:S.payments.length,
  agregue:!!document.querySelector('#view [data-action=fund][data-k=add]'),use:!!document.querySelector('#view [data-action=fund][data-k=use]')})"""


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(tamanos=TAM_VAR):
        k = f'{W}_{tema}_{lang}'
        await variante(b, R, k, W, H, tema, lang, base_vacia(lang), 'S.essentials=0', ESPERADO, CONTROL,
                       lambda c: c['basico'] == 0 and c['deudas'] > 0 and c['pagos'] > 0 and c['agregue'] and c['use'],
                       int_ahorro=True)   # 6cb.4, corrección: la tarjeta muestra «Con tu plan te ahorrás» → ct_prog_int_b
    return R


if __name__ == '__main__':
    correr_uno('prog-sin-basico', caso)
