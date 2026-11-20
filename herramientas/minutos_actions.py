"""Suma los minutos de GitHub Actions de este repo en el mes (Wil 20 nov: «lo administrés»).

Se corre dentro de Actions (paso final del trabajo «servidor» de .github/workflows/pruebas.yml),
con GITHUB_TOKEN y GITHUB_REPOSITORY. Lee la API de corridas del repo:
  GET /repos/{repo}/actions/runs?created=>=AAAA-MM-01   (todas las corridas del mes, en UTC)
  GET /repos/{repo}/actions/runs/{id}/jobs?filter=all    (cada trabajo, con sus reintentos)
y suma cada trabajo redondeado hacia arriba al minuto, que es como GitHub cobra los minutos
(cada trabajo por separado). Un trabajo sin empezar o saltado cuenta 0.

Solo mide ESTE repo. El tope de plata de la cuenta incluye todo lo demás que Wil tenga.
El trabajo que está corriendo mientras se mide no entra (todavía no terminó).

  python3 herramientas/minutos_actions.py            # en Actions: imprime y escribe el resumen
  python3 herramientas/minutos_actions.py --prueba   # sin red: comprueba la cuenta con datos fijos
"""
import json, math, os, sys, urllib.request
from datetime import datetime, timezone


def minutos_trabajo(job):
    a, b = job.get('started_at'), job.get('completed_at')
    if not a or not b:
        return 0
    t0 = datetime.fromisoformat(a.replace('Z', '+00:00'))
    t1 = datetime.fromisoformat(b.replace('Z', '+00:00'))
    s = (t1 - t0).total_seconds()
    return math.ceil(s / 60) if s > 0 else 0


def sumar(corridas):
    """corridas: lista de (corrida, [trabajos]). Devuelve (minutos, n_corridas, n_trabajos, por_rama)."""
    total, trabajos, rama = 0, 0, {}
    for run, jobs in corridas:
        m = sum(minutos_trabajo(j) for j in jobs)
        trabajos += len(jobs)
        total += m
        k = run.get('head_branch') or '?'
        rama[k] = rama.get(k, 0) + m
    return total, len(corridas), trabajos, rama


def api(ruta):
    req = urllib.request.Request('https://api.github.com' + ruta, headers={
        'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
        'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def leer_mes(repo, ahora):
    desde = ahora.strftime('%Y-%m-01')
    corridas, pagina = [], 1
    while True:
        d = api(f'/repos/{repo}/actions/runs?created=%3E%3D{desde}&per_page=100&page={pagina}')
        runs = d.get('workflow_runs', [])
        for run in runs:
            jobs, jp = [], 1
            while True:
                dj = api(f"/repos/{repo}/actions/runs/{run['id']}/jobs?filter=all&per_page=100&page={jp}")
                jobs += dj.get('jobs', [])
                if len(dj.get('jobs', [])) < 100:
                    break
                jp += 1
            corridas.append((run, jobs))
        if len(runs) < 100:
            break
        pagina += 1
    return desde, corridas


def prueba():
    j = lambda a, b: {'started_at': a, 'completed_at': b}
    runs = [({'head_branch': 'x'}, [j('2026-11-20T10:00:00Z', '2026-11-20T10:00:01Z'),    # 1 s -> 1 min
                                     j('2026-11-20T10:00:00Z', '2026-11-20T10:02:00Z'),    # justo 2 min -> 2
                                     j('2026-11-20T10:00:00Z', '2026-11-20T10:02:01Z'),    # 2 min 1 s -> 3
                                     j('2026-11-20T10:00:00Z', '2026-11-20T10:00:00Z'),    # saltado -> 0
                                     {'started_at': '2026-11-20T10:00:00Z', 'completed_at': None}]),  # corriendo -> 0
            ({'head_branch': 'y'}, [j('2026-11-20T11:00:00Z', '2026-11-20T11:30:30Z')])]   # 30 min 30 s -> 31
    total, n, t, rama = sumar(runs)
    assert (total, n, t, rama) == (37, 2, 6, {'x': 6, 'y': 31}), (total, n, t, rama)
    print('prueba: 37 minutos de 6 trabajos en 2 corridas, como se espera')


def main():
    if '--prueba' in sys.argv:
        return prueba()
    repo = os.environ['GITHUB_REPOSITORY']
    ahora = datetime.now(timezone.utc)
    desde, corridas = leer_mes(repo, ahora)
    total, n, t, rama = sumar(corridas)
    lineas = [f'## Minutos de Actions en {repo} desde {desde} (UTC)', '',
              f'**{total} minutos** en {n} corridas y {t} trabajos (cada trabajo redondeado hacia arriba al minuto).', '',
              '| Rama | Minutos |', '|---|---|'] + [f'| {k} | {v} |' for k, v in sorted(rama.items(), key=lambda x: -x[1])] + [
              '', 'Solo este repo; no cuenta el trabajo que está corriendo ahora.']
    texto = '\n'.join(lineas)
    print(texto)
    print(f'MINUTOS_MES={total}')
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s:
        with open(s, 'a', encoding='utf-8') as f:
            f.write(texto + '\n')


if __name__ == '__main__':
    main()
