# Genera index.html (página de resultados del prototipo 6l) desde datos.json del workflow.
import json, html, os
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, '..', 'proto', 'final', 'datos.json'), encoding='utf-8'))
e = lambda s: html.escape(str(s if s is not None else ''), quote=True)

CSS = """
/* Informe de una sola columna, con los colores y la letra de la app (CLAUDE.md, tokens de interfaz) */
:root{
  --paper:#F6F1E7; --card:#FBF8F1; --ink:#252B3A; --muted:#53596A; --line:#D6D0C4;
  --accent:#304DB5; --accent-soft:#DBE5F1; --apricot-soft:#F8DCC8;
  --before:#C2703A; --after:#304DB5;
  --good:#1F7A55; --good-soft:#DDEFE5; --warn:#9A5B12; --warn-soft:#F6E5CC; --bad:#B3261E; --bad-soft:#F6DAD7;
  --ui:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
  --serif:Georgia,'Iowan Old Style','Palatino Linotype',serif;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --paper:#1B1F2A; --card:#272E3D; --ink:#F6F1E7; --muted:#CFD2DC; --line:#3E475A;
  --accent:#B5C6FF; --accent-soft:#343F60; --apricot-soft:#4A3A33;
  --before:#C47A45; --after:#6F88E6;
  --good:#7FD3A8; --good-soft:#1F3B30; --warn:#F2C27E; --warn-soft:#43341F; --bad:#F08A82; --bad-soft:#4A2626; color-scheme:dark}}
:root[data-theme="dark"]{
  --paper:#1B1F2A; --card:#272E3D; --ink:#F6F1E7; --muted:#CFD2DC; --line:#3E475A;
  --accent:#B5C6FF; --accent-soft:#343F60; --apricot-soft:#4A3A33;
  --before:#C47A45; --after:#6F88E6;
  --good:#7FD3A8; --good-soft:#1F3B30; --warn:#F2C27E; --warn-soft:#43341F; --bad:#F08A82; --bad-soft:#4A2626; color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--paper);color:var(--ink);font:16px/1.5 var(--ui);margin:0}
.wrap{max-width:860px;margin:0 auto;padding-inline:16px;padding-block:28px 64px}
h1,h2,h3{font-family:var(--serif);font-weight:700;text-wrap:balance;margin:0}
h1{font-size:34px;line-height:1.15}
h2{font-size:25px;line-height:1.2;margin-top:48px;padding-top:20px;border-top:1px solid var(--line)}
h3{font-size:19px;margin-top:24px}
p{margin:10px 0;max-width:68ch}
.eyebrow{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.lead{font-size:19px;line-height:1.45;max-width:62ch}
.muted{color:var(--muted)}
a{color:var(--accent)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
nav.toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
nav.toc a{font-size:14px;padding:6px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--ink);background:var(--card)}
.alert{background:var(--bad-soft);border-left:4px solid var(--bad);padding:14px 16px;margin:20px 0;border-radius:0 8px 8px 0}
.alert strong{color:var(--ink)}
.note{background:var(--accent-soft);padding:14px 16px;border-radius:8px;margin:16px 0}
.chip{display:inline-block;font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px;white-space:nowrap}
.chip.ok{background:var(--good-soft);color:var(--good)}
.chip.mid{background:var(--warn-soft);color:var(--warn)}
.chip.no{background:var(--bad-soft);color:var(--bad)}
.scroll{overflow-x:auto;margin:12px 0;-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
th{font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);font-weight:600}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.grid td.c{text-align:center;font-weight:700;width:34px;padding:6px 2px}
.c.si{background:var(--accent-soft);color:var(--accent)}
.c.med{background:var(--apricot-soft);color:var(--warn)}
.c.no{background:var(--bad-soft);color:var(--bad)}
.grid td.who{white-space:nowrap}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;color:var(--muted);margin:6px 0}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
/* gráfico de antes y después, cada fila con v7.51 = 100 */
.db{display:grid;gap:14px;margin:16px 0}
.db .row{display:grid;grid-template-columns:minmax(0,1fr);gap:4px}
.db .lab{font-size:14px}
.db .vals{font-size:13px;color:var(--muted);font-variant-numeric:tabular-nums}
.db .track{position:relative;height:18px;border-radius:9px;background:var(--card);border:1px solid var(--line)}
.db .seg{position:absolute;top:7px;height:2px;background:var(--muted);opacity:.5}
.db .dot{position:absolute;top:3px;width:10px;height:10px;border-radius:50%;margin-left:-5px;border:2px solid var(--card)}
.db .dot.b{background:var(--before)} .db .dot.a{background:var(--after)}
.db .worse .vals b{color:var(--bad)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:12px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px}
.card h4{margin:0 0 6px;font-size:15px}
.card ul{margin:6px 0 0;padding-left:18px;font-size:14px}
.card li{margin:4px 0}
.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:12px 0}
.shots figure{margin:0}
.shots img{width:100%;height:auto;border-radius:10px;border:1px solid var(--line);display:block;background:var(--card)}
.shots figcaption{font-size:13px;margin-top:6px}
.shots figure.pick img{outline:3px solid var(--accent);outline-offset:2px}
.vids{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:12px 0}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pair video{width:100%;height:auto;border-radius:8px;border:1px solid var(--line);background:#000;display:block}
.pair span{font-size:12px;color:var(--muted)}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:10px 0}
summary{cursor:pointer;font-weight:600}
blockquote{margin:8px 0;padding-left:12px;border-left:3px solid var(--line);color:var(--muted);font-style:italic}
dl.qa dt{font-weight:700;margin-top:16px}
dl.qa dd{margin:4px 0 0}
ol.plan li,ul.plain li{margin:6px 0}
.src{font-size:13px;color:var(--muted)}
@media (max-width:480px){h1{font-size:28px}.lead{font-size:17px}}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto}}
"""

