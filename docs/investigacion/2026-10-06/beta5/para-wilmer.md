# Beta: lo que necesito de vos

Los 5 puntos de T7. Detalle: `spec-borrador.md`, `orden.md`.

## 1. En Netlify

Sitio `nacatamal`.

1. **Primero, las 3 pruebas de abajo.**
2. **Branches and deploy contexts › Configure:** Production `main`. Branch deploys, «Let me add individual branches»: `beta` y `beta-prueba`. Deploy Previews: **None**. Save.
3. **Blobs:** ¿`boveda` tiene algo? Sí o no.
4. Captura de **Usage** y de tu plan.
5. ¿Alguien usa `nacatamal.netlify.app` con datos de verdad? Sí o no. (Su respaldo entra en v7.56: probado en Chromium.)
6. Permiso para crear y subir `beta` y `beta-prueba`. `main` no se toca.

Créditos (no comprobado): la beta gasta unos 4 de 300. Si se acaban, se pausa **todo**.

Además: el cuadro 5508 del BCCR, fila «II semestre 2026». Desde aquí no abre.

## 2. Tres pruebas en tu iPhone (5 minutos)

En **https://deploy-preview-1--nacatamal.netlify.app** (no toca tus datos). Sin tocar «Tu respaldo» ni «Ya uso Homecoming en otro teléfono».

1. En Safari, pasá la bienvenida con números inventados. Compartir › Agregar a inicio. Abrí el ícono. **¿Abre con tus números o vacía?**
2. Mandate el enlace por WhatsApp y tocalo. **¿Abre Safari o se queda en WhatsApp?**
3. Captura de cada pantalla al agregar a inicio.

Según Apple (2020), en la 1 abre **vacía**. Si no, tu iOS cambió.

## 3. Lo que voy a hacer, salvo que digás que no

- La beta sale del prototipo (v7.57 en adelante).
- Sin el presupuesto PRO: no está aprobado.
- Guía y encuesta solo en español.
- Sin «Apartá unos ₡X por semana».
- La función elige sola la bóveda; no te pido ninguna variable.
- Antes de abrirla, mirás v7.57 en `beta-prueba--nacatamal.netlify.app`.

## 4. Preguntas

**1. ¿Respaldo automático en la beta?** El spec (6j) lo deja abierto. Lo cambiaría: cargar datos de ejemplo pisa los reales en todos los teléfonos, y faltan los paquetes 3 y 4.
- **A (recomendada):** escondido; queda la copia en archivo.
- B: un teléfono, sin «Conectar otro teléfono».
- C: completo (antes, paquetes y abogado).

**2. «Ya pagué» con el interés del mes.** Un año pagando solo el mínimo de la tarjeta del ejemplo: la app dice ₡0 y al banco se le debe al menos ₡96,000; con el cargo del 1 % por pagar el mínimo, unos ₡159,000. Cálculo nuestro con el folleto de BAC.
- **A (recomendada):** el interés arranca calculado; una línea manda al estado de cuenta.
- B: la app reparte sola.
- C: campo en 0, solo un aviso.

**3. Que no se pierdan los datos.**
- A: una tarjeta en Hoy que pide instalar.
- **B (recomendada):** en iPhone, la bienvenida empieza con «Primero, ponela en tu inicio» (se salta). En Instagram o Facebook: «Primero, abrila en Safari». WhatsApp no se reconoce: ahí sale «¿No ves Compartir?». Después, copia cada 30 días.
- C: encender el respaldo.

Si la prueba 1 dice que los datos pasan, alcanza con A.

**4. «Contanos».**
- **A (recomendada):** fila en Ajustes que abre WhatsApp con el mensaje escrito.
- B: formulario de Netlify; no podés contestar.
- C: notas que se mandan al final.

Con A, una línea técnica va con «·» (versión · pantalla · día/noche): lista, no frase. ¿Va?

**5. ¿A qué número?**
- **A (recomendada):** el de la encuesta.
- B: uno aparte.

**6. La encuesta.**
- **A (recomendada):** recortada, 5 minutos.
- B: completa, 27 preguntas.

**7. Ingreso sin día fijo.** Dijiste que el barbero gana diario: pido lo de un día y cuántos días trabaja.
- **A (recomendada):** enlace en la pregunta del ingreso y en Ajustes.
- B: solo en Ajustes.
- C: A más «cada quincena».

Pido un día flojo, como el «mes flojo»; las fuentes usan lo normal.

**8. Horas del barbero.**
- **A (recomendada):** 173 al mes, como todos.
- B: preguntárselas (si trabaja más de 50 a la semana).

**Al barbero:** ¿Sabés lo de un día o pensás por semana? ¿Pagás local? ¿Cuántas horas a la semana? ¿Pagás la Caja?

## 5. W1–W11: recomiendo la «a» en todas

- W1: todo pagado: Hoy dice el total del recibo.
- W2: sin saldo, «Cambiar» de «Pago a deudas» abre el historial.
- W3: en pantallas bajas el recorrido deja afuera las últimas filas; queda así. Tu teléfono no lo muestra. Chromium a 375×667: `capturas/w3-recorrido-375x667.png`.
- W4: «Es la más pequeña.» también con 2 deudas.
- W5: tasas empatadas: «una de las más caras».
- W6: «Con los pagos de este mes, es la más pequeña.»
- W7: préstamo al 0 % sin intereses (ya está así).
- W8: «Más abajo» no tapa «Todo lo de este mes está pagado». Captura: `capturas/w8-hoy-pagado-320.png`.
- W9: montos de 8 cifras a 320 px: se aceptan.
- W10: el recibo a menos de 360 px queda así. Tu teléfono no lo muestra. Chromium a 320: `capturas/w10-recibo-320.png`.
- W11: gusto, después.

## 6. Fuentes

| Fuente | Tipo | Qué vale |
|---|---|---|
| GET a la vista previa y a producción (6 oct) | Primaria, medida | La función corre en la vista previa; producción no la tiene. Solo `beta` y `beta-prueba` se podrán comprobar así |
| Código de Netlify (`@netlify/types`, funciones) | Primaria | De dónde sale el contexto; los valores en la nube, no comprobados |
| docs.netlify.com | Primaria | No abrió: menús y créditos no comprobados |
| Folleto de tarjeta BAC v9 | Primaria, solo BAC | Interés por días y cargo del 1 %; sobre qué saldo, no comprobado; sin estado de cuenta real |
| Delfino.cr y otros 3 medios (jul 2026) | Secundaria | Tope 36,48 % / 30,11 %; el BCCR no abrió |
| webkit.org/tracking-prevention (abierta hoy) | Primaria, Apple, 2020 | Regla de 7 días; la instalada no cuenta y guarda aparte de Safari. En iOS 26/27: lo dice la prueba 1 |
| YNAB, CFPB | Comercial / oficial EE. UU. | Usan semana normal; no apoyan «floja» |
| INEC, Reglamento 35867-MEIC | Primarias | No abrieron |

## 7. Cómo llegué aquí

- **Supuse:** 5 a 8 personas que conocés, enlace por WhatsApp, Netlify con créditos.
- **Pesé más:** la matemática y no perder datos; después, menos preguntas.
- **Dudas:** tu iOS (Apple es de 2020); el contexto en Netlify; el 1 % de BAC; `wa.me` instalada; Android.
- **Sesgos:** casi todo sale de nuestros documentos; el ingreso variable, de EE. UU.
- **Skills:** ninguno; son para páginas, documentos con conector, hojas y código. Esto es markdown.
- **No comprobado en iPhone, Safari, Android ni en una rama beta real.**
