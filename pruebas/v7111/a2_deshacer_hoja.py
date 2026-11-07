"""v7111/a2_deshacer_hoja.py · spec 6bj.2 (A2 de la Revisión xhigh de la v7.111): la hoja «Historial de pagos» se dibuja otra vez al deshacer.

Regla 12: la escribe un agente que no hizo el arreglo, desde el texto de 6bj.2: «"Deshacer el último pago", dentro de la hoja "Historial de
pagos", deja la hoja al día: sin la fila deshecha y con "Pagaste en total" nuevo. Si ya no quedan pagos, la hoja se cierra. Sin texto nuevo.»

Todo con clics de verdad (page.click): Progreso › la fila «Historial de pagos» › «Deshacer el último pago» › «Deshacer» de la confirmación.
Casos (reloj fijo 6 nov 2026), ES y EN, a 440 y a 320:
  tres      tres pagos (₡10,000 el último anotado): después de deshacer, la hoja sigue abierta con 2 filas, sin la de ₡10,000, y «Pagaste en total»
            = la suma de los dos que quedan (₡72,500); el estado guardado tiene 2 pagos
  dos_seguidos  deshacer dos veces sin cerrar: la segunda confirmación nombra el que ahora es el último (₡30,000), no el ya deshecho; queda 1 fila
            y «Pagaste en total» ₡42,500
  uno       un solo pago: al deshacer, la hoja se cierra y no quedan pagos
«Pagaste en total» se lee como el número grande cuyo renglón de abajo es el rótulo que la hoja mostraba antes de deshacer (no hay texto nuevo).
Falla con b672fa5b (la hoja se queda con 3 filas y ₡82,500) y pasa con 7c4a9da3.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111/a2_deshacer_hoja.py [ruta/index.html]     (o A2_HTML=…; por defecto ../app/index.html)
Imprime un JSON por caso y un resumen; termina con assert. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, copy, json, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import v7106test as V  # noqa: E402
import v7101test as T  # noqa: E402
from v7101test import ok, cifra, async_playwright  # noqa: E402

_h = os.environ.get('A2_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
D, P = V.D, V.P

DEUDAS = [D('t1', 'Tarjeta', 'card', 500000, 25000, 36), D('l1', 'Préstamo', 'loan', 900000, 42500, 18)]
TRES = [P('a1', 'l1', '2026-10-15', 42500, 13500), P('a2', 't1', '2026-10-20', 30000, 15000), P('a3', 't1', '2026-11-03', 10000, 0, extra=True)]
UNO = [P('b1', 't1', '2026-10-20', 30000, 15000)]
CASOS = {'tres': (TRES, 1), 'dos_seguidos': (TRES, 2), 'uno': (UNO, 1)}

LEE = r"""()=>{const N=__V.N,s=document.getElementById('sheet'),B=document.getElementById('sheetBody');const abierta=!!s&&s.classList.contains('open');
 if(!abierta||!B)return {abierta:false};
 const vis=e=>{const r=e.getBoundingClientRect();return r.width>0.5&&r.height>0.5&&getComputedStyle(e).visibility!=='hidden';};
 const filas=[...B.querySelectorAll('[data-action=dhist]')].filter(vis).map(f=>N(f.innerText));
 const bigs=[...B.querySelectorAll('*')].filter(e=>vis(e)&&e.children.length===0&&/₡/.test(e.innerText)).map(e=>{const p=e.parentElement,n=e.nextElementSibling||(p&&p.nextElementSibling);
   return {t:N(e.innerText),fs:parseFloat(getComputedStyle(e).fontSize),bajo:n?N(n.innerText):''};});
 const h=B.querySelector('h3');return {abierta,title:h?N(h.innerText):'',filas,bigs};}"""


def total_de(v, rotulo):
    """El número grande de «Pagaste en total»: el monto más grande de la hoja cuyo renglón de abajo es el rótulo."""
    c = [b for b in (v.get('bigs') or []) if b['bajo'] == rotulo]
    return cifra(max(c, key=lambda b: b['fs'])['t']) if c else None


async def correr(S, R, cid, pagos, veces, W, H, lang):
    tg = f'{cid}_{W}_{lang}'
    pg = await S.pagina('vacio', W=W, H=H, lang=lang, caso=cid)
    e = V.base(lang); e['debts'] = copy.deepcopy(DEUDAS); e['payments'] = copy.deepcopy(pagos); e['budget'] = 120000
    for d in e['debts']:
        d['onb'] = False
    await V.cargar(pg, e); await V.ir(pg, 'progress')
    await pg.click('#view [data-action=pays]'); await pg.wait_for_timeout(500)
    v0 = await pg.evaluate(LEE)
    grande = max((b for b in v0.get('bigs') or []), key=lambda b: b['fs'], default=None)
    rotulo = grande['bajo'] if grande else None
    R[f'info_antes_{tg}'] = {'filas': len(v0.get('filas') or []), 'pagaste': grande and grande['t'], 'rotulo': rotulo}
    quedan = copy.deepcopy(pagos); confirmaciones = []; v = v0
    for i in range(veces):
        await pg.click('#sheetBody [data-action=undo-pay]'); await pg.wait_for_timeout(450)
        confirmaciones.append(await pg.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?__V.N(c.innerText):null}"))
        await pg.click('#confirmYes'); await pg.wait_for_timeout(600)
        quedan = quedan[:-1]
        v = await pg.evaluate(LEE)
    st = await V.estado_app(pg)
    ids = [p['id'] for p in st['payments']]
    ok(R, f'estado_guardado_{tg}', ids == [p['id'] for p in quedan], {'ids': ids})
    if quedan:
        esp = sum(p['total'] for p in quedan)
        ok(R, f'hoja_al_dia_{tg}', v['abierta'] and len(v['filas']) == len(quedan) and total_de(v, rotulo) == esp,
           {'filas': v.get('filas'), 'pagaste': total_de(v, rotulo), 'esperado': esp, 'antes': len(v0.get('filas') or [])})
        if veces > 1:
            # la segunda confirmación nombra el pago que ahora es el último, no el ya deshecho
            ok(R, f'segunda_pregunta_del_ultimo_que_queda_{tg}', confirmaciones[1] and T.money(pagos[-2]['total']) in confirmaciones[1]
               and T.money(pagos[-1]['total']) not in confirmaciones[1], confirmaciones)
    else:
        ok(R, f'hoja_se_cierra_{tg}', not v['abierta'], v)
    R[f'info_confirmaciones_{tg}'] = confirmaciones


async def main():
    assert os.path.isfile(HTML), HTML
    base_url = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base_url, base_url)
        try:
            for cid, (pagos, veces) in CASOS.items():
                R = {'caso': cid}
                try:
                    for W, H in ((440, 956), (320, 568)):
                        for lang in ('es', 'en'):
                            await correr(S, R, cid, pagos, veces, W, H, lang)
                            await S.cerrar()
                except Exception as ex:
                    R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
                    await S.cerrar()
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[cid] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(cid)
            R = {'caso': 'consola'}
            ok(R, 'sin_errores', not T.ERRS, T.ERRS[:6]); print(json.dumps(R, ensure_ascii=False))
            if T.ERRS:
                fallan.append('consola')
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7111/a2_deshacer_hoja', 'html': HTML, 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
