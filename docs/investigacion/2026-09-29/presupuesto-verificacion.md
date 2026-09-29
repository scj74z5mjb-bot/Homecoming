# Verificación escéptica: presupuesto guiado, de pareja y con coach

Homecoming · 2026-09-28 · Revisa `presupuesto-A.md` (evidencia y flujo guiado) y `presupuesto-B.md` (pareja, proyección, coach, límite legal). **Donde este veredicto contradice un informe, manda el veredicto.**

Método: abrí con `leer.py` las fuentes de los datos que deciden algo, además de RePEc, NBER y AEA (resúmenes oficiales), el apéndice en PDF de Seira y otros (AEA), el PDF completo de BIT, SUGEF, prensa tica y el código de `app/index.html`. No me quedaban búsquedas web (se agotó el límite de la sesión) y el proxy bloqueó DuckDuckGo, Bing, Crossref, OpenAlex, Semantic Scholar, PubMed y J-PAL. Por eso, lo que solo existía como resumen del buscador en los informes sigue sin verificar. Regla: si dudé, lo marqué refutado o «no pude verificar», nunca confirmado.

Veredictos: **CONFIRMADA** (abrí la fuente y dice eso) · **CONFIRMADA CON MATIZ** (dice eso, pero el informe estira algo) · **REFUTADA** (la fuente dice otra cosa, la cuenta está mal o no sostiene lo que se concluye) · **NO PUDE VERIFICAR**.

---

## 1. Lo que cambia la decisión (leé esto primero)

1. **BIT no respalda la pantalla de «lo raro» (A: B9.3 y C4). REFUTADA como apoyo.** El experimento de BIT midió con apuestas la **probabilidad** de que se rompa el carro, el celular o los anteojos. No midió **montos**. Además, pedir que la persona recordara su último imprevisto **no cambió nada** (Figura 16), y los autores mismos dicen que el resultado puede venir de haberles llamado la atención sobre el tema. «Si se pregunta directo por lo raro, no se subestima» no sale de ahí. La pantalla 10 de A («¿Como cuánto?») queda apoyada solo en Howard y otros (2022), que nadie pudo abrir.
2. **La cuenta de B6 está mal. REFUTADA.** Con salarios de ₡900,000 y ₡600,000 y ₡800,000 de gastos comunes, en un reparto 50/50 cada uno pone ₡400,000. Al primero **le quedan ₡500,000 (55,6 %)**, no el 44 %. El 44 % es lo que **paga**. Al segundo le quedan ₡200,000 (33,3 %). El informe mezcla «lo que pone» con «lo que le queda». La idea de fondo se sostiene (con 50/50 al que gana menos le queda mucho menos), pero la cifra que se muestre tiene que estar bien. El ejemplo de 2.2 («B le da a A ₡20,000») sí cuadra.
3. **Los tres hallazgos que más mueven la recomendación de A siguen sin verificar:** Irrational Labs (A1), Lukas y Howard (A2) y Howard y otros (C1). Además se contradicen entre sí: A1 dice que presupuestar no baja el gasto; A2 dice que sí, aunque no se cumpla. El mismo informe admite (en «Cómo llegué aquí») que los vio solo resumidos. Ninguno sirve para decidir hasta que alguien los abra desde otra red.
4. **Ninguno de los dos flujos respeta la simpleza tal como está escrito.**
   - A: 14 pantallas, de la 0 a la 13, más un cierre de período de hasta 4 pasos. Parte lo básico en 5 o 6 preguntas (casa, recibos, comida, pasajes, otros, lo raro). Eso choca con lo que Wilmer ya aceptó en 6e9 B (lo básico en **un solo campo** con ejemplos). También choca con la fuente que el propio informe cita, C3: partir el gasto en partes infla la cifra.
   - B: el modelo «Hogar» pone en cada gasto y en cada deuda seis categorías fijas, dueño (mío, de la casa o de la otra persona), quién lo pagó y qué quincena. Eso es anotar gasto por gasto con categorías, justo lo que 6e9 B deja para la fase 3 con condiciones. Además usa la «quincena completa», que el spec deja para después de la beta porque cambia `paydays()`, el recibo y `mathcheck.py`.
