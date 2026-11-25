"""v7113/quincena16.py · spec 6bl.1 (v7.113, Wilmer eligió «L», 10 nov 02:20:17Z): del 16 al fin de mes la cajita «Esta quincena» de Tu plata
(#pfQNow) dice LO QUE TE QUEDA del mes: el mismo número que la fila «Lo que te queda» de Tu plata (#mnTot), con el signo («−» pegado) y su
línea chica «te falta» si es menor que 0, si no «te queda». Del 1 al 15 no cambia (6an.5): q1' + mín(0, q2'). La hoja (shQuin) no cambia:
sus dos cajas (#pfQB1, #pfQB2) siguen con su propio «Te queda» (q1' y q2').

Regla 12: lo esperado sale del spec (6an.1, 6an.2, 6an.4, 6an.5, 6bl.1) y de cuentas escritas aquí en enteros; de la app solo se usa lo que
hace falta para LLEGAR (estado en localStorage, la pestaña Tu plata, tocar la cajita) y para LEER (el texto que se ve). Ninguna cifra esperada
sale de una función de la app.

Modelo (sin deudas, sin pagos, sin gastos del año ni «Otros»; sin céntimos):
  e1 = lo básico ÷ 2 hacia abajo, e2 = el resto; a1 = lo que entra en la primera, a2 = salario − a1;
  q1' = a1 − e1;  q2' = a2 − e2 − ahorro;  lo que te queda = salario − lo básico − ahorro = q1' + q2'.
  Del 1 al 15: q1' + mín(0, q2').   Del 16 al fin de mes: lo que te queda.   Signo: «te falta» si < 0, si no «te queda».

Casos (salario ₡1,000,000; días 1, 10, 15, 16, 20 y 31 de oct 2026, reloj fijo a las 10:00 en Costa Rica):
  sobra_corta   primera con sobra y segunda corta (a1 700,000, ahorro 150,000, básico 400,000): q1' 500,000, q2' −50,000; queda 450,000.
                Revisión: el 20 la v7.112 da q2' = −50,000 «te falta» con 450,000 en «Lo que te queda».
  corta_sobra   primera corta, segunda con sobra (a1 150,000, ahorro 100,000): q1' −50,000, q2' 550,000; queda 500,000.
  dos_cortas    las dos cortas (básico 800,000, a1 300,000, ahorro 400,000): q1' −100,000, q2' −100,000; queda −200,000.
  dos_sobra     las dos con sobra (a1 500,000, ahorro 100,000): q1' 300,000, q2' 200,000; queda 500,000.
  impar         lo básico impar (400,001: e1 200,000, e2 200,001), a1 700,000, ahorro 150,000: q1' 500,000, q2' −50,001; queda 449,999.
  cero          «Lo que te queda» en ₡0 exacto (básico 400,000, a1 700,000, ahorro 600,000): q1' 500,000, q2' −500,000; queda 0. Del 16 en adelante la cajita
                dice «₡0» y «te queda» (6an.1: «te falta» solo si el número es menor que 0); el 1, 10 y 15 q1' + mín(0, q2') también da 0.
                Cierra el hueco mq5 de la Revisión del 10 nov («te falta» también con ₡0 no hacía fallar nada).
  noche_en      el caso sobra_corta en inglés, de noche, a 320 (el resto, en español de día a 390). Los días 10 y 20 en inglés.

Falla con la v7.112 del 16 en adelante donde la primera tuvo sobra (q1' > 0): v7.112 da q2' + mín(0, q1') = q2', no lo que te queda (sobra_corta,
dos_sobra, impar). Con la primera corta o las dos cortas, q2' + q1' = lo que te queda y la v7.112 acierta (control). Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/quincena16.py          SOLO=sobra_corta,impar python v7113/quincena16.py          APP=/ruta/index.html …
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7112'))
import _k063cifras as K  # noqa: E402
from _k063cifras import estado, ok, correr, norm  # noqa: E402

SAL = 1000000
DIAS = [1, 10, 15, 16, 20, 31]
CASOS_DATOS = {
    # id: (lo básico, lo que entra en la primera, ahorro al mes)
    'sobra_corta': (400000, 700000, 150000),
    'corta_sobra': (400000, 150000, 100000),
    'dos_cortas':  (800000, 300000, 400000),
    'dos_sobra':   (400000, 500000, 100000),
    'impar':       (400001, 700000, 150000),
    'cero':        (400000, 700000, 600000),
}
TX = {
    'es': {'eb1': 'Esta quincena · del 1 al 15', 'eb2': 'Esta quincena · del 16 al fin de mes', 'falta': 'te falta', 'queda': 'te queda'},
    'en': {'eb1': 'This paycheck · 1st to 15th', 'eb2': 'This paycheck · 16th to end of month', 'falta': 'short', 'queda': 'left'},
}


def firmado(n, cur='₡'):
    """pfSigned del spec 6l T6: «−» (U+2212) pegado, ₡ y miles con coma."""
    return ('−' if n < 0 else '') + cur + f'{abs(n):,}'


def modelo(ess, a1, fund):
    e1 = ess // 2; e2 = ess - e1
    q1 = a1 - e1; q2 = (SAL - a1) - e2 - fund
    queda = SAL - ess - fund
    assert q1 + q2 == queda
    return q1, q2, queda


def esperado(dia, q1, q2, queda):
    return (q1 + min(0, q2)) if dia <= 15 else queda


def estado_q(ess, a1, fund, lang='es', tema='light'):
    e = estado([], 0, lang=lang, tema=tema, salary=SAL, essentials=ess, payday=30)
    e['fund'] = {'balance': 0, 'monthly': fund}
    e['pro'] = {'on': False, 'g': [], 'q': {'on': True, 'a': a1}}
    return e


LEER = """()=>{const N=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const q=document.getElementById('pfQNow'),t=document.getElementById('mnTot');
 const g=(r,s)=>{const x=r&&r.querySelector(s);return x?N(x.innerText):null};
 return {cajita:q?{eb:g(q,'.eyebrow'),num:g(q,'.num'),sub:g(q,'.sub')}:null,
         fila:t?{name:g(t,'.name'),amt:g(t,'.amt')}:null,
         cuantas:document.querySelectorAll('#pfQuin .cajita, #pfQuin [id^=pfQ]').length}}"""
LEER_HOJA = """()=>{const N=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const o=k=>{const b=document.getElementById('pfQB'+k);return b?N(b.innerText):null};
 const s=document.getElementById('sheet');return {abierta:!!s&&s.classList.contains('open'),b1:o(1),b2:o(2),texto:s?N(s.innerText):''}}"""


def ultimo_monto(txt, cur='₡'):
    ms = re.findall(r'([−-]?)' + re.escape(cur) + r'([\d,]+)', txt or '')
    if not ms:
        return None
    s, n = ms[-1]
    return (-1 if s else 1) * int(n.replace(',', ''))


async def un_dia(N, R, id_, dia, lang='es', tema='light', W=390, H=844, hoja=True):
    ess, a1, fund = CASOS_DATOS[id_]
    q1, q2, queda = modelo(ess, a1, fund)
    esp = esperado(dia, q1, q2, queda)
    K.RELOJ = f'2026-10-{dia:02d}T10:00:00-06:00'
    pg = await N.abrir(estado_q(ess, a1, fund, lang, tema), W=W, H=H, caso=f'{id_}-d{dia}')
    await pg.locator('#nav [data-tab=savings]').first.click(); await pg.wait_for_timeout(500)
    v = await pg.evaluate(LEER)
    L = TX[lang]; k = f'{id_}_d{dia}_{lang}_{tema}_{W}'
    info = {'dia': dia, 'q1p': q1, 'q2p': q2, 'queda': queda, 'esperado': firmado(esp), 'cajita': v['cajita'], 'fila': v['fila']}
    ok(R, k + '_hay_cajita', v['cajita'] is not None and v['fila'] is not None, info)
    if v['cajita'] is None or v['fila'] is None:
        return
    # la fila «Lo que te queda» (o «No alcanza por»): el número que se ve, con el signo que dice su nombre
    amt = v['fila']['amt']; negativa = '−' not in amt and queda < 0
    fila_txt = amt if '−' in amt or queda >= 0 else '−' + amt
    ok(R, k + '_fila_es_queda', fila_txt == firmado(queda), info)               # la fila cuadra con el modelo (control)
    ok(R, k + '_eb', v['cajita']['eb'] == L['eb1' if dia <= 15 else 'eb2'], info)
    ok(R, k + '_num', v['cajita']['num'] == firmado(esp), info)
    ok(R, k + '_sub', v['cajita']['sub'] == L['falta' if esp < 0 else 'queda'], info)
    if esp == 0:
        # 6an.1: con ₡0 exacto dice «te queda», no «te falta» (y el número es «₡0», sin signo)
        ok(R, k + '_cero_te_queda', v['cajita']['num'] == '₡0' and v['cajita']['sub'] == L['queda'], info)
    if dia >= 16:
        ok(R, k + '_igual_a_la_fila', v['cajita']['num'] == fila_txt, info)      # 6bl.1: el mismo texto de número que la fila
    if hoja:
        await pg.locator('#pfQNow').scroll_into_view_if_needed(); await pg.locator('#pfQNow').click(); await pg.wait_for_timeout(600)
        h = await pg.evaluate(LEER_HOJA)
        i2 = {**info, 'hoja': {x: h[x] for x in ('abierta', 'b1', 'b2')}}
        ok(R, k + '_hoja_abre', h['abierta'] and h['b1'] and h['b2'], i2)
        if h['b1'] and h['b2']:
            # la hoja no cambia: «Te queda» de cada caja es q1' y q2' (la última cifra), aunque la cajita de afuera diga otra cosa
            ok(R, k + '_hoja_q1', ultimo_monto(h['b1']) == q1, i2)
            ok(R, k + '_hoja_q2', ultimo_monto(h['b2']) == q2, i2)


def caso(id_, dias=DIAS, **kw):
    async def f(N, R):
        for d in dias:
            await un_dia(N, R, id_, d, **kw)
    return f


async def c_noche_en(N, R):
    await un_dia(N, R, 'cero', 20, lang='en', tema='dark', W=320, H=568)
    for d in (10, 20):
        await un_dia(N, R, 'sobra_corta', d, lang='en', tema='dark', W=320, H=568)
        await un_dia(N, R, 'impar', d, lang='en', tema='light', W=390)


CASOS = [(i, caso(i)) for i in CASOS_DATOS] + [('noche_en', c_noche_en)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'quincena16'))
