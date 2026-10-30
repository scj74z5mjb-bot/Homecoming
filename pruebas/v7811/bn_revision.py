"""v7.81.1 · spec 6x.3, ajustes de las dos revisiones (30 oct ~05:45Z). Los casos los encontraron los revisores (no el autor del arreglo):
«col» solo si ninguna otra marca da monto, «COL$» no es marca, «BN informa:» con dos puntos, coma pegada al comercio y «Débito» con la tilde aparte (NFD).
Llama a proParse y proMerchant de la app. Falla con 180f5cf5 (el arreglo sin los ajustes). Uso: python v7811/bn_revision.py (respeta APP_DIR)."""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import v781test as T
from playwright.async_api import async_playwright

CASOS = [  # (texto inventado, monto esperado, comercio esperado o None si no se mira)
    ('Retiro 3 col ₡5,000', 5000, None),
    ('Pago 4512 COL$ por ₡5,000', 5000, None),
    ('Compra 50000 COL$ en TIENDA', 0, None),
    ('Compra en Local 12 col San Pedro por CRC 5,000', 5000, None),
    ('BN informa: SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026', 8500, 'SODA LA ESQUINA'),
    ('BN informa SODA LA ESQUINA, Debito a su cuenta XX111-1 por 8,500.00 col', 8500, 'SODA LA ESQUINA'),
    ('BN informa SODA Débito a su cuenta XX111-1 por 8,500.00 col', 8500, 'SODA'),
    ('BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026 a las 13:05', 8500, 'SODA LA ESQUINA'),  # control: el del spec
]


async def main():
    srv, T.URL = T.servir(); out = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        ctx, pg, errs = await T.nueva(b)
        r = await pg.evaluate("C=>C.map(t=>[proParse(t),proMerchant(t)])", [c[0] for c in CASOS])
        for (txt, a, m), (ga, gm) in zip(CASOS, r):
            ok = ga == a and (m is None or gm == m)
            out.append(ok); print(json.dumps({'texto': txt, 'monto': ga, 'comercio': gm, 'espera': [a, m], 'ok': ok}, ensure_ascii=False))
        print(json.dumps({'resumen': 'bn_revision', 'app': T.APP_DIR, 'fallan': [CASOS[i][0] for i, o in enumerate(out) if not o], 'errores': errs}, ensure_ascii=False))
        await b.close()
    srv.shutdown()
    assert all(out) and not errs


asyncio.run(main())
