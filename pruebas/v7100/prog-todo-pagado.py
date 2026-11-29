"""v7100/prog-todo-pagado.py · spec 6v8.102 (B073, Wil 29 nov 07:53:47Z «Saltarlo»): con todas las deudas pagadas, el recorrido de Progreso no trae el paso
«Tu lista» (ct_prog_tl). Datos de ejemplo (PRO apagado) con S.debts[*].balance=0: «Tu lista» está, con todas tachadas, y sus pasos son los 4 de la v8
(sin «Tus logros», 6v8.85) sin «Tu lista»; cada paso ilumina lo suyo y el último no queda lejos de lo que ilumina (las reglas de _prog.variante).
Control: con una sola deuda por pagar (las otras en 0) el paso «Tu lista» sigue (6az.3). La escribió quien construye, no un revisor.
A 320, 390 y 440, de día, ES y EN. Uso: python v7100/prog-todo-pagado.py ../app. Con la app de antes (aa4b3ba8) falla; el mutante: V7100_INIT=archivo con «window.__v8B073=false» (se recarga la página: no sirve ponerlo en el ajuste).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7100 import base_vacia, combos, correr_uno, TX  # noqa: E402
# la beta sale sin logros (6v8.85): el paso 1 dice ct_prog1s_b (v8/js/99f-sin-logros.js), sin «Cada logro trae un sticker.»
TX['es']['ct_prog1s_b'] = 'Las horas que traés de vuelta a casa.'
TX['en']['ct_prog1s_b'] = 'The hours you bring back home.'
from _prog import variante, TAM_VAR  # noqa: E402

SIN_TL = [('ct_prog1_t', 'ct_prog1s_b', 'jar'), ('ct_prog_int_t', os.environ.get('INT_B', 'ct_prog_int_b0'), 'int'), ('ct_prog_fd_t', 'ct_prog_fd_b', 'fund')]  # sin «Tus logros»: en la v8 el recorrido de Progreso tiene 4 pasos (6v8.85)
CON_TL = [('ct_prog1_t', 'ct_prog1s_b', 'jar'), ('ct_prog_int_t', 'ct_prog_int_b', 'int'), ('ct_prog_tl_t', 'ct_prog_tl_b', 'tl'), ('ct_prog_fd_t', 'ct_prog_fd_b', 'fund')]
CONTROL = """()=>({deudas:S.debts.length,conSaldo:S.debts.filter(d=>d.balance>.005).length,basico:S.essentials,
  lista:!!document.getElementById('tuLista'),int:!!document.getElementById('intCard'),logros:!!document.getElementById('stkCard')})"""


async def caso(b):
    R = {'errores': []}
    for W, H, tema, lang in combos(tamanos=TAM_VAR):
        k = f'{W}_{tema}_{lang}'
        await variante(b, R, 'todo_' + k, W, H, tema, lang, base_vacia(lang), 'S.debts.forEach(d=>{d.balance=0})', SIN_TL, CONTROL,
                       lambda c: c['deudas'] > 0 and c['conSaldo'] == 0 and c['lista'] and c['int'] and c['basico'] > 0)
        await variante(b, R, 'una_' + k, W, H, tema, lang, base_vacia(lang), 'S.debts.forEach((d,i)=>{if(i)d.balance=0})', CON_TL, CONTROL,
                       lambda c: c['conSaldo'] == 1 and c['lista'] and c['int'], int_ahorro=True)
    return R


if __name__ == '__main__':
    correr_uno('prog-todo-pagado', caso)