5. **Grubb y otros (2025) está bien citado, pero no se aplica como lo usa B.** Los avisos que funcionaron salían del **saldo real** de la cuenta del banco. Homecoming no ve el saldo, así que no puede decir «no te alcanza para el pago del 15» con esa exactitud. Y los autores dicen que no descartan un efecto económico de los avisos anticipados: «no sumaron nada medible» es más fuerte que el original.
6. **El mensaje del coach C7 de B («Pagaste todo lo del mes. Te volvieron {h} horas») es de la misma familia que el mensaje que en México empeoró las cosas** (Seira y otros: el mensaje con «Congratulations!»). B pide no decir «podés gastar», pero la felicitación queda. Si se construye, que se pruebe primero con personas y que no salga en el mes en que la persona sacó del ahorro para gastar.

---

## 2. Informe A, afirmación por afirmación

| # | Afirmación | Veredicto | Qué encontré |
|---|---|---|---|
| A1 | Irrational Labs 2019: 9,035 personas, nadie bajó el gasto | **NO PUDE VERIFICAR** | Su sitio está bloqueado. Fuente comercial sin revisión por pares. No usarla para decidir. |
| A2 | Lukas y Howard 2023 (JCR 49(5)): los presupuestos optimistas bajan el gasto hasta 6 meses | **NO PUDE VERIFICAR** | OUP da 403. No aparece en las páginas de RePEc que revisé. Choca con A1. |
| A3 | Levi y Benartzi: −11,6 % de gasto discrecional con la app | **NO PUDE VERIFICAR** | SSRN y las copias en PDF están bloqueados. |
| A4 | Carlin, Olafsson y Pagel (RoF 27(3): 977–996): bajan los cobros por fondos insuficientes; «unambiguous welfare improvement»; «mistake avoidance» | **CONFIRMADA** (RePEc) | Las magnitudes −14,1 % y −38,4 %: **no pude verificar**. |
| A5 | Zhang y otros (JEBO 204): N = 3,826 y 194,678 cuentas | **CONFIRMADA** (RePEc) | Las páginas son 69–88. |
| A6 | Evaluación del Budget Planner de MAS: uso de corto plazo | **NO PUDE VERIFICAR** | El PDF está bloqueado. |
| A7 | Bruhn y otros (AEJ Applied 2016): 892 colegios, ~25,000 estudiantes; mejor ahorro y presupuesto, pero más crédito caro | **CONFIRMADA** (AEA) | «Increase in students' use of expensive credit.» |
| B1 | Harkin 2016: metaanálisis de 138 estudios sobre monitoreo | **NO PUDE VERIFICAR** | APA está bloqueado. No es de finanzas. |
| B2 | Kast, Meier y Pomeranz 2018: 2,687 personas, depósitos ×3,7, saldo casi ×2, mensajes de texto con efecto parecido, tasa del 90 % | **CONFIRMADA** (RePEc) | Palabra por palabra con el resumen. Ojo: eran mensajes SMS. Una PWA en iPhone no manda SMS; notificaciones web solo con servidor y con la app instalada. |
| B3 | Karlan y otros: +6 % marginal; +16 % en Perú con la meta nombrada | **CONFIRMADA** | Por la verificación anterior (`verificacion/3-enganche.md`, PDF de NBER). Releí el PDF: son tres bancos (Bolivia, Perú, Filipinas). |
| B4 | CFPB 2016, coaching: ensayo aleatorio, «measurable gains» en manejo del dinero, en ahorro, deuda y puntaje, y en bienestar | **CONFIRMADA** (página de la CFPB) | La frase «particularly well for people who are motivated…» **no está** en esa página: no pude verificarla. Las cifras (19 %, 60 %, US$1,200, −US$10,000): **no pude verificar**. |
| B5 | Chak y otros (NBER w30616): la asesoría automática mejora pagos, no enseña y desplaza el aprender haciendo; los vulnerables la ignoran | **CONFIRMADA** (NBER) | |
| B6 | Stango y Zinman: preguntar baja los sobregiros; el efecto dura hasta 2 años; es significativo en quienes tienen menos educación | **CONFIRMADA** (NBER) | Ojo: «puede servir por sí sola» es un análogo, no una prueba de la app. |
| B7 | Medina 2021: −14 % en recargos por atraso, +9 % en sobregiro, +5 % neto en quienes ya se sobregiraban | **CONFIRMADA** (RePEc) | Son montos en comisiones (fees), no cantidad de atrasos. |
| B8 | CFPB, guía para presupuestar: orden, «one week at a time», fechas de los recibos, apoyo de otra persona | **CONFIRMADA** (página archivada) | Es consejo, no evidencia. «One month at a time» también aparece. |
| B9.1 | BIT: con deslizador el pago sube de ~£226 a £260–276; con el campo de número, 45 % elige el mínimo | **CONFIRMADA CON MATIZ** (PDF) | N = 1,736 y los valores 225,7 / 260,4 / 270,9 / 276,4 y 44,7 / 13,0 / 6,8 / 3,8 están en el PDF. El orden de las barras se deduce del texto (el PDF extraído las desordena). Es una elección hipotética en línea. |
| B9.2 | BIT: partir la explicación en pasos mejora la comprensión | **CONFIRMADA** (PDF) | Se probó con la Sidecar Account (pensiones), no con presupuestos. |
| B9.3 | BIT: si se pregunta por imprevistos, la gente acierta o sobreestima | **REFUTADA como apoyo del flujo** | Midió la **probabilidad** con apuestas de centavos, no los **montos**. Recordar el último imprevisto no cambió nada. Los autores lo llaman exploratorio. Ver §1.1. |
| B10–B11 | Rogers, Milkman; Dai (fresh start) | **NO PUDE VERIFICAR** | No es de finanzas. Sirve como apoyo débil. |
| B12 | «Total ya me pasé» con plata | No hay estudio con plata: el mismo informe lo marca [N]. Es una hipótesis. | |
| B13 | Olson y otros 2023: la cuenta conjunta sostuvo la relación 2 años | **CONFIRMADA** (RePEc) | |
| C1 | Howard y otros 2022 (JMR): se predice con lo típico; preguntar lo atípico mejora | **NO PUDE VERIFICAR** | Es la única base que le queda a la pantalla 10. |
| C2 | Peetz y Buehler 2009: ≈27 % por debajo; los eventos concretos se predicen bien | **NO PUDE VERIFICAR** | Estudiantes. El 27 % no se puede usar. |
| C3 | Peetz y otros 2015: partir infla la cifra | **NO PUDE VERIFICAR** | Si es cierto, va **contra** las 5–6 preguntas de lo básico de A. |
| D1 | Art. 168–169 del Código de Trabajo | CONFIRMADA antes (`verificacion/4-tico.md`) | |
| D2 | Ley 9635: pago mensual con adelanto quincenal; el porcentaje no se encontró | **NO PUDE VERIFICAR** | Bien que no suponga la mitad. |
| D3–D4 | México art. 88; Colombia art. 134 | **NO PUDE VERIFICAR** | No decide nada para Costa Rica. |
| D5 | Aguila y otros 2017: el pago mensual suavizó la comida mejor que el bimestral | **CONFIRMADA** (AEA) | Adultos mayores. Con el bimestral también subió la compra de bienes durables. |
| D6 | Diarios financieros de México: 78,8 % contra ~90 % | **NO PUDE VERIFICAR** | Es correlación. |
| D7 | Encuesta de capacidades financieras (OCF/SUGEF/CAF) 2023 vía Delfino: 85 %, 61 %, 69 %, 60 %, 24 %, 19 %, 1,170 personas, error de 2,9 % | **CONFIRMADA** (Delfino) | El 19 % es de transacciones digitales, «primordialmente abrir una cuenta… en línea». La lectura de A es correcta: no sirve como dato de uso de SINPE. |
| D8 | De La Rosa y Tully | Ya verificado antes. | |
| Riesgo 7 | La regla de PRO del spec dice que PRO nunca toca el respaldo; PRO-IDEAS pone el respaldo automático como PRO | **CONFIRMADA** | Spec 6e9 C contra `docs/PRO-IDEAS.md` (idea 2 y su regla, que omite «respaldo»). Hay que decidirlo antes de cobrar. |
| 3.3 | «Retomar donde quedó, como Armá tu plan desde v7.34»; `freeCash()` y `paydays()` existen | **CONFIRMADA** (código y CLAUDE.md) | |

