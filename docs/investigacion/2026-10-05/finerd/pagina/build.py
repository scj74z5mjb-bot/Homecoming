import json, re
IM=json.load(open("imgs.json"))

def fig(name, cap, q=None, cls="", alt=None, small=False):
    d=IM[name]
    alt=alt or cap
    alt=alt.replace('"','&quot;')
    cl="fig"+(" "+cls if cls else "")+(" sm" if small else "")
    qh=f'<span class="q"><b>Pregunta</b> <i>{q}</i></span>' if q else ""
    return (f'<figure class="{cl}"><div class="stage"><button class="zoom" type="button" aria-label="Ver grande: {alt}">'
            f'<img src="{d["uri"]}" width="{d["w"]}" height="{d["h"]}" alt="{alt}"></button></div>'
            f'<figcaption><span class="cap">{cap}</span>{qh}</figcaption></figure>')

# ---------- caminos ----------
caminos=[
 dict(n=1,tag="Mirá ya",rec=True,
  t="«¿Ya pagaste?» el día del vencimiento + «Por confirmar»",
  cap="Todo pago de deuda: la app ya sabe monto y fecha; solo falta que confirmés.",
  conf="Ninguna.",fruto="<b>Sí.</b>",cons="Bajo.",priv="Ninguna."),
 dict(n=2,tag="Después de la beta",rec=True,
  t="iPhone: disparador «Correo» → buzón",
  cap="Lo que el banco avise por correo: compras, transferencias, SINPE. El correo es el canal gratis por ley (Reglamento del Sistema de Pagos, art. 38–39; SINPE, art. 100 e). BAC manda un correo por cada compra (41 correos reales, de compras, no de pagos de deuda); BCR, BN y Promerica tienen formato conocido; Popular dice que avisa por correo.",
  conf="Una vez: instalar el atajo y permitir que corra. Necesita la cuenta del banco en Mail de Apple [I]. Qué entrega el disparador «Correo» al atajo no está verificado [R].",
  fruto="<b>Medio-alto:</b> depende de que tu banco avise por correo cada pago.",
  cons="<b>Medio:</b> ruta nueva en Netlify, token por teléfono, «Por confirmar», lector por banco.",
  priv="El servidor ve el texto del correo."),
 dict(n=3,tag=None,rec=False,
  t="iPhone: disparador «Mensaje» (SMS) → buzón",
  cap="SINPE Móvil (la ley pide SMS) y lo que el banco mande por SMS: BAC 7070-1222 [R]; Popular, crédito.",
  conf="Una vez.",fruto="<b>Medio:</b> menos bancos y menos tipos de pago que el correo.",
  cons="Medio.",priv="El servidor ve el SMS."),
 dict(n=4,tag="No para deudas",rec=False,
  t="iPhone: disparador de Wallet → buzón",
  cap="Solo compras con Apple Pay. No son pagos de deuda: sirve para «Tu mes» (6l), no para «Ya pagué».",
  conf="Una vez.",fruto="<b>Bajo</b> para deudas.",cons="Medio.",priv="El servidor ve comercio y monto."),
 dict(n=5,tag="Solo si querés Android igual",rec=False,
  t="iPhone y Android: reenvío del correo del banco a una dirección de Homecoming → buzón",
  cap="Todo lo que el banco avise por correo, en los dos sistemas.",
  conf="Una vez: una regla de reenvío en Gmail o iCloud.",
  fruto="<b>Alto</b> si el banco avisa por correo.",
  cons="<b>Alto:</b> otro servicio además de Netlify para recibir correo; lector por banco; más superficie de ataque.",
  priv="<b>La más alta:</b> el servidor ve el correo entero (últimos 4 dígitos, comercio, montos)."),
 dict(n=6,tag=None,rec=False,
  t="Android: copiar el SMS o el correo y pegarlo",
  cap="Todo.",conf="Ninguna.",fruto="<b>Sí.</b>",cons="Bajo.",priv="Ninguna."),
]
def camino(c):
    tag=f'<span class="tag{" tag-rec" if c["rec"] else ""}">{c["tag"]}</span>' if c["tag"] else ""
    return f'''<article class="camino{" rec" if c["rec"] else ""}" aria-label="Camino {c["n"]}">
<header><span class="num">{c["n"]}</span><h4>{c["t"]}</h4>{tag}</header>
<dl>
<div><dt>Qué captura</dt><dd>{c["cap"]}</dd></div>
<div><dt>Configuración</dt><dd>{c["conf"]}</dd></div>
<div><dt>Fruto seguro</dt><dd>{c["fruto"]}</dd></div>
<div><dt>Construir</dt><dd>{c["cons"]}</dd></div>
<div><dt>Privacidad</dt><dd>{c["priv"]}</dd></div>
</dl></article>'''
CAMINOS="\n".join(camino(c) for c in caminos)