def chip(estado):
    m = {'resuelto': ('ok', 'Resuelto'), 'a medias': ('mid', 'A medias'), 'no': ('no', 'No')}
    k = (estado or '').lower()
    for key, (cls, txt) in m.items():
        if k.startswith(key): return f'<span class="chip {cls}">{txt}</span>'
    return f'<span class="chip mid">{e(estado)}</span>'

out = []
w = out.append
w('<title>Prueba del prototipo 6l</title>')
w(f'<meta name="description" content="Qué dijeron 10 personas simuladas y 8 adversarios sobre el prototipo de simplificar de Homecoming, y qué te toca decidir.">')
w(f'<style>{CSS}</style>')
w('<div class="wrap">')
w('<div class="eyebrow">Homecoming · prototipo 6l · 2 de octubre de 2026</div>')
w('<h1>Prueba del prototipo</h1>')
w('<p class="lead">La pantalla quedó más corta, con letra más grande y más clara. Pero el camino que hace toda persona nueva, pagar en Hoy y después armar el plan, termina en un número que asusta: las 10 personas vieron el pago contado dos veces. <strong>Todavía no está listo para mostrarlo a gente real.</strong></p>')
w('<p>Probalo vos: <a href="https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx" target="_blank" rel="noopener">el prototipo</a>, con el recorrido arreglado, el anillo animado y un selector arriba para ver las cinco formas de destacar el monto de «Tu plan».</p>')
w('<nav class="toc" aria-label="Secciones">' + ''.join(f'<a href="#{i}">{t}</a>' for i, t in [
    ('decidir', 'Lo que decidís'), ('golpes', 'Los 8 golpes'), ('personas', 'Personas'), ('adversarios', 'Adversarios'),
    ('medicion', 'Antes y después'), ('recorrido', 'Recorrido'), ('resalte', 'Destacar el monto'), ('maquetas', 'Maquetas'),
    ('preguntas', 'Tus preguntas'), ('v751', 'Pendientes v7.51'), ('limites', 'Lo que es simulación')]) + '</nav>')

