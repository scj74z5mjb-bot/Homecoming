# Presupuesto guiado, de pareja y con coach: síntesis

Para Wilmer · 2026-09-28 · Sale de los informes A y B y del veredicto escéptico (donde refuta, manda el veredicto). **[V]** verificado en la fuente · **[P]** plausible, solo resumen · **[N]** no encontrado.

## En corto

1. **No armar un flujo largo.** El de A tenía 14 pantallas y partía lo básico en 6 preguntas: choca con lo que ya aceptaste (un campo, 6e9 B). Lo que la evidencia sostiene ya está en Tu plata: **una cifra a la vista, mirada seguido**.
2. **Lo siguiente: una pregunta al cierre del período, «¿Te alcanzó?»** (fase 2 de 6e9 B). Primero con 5 personas.
3. **Pareja: probar antes de construir.** 5 parejas, un teléfono o papel: dos salarios, lo de la casa y una línea «B le da a A ₡20,000». Servidor solo si lo usan.
4. **Coach de reglas, en el teléfono.** Una regla por vez, sin nombrar bancos ni productos, **sin felicitar**.
5. **Legal:** no encontré ley tica sobre «asesoría financiera personal» [N]. Lo regulado es mover plata, valores y seguros.

## Por qué

**Una cifra y una pregunta.**
- Con la app en el teléfono bajaron los cobros por fondos insuficientes (Carlin, Olafsson y Pagel 2023, Islandia) [V].
- Contestar preguntas sobre sobregiros los bajó hasta 2 años, más en gente con menos educación (Stango y Zinman 2014) [V]. Es un caso parecido, no prueba de la app.
- **Lo que cayó:** «si se pregunta por lo raro, no se subestima» está **refutado** (BIT midió probabilidades, no montos). Los tres estudios que más movían el flujo de A **no se pudieron abrir** y se contradicen.

**Pareja.**
- Único experimento: una cuenta conjunta del banco sostuvo la relación 2 años en recién casados de EE. UU. (Olson y otros 2023) [V]. Fue el banco, no una pantalla.
- Repartir según lo que gana cada uno **no tiene estudio** contra el 50/50 [N]. Es razonable; se deja cambiar.
- Cuenta corregida (₡900,000 y ₡600,000; ₡800,000 de la casa): con 50/50 le queda **55,6 %** al primero y **33,3 %** al segundo; según lo que ganan, **46,7 %** a cada uno.
- «Lo mío privado» es **protección**, no evidencia: los estudios favorecen juntar todo. Pero 43 % admite esconderle plata a la pareja (NEFE, EE. UU.) [P] y las apps compartidas se usan para controlar [P].

**Coach de reglas.**
- Calcular por la persona mejora la decisión pero **no enseña** (Chak y otros, ensayo de la FCA) [V].
- Recordar la tarjeta bajó atrasos 14 % y subió sobregiros 9 % (Medina 2021, Brasil) [V]. El evento dice «Abrí Homecoming», nunca «Pagá».
- Felicitar a clientes de bajo riesgo subió la morosidad en México (Seira y otros 2017) [V, con matiz: no aguanta la corrección por pruebas múltiples]. La regla «Te volvieron {h} horas» de B **no va** sin probarla.
- Sí van: pagar solo el mínimo (muchos lo hacen por ancla: Keys y Wang) [V]; lo extra a una sola deuda (Gathergood y otros) [V]; usar el ahorro no es fallar; **«antes de abonar, preguntá si cobran comisión»** (el proyecto que las prohibía se archivó en agosto de 2026) [V].
- El coach humano sí tiene ensayo a favor (CFPB 2016) [V]. Lo descartaste; lo dejo dicho.

**«Próximos 3 meses»:** solo con lo anotado («En diciembre te faltan unos ₡60,000 por el marchamo»). No lo respalda Grubb y otros: sus avisos salían del saldo del banco, que la app no ve [V].

## Gratis, PRO y qué necesita cada cosa

| Gratis, ya en el teléfono | PRO, con servidor |
|---|---|
| Tu plata (ya está) | Pareja en dos teléfonos |
| «¿Te alcanzó?» | Respaldo automático y cambio de teléfono |
| Coach de reglas (ayuda a salir de la deuda) | Resumen del mes del hogar en PDF |
| Próximos 3 meses | Avisos push (iPhone: instalada, iOS 16.4+ y servidor) [V] |
| Arreglar el CSV | |