# ---------- figuras ----------
F=dict(
 tienda4=fig("finerd-tienda-4-applepay.jpg","finerd en la App Store: «Track every Apple Pay tap»","¿Me mandás capturas de tu automatización de finerd?",cls="ph"),
 a2=fig("a2-camino-portapapeles.png","Camino del portapapeles. Es un esquema de la opción a, sin servidor; no es una captura de una app. «Automático» quiere decir «si el banco manda el dato»; cuenta 2 toques sin el de confirmar. No comprobado en iPhone.","¿Hacés las pruebas 1, 2 y 4 de A-pagos-solos §6 (3 minutos, con captura)? La prueba 2 («Abrir app» → ¿aparece Homecoming?) decide solo si «Pegar» funciona en iPhone (opción a); la del correo decide el camino 2. En iOS 27 la automatización se arma dentro del atajo.",cls="ph",alt="Esquema del camino del portapapeles, cuatro pasos"),
 tabs=fig("van-tabs-1.jpg","Tabs, lista de deudas (captura de venta de la App Store)","¿Una barra y una fecha de fin por deuda, como Tabs y Desdeuda?",cls="ph"),
 par1=fig("e-par-hoy-390-dia-1.jpg","Hoy de día: v7.55 y E1","¿v7.55 o E1?"),
 par2=fig("e-par-hoy-390-dia-2.jpg","Hoy de día: E2 y E3","De las cuatro Hoy, ¿cuál abrirías todos los días?"),
 e1=fig("e1-hoy-390-dia.png","E1 · Un número. 9–13 h, estimadas por agentes. El cambio más chico; pierde la tarifa por hora y la línea de cuotas.","¿Te sirve que Hoy muestre solo el pago y un botón?",cls="ph"),
 e2=fig("e2-hoy-390-dia.png","E2 · Lista. 22–32 h, estimadas por agentes. Cabe en una pantalla; rompe más pruebas y pierde la tarifa por hora y la línea de cuotas.","¿Preferís todo en lista, sin dibujos?",cls="ph"),
 e3=fig("e3-hoy-390-noche.png","E3 · Arte adelante, de noche. 13–18 h, estimadas por agentes. Menos palabras; el carrusel esconde deudas y pierde la línea de cuotas.","¿Arte al frente, o solo con todo el mes pagado?",cls="ph"),
 e3d=fig("e3-deudas-390-dia.png","E3 · Deudas en carrusel","¿Deudas en tarjetas que se pasan de lado, una por vez, o en lista?",cls="ph"),
 e2d=fig("e2-deudas-390-dia.png","E2 · Deudas con barra","¿Una barra de avance por deuda en la pestaña, o primero en la hoja de cada deuda?",cls="ph"),
)
def cmp(name,cap,wide=False,alt=None):
    return fig(name,cap,cls=("wide" if wide else "ph"),small=True,alt=alt)