**Choques de A con las restricciones del producto**
- **Largo:** 14 pantallas más el cierre. A dice «9 a 11 toques», pero cada pantalla es una lectura y una decisión para gente sin educación financiera. Mínimo: juntar la 4 con la 11, la 12 con la 13, y quitar la 9.
- **Lo básico por partes:** contradice 6e9 B, que Wilmer ya aceptó (un campo con ejemplos), y contradice C3, que A mismo cita. Si se prueba, que sea como la pregunta 2 abierta de A (un campo contra partes, con 5 personas), no como diseño de base.
- **Quincena y adelanto dentro de lo gratis:** cambian el motor (`paydays()`, `mathcheck.py`). El spec los deja para después de la beta.
- **Retroalimentación desde el servidor (PRO):** en iPhone, una PWA solo recibe notificaciones si está instalada y hay servidor de push. Hoy la app no tiene ninguna de las dos cosas. Además choca con la regla de PRO (recordatorios). El «efecto de tamaño parecido» de Kast fue con SMS en Chile.

---

## 3. Informe B, afirmación por afirmación

| # | Afirmación | Veredicto | Qué encontré |
|---|---|---|---|
| B1 | Olson y otros 2023 (JCR 50(4): 704–721): seis olas; la cuenta conjunta sostuvo la relación; tres mecanismos; primera evidencia experimental | **CONFIRMADA** (RePEc) | «Lo que sí puede copiar es uno de los tres mecanismos (metas a la vista)»: **no está probado**. El experimento cambió la cuenta del banco, no una pantalla. |
| B2 | Gladstone y otros 2022: N = 38,534; más fuerte en ingreso bajo | **NO PUDE VERIFICAR** | PubMed pide cookies; E-utilities bloqueado. Ojo: B1 y B2 favorecen **juntar todo**, y B recomienda «mío privado por defecto». La razón es de protección (B7, B8), no de evidencia. Hay que decirlo así. |
| B3–B5 | Garbinsky; Dew; Pahl y Vogler | **NO PUDE VERIFICAR** | |
| B6 | No hay estudio de reparto proporcional contra 50/50 | Plausible (el informe lo marca [N]) | La **aritmética** de B6 está **REFUTADA** (ver §1.2). |
| B7 | NEFE/Harris 2021: 43 % admite engaño financiero | **NO PUDE VERIFICAR** | |
| B8 | Abuso económico; Ley 8589 (violencia patrimonial) | **NO PUDE VERIFICAR** el texto de la ley | La recomendación de diseño (nada de avisos de los gastos del otro, salir fácil del hogar) es prudente aunque no tenga cifra. |
| Tabla de apps | YNAB Together: hasta 5 personas y «Recent Moves» | **CONFIRMADA** (ynab.com) | |
| | Splitwise: calcula quién le debe a quién; la cita de «accountants»; mejor en pareja | **CONFIRMADA CON MATIZ** (Wikipedia) | Dice «simplifies the transaction history». El nombre «Simplify debts» y «sin cambiar el saldo de nadie» no están en esa fuente. |
| | Honeydue y Monarch en la App Store | **NO PUDE VERIFICAR** hoy | La App Store devolvió 429. B dice que las abrió. |
| | Zeta cerró el 9 de mayo de 2025 | **NO PUDE VERIFICAR** | El blog del competidor está bloqueado; Wikipedia de Acorns no menciona a Zeta. No usar la fecha. |
| B9 | Grubb y otros 2025 (JF 80(1)): −17 a −19 % en cobros; los avisos anticipados no son significativos | **CONFIRMADA CON MATIZ** (RePEc, pp. 467–514) | El resumen agrega «although economically significant effects are not ruled out». Los avisos salían del saldo real del banco. Ver §1.5. |
| B10 | FCA OP10: −5 a −8 %, −24 % | **NO PUDE VERIFICAR** | |
| B11 | Peetz y Buehler | **NO PUDE VERIFICAR** | Igual que en A. |
| B12 | Ameriks, Caplin y Leahy: la «propensity to plan» y el monitoreo del gasto van con más riqueza | **CONFIRMADA** (NBER w8920) | Es correlación, como dice B. |
| B13 | Stango y Zinman | **CONFIRMADA** | |
| B14 | Olafsson y Pagel: entrar a la app va con el ingreso; efecto avestruz | **CONFIRMADA** (NBER w23945) | «Revisado 2023»: no lo verifiqué. |
| B15 | Keys y Wang: 29 %, de 9 a 20 % por ancla | **CONFIRMADA** (NBER w22742) | |
| B16 | Gathergood y otros: reparten el pago en proporción a los saldos, y la costumbre persiste | **CONFIRMADA** (NBER w24161) | |
| B17 | Medina 2021 | **CONFIRMADA** en 2.4 | En el resumen (línea 6) dice «+9 % en quienes ya se sobregiraban». El +9 % es del total; en ellos está **concentrado**, y su neto es +5 %. Corregir la frase. |
| B18 | Seira y otros 2017: 167,190 tarjetahabientes; los avisos de tasa no hicieron nada; el mensaje de riesgo bajó la morosidad 1,5 puntos sobre 18,3 %; felicitar subió la deuda y la morosidad | **CONFIRMADA CON MATIZ** (resumen en RePEc + apéndice en PDF de la AEA) | N = 167,190 está en el apéndice. En la Tabla 8, «High Risk» da −0,015 con media de 0,183. «Low Risk» (el mensaje con «Congratulations!») da morosidad +0,014 y +0,013, y en ingreso alto deuda +₡/MX$2,288 (**). **Pero** con corrección por pruebas múltiples: Bonferroni p = 0,21–1; BH = 0,07. El resumen del paper dice «modest effects at best». «Duraron dos meses como mucho»: no pude verificar. La página de J-PAL da 404 desde aquí. |
| B19 | Karlan y otros | **CONFIRMADA** (verificación anterior) | |
| B20 | SUGEF, APNFD (febrero 2023): lista del art. 15 y 15 bis de la Ley 7786 | **CONFIRMADA** la lista (PDF de SUGEF) | La cita «NO ES UNA AUTORIZACIÓN PARA OPERAR» **no aparece** en ese PDF: no pude verificarla. No citarla con esa fuente. |
| B21 | El Financiero, 9 jul. 2021: SUGEF «no regulan a las fintechs»; «vacío legal» | **CONFIRMADA** | Tiene 5 años. |
| B22 | El Financiero 2012: asesores fuera de la regulación; SUGEVAL pensaba en un registro | **CONFIRMADA** | No se sabe si el registro existe hoy. |
| B23–B25 | Ley 8653, Ley 7105, Ley 7472 art. 34 y 37 | **NO PUDE VERIFICAR** | SCIJ y MEIC están bloqueados. |
| B26 | Ley 7472 art. 42 (Revista Judicial 91): nulas «Limiten o extingan…»; relativamente nulas «Exoneren o limiten la responsabilidad… cumplimiento defectuoso» | **CONFIRMADA** (fuente secundaria) | Relativamente nula quiere decir que un juez la puede anular, no que sea nula sola. La lectura de B («el descargo no protege si la app calcula mal») es razonable, pero es opinión, no un criterio oficial. |
| B27 | CIF del CONASSIF: orienta a regulados o no; no emite autorizaciones; info@cif.cr, 2243-3868 | **CONFIRMADA** (El Financiero y La Nación, 2022) | «No es vinculante»: **no aparece** en ninguna de las dos notas: no pude verificar. No se sabe si sigue activo en 2026. |
| B28–B29 | FCA PERG 8.28; Lowe v. SEC | **NO PUDE VERIFICAR** | Son análogos de afuera. |
| B30–B32 | Agarwal; Epley; Refund to Savings | **NO PUDE VERIFICAR** | |
| B33 | Unimer 2012 (435 personas): 44 %, 26,9 %, 24,9 %, 21 %. Unimer 2013: 56 %, 37 %, 53 % | **CONFIRMADA** (La Nación, 10 nov. 2012; La República) | La nota de 2013 dice «Área Metropolitana». La fecha del 9 dic. 2013 no aparece en el texto que bajé. |
| B34 | OCF («empujoncito»); BN Valores (Melvin Garita: deuda al 17 % contra inversión al 10 %); El Financiero 15 nov. 2025 (marchamo, un sobre por gasto) | **CONFIRMADA** | Fuentes con interés comercial, como dice B. |
| B35 | Comisión por pago anticipado: borrador 2020, art. 18, comisiones de 3 a 5 %; proyecto 23.277 archivado; SUGEF y BN en contra | **CONFIRMADA** (La Nación 2020; Delfino 7 ago. 2026) | Precisión: el jueves 6 de agosto el PPSO negó los votos para **ampliar el plazo**. El archivo corre al cumplir 4 años (lo presentaron el 9 ago. 2022). No se votó el fondo. El decreto 43270-MEIC: no pude verificar. |
| B36 | El CSV separa con coma, usa punto decimal (`toFixed(1)`) y no lleva BOM | **CONFIRMADA** (`app/index.html`, línea 1415) | Que Excel en español lo abra todo en una columna: no probado (plausible). |
| B37 | En iPhone, con la app instalada, `<a download>` con un `blob:` puede atrapar a la persona en la vista previa | **NO PUDE VERIFICAR** | Sí confirmé que `downloadFile()` usa `<a download>` con un blob y que la app no usa `navigator.share`. Probarlo en el iPhone de Wilmer: si falla, también falla el respaldo de hoy. |
| 2.6 | Reparto del aguinaldo hoy: al ahorro hasta la mitad, 70 % del resto a la deuda | **CONFIRMADA** (código, línea 1360) | |
| 2.7 | `index.html` pesa ~3,6 MB | **CONFIRMADA** | 3,779,542 bytes. CLAUDE.md todavía dice ~3,1 MB. |

