"""v7100/prog-sin-pagos.py · spec 6az.3, paso 4 sin pagos anotados: ilumina la fila «Tus logros» (#stkCard) con ct_prog2b.

Datos de ejemplo (PRO apagado) sin pagos (S.payments=[]): no hay «Deshacer el último pago». El recorrido de Progreso sale solo y tiene 5 pasos:
ct_prog1 (#jarHero), ct_prog_int (#intCard: hay deudas, así que la tarjeta sale; v7.111 · spec 6cb.4; con «Con tu plan te ahorrás» en la tarjeta, ct_prog_int_b), ct_prog_tl (#tuLista), ct_prog_fd + ct_prog_fd_b (con lo básico) y ct_prog2b (#stkCard).
  · ok_control_*   sin pagos, sin «Deshacer el último pago», con deudas, lo básico, #intCard, #tuLista y #stkCard
A 320, 390 y 440, de día, ES y EN. Uso: python v7100/prog-sin-pagos.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import base_vacia, combos, correr_uno  # noqa: E402
from _prog import variante, TAM_VAR  # noqa: E402
import _prog  # noqa: E402
_prog.INIT = ('window.__v8Logros=true',)  # K233: mide «Tus logros», así que corre con logros (6v8.85 punto 6, «Las pruebas que miden la fila, el álbum o el aviso corren con `true`»)

ESPERADO = [('ct_prog1_t', 'ct_prog1_b', 'jar'), ('ct_prog_int_t', 'ct_prog_int_b', 'int'), ('ct_prog_tl_t', 'ct_prog_tl_b', 'tl'), ('ct_prog_fd_t', 'ct_prog_fd_b', 'fund'),
            ('ct_prog2b_t', 'ct_prog2b_b', 'stk')]
CONTROL = """()=>({pagos:S.payments.length,deudas:S.debts.length,basico:S.essentials,deshacer:!!document.querySelector('#view [data-action=undo-pay]'),
  lista:!!document.getElementById('tuLista'),int:!!document.getElementById('intCard'),logros:!!document.getElementById('stkCard')})"""


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(tamanos=TAM_VAR):
        k = f'{W}_{tema}_{lang}'
        await variante(b, R, k, W, H, tema, lang, base_vacia(lang), 'S.payments=[]', ESPERADO, CONTROL,
                       lambda c: c['pagos'] == 0 and not c['deshacer'] and c['deudas'] > 0 and c['basico'] > 0 and c['lista'] and c['int'] and c['logros'],
                       int_ahorro=True)   # 6cb.4, corrección: la tarjeta muestra «Con tu plan te ahorrás» → ct_prog_int_b
    return R


if __name__ == '__main__':
    correr_uno('prog-sin-pagos', caso)