C=dict(
 hd=cmp("e-comparar-hoy-390-dia.jpg","Hoy a 390 px de día: v7.55, E1, E2 y E3 lado a lado (capturas de las maquetas).",True),
 hn=cmp("e-comparar-hoy-390-noche.jpg","Hoy a 390 px de noche: v7.55, E1, E2 y E3 lado a lado (capturas de las maquetas).",True),
 tabs=cmp("cap-cr-tabs-1.jpg","Tabs: «Deudas» en oscuro con número grande amarillo (Google Play, captura 3)."),
 des=cmp("cap-la-desdeuda-1.jpg","Desdeuda: «Pagado el 24%», «Tasa anual 63% (estimada)» y «Registrar pago» (Google Play, captura 3)."),
 bac=cmp("cap-cr-bac-1.jpg","BAC: inicio con saldos a la derecha (Google Play, captura 2)."),
 bcr=cmp("cap-cr-bcr-1.jpg","BCR: inicio con ₡636.676,33 (recorte de una captura vieja; App Store, captura 2)."),
 nu=cmp("cap-la-nu-1.jpg","Nu Colombia: «Tu dinero» chico sobre el saldo y 4 botones (App Store, captura 3)."),
 yape=cmp("cap-la-yape-1.jpg","Yape (Perú): buscador, 12 íconos y banners (App Store, captura 1)."),
 fin=cmp("finerd-tienda-1-presupuesto.jpg","finerd, presupuesto: «Find where money leaks», dona de 81 % y «Planned», «Spent», «Remaining» (tu captura de la tienda)."),
)

CSS = open("estilo.css").read()
JS = open("visor.js").read()