**Choques de B con las restricciones del producto**
- **Hogar** (6 categorías, dueño y quién pagó en cada cosa, quincena en cada ingreso y gasto, metas, reparto): es otra app. Choca con «lo básico en un campo» (6e9 B, ya aceptado) y con la fase 3 de 6e9 B (anotar gastos solo con condiciones). La salida que propone el mismo B es la correcta: probar primero con 5 parejas en **un teléfono**, con lo mínimo (dos salarios, lo de la casa, una línea de «quién le da a quién»). Pero en un solo teléfono no puede existir «lo mío privado»: esa parte no se prueba así.
- **«Los próximos 3 meses» y el cierre de mes:** se sostienen si solo usan lo que ya está anotado, como dice B. No se apoyan en Grubb (ver §1.5).
- **Coach C1 a C8:** corre en el teléfono (bien para la promesa). C7 es una felicitación (ver §1.6). C6 («preguntá si cobran comisión») está bien apoyado por B35. El lenguaje «sugiere, no ordena» ya está en 6e9 E; B usa «Una idea:» y «Si querés…», que calzan.
- **Exportar PDF o Excel:** no se sabe si «Imprimir → PDF» funciona desde la app instalada en iPhone (B lo marca [N]). No prometerlo antes de probarlo.

---

## 4. Qué se sostiene después de la verificación

