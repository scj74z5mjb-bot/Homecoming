"""_rev780.py · una revisión completa de un estado de Tu plata contra el modelo de 6u (lo usan varios casos). No es una prueba."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import (Dif, comparar, pos_ok, hoy_de, modelo, partes, leer, leer_hoy, esperar, iso, jsround)  # noqa: E402,F401


async def aplicar_estado(pg, est, reloj=None, tab='savings', espera=70):
    """Pone el estado, el reloj, el tema y el idioma de `est` y dibuja `tab`."""
    if reloj:
        await pg.clock.set_fixed_time(reloj)
    await pg.evaluate("""([e,t])=>{try{closeSheet(true)}catch(_){}S=e;save(true);try{applyTheme()}catch(_){}tab=t;render(true)}""", [est, tab])
    await esperar(pg, espera)


async def revisar(pg, est, reloj, D, con_hoy=True, etiqueta='', arriba=None, con_barras=True):
    """Dibuja Tu plata (y Hoy) con `est` y compara todo con el modelo. Devuelve (dif, m, rd)."""
    hoy = hoy_de(reloj)
    lang = est.get('lang', 'es')
    await aplicar_estado(pg, est, reloj)
    hoy_rd = await leer_hoy(pg) if con_hoy else None
    for intento in (0, 1):
        mp = await partes(pg)
        rd = await leer(pg, D, lang)
        m = modelo(est, hoy, mp)
        dif = Dif()
        # controles: lo que 6u no cambia y el modelo da por hecho
        # `free` sale de monthParts() (inc − ess − debt − fund − yr, 6q.2). freeCash() no se exige igual: 6u dice que no cambia cómo se calcula, pero
        # si quien construye le resta G ahí mismo, la prueba no se enreda (la cuenta se compara en pantalla).
        dif.verifica('control', mp['dias'] == m['dias'] and mp['last'] == iso(m['L']),
                     lambda: f"{etiqueta}paydays() {mp['last']}/{mp['dias']} ≠ {iso(m['L'])}/{m['dias']}")
        dif.verifica('control', mp['ess'] == jsround(est['essentials']) and mp['inc'] == jsround(est['salary']), f'{etiqueta}monthParts() ess/inc ≠ el estado')
        comparar(dif, m, rd, D, lang, hoy_rd, con_barras=con_barras, etiqueta=etiqueta)
        if arriba is not None and m['ok']:
            pos_ok(dif, rd, arriba, etiqueta)
        if 'barras' not in dif.d:
            break
        await esperar(pg, 500)
    return dif, m, rd


async def revisar_actual(pg, reloj, D, etiqueta='', arriba=None, con_barras=True):
    """Lo mismo que revisar(), pero con el S que la página ya tiene (después de tocar cosas): lo lee de la página, dibuja Tu plata y compara."""
    est = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}tab='savings';render(true)}")
    await esperar(pg, 90)
    hoy = hoy_de(reloj)
    lang = est.get('lang', 'es')
    hoy_rd = await leer_hoy(pg)
    mp = await partes(pg)
    rd = await leer(pg, D, lang)
    m = modelo(est, hoy, mp)
    dif = Dif()
    comparar(dif, m, rd, D, lang, hoy_rd, con_barras=con_barras, etiqueta=etiqueta)
    if arriba is not None and m['ok']:
        pos_ok(dif, rd, arriba, etiqueta)
    return dif, m, rd, est