w('<div class="alert"><strong>Lo más grave no es del prototipo.</strong> El doble conteo de «Todas mis deudas» ya está en la v7.51: la función que arma la lista del mes es idéntica en las dos. Antes casi nadie pasaba por ahí. Ahora el camino natural pasa por ahí siempre. La app publicada hoy (v7.16, en <code>main</code>) tiene otra versión de esa función; no corrí ese caso en ella. Ninguna prueba automática lo detecta: lo vieron las personas, no los adversarios.</div>')

# ---- decisiones
w('<h2 id="decidir">Lo que decidís</h2>')
w('<p>Primero va lo que no necesita decisión porque es arreglar algo que dice una cosa falsa: los nombres (F3 B1 y B2), Camino C y Progreso B (F4 B1–B3), los dos bloqueantes del recorrido, las cuotas que prometen plata (B2 y B3), el campo del día que viene en «1» y «la que cobra más intereses» con tasas iguales. Lo que cambie un texto pasa por el spec y por vos antes del código.</p>')
w('<div class="scroll"><table><thead><tr><th>#</th><th>Pregunta</th><th>Recomendación</th><th>Confianza</th></tr></thead><tbody>')
for d in D['decisiones']:
    ops = ''.join(f'<li>{e(o)}</li>' for o in d.get('opciones', []))
    w(f'<tr><td><strong>{e(d["id"])}</strong></td><td>{e(d["pregunta"])}<details><summary>Opciones</summary><ul class="plain">{ops}</ul></details></td><td>{e(d["recomendacion"])}</td><td>{e(d["confianza"])}</td></tr>')
w('</tbody></table></div>')
w('<div class="note"><strong>Orden que propone la síntesis:</strong><ol class="plan"><li>No mostrar este prototipo a personas reales todavía.</li><li>Una tanda de arreglos sin decisión, más D1 y D2: atacan lo que más sintieron las 10 personas.</li><li>Después, una prueba con 5 personas reales, con la tester y su hija. La tarea central: «pagá en Hoy y después armá tu plan».</li><li>D5, D6 y D7 se eligen viendo las maquetas, pero se cierran después de esa prueba.</li></ol>Confianza alta en el orden. Media en que eso alcance para «muchas cajas»: Armá tu plan no se simplificó y ninguna opción del abanico lo ataca de frente.</div>')

# ---- golpes
w('<h2 id="golpes">Los 8 golpes de la sesión de la tester</h2>')
w('<p>Lo que le pasó a la tester real, uno por uno, y cómo quedó en el prototipo.</p>')
w('<div class="scroll"><table><thead><tr><th>#</th><th>Lo que le pasó</th><th>Ahora</th><th>Estado</th></tr></thead><tbody>')
for g in D['golpes']:
    queda = f'<div class="muted" style="margin-top:4px">Queda: {e(g["queda"])}</div>' if g.get('queda') else ''
    w(f'<tr><td>{e(g["n"])}</td><td>{e(g["golpe"])}</td><td>{e(g["despues"])}{queda}</td><td>{chip(g["estado"])}</td></tr>')
w('</tbody></table></div>')

# ---- personas
TAREAS = ['T0','T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11']
NOMBRES_T = {}
w('<h2 id="personas">Las 10 personas</h2>')
w('<p>Diez perfiles simulados: la tester y su hija, tres señoras mayores, tres jóvenes y dos exigentes con los números. Cada una hizo las mismas 12 tareas en el prototipo.</p>')
w('<div class="legend"><span><i style="background:var(--accent-soft);outline:1px solid var(--accent)"></i>Lo logró</span><span><i style="background:var(--apricot-soft);outline:1px solid var(--warn)"></i>A medias</span><span><i style="background:var(--bad-soft);outline:1px solid var(--bad)"></i>No</span></div>')
rows = []
tot = {t: 0 for t in TAREAS}
for p in D['personas']:
    cells = []
    tm = {}
    for t in p['tareas']:
        code = t['t'].split(' ')[0]; tm[code] = t; NOMBRES_T.setdefault(code, t['t'][len(code)+1:])
    for code in TAREAS:
        t = tm.get(code)
        if not t: cells.append('<td class="c">·</td>'); continue
        l = (t.get('logrado') or '').lower()
        cls, sym = ('si', '✓') if l == 'si' or l == 'sí' else (('med', '½') if 'medias' in l else ('no', '✗'))
        if cls == 'si': tot[code] += 1
        tip = e(f"{t['t']}: {t.get('trabas') or 'sin trabas'}")
        cells.append(f'<td class="c {cls}" title="{tip}">{sym}</td>')
    us = {'quiza': 'quizá', 'si': 'sí', 'no': 'no'}.get(p.get('usaria'), p.get('usaria'))
    rows.append(f'<tr><td class="who"><strong>{e(p["id"])}</strong> {e(p["nombre"].split(" (")[0])}, {e(p["edad"])}</td>{"".join(cells)}<td class="num">{e(p["intuitivo"])}</td><td>{e(us)}</td></tr>')
