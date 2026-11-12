# Página «Voces de la prueba» con las dos rondas (ronda 1: prototipo con errores; ronda 2: reparado y verificado contra la app).
import os, html, re, runpy, collections
H = os.path.dirname(os.path.abspath(__file__))
E = html.escape
P1 = runpy.run_path(H + '/voces_datos.py')['P']
P2 = runpy.run_path(H + '/voces_r2_datos.py')['P']

# Ronda 1: última corrida por persona (P1r..P5r sustituyen a P1..P5)
r1 = {}
for x in P1:
    base = re.match(r'^(P\d+)', x['id']).group(1)
    r1[base] = x
n1 = len(r1); n2 = len(P2)
d1 = sum(1 for x in r1.values() if x['pref'] == 'D'); a1 = n1 - d1
d2 = sum(1 for x in P2 if x['pref'] == 'D'); a2 = n2 - d2
poco2 = sum(1 for x in P2 if x['fuerza'] == 'por poco')
cambios = [(pid, r1[pid]['pref'], x['pref']) for x in P2 for pid in [x['id']] if pid in r1 and r1[pid]['pref'] != x['pref']]
beta = [x for x in P2 if x['grupo'] != 'Corporativos']
betaA = sum(1 for x in beta if x['pref'] == 'A'); betaD = len(beta) - betaA

TAGS = collections.OrderedDict([
    ('vence20', ('«Vence el 20» con fecha 30 lo confunde', 'De la app', '`focus_body` no dice el mes ni si ya venció. Todos preguntan si están atrasados.')),
    ('dostumes', ('Dos pantallas «Tu mes»', 'Del diseño A/D', 'La pestaña o tarjeta y la hoja del recibo se llaman igual. «Tu mes» no existe en la app: hay que resolverlo antes de construir cualquiera.')),
    ('ingreso', ('«El 24», «al mes» o el salario no calzan con su ingreso', 'De la app y del ejemplo', 'Quincena, semana, pensión, renta, comisión. «₡1,450,000 el 24» no es de nadie.')),
    ('desconfianza', ('Algo le quitó confianza', 'Del ejemplo y del diseño', 'El aguinaldo prellenado igual al salario, con reparto sugerido. «Si adivinan eso, ¿qué más adivinan?»')),
    ('dosnombres', ('El ahorro tiene dos nombres', 'De la app', '«Apartá para imprevistos» y «Ahorro de emergencia» uno detrás del otro.')),
    ('gastoreal', ('Pide lo gastado de verdad, no solo lo planeado', 'Producto', 'Sobre todo corporativos (18 de 20). Sin eso vuelven a Excel o al banco.')),
    ('cuadre', ('Un número no le cuadró', 'De la app (redondeos)', 'R1: errores del prototipo (₡305,000, BAC). R2: «2.1 meses» (es 2.19), «₡4,000 por semana» (21,292 ÷ 4 ≈ 5,000), horas por deuda.')),
    ('ahorro60', ('Leyó o casi leyó ₡60,000 como lo ahorrado', 'De la app; D lo empeora', 'La fila «Apartá para imprevistos ₡60,000 · Apartado ✓» existe así en Tu plata. En A lo salva la tarjeta grande; en D, 2 no salieron.')),
    ('suma', ('Tuvo que sumar a mano', 'De la app', '250 + 20 para cambiar comida; 140 + 165 + 215 porque «Tus deudas» manda a Hoy sin total.')),
    ('minimos', ('No entiende «según el plan» ni «mínimos»', 'De la app', '11 personas dejan T3 a medias en A y en D por esto. Préstamos: «la cuota es la cuota».')),
    ('ordenes', ('Pide que la app le diga qué hacer', 'De la app', '«Pagá el carro» y nada sobre los ₡21,292 que quedan.')),
    ('letra', ('La letra gris le queda chica', 'De la app', 'Mayores, T1 y T2: «₡17,500 al mes» junto a «₡210,000».')),
    ('filasA', ('Tocó filas de A que no hacen nada', 'R1: del prototipo · R2: diseño de A', 'En R2 queda una sola fila: «☐ Lo que te queda» con cuadrito al final de la leyenda de A.')),
    ('metaproto', ('Meta del ahorro fija', 'Era del prototipo', 'Desapareció al reparar.')),
])
c1 = {t: sum(1 for x in r1.values() if t in x['tags']) for t in TAGS}
c2 = {t: [x for x in P2 if t in x['tags']] for t in TAGS}
GRUPOS = ['Primera tanda', 'Jóvenes', 'Como Doña Ligia', 'Corporativos', 'Reales']

