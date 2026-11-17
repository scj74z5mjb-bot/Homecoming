// nombra.cjs · spec 6v8.29 (fila 39), copiado de la maqueta de Diseño (nombra.js) · qué nombra cada frase del recorrido. La tabla va por el TEXTO que se ve en la tarjeta (español), no por la clave del paso:
// un texto que no esté aquí hace fallar la prueba («frase sin aprobar ni listar»). Escrita a mano desde el diccionario de la app
// (idx-v8m-leer.html, líneas 2762–2899) y desde la lista «TEXTO SIN APROBAR» de DECISIONES.md; no se arma leyendo la capa.
// Cada frase: lo que tiene que quedar dentro del marco (90 % o más) y sin tapar. sel = selector; fn = función (texto) que devuelve nodos.
const pago = { n: 'el botón «Ya pagué»', sel: '#view .focus-card [data-action=pay]' };
const fila = (n, re) => ({ n, fn: `() => [...document.querySelectorAll('#payOrder .row-btn')].filter(b => ${re}.test(b.textContent))` });
const llega = { n: 'la fila «Te llega al mes»', fn: `() => [...document.querySelectorAll('#payOrder .row-btn')].slice(0, 1)` };
const sale = { n: 'una fila de lo que sale', fn: `() => [...document.querySelectorAll('#payOrder .row-btn')].slice(1)` };
const queda = { n: '«Lo que te queda» (la fila o la cifra de la franja)', fn: `() => [document.getElementById('mnTot'), document.querySelector('#view .cr-franja .big'), document.querySelector('#view .cr-franja .fr-body')]` };
const anotar = { n: '«Anotar» en la barra', sel: '#nav [data-lg-anotar]' };
const paradas = { n: 'dos paradas del camino', fn: `() => { const f = [...document.querySelectorAll('#view .rc-ruta .sw-row, #view .rc-ruta .row-btn, #planOrder li')]; return f.slice(1, 2); }` };
const NOMBRA = {
  // Hoy
  'Lo que debés, dividido entre lo que ganás por hora. Cada pago trae horas de vuelta a casa.': [{ n: 'tus horas', sel: '#hoursCard' }],
  'La app no ve tu banco. Así baja tu deuda aquí.': [pago],
  'Es un cálculo: lo que te queda hasta tu día de pago.': [{ n: '«Hasta tu día de pago»', sel: '#untilCard' }],
  'Anotá lo básico y te decimos cuánto te queda hasta tu día de pago.': [{ n: '«Hasta tu día de pago»', sel: '#untilCard' }],
  'Abajo están las 4 pantallas. En «Deudas» ves a cuál le toca primero y cuándo terminás.': [{ n: '«Deudas» en la barra', sel: '.tabs [data-tab=debts]' }],
  // Deudas
  'Cuánto pagás al mes, si seguís así.': [{ n: 'el monto al mes', sel: '#planHead .big' }],
  'Todas reciben sus pagos. Cuando una se termina, va a la siguiente.': [{ n: 'la primera deuda del camino', fn: `() => [...document.querySelectorAll('#view .rc-ruta .row-btn, #planOrder li')].slice(0, 1)` }, { n: 'la deuda que sigue', fn: `() => [...document.querySelectorAll('#view .rc-ruta .row-btn, #planOrder li')].slice(1, 2)` }],
  'Mirá qué pasa si te entra más o tenés un gasto sorpresa. No se guarda nada.': [{ n: '«¿Y si…?»', sel: '#view [data-action=whatif]' }],
  'En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada.': [{ n: 'la primera fila de la lista', fn: `() => [...document.querySelectorAll('#view #dList .sw-row')].slice(0, 1)` }],
  // Tu plata
  'Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día. Tu ahorro de emergencia está en Progreso.': [{ n: 'la cifra «Lo que te queda»', sel: '#view .cr-franja .big' }, { n: '«Por día»', fn: `() => [...document.querySelectorAll('#view *')].filter(e => !e.children.length && /^por d[ií]a$/i.test(e.textContent.trim()))` }],
  'Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso.': [{ n: 'la cifra «Lo que te queda»', sel: '#view .cr-franja .big' }],
  'Anotá lo básico y te decimos cuánto te queda del mes y por día. Tu ahorro de emergencia está en Progreso.': [{ n: '«Anotar lo básico» de la franja', sel: '#view .cr-franja .fr-body' }],
  'Lo que te llega, menos lo que sale, es lo que te queda.': [llega, sale, queda],
  'Lo que te llega, menos lo que sale, es lo que te queda. El ✓ aparece solo cuando anotás el pago o lo que apartaste.': [llega, sale, queda],
  // Progreso
  'Las horas que traés de vuelta a casa. Cada logro trae un sticker.': [{ n: 'tus horas a casa', sel: '#jarHero' }],
  'Lo que te cobró el banco este año. Tocá para ver cuánto te ahorrás.': [{ n: 'la tarjeta de intereses', sel: '#intCard' }],
  'Lo que te cobró el banco este año. Tocá para ver más.': [{ n: 'la tarjeta de intereses', sel: '#intCard' }],
  'Tus deudas en el orden de tu plan, y cuándo terminás cada una.': [{ n: 'la primera fila de «Tu lista»', fn: `() => [...document.querySelectorAll('#tuLista li, #tuLista .row-btn, #tuLista .tl-row, #tuLista > * > *')].slice(0, 1)` }],
  'Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico.': [{ n: '«Agregué»', sel: '#view [data-action=fund][data-k=add]' }, { n: '«Usé»', sel: '#view [data-action=fund][data-k=use]' }, { n: 'las marcas de 1, 2 y 3 meses', sel: '#view .fundmarks' }],
  'Cuando metás o saqués plata del ahorro, anotalo aquí.': [{ n: '«Agregué»', sel: '#view [data-action=fund][data-k=add]' }, { n: '«Usé»', sel: '#view [data-action=fund][data-k=use]' }],
  'Tocá para abrir tu álbum y ver cómo se gana cada sticker.': [{ n: 'la entrada al álbum', sel: '#stkCard' }],
  // PRO (como está hoy)
  'Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.': [{ n: 'dos cajitas de grupo', fn: `() => [...document.querySelectorAll('#view #bgCard .cajita')].slice(1, 2)` }],
  'Tocá el grupo y escribí cuánto gastaste. Se resta solo.': [{ n: 'la cajita de un grupo', fn: `() => [document.querySelector('#view #bgC_comida') || document.querySelector('#view #bgCard .cajita')]` }],
  'Acá decidís cuánto va a cada grupo y de qué color.': [{ n: '«Cambiar montos»', sel: '#view #bgEdit' }],
  'Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.': [{ n: '«Pegar lo del banco»', sel: '#view .pf-paste' }],
  // ---- las cinco frases de la fila 39 (aprobadas por Wil el 16 nov, 23:08:07Z, «Como están»)
  'Lo que pagás, ahorrás o gastás se anota aquí.': [anotar],
  'Lo que pagás o ahorrás se anota aquí.': [anotar],
  'Lo que te llega y lo que sale cada mes.': [llega, sale],
  'Lo que te llega y lo que sale cada mes. El ✓ aparece solo cuando anotás el pago o lo que apartaste.': [llega, sale],
  'Tus grupos están en «Lo básico». Tocá para verlos y anotar un gasto.': [fila('la fila «Lo básico»', '/Lo básico/')],
};
// los títulos que se pueden ver (texto en español)
const TITULOS = ['Tu deuda, en horas de trabajo', 'Cuando pagués, tocá aquí', 'Hasta tu día de pago', 'Tu plan está en Deudas', 'Tu plan', 'A cuál le toca primero', 'Probá sin miedo', 'Atajo para «Ya pagué»',
  'Lo que te queda', 'Tu mes', 'Tus horas', 'Tus intereses', 'Tu lista', 'Tu ahorro de emergencia', 'Tu álbum', 'Tus grupos', 'Anotá un gasto', 'Cambiá los montos', 'Pegá lo del banco', 'Anotar'];
module.exports = { NOMBRA, TITULOS };