w('<div class="scroll"><table class="grid"><thead><tr><th>Persona</th>' + ''.join(f'<th class="num" title="{e(NOMBRES_T.get(c,""))}">{c}</th>' for c in TAREAS) + '<th class="num">Intuitivo (1–5)</th><th>¿La usaría?</th></tr></thead><tbody>')
w(''.join(rows))
w('<tr><td><strong>Lo lograron del todo</strong></td>' + ''.join(f'<td class="num"><strong>{tot[c]}</strong></td>' for c in TAREAS) + '<td></td><td></td></tr>')
w('</tbody></table></div>')
w('<p class="muted" style="font-size:14px">Tareas: ' + ' · '.join(f'<strong>{c}</strong> {e(NOMBRES_T.get(c,""))}' for c in TAREAS) + '.</p>')
w('<p><strong>Bien:</strong> primer uso, «Ya pagué» (2–3 toques), día de pago e idioma, compra a cuotas y el ícono de Tu plata. <strong>Mal:</strong> Armá tu plan (1 de 10, con 30 toques de promedio), cuota y mínimo (2 de 10) y Hoy sin tocar (3 de 10, porque «Más abajo» tapa la fecha). <strong>Ninguna dijo «sí, la usaría»:</strong> las 10 dicen «quizá».</p>')
for p in D['personas']:
    citas = ''.join(f'<blockquote>{e(c)}</blockquote>' for c in (p.get('citas') or [])[:4])
    mejor = p.get('lo_mejor'); peor = p.get('lo_peor')
    mejor = mejor if isinstance(mejor, str) else ' · '.join(map(str, mejor or []))
    peor = peor if isinstance(peor, str) else ' · '.join(map(str, peor or []))
    w(f'<details><summary>{e(p["id"])} · {e(p["nombre"])}, {e(p["edad"])}</summary><p class="muted">{e(p["perfil"])}</p>{citas}<p><strong>Lo mejor:</strong> {e(mejor)}</p><p><strong>Lo peor:</strong> {e(peor)}</p></details>')

# ---- adversarios
w('<h2 id="adversarios">Los 8 adversarios</h2>')
w('<p>Cada uno intentó romper un frente. Pasaron sin bloqueantes: letra, primer uso, Ajustes y Tu plata. No pasaron: nombres, «una cosa», recorrido y compra a cuotas.</p>')
w('<div class="cards">')
for f in D['frentes']:
    st = '<span class="chip ok">Pasa</span>' if f['ok'] else f'<span class="chip no">{len(f["bloqueantes"])} bloquean</span>'
    bl = ''.join(f'<li>{e(b["que"])}</li>' for b in f['bloqueantes'])
    me = len(f.get('menores') or [])
    w(f'<div class="card"><h4>{e(f["id"])} {st}</h4>' + (f'<ul>{bl}</ul>' if bl else '<p class="muted" style="font-size:14px">Sin bloqueantes.</p>') + f'<p class="muted" style="font-size:13px">{me} menores.</p></div>')
w('</div>')
w('<p>Además, las personas trajeron dos bloqueantes que los adversarios no vieron: el doble conteo al terminar Armá tu plan (10 de 10) y «Más abajo» encima de la deuda y la fecha del pago en Hoy (9 de 10).</p>')
w('<p class="muted">La suite automática pasa entera: 27 de 27 pruebas, sin errores de consola. Ninguna prueba ve el doble conteo, «Más abajo» encima del texto ni los bloqueantes. Que la suite pase no alcanza.</p>')