- Una cifra a la vista y mirarla seguido: Carlin y otros, confirmado; Levi y Benartzi, no. Ya existe en Tu plata.
- Una pregunta corta y periódica («¿Te alcanzó?»): análogo confirmado (Stango y Zinman). Es la fase 2 de 6e9 B; probar con 5 personas.
- Los recordatorios tienen efectos secundarios: Medina, confirmado. El evento de calendario dice «Abrí Homecoming», no «Pagá».
- Calcular por la persona ayuda a decidir, no a aprender: Chak, confirmado.
- Anclas: Keys y Wang y BIT, confirmados. El prellenado y el «Nada por ahora» anclan.
- Pareja: la única prueba experimental es de cuentas bancarias conjuntas (Olson, confirmado). El reparto proporcional no tiene estudio. Lo de la privacidad es protección, no evidencia.
- Legal: SUGEF no regula fintech como tal (2021, confirmado). La Ley 7786 aplica solo si se mueve o administra plata (confirmado). El CIF existía en 2022 y orienta a regulados o no (confirmado). El proyecto contra comisiones por pago anticipado quedó archivado (confirmado).
- Aguinaldo: los datos ticos son viejos y de intención (confirmados). El reparto de hoy no tiene estudio a favor ni en contra.

## 5. Correcciones que tienen que hacer los informes antes de pasar al spec

