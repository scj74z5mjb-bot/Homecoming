import json
S='/tmp/claude-0/-home-user-Homecoming/d7661289-e152-5d91-9226-3bc64a410271/scratchpad/pagina'
inv=json.load(open(f'{S}/inv.json'))
DATA=json.dumps(inv,ensure_ascii=False)
html=r'''<title>Hojas y pantallas de Homecoming</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap">
<style>
/* Página de decisión de Homecoming: columna de lectura, cajitas como en la app, fotos de iPhone en fila. Paleta de la interfaz de la app. */
:root{
  --tinta:#252B3A; --indigo:#304DB5; --celeste:#DBE5F1; --albaricoque:#F1B38C; --papel:#F6F1E7; --tarjeta:#FBF8F2;
  --texto:var(--tinta); --suave:#5B6275; --raya:#E3DCCF; --fondo:var(--papel); --caja:var(--tarjeta); --acento:var(--indigo); --marca:var(--celeste);
  --ok:#2E7D5B; --ojo:#A2541E;
  --serif:"Source Serif 4",Georgia,"Times New Roman",serif; --sans:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;--texto:#ECEEF4;--suave:#A9AFBF;--raya:#343B4D;--fondo:#161A24;--caja:#1F2432;--acento:#9DB2FF;--marca:#2A3550;--ok:#6CC59A;--ojo:#F1B38C}}
:root[data-theme="dark"]{color-scheme:dark;--texto:#ECEEF4;--suave:#A9AFBF;--raya:#343B4D;--fondo:#161A24;--caja:#1F2432;--acento:#9DB2FF;--marca:#2A3550;--ok:#6CC59A;--ojo:#F1B38C}
*{box-sizing:border-box}
body{background:var(--fondo);color:var(--texto);font:16px/1.55 var(--sans);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px}
main{max-width:980px;margin:0 auto;display:grid;gap:44px}
h1,h2,h3{font-family:var(--serif);text-wrap:balance;margin:0;line-height:1.2}
h1{font-size:2.1rem}h2{font-size:1.5rem}h3{font-size:1.1rem}
p{margin:0;max-width:66ch}
.eyebrow{font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);font-weight:600}
section{display:grid;gap:16px}
.lead{font-size:1.06rem}
.cajitas{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.cajita{background:var(--caja);border:1px solid var(--raya);border-radius:16px;padding:14px 16px;display:grid;gap:4px;align-content:start}
.cajita .num{font-size:1.45rem;font-weight:700;font-variant-numeric:tabular-nums}
.cajita .sub{color:var(--suave);font-size:.92rem}
.cajita.rec{border:2px solid var(--acento)}
.pill{display:inline-block;font-size:.75rem;font-weight:700;padding:2px 9px;border-radius:999px;background:var(--marca);color:var(--acento);justify-self:start}
ul.p{margin:0;padding-left:1.2em;display:grid;gap:6px;max-width:66ch}
.fotos{display:flex;gap:14px;overflow-x:auto;padding-bottom:8px}
figure{margin:0;flex:0 0 auto;display:grid;gap:6px;width:250px}
figure img{width:100%;border-radius:18px;border:1px solid var(--raya);display:block}
figcaption{font-size:.85rem;color:var(--suave)}
figcaption b{color:var(--texto)}
.preg{background:var(--caja);border:1px solid var(--raya);border-radius:18px;padding:18px;display:grid;gap:12px}
.ops{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.op{border:1px solid var(--raya);border-radius:14px;padding:12px 14px;display:grid;gap:4px}
.op.rec{border:2px solid var(--acento)}
.op b{font-size:1rem}
.op span{color:var(--suave);font-size:.92rem}
.filtros{display:flex;gap:8px;flex-wrap:wrap}
.filtros button{font:600 .9rem var(--sans);border:1px solid var(--raya);background:var(--caja);color:var(--texto);border-radius:999px;padding:8px 14px;cursor:pointer}
.filtros button[aria-pressed="true"]{background:var(--acento);color:var(--fondo);border-color:var(--acento)}
.filtros button:focus-visible,summary:focus-visible{outline:2px solid var(--acento);outline-offset:2px}
.inv{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;align-items:start}
.it{background:var(--caja);border:1px solid var(--raya);border-radius:16px;padding:10px;display:grid;gap:6px;align-content:start}
.it img{width:100%;border-radius:12px;border:1px solid var(--raya)}
.it .t{font-weight:700;font-size:.95rem}
.it .d{font-size:.8rem;color:var(--suave)}
.tag{font-size:.75rem;font-weight:700;border-radius:8px;padding:2px 7px;justify-self:start}
.tag.no{background:color-mix(in srgb,var(--ojo) 18%,transparent);color:var(--ojo)}
.tag.si{background:color-mix(in srgb,var(--ok) 18%,transparent);color:var(--ok)}
.tag.dest{background:var(--marca);color:var(--acento)}
.vacio{width:100%;aspect-ratio:330/360;border-radius:12px;border:1px dashed var(--raya);display:grid;place-items:center;color:var(--suave);font-size:.85rem;text-align:center;padding:10px}
table{border-collapse:collapse;font-size:.92rem;min-width:560px}
.tw{overflow-x:auto}
td,th{border-bottom:1px solid var(--raya);padding:8px 10px;text-align:left;vertical-align:top}
th{font-size:.8rem;color:var(--suave)}
td.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
details{background:var(--caja);border:1px solid var(--raya);border-radius:14px;padding:12px 16px}
summary{cursor:pointer;font-weight:700}
.chat{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--marca);border-radius:10px;padding:10px 14px;font-size:1rem;justify-self:start}
@media (max-width:420px){figure{width:200px}h1{font-size:1.7rem}}
</style>
<main>
<header style="display:grid;gap:10px">
  <span class="eyebrow">Homecoming · v7.80.1 en beta-prueba · 29 oct 2026</span>
  <h1>Hojas y pantallas de Homecoming</h1>
  <p class="lead">Revisé todo lo que la app abre encima de una pestaña. La lista no sale de recorrer la app: sale del código. Son 45 hojas, 13 confirmaciones, 5 pestañas y 5 pasos de Armá tu plan, cada uno con su foto a 440.</p>
</header>

<section>
  <h2>Lo que muestra tu grabación</h2>
  <div class="cajitas">
    <div class="cajita"><span class="eyebrow">El cierre</span><span class="num">No sale</span><span class="sub">El pedazo de 18,7 s termina con la hoja abierta.</span></div>
    <div class="cajita"><span class="eyebrow">El total y «Guardar»</span><span class="num">Tapados</span><span class="sub">Quedan detrás del teclado. Subís la hoja y rebota sola (7,2 a 8,7 s).</span></div>
    <div class="cajita"><span class="eyebrow">El título</span><span class="num">No se ve</span><span class="sub">Mientras escribís, no sabés en qué pantalla estás.</span></div>
    <div class="cajita"><span class="eyebrow">Nombre y monto</span><span class="num">Iguales</span><span class="sub">Cada grupo tiene dos cajas que se ven idénticas.</span></div>
  </div>
  <p><b>Causa probable del cierre:</b> la hoja se cierra si el dedo baja más de 90 px cuando la hoja está arriba del todo. Con el teclado abierto, iOS corre la pantalla entera y no la hoja. Por eso, para el código la hoja siempre está «arriba», y bajar para ver Casa la cierra. App llegó a la misma causa leyendo el código por su lado. <b>No lo comprobé en un iPhone.</b></p>
</section>

<section>
  <h2>La regla que propongo</h2>
  <div class="cajitas">
    <div class="cajita rec"><span class="eyebrow">Pantalla completa, con «‹ Atrás»</span><span class="num">13 hojas</span><span class="sub">Las que piden escribir más de un dato, las largas (más del 60 % de la pantalla) o las listas que crecen. Se sale con «‹ Atrás» o deslizando desde el borde, como en Ajustes hoy.</span></div>
    <div class="cajita"><span class="eyebrow">Hoja corta, de abajo</span><span class="num">26 hojas</span><span class="sub">Las que solo se leen, o se contestan con un toque o un solo número. Si escribiste algo, ya no se cierran al bajar el dedo.</span></div>
    <div class="cajita"><span class="eyebrow">No cambian</span><span class="num">6</span><span class="sub">Ajustes ya es pantalla completa. Las 5 del respaldo están apagadas en la beta.</span></div>
  </div>
  <div class="fotos">
    <figure><img src="img/m-1-ahora-hoja-grupos-light.jpg" alt="Hoy: hoja «Cuánto va a cada grupo»"><figcaption><b>Hoy.</b> Hoja que se cierra al bajar.</figcaption></figure>
    <figure><img src="img/m-1-nuevo-pantalla-grupos-light.jpg" alt="Propuesta: pantalla completa «Cuánto va a cada grupo»"><figcaption><b>Propuesta.</b> Pantalla completa con «‹ Atrás». Bajar solo baja.</figcaption></figure>
    <figure><img src="img/m-2-ahora-hoja-comida-light.jpg" alt="Hoy: hoja de Comida"><figcaption><b>Hoy.</b> Comida, hoja de abajo.</figcaption></figure>
    <figure><img src="img/m-2-nuevo-pantalla-comida-light.jpg" alt="Propuesta: Comida en pantalla completa"><figcaption><b>Así se vería en pantalla completa.</b> Con la regla, Comida queda como hoja corta porque pide un solo número.</figcaption></figure>
  </div>
  <p>Las fotos son maquetas hechas sobre la app real (v7.80.1) en Chromium a 440×956. Hay versión de noche en la carpeta. No comprobado en el iPhone.</p>
</section>

<section>
  <h2>El tour del PRO</h2>
  <p>Así entraría la persona: ve «Lo que trae el PRO», toca «Activar el PRO», reparte lo básico en «Cuánto va a cada grupo» y, al guardar, sale un tour de 3 pasos en Tu plata. Ese tour usa el mismo motor y el mismo diseño de los tours que ya tiene la app.</p>
  <div class="fotos">
    <figure><img src="img/m-0-ahora-hoja-pro-light.jpg" alt="Hoy: hoja Presupuesto PRO"><figcaption><b>Hoy.</b> Una frase y el precio.</figcaption></figure>
    <figure><img src="img/m-0-nuevo-lo-que-trae-light.jpg" alt="Propuesta: Lo que trae el PRO"><figcaption><b>1 · Lo que trae el PRO.</b> Tres cajitas.</figcaption></figure>
    <figure><img src="img/m-3-recorrido-1-light.jpg" alt="Tour paso 1"><figcaption><b>2 · Tour 1 de 3.</b> Tu presupuesto.</figcaption></figure>
    <figure><img src="img/m-3-recorrido-2-light.jpg" alt="Tour paso 2"><figcaption><b>3 · Tour 2 de 3.</b> Anotá un gasto. La cajita late como en el tour de Hoy.</figcaption></figure>
    <figure><img src="img/m-3-recorrido-3-light.jpg" alt="Tour paso 3"><figcaption><b>4 · Tour 3 de 3.</b> Cambiá los montos.</figcaption></figure>
    <figure><img src="img/m-3-recorrido-1-dark.jpg" alt="Tour paso 1 de noche"><figcaption><b>De noche.</b> Paso 1.</figcaption></figure>
  </div>
  <div class="tw"><table>
    <thead><tr><th>Dónde</th><th>Texto nuevo (español)</th><th>Propuesta en inglés</th></tr></thead>
    <tbody>
      <tr><td>Título</td><td>Lo que trae el PRO</td><td>What PRO adds</td></tr>
      <tr><td>Cajita 1</td><td>Tu presupuesto · 5 grupos · Casa, Comida, Pasajes, Familia y Gustitos</td><td>Your budget · 5 groups · Home, Food, Bus fares, Family and Little treats</td></tr>
      <tr><td>Cajita 2</td><td>Anotar un gasto · Por grupo · Tocás el grupo y escribís cuánto</td><td>Log a purchase · By group · Tap the group and type how much</td></tr>
      <tr><td>Cajita 3</td><td>Lo que te queda · Hasta el 24 · En cada grupo, hasta tu día de pago</td><td>What you have left · Until the 24th · In each group, until payday</td></tr>
      <tr><td>Tour 1</td><td>Tu presupuesto. Cada cajita es un grupo. El número es lo que te queda hasta tu día de pago.</td><td>Your budget. Each box is a group. The number is what you have left until payday.</td></tr>
      <tr><td>Tour 2</td><td>Anotá un gasto. Tocá el grupo y escribí cuánto gastaste. Se resta solo.</td><td>Log a purchase. Tap the group and type what you spent. It comes off on its own.</td></tr>
      <tr><td>Tour 3</td><td>Cambiá los montos. Acá decidís cuánto va a cada grupo y de qué color.</td><td>Change the amounts. Here you choose how much goes to each group and its color.</td></tr>
    </tbody></table></div>
  <p>«Hasta el 24» sale de tu día de pago. Los nombres en inglés salen de los que ya tiene la app, acortados como en español. Si «Pegar lo del banco» se queda en la beta, el tour lleva un cuarto paso para explicarlo. Ver otra vez: «Ver el recorrido otra vez» en Ajustes › Más, igual que los otros tours.</p>
</section>

<section>
  <h2>Tres caminos</h2>
  <div class="cajitas">
    <div class="cajita"><span class="eyebrow">A · Arreglo chico</span><span class="num">2–3 días</span><span class="sub">Las hojas no se cierran si escribiste algo. El total queda encima del teclado. Entra el tour del PRO y se decide «Pegar». Ninguna hoja cambia de forma, y lo de «dónde está cada cosa» queda igual.</span></div>
    <div class="cajita rec"><span class="pill">Recomendado</span><span class="eyebrow">B · Regla hoja o pantalla</span><span class="num">5–6 días</span><span class="sub">Todo lo de A. Además, 13 hojas pasan a pantalla completa y se rehacen en cajitas las que están sin ellas (ver inventario).</span></div>
    <div class="cajita"><span class="eyebrow">C · Toda la app de nuevo</span><span class="num">10–15 días</span><span class="sub">Las 39 hojas de la beta pasan a pantallas, las pestañas se reordenan y todo lleva maquetas nuevas que vos aprobás. Tu plata con el PRO mide 3,4 pantallas y tiene 27 botones. Reordenarla sería parte de C.</span></div>
  </div>
  <div class="tw"><table>
    <thead><tr><th>Trabajo de B</th><th>Días</th></tr></thead>
    <tbody>
      <tr><td>Pantalla completa para cualquier hoja, con «‹ Atrás» y el gesto (sale de lo que ya hace Ajustes)</td><td class="n">1</td></tr>
      <tr><td>Pasar las 13 hojas y ajustar sus pruebas</td><td class="n">1,5</td></tr>
      <tr><td>Que las hojas cortas no se cierren con algo escrito</td><td class="n">0,5</td></tr>
      <tr><td>Total encima del teclado (elegiste A; necesita probarse en iPhone)</td><td class="n">0,5</td></tr>
      <tr><td>«Lo que trae el PRO» y el tour de 3 pasos</td><td class="n">1</td></tr>
      <tr><td>Cajitas en las hojas que no las tienen (Diseño maqueta, App construye)</td><td class="n">1–2</td></tr>
      <tr><td>Revisión y tus pruebas en el iPhone</td><td class="n">1</td></tr>
      <tr><td><b>Total, con Diseño y App en paralelo</b></td><td class="n"><b>5–6</b></td></tr>
    </tbody></table></div>
  <p><b>Los días son un cálculo mío.</b> Salen de leer el código: cuántas hojas, pruebas y frases toca cada cambio. No los medí contra versiones anteriores y App todavía no los confirmó. Con B, si la beta iba para la primera semana de noviembre, pasa a la segunda.</p>
</section>

<section>
  <h2>Tus 3 decisiones</h2>
  <p>Contestá en el chat con números y letras. Si elegís todas las recomendadas, es esto:</p>
  <p>El total de «Cuánto va a cada grupo» ya lo decidiste en el hilo de App: <b>A, encima del teclado</b>. Vale también en la pantalla completa.</p>
  <span class="chat">1B 2A 3A</span>
  <div class="preg"><h3>1 · ¿Qué camino tomamos?</h3><div class="ops">
    <div class="op"><b>A · Arreglo chico</b><span>2–3 días. Las hojas siguen iguales, pero ya no se cierran con algo escrito.</span></div>
    <div class="op rec"><b>B · Regla hoja o pantalla (recomendada)</b><span>5–6 días. 13 pantallas completas, cajitas donde faltan y el tour del PRO.</span></div>
    <div class="op"><b>C · Toda la app de nuevo</b><span>10–15 días y varias rondas de maquetas con vos.</span></div>
  </div></div>
  <div class="preg"><h3>2 · «Pegar lo del banco»: ¿se queda en la beta?</h3><div class="ops">
    <div class="op rec"><b>A · Sale de la beta (recomendada)</b><span>Se esconde el botón y el código queda guardado. Es lo que dijiste el 28 oct: «si no está terminado, se quita».</span></div>
    <div class="op"><b>B · Se arregla y se explica</b><span>App lo arregla en 1–2 h y el tour suma un paso. Pero nunca se probó con avisos reales de BAC, BN, BCR o Popular. Para eso necesitamos avisos tuyos de verdad.</span></div>
  </div><p>Hoy la hoja dice: «Mantené apretado el cuadro y tocá Pegar». No dice que primero hay que copiar el mensaje que te manda el banco cuando pagás con tarjeta. Por eso no se entiende.</p></div>
  <div class="preg"><h3>3 · ¿Aprobás «Lo que trae el PRO» y el tour con esos textos?</h3><div class="ops">
    <div class="op rec"><b>A · Sí, con esos textos (recomendada)</b><span>App los escribe primero en el spec, en español y en inglés.</span></div>
    <div class="op"><b>B · Cambiar textos</b><span>Decime cuáles y los cambio.</span></div>
  </div></div>
</section>

<section>
  <h2>Inventario: las 45 hojas del código</h2>
  <p>Cada hoja con su foto (de día; las de noche están en la carpeta), dónde se abre, si tiene cajitas y a dónde iría con la regla. La lista sale del código. Un script falla si alguna hoja del código no tiene foto y veredicto. Lo vi fallar cuando le quité «Qué podés mover».</p>
  <div class="filtros" role="group" aria-label="Filtrar el inventario">
    <button id="fTodas" aria-pressed="true" data-f="todas">Todas</button>
    <button id="fPant" aria-pressed="false" data-f="pantalla">Pasan a pantalla</button>
    <button id="fSin" aria-pressed="false" data-f="sin">Sin cajitas, en la beta</button>
    <button id="fCortas" aria-pressed="false" data-f="corta">Siguen como hoja</button>
  </div>
  <p id="cuenta" class="eyebrow"></p>
  <div class="inv" id="inv"></div>
  <details><summary>Lo que el veredicto automático mide y lo que no</summary>
    <ul class="p" style="margin-top:10px">
      <li>Cuenta las cajitas, las filas, las palabras sueltas y los campos de cada hoja. El veredicto sale de ahí. En cuatro hojas lo corregí mirando la foto: «Pagos de este mes», «Un gasto», el álbum y un sticker.</li>
      <li>«Sin cajitas» no siempre quiere decir que está mal. Una hoja con un solo campo, como «Agregué a mi ahorro», no tiene datos para poner en cajitas. Las que sí hay que rehacer son las que tienen datos o mucho texto en frases. Por ejemplo: Por día, Qué podés mover, Instalar, ¿Cuál me conviene?, Lo básico, Pagos de este mes, Deuda por deuda, Historial y Más.</li>
      <li>Hay hojas que cambian según cómo las abrís. Fotografié una versión de cada una: ¿Y si…? tiene 4, un dato de Ajustes tiene 8 y Agregué/Usé tiene 2. Las demás versiones no tienen foto todavía.</li>
    </ul></details>
</section>

<section>
  <h2>La galería de estados (salvaguarda 4)</h2>
  <p>El script de este inventario se vuelve la galería. Va así:</p>
  <ul class="p">
    <li>App lo corre antes de cada subida a beta-prueba. Saca cada hoja y cada pantalla en sus estados: normal, vacío, «No alcanza», con el PRO, con compras a cuotas y con una deuda pagada. Todo a 440, de día y de noche.</li>
    <li>Falla si el código tiene una hoja sin foto, o si un estado no abre.</li>
    <li>Las fotos quedan en una página con filtros como la de arriba. Vos la mirás antes de probar en el iPhone, y el revisor también.</li>
    <li>Costo: medio día de App. Va dentro del día de «Revisión» del camino B.</li>
  </ul>
</section>

<section>
  <h2>Lo que no cubrí</h2>
  <ul class="p">
    <li>La bienvenida y los pasos de Armá tu plan: tienen foto en la carpeta, pero no les di veredicto de cajitas.</li>
    <li>Las 13 confirmaciones: fotografié una sola. Todas usan el mismo diseño.</li>
    <li>Las versiones de una misma hoja (ver arriba) y la bienvenida con el respaldo.</li>
    <li>Nada de esto se comprobó en un iPhone. El teclado de iOS no se puede imitar en Chromium.</li>
  </ul>
</section>

<section>
  <h2>Cómo llegué aquí</h2>
  <ul class="p">
    <li>Supuse que el problema de fondo es perder lo escrito y no saber dónde están las cosas, y no que las hojas en sí estén mal. Por eso B cambia solo las 13 hojas donde se escribe o que son largas, y no toda la app. Si querés que todo sea pantalla, eso es C.</li>
    <li>La regla del 60 % y la de «más de un campo» las elegí yo. Con otro corte cambian 2 o 3 hojas de lado.</li>
    <li>Los días son el cálculo menos seguro de esta página.</li>
    <li>Revisé el diseño contra la guía de interacción que usamos: los gestos siempre con un botón visible al lado, y nada que se pierda sin aviso. Esa guía viene sobre todo de Apple y de autores de EE. UU. Para cómo usa el teléfono la gente en Costa Rica, todavía falta probar con 5 personas.</li>
  </ul>
</section>
</main>
<script>
const INV=__DATA__;
const lab={'pantalla completa':'Pasa a pantalla completa','hoja corta':'Sigue como hoja','apagada en la beta':'Apagada en la beta','ya es pantalla':'Ya es pantalla'};
function card(x){const img=x.img?`<img src="img/${x.img}" alt="${x.t}" loading="lazy">`:`<div class="vacio">${x.nota||'Sin foto'}</div>`;
 const cj=x.cj==='sí'?'<span class="tag si">Con cajitas</span>':x.cj==='no'?'<span class="tag no">Sin cajitas</span>':'';
 return `<div class="it">${img}<span class="t">${x.t}</span><span class="d">${x.donde}</span>${cj}<span class="tag dest">${lab[x.dest]||x.dest}</span><span class="d">${x.v}${x.why?' · '+x.why:''}</span></div>`;}
function pinta(f){const L=INV.filter(x=>f==='todas'||(f==='pantalla'&&x.dest==='pantalla completa')||(f==='corta'&&x.dest==='hoja corta')||(f==='sin'&&x.cj==='no'&&(x.dest==='pantalla completa'||x.dest==='hoja corta')));
 document.getElementById('inv').innerHTML=L.map(card).join('');document.getElementById('cuenta').textContent=L.length+' de '+INV.length+' hojas';
 document.querySelectorAll('.filtros button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.f===f)));}
document.querySelectorAll('.filtros button').forEach(b=>b.addEventListener('click',()=>pinta(b.dataset.f)));
pinta('todas');
</script>
'''
html=html.replace('__DATA__',DATA)
open(f'{S}/hojas-y-pantallas.html','w').write(html)
print(len(html))
