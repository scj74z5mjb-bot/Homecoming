"""q25 · «Pruebas de la v7.64», Hoy: `pruebas/v763/p16.py` (6m.2, la cajita como pieza) tiene que pasar desde la v7.64, su primer uso.

Corre el caso p16 tal cual (su archivo y su estado EST de v763/_v763.py), con el corredor de la v7.64 (_v764.hacer_nueva: el mismo contexto que
el de la v7.63, con reloj fijo, sin service worker y «reducir movimiento»; además pone el idioma del estado y acepta V764_INIT).
Con la v7.63 falla (no hay cajitas), como dice v763test.py; desde la v7.64 tiene que pasar sin tocar p16.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(1, os.path.join(AQUI, '..', 'v763'))
from _v764 import solo_este  # noqa: E402
import p16  # noqa: E402


async def caso(nueva):
    return await p16.caso(nueva)


if __name__ == '__main__':
    solo_este('q25', caso)