# ---- medición (indexada: v7.51 = 100)
MED = [
    ('Palabras antes de hacer nada (la tester, 390 px)', 553, 458, ''),
    ('Palabras hasta anotar el primer pago con Armá tu plan', 1327, 1121, ''),
    ('Palabras con letra menor de 16 px', 89, 15, '%'),
    ('Texto en gris', 77, 25, '%'),
    ('Tamaños de letra distintos', 17, 7, ''),
    ('Progreso a 320 px, palabras (persona nueva)', 467, 71, ''),
    ('Elegir por cuál empezar, palabras', 178, 59, ''),
    ('Ajustes, alto en px', 2513, 1085, ''),
    ('Consejos de las otras pestañas, palabras', 143, 144, ''),
    ('Paso 1 de Armá tu plan, palabras (préstamo)', 125, 140, ''),
]
w('<h2 id="medicion">Antes y después</h2>')
w('<p>Mismo script, mismos pasos, en v7.51 y en el prototipo. Cada fila está a su propia escala: v7.51 es 100 y el punto azul muestra cuánto quedó. Menos es mejor en todas.</p>')
w('<div class="legend"><span><i style="background:var(--before);border-radius:50%"></i>v7.51</span><span><i style="background:var(--after);border-radius:50%"></i>Prototipo</span></div>')
w('<div class="db" role="list">')
MAXP = 120
for lab, a, b, u in MED:
    pa = 100; pb = b / a * 100
    x = lambda v: min(v, MAXP) / MAXP * 100
    worse = b > a
    lo, hi = sorted([x(pa), x(pb)])
    diff = (b - a) / a * 100
    dtxt = 'igual' if abs(diff) < 2 else (f'{diff:+.0f} %'.replace('-', '−'))
    fa = f'{a:,}{u}'; fb = f'{b:,}{u}'
    w(f'<div class="row{" worse" if worse else ""}" role="listitem"><div class="lab">{e(lab)}</div>'
      f'<div class="track" aria-hidden="true"><div class="seg" style="left:{lo:.1f}%;width:{hi-lo:.1f}%"></div><div class="dot b" style="left:{x(pa):.1f}%"></div><div class="dot a" style="left:{x(pb):.1f}%"></div></div>'
      f'<div class="vals">v7.51 {fb if False else fa} → prototipo <b>{fb}</b> · {dtxt}{" · peor" if worse and abs(diff)>=2 else ""}</div></div>')
w('</div>')
w('<p class="muted" style="font-size:14px">Fuente: MEDICION.md. El total de palabras cambia entre versiones, así que los porcentajes de letra y gris se calculan sobre bases distintas (5,571 palabras en v7.51, 3,595 en el prototipo).</p>')
w('<p><strong>Lo que salió peor o igual:</strong> la tarjeta del nombre esconde el pago y «Ya pagué» la primera vez a 320; Armá tu plan sigue igual de largo; las decisiones casi no bajan (22 → 21); los consejos de las pestañas no cambiaron.</p>')

