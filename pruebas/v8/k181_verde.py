"""K181 (spec 6v8.104, voto K023b: «El nombre sigue en verde»), 29 nov 2026.

En «Tu mes» (#payOrder), en cada fila con ✓ (.row-btn.ok), el nombre va en --green. Nada más cambia de color ni de cifra contra la misma
página con la capa apagada (<html data-k181="no">, v8/css/99m-nombre-verde.css).

Usa los cuatro casos de pruebas/v7114/k023b_color.py (usuario_todo, usuario_medias, usuario_lleno, sembrado), con sus mismos toques y
su mismo reloj, a 440×956 y 320×568, de día y de noche. En cada uno lee la tarjeta con la capa prendida y, en la misma página, apagada.
  - ok_nombre_verde: el nombre de cada fila con ✓ == --green del tema;
  - control_apagada_tinta: con la capa apagada ese nombre NO es verde (si no, la prueba no mide la capa);
  - ok_resto_igual: todo lo demás (línea chica, monto, flecha, filas sin ✓, «Lo que te queda») tiene el mismo color con y sin la capa,
    y las cifras son las mismas;
  - ok_monto_flecha_text y ok_chica_gris: lo demás de K023b sigue (monto y flecha en --text, línea chica en --muted con su ✓);
  - las filas con ✓ que el caso espera, y sin errores de consola.
ok_otras_filas_igual de k023b_color.py compara contra la v7.114 y la regla de filas del Corredor cambió todas las filas: falla en
la v8. Que esa parte sea vieja es una PROPUESTA que espera a Wil; mientras tanto sigue en la lista y su falla se cuenta.

Uso (desde pruebas/): python3 v8/k181_verde.py [carpeta app]   APP=…  SOLO=caso  CHROME=…
MUTANTE=1 apaga la capa también en la primera lectura: tiene que fallar. Con 1e53c335 falla (el nombre en tinta).
Usa assert; imprime un JSON por caso.
"""
import asyncio, json, os, sys, traceback
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7114'))
import k023b_color as K
from playwright.async_api import async_playwright

APP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.environ.get('APP', os.path.join(K.RAIZ, 'app')))
MUT = os.environ.get('MUTANTE') == '1'
APAGAR = "()=>{document.documentElement.dataset.k181='no'}"
PRENDER = "()=>{delete document.documentElement.dataset.k181}"


async def leer(b, base, est, pasos, tema, W, H):
    ctx, pg, errs = await K.abrir(b, base, est, tema, W, H)
    try:
        await pasos(pg)
        await K.a_tu_plata(pg)
        await pg.evaluate("()=>{const e=document.getElementById('payOrder');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-16)}")
        await pg.wait_for_timeout(2000)   # los carretes ruedan hasta 1,8 s
        await pg.evaluate(APAGAR if MUT else PRENDER); await pg.wait_for_timeout(80)
        on = await pg.evaluate(K.LEER)
        await pg.evaluate(APAGAR); await pg.wait_for_timeout(80)
        off = await pg.evaluate(K.LEER)
        await pg.evaluate(PRENDER)
        return on, off, errs
    finally:
        await ctx.close()


def revisar(clave, N, O):
    T = N['tokens']; R = {}
    ok_n = [f for f in N['filas'] if f['ok']]; ok_o = [f for f in O['filas'] if f['ok']]
    R['nombres_con_ok'] = [(f['nombre'], f['c_nombre'], g['c_nombre']) for f, g in zip(ok_n, ok_o)]
    R['tokens'] = T
    R['ok_hay_filas_con_ok'] = len(ok_n) == K.ESPERA[clave]['con_ok'] == len(ok_o)
    R['ok_tokens_distintos'] = len({T['text'], T['green'], T['muted']}) == 3 and T == O['tokens']
    R['ok_nombre_verde'] = bool(ok_n) and all(f['c_nombre'] == T['green'] for f in ok_n)
    R['control_apagada_tinta'] = bool(ok_o) and all(f['c_nombre'] != T['green'] for f in ok_o)
    sin = lambda L, quitar: [{k: v for k, v in f.items() if not (quitar and f['ok'] and k == 'c_nombre')} for f in L['filas']] + [L['total']]
    R['ok_resto_igual'] = sin(N, True) == sin(O, True) and K.cifras(N) == K.cifras(O)
    if not R['ok_resto_igual']:
        R['dif'] = [[a, b] for a, b in zip(sin(N, True), sin(O, True)) if a != b][:3]
    R['ok_monto_flecha_text'] = bool(ok_n) and all(f['c_monto'] == T['text'] and f['c_flecha'] == T['text'] and f['flecha'] == '›' for f in ok_n)
    R['ok_chica_gris'] = bool(ok_n) and all(f['chica'].endswith('✓') and f['c_chica'] == T['muted'] for f in ok_n)
    R['ok_menos'] = bool(ok_n) and all(f['monto'].startswith(K.MENOS + '₡') for f in ok_n)
    R['ok_sin_desborde'] = not N['desborda']
    return R


async def main():
    base = K.servir(APP); fallan = []; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=K.CHROME, args=['--no-sandbox'])
        for nombre, est, pasos, clave in K.CASOS:
            if K.SOLO and nombre not in K.SOLO:
                continue
            for W, H in K.ANCHOS:
                for tema, tn in K.TEMAS:
                    quien = f'{nombre}@{W}-{tn}'; n += 1
                    try:
                        N, O, errs = await leer(b, base, est, pasos, tema, W, H)
                        R = revisar(clave, N, O); R['errores'] = errs
                        R['ok_tema'] = N['tema'] == tema and N['ancho'] == W
                    except Exception as ex:
                        R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                             'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'k181' in l or 'k023b' in l][-4:]}
                    malos = [k for k, v in R.items() if (k.startswith('ok_') or k.startswith('control_')) and not v] + \
                        (['excepcion'] if 'excepcion' in R else []) + (['errores de consola'] if R.get('errores') else [])
                    R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
                    print(json.dumps({'caso': quien, 'app': APP, 'mutante': MUT, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
                    if malos:
                        fallan.append(quien)
        await b.close()
    print(json.dumps({'resumen': 'v8/k181_verde', 'app': APP, 'casos': n, 'pasan': n - len(fallan), 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'k181_verde falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(main())
