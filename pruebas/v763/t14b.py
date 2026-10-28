"""t14b.py · v7.63, punto 14 · A del spec 8e, con céntimos (hallazgo de la revisión independiente, 17 oct).

Cómo se reproduce (palabras del revisor): «el estado de t14 con budget=35000.4… la pantalla dice "Lo de más ₡0" y el recorrido igual
muestra "A cuál le toca primero"». Lo de más se cuenta como lo muestra Tu plan: redondeado al colón.

Qué prueba (390 px, reloj fijo de t14):
  14b-centimos  Tarjeta y Banco de t14 (mínimos ₡35,000) con ₡35,000.40 al mes: Tu plan dice «Lo de más ₡0» y el recorrido de Deudas tiene
                un paso, sin «A cuál le toca primero» (al entrar y con «¿Cómo funciona esta pantalla?»).
  14b-control   ₡35,001 al mes: Tu plan dice «Lo de más ₡1» y el recorrido sigue con dos pasos. Si falla, el arreglo quitó el paso de más.
Termina con assert. Uso igual que t14.py (SOLO=14b-centimos corre uno).
"""
import asyncio, json, os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t14  # noqa: E402
from t14 import DOS, PASO2_T, atajo_al_final, pasos_8e, recorrido, sin_paso2  # noqa: E402   (pasos_8e: sin el atajo de la v7.70.1, spec 6s.1)

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]


async def caso_centimos(nueva):
    R = {}
    pasos, otra = await recorrido(nueva, R, '14b_centimos', DOS, 35000.4, mas='₡0')
    R['ok_14b_centimos_un_paso'] = len(pasos_8e(pasos)) == 1 and atajo_al_final(pasos)
    R['ok_14b_centimos_sin_a_cual_le_toca'] = bool(pasos) and sin_paso2(pasos)
    R['ok_14b_centimos_un_paso_con_la_puerta'] = otra is not None and len(pasos_8e(otra)) == 1 and sin_paso2(otra)
    return R


async def caso_control(nueva):
    R = {}
    pasos, otra = await recorrido(nueva, R, '14b_un_colon', DOS, 35001, mas='₡1', puerta=False)
    q = pasos_8e(pasos)
    R['ok_control_14b_un_colon_dos_pasos'] = len(q) == 2 and q[1]['t'] == PASO2_T and atajo_al_final(pasos)
    return R


t14.CASOS[:] = [('14b-centimos', caso_centimos), ('14b-control', caso_control)]
t14.SOLO[:] = SOLO

if __name__ == '__main__':
    asyncio.run(t14.principal())
