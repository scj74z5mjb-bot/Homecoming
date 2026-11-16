# Encargo: la primera pantalla de una app, diseñada desde cero

Sos un diseñador de producto con el nivel de los equipos de Apple en interfaz y experiencia de uso. Diseñá la primera pantalla que ve una persona cuando abre esta app por primera vez. No hay estilo previo que seguir: no existe paleta, tipografía ni maqueta que respetar. Todo lo decidís vos.

## La app

- Se llama Homecoming. Es una app de finanzas personales para Costa Rica, en colones (₡), en español de Costa Rica con voseo («entendé», «mirá», «tocá»).
- Es para personas con deudas (tarjetas, préstamos) y sin educación financiera. Muchas llegan con vergüenza o con miedo.
- Qué hace: muestra la deuda en horas de vida (a cuántas horas de trabajo equivale lo que debés), arma un plan para pagarla y enseña el progreso. También lleva un ahorro de emergencia.
- No pide cuenta y no se conecta al banco. Todo queda guardado en el teléfono. Es gratis.

## Qué tiene que lograr esta pantalla

1. Que en cinco segundos se entienda para qué sirve la app y que dé confianza.
2. Que la persona toque «Empezar».
3. Que quien duda pueda probar la app sin dar ningún dato.

## Lo que tiene que estar

- Acción principal: «Empezar».
- Acción secundaria: «Ver con datos de ejemplo».
- Enlace: «Ya uso Homecoming en otro teléfono».
- Arriba: el nombre «homecoming», un botón para cambiar el tema (claro u oscuro) y un botón «English».
- El dato de privacidad: «No necesitás cuenta. Tus datos financieros se quedan con vos.»

Textos que la pantalla tiene hoy. Podés usarlos o proponer otros. Si cambiás uno, anotá el original y el nuevo:

- Título: «Tu ritmo. Tu plan.»
- Bajada: «Entendé tu deuda, planeá según tu vida y mirá tu progreso. Sin juicios, sean como sean tus números.»
- Frase: «Un plan puede cambiar. Tu valor no.»

## Límites de producción

- Es una app web (HTML, CSS y JavaScript) que se instala en el teléfono.
- No hay ilustrador ni fotos. Trabajá con tipografía, color, formas simples, componentes y movimiento. No dibujés ilustraciones con SVG ni con CSS.
- Sin marcas de terceros ni logos de bancos.
- Teléfono principal: 440 × 956 px (iPhone 17 Pro Max). Tiene que funcionar de 320 × 568 a 440 × 956, en claro y en oscuro.
- Accesibilidad: texto con contraste de 4,5:1 o más, zonas de toque de 44 px o más, y respetar «reducir movimiento».
- Fuentes: las del sistema o de Google Fonts. Si mostrás un monto, la fuente tiene que traer el signo ₡.

## Qué entregar (todo en tu carpeta)

1. `opcion.html`: un solo archivo, con su CSS y su JavaScript adentro. El tema se cambia con el atributo `data-theme="light"` o `data-theme="dark"` en `<html>`; sin atributo sigue al sistema. El botón de tema lo cambia.
2. Capturas con Playwright (ya está instalado: `require('playwright')`, `chromium.launch()` sin opciones), con `deviceScaleFactor: 2`: `sin-contexto-440-dia.png`, `sin-contexto-440-noche.png` (440 × 956) y `sin-contexto-320-dia.png` (320 × 568). Miralas antes de entregar y corregí lo que veás mal.
3. `NOTAS.md`, corto: la idea en cinco líneas; por qué creés que funciona para esta persona; qué mediste, con cifras (que nada se salga de la pantalla a 320, 390 y 440; contraste; zonas de toque); las fuentes que consultaste, con su dirección; y los textos que cambiaste.

Una sola propuesta: la mejor que podás hacer. Sin variantes.

## Reglas de trabajo

- Podés buscar en internet (guías de Apple, ejemplos del mercado).
- No leás ningún archivo ni carpeta de esta máquina fuera de tu carpeta. No hay repositorio que mirar. Esto importa: el encargo es un diseño sin contexto previo.
- Tu carpeta está en un disco de red: escribí su ruta con la barra final, no busqués en carpetas de arriba y, después de escribir un archivo, esperá unos diez segundos antes de volver a leerlo.
- Al terminar, devolvé un informe corto: la idea, qué mediste y qué no pudiste comprobar.
