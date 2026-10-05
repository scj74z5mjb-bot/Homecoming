"""l05 · CONTROL del arreglo 5 (spec 6l S): cuando ninguna deuda vence antes del día de pago, la frase completa sigue (es cierta).
Miércoles 21 de octubre de 2026, te pagan el 30, las tres deudas (5, 15 y 20) pagadas en octubre: en noviembre tocan después del 30 de octubre,
así que Hoy dice «Todo lo de este mes está pagado» y «₡520,000 en total. Nada más que hacer hasta que te paguen el 30.». Pasa con v7.55.
La frase se busca sin atarse a «hasta que te paguen» (crítica, fragilidad): D3 (v7.58, `SW_NEUTRO`) puede cambiar esas palabras; lo que se
pide es el total, «Nada más que hacer» y el día de pago. La frase de hoy, entera, queda en info_."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l04 import DEUDAS, PAGOS


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-21T10:00:00-06:00', reducir=True)
    await inyectar(pg, estado(DEUDAS, PAGOS, payday=30, budget=520000, salary=1450000, essentials=800000))
    c = await tarjeta_pago(pg) or {'todo': '', 'cuerpo': ''}
    R['tarjeta'] = c['todo']
    R['ok_titulo'] = 'Todo lo de este mes está pagado' in c['todo']
    R['info_frase_de_v7_55'] = '₡520,000 en total. Nada más que hacer hasta que te paguen el 30.' in c['todo']
    R['ok_frase_completa'] = re.search(r'₡520,000 en total\. Nada más que hacer hasta [^.]{0,40}\bel 30\.', c['todo']) is not None
    R['errores'] = errs; await ctx.close(); return R


if __name__ == '__main__':
    correr('l05', caso)
