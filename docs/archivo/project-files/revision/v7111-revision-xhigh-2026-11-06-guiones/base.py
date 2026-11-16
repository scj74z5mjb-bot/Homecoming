"""Revisión v7.111 · lo común: servir una carpeta de la app, abrirla con reloj fijo, cargar un estado, pagar con la interfaz.
Usa servir/JS_PAY/JS_LOAD de h3.py (arnés propio de la Revisión de la v7.109)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h3
from h3 import CH, servir, KEY, JS_PAY, JS_EXTRA, JS_LOAD, cents, mes_mas, ultimo, FRAC

AQUI = os.path.dirname(os.path.abspath(__file__))
V111 = os.environ.get('V111', os.path.join(AQUI, '..', 'v111', 'app'))
V110 = os.environ.get('V110', os.path.join(AQUI, '..', 'v110', 'app'))


async def abrir(br, url, hoy='2026-11-06', lang='es', W=390, H=844):
    ctx = await br.new_context(viewport={'width': W, 'height': H}, service_workers='block', timezone_id='America/Costa_Rica',
                               reduced_motion='reduce', locale='en-US' if lang == 'en' else 'es-CR')
    pg = await ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
    await pg.goto(url + '/manifest.webmanifest')
    await pg.goto(url + '/index.html')
    await pg.wait_for_function("()=>typeof monthPayments==='function'")
    await pg.wait_for_timeout(200)
    return ctx, pg, errs


async def cargar(pg, st, hoy):
    await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
    await pg.evaluate(JS_LOAD, [KEY, json.dumps(st, ensure_ascii=False)])


def base_estado(debts, budget, lang='es', **kw):
    st = {'lang': lang, 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True, 'salary': 900000, 'hours': 173,
          'essentials': 300000, 'payday': 30, 'budget': budget, 'method': 'avalanche', 'planDone': True, 'debts': debts,
          'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'payments': [], 'toured': True,
          'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
          'pro': {'on': False, 'g': [], 'q': {'on': False, 'a': 0}}}
    st.update(kw)
    return st
