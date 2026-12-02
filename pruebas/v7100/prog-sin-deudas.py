"""v7100/prog-sin-deudas.py · spec 6az.3, paso 2 sin deudas: «Tu lista» no sale.

Sin deudas ni pagos, con salario ₡900,000, lo básico ₡400,000 y ₡50,000 ahorrados (estado escrito a mano, PRO apagado, el recorrido de Hoy
visto y el de Progreso no). El recorrido de Progreso sale solo y tiene 3 pasos: ct_prog1 (#jarHero), ct_prog_fd + ct_prog_fd_b (la tarjeta
del ahorro) y ct_prog2b (#stkCard, porque no hay pagos). Ningún paso dice «Tu lista».
v7.111 · spec 6cb.4: sin deudas ni pagos tampoco sale la tarjeta «Tus intereses» (#intCard) ni su paso; siguen los 3 pasos.
  · ok_*_sin_tu_lista   ningún paso tiene el título ct_prog_tl_t
  · ok_*_sin_intereses  ningún paso tiene el título ct_prog_int_t (6cb.4)
  · ok_control_*        sin deudas ni pagos, sin #tuLista ni #intCard, con la tarjeta del ahorro y #stkCard
A 320, 390 y 440, de día, ES y EN. Uso: python v7100/prog-sin-deudas.py ../app
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import estado, TIPS_HOY, TX, norm, ok, combos, correr_uno  # noqa: E402
from _prog import variante, TAM_VAR  # noqa: E402
import _prog  # noqa: E402
_prog.INIT = ('window.__v8Logros=true',)  # K233: mide «Tus logros», así que corre con logros (6v8.85 punto 6, «Las pruebas que miden la fila, el álbum o el aviso corren con `true`»)

ESPERADO = [('ct_prog1_t', 'ct_prog1_b', 'jar'), ('ct_prog_fd_t', 'ct_prog_fd_b', 'fund'), ('ct_prog2b_t', 'ct_prog2b_b', 'stk')]
CONTROL = """()=>({deudas:S.debts.length,pagos:S.payments.length,int:!!document.getElementById('intCard'),lista:!!document.getElementById('tuLista'),tarrito:!!document.getElementById('jarHero'),
  agregue:!!document.querySelector('#view [data-action=fund][data-k=add]'),logros:!!document.getElementById('stkCard')})"""


def est_(lang):
    return estado([], lang=lang, essentials=400000, salary=900000, fund={'balance': 50000, 'monthly': 20000}, tips=dict(TIPS_HOY), toured=True)


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(tamanos=TAM_VAR):
        k = f'{W}_{tema}_{lang}'
        pasos = await variante(b, R, k, W, H, tema, lang, est_(lang), '', ESPERADO, CONTROL,
                               lambda c: c['deudas'] == 0 and c['pagos'] == 0 and not c['int'] and not c['lista'] and c['tarrito'] and c['agregue'] and c['logros'], demo=False)
        ok(R, f'{k}_sin_tu_lista', bool(pasos) and all(norm(p['t']) != norm(TX[lang]['ct_prog_tl_t']) for p in pasos), [p['t'] for p in pasos])
        ok(R, f'{k}_sin_intereses', bool(pasos) and all(norm(p['t']) != norm(TX[lang]['ct_prog_int_t']) for p in pasos), [p['t'] for p in pasos])
    return R


if __name__ == '__main__':
    correr_uno('prog-sin-deudas', caso)