# ---- recorrido
w('<h2 id="recorrido">El recorrido que se corría</h2>')
w('<p>Tu queja: al bajar la pantalla, el marco y la tarjeta se corrían y se rompían. La causa eran dos cosas sumadas: el marco se recolocaba con cada evento de desplazamiento, que en el iPhone llega tarde, y además tenía una transición que lo hacía perseguir al contenido. El arreglo, «quieto y pegado»: el marco y la tarjeta viven en la página misma y bajan con ella, y mientras un paso está abierto un dedo no mueve la página (con dos dedos el zoom sigue). Medido: de hasta 374 px de desfase a 0 px.</p>')
w('<p>Pasó tres rondas de adversario. Cada una encontró algo real (la tarjeta tapaba a 320, «Tu plan» seguía tapado, al girar el teléfono el marco se quedaba atrás) y se arregló. Quedan 2 bloqueantes de la ronda 4, en la tabla de adversarios. Todo se probó en Chromium imitando el atraso de Safari; <strong>en un iPhone de verdad no está probado</strong>.</p>')
w('<div class="vids">')
for k, t in [('today', 'Hoy, bajando la pantalla'), ('r1-hoy320', 'Hoy a 320 px'), ('r3-girar', 'Girar el teléfono')]:
    w(f'<div><strong style="font-size:14px">{t}</strong><div class="pair"><div><span>Antes</span><video controls muted playsinline preload="metadata" poster="vid/antes-{k}.webp"><source src="vid/antes-{k}.webm" type="video/webm"><source src="vid/antes-{k}.mp4" type="video/mp4"></video></div><div><span>Después</span><video controls muted playsinline preload="metadata" poster="vid/despues-{k}.webp"><source src="vid/despues-{k}.webm" type="video/webm"><source src="vid/despues-{k}.mp4" type="video/mp4"></video></div></div></div>')
w('</div>')
w('<p class="muted" style="font-size:14px">Videos grabados por los agentes en Chromium, no en tu iPhone.</p>')

# ---- resalte
R = D['resalte']
w('<h2 id="resalte">Cómo destacar el monto de «Tu plan»</h2>')
w('<p>Como pediste: el recorrido ahora muestra la tarjeta entera, no solo el monto. Se construyeron cinco formas de destacar el número. En el prototipo las podés cambiar con el selector de arriba.</p>')
NOMBRE_R = {'A': 'A · raya que se dibuja', 'B': 'B · resaltador', 'C': 'C · crece y vuelve', 'D': 'D · «Esto pagás al mes»', 'E': 'E · el monto rueda'}
w('<div class="shots">')
for k in 'ABCDE':
    n = len(R[k].get('prefieren') or [])
    pref = f'{n} de 10 la prefieren' if n else ('nadie la vio' if k == 'C' else ('no se mostró' if k == 'E' else 'nadie la prefiere'))
    w(f'<figure class="{"pick" if k=="D" else ""}"><img src="img/rs-{k}.webp" alt="Forma {k} de destacar el monto de Tu plan" loading="lazy" width="540" height="943"><figcaption><strong>{NOMBRE_R[k]}</strong><br>{pref}</figcaption></figure>')
w('</div>')
w('<p><strong>8 de 10 eligen D</strong>, la etiqueta «Esto pagás al mes», porque lo dice con palabras. Lo que dijeron:</p>')
for c in (R['D'].get('dicen') or [])[:4]: w(f'<blockquote>{e(c)}</blockquote>')
w('<p>Recomendación (D4): D, quitando la línea «al mes, a tus deudas» que queda justo debajo y la repite. Ojo: la C no la vio nadie, probablemente por cómo se tomaron las capturas, y la E no se mostró a las personas. Probalas vos en el teléfono antes de decidir.</p>')

# ---- maquetas
w('<h2 id="maquetas">Maquetas de las tres decisiones de diseño</h2>')
w('<p>Ninguna persona vio estas maquetas. Las recomendaciones son del mismo modelo que las dibujó; la prueba con personas reales es la que decide.</p>')
for titulo, pre, items, rec in [
    ('Camino C: elegir por cuál empezar (B.3)', 'cam', [('a', 'Tarjeta y un sí', '52 palabras; a 320 la otra opción queda bajo el borde'), ('b', 'Frase y dos botones', '35 palabras; cabe entera a 320'), ('c', 'Dos filas con un número', '36 palabras; cabe por 1 px a 320')], '(b), si la línea dice qué es la otra («la más pequeña») y el paso 5 dice primero por cuál empieza. Segunda: (c), si pesan más los exigentes con los números.'),
    ('Ajustes (B.4)', 'aj', [('a', 'Tal cual', 'campos con los números sin separadores'), ('b', 'Una fila por dato', 'números legibles; 3 toques con «Guardar» a la vista'), ('c', 'En dos pantallas', 'la primera, corta; los números, un toque más lejos')], '(b), más un aviso corto al guardar: tres personas no supieron si quedó.'),
    ('Compra a cuotas (B.5)', 'cu', [('a', 'Tal cual', 'después de guardar, la siguiente vuelve a «Tarjeta»'), ('b', '«¿Otra compra a cuotas?»', 'la siguiente ya viene como compra a cuotas'), ('c', 'Grupo cerrado en Deudas', 'Deudas 15 % más corta; una fila para todas')], '(b) + (c). Si va solo una, (b): evita que una compra quede como tarjeta al 36,48 %.')]:
    w(f'<h3>{titulo}</h3><div class="shots">')
    for k, n, c in items:
        w(f'<figure><img src="img/{pre}-{k}.webp" alt="Maqueta {k}: {e(n)}" loading="lazy" width="540" height="1170"><figcaption><strong>({k}) {e(n)}</strong><br><span class="muted">{e(c)}</span></figcaption></figure>')
    w(f'</div><p><strong>Recomendación:</strong> {e(rec)}</p>')