def informe(pid, ronda):
    f = f'{H}/informe-R2-{pid}.md' if ronda == 2 else f'{H}/informe-{pid}.md'
    return open(f).read() if os.path.exists(f) else '(sin informe)'

rows = ''
for t, (lab, tipo, det) in TAGS.items():
    k1 = c1[t]; k2 = len(c2[t])
    rows += (f'<tr><td><b>{E(lab)}</b><small>{E(det)}</small></td><td>{E(tipo)}</td>'
             f'<td class="num"><span class="bar r1" style="--w:{k1 / n1 * 100:.0f}%"></span>{k1} de {n1}</td>'
             f'<td class="num"><span class="bar" style="--w:{k2 / n2 * 100:.0f}%"></span>{k2} de {n2}</td></tr>')

grp_rows = ''
for g in GRUPOS:
    xs2 = [x for x in P2 if x['grupo'] == g]
    xs1 = [x for x in r1.values() if x['grupo'] == g]
    dd1 = sum(1 for x in xs1 if x['pref'] == 'D'); dd2 = sum(1 for x in xs2 if x['pref'] == 'D')
    c1s = f'D {dd1} · A {len(xs1) - dd1}' if xs1 else '—'
    grp_rows += f'<tr><td>{E(g)}</td><td class="num">{len(xs2)}</td><td class="num">{c1s}</td><td class="num">D {dd2} · <b>A {len(xs2) - dd2}</b></td></tr>'

def card(x, ronda):
    pid = x['id']
    tl = ''.join(f'<span class="tag">{E(TAGS[t][0])}</span>' for t in x['tags'] if t in TAGS)
    cl = ''.join(f'<li>{E(c)}</li>' for c in x['citas'])
    cambio = ''
    if ronda == 2 and pid in r1:
        p1 = r1[pid]['pref']
        cambio = f'<span class="chg {"si" if p1 != x["pref"] else ""}">Ronda 1: {p1} → Ronda 2: {x["pref"]}</span>'
    elif ronda == 2:
        cambio = '<span class="chg nueva">Nueva en la ronda 2</span>'
    return (f'<article class="per" data-g="{E(x["grupo"])}" data-r="{ronda}" id="r{ronda}-{pid}"><header><span class="pid">{pid}</span>'
            f'<div><h3>{E(x["nombre"])}, {x["edad"]}</h3><p class="perfil">{E(x["perfil"])}</p></div>'
            f'<span class="pref p{x["pref"]}">Prefiere {x["pref"]}<small>{E(x["fuerza"])}</small></span></header>'
            f'<p class="meta">{E(x["grupo"])} · orden {E(x["orden"])} · ronda {ronda} {cambio}</p>'
            f'<p class="res">{E(x["resumen"])}</p><ul class="citas">{cl}</ul><div class="tags">{tl}</div>'
            f'<details><summary>Informe completo</summary><pre>{E(informe(pid, ronda))}</pre></details></article>')

cards = ''.join(card(x, 2) for x in P2) + ''.join(card(x, 1) for x in P1)
filt = '<button type="button" class="f on" data-f="">Todas</button>' + ''.join(f'<button type="button" class="f" data-f="{E(g)}">{E(g)}</button>' for g in GRUPOS)

T = {x['id']: x for x in P2}
def citas(pid): return ''.join(f'<li>{E(c)}</li>' for c in T[pid]['citas'])

