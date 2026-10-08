# Revisión de entrega, 2.ª pasada: beta5 (para-wilmer.md, spec-borrador.md, orden.md)

**Veredicto: se puede entregar diciendo X.** X = hallazgos 1 a 4 corregidos o dichos. Ninguno es bloqueante; los de arriba prometen más de lo que el spec respalda.

## Hallazgos (de más a menos grave)

1. **para-wilmer.md l.80 promete algo que el spec dice que no se puede.** La opción B de la pregunta 5 dice «Dentro de WhatsApp o Instagram dice "Primero, abrila en Safari"». `spec-borrador.md` U3 l.144-146: solo se reconoce Instagram/Facebook por el agente; una vista de WhatsApp «no se distingue» de Safari y la detección «no está comprobada». La prueba 1 de U3 (l.198) solo cubre Instagram. Wilmer va a elegir B creyendo que WhatsApp queda cubierto, y WhatsApp es justo el canal de reparto (supuesto del propio autor, l.159). Arreglo: en la pregunta 5 decir «Instagram y Facebook sí; WhatsApp, no se puede reconocer: queda el paso "¿No ves Compartir?"».
2. **U5 / pregunta 10 contradice un hecho que Wilmer dio.** `docs/HOMECOMING-v7-SPEC.md` l.1113: «el barbero gana diario y es su propio jefe». La opción A recomendada (para-wilmer l.111, spec l.324-328) pregunta por la semana; lo diario queda como plan B condicionado a que el barbero conteste. Con lo que ya se sabe, lo diario debería ser el caso base o la pregunta debería ofrecer los dos desde el inicio. Además la nota `ob_h3wnote` pide «una semana floja» a alguien que gana por día: la propuesta ya admite (l.327) que da menos que el mes real; ok, pero Wilmer debería verlo en la pregunta, no solo en el spec.
3. **«El banco cobra al menos ₡96,000» se dice como hecho** (para-wilmer l.75). Sale de la simulación propia de p2 con una lectura del folleto de BAC; el escéptico lo marca «no comprobado con un estado de cuenta real» (p2-esceptico l.38) y el spec sí lo dice (U2 l.84). En el mensaje a Wilmer, la frase de «Por qué» no. La línea siguiente («no calza exacto») ayuda, pero la cifra debería llevar «según nuestro cálculo con el folleto de BAC».
4. **Regla 11 (skills): ningún entregable dice cuáles skills usó o no aplicaban.** Ni «Cómo llegué aquí» (para-wilmer l.157-176) ni el spec ni orden.md. CLAUDE.md regla 11 lo exige al entregar.
5. **`pay_int_over` dice «la deuda no baja»** (spec l.100) y el spec l.62-64 admite que el motor sí la haría crecer. Es verdad a medias: el banco la sube. Decir «la deuda no baja» a alguien que paga menos que el interés subestima el problema. Sugerencia: «la deuda crece» o «el banco te la sube». Es texto para Wilmer (regla 1).
6. **W1–W11 se piden a ciegas.** para-wilmer l.134: «recomiendo la "a" en las once» sin decir qué es cada una; remite a `orden.md`, que solo dice dónde entran. Wilmer tendría que abrir `docs/investigacion/2026-10-05/v756/CIERRE.md`. Una línea por W (W3 y W8 incluidos) o el enlace al archivo. (W3 y W8 sí están ahora: orden.md l.32 y 21; esto corrige el hallazgo 7 de la 1.ª pasada.)
7. **Orden: la fila «Rama beta, solo para vos» (orden l.20) corre las 3 pruebas del iPhone con v7.57 sin respaldo escondido.** Es correcto mientras `beta` sea solo de Wilmer, pero el respaldo (pantalla `ob_join` y «Tu respaldo») escribe en `boveda-beta` y no se esconde hasta v7.61. No es un riesgo para otros; solo hay que decirle a Wilmer que en esas pruebas no encienda el respaldo.
8. **Largo.** para-wilmer.md: 12 decisiones, 8 pasos de Netlify, 17 fuentes (l.138-153). Wilmer pidió «la menor cantidad de palabras» (3 oct). Las fuentes con su evaluación podrían ir a un archivo y dejar 5 líneas. Sin cambio de contenido.
9. **Detalle de idioma.** `rem_hint_nf` (spec l.370) dice «Agrega a tu calendario» (tú, no voseo); es copia del texto vigente de la app (index.html l.485), pero la clave es nueva: usar «Agregá». Todo lo demás de para-wilmer.md y de las tablas está en voseo; comillas «» en ES y “” en EN coinciden con la app (EN usa “ en proto/v756, 16 veces), así que la objeción del revisor anterior se retira.

## Revisado y bien
- Cuentas: 620 000×36÷1200 = 18 600; 140 000−18 600 = 121 400; 9 200 000×11,5÷1200 = 88 167; quincena 15 000 + 3 600; 150 000×52÷12 = 650 000 → 1 000 000÷(650 000÷173) = 266 h; 40×52÷12 = 173,33. Los datos del ejemplo (BAC 620 000 al 36 %, Carro 9,2 M al 11,5 %, póliza 18 000, pago 140 000) están en `app/index.html` l.1108-1120.
- `aprAssumed` existe (proto/v756). `sync.mjs` hoy abre `boveda` (l.6): la prueba 1 de U1 puede fallar de verdad.
- «El número ya es público en la encuesta»: `app/encuesta.html` está en `main` con `PHONE` (l.90). Cierto.
- Cargo del 1 % de BAC: está en el folleto copiado (`fuentes-p2/bac.txt` l.109). Créditos y menús de Netlify: marcados «no comprobado» en los tres archivos; consistente con los informes (p1-esceptico l.49-50, 70).
- Spec antes de código; `beta-prueba` antes de `beta`; nada toca `main`; 19 claves `_nf` contadas = 19 (prueba 12 de U5).
- Sin nombres de modelos, sin `.xlsx`, sin apellidos en los tres archivos (grep). Sin lookbehind. `esc()` y paridad ES/EN nombrados.
- Los informes siguen solo en el scratchpad; el spec ya lo dice (l.4) y orden.md paso «0 · Yo» los copia.

## No pude revisar
- iPhone, Safari, visor de claude.ai, Netlify real (menús, scopes de variables por contexto, créditos, rama `beta` inexistente). Nadie lo comprobó tampoco.
- Código de v7.57: no está en el repo (lo más nuevo es proto/v756); las claves y funciones nombradas (`monthStart`, `edited()`, `SH_KEYS`, `okFile`, `NEW_KEYS`) solo las cotejé con v7.56 en parte (`aprAssumed`, `pInt`, `pay_hint`).
- Reglamento 35867-MEIC, Ley 7472, INEC, docs de Netlify: no accesibles; confié en lo que dicen los escépticos.
- Si el folleto de BAC dice 6–9 %: no rehice el cálculo.
