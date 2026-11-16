"""Corredor de mutantes para la revisión del inventario K063 sobre la v7.111 (app de 2a312312, pruebas de 48d34068).
Cada mutante: un pedazo de app/index.html que sale UNA vez, cambiado en una copia. Cada prueba corre con la copia y, aparte, con la app sin
cambio (control, una vez por comando). MUERE = rc != 0 con el mutante y rc == 0 en el control, o claves en false que el control no tiene.
Uso: python mut.py MUTS.json SALIDA.jsonl [ids...]"""
import asyncio, json, os, re, shutil, sys, time, hashlib

K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(K, 'v112')
CH = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
PAR = int(os.environ.get('PAR', '3'))
OUT = None


def carpeta(nombre, html, arbol):
    d = os.path.join(K, 'm', nombre)
    if os.path.exists(os.path.join(d, 'listo')):
        return d
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(os.path.join(d, 'app'))
    for f in os.listdir(os.path.join(BASE, 'app')):
        s = os.path.join(BASE, 'app', f)
        if f == 'index.html':
            continue
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(d, 'app', f), copy_function=os.link)
        else:
            os.link(s, os.path.join(d, 'app', f))
    open(os.path.join(d, 'app', 'index.html'), 'w', encoding='utf-8').write(html)
    if arbol:
        shutil.copytree(os.path.join(BASE, 'pruebas'), os.path.join(d, 'pruebas'))
        for x in ('servidor', 'herramientas'):
            shutil.copytree(os.path.join(BASE, x), os.path.join(d, x))
        shutil.copytree(os.path.join(BASE, 'docs'), os.path.join(d, 'docs'), copy_function=os.link)
        for x in ('CLAUDE.md', 'package.json'):
            if os.path.exists(os.path.join(BASE, x)):
                shutil.copy(os.path.join(BASE, x), d)
    open(os.path.join(d, 'listo'), 'w').write('1')
    return d


async def correr(nombre, html, m, sem):
    async with sem:
        arbol = m.get('modo') == 'arbol'
        d = await asyncio.to_thread(carpeta, nombre, html, arbol)
        app = os.path.join(d, 'app')
        cwd = os.path.join(d if arbol else BASE, 'pruebas', m.get('sub', ''))
        env = dict(os.environ, CHROME=CH, MOTORES='chromium', PYTHONUNBUFFERED='1')
        env.update(m.get('env', {}))
        args = [a.replace('{APP}', app).replace('{HTML}', os.path.join(app, 'index.html')) for a in m['cmd']]
        for k2, v in list(env.items()):
            env[k2] = v.replace('{APP}', app).replace('{HTML}', os.path.join(app, 'index.html'))
        t0 = time.time()
        p = await asyncio.create_subprocess_exec(*args, cwd=cwd, env=env, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
        try:
            out, _ = await asyncio.wait_for(p.communicate(), timeout=m.get('tope', 2400))
        except asyncio.TimeoutError:
            p.kill(); out = b'TOPE'
        txt = out.decode('utf-8', 'replace')
        os.makedirs(os.path.join(K, 'logs'), exist_ok=True)
        open(os.path.join(K, 'logs', nombre + '.log'), 'w').write(txt)
        falsos = sorted(set(re.findall(r'"((?:ok|pasa|p\d)[^"]*)": false', txt)))
        r = {'rc': p.returncode, 'seg': round(time.time() - t0), 'falsos': falsos, 'cola': txt[-600:]}
        if OUT:
            with open(OUT, 'a') as f:
                f.write(json.dumps({'nombre': nombre, 'id': m['id'], 'ctl': m.get('_clave'), 'cmd': ' '.join(m['cmd']), 'env': m.get('env', {}), **r}, ensure_ascii=False) + '\n')
        return r


async def main():
    global OUT
    muts = json.load(open(sys.argv[1])); outp = sys.argv[2]; solo = sys.argv[3:]; OUT = outp
    orig = open(os.path.join(BASE, 'app', 'index.html'), encoding='utf-8').read()
    hechos = {}
    if os.path.exists(outp):
        for l in open(outp):
            r = json.loads(l); hechos[r['nombre']] = r
    def de_log(nombre, m, clave):
        p = os.path.join(K, 'logs', nombre + '.log')
        if nombre in hechos or not os.path.exists(p):
            return
        txt = open(p).read()
        rc = 1 if ('Traceback (most recent call last)' in txt or txt.strip().endswith('TOPE')) else 0
        r = {'nombre': nombre, 'id': m['id'], 'ctl': clave, 'cmd': ' '.join(m['cmd']), 'env': m.get('env', {}), 'rc': rc, 'seg': -1, 'rc_inferido': True,
             'falsos': sorted(set(re.findall(r'"((?:ok|pasa|p\d)[^"]*)": false', txt))), 'cola': txt[-600:]}
        hechos[nombre] = r
        with open(outp, 'a') as f:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    sem = asyncio.Semaphore(PAR); tareas = []; meta = []
    ctl_vistos = set()
    for m in muts:
        if solo and m['id'] not in solo:
            continue
        n = orig.count(m['antes'])
        if n != 1:
            print('SALTA', m['id'], 'sale', n, 'veces'); continue
        mutado = orig.replace(m['antes'], m['despues'])
        clave = hashlib.md5(json.dumps([m['cmd'], m.get('env', {}), m.get('modo'), m.get('sub', '')]).encode()).hexdigest()[:8]
        m['_clave'] = clave
        de_log('ctl_' + clave, m, clave); de_log(m['id'], m, clave)
        if clave not in ctl_vistos and 'ctl_' + clave not in hechos:
            ctl_vistos.add(clave)
            tareas.append(correr('ctl_' + clave, orig, m, sem)); meta.append(('ctl_' + clave, m, None))
        if m['id'] not in hechos and not m.get('ctl_only'):
            tareas.append(correr(m['id'], mutado, m, sem)); meta.append((m['id'], m, clave))
    res = await asyncio.gather(*tareas)
    todo = {}
    for l in open(outp):
        r = json.loads(l); todo[r['nombre']] = r
    for m in muts:
        r = todo.get(m['id'])
        if m.get('ctl_only'):
            c = [x for x in todo.values() if x['nombre'].startswith('ctl_') and x['id'] == m['id']]
            for x in c:
                print(f"{m['id']:5s} CONTROL rc={x['rc']} {x['seg']:5d}s | {m['que'][:60]} | {x['cmd']} {x['env'].get('SOLO','')} | en false: {len(x['falsos'])} {x['falsos'][:6]}")
            continue
        if not r:
            continue
        clave = r['ctl']; c = todo.get('ctl_' + clave, {})
        nuevos = [x for x in r['falsos'] if x not in c.get('falsos', [])]
        v = 'MUERE' if (r['rc'] != 0 and c.get('rc') == 0) or nuevos else 'VIVE'
        if c.get('rc') != 0:
            v += ' (control rojo)'
        print(f"{m['id']:5s} {v:22s} {r['seg']:5d}s ctl rc={c.get('rc')} | {m['que'][:70]} | {' '.join(m['cmd'][1:])} {m.get('env',{}).get('SOLO','')} | nuevas en false: {len(nuevos)} {nuevos[:4]}")

if __name__ == '__main__':
    asyncio.run(main())
