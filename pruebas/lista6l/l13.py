"""l13 · arreglo 1, filas, en inglés (spec 6l S; regla 7): lo mismo que l12 con la bienvenida hecha en inglés («All my debts»): la fila dice
«₡150,000 a month · 20% · due on the 15th»; Tu plan, «Your payments»; «Change my payment», «Your payments add up to ₡150,000 a month…»; con
₡20,000 de más, «…₡20,000 more than your payments…». Ninguno dice «installment» ni «minimum»."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *
from l12 import revisar


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(reloj='2026-10-02T10:00:00-06:00', reducir=True, locale='en-US')
    await bienvenida(pg, '2500000', '150000', '600000', ingles=True)
    await revisar(pg, R, 'en')
    R['errores'] = errs; await ctx.close(); return R

if __name__ == '__main__':
    correr('l13', caso)