page = f'''<title>Voces de la prueba</title>
<meta name="description" content="Lo que dijeron 36 personas simuladas al probar A y D en Homecoming, en dos rondas: con el prototipo con errores y con el reparado.">
<style>
:root{{--ink:#F6F1E7;--ink-2:#ECE7DD;--card:#FBF8F1;--line:#9D9FAD;--hair:#D3CEC4;--text:#252B3A;--muted:#53596A;--accent:#304DB5;--accent-soft:#DBE5F1;--green:#285F55;--green-soft:#E1EBE6;--apricot:#F1B38C;--warn-soft:#F6E6D8;
--serif:Georgia,'Iowan Old Style',serif;--ui:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;color-scheme:light}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--ink:#202532;--ink-2:#2A3141;--card:#272E3D;--line:#657084;--hair:#424C60;--text:#F6F1E7;--muted:#CFD2DC;--accent:#B5C6FF;--accent-soft:#343F60;--green:#A8D4C8;--green-soft:#2B413E;--apricot:#E9A878;--warn-soft:#4A3A2E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--ink:#202532;--ink-2:#2A3141;--card:#272E3D;--line:#657084;--hair:#424C60;--text:#F6F1E7;--muted:#CFD2DC;--accent:#B5C6FF;--accent-soft:#343F60;--green:#A8D4C8;--green-soft:#2B413E;--apricot:#E9A878;--warn-soft:#4A3A2E;color-scheme:dark}}
*{{box-sizing:border-box}}[hidden]{{display:none!important}}
body{{margin:0;background:var(--ink);color:var(--text);font:16px/1.55 var(--ui)}}
.wrap{{max-width:1180px;margin:0 auto;padding-inline:16px;padding-block:32px 64px;display:grid;gap:28px}}
.wrap>*{{min-width:0}}
h1{{font:700 clamp(2rem,6vw,3.2rem)/1.05 var(--serif);letter-spacing:-.04em;margin:0;text-wrap:balance}}
h2{{font:700 clamp(1.4rem,4vw,1.9rem)/1.15 var(--serif);letter-spacing:-.03em;margin:0 0 10px;text-wrap:balance}}
h3{{font:700 1.1rem/1.2 var(--serif);margin:0 0 6px}}
.lede{{margin:6px 0 0;max-width:760px;font-size:1.08rem}}
.note{{border:1px dashed var(--line);border-radius:14px;padding:12px 14px;color:var(--muted);font-size:.93rem;max-width:860px;margin:0}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}}
.kpi{{background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:14px 16px}}
.kpi b{{display:block;font:700 2rem/1 var(--ui);letter-spacing:-.03em;font-variant-numeric:tabular-nums}}.kpi span{{color:var(--muted);font-size:.9rem}}
.tw{{overflow-x:auto;border:1px solid var(--hair);border-radius:16px;background:var(--card)}}
table{{border-collapse:collapse;width:100%;min-width:680px;font-size:.92rem}}
th,td{{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--hair)}}tr:last-child td{{border-bottom:0}}
th{{font-size:.75rem;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}}
td small{{display:block;color:var(--muted);font-size:.84rem;margin-top:2px}}
td.num{{white-space:nowrap;font-variant-numeric:tabular-nums;font-weight:600;min-width:120px}}
.bar{{display:block;height:6px;border-radius:3px;background:var(--accent);width:var(--w);margin-bottom:5px}}
.bar.r1{{background:var(--line)}}
.leg{{display:flex;gap:16px;font-size:.85rem;color:var(--muted);margin:0 0 8px}}.leg i{{display:inline-block;width:14px;height:6px;border-radius:3px;vertical-align:middle;margin-right:6px;background:var(--accent)}}.leg i.r1{{background:var(--line)}}
.cls{{display:grid;gap:12px;grid-template-columns:1fr}}@media(min-width:860px){{.cls{{grid-template-columns:1fr 1fr}}}}
.cls>div{{background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:14px 16px;min-width:0}}
.cls h3{{margin:0 0 6px;font-size:.8rem;letter-spacing:.07em;text-transform:uppercase;font-family:var(--ui)}}.cls ul{{margin:0;padding-left:18px;display:grid;gap:6px}}
.q{{margin:0;padding-left:18px;font-family:var(--serif);display:grid;gap:4px}}
.rec{{background:var(--accent-soft);border-radius:16px;padding:14px 18px;max-width:860px}}.rec ol{{margin:0;padding-left:1.2em;display:grid;gap:8px}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.f{{border:1px solid var(--line);background:var(--card);color:var(--text);border-radius:999px;padding:6px 12px;min-height:36px;cursor:pointer;font:inherit;font-size:.9rem}}
.f.on{{background:var(--accent);border-color:var(--accent);color:var(--card)}}
.sep{{width:1px;height:24px;background:var(--hair);margin:0 4px}}
.grid{{display:grid;gap:14px;grid-template-columns:minmax(0,1fr)}}@media(min-width:900px){{.grid{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}}}
.per{{background:var(--card);border:1px solid var(--hair);border-radius:18px;padding:16px;display:grid;gap:8px;min-width:0}}
.per header{{display:flex;gap:12px;align-items:flex-start}}.per header>div{{flex:1;min-width:0}}
.pid{{font:700 1.1rem var(--serif);color:var(--accent);min-width:2.6em}}
.per h3{{margin:0;font:700 1.15rem/1.2 var(--serif)}}.perfil,.meta{{margin:2px 0 0;color:var(--muted);font-size:.88rem}}.meta{{margin:0}}
.pref{{border-radius:12px;padding:4px 10px;font-weight:700;font-size:.85rem;text-align:center;white-space:nowrap}}
.pref small{{display:block;font-weight:500;font-size:.72rem}}
.pD{{background:var(--accent-soft);color:var(--accent)}}.pA{{background:var(--warn-soft);color:var(--text)}}
.chg{{display:inline-block;border:1px solid var(--hair);border-radius:999px;padding:0 8px;font-size:.78rem;margin-left:4px}}.chg.si{{border-color:var(--apricot);background:var(--warn-soft);color:var(--text)}}.chg.nueva{{background:var(--green-soft);color:var(--green);border-color:transparent}}
.res{{margin:0;font-weight:500}}.citas{{margin:0;padding-left:18px;display:grid;gap:4px;font-family:var(--serif);font-size:.98rem}}
.tags{{display:flex;flex-wrap:wrap;gap:6px}}.tag{{font-size:.74rem;border:1px solid var(--hair);border-radius:999px;padding:2px 8px;color:var(--muted)}}
details summary{{cursor:pointer;color:var(--accent);font-weight:600;font-size:.9rem}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:.82rem/1.5 ui-monospace,Menlo,monospace;background:var(--ink-2);border-radius:12px;padding:12px;max-height:520px;overflow:auto}}
.how p{{margin:4px 0 10px;max-width:860px}}
</style>
<main class="wrap">
<section><h1>Voces de la prueba</h1>
<p class="lede">Lo que dijeron las personas simuladas al usar A (la pestaña «Tu plata» con una tarjeta «Tu mes») y D (la pestaña se llama «Tu mes»), en dos rondas: la primera con un prototipo que tenía errores, la segunda con el prototipo reparado y verificado número por número contra la app v7.50.</p></section>
<p class="note"><b>Ojo:</b> no son personas. Son agentes que hacen de personas y deciden mirando capturas. Todos son el mismo modelo. Sirven para encontrar tropiezos; no dicen qué prefiere la gente real. La tester real (T1) y su hija (T2) también son simuladas, construidas desde la nota de la sesión del 30 de setiembre.</p>

<section class="kpis">
<div class="kpi"><b>{d1} a {a1}</b><span>ronda 1: prefieren D contra A ({n1} personas, prototipo con errores)</span></div>
<div class="kpi"><b>{a2} a {d2}</b><span>ronda 2: prefieren A contra D ({n2} personas, prototipo reparado)</span></div>
<div class="kpi"><b>{poco2} de {n2}</b><span>en la ronda 2 eligen «por poco»</span></div>
<div class="kpi"><b>{len(cambios)} de {n1}</b><span>cambiaron de bando al reparar el prototipo</span></div>
<div class="kpi"><b>A {betaA} · D {betaD}</b><span>entre los perfiles de la beta (sin corporativos): empate</span></div>
</section>

<section><h2>Qué dice esto y qué no</h2>
<div class="cls">
<div><h3>Lo que se sostiene en las dos rondas</h3><ul>
<li>Los tropiezos de la lista de abajo. En la ronda 2 el texto es el de la app palabra por palabra, así que lo que falla ahí, falla hoy en la app.</li>
<li>Las dos personas reales simuladas y todos los perfiles sin educación financiera fallan las mismas dos tareas en A y en D: «¿cuánto va a las deudas y de dónde sale?» (según el plan, mínimos) y «¿qué te dice la app que hagás?».</li>
<li>La única tarea donde A y D se separan es «¿cuánto llevás ahorrado?»: en D, 14 tropiezan y 2 se quedan con ₡60,000. En A, 9 tropiezan y todos se corrigen al bajar.</li>
</ul></div>
<div><h3>Lo que no hay que creer</h3><ul>
<li>El 23 a 13 por A. Si {len(cambios)} de {n1} cambian de bando al arreglar filas muertas, eso mide qué tan frágil es la preferencia simulada, no una preferencia.</li>
<li>Las 34 de 36 «por poco» dicen lo mismo: casi nadie ve una diferencia real entre A y D.</li>
<li>20 de 36 son corporativos porque así se armó la ronda 1. No es una muestra de la beta.</li>
<li>Nada de esto mide si la gente abre el mes cada semana, que es lo único que justificaría D.</li>
</ul></div>
</div></section>

<section><h2>Por grupo</h2><div class="tw"><table><thead><tr><th>Grupo</th><th>Personas</th><th>Ronda 1</th><th>Ronda 2</th></tr></thead><tbody>{grp_rows}</tbody></table></div></section>

<section><h2>Lo que se repite, ronda contra ronda</h2>
<p class="leg"><span><i class="r1"></i>Ronda 1 ({n1} personas)</span><span><i></i>Ronda 2 ({n2} personas)</span></p>
<div class="tw"><table><thead><tr><th>Hallazgo</th><th>De quién es</th><th>Ronda 1</th><th>Ronda 2</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Lo que subió entre rondas no es que la app empeoró: es que en la ronda 2 el texto es el real y las filas abren, así que la gente llegó hasta donde están esos textos. Lo que bajó a cero era del prototipo.</p></section>

<section><h2>La tester real y su hija (simuladas)</h2>
<div class="cls">
<div><h3>T1 · Doña, 62, renta</h3><p class="res">Eligió D por poco. Contestó ₡60,000 como ahorro en A y en D: en A porque no bajó la pantalla; en D porque no hay dónde verlo.</p><ul class="q">{citas('T1')}</ul>
<p class="perfil">Coincide con la sesión real en: «mínimos» y «plan» la frenan; no sabe que la pantalla sigue; la letra compite; «salario» y «el 24» no son suyos; no toca cuando no entiende. No se parece en: nada de lo que más le costó (bienvenida en inglés, 3 preguntas, recorrido, Armá tu plan, Progreso, Ajustes) entró en estas 8 tareas.</p></div>
<div><h3>T2 · La hija, 30, minicuotas</h3><p class="res">Eligió D por poco. Dijo «60 mil» primero en las dos. Quiere una orden para hoy y meter sus compras a cuotas como lo que son.</p><ul class="q">{citas('T2')}</ul>
<p class="perfil">Coincide con lo que contó Wilmer en: quiere que el teléfono le diga qué hacer; minicuotas que la app no sabe anotar; poca paciencia con el texto. Lo demás (asalariada, sin carro, cómo reacciona al aguinaldo) es suposición del modelo: a ella nadie la observó.</p></div>
</div></section>

<section><h2>Las 8 tareas: dónde falla la gente (ronda 2)</h2><div class="tw"><table><thead><tr><th>Tarea</th><th>Fallan en A</th><th>Fallan en D</th><th>Qué pasa</th></tr></thead><tbody>
<tr><td>T1 ¿Cuánto te queda hasta que te paguen?</td><td class="num">0</td><td class="num">0</td><td>Todos. La duda es «¿hasta el 24?».</td></tr>
<tr><td>T2 ₡20,000 más en comida</td><td class="num">0</td><td class="num">0</td><td>Todos, sumando 250 + 20 a mano.</td></tr>
<tr><td>T3 ¿Cuánto a las deudas y de dónde sale?</td><td class="num">11</td><td class="num">11</td><td>Las mismas 11: dan 520,000 pero no saben qué es «según el plan».</td></tr>
<tr><td>T4 ¿Cuánto llevás ahorrado?</td><td class="num">9</td><td class="num"><b>14</b></td><td>La única donde A y D se separan. En D, 2 se quedan en ₡60,000.</td></tr>
<tr><td>T5 ¿Cuánto falta para 3 meses?</td><td class="num">0</td><td class="num">1</td><td>Casi todos, desde la hoja del ahorro.</td></tr>
<tr><td>T6 ¿Cuándo y cuánto el Marchamo?</td><td class="num">0</td><td class="num">0</td><td>Todos. «₡17,500 al mes» gris hace dudar a 4.</td></tr>
<tr><td>T7 Mañana, ¿qué tocás para ver cuánto gastás?</td><td class="num">10</td><td class="num">7</td><td>Tocan bien, pero dicen que ahí está lo planeado y no lo gastado. 4 dudan de «Tu plata».</td></tr>
<tr><td>T8 ¿Qué te dice la app que hagás?</td><td class="num">15</td><td class="num">15</td><td>Las mismas 15. «Pagá el carro» y nada sobre lo que queda.</td></tr>
</tbody></table></div>
<p class="note">Toques perdidos: 36 en A, 62 en D. Nadie llegó a 4 perdidos en A; en D llegaron tres personas buscando el ahorro. ¿La usarían? 36 de 36 «quizá»: que calce con su quincena, anotar gasto real, sus deudas de verdad.</p></section>

<section><h2>Recomendación (del sintetizador; decide Wilmer)</h2><div class="rec"><ol>
<li><b>No decidir A contra D con esto.</b> 34 de 36 «por poco», 18 cambiaron de bando al arreglar el prototipo, y entre los perfiles de la beta queda 9 a 7.</li>
<li><b>Antes de cualquier prueba con personas reales, arreglar en la app lo que falla igual en A y en D:</b> «Vence el 20» con mes y, si ya pasó, decirlo; un solo nombre para el ahorro y que la fila del mes no se lea como el total («Apartás ₡60,000 al mes»); «según el plan» con una línea que diga qué es, o que «Tus deudas» abra el plan y no Hoy; el aguinaldo del ejemplo distinto del salario y la tarjeta sin monto hasta que la persona lo ponga.</li>
<li><b>Si se construye algo ahora, A con tres cosas de D:</b> la lista empieza por «Te llega al mes»; una sola pantalla se llama «Tu mes»; la fila «Lo que te queda» con cuadrito se quita o se vuelve texto. El ahorro se queda como tarjeta a la vista: es lo único donde D perdió de verdad.</li>
<li><b>El nombre de la pestaña sigue abierto.</b> «Tu plata» no dice qué hay adentro para 13 de 36; «Tu mes» choca con «Hoy» y con el recibo. Es lo que vale la pena preguntar a 5–8 personas reales, junto con T4 y T7.</li>
<li><b>Lo que ninguna simulación puede decir:</b> si la gente abre el mes cada semana.</li>
</ol></div></section>

<section><h2>Cada persona</h2><div class="filters" role="group" aria-label="Filtrar">
<button type="button" class="r on" data-r="2">Ronda 2</button><button type="button" class="r" data-r="1">Ronda 1</button><span class="sep"></span>{filt}</div></section>
<section class="grid" id="cards">{cards}</section>

<section class="how"><h2>Cómo llegué aquí</h2>
<p><b>Qué supuse:</b> que la última corrida de la ronda 1 (las repeticiones de P1 a P5) es la preferencia de ronda 1 de esas personas. Que las etiquetas de cada informe resumen bien lo que dijo cada una; el informe completo está en cada ficha.</p>
<p><b>Qué pesé más:</b> el «por poco» y los cambios de bando por encima del conteo; las tareas donde A y D se separan por encima de las que fallan igual; y separar lo que es de la app, del diseño A/D, de los datos de ejemplo y del prototipo.</p>
<p><b>Dudas:</b> dos etiquetas («cuadre» y «filasA») cambiaron de sentido entre rondas; su comparación por conteo es floja. Los datos de ejemplo (₡1,450,000 el 24, aguinaldo igual al salario) inflan «ingreso» y «desconfianza» y no sé cuánto. El reloj fijo del 30 de setiembre hace que «Vence el 20» salga en pasado para todos.</p>
<p><b>Sesgos:</b> el mismo sistema hizo el prototipo, lo reparó, hizo de 36 personas y sintetizó; hay incentivo a leer la ronda 2 como «ahora sí». Lo compenso diciendo que 18 cambios de bando desacreditan la medida. También puedo inclinarme al híbrido porque era el veredicto previo.</p>
<p><b>Skills:</b> esta página se armó con <code>artifact-design</code> (contrato de la página, tokens, dos temas, gutter) y las reglas de <code>dataviz</code> para las barras (un solo color por ronda, etiqueta directa con el número, sin eje). No aplicaban <code>docs</code> (se pidió una página, no un documento editable) ni <code>pptx</code>.</p>
</section>
</main>
<script>
(function(){{var fs=[].slice.call(document.querySelectorAll('.f')),rs=[].slice.call(document.querySelectorAll('.r')),ps=[].slice.call(document.querySelectorAll('.per'));var g='',r='2';
function ap(){{ps.forEach(function(p){{p.hidden=(!!g&&p.getAttribute('data-g')!==g)||p.getAttribute('data-r')!==r}})}}
fs.forEach(function(b){{b.addEventListener('click',function(){{g=b.getAttribute('data-f');fs.forEach(function(x){{x.classList.toggle('on',x===b)}});ap()}})}});
rs.forEach(function(b){{b.addEventListener('click',function(){{r=b.getAttribute('data-r');rs.forEach(function(x){{x.classList.toggle('on',x===b)}});ap()}})}});
ap()}})();
</script>
'''
open(H + '/voces.html', 'w').write(page)
print(n1, d1, a1, '|', n2, a2, d2, poco2, len(cambios), betaA, betaD, len(page))
