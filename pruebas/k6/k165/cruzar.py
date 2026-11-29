#!/usr/bin/env python3
"""Revisión, K165 (spec 6v8.98): cruza lo que midió comparar.cjs con ref_k165.py y con una corrida base.

  python3 -I cruzar.py MEDIDO.json [--base BASE.json]

  MODO=hoy            la app sin K165: cada pago tiene que ser el de la referencia apagada (lo de hoy, D8).
  MODO=k165           la app con K165. --base es obligatorio: la MISMA app con APAGADO=1 y el mismo archivo de escenarios.
                      Donde la referencia pregunta, contra la base solo pueden cambiar el pago al mes (S.budget),
                      la línea de antes de guardar (no sale) y el aviso «Tu pago al mes pasa a…» (uno, si la referencia lo pide).
                      Donde no pregunta, todo igual a la base: datos guardados, avisos, la línea y las otras preguntas.
  MODO=k165 apagado   como hoy contra la referencia; con --base (la app de antes de K165, MODO=hoy), todo igual a la base.
  Con una base del mismo modo (por ejemplo ABRIR=boton contra la consola), todo igual a la base, el pago también.

Sale con 0 si todo cuadra, con 1 si algo no cuadra y con 2 si se llamó mal (falta --base, escenarios distintos, base equivocada).
La primera línea dice la app (md5), el archivo, quién lo cruzó y la hora de Costa Rica.
CRUZAR_MUTANTE=n corre el cruce con el mutante n de la referencia (control: tiene que fallar)."""
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from decimal import Decimal

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI if os.path.exists(os.path.join(AQUI, 'ref_k165.py')) else os.path.join(AQUI, '..'))
import ref_k165 as R  # noqa: E402
R.MUT = int(os.environ.get('CRUZAR_MUTANTE', '0') or 0)

D = Decimal
KEY = 'homecoming.v7.proto'
K165 = re.compile(r'^(Anotaste que pagás|You wrote down that you pay)')
AVISO = re.compile(r'^(Tu pago al mes pasa a|Your monthly payment becomes)')


def num_de_texto(s):
    m = re.search(r'[-−]?[\d,]+(?:\.\d+)?', s or '')
    return D(m.group().replace(',', '').replace('−', '-')) if m else None


def dec(x):
    return D(repr(float(x)))


def es_k165(q):
    return bool(K165.match(q.get('texto') or q.get('msg') or '')) or any(
        (q.get('si', q.get('ok')), q.get('no')) == (R.TEXTOS[i]['add_first_yes'], R.TEXTOS[i]['add_first_no']) for i in ('es', 'en'))


def normal(S):
    """Cambia los id de las deudas por su lugar (D0, D1…), en valores y en llaves, para comparar dos corridas."""
    ids = {d.get('id'): f'D{i}' for i, d in enumerate(S.get('debts') or []) if isinstance(d, dict) and d.get('id')}

    def w(x):
        if isinstance(x, dict):
            return {ids.get(k, k): w(v) for k, v in x.items()}
        if isinstance(x, list):
            return [w(v) for v in x]
        if isinstance(x, str) and x in ids:
            return ids[x]
        return x
    return w(S)


def diferencias(a, b, ruta=''):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b), key=str):
            if k not in a:
                out.append((f'{ruta}.{k}', '(no está)', b[k]))
            elif k not in b:
                out.append((f'{ruta}.{k}', a[k], '(no está)'))
            else:
                out += diferencias(a[k], b[k], f'{ruta}.{k}')
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [(f'{ruta}[]', f'{len(a)} elementos', f'{len(b)} elementos')]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diferencias(x, y, f'{ruta}[{i}]')
        return out
    return [] if a == b else [(ruta, a, b)]


def dif_foto(f_base, f_med, permitidas):
    """Diferencias de los datos (S en memoria, lo guardado en localStorage y sessionStorage) contra la base, sin las rutas permitidas."""
    out = []
    for nombre, x, y in (('S', f_base['S'], f_med['S']),):
        out += [(nombre + p, u, v) for p, u, v in diferencias(normal(x), normal(y)) if p not in permitidas]
    lb, lm = f_base['ls'], f_med['ls']
    for k in sorted(set(lb) | set(lm)):
        if k not in lb or k not in lm:
            out.append((f'localStorage[{k}]', 'está' if k in lb else '(no está)', 'está' if k in lm else '(no está)'))
        elif k == KEY:
            out += [(f'guardado{p}', u, v) for p, u, v in diferencias(normal(json.loads(lb[k])), normal(json.loads(lm[k]))) if p not in permitidas]
        elif lb[k] != lm[k]:
            out.append((f'localStorage[{k}]', lb[k][:80], lm[k][:80]))
    sb, sm = f_base.get('ss'), f_med.get('ss')
    if sb is not None or sm is not None:
        out += [(f'sessionStorage{p}', u, v) for p, u, v in diferencias(sb or {}, sm or {})]
    return out