App nativa: nada de este tema la necesita por ahora.

Dos trampas:
- **Invitar a la pareja con un enlace por WhatsApp probablemente falla en iPhone:** abre Safari, que guarda sus datos aparte de la app instalada (veredicto de seguridad) [P].
- **El CSV** sale con coma y sin marca UTF-8 [V en el código]: en Excel en español puede quedar en una columna y con tildes rotas [P]. Descargar desde la app instalada puede atrapar en la vista previa [P]. **Probalo en tu iPhone:** si falla, falla también el respaldo de hoy.

## Costos

- **Servidor:** Cloudflare, US$5 al mes mínimo [V], **más** un proveedor de correo para los códigos de entrada, sin medir.
- **Código** (estimado mío, sin medición): CSV, menos de 1 h; «¿Te alcanzó?», 3 a 5 h; coach de 4 reglas con ES/EN y pruebas, 4 a 6 h. Pareja con servidor: no lo estimo.
- **Personas:** 5 para «¿Te alcanzó?», 5 parejas para el hogar (ya en el plan de beta).
- **Abogado** antes de cobrar: sin cifra.

## Riesgos

1. **El «Hogar» de B es otra app:** 6 categorías, dueño y quién pagó en cada gasto, quincena en todo.
2. **Quincena completa:** el hogar la pide, pero cambia `paydays()`, el recibo y `mathcheck.py`.
3. **Presupuestar puede no bajar el gasto.** Prometer «que alcance hasta el pago», no «vas a ahorrar».
4. **Control entre parejas:** nunca avisar al otro lo que uno gasta; salir del hogar, fácil.
5. **Legal viejo o secundario:** «SUGEF no regula fintech» es de 2021 [V]; el Centro de Innovación Financiera del CONASSIF, de 2022 [V]. Un descargo de «no respondemos» no protege si la cuenta sale mal (Ley 7472, art. 42, fuente secundaria) [V].
6. **Promesa nueva:** un coach en el servidor trata tus datos (Ley 8968); en el teléfono no. «No recibimos comisiones» deja de ser cierto si una cooperativa paga licencia y el coach la nombra.

## Lo que tenés que decidir

1. ¿Lo siguiente es «¿Te alcanzó?»? ¿Por período de pago o por semana?
2. ¿Hogar con 5 parejas en un teléfono o en papel **antes** del servidor?
3. Reparto por defecto: ¿según lo que gana cada uno (sugerido, sin estudio) o preguntar sin sugerir?
4. ¿«Lo mío» privado por defecto? (Sugerido.)
5. Coach: ¿entran las 4 reglas de arriba y queda fuera felicitar?
6. **Regla de PRO:** dice que PRO nunca toca «el respaldo», y PRO-IDEAS lo pone como PRO [V]. Hay que reescribirla antes de cobrar.
7. ¿Consulta al CIF del CONASSIF antes de cobrar? ¿Quién la firma?
8. ¿Arreglo el CSV y probás la descarga esta semana?

## Fuentes clave

- **Resúmenes oficiales abiertos (RePEc, NBER, AEA):** Carlin y otros; Stango y Zinman; Chak y otros (FCA, pagó el ensayo); Medina (datos de una fintech); Seira y otros (también el apéndice); Olson y otros; Keys y Wang; Gathergood y otros; Grubb y otros (coautores de la FCA). Académicos; casi todo de EE. UU., Reino Unido, Islandia y México.
- **Abiertos completos:** BIT y MAS 2018, PDF (consultora; elecciones hipotéticas). CFPB 2016 (agencia de EE. UU.; financió el estudio). SUGEF, APNFD 2023 (regulador tico). Prensa tica 2021–2026 (voceros con interés).
- **Sin abrir (bloqueados), no usados para decidir:** Irrational Labs (consultora), Lukas y Howard, Howard y otros, NEFE.

Nada de esto es un ensayo en Costa Rica.

## Cómo llegué aquí

- **Supuse** que decidís qué entra después de la beta y qué necesita servidor; por eso ordené por «qué se puede ya».
- **Pesé más** el veredicto y lo abierto. A sale peor que B porque se apoyaba en estudios que nadie abrió.
- **Dudas:** las horas son mías; lo legal no tiene la ley abierta; lo del enlace en iPhone es probable, no probado.
- **Sesgos:** prefiero pantallas cortas y cambiar poco; puede que subestime cuánto detalle quieren las parejas.