# ---- preguntas
w('<h2 id="preguntas">Tus preguntas del abanico</h2><dl class="qa">')
QA = [
 ('¿Qué son «los 2 que siguen» en Progreso?', 'Los 26 logros van en 7 grupos que avanzan a la vez, así que no hay un orden único. «Los que siguen» son los dos logros que te faltan y que están más cerca de ganarse, medidos por cuánto llevás de lo que piden. No cuentan las sorpresas, que son secretas. Si dos empatan, manda el orden de los grupos. Con 0 pagos no hay «último ganado» y la tarjeta muestra los dos que siguen. El adversario encontró un problema: con nada ganado, los dos que siguen son «Tu plan armado» y «Tus gastos en orden», y la frase dice «Tu primer sticker llega con tu primer pago», que no es cierto (F4 B2). Es un arreglo sin decisión.'),
 ('¿Qué es 6e7 A y qué tiene que ver con Camino C?', '6e7 A son tus pedidos del 28 de setiembre que se construyeron en v7.27. El que toca Camino C: en el paso 4 de Armá tu plan, tocar una opción la selecciona, hay un solo botón para seguir, y cuando volvés a revisar un plan ya armado, el paso arranca con tu camino actual marcado. Camino C tiene que respetar eso: si ya tenés un plan, la sugerencia no puede decir otra cosa. Hoy lo rompe: después de tocar la fila de la otra opción dice «Tu plan empieza por X / Seguir con X» aunque el plan guardado empieza por otra (F4 B1).'),
 ('¿Cuál era la contradicción de D1-A?', 'D1-A del abanico llamaba «cuota» a todo, también a la tarjeta. Eso chocaba con 6e9 A, que ya decía «préstamos cuota, tarjetas mínimo». Lo que decidiste, D1 dinámico, lo respeta: «cuota» en préstamos y compras a cuotas, «mínimo» en tarjetas, y «pagos» cuando se habla de varias juntas («Tus pagos suman…»). Lo que quedó mal: la deuda de la bienvenida, «Todas mis deudas», se llama «Tu cuota» (F3 B1).'),
 ('¿Qué palabra para lo que pagás de más?', 'Las tres opciones: «Lo de más» (la usa el prototipo; calza con «¿Cuánto más podés pagar?»), «El empujón» o «El extra». «Extra» quedó reservado desde 6e7 A para «Me cayó plata extra», y repetirlo vuelve a mezclar las dos cosas. Ninguna persona se trabó con «Lo de más», pero tampoco se probó contra las otras dos. Sigue siendo tu decisión.'),
 ('¿Dónde va «Me cayó plata extra»?', 'El prototipo la pone como fila chica debajo del pago en Hoy: «¿Te cayó plata extra? ›». Se encuentra: 6 de 10 lo lograron del todo. El problema es otro: la pregunta dice «te cayó plata» y la hoja que abre dice «un pago que ya hiciste». La tester simulada: «Yo no le he pagado nada a mi hermana todavía, a mí me cayó la plata». Recomendación (D10): que el botón diga lo que hace, por ejemplo «Le metí plata extra a una deuda».'),
 ('¿Qué frase en vez de «se te cae una»?', 'Cuatro opciones medidas, más una quinta. (i) «Este mes terminás una: Zapatos. Desde noviembre te quedan ₡15,000 más al mes»: es la que usa el prototipo y es falsa, porque el plan manda esos ₡15,000 a la deuda que sigue. (ii) «Zapatos: última cuota este mes»: 5 palabras, recomendada. (iii) «Una menos este mes: Zapatos». (iv) «Este mes cerrás Zapatos»: la más corta, pero en Costa Rica «cerrar» una tarjeta es darla de baja. (v) «Este mes terminás Zapatos. Desde noviembre, esos ₡15,000 van a Préstamo de la cooperativa»: la que dice lo que de verdad pasa, si querés hablar de plata. Abajo, la lámina con las cinco.'),
]
for q, a in QA: w(f'<dt>{e(q)}</dt><dd>{e(a)}</dd>')
w('</dl>')
w('<div class="shots" style="grid-template-columns:minmax(0,420px)"><figure><img src="img/frases.webp" alt="Lámina con las cinco frases para cuando una compra a cuotas termina este mes" loading="lazy" width="720" height="3833"><figcaption>Las frases tal como salen en la tarjeta de Hoy, a 430 px.</figcaption></figure></div>')

