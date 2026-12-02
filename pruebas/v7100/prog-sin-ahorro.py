"""v7100/prog-sin-ahorro.py · spec 6cb.4, corrección (Wilmer, 7 nov 04:46:15Z, «con promesa SOLO si hay monto para ahorrar pero si no, sin
promesa»): si la tarjeta «Tus intereses» no muestra «Con tu plan te ahorrás», el paso 2 dice ct_prog_int_b0 («… Tocá para ver más.»).

Una sola deuda pagando solo el mínimo (Tarjeta ₡500,000 al 30 %, mínimo ₡25,000, pago del mes ₡25,000: el plan es el mínimo, así que no
hay ahorro que mostrar), con un pago anotado, salario ₡900,000, lo básico ₡400,000 y ₡50,000 ahorrados (estado escrito a mano, PRO apagado,
el recorrido de Hoy visto y el de Progreso no). El recorrido de Progreso sale solo y tiene 5 pasos: ct_prog1 (#jarHero), ct_prog_int_t +
ct_prog_int_b0 (#intCard), ct_prog_tl (#tuLista), ct_prog_fd + ct_prog_fd_b (la tarjeta del ahorro) y ct_prog2b (#stkCard).
  · ok_*_sin_promesa          ningún paso dice ct_prog_int_b («Tocá para ver cuánto te ahorrás»)
  · ok_control_*              una deuda, el pago del mes igual al mínimo, #intCard y #tuLista en Progreso
  · ok_control_*_tarjeta_ahorro  #intCard NO muestra «Con tu plan te ahorrás»
Mismas comprobaciones que las otras variantes (_prog.variante): 5 pasos, textos exactos, marcos, distancia. Falla con d4027621 (el paso 2
promete el ahorro) y pasa con 78ea61ed. A 320, 390 y 440, de día, ES y EN. Uso: python v7100/prog-sin-ahorro.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import estado, deuda, pago, TIPS_HOY, TX, norm, ok, combos, correr_uno  # noqa: E402
from _prog import variante, TAM_VAR  # noqa: E402
import _prog  # noqa: E402
_prog.INIT = ('window.__v8Logros=true',)  # K233: mide «Tus logros», así que corre con logros (6v8.85 punto 6, «Las pruebas que miden la fila, el álbum o el aviso corren con `true`»)

ESPERADO = [('ct_prog1_t', 'ct_prog1_b', 'jar'), ('ct_prog_int_t', 'ct_prog_int_b0', 'int'), ('ct_prog_tl_t', 'ct_prog_tl_b', 'tl'),
            ('ct_prog_fd_t', 'ct_prog_fd_b', 'fund'), ('ct_prog2b_t', 'ct_prog2b_b', 'stk')]
CONTROL = """()=>({deudas:S.debts.length,pagos:S.payments.length,budget:S.budget,min:S.debts[0]&&S.debts[0].min,
  int:!!document.getElementById('intCard'),lista:!!document.getElementById('tuLista'),
  agregue:!!document.querySelector('#view [data-action=fund][data-k=add]'),logros:!!document.getElementById('stkCard')})"""


def est_(lang):
    return estado([deuda('d1', 'Tarjeta', 'card', 500000, 25000, 15, apr=30)], [pago('p1', 'd1', '2026-10-15', 25000, 12500)],
                  lang=lang, budget=25000, essentials=400000, salary=900000, fund={'balance': 50000, 'monthly': 0}, tips=dict(TIPS_HOY), toured=True)


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(tamanos=TAM_VAR):
        k = f'{W}_{tema}_{lang}'
        pasos = await variante(b, R, k, W, H, tema, lang, est_(lang), '', ESPERADO, CONTROL,
                               lambda c: c['deudas'] == 1 and c['pagos'] == 1 and c['budget'] == c['min'] and c['int'] and c['lista'] and c['agregue']
                               and c['logros'], demo=False, int_ahorro=False)
        ok(R, f'{k}_sin_promesa', bool(pasos) and all(norm(p['b']) != norm(TX[lang]['ct_prog_int_b']) for p in pasos), [p['b'] for p in pasos])
    return R


if __name__ == '__main__':
    correr_uno('prog-sin-ahorro', caso)
