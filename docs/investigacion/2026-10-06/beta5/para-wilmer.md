# Beta: lo que necesito de vos

Sí, los cinco puntos entran. El del barbero va de último, para que él conteste antes.
Todo es propuesta: el spec va primero (`spec-borrador.md`, sección 6l U) y el orden está en `orden.md`.

**Una corrección:** te dije que el servidor del respaldo nunca había corrido en Netlify. Estaba mal. Corre en la vista previa del PR #1 (`deploy-preview-1--nacatamal.netlify.app`, con v7.51) y guarda en el mismo almacén que usaría producción. Lo comprobé hoy.

---

## Qué necesito de vos en Netlify

Tu sitio es `nacatamal`. La beta quedaría en `https://beta--nacatamal.netlify.app` (todavía no existe).

1. Entrá a app.netlify.com y abrí `nacatamal`.
2. Buscá **Branches and deploy contexts › Configure** (está en la configuración del proyecto, en la parte de deploy).
   - **Production branch:** dejá `main`.
   - **Branch deploys:** «Let me add individual branches». Escribí `beta`, después `beta-prueba`, y tocá Save.
   - **Deploy Previews:** **None** (si usás ese enlace, decime antes).
3. **Environment variables › Add a variable.** Nombre: `HC_BOVEDA`. Un valor por contexto:
   - Production: `boveda`
   - Branch deploys: `boveda-beta`
   - Si te deja elegir alcance, que incluya **Functions**.
   - **Si no te deja poner un valor distinto por contexto, no la creés y avisame.**
4. Abrí **Blobs**. ¿Hay un almacén `boveda` con algo adentro? Sí o no.
5. Mandame captura de **Usage** (créditos del mes) y de tu plan.
6. En Build settings, ¿hay algo escrito a mano en «Publish directory» o «Base directory»?
7. ¿Alguien usa hoy `nacatamal.netlify.app` con datos de verdad? Sí o no.
8. Dame permiso para crear y subir las ramas `beta` y `beta-prueba`. `main` no se toca.

Ojo con los créditos (no comprobado: no pude abrir la página de Netlify):
- La beta gasta poco: unos 4 créditos por el tráfico de 8 personas.
- Cada publicación en **producción** cuesta 15. El plan gratis trae 300.
- Si se acaban, Netlify pausa **todo**, también `nacatamal.netlify.app`.

No pude ver los menús. Si no te salen igual, mandame captura.

## Tres pruebas en tu iPhone (5 minutos)

**No las hagás en `nacatamal.netlify.app`:** si la app instalada y Safari comparten datos, una deuda inventada se mezcla con lo tuyo. Hacelas en `beta--nacatamal.netlify.app` cuando te avise que existe (paso 1 de `orden.md`).

1. En Safari, anotá una deuda inventada, agregala a inicio y abrí el ícono. **¿Abre vacía?**
2. Mandate el enlace por WhatsApp y tocalo. **¿Abre Safari o se queda dentro de WhatsApp?**
3. Mandame capturas de los botones para agregar a inicio, tal como salen.

Si abre vacía o no, nadie lo ha comprobado. Estas respuestas deciden la pregunta 5.

---

## Decisiones, en orden de lanzamiento

**1. ¿Qué código va a la beta?**
- **A (recomendada):** el prototipo (v7.57 y lo que sigue).
- B: la rama de trabajo (v7.51).

Por qué: el prototipo tiene todo lo de 6l que aprobaste.

**2. ¿El respaldo automático va en la beta?**
- **A (recomendada):** escondido. Queda la copia en archivo, con recordatorio.
- B: con un teléfono, sin «Conectar otro teléfono».
- C: completo. Antes: paquetes 3 y 4, y el abogado.

Por qué: hay una falla abierta. Con el respaldo encendido, cargar datos de ejemplo pisa los datos reales en todos los teléfonos.

**3. ¿El borrador del presupuesto PRO va en la beta?**
- **A (recomendada):** no.
- B: sí.