def corto(v):
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else repr(v)
    return s if len(s) <= 90 else s[:87] + '…'


def guardo(r):
    d = r['despues']
    if d['hojaAbierta']:
        return False
    return r['camino'] != 'nueva' or len(d['nueva']) >= 1


def rechazo_previsto(r):
    """La app no guarda una deuda con un error en la hoja: en un préstamo, la póliza igual o mayor que la cuota (spec 6bu.16)."""
    n = r.get('nueva') or {}
    if (r.get('esperado') or {}).get('guarda') is False:
        return True
    return n.get('tipo') == 'prestamo' and n.get('poliza') is not None and D(str(n['poliza'])) >= D(str(n['minimo'])) and D(str(n['poliza'])) > 0


def main(argv):
    if not argv or argv[0].startswith('-'):
        print(__doc__)
        return 2
    f = argv[0]
    fb = None
    if '--base' in argv:
        i = argv.index('--base')
        if i + 1 >= len(argv):
            print('falta el archivo después de --base')
            return 2
        fb = argv[i + 1]
    datos = json.load(open(f, encoding='utf-8'))
    modo, apagado = datos['modo'], datos['apagado']
    cr = datetime.now(timezone(timedelta(hours=-6)))
    meses = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'set', 'oct', 'nov', 'dic']
    hora = cr.strftime('%I:%M %p').lstrip('0').replace('AM', 'a. m.').replace('PM', 'p. m.')
    app = f'app md5 {datos["appMd5"]}' if datos.get('appMd5') else f'app sha256 {datos["app"]}'
    mut = f' · con el mutante {R.MUT} de la referencia' if R.MUT else ''
    print(f'{app} · {os.path.basename(f)} ({modo}{", apagado" if apagado else ""}) · cruzado por {os.environ.get("REF_K165_QUIEN", "sin nombre")} · '
          f'{cr.day} {meses[cr.month - 1]}, {hora} hora de Costa Rica{mut}')
    con_k165 = modo == 'k165' and not apagado
    base, base_con = {}, False
    if con_k165 and not fb:
        print('MAL LLAMADO: con MODO=k165 hace falta --base (la misma app con APAGADO=1 y los mismos escenarios).')
        return 2
    if fb:
        bd = json.load(open(fb, encoding='utf-8'))
        base_con = bd['modo'] == 'k165' and not bd['apagado']
        if os.path.abspath(fb) == os.path.abspath(f):
            print('MAL LLAMADO: la base es el mismo archivo.')
            return 2
        if base_con and not (con_k165 and datos.get('abrir') == 'boton' and bd.get('abrir') != 'boton'):
            # con K165 prendido, la base solo puede tenerlo prendido en la corrida del botón contra la consola
            print('MAL LLAMADO: la base tiene K165 prendido. La base es la misma app con APAGADO=1 (o, para ABRIR=boton, la corrida por la consola).')
            return 2
        if bd.get('escenariosMd5') != datos.get('escenariosMd5'):
            print(f'MAL LLAMADO: la base corrió otros escenarios ({bd.get("escenarios")} {bd.get("escenariosMd5")} y no {datos.get("escenarios")} {datos.get("escenariosMd5")}).')
            return 2
        base = {r['id']: r for r in bd['res']}
        faltan = [r['id'] for r in datos['res'] if r['id'] not in base]
        if faltan:
            print(f'MAL LLAMADO: la base no tiene {len(faltan)} escenarios de esta corrida (por ejemplo {faltan[:3]}).')
            return 2
        misma = bd.get('appMd5') == datos.get('appMd5')
        print(f'base: app md5 {bd.get("appMd5")} · {os.path.basename(fb)} ({bd["modo"]}{", apagado" if bd["apagado"] else ""})'
              + (' · la misma app' if misma else ' · OTRA app: lo que cambió fuera de K165 sale como diferencia'))
    if datos.get('total') is not None:
        print(f'escenarios: del {datos["desde"]} al {datos["hasta"]} de los {datos["total"]} de {datos.get("escenarios")}' +
              ('' if (datos['desde'], datos['hasta']) == (0, datos['total']) else ' · NO ES LA CORRIDA ENTERA'))
    malos, bien, saltados = [], 0, []
    ramas, notas, toasts, preguntas_otras = {}, {}, {}, []
    linea_hoy = []
    pagos_ok = pagos_total = con_base = 0
    for r in datos['res']:
        zid = r['id']
        if r.get('fallo'):
            malos.append((zid, 'la sonda falló: ' + r['fallo']))
            continue
        fallas = []
        if r['errores']:
            fallas.append('errores de consola: ' + '; '.join(r['errores'])[:300])
        if r.get('inquieto'):
            fallas.append('la pantalla no se quedó quieta en 5 s (' + ', '.join(r['inquieto']) + '): lo medido puede ser de un momento a medias')
        a, d = r['antes'], r['despues']
        if apagado and not a.get('apagado'):
            fallas.append('la corrida dice APAGADO pero window.__v8PreguntaPago no era false')
        idioma = 'en' if a.get('lang') == 'en' else 'es'
        q165 = [q for q in r['preguntas'] if es_k165(q)]
        asks165 = [q for q in d.get('asks', []) if es_k165(q)]
        otras = [q['texto'] for q in r['preguntas'] if not es_k165(q)]
        if otras:
            preguntas_otras.append((zid, otras))
        if max(len(q165), len(asks165)) > 1:
            fallas.append(f'la pregunta de K165 salió {max(len(q165), len(asks165))} veces')
        b = base.get(zid)
        g, gb = guardo(r), (guardo(b) if b else None)
        if not g:
            if q165:
                fallas.append('la pregunta salió y la deuda no se guardó (el spec: «la deuda se guarda igual en los dos casos»)')
            elif b is not None and gb:
                fallas.append('no se guardó y la base sí guardó')
            elif b is None and not rechazo_previsto(r):
                fallas.append('no se guardó y el escenario no tiene un error que lo explique')
            if fallas:
                malos.append((zid, ' | '.join(fallas)))
            else:
                saltados.append((zid, 'no se guardó, como la base' if b is not None else 'no se guardó (error previsto en la hoja)'))
            continue
        if b is not None and not gb:
            fallas.append('se guardó y la base no guardó')
        if (r.get('esperado') or {}).get('guarda') is False:
            fallas.append('se guardó y el escenario dice que la app no guarda (error en la hoja)')
        ap = apagado or modo == 'hoy'
        ref = R.k165(a['B'], a['M0'], d['M1'], a['saldos'], r['camino'], r['respuesta'], ap)
        ref_165 = R.k165(a['B'], a['M0'], d['M1'], a['saldos'], r['camino'], r['respuesta'], False)
        rama = ('pregunta ' + R.RESPUESTAS[r['respuesta']]) if ref_165['pregunta'] else ('sin pregunta: ' + ', '.join(k for k, v in ref_165['condiciones'].items() if k != 'apagado' and not v))
        ramas[rama] = ramas.get(rama, 0) + 1
        for t in d['toasts']:
            toasts[t] = toasts.get(t, 0) + 1
        # 1. la pregunta
        if bool(q165) != ref['pregunta']:
            fallas.append(f'pregunta: la app {"sí" if q165 else "no"} preguntó; la referencia dice {"sí" if ref["pregunta"] else "no"}')
        if q165:
            q = q165[0]
            esperado = R.TEXTOS[idioma]['add_first_q'].replace('{budget}', a['Bm'])
            if q['texto'] != esperado:
                fallas.append(f'texto: {q["texto"]!r} y no {esperado!r} (la app está en {idioma})')
            if (q['si'], q['no']) != (R.TEXTOS[idioma]['add_first_yes'], R.TEXTOS[idioma]['add_first_no']):
                fallas.append(f'botones: {q["si"]!r} / {q["no"]!r}')
            for lado in ('Si', 'No'):
                if 'danger' in (q.get('clase' + lado) or '').split() or (a.get('rojo') and q.get('fondo' + lado) == a['rojo']):
                    fallas.append(f'el botón «{q["si"] if lado == "Si" else q["no"]}» es rojo ({q.get("fondo" + lado)}); el spec: «Ninguno es rojo»')
            if any(x.get('danger') for x in asks165):
                fallas.append('ask() se llamó con el tercer dato (rojo) en la pregunta de K165')
            if q.get('nota') and q['nota']['vis']:
                fallas.append(f'con la pregunta abierta se ve la línea {q["nota"]["txt"]!r}')
        # 2. el pago al mes
        pago_app = dec(d['budget'])
        if ref['pago'] is not None:
            buenos = [ref['pago']] + list(ref['otros_pagos'])
            pagos_total += 1
            ok = any(abs(pago_app - x) < D('1e-9') for x in buenos)
            pagos_ok += ok
            if not ok:
                fallas.append(f'pago: la app {pago_app}; la referencia {ref["pago"]}' + (f' (o {ref["otros_pagos"]})' if ref['otros_pagos'] else '') +
                              f' [B {a["B"]}, M0 {a["M0"]}, M1 {d["M1"]}]')
        # 3. el aviso al guardar (donde decide la referencia; «como hoy» se mira contra la base)
        avisos = [t for t in d.get('toastCalls', d['toasts']) if AVISO.match(t)]   # las llamadas a toast()
        vistos = [t for t in d['toasts'] if AVISO.match(t)]                          # lo que se prendió en #toast
        fin = d.get('toastFin')                                                      # lo que se ve al final
        texto_spec = f'Tu pago al mes pasa a {d["budgetM"]}.' if idioma == 'es' else None   # spec:9292 y 9293, en español
        if not ref['como_hoy']:
            if ref['aviso'] is not None:
                if len(avisos) != 1:
                    fallas.append(f'aviso: esperaba uno, «{d["avisoEsperado"]}»; la app lo pidió {len(avisos)} veces: {avisos}')
                elif avisos[0] != d['avisoEsperado'] or (texto_spec and avisos[0] != texto_spec):
                    fallas.append(f'aviso: {avisos[0]!r} y no {(texto_spec or d["avisoEsperado"])!r} (sh_debt_budget_up con el pago guardado)')
                elif abs(dec(d['budget']) - ref['aviso']) > D('1e-9'):
                    fallas.append(f'aviso: con {d["budget"]} y la referencia lo da con {ref["aviso"]}')
                elif d['avisoEsperado'] not in vistos or (fin is not None and not (fin['on'] and fin['txt'] == d['avisoEsperado'])):
                    fallas.append(f'aviso: la app lo pidió pero no se ve al terminar (se prendieron {d["toasts"]}; al final {fin})')
            elif avisos:
                fallas.append(f'aviso: no esperaba ninguno, la app mostró {avisos}')
        elif avisos and r['camino'] == 'nueva':
            # «como hoy» (D8) en una deuda nueva: el pago nuevo se dice con la línea antes de guardar, no con un aviso
            # (0 de 263 en la app de hoy; una deuda nueva no guarda budUp, spec 6bu.7). Al editar sí puede salir (6bu.7): eso va contra la base.
            fallas.append(f'aviso: «como hoy» una deuda nueva no lleva aviso al guardar; la app mostró {avisos}')
        # 4. la línea de antes de guardar
        nv = bool(r['nota'] and r['nota']['vis'])
        if ref['nota_antes'] == 'no sale' and nv:
            fallas.append(f'línea de antes: salió {r["nota"]["txt"]!r} con la pregunta')
        if ref['como_hoy'] and r['camino'] == 'nueva' and nv != (ref['N'] > dec(a['B']) + R.MARGEN):
            # «como hoy» (D8, spec:9284 «con la línea de antes de guardar»): sale cuando N sube el pago, y no sale cuando no
            fallas.append(f'línea de antes: «como hoy» {"sale" if ref["N"] > dec(a["B"]) + R.MARGEN else "no sale"} (N {ref["N"]}, B {a["B"]}); la app {"la mostró" if nv else "no la mostró"}')
        if r['camino'] == 'nueva':
            clave = ('sube' if ref['N'] > dec(a['B']) + R.MARGEN else 'no sube', 'línea' if nv else 'sin línea')
            notas[clave] = notas.get(clave, 0) + 1
            if nv and ref['pago'] is not None and ap:
                x = num_de_texto(r['nota']['txt'])
                if x is None or abs(x - ref['N']) > D('0.5'):
                    linea_hoy.append((zid, f'{r["nota"]["txt"]!r}, y se guarda {pago_app} (N {ref["N"]})'))
        # 5. lo demás, contra la base
        if b is not None and gb:
            con_base += 1
            pregunta_aqui = con_k165 and not base_con and ref_165['pregunta']   # base con K165 prendido (el botón contra la consola): todo igual
            permitidas = {'.budget'} if pregunta_aqui else set()
            for p, u, v in dif_foto(b['foto'], r['foto'], permitidas)[:6]:
                fallas.append(f'datos distintos de la base en {p}: base {corto(u)}, aquí {corto(v)}')
            tb, tm = Counter(b['despues'].get('toastCalls', b['despues']['toasts'])), Counter(d.get('toastCalls', d['toasts']))
            de_mas, de_menos = tm - tb, tb - tm
            if pregunta_aqui and ref['aviso'] is not None:
                de_mas -= Counter({d['avisoEsperado']: 1})
            if de_mas or de_menos:
                fallas.append(f'avisos distintos de la base: de más {dict(de_mas)}, de menos {dict(de_menos)}')
            if not pregunta_aqui:
                nb = b['nota'] or {}
                if (bool(nb.get('vis')), nb.get('txt')) != (nv, (r['nota'] or {}).get('txt')):
                    fallas.append(f'línea de antes distinta de la base: base {nb.get("txt") if nb.get("vis") else "(no sale)"!r}, aquí {(r["nota"] or {}).get("txt") if nv else "(no sale)"!r}')
            ob = [q['texto'] for q in b['preguntas'] if not es_k165(q)]
            if ob != otras:
                fallas.append(f'otras preguntas distintas de la base: base {ob}, aquí {otras}')
        # 6. los casos fijos del spec
        e = r.get('esperado')
        if e:
            if r.get('M1_spec') is not None and abs(dec(d['M1']) - D(str(r['M1_spec']))) > D('1e-9'):
                fallas.append(f'el M1 de la app es {d["M1"]} y el ejemplo del spec trae {r["M1_spec"]}: el ejemplo no se está probando')
            if con_k165:
                if e.get('pregunta') is not None and bool(q165) != e['pregunta']:
                    fallas.append(f'el ejemplo del spec {"pregunta" if e["pregunta"] else "no pregunta"}; la app {"sí" if q165 else "no"}')
                if e.get('pago') is not None and abs(pago_app - D(str(e['pago']))) > D('1e-9'):
                    fallas.append(f'el ejemplo del spec da {e["pago"]}; la app {pago_app}')
                if 'aviso' in e:
                    if e['aviso'] is None and avisos:
                        fallas.append(f'el ejemplo del spec no avisa; la app mostró {avisos}')
                    if e['aviso'] is not None and (len(avisos) != 1 or abs(pago_app - D(str(e['aviso']))) > D('1e-9')):
                        fallas.append(f'el ejemplo del spec avisa con {e["aviso"]}; la app mostró {avisos} con {pago_app}')
            elif e.get('pago') is not None and (not e.get('pregunta') or R.RESPUESTAS[r['respuesta']] != 'si'):
                # sin K165, «No» y cerrar dan lo de hoy (N): el ejemplo del spec tiene que salir igual
                if abs(pago_app - D(str(e['pago']))) > D('1e-9'):
                    fallas.append(f'sin K165, el ejemplo del spec da {e["pago"]} con «{r["respuesta"]}» (es lo de hoy); la app {pago_app}')
                if not e.get('pregunta') and 'aviso' in e:   # los de editar con budUp (6bu.7): el aviso es de hoy
                    if e['aviso'] is None and avisos:
                        fallas.append(f'el caso no avisa; la app mostró {avisos}')
                    if e['aviso'] is not None and (len(avisos) != 1 or avisos[0] != d['avisoEsperado'] or abs(pago_app - D(str(e['aviso']))) > D('1e-9')):
                        fallas.append(f'el caso avisa con {e["aviso"]} (6bu.7); la app mostró {avisos} con {pago_app}')
        if fallas:
            malos.append((zid, ' | '.join(fallas)))
        else:
            bien += 1
    total = len(datos['res']) - len(saltados)
    print(f'cuadran: {bien} de {total} escenarios guardados (más {len(saltados)} que no se guardaron, como se esperaba)')
    print(f'el pago al mes guardado es el de la referencia: {pagos_ok} de {pagos_total} (los demás son editar, donde la referencia no decide)')
    if fb:
        print(f'comparados con la base, datos, avisos, la línea y las otras preguntas: {con_base} escenarios')
    print('ramas (según la referencia con la pregunta prendida):')
    for k in sorted(ramas):
        print(f'  {k}: {ramas[k]}')
    print('la línea de antes de guardar (deuda nueva):', notas)
    print('avisos al guardar que vio la sonda:', toasts if toasts else 'ninguno')
    if preguntas_otras:
        print('otras preguntas de la app (se contestó que sí):', len(preguntas_otras))
        for zid, t in preguntas_otras[:8]:
            print('  ', zid, t)
    for zid, s in saltados:
        print('  no guardó:', zid, s)
    if linea_hoy:
        print(f'la línea de antes de guardar dice otro monto que el que se guarda: {len(linea_hoy)} (es de la app sin K165, D8; no falla esta corrida)')
        for zid, m in linea_hoy:
            print('  LÍNEA DE HOY', zid, m)
    for zid, m in malos:
        print('NO CUADRA', zid, m)
    print(f'resultado: {"todo cuadra" if not malos else str(len(malos)) + " escenarios no cuadran"} (sale con {0 if not malos else 1})')
    return 0 if not malos else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