# ---- pendientes v7.51
w('<h2 id="v751">Lo que sigue esperando de la v7.51</h2>')
w('<ul class="plain">'
  '<li><strong>Los cambios que se ven:</strong> oscurecer la hoja bajo la confirmación, «vence el 30», la fecha larga en el historial, la letra de los stickers de código, el aguinaldo cada año y la recarga sola con versión nueva; además, las correcciones de a3.</li>'
  '<li><strong>«setiembre» o «septiembre»:</strong> el spec dice una y la app la otra (6e5 D).</li>'
  '<li><strong>F7:</strong> volver a donde estabas en la hoja madre. El prototipo ya lo hace; falta tu visto bueno.</li>'
  '<li><strong>F9:</strong> la cuenta IBAN sin aviso; necesita un texto nuevo.</li>'
  '<li><strong>La lista b de campos</strong> (textos de la revisión de v7.50) y la foto del estado de cuenta de la hija para las minicuotas.</li>'
  '<li><strong>Spec 6l B.1–B.5 y las reglas de 6l F:</strong> esperan tu visto bueno con el resto de este informe.</li>'
  '</ul>')

# ---- límites
w('<h2 id="limites">Lo que sigue siendo simulación</h2><ul class="plain">'
  '<li><strong>Las 10 personas son el mismo modelo</strong> que escribió el prototipo y las opciones. Las citas son inventadas a partir del perfil. «T1» no es la tester: es una simulación de su perfil.</li>'
  '<li><strong>Todo corrió en Chromium, no en un iPhone:</strong> sin Safari, sin la letra del sistema, sin teclado del teléfono ni gesto de atrás de verdad.</li>'
  '<li><strong>Reloj fijo y teléfono en inglés de EE. UU.:</strong> la fecha 10/15/2026 sale de ahí; en un iPhone con región Costa Rica puede salir distinta.</li>'
  '<li><strong>Nadie leyó con anteojos:</strong> la letra se midió en píxeles y contraste.</li>'
  '<li><strong>Los toques los contó cada agente a su manera:</strong> sirven para comparar tareas, no personas.</li>'
  '<li><strong>No se midió</strong> si se entienden los consejos de las pestañas, cuánto pesa la app en 4G ni la memoria en un iPhone viejo.</li>'
  '</ul>')
w('<p class="src">Fuentes: SINTESIS.md, MEDICION.md y SUITE.md del workflow (2 de octubre de 2026, 32 agentes, prototipo <code>proto/union</code> 17ec9cb; el prototipo publicado es d6efcec, que suma el anillo animado), los informes de las maquetas B.3–B.5 y el spec 6l. Los informes completos quedan en el repo, en <code>docs/investigacion/2026-10-02/prototipo-6l/</code>.</p>')
w('</div>')
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok', sum(len(x) for x in out))