Por qué: no está aprobado, y quedaría público en `beta--…/presupuesto.html`.

**4. «Ya pagué» con el interés del mes**
- **A (recomendada):** «Intereses incluidos» arranca con el interés calculado (saldo × tasa ÷ 1200). Una línea dice que es un cálculo y que el estado de cuenta manda.
- B: la app reparte sola y esconde los campos.
- C: el campo sigue en 0 y la app solo avisa.

Por qué: hoy, si alguien paga solo el mínimo de la Tarjeta BAC del ejemplo durante un año, la app la deja en ₡0 y el banco todavía cobra **al menos ₡96,000** (con el cargo del 1 % por pagar el mínimo, unos ₡125,000).
Para que lo sepás: con el banco no va a calzar exacto. Ningún cálculo se comparó con un estado de cuenta real.

**5. Que no se pierdan los datos**
- A: solo una tarjeta en Hoy que pide instalar.
- **B (recomendada):** en el iPhone sin instalar, la bienvenida empieza con «Primero, ponela en tu inicio» (se puede saltar). Dentro de WhatsApp o Instagram dice «Primero, abrila en Safari». Después: tarjeta en Hoy y recordatorio de guardar copia cada 30 días.
- C: encender el respaldo primero.

Por qué: Safari puede borrar lo que no se abre en una semana, y probablemente lo anotado en Safari no pasa a la app instalada. Si tu prueba 1 dice que sí pasa, alcanza con A.

**6. «Contanos»**
- **A (recomendada):** una fila al final de Ajustes, solo en la beta. Abre WhatsApp con el mensaje escrito; la persona lo revisa y lo manda.
- B: formulario de Netlify. Llega sin nombre; no podés contestar.
- C: notas guardadas que se mandan al final.

Por qué: no cuesta nada, no necesita servidor y la persona ve todo antes de mandarlo.

**7. ¿A qué número le llega?**
- **A (recomendada):** al de la encuesta.
- B: a uno aparte para la beta.

Por qué: ese número ya es público en la encuesta. Ojo: queda guardado en cada teléfono.

**8. La encuesta**
- **A (recomendada):** recortada (sin «¿Usaste Contanos?» ni la de facturas).
- B: completa, unas 27 preguntas.

Por qué: tiene que caber en cinco minutos.

**9. ¿Guía y encuesta en inglés?**
- **A (recomendada):** solo español.
- B: en los dos idiomas.

Por qué: la beta es tica; la app igual tiene inglés.

**10. Ingreso sin día fijo: ¿dónde se elige?**
- **A (recomendada):** en la pregunta del ingreso, un enlace «¿Te entra por día o por semana?» que pide lo de una semana. También en Ajustes.
- B: solo en Ajustes.
- C: como A, y además «cada quincena» como tercer modo.

Por qué: el barbero lo ve sin buscarlo y al asalariado no le agrega pasos. Si el barbero solo sabe cuánto gana **por día**, cambia a «un día normal × días que trabajás».

**11. Las horas del barbero**
- **A (recomendada):** 173 al mes, como todos.
- B: preguntarle cuántas horas trabaja.

Por qué: no agrega preguntas; en Ajustes las puede cambiar.

**12. «Apartá unos ₡X por semana» para el barbero**
- **A (recomendada):** todavía no.
- B: sí.

Por qué: Tu plata ya muestra «Por semana»; dos cifras por semana confunden.

**Antes de 10 a 12, preguntale al barbero (2 minutos):**
1. ¿Sabés cuánto te queda en una semana, o solo en un día?
2. ¿Pagás el local o el sillón?
3. ¿Cuántas horas trabajás a la semana?

**W1 a W11 (cierre de v7.56):** recomiendo la «a» en las once. Dónde entra cada una está en `orden.md`.

---

## Fuentes