HTML = f'''<title>finerd y Homecoming</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&amp;family=Young+Serif&amp;display=swap">
<style>
{CSS}
</style>

<div class="wrap" lang="es-CR">

<header class="cab">
<p class="eyebrow">Investigación · 6 oct 2026</p>
<h1>finerd y Homecoming</h1>
<p class="aviso"><b>Nada se construyó. No comprobado en iPhone ni en Android; esta página tampoco está comprobada en el visor de la app de Claude ni en un iPhone. Toques: siempre contando el de confirmar. [NV] = no verificado.</b></p>
<nav class="indice" aria-label="En esta página">
<a href="#recomendacion">Recomendación</a>
<a href="#encontre">Lo que encontré</a>
<a href="#comparar">Para comparar</a>
<a href="#pido">Lo que te pido</a>
<a href="#largo">Dónde está lo largo</a>
<a href="#como">Cómo llegué aquí</a>
</nav>
<p class="nota">Tocá cualquier imagen para verla grande.</p>
</header>

<main>

<section id="recomendacion">
<p class="eyebrow">Para decidir</p>
<h2>Qué te recomiendo mirar</h2>
<p><b>Actualización (6 oct, noche):</b> dijiste que el servidor sí se puede usar. Yo había tomado 6j («el servidor guarda solo el paquete cerrado») como regla dura y por eso el buzón figuraba como «rompe 6j». Ahora lo que más rinde con una sola configuración es el aviso del banco por correo → buzón en nuestro servidor → «Por confirmar». Queda por decidir qué puede ver el servidor.</p>

<ul class="reco">
<li><b>Mirá el 1 ya.</b> Fruto seguro, cero configuración, en los dos sistemas; ahí cae lo que capture cualquier otro camino.</li>
<li><b>Mirá el 2 para después de la beta.</b> Una configuración única en iPhone, y captura pagos y transferencias: el correo es el canal que la ley hace gratis. Antes, una prueba de dos minutos.</li>
<li><b>El 5 solo si querés Android igual</b> y aceptás el costo: otro servicio que reciba correo y el servidor viendo el correo entero.</li>
<li><b>No mirés el 4</b> para deudas, ni automatizadores, ni app nativa.</li>
</ul>

<h3>Los seis caminos</h3>
{CAMINOS}
<p class="nota">«Fruto seguro» mide si captura pagos de deuda de verdad; Wallet captura compras. Automatizadores (MacroDroid, Tasker) y app nativa quedan fuera: 14–18 toques de configuración, o plata y tiempo. Quedan las marcas [I] inferencia y [R] resumen del buscador; las [V] (leído en la fuente) están en A5.</p>

<h3>Cómo viaja un aviso (camino 2)</h3>
<ol class="flow">
<li>El banco te avisa por correo.</li>
<li>Un atajo nuestro (se reparte como enlace de iCloud) manda el aviso a una ruta de nuestro servidor, con un token del teléfono. Es lo que hace finerd con el suyo.</li>
<li>La app, al abrir, pide su buzón, lo muestra en «Por confirmar» y lo borra del servidor.</li>
<li>Vos confirmás con un toque.</li>
</ol>
<p>Directo a la app instalada no se puede (una web app no tiene buzón; «Abrir direcciones URL» abre Safari). Un aviso push es posible después (iOS 16.4 o más, con permiso), pero pide más servidor.</p>

<h3>Lo que tenés que decidir: qué puede ver el servidor</h3>
<ul class="opts">
<li><span class="letra">a</span><div><b>Nada, como hoy:</b> queda «Pegar» con 3 toques y el camino 1.</div></li>
<li><span class="letra">b</span><div><b>El aviso en tránsito,</b> borrado al entregarlo o guardado cerrado con una clave del teléfono: buzón con «la app prepara, vos confirmás». Atajos no cifra (tiene Base64 y hash, que no son cifrado), así que el servidor lo ve al llegar.</div></li>
<li><span class="letra">c</span><div><b>El aviso en claro</b> mientras lo recoge la app: lo mismo, más simple de construir.</div></li>
</ul>
<p>Con b o c, 6j y el texto «Nosotros no la podemos abrir» hay que reescribirlos: siguen valiendo para el respaldo, no para el buzón. Eso va al spec antes que al código (regla 1).</p>

<h3>Pruebas de dos minutos</h3>
<ol class="pruebas">
<li><b>Tu correo.</b> Buscá «Notificación de transacción» (BAC) o el nombre de tu banco: ¿hay un correo por cada pago o transferencia, y llega en menos de un minuto? Una captura, tapando montos. Decide si el camino 2 tiene fruto para vos.</li>
<li><b>Tu versión de iOS</b> (Ajustes → General → Información).</li>
<li><b>Opcional, sin servidor:</b> un atajo con disparador «Correo» (remitente: tu banco) y la acción «Mostrar notificación» con el contenido, para ver qué pasa el disparador y si corre sin preguntar. [NV: nadie lo ha probado]</li>
</ol>
</section>

<section id="encontre">
<p class="eyebrow">Los cinco temas</p>
<h2>Lo que encontré</h2>

<h3>Pagos que se anotan solos</h3>
<p class="sub">¿Se puede copiar lo de anotar pagos solo? Sigue valiendo para lo que no es el camino del correo.</p>
<ul>
<li><b>finerd no lee el banco:</b> un atajo manda cada pago con Apple Pay (o, desde iOS 27, el aviso del banco) a su servidor y a OpenAI. Pro: USD 14,99 al mes.</li>
<li><b>iPhone, cero toques: no.</b> Sin servidor, lo único es un atajo que copia el dato y abre Homecoming: 3 toques, 4 si hay que elegir la deuda; depende de que «Abrir app» liste a Homecoming [NV]. Wallet (desde iOS 17) y «Mensaje» pueden correr sin preguntar si se activa (y quizá también cada acción); «Notificación» (iOS 27) puede pedir un toque por aviso.</li>
<li><b>Android: sí, sin app nativa:</b> copiar el SMS y pegarlo, 4 toques (5 con deuda). «Compartir a Homecoming» desde Mensajes de Google no está confirmado. Solo Chrome o Samsung Internet; antes, arreglar <code>sw.js</code>.</li>
<li><b>Hoy «Ya pagué» ya son 2 toques.</b> Nada de esto ahorra toques: trae el monto real, la fecha y los pagos que no son la cuota.</li>
<li><b>Cero toques</b> solo con app nativa (Apple US$99 al año; Google US$25 una vez, 12 probadores por 14 días, un Android físico; quizá cuenta de empresa [NV]) o con un servidor que vea tus montos (ver la decisión de arriba).</li>
<li><b>«Pegar» + «Por confirmar»:</b> días con pruebas (orden de magnitud mío).</li>
</ul>
<p class="lema">Para la gente: «la app prepara lo aburrido; vos lo confirmás con un toque».</p>
{F["tienda4"]}
{F["a2"]}

<h3>Qué más traer</h3>
<p class="sub">Sin servidor, sin cuenta. Numerado como en <code>B-funciones.md</code> §3.</p>
<ol>
<li>«Por confirmar»: lo pegado queda listo; un toque guarda, otro descarta.</li>
<li>Ya está: «Ya pagué» lleno en Hoy; si querés, «¿Ya pagaste? Sí / Otro monto» el día que vence.</li>
<li>Cuadrar con el estado de cuenta una vez al mes, sin culpa (toca el motor: spec y <code>mathcheck</code> antes).</li>
<li>Ocultar montos con un toque.</li>
<li>«Cómo se paga» en cada deuda: IBAN con «Copiar».</li>
<li>Recordar nombres («Automercado → comida»), local.</li>
<li>Pegar tu lista de deudas desde Excel, Notas o WhatsApp.</li>
<li>Atajos del ícono en Android («Ya pagué», «Pegar aviso»).</li>
</ol>
<p><b>No traer:</b> conectar bancos, IA, Siri y widgets (imposible en PWA), suscripciones, inversiones, crédito, varias monedas (propuesta aparte).</p>

<h3>Idiomas</h3>
<p>finerd pasó a 29 idiomas el 3 de octubre y no se sabe cómo. Homecoming puede ir a más en el mismo archivo (+16 KB por idioma), pero antes hay que limpiar unos 20 lugares que asumen solo español e inglés: semanas el tercero, días los siguientes (orden de magnitud, sin plan contra el código).</p>
<p>Ahora no se construye nada: solo convenciones para el código nuevo y una decisión, que un respaldo con otro idioma no se rechace entero.</p>

<h3>¿Está al nivel?</h3>
<ol>
<li>Ninguna de las 26 apps tiene arte tico, y las cinco cosas juntas (horas, plan de salida, voseo, sin cuenta, arte) no están en ninguna. De Tabs y Desdeuda solo hay capturas de venta.</li>
<li><b>A la par</b> en jerarquía, contraste, claro/oscuro y primer uso; <b>por encima</b> en acción visible, ✓ con palabra, arte y tono tico.</li>
<li><b>Por debajo</b> en lo medido: 2 a 6 veces más palabras por pantalla que finerd, pulido, y probablemente el texto grande del iPhone.</li>
<li>Tabs (tica; vosea en su ficha de Play y tutea dentro; colones; sin cuenta) y Desdeuda (bola de nieve y avalancha, sin cuenta) son la competencia cercana y muestran el avance por deuda; ninguna de las 26 lo hace: patrón para traer.</li>
</ol>
{F["tabs"]}

<h3>Tres direcciones de interfaz</h3>
<p class="sub">Maquetas en copia: nada va a tu enlace.</p>
{F["par1"]}
{F["par2"]}
{F["e1"]}
{F["e2"]}
{F["e3"]}
{F["e3d"]}
{F["e2d"]}
<p><b>Recomendación (criterio, no dato):</b> E1 como base, devolviéndole a Hoy lo que quita; E3 solo con todo el mes pagado; E2 como referencia. Las horas como la cifra grande de Hoy ya lo decidiste (6l D2-A). Probar con 5 personas.</p>
</section>

<section id="comparar">
<p class="eyebrow">Imágenes</p>
<h2>Para comparar</h2>
<p>Capturas de venta de las tiendas y de las maquetas, para mirar una al lado de otra.</p>
<h3>Nuestras maquetas</h3>
<div class="grid2">
{C["hd"]}
{C["hn"]}
</div>
<h3>Apps de deudas</h3>
<div class="grid2">
{C["tabs"]}
{C["des"]}
</div>
<h3>Bancos ticos</h3>
<div class="grid2">
{C["bac"]}
{C["bcr"]}
</div>
<h3>Latinoamérica</h3>
<div class="grid2">
{C["nu"]}
{C["yape"]}
</div>
<h3>finerd</h3>
<div class="grid2">
{C["fin"]}
</div>
</section>

<section id="pido">
<p class="eyebrow">Te toca a vos</p>
<h2>Lo que te pido</h2>
<ol class="pido">
<li>Las pruebas de dos minutos de arriba.</li>
<li>Las pruebas 1, 2 y 4 de <code>A-pagos-solos.md</code> §6 (3 minutos, con captura): la 2 decide solo si «Pegar» funciona en iPhone (opción a); la prueba del correo decide el camino 2.</li>
<li>Capturas de tu automatización de finerd.</li>
<li>Las 8 preguntas de interfaz, una por imagen en «¿Está al nivel?» y «Tres direcciones».</li>
<li>La decisión a, b o c: qué puede ver el servidor.</li>
<li>Confirmar la nota de modelos: el grande dirige (decide, da los briefs, lee el diff, hace la revisión final) y el rápido ejecuta (escribe, edita, verifica). La revisión independiente la hace otro modelo que el autor.</li>
<li>Decidir si se borra <code>docs/respaldo-auto/8abb48eb/</code> (copias del hook de respaldo).</li>
<li>Opcional: cinco capturas o grabaciones de 10 s de apps que ya tenés (lista en <code>vanguardia/SINTESIS-vanguardia.md</code> §6).</li>
</ol>
</section>

<section id="largo">
<p class="eyebrow">Archivos</p>
<h2>Dónde está lo largo</h2>
<p>En el repo Homecoming, rama <code>claude/investigacion-finerd</code>, carpeta:</p>
<p class="ruta"><code>docs/investigacion/2026-10-05/finerd/</code></p>
<p><code>LEEME.md</code> dice qué hay: informes, escépticos, cinco pasadas del revisor y 128 imágenes (todas ≤ 400 KB y dentro de los informes). Lo largo está en <code>SINTESIS.md</code>.</p>
</section>

<section id="como">
<p class="eyebrow">Dudas y sesgos</p>
<h2>Cómo llegué aquí</h2>
<p><b>Supuse</b> que te importa más A, que querías una recomendación con dudas y que 6j pesaba más para vos que los cero toques; era al revés. Ahora supongo tu criterio: fruto seguro y una sola configuración.</p>
<p><b>Pesé más</b> lo medido y la fuente primaria que el buscador; la ley tica y la guía de Apple (el POST existe) que las muestras de SMS, que no hay; y a escépticos y revisor.</p>
<p><b>Dudo</b> del camino de iPhone (una sola fuente, sin prueba), de qué entrega el disparador «Correo», de si corre sin preguntar con el POST, de qué bancos avisan por correo cada pago de deuda y de las horas de las maquetas. Hasta que abriste los hosts no vi pantallas de 22 de las 26 apps ni de Tabs; las capturas de venta que vi después cambian detalles, no el veredicto.</p>
<p><b>Sesgos:</b> fuentes en inglés y de EE. UU./Europa; gusto por «menos es más», que empuja a E1; ganas de quedar bien con el producto; cautela con la privacidad, que me hizo cerrar una puerta que era tuya; preferencia por lo verificable en documentos, que favorece el correo sobre el SMS, aunque el SMS pueda ser más común entre la gente a la que va la app.</p>
</section>

</main>
</div>

<div id="visor" hidden role="dialog" aria-modal="true" aria-label="Imagen ampliada">
<button id="visor-cerrar" type="button">Cerrar</button>
</div>

<script>
{JS}
</script>
'''
open("finerd-y-homecoming.html","w",encoding="utf-8").write(HTML)
print("bytes",len(HTML.encode()))
