"""Corredor de controles y mutantes (Revisión, 7 nov). Uso: PAR=3 python3 run.py trabajos.json salida.jsonl [ids...]
Trabajo: {id, base: t111|t112, cmd: [...], env: {}, sub: '', mut: {antes, despues} (opcional), tope}. Con mut: copia del árbol (pruebas copiadas,
el resto con enlaces) y app/index.html cambiado en el único lugar donde sale 'antes'. Sin mut: corre en el árbol mismo (control).
Cada registro termina con ##RC=n; un registro sin esa línea se vuelve a correr."""
import asyncio, json, os, re, shutil, subprocess, sys, time
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = '/opt/pw-browsers/chromium-1194/chrome-linux/chrome'
PAR = int(os.environ.get('PAR', '3'))
LOGS = os.path.join(K, 'logs'); os.makedirs(LOGS, exist_ok=True)

def arbol(j):
    base = os.path.join(K, j['base'])
    if 'mut' not in j:
        return base
    d = os.path.join(K, 'm', j['id'])
    if os.path.exists(os.path.join(d, 'listo')):
        return d
    shutil.rmtree(d, ignore_errors=True); os.makedirs(os.path.dirname(d), exist_ok=True)
    subprocess.run(['cp', '-al', base, d], check=True)
    for x in ('pruebas', 'herramientas', 'servidor'):
        shutil.rmtree(os.path.join(d, x)); shutil.copytree(os.path.join(base, x), os.path.join(d, x), ignore=shutil.ignore_patterns('__pycache__'))
    h = os.path.join(d, 'app', 'index.html'); src = open(h, encoding='utf-8').read(); os.remove(h)
    n = src.count(j['mut']['antes'])
    if n != 1:
        raise RuntimeError(f"{j['id']}: 'antes' sale {n} veces")
    open(h, 'w', encoding='utf-8').write(src.replace(j['mut']['antes'], j['mut']['despues']))
    open(os.path.join(d, 'listo'), 'w').write('1')
    return d

async def correr(j, sem, out):
    async with sem:
        try:
            d = await asyncio.to_thread(arbol, j)
        except Exception as e:
            r = {'id': j['id'], 'rc': -9, 'error': str(e)}; print(json.dumps(r, ensure_ascii=False)); return
        app = os.path.join(d, 'app')
        env = dict(os.environ, CHROME=CH, MOTORES='chromium', PYTHONUNBUFFERED='1')
        for k2, v in j.get('env', {}).items():
            env[k2] = v.replace('{APP}', app).replace('{D}', d)
        args = [a.replace('{APP}', app).replace('{D}', d) for a in j['cmd']]
        t0 = time.time()
        p = await asyncio.create_subprocess_exec(*args, cwd=os.path.join(d, 'pruebas', j.get('sub', '')), env=env, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
        try:
            o, _ = await asyncio.wait_for(p.communicate(), timeout=j.get('tope', 3000)); rc = p.returncode
        except asyncio.TimeoutError:
            p.kill(); o = b'TOPE'; rc = -1
        txt = o.decode('utf-8', 'replace')
        open(os.path.join(LOGS, j['id'] + '.log'), 'w').write(txt + f'\n##RC={rc}\n')
        falsos = sorted(set(re.findall(r'"((?:ok|pasa|p\d|[a-z]_)[^"]*)": false', txt)))
        r = {'id': j['id'], 'base': j['base'], 'cmd': ' '.join(j['cmd']), 'env': j.get('env', {}), 'mut': 'mut' in j, 'rc': rc, 'seg': round(time.time() - t0), 'falsos': falsos, 'cola': txt[-500:]}
        with open(out, 'a') as f:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print(j['id'], rc, r['seg'], len(falsos), flush=True)

async def main():
    jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; solo = sys.argv[3:]
    hechos = set()
    if os.path.exists(out):
        hechos = {json.loads(l)['id'] for l in open(out)}
    sem = asyncio.Semaphore(PAR)
    await asyncio.gather(*[correr(j, sem, out) for j in jobs if (not solo or j['id'] in solo) and j['id'] not in hechos])

asyncio.run(main())