1. A, B9.3 y C4: quitar «si se pregunta por lo raro no se subestima». Decir: «BIT midió probabilidades, no montos; el apoyo de la pantalla de lo raro es Howard y otros 2022, sin verificar».
2. A 3.3: lo básico en un campo por defecto (6e9 B); por partes solo como variante a probar.
3. B6: con 50/50, al primero le queda el 55,6 % y al segundo el 33,3 %; con proporcional, el 46,7 % a cada uno.
4. B, resumen línea 6: el +9 % de sobregiros es del total; en quienes ya se sobregiraban, el neto es +5 %.
5. B9 y el resumen línea 5: agregar «no descartan un efecto económico» y «los avisos salían del saldo del banco, que Homecoming no tiene».
6. B18: agregar que el efecto del mensaje de felicitación no sobrevive la corrección de Bonferroni.
7. B20: no citar «NO ES UNA AUTORIZACIÓN PARA OPERAR» con el PDF de SUGEF (no está ahí).
8. B27: quitar «no es vinculante» o buscarle fuente.
9. B, tabla de apps: la fecha de cierre de Zeta queda sin verificar.
10. B35: «el 6 de agosto se negó la ampliación del plazo; el archivo corre al cumplir 4 años».

---

## 6. Fuentes que abrí, una por una

