# _d.py · ayuda de la ronda P059 agente D (no es prueba). Usa _v780 (reloj fijo 28 oct 2026 10:00 CR) y sirve la app del worktree.
import os, sys, json, asyncio
W = os.environ.get('W059', '/tmp/claude-0/w059d')
os.environ.setdefault('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
sys.argv = [sys.argv[0], os.path.join(W, 'app')]
sys.path.insert(0, os.path.join(W, 'pruebas', 'v780'))
from _v780 import *  # noqa
from _v780 import hacer_nueva, poner, aplicar, est_base, grp_de, gasto, MAQUETA_A, CHROME, async_playwright, RELOJ, IDS  # noqa
def out(**k):
    print(json.dumps(k, ensure_ascii=False, default=str))
