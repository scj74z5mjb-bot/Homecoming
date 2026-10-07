# Página «Opciones de interfaz»: ronda M (I, J, K y L juntas, con lo que Wilmer decidió el 7 oct; reemplaza a I–L en el mismo enlace). Uso: python3 build_m.py <salida.html>
import base64, os, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, '..', 'imagenes')
import ast  # CSS y JS de build_ijkl.py, sin ejecutarlo (ese guion escribe un archivo al importarlo)
_c = {n.targets[0].id: n.value.value for n in ast.parse(open(os.path.join(AQUI, 'build_ijkl.py'), encoding='utf-8').read()).body
      if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('CSS', 'JS')}
CSS, JS = _c['CSS'], _c['JS']  # mismo diseño que las rondas anteriores

def uri(n):
    with open(os.path.join(IMG, n), 'rb') as f:
        return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()
def fig(n, cap, q=None, ancha=True):
    qh = f'<p class="q"><b>Pregunta:</b> {q}</p>' if q else ''
    return (f'<figure class="{"ancha" if ancha else "suelta"}"><button class="zoom" type="button" aria-label="Ver grande">'
            f'<img src="{uri(n)}" alt="{html.escape(cap)}" loading="lazy"></button><figcaption>{cap}{qh}</figcaption></figure>')