| Fuente | Qué es · quién | Sesgo o límite | ¿Abierta? |
|---|---|---|---|
| RePEc: Olson y otros 2023 (JCR) | Resumen oficial de la revista | Recién casados de EE. UU. | Sí |
| RePEc: Carlin, Olafsson y Pagel 2023 (RoF) | Resumen | Datos de Meniga | Sí |
| RePEc: Kast, Meier y Pomeranz 2018 (JDE) | Resumen | Chile, microcrédito | Sí |
| RePEc: Medina 2021 (RFS) | Resumen | Datos de una plataforma de Brasil | Sí |
| RePEc: Zhang y otros 2022 (JEBO) | Resumen | Encuesta de EE. UU. + un banco australiano | Sí |
| RePEc: Grubb y otros 2025 (JF 80(1): 467–514) | Resumen | Coautores de la FCA; bancos del Reino Unido | Sí |
| RePEc + apéndice en la AEA: Seira, Elizondo y Laguna-Müggenburg 2017 | Resumen y apéndice en PDF con tablas | México, tarjetahabientes de riesgo | Sí (el texto principal no) |
| AEA: Bruhn y otros 2016; Aguila y otros 2017 | Resúmenes | Brasil (Banco Mundial); México (RAND) | Sí |
| NBER: w30616 (Chak), w17028 (Stango), w23945 (Olafsson), w24161 (Gathergood), w8920 (Ameriks), w22742 (Keys) | Resúmenes | Académicos; algunos con datos de la industria | Sí |
| NBER w16205 (Karlan), PDF | Texto completo | Financiado por Gates, Ford y otros | Sí (releído en parte) |
| BIT y MAS 2018, «Financial Capability Lab», PDF completo | Consultora y ente público británico | Elecciones hipotéticas en línea | Sí |
| CFPB: coaching 2016; guía para presupuestar (archivada) | Agencia de EE. UU. | Financió el estudio | Sí |
| SUGEF, preguntas frecuentes sobre APNFD (febrero 2023), PDF | Regulador tico | Primaria | Sí |
| El Financiero 2021 (fintech), 2012 (SUGEVAL), 2022 (CIF), 2025 (aguinaldo); La Nación 2012, 2020, 2022; La República (Unimer); Delfino 2024 (OCF) y 2026 (23.277) | Prensa tica | Voceros con interés (bancos, OCF) | Sí |
| Revista Judicial 91 (Escuela Judicial) | Secundaria académica sobre la Ley 7472 | No es la ley | Sí |
| ynab.com; Wikipedia (Splitwise, Acorns) | Marketing; secundaria | | Sí |
| `app/index.html`, `docs/PRO-IDEAS.md`, spec 6e9 | Este repo | Primaria | Sí |
| Irrational Labs, SSRN, OUP, SAGE, APA, PubMed, J-PAL, App Store (429), FCA, SCIJ, MEIC, blog de Splitt | | | No (bloqueados) |

## Cómo llegué aquí

- **Supuse** que lo que decide es lo que entra al spec: el flujo de A, el modelo Hogar y el coach de B, lo legal y las cifras que saldrían en pantalla. Ahí gasté las aperturas.
- **Pesé más** lo que abrí en fuente primaria o en su resumen oficial. Lo que solo estaba resumido por el buscador lo dejé en «no pude verificar», aunque sonara razonable. Eso hace que A salga peor que B: A se apoya más en papers que nadie pudo abrir.
- **Dudas:** no tuve búsquedas web y el proxy bloqueó casi todos los buscadores académicos, así que no pude buscar evidencia contraria nueva de forma amplia. La refutación más fuerte (BIT) salió de leer el PDF entero, no de buscar afuera. En Seira, el orden de las columnas de la tabla lo leí del apéndice; no vi el texto principal.
- **Sesgos:** como escéptico, tiendo a marcar «no pude verificar» donde otro diría «plausible». Y tengo sesgo a favor de «menos pantallas», que puede hacerme ver más choques con la simpleza de los que Wilmer vería.
