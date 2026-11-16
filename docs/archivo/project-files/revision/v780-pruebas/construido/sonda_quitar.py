# Revisión v7.80 · ¿a dónde vuelve la persona después de «Quitar» un gasto abierto desde «Ver los 4 gastos»? ¿La lista ya no lo trae y el total baja?
# Solo lee. Usa los ayudantes de la prueba independiente (pruebas/v780). Uso: CHROME=... python sonda_quitar.py <carpeta pruebas/> <app> <salida.json>
import asyncio, json, os, sys
PRUEBAS = sys.argv[1]
sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3]]
sys.path.insert(0, os.path.join(PRUEBAS, 'v780'))
from _v780 import hacer_nueva, CHROME, RELOJ, diccionario, tx  # noqa: E402
from _rev780 import aplicar_estado  # noqa: E402
from _ui780 import hoja, tocar, tocar_caja, tocar_fila, confirmar  # noqa: E402
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location('c11', os.path.join(PRUEBAS, 'v780', 'c11-hojas.py'))
c11 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c11)
from playwright.async_api import async_playwright  # noqa: E402


async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(est=c11.estado_flujo(), arriba=False)
        D = await diccionario(pg)
        await aplicar_estado(pg, c11.estado_flujo(), RELOJ)
        await tocar_caja(pg, 'casa')
        await tocar(pg, tx(D, 'es', 'bg_all', n=4), exacto=False)
        h = await hoja(pg); R['lista_antes'] = {'titulo': h.get('titulo'), 'filas': [f['texto'] for f in h.get('filas', [])]}
        await tocar_fila(pg, 0)
        h = await hoja(pg); R['hoja_del_gasto'] = h.get('titulo')
        await tocar(pg, tx(D, 'es', 'remove_short'), exacto=False)
        await confirmar(pg, 700)
        h = await hoja(pg)
        R['despues_de_quitar'] = {'abierta': h.get('abierta'), 'titulo': h.get('titulo'), 'filas': [f['texto'] for f in h.get('filas', [])]}
        R['bgState_casa'] = await pg.evaluate("()=>bgState().grp.find(x=>x.id==='casa')")
        R['errores'] = errs
        await ctx.close(); await b.close()
    json.dump(R, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(R, ensure_ascii=False, indent=1))

asyncio.run(main())
