# Prueba: arriba salen las cuatro formas de cobro iguales (anual, mensual, único año 1 y años siguientes),
# cada número es el del modelo, nada se sale de su tarjeta ni de la pantalla, a 320, 360, 390 y 900 px.
# Uso: python3 calculadora-tarjetas.py [archivo.html]  (por defecto, calculadora-pro.html al lado de este script)
import asyncio, os, sys
from playwright.async_api import async_playwright
RUTA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'calculadora-pro.html')
HTML = open(RUTA, encoding='utf-8').read()
PAGE = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + HTML + '</body></html>'
ESTADOS = [{}, {'meta': '1000000'}, {'meses': '12'}, {'meses': '6.5'}, {'herr': '0'}, {'canal': 'pasarela'}, {'pAnual': '3000', 'conv': '0.5'}, {'pMensual': '300'}, {'renov': '100'}, {'meta': '100000000'}]
COMPROBAR = '''() => {
  const s = {}; for (const k of ["pAnual","conv","herr","meta","usuarios","pMensual","meses","pUnico","renov","versiones","despliegues","dominio","comPct","comFijo","iva","fx"]) s[k] = parseFloat(document.getElementById(k).value);
  s.canal = document.querySelector('[data-canal="pasarela"]').getAttribute('aria-pressed') === 'true' ? 'pasarela' : 'tienda';
  const prob = [];
  const cards = [...document.querySelectorAll('#cards .card')];
  const ids = cards.map(c => c.dataset.modelo);
  if (ids.join() !== 'anual,mensual,unico1,unico') prob.push('tarjetas:' + ids.join());
  const fmt = n => String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g, ".");
  for (const c of cards) {
    const v = Modelo.personas(c.dataset.modelo, s, s.meta);
    const num = c.querySelector('.card-num').textContent;
    const crece = (id, ss) => Modelo.resultadoMes(id, 500000, ss) > Modelo.resultadoMes(id, 250000, ss);
    const esp = v === null ? (crece(c.dataset.modelo, s) ? 'Más de 500.000' : 'No alcanza') : fmt(v);
    if (num !== esp) prob.push(c.dataset.modelo + ':' + num + '!=' + esp);
    const r = c.getBoundingClientRect();
    for (const h of c.querySelectorAll('*')) { const q = h.getBoundingClientRect(); if (q.right > r.right + 1 || q.left < r.left - 1) prob.push('fuera:' + c.dataset.modelo + ':' + h.className); }
    if (c.scrollWidth > c.clientWidth + 1) prob.push('ancho:' + c.dataset.modelo);
  }
  const nota = document.getElementById('mesesNota').textContent;
  if (Math.min(12, s.meses) < 12) {
    const m12 = Modelo.personas('mensual', Object.assign({}, s, {meses: 12}), s.meta);
    const s12 = Object.assign({}, s, {meses: 12});
    const esp12 = m12 === null ? (Modelo.resultadoMes('mensual', 500000, s12) > Modelo.resultadoMes('mensual', 250000, s12) ? 'más de 500.000 personas' : 'no alcanza') : fmt(m12) + ' personas';
    if (!nota.includes(esp12)) prob.push('nota:' + nota);
  } else if (nota) prob.push('nota sobra:' + nota);
  return {prob, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, s};
}'''
async def main():
    malos = 0; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'))
        for w in (320, 360, 390, 900):
            for est in ESTADOS:
                pg = await b.new_page(viewport={'width': w, 'height': 900})
                errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.set_content(PAGE, wait_until='load')
                await pg.evaluate('() => { try { localStorage.clear(); } catch (e) {} }')
                for k, v in est.items():
                    if k == 'canal': await pg.click('[data-canal="pasarela"]')
                    else: await pg.fill('#' + k, v)
                await pg.wait_for_timeout(80)
                try: res = await pg.evaluate(COMPROBAR)
                except Exception as e: res = {'prob': ['error:' + str(e)[:120]], 'sw': 0, 'cw': 0}
                n += 1
                if res['prob'] or errs or res['sw'] > res['cw']:
                    malos += 1; print('MAL', w, est, res['prob'][:4], errs[:2], res['sw'], res['cw'])
                await pg.close()
        await b.close()
    print(f'{n - malos} de {n} casos con las cuatro tarjetas bien')
    sys.exit(1 if malos else 0)
asyncio.run(main())