cuerpo = f"""
<meta charset="utf-8">
<title>Opciones de interfaz</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Figtree:wght@400;600&display=swap">
<style>{CSS}</style>
<div class="wrap">
<p class="muted">Homecoming · 7 oct 2026 · ronda M</p>
<h1>Todo junto, con lo que decidiste</h1>
<p class="aviso"><b>Maqueta en una copia de la v7.57: tu app no cambió. No comprobado en iPhone, en Safari de iOS ni en el visor de claude.ai</b> (medido en Chromium; una parte también en el WebKit del contenedor). Tocá cualquier imagen para verla grande: tienen tres columnas y la letra es chica.</p>
<p>Esta ronda junta las cuatro anteriores (pestañas, hojas, ajustes y primera vez) y aplica tus respuestas: «Ya pagué» albaricoque en toda la app, arte chico en las hojas, franja en Deudas, cajitas en «Sus datos» del gasto del año, Ajustes en una página y menos texto en todas partes menos en «¿Cuál me conviene?», que quedó igual a la v7.57. La bienvenida, el tarrito y el camino esperan el research, que va en otra página.</p>

<div class="toca"><b>Te toca:</b><ol>
<li><b>«Ya pagué»:</b> ¿qué es lo que no te cierra? Hay tres rediseños abajo. Recomiendo la <b>disposición</b> de yp-1 (monto grande arriba) <b>sin elegir todavía ninguna frase</b>: las cuatro dicen algo falso si la tarjeta cobró una comisión, y F2, F3 y F4 también si el préstamo trae pólizas (sección 2).</li>
<li><b>Deudas:</b> «Tu plan» quedó debajo del carrusel, 407 px más abajo que hoy. Venía así de rondas anteriores y nunca te lo pregunté. ¿Lo dejamos ahí o va antes del carrusel?</li>
<li><b>Barras:</b> ¿12, 14 o 18 px? Dijiste que 18 «es bien» y preguntaste si 14 quedaba raro. Quedaron en 14 para que las compares.</li>
<li><b>«Anotar el pago» en albaricoque</b> dentro del rediseño que elijas, por ser la misma acción que «Ya pagué». ¿Sí? En la hoja de hoy sigue azul, como «Ya lo pagué» del gasto del año.</li>
<li><b>Cajitas que no pediste:</b> el agente puso cajitas en «Cuánto del camino llevás» y en «Tus horas» de Armá tu plan, porque reemplazan frases que el menos texto quitó. ¿Se quedan?</li>
<li><b>Ajustes con el respaldo encendido:</b> el estado, «Conectar otro teléfono» y una puerta «Más opciones». ¿Así o los cinco botones a la vista? ¿Y «‹ Atrás» arriba en la hoja del respaldo?</li>
</ol></div>

<h2>1 · Lo que quedó puesto</h2>
{fig('m-deudas.jpg','Deudas: el reloj de arena en franja, como «Lo que te queda» en Tu plata. Abajo, la página entera: «Tu plan» empieza a los 865 px.','¿«Tu plan» se queda debajo del carrusel?')}
<p class="muted">El rótulo y el monto sobre la franja dan 5,78:1 y 11,1:1 de día, 7,26:1 y 10,84:1 de noche; ningún píxel baja de 4,5:1. La revisión encontró que la punta de la llama de la vela asomaba como un «^». Corrí el velo y ahora no queda rastro en ningún tamaño.</p>
{fig('m-gasto-anio.jpg','Un gasto del año: «Sus datos» en cajitas 2 × 2, sin franja arriba y con «Cambiar» a la vista.','A 320 px las cuatro cajitas van en columna, como manda la regla de menos de 360 px, y empujan «Ya lo pagué» fuera de la pantalla. ¿Las dejamos en 2 × 2 también ahí?')}
{fig('m-ajustes.jpg','Ajustes en una página: tus datos, cómo se ve, tu respaldo, datos de ejemplo, archivos, el recorrido y «Borrar todo» al final. Solo abren hoja los valores que se escriben, la clave del respaldo y las confirmaciones.')}
<p class="muted">Con los 7 ejemplos adentro, la página llega a unas 23 filas [cuenta a ojo]. Android recomienda partir en otra pantalla desde 15. Si se te hace larga, «Datos de ejemplo» puede ser una sola fila que abre la lista. Los botones de moneda miden 35,5 px de ancho, menos de 44; ya eran así en la hoja «Más».</p>
{fig('m-pagos-mes.jpg','«Pagos de este mes»: las pastillas «Ya pagué» en albaricoque, como en Hoy.')}
{fig('m-noche.jpg','De noche: Deudas, Ajustes y un rediseño de «Ya pagué».')}

<h2>2 · «Ya pagué»: tres rediseños y cuatro frases</h2>
{fig('m-yapague-opciones.jpg','La hoja de hoy y tres rediseños. yp-1: monto grande y una frase viva. yp-2: cajitas, con el interés escrito dentro de su cajita. yp-3: intereses y fecha detrás de «Cambiar intereses o fecha».','¿Qué es lo que no te cierra? Recomiendo la disposición de yp-1. yp-3 esconde los intereses y yp-2 mete un campo dentro de una cajita.')}
{fig('m-yapague-frases.jpg','La frase de hoy («Solo el resto baja la deuda») y las cuatro nuevas, con los mismos números. La última muestra yp-1 al abrir: la frase no aparece hasta que tocás el campo de intereses.')}
<div class="aviso"><b>Antes de elegir una frase.</b> Las cuatro dividen el pago en «intereses» y «lo demás». Eso es falso en tres casos:
<ul>
<li><b>Tarjeta con comisión o cargos.</b> Los folletos del Popular y del BCR los meten en el pago, junto con los intereses. La hoja solo pregunta «Pólizas y cargos» en los préstamos.</li>
<li><b>Préstamo con pólizas.</b> El campo viene lleno y F2, F3 y F4 dicen que «lo demás» baja la deuda. Con un pago de ₡215,000 e intereses de ₡88,000, bajan ₡109,000, no ₡127,000.</li>
<li><b>F2 dice «banco»</b> y no vale con una cooperativa ni con un familiar. <b>F4 dice «comprobante»</b>, pero el Popular y el BCR muestran el desglose en el estado de cuenta.</li>
</ul>
La hoja de hoy tiene el mismo problema. Arreglarlo toca la matemática (regla 10). Lo que propone el research: probar con cinco personas un solo campo «Intereses, comisiones y cargos» contra la pregunta «¿Cuánto fue a capital?».</div>
<p class="muted">La matemática de los tres rediseños da exactamente lo mismo que la v7.57: 7 casos por 4 variantes, 28 comparaciones sin diferencia. Después de la revisión, F1 ya no habla al abrir ni cuando el pago pasa del saldo. Si tocás el campo de intereses sin escribir nada, todavía dice «todo baja tu deuda».</p>

<h2>3 · Barras: 12, 14 y 18 px</h2>
{fig('m-barras.jpg','El camino, el ahorro de Tu plata y el álbum, de día, con barras de 12, 14 y 18 px.','¿Cuál? Las del carrusel de Deudas miden 4 px y no están en la comparación: ¿suben también?')}

<h2>4 · La revisión</h2>
<p>Un revisor independiente midió con sus propios guiones y encontró dos cosas que no podían llegarte así: la llama de la vela y las frases falsas. Las dos están arregladas o dichas arriba. Comprobó además:</p>
<ul>
<li>Ajustes abre lo mismo que la v7.57, incluido el respaldo con el servidor de prueba.</li>
<li>«¿Cuál me conviene?» es idéntica a la v7.57.</li>
<li>En Chromium no hay desbordes a 320, 360 ni 390, de día ni de noche. En el WebKit del contenedor, a 320 el encabezado se pasa 11 px, igual que en la v7.57.</li>
<li>Los nombres con código raro no se ejecutan: 120 casos.</li>
<li>Las 985 frases están en español y en inglés.</li>
</ul>
<p class="muted">Los arreglos de después los midió el mismo agente que los hizo, con los guiones del revisor; no tuvieron una segunda revisión. El detalle está en <code>docs/investigacion/2026-10-05/finerd/maquetas/M/</code> (<code>NOTAS.md</code>, <code>REVISION.md</code> y el parche).</p>

<h2>Cómo llegué aquí</h2>
<p>Un agente juntó las cuatro rondas en una copia de la v7.57 y resolvió doce choques entre ellas. Otro agente, con otro modelo, la revisó. Un tercero aplicó los arreglos. Pesé más lo que puede llevarte a una decisión equivocada: las frases de «Ya pagué» y el orden de Deudas. Por eso van primero en «Te toca». Supuse que querés ver las variantes antes de decidir y no una sola propuesta. Mi duda principal es «menos texto»: a un modelo le pedís acortar y tiende a quitar de más, y no lo probamos con personas sin educación financiera. Sesgo: las medidas son de Chromium en una computadora, no de tu iPhone.</p>
</div>
<div id="visor" hidden tabindex="-1" role="dialog" aria-label="Imagen grande"><img alt=""></div>
<script>{JS}</script>
"""
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'opciones-interfaz.html'
    open(out, 'w', encoding='utf-8').write(cuerpo)
    print('bytes', os.path.getsize(out))