- **GitHub PR #1 y pedidos GET a `deploy-preview-1--nacatamal` y `nacatamal.netlify.app`.** Primarias, medidas hoy. La función de la vista previa responde; producción tiene v7.16 sin función.
- **README de `@netlify/blobs` 11.1.1** (unpkg.com/@netlify/blobs@11.1.1/README.md). Primaria, de Netlify. Leída entera: el almacén es de todo el sitio.
- **docs.netlify.com** (ramas, variables, créditos, Forms). Primaria y comercial. **No la pude abrir**, solo extractos del buscador. Menús y precios: no comprobados.
- **Folleto de tarjeta de BAC, versión 9** (baccredomatic.com, 2025). Primaria, solo vale para BAC. Leída: método por días y cargo del 1 %. No comparada con un estado de cuenta.
- **Delfino.cr, 3 jul 2026.** Secundaria; cita al BCCR. Tope 36,48 % colones y 30,11 % dólares. Para el spec, mejor la publicación del BCCR.
- **La Nación, 6 ene 2026.** Descartada: es del semestre anterior.
- **Reglamento 35867-MEIC y Ley 7472** (SCIJ, Sinalevi). Primarias oficiales. **No las pude abrir.**
- **Blog de WebKit** (7 días, 2020; almacenamiento, 2023; Safari 26 y 27). Primaria, de Apple. Leído: la app instalada no cuenta para la regla de 7 días.
- **MDN y sus datos de compatibilidad.** Secundaria seria, la mantienen voluntarios.
- **Que Safari y la app instalada guardan aparte.** Prensa de 2024 que cita a Apple, y desarrolladores. **No comprobado**: lo decide tu prueba 1.
- **Pasos de iOS 27** (un PR de GitHub, iPhone en alemán). Una sola fuente, débil. No comprobado.
- **INEC, ECE 2026.** Primaria, pero bloqueada; solo el buscador. **No comprobado.**
- **US Financial Diaries y JPMorgan Chase Institute.** Primarias, de EE. UU. Dicen que el ingreso que sube y baja es común; no dicen qué método funciona.
- **Guía de YNAB.** La publica quien vende la app. Usa una base un poco debajo del promedio, no «la semana floja»: no apoya la propuesta.

---

## Cómo llegué aquí

- **Qué supuse:** que la beta sale del prototipo; que son 5 a 12 personas que conocés; que se reparte por WhatsApp; que tu cuenta de Netlify es de créditos (no lo sé).
- **Qué pesé más:** la matemática (el interés en «Ya pagué») y no perder datos. Después, la simpleza. Por eso: respaldo escondido y sin meta por semana.
- **Qué corregí de los informes**, porque los escépticos tenían razón:
  - El servidor sí corre en la vista previa.
  - Sin la variable, la bóveda queda de prueba, nunca de producción.
  - El cálculo de BAC se pasa 6–9 %, no 3–6 %, y le falta el cargo del 1 %.
  - El interés del mes se reparte entre los pagos de la quincena.
  - Los textos dicen «estado de cuenta», nunca «exacto».
  - «Contanos» no promete decir en qué pantalla estabas.
  - Los avisos salen como mucho uno por semana.
  - Dentro de WhatsApp la pantalla manda a Safari.
  - La meta por semana redondeaba para abajo.
  - El respaldo puede borrar el dato nuevo del barbero.
- **Qué corregí del primer borrador** (lo vio el revisor): las pruebas del iPhone ya no van en tu enlace de siempre; «al menos ₡96,000»; la línea de créditos; qué hacer si la variable no se separa por contexto; W3 y W8 ya tienen lugar.
- **Una corrección del revisor que no acepté:** las comillas “…” en inglés. Las dejé porque el inglés de la app ya las usa así.
- **Dónde tengo dudas:** el iPhone (tus 3 pruebas); `wa.me` desde la app instalada; los menús de Netlify; las cifras del INEC; si el barbero piensa por día o por semana.
- **Qué sesgos pudieron influir:** casi todo sale de nuestros propios documentos y de agentes del mismo tipo. Lo del ingreso variable es de EE. UU. Tiendo a recortar, que es la línea del proyecto.
- **No comprobado** en iPhone, Safari, el visor de claude.ai ni una rama `beta` real.
