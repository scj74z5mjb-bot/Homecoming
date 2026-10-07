# Página «Opciones de interfaz» (maquetas F1–F3). Uso: python3 build_f.py <salida.html>
import base64, os, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, '..', 'imagenes')
def uri(n):
    with open(os.path.join(IMG, n), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()
def fig(n, cap, q=None, ancha=True):
    qh = f'<p class="q"><b>Pregunta:</b> {q}</p>' if q else ''
    return (f'<figure class="{"ancha" if ancha else "suelta"}"><button class="zoom" type="button" aria-label="Ver grande">'
            f'<img src="{uri(n)}" alt="{html.escape(cap)}" loading="lazy"></button><figcaption>{cap}{qh}</figcaption></figure>')

CSS = """
:root{--bg:#F6F1E7;--card:#FFFDF8;--fg:#252B3A;--muted:#5A6072;--line:#E3DACB;--accent:#304DB5;--soft:#DBE5F1;--warm:#F8DCC8;
--scrim:rgba(18,22,33,.9);--serif:"Fraunces",Georgia,serif;--sans:"Figtree",system-ui,-apple-system,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1B2030;--card:#232A3D;--fg:#ECE7DC;--muted:#B4B9C6;--line:#333B52;--accent:#8FA3E6;--soft:#2A3450;--warm:#4A3A33;--scrim:rgba(8,10,16,.92);color-scheme:dark}
body{background:var(--bg);color:var(--fg);font:16px/1.55 var(--sans)}
.wrap{max-width:860px;margin:0 auto;padding-inline:16px;padding-block:24px 64px}
h1{font:600 2rem/1.15 var(--serif);margin:0 0 .3rem;text-wrap:balance}
h2{font:600 1.4rem/1.2 var(--serif);margin:2.2rem 0 .6rem;text-wrap:balance}
p,li{max-width:65ch}.muted{color:var(--muted)}
.aviso{background:var(--warm);border-radius:14px;padding:12px 16px;margin:14px 0}
.toca{background:var(--soft);border-radius:14px;padding:12px 16px;margin:14px 0}
figure{margin:18px 0}figure.suelta{max-width:420px}
.zoom{all:unset;cursor:zoom-in;display:block;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:var(--card)}
.zoom:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
img{display:block;width:100%;height:auto;max-width:100%}
figcaption{font-size:.95rem;color:var(--muted);margin-top:8px}.q{color:var(--fg);margin:.35rem 0 0}
.par{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}.par figure{margin:0}
.tabla{overflow-x:auto;margin:12px 0}
table{border-collapse:collapse;font-size:.92rem;font-variant-numeric:tabular-nums;width:100%}
th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}th{color:var(--muted);font-weight:600}
#visor[hidden]{display:none}
#visor{position:fixed;inset:0;background:var(--scrim);display:flex;padding:12px;overflow:auto;z-index:9}
#visor img{margin:auto;max-width:none;width:min(200vw,1600px);height:auto}
@media (prefers-reduced-motion:no-preference){.zoom img{transition:transform .2s}.zoom:hover img{transform:scale(1.01)}}
"""
JS = """
const v=document.getElementById('visor'),vi=v.querySelector('img');
document.querySelectorAll('.zoom').forEach(b=>b.addEventListener('click',()=>{const i=b.querySelector('img');vi.src=i.src;vi.alt=i.alt;v.hidden=false;v.focus();}));
v.addEventListener('click',()=>{v.hidden=true;});document.addEventListener('keydown',e=>{if(e.key==='Escape')v.hidden=true;});
"""
cuerpo = f"""
<title>Opciones de interfaz</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Figtree:wght@400;600&display=swap">
<style>{CSS}</style>
<div class="wrap">
<p class="muted">Homecoming · 7 oct 2026</p>
<h1>Tres caminos para el refresh</h1>
<p class="aviso"><b>Maquetas en copias: tu app no cambió. No comprobado en iPhone, en Safari ni en el visor de la app de Claude</b> (medido en Chromium, con letra más ancha que la del iPhone). Tocá cualquier imagen para verla grande.</p>
<p>Pediste opciones que junten lo que te gustó: la simplicidad de E2, las cajitas de E1, el arte de E3 y las deudas en sobres como el BCR, sin perder información ni obligar a bajar. Las tres respetan lo que ya decidiste: <b>las horas son la cifra grande de Hoy</b>, y donde está el pago con «Ya pagué» es donde irá <b>«¿Ya pagaste?»</b> (las maquetas todavía muestran «Ya pagué»). Llevan las mismas dos cajitas («Hasta que te paguen» y «Debés en total») para poder compararlas.</p>
<ul>
<li><b>F1 · Todo a la vista:</b> la lista de E2 con las cajitas de E1, sin arte. Lo que más cabe sin bajar.</li>
<li><b>F2 · Sobres:</b> cada deuda en un sobre grande que se pasa de lado, con el número a 40 px; Hoy con tarjeta grande.</li>
<li><b>F3 · Arte que se encoge:</b> el arte en una banda arriba que se achica al bajar, Hoy compacto y los mismos sobres de F2 con su dibujito.</li>
</ul>
<div class="toca"><b>Te toca, tres cosas:</b><ol><li><b>Rumbo:</b> ¿F1, F2 o F3?</li><li><b>Deudas:</b> ¿sobres o lista?</li><li><b>La banda de F3:</b> ¿te gusta que el arte se achique al bajar? Lo mejor es sentirla en tu iPhone: te armo un enlace de prueba aparte, con un Hoy más largo (con los datos de ejemplo Hoy casi no baja).</li></ol></div>

<h2>Hoy, en un iPhone 13 o 14</h2>
{fig('f-comparar-hoy-390-dia.jpg','Hoy a 390 × 844, de día. Las tres muestran todo sin bajar: horas, pago con «Ya pagué», las dos cajitas y «¿Te cayó plata extra?».','Rumbo: ¿cuál abrirías todos los días?')}

<h2>Hoy, en un iPhone SE (pantalla corta)</h2>
{fig('f-comparar-hoy-375x667-dia.jpg','Hoy a 375 × 667. F1 y F3 muestran sin bajar las horas, el pago y las dos cajitas; F2 no: su tarjeta del pago es grande y las cajitas quedan abajo.')}
<div class="tabla"><table><thead><tr><th>Cosas de Hoy que se ven enteras sin bajar (de 6)</th><th>F1</th><th>F2</th><th>F3</th></tr></thead><tbody>
<tr><td>iPhone 13/14 (390 × 844)</td><td>6</td><td>6</td><td>6</td></tr>
<tr><td>iPhone SE (375 × 667)</td><td>6</td><td>3</td><td>5</td></tr>
<tr><td>iPhone 13/14 con las barras de Safari (390 × 664, supuesto)</td><td>6</td><td>3</td><td>5</td></tr>
<tr><td>iPhone SE instalada, con barra (375 × 647, supuesto)</td><td>5</td><td>3</td><td>5</td></tr>
<tr><td>Teléfono de 320 × 568</td><td>5</td><td>2</td><td>3</td></tr>
</tbody></table></div>
<p class="muted">Las 6 cosas: la frase de las horas, el próximo pago, «Ya pagué», las dos cajitas y «¿Te cayó plata extra?». Detalle en <code>maquetas/F-comparacion.md</code>.</p>

<h2>Deudas</h2>
{fig('f-comparar-deudas-390-dia.jpg','Deudas a 390 × 844. F1 en lista: las tres deudas a la vista; «Ya pagué» se desliza en la fila. F2 y F3 en sobres: una deuda grande con su botón y la siguiente asomando.','¿Sobres o lista?')}
<div class="par">
{fig('f2-deudas-segundo-sobre-390-dia.jpg','El carrusel corrido al segundo sobre.', ancha=False)}
{fig('f2-deudas-lista-390-dia.jpg','«Ver todas en lista»: las mismas deudas en filas. En esta lista no hay «Ya pagué»: se paga desde el sobre.', ancha=False)}
</div>

<h2>La banda de F3, al bajar</h2>
{fig('f3-banda-3-estados-375x667-dia.jpg','La banda del arte en reposo (160 px en el SE), a la mitad y pegada arriba (64 px). Con los datos de ejemplo Hoy casi no baja y la banda no llega a encogerse: esta captura usa un Hoy más largo (sin nombre y con la tarjeta del nombre, por eso dice «Hola»). Con «reducir movimiento» queda chica y pegada arriba, sin moverse.','¿Te gusta que el arte se achique al bajar, o preferís que no se mueva?')}

<h2>De noche</h2>
{fig('f-comparar-hoy-390-noche.jpg','Hoy a 390 × 844, de noche.')}

<h2>Lo que recomiendo</h2>
<p><b>F3 como rumbo y F1 como respaldo</b> (criterio, no dato; coincide con el revisor de otro modelo, que las vio antes de igualarlas). F3 es la única que junta arte, sobres y cajitas, y en el SE muestra lo importante sin bajar. F1 es la que más aguanta en pantallas chicas. F2 queda por debajo: en Deudas es F3 sin arte y en Hoy pierde contra las dos. Si la banda no se siente bien en tu iPhone: <b>Hoy de F1 con Deudas en sobres</b> (esa mezcla no está construida todavía).</p>

<h2>Lo que también conviene que sepás</h2>
<ul>
<li><b>Las tres sacan de Hoy dos avisos</b> que la app muestra hoy: el de tasa supuesta («Supuse un … % de interés al año. Si sabés tu tasa, cambiala en Deudas.») y el de compras a cuotas. Dónde van lo vemos en el diseño a fondo.</li>
<li><b>«Ya pagué» en las listas:</b> en F1 se desliza la fila; en la lista de F2 y F3 no hay, se paga desde el sobre.</li>
<li><b>Con menos de 700 px de alto se esconde la fecha de Hoy</b> en las tres; nada más se esconde.</li>
</ul>

<h2>Lo que no se sabe</h2>
<p>Cómo se siente en un iPhone real: la banda de F3 depende de cómo avisa Safari el desplazamiento (puede ir a saltos), el carrusel con el dedo y la letra del iPhone (más angosta que la de estas capturas, así que en el teléfono cabe algo más). Las alturas con barras de Safari son supuestas.</p>

<p class="muted">En el repo: <code>docs/investigacion/2026-10-05/finerd/maquetas/</code> (F-brief, F1–F3 con sus notas y parches, F-comparacion, revisor-F), rama <code>claude/investigacion-finerd</code>.</p>
<h2>Cómo llegué aquí</h2>
<p>Supuse que «las cajitas de abajo» de E1 son las dos tarjetas chicas en fila; como las horas ya son la cifra grande, quedaron «Hasta que te paguen» y «Debés en total». Pesé más que las tres se pudieran comparar en serio (mismas cajitas, mismos sobres, mismas reglas) que dejarlas como salieron: un revisor de otro modelo encontró que no eran comparables y se igualaron antes de mostrártelas. Las armaron agentes del modelo rápido; la tabla sale de un mismo guion para las tres y otro revisor la repitió por su cuenta: coincide. Esta página la revisó otro modelo y corregí lo que encontró (entre otras cosas, decía cosas que las maquetas no hacen). Dudo sobre todo de la banda en un iPhone. Sesgo: me gusta lo nuevo, los sobres y la banda. Para la página seguí la guía de diseño de artefactos; no hay gráficos de datos.</p>
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
out = sys.argv[1] if len(sys.argv) > 1 else 'opciones-interfaz.html'
open(out, 'w', encoding='utf-8').write(cuerpo)
print('bytes', os.path.getsize(out))
