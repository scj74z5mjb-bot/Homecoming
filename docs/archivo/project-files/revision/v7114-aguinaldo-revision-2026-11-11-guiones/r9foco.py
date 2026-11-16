"""Revisión · 6bn.9: ¿dónde queda el foco después de tocar «A tu ahorro» con el teclado (Enter)? Uso: python3 r9foco.py <app>"""
import sys, json, asyncio, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r9base import *
async def main():
    base = servir(sys.argv[1])
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg, errs = await nueva(br)
        est = estado([deuda('c', 'Tarjeta', 'card', 104500, 10000, 20, apr=0)], [], essentials=300000, aguinaldo=600000, aguiYear=2026, budget=10000)
        await cargar(pg, base, '2026-12-05', est); await hoja(pg)
        await pg.focus('#ingSug [data-action=agui-sobra][data-v=fund]')
        antes = await pg.evaluate("()=>{const a=document.activeElement;return a.tagName+' '+(a.dataset.v||a.id||a.className)}")
        await pg.keyboard.press('Enter'); await pg.wait_for_timeout(200)
        despues = await pg.evaluate("()=>{const a=document.activeElement;return a.tagName+' '+(a.dataset&&a.dataset.v||a.id||a.className)}")
        marcado = await pg.evaluate("()=>[...document.querySelectorAll('#ingSug [data-action=agui-sobra]')].map(b=>b.dataset.v+':'+b.getAttribute('aria-pressed'))")
        print(json.dumps({'foco_antes': antes, 'foco_despues': despues, 'marcado': marcado}, ensure_ascii=False))
        await br.close()
asyncio.run(main())
