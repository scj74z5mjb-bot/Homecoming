"""calsrv_n3.py · Revisión (matemática), 12 nov · spec 6bs.3 y 6bs.9 contra el servidor del calendario (servidor/calendario.mjs, sin tocarlo).
python3 calsrv_n3.py <carpeta app> <carpeta salida>
1) Saca de la app el .ics de suscripción (remindersICS(true)) y el archivo (remindersICS()) en estados con avisos aparte (6bs.9, N3, N5, N4) y los guarda.
2) Levanta servidor/local.mjs (la misma lógica que publica Netlify) y hace PUT ?nuevo=1 con una llave y GET .ics de cada suscripción: tiene que dar 200 y
   devolver lo mismo. Control que puede fallar: el mismo texto con una línea EXDATE (que el servidor no acepta) tiene que dar 400.
3) UID: únicos dentro de cada calendario; y estables: el mismo estado sacado en dos horas distintas del mismo día da los mismos UID."""
import asyncio, hashlib, json, os, re, secrets, socket, subprocess, sys, time, urllib.request
sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114'); sys.path.insert(0, '/tmp/claude-0/wn3/pruebas/v7114/p006')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k2a_snap as K
from _p006 import *  # noqa
from pantallas_n3 import estado

C = 33333.33
EST = {
    's9': (100000, [pago_mes('a1', 't', '2026-11-11', 20000, mes='2026-12')], '2026-11-11', 20, 20000),
    'n3_adelanto': (80000, [pago_mes('n1', 't', '2026-11-05', 20000), pago_mes('a1', 't', '2026-11-11', 15000, mes='2026-12')], '2026-11-11', 5, 20000),
    'n3_sin_adelanto': (80000, [pago_mes('n1', 't', '2026-11-05', 15000)], '2026-11-11', 20, 20000),
    'n5': (90000, [pago_mes('n1', 't', '2026-11-05', 20000), pago_mes('a1', 't', '2026-11-11', 10000, mes='2026-12')], '2026-11-11', 5, 20000),
    'n4': (133333.32, [pago_mes('n1', 't', '2026-12-05', C)], '2026-12-06', 20, C),
}


async def sacar(app_out):
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for k, (bal, pagos, hoy, due, c) in EST.items():
            for hh in ('09:00', '18:30'):
                ctx, pg, errs = await abrir(nueva, estado('es', bal, c, due, pagos), hoy, hh=hh)
                try:
                    out[f'{k}|{hh}'] = {'sub': await pg.evaluate("()=>remindersICS(true)"), 'archivo': await pg.evaluate("()=>remindersICS()"), 'errs': K.ruido(errs)}
                finally:
                    await ctx.close()
        await b.close()
    return out


def uids(ics):
    return re.findall(r'\r\nUID:([^\r\n]*)', re.sub(r'\r\n[ \t]', '', ics))


def main(app_dir, salida):
    os.makedirs(salida, exist_ok=True)
    X = asyncio.run(sacar(app_dir))
    R = {}
    for k, v in X.items():
        open(os.path.join(salida, k.replace('|', '_').replace(':', '') + '_sub.ics'), 'w', newline='').write(v['sub'])
        open(os.path.join(salida, k.replace('|', '_').replace(':', '') + '_archivo.ics'), 'w', newline='').write(v['archivo'])
    for k in EST:
        a, b = X[f'{k}|09:00'], X[f'{k}|18:30']
        R[f'ok_{k}_uid_unicos'] = all(len(set(uids(v[t]))) == len(uids(v[t])) for v in (a, b) for t in ('sub', 'archivo'))
        R[f'ok_{k}_uid_estables'] = uids(a['sub']) == uids(b['sub']) and uids(a['archivo']) == uids(b['archivo'])
        R[f'info_{k}_uid_sub'] = uids(a['sub']); R[f'info_{k}_uid_archivo'] = uids(a['archivo'])
        R[f'ok_{k}_sub_sin_monto'] = '₡' not in a['sub'] and '$' not in a['sub']
        R[f'ok_{k}_sin_errores'] = not a['errs'] and not b['errs']
    # el servidor local
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen(['node', '/tmp/claude-0/wn3/servidor/local.mjs', str(port)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{port}/reloj/0'); break
            except Exception:
                time.sleep(.1)

        def req(method, path, body=None, key=None):
            r = urllib.request.Request(f'http://127.0.0.1:{port}{path}', data=body.encode() if body is not None else None, method=method)
            if key:
                r.add_header('authorization', 'Bearer ' + key)
            try:
                with urllib.request.urlopen(r) as resp:
                    return resp.status, resp.read().decode()
            except urllib.error.HTTPError as e:
                return e.code, e.read().decode()
        for k in EST:
            for t in ('sub', 'archivo'):
                ics = X[f'{k}|09:00'][t]
                cid, key = secrets.token_hex(16), secrets.token_hex(32)
                st, _ = req('PUT', f'/api/cal/{cid}?nuevo=1', ics, key)
                st2, back = req('GET', f'/api/cal/{cid}.ics')
                R[f'info_{k}_{t}_put_get'] = [st, st2, back == ics, ics.count('BEGIN:VEVENT'), sum(1 for e in ics.split('BEGIN:VEVENT')[1:] if 'RRULE:' not in e)]
                R[f'ok_{k}_{t}_servidor_acepta'] = st == 200 and st2 == 200 and back == ics
                # control: con EXDATE (no está en PROPS) el servidor tiene que decir 400
                mal = ics.replace('DURATION:PT15M', 'DURATION:PT15M\r\nEXDATE:20261220T090000', 1)
                st3, _ = req('PUT', f'/api/cal/{secrets.token_hex(16)}?nuevo=1', mal, secrets.token_hex(32))
                R[f'ok_{k}_{t}_control_exdate_400'] = st3 == 400
    finally:
        srv.terminate()
    R['_resultado'] = 'PASA' if all(v for kk, v in R.items() if kk.startswith('ok_')) else 'FALLA: ' + ', '.join(kk for kk, v in R.items() if kk.startswith('ok_') and not v)
    print(json.dumps(R, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
