# Revisión independiente del research del 7 oct (bienvenida, arte, personaje, pantallas, app nativa)

> Nota: este informe cita `cruces.md` con la numeración anterior al renumerado del 7 oct (17 = Navidad, 19 = iOS 27; hoy son 19 y 17).

Revisor: `revisor-entrega` (regla 12). Solo leí y medí; no cambié nada del paquete salvo este archivo. Todo lo que probé con `curl` salió de la red del entorno, en vivo, el 7 oct.

**Veredicto: no se entrega todavía.** Hay 2 bloqueos de una o dos frases cada uno, ambos en `para-wilmer.md`. Con eso arreglado y los puntos de «Arreglar» que tocan `para-wilmer.md` y `SINTESIS.md`, se puede entregar diciendo lo que no se pudo comprobar (última sección).

---

## Bloquea

### B1. La corrección que la coordinación agregó sobre `data_hint` es falsa, y `para-wilmer.md` la repite dos veces
- **Qué dice el paquete.** `SINTESIS.md` l.45 («[Agregado por la coordinación, comprobado en el código de la v7.57:] el problema ya existe en la app: `data_hint`, en Ajustes, dice «Se guardan solo en este celular…», y eso también es falso con el respaldo encendido [V código]»). `para-wilmer.md` l.17 (punto 6 de «Lo esencial»: «Lo dice hoy la app, en Ajustes… [V código v7.51 de `app/` y v7.57]») y l.52 (decisión 8: «cambiar «se guarda solo en este celular» por una frase para cada caso»).
- **Qué dice el código.** Con el respaldo encendido, Ajustes **no** muestra `data_hint`. Muestra `data_hint_sync`.
  - `app/index.html`, copia sin `const WEBP=`, l.1923: `<p class="hint">${t(SY?'data_hint_sync':'data_hint')}</p>`. `SY` es el respaldo (`let SY=null`, l.1936).
  - `data_hint_sync` = «Además del respaldo automático, podés descargar un archivo de respaldo cuando querás.» (EN: «Besides the automatic backup, you can download a backup file whenever you want.»).
  - Lo mismo en la copia v7.57 (`scratchpad/maq-v757/index.sinwebp.html` l.2634).
  - El spec ya lo pide: `docs/HOMECOMING-v7-SPEC.md` l.662 (««Tus datos» con respaldo encendido dice: «Además del respaldo automático…» (hoy dice «Se guardan solo en este celular», que deja de ser cierto)»).
- **Consecuencia.** «Se guardan solo en este celular» solo sale con el respaldo apagado, y ahí es verdad. La decisión 8 de `para-wilmer.md` le pide a Wilmer arreglar algo que ya está arreglado. Y la marca [V código] está puesta sobre una afirmación que el código desmiente (lo registraría la regla 12 como error de «verificar mirando una sola cosa»).
- **Dónde sí hay una promesa suelta** (para que el arreglo diga algo verdadero):
  - `app/guia.html` l.4 («Tus números se quedan en tu celular; nadie más los ve.») y l.11 («Todo vive en tu celular.»). Hoy son ciertas porque el respaldo no se ofrece a la beta; dejan de serlo el día que se ofrezca.
  - `ob_privacy` en inglés, en la bienvenida: «Your financial entries stay on this phone.» (cierta en ese momento).
  - `px_priv` de la maqueta M («Sin cuenta. Tus datos se quedan en tu teléfono.», apagada en `bienv-1..3`).
- **Arreglo propuesto.**
  - `SINTESIS.md` l.45: quitar el bloque «[Agregado por la coordinación…]» y poner «Ajustes ya cambia la frase con el respaldo encendido (spec 6j l.662; `data_hint_sync`). Lo que sigue sin condición: `app/guia.html` l.4 y l.11, y `px_priv` de M».
  - `para-wilmer.md` l.17: «Ajustes ya lo dice bien con el respaldo encendido. Lo que se queda corto es la guía de prueba (`guia.html`) y `px_priv` de la maqueta M, y las etiquetas de las tiendas.»
  - `para-wilmer.md` l.52: cambiar el sujeto de la decisión: «guía de prueba, `px_priv` y etiquetas de tiendas», no «se guarda solo en este celular».
  - `para-wilmer.md` l.3 y «Cómo llegué aquí»: ya no son «tres correcciones», son dos más una retirada.

### B2. `para-wilmer.md` recomienda `yp-1` justo después de decir que no se elija ninguna frase, y `yp-1` trae la frase falsa
- `para-wilmer.md` l.41 (decisión 1): «Recomiendo no elegir ninguna frase de «Ya pagué» todavía». l.46 (decisión 2): «Mientras tanto, recomiendo `yp-1` (24)».
- `yp-1` **es** la frase F1 con otra distribución. `maquetas/M/NOTAS.md` l.63: «`yp-1` | Monto grande arriba; … **una frase viva** … | F1». Y l.73: F1 = «Pagaste ₡140,000: ₡17,000 de intereses y ₡123,000 que bajan tu deuda.»
- Peor: la revisión de la maqueta M (`maquetas/M/REVISION.md`, commit 7318b53, 19:10, posterior a `para-wilmer.md`) halló que `yp-1` abre con **«Pagaste ₡140,000 y todo baja tu deuda»** por defecto en una tarjeta (el campo de intereses arranca en 0), y que en un préstamo las frases F2 a F4 son falsas por defecto con las pólizas ya llenas. Su veredicto sobre M es «no se entrega todavía».
  - **Estado a las 19:24 (cambios sin commit de otro proceso, ver A8):** `maquetas/M/index.html.patch` ya trae «F1 no dice nada hasta que la persona toca o escribe en intereses». Eso tapa el «todo baja tu deuda» al abrir. No arregla lo de fondo: después de tocar, F1 sigue partiendo el pago en «intereses» y «lo que baja», que es falso con una comisión.
- Wilmer puede leer «recomiendo `yp-1`» como «aprobá F1». Es la regla 10 (matemática).
- **Arreglo propuesto.** En `para-wilmer.md` l.46: «Mientras tanto, la disposición de `yp-1` (monto grande y fecha como píldora), **sin su frase F1**, que es la que dice «todo baja tu deuda» al abrir.» Igual en `SINTESIS.md` R1(e) y decisión 24. Citar `maquetas/M/REVISION.md` en `SINTESIS.md` (tabla «Qué ya hizo M»), que hoy dice que M «no pasó por revisor-entrega».

---

## Arreglar

### A1. «Apple dice «should», no «must»» deja afuera el «must» (alto)
- `para-wilmer.md` l.19. Fuente primaria, leída hoy con `curl https://developer.apple.com/app-store/review/guidelines/`:
  - 3.2.1(viii): «…money management **should** be submitted by the financial institution performing such services **and must have necessary licensing and permissions** in the locations where you make them available.»
  - 5.1.1(ix): «…or that require sensitive user information **should** be submitted by a legal entity that provides the services, and not by an individual developer.»
- `F8-captura.md` l.225 lo dice bien («should» para quién presenta, «must» para las licencias). `cruces.md` 20, `SINTESIS.md` decisión 50 («las dos guías de Apple dicen «should»») y la fila «Verbos modales» de §6 lo resumen sin el «must». `para-wilmer.md` además corta el «pero» de la decisión 50 («pero un rechazo real por 5.1.1(ix) escribió «must»»).
- Es el mismo error que `SINTESIS.md` §6 registra como lección («traducir el modal tal cual y citar la cláusula completa»).
- **Arreglo.** `para-wilmer.md` l.19: «Apple usa «should» para quién publica y «must» para tener licencias y permisos; en un rechazo real por 5.1.1(ix) escribió «must». Hay 5 planificadores de deudas publicados por personas, uno en la tienda de Costa Rica [V\*]: son sobrevivientes, no prueba.» Corregir igual `cruces.md` 20 y `SINTESIS.md` decisión 50 y §6.
- Además: la tabla de los 5 (`F7-nativa.md` l.106–113) no trae ni un enlace; no se puede reproducir.

### A2. Se le atribuye a Wilmer «el 14 px» y se le atribuyen defectos a los escépticos que no tienen
- `SINTESIS.md` l.19, l.124, decisión 33 y §7; `F3-pantallas.md` l.11 y l.423 dicen «14 es tu preferencia». `LENGUAJE.md` lo lista bajo «Abierto», con la cita de Wilmer: «la barrita a 18 px es bien, tal vez a 14 o queda rara?». `M-brief.md` l.65 lo trata como pregunta. `M/REVISION.md` halló que las barras de v7.57 miden 8, 8 y 6 px y que el «14» sale de la ronda K. Wilmer dijo «unos cuantos px más» (ESTADO l.90).
- La decisión 33 recomienda «14, no 18» sin decirle que él dijo que 18 «es bien».
- `para-wilmer.md` l.104: «Los escépticos tienden a defender lo ya aprobado (el tarrito, el 14 px)». Tres errores: (1) el 14 no está aprobado; (2) `SINTESIS.md` §7 atribuye esa tendencia al investigador de F6, a F5, a M y a la propia síntesis, no a los escépticos; (3) los escépticos declaran el sesgo contrario (`escepticos/F6-personaje.md` l.164 y `escepticos/F5-arte-tico.md` l.196: «vine a refutar… veo agujeros donde el informe solo fue prudente»).
- **Arreglo.** Donde diga «tu preferencia», poner «la ronda K lo puso en 14; vos preguntaste por 18 y 14». En `para-wilmer.md` l.104: «El investigador de F6, F5 y la maqueta M tienden a defender lo ya aprobado (el tarrito), y yo también. Los escépticos, al revés: ven agujeros donde el informe solo fue prudente.»

### A3. «Preferencia de Wilmer de no suponer su religión» no tiene fuente
- `cruces.md` 17 y `F5-arte-tico.md` l.163: «Responde a la preferencia de Wilmer de no suponer su religión».
- `grep -i religi` en `ESTADO.md`, `BITACORA.md`, el spec y `CLAUDE.md`: 0 resultados. El escéptico de F5 (l.155) dice solo que la decisión de la Navidad no consta, no que exista esa preferencia.
- **Arreglo.** Quitar la frase, o citar el mensaje de Wilmer si existe.

### A4. «A 390 × 844 cabe, justo, con el área segura» ignora los 47 px de arriba (el mismo error que `ESTADO.md` 7b, fila del 7 oct)
- `SINTESIS.md` l.53; origen `F5-arte-tico.md` l.152. La tabla del escéptico da el botón de B1 en 740–790 sin áreas seguras. La cuenta [I] solo resta los 34 px de abajo (844 − 34 = 810 > 790).
- Con la app instalada, la regla de `ESTADO.md` (fila «Las tablas «sin bajar»…») suma también 47 px arriba: 790 + 47 = 837 > 810. No cabe por unos 27 px. Sigue siendo [I] y no comprobado en iPhone, pero el sentido de la cuenta es el contrario.
- **Arreglo.** «A 390 × 844 con la app instalada, la cuenta [I] da 837 contra 810: no cabe. No comprobado en iPhone.»

### A5. Marcas que suben o se pierden
- **`[V*]` significa dos cosas.** `LEEME.md` y `F1`/`F7`: «leído con una herramienta que resume». `F8-captura.md` l.26: «visto en un recorte guardado o leído de un informe previo». `SINTESIS.md` usa la primera definición para todo. Arreglo: separar (p. ej. `[V-img]` y `[V-prev]` en F8, como ya hace el escéptico de F8) o aclarar en `SINTESIS.md` que en F8 se refiere a recortes.
- **«27 px» ([I]) pasa a [V].** `F5-arte-tico.md` l.204: «[I, aritmética; no comprobado en pantalla]»; el 28 % es un parámetro de un prompt que nadie corrió. `cruces.md` 8 lo marca [V] y `SINTESIS.md` R6 «[V escéptico, aritmética]». El 96 × 72 sí es [V] (`.card-art{float:right;width:96px;height:72px…}` en `app/index.html`). Arreglo: «96 × 72 [V]; casa de 27 px [I]».
- **`para-wilmer.md` l.10:** «La fauna no es un cliché; evitarla es un gusto de marca [V prensa]». `SINTESIS.md` R4 marca «Fauna Tica» [V\*] (Delfino) y la conclusión «objetos, no fauna» [I]. Y la primera frase del mismo punto («Lo tico que se sostiene son objetos de barrio») es la que el escéptico de F5 bajó («la conclusión pasa del dato», `escepticos/F5-arte-tico.md` l.34): hay una nota de 2015 sobre souvenirs para viajeros y fotos. Arreglo: «Una corriente de diseñadores (2014–2015, de San José, para viajeros) prefiere objetos de barrio a la fauna [V prensa]. Que sea lo que suena tico hoy no está probado [I].»
- **Cleo y la FTC.** `SINTESIS.md` R5(7): «Cleo y Dave son financieras con personaje y problemas de transparencia» sin marca. `F2-tarrito.md` l.281: la sanción de Cleo es [NV] (ftc.gov bloqueado) y Dave [V terciaria]; l.88: Cleo «no tiene mascota dibujada». Arreglo: marcar y cambiar «con personaje» por «con voz de marca».
- **«Frascos» y «tarritos».** `para-wilmer.md` l.12: «Los ticos guardaban la plata en frascos, y las primeras alcancías de banco eran «tarritos»». Lo leí en La Nación 2023: «vasijas, cajitas de metal, frascos y cualquier recipiente…» y «cajitas fuertes, tarritos o cajas de seguridad». La misma nota dice que «cuando uno piensa en hacer un ahorro piensa en el tradicional chanchito de barro». Las citas son exactas, pero son listas de cuatro o cinco objetos y la raíz del chanchito es más fuerte. Arreglo: citar las listas completas y decir que el chanchito tiene la raíz más clara.

### A6. `SINTESIS.md` decisión 17 mezcla dos «C1» y contradice a F5
- Decisión 17: «Recomiendo el de hitos (C1)». En F1 los candidatos son 1 acera, 2 carreta, 3 quebrada (`F1-bienvenida.md` l.508–510, y su recomendación es probar el 1 y el 2). El «C1» de F5 es el camino de lastre con cinco hitos, que F5 marca «no usar todavía» (`F5-arte-tico.md` tabla de prompts) y que pide un hueco que no existe. `SINTESIS.md` R6 dice además que la acera «no es nuevo».
- **Arreglo.** Decir cuál: «imagen de prueba de la acera (F1-1) y de la carreta (F1-2); el camino de cinco hitos (C1 de F5) espera el hueco grande».

### A7. F2 no cierra con «Cómo llegué aquí», y pide abrir un host que no sirve
- `F2-tarrito.md`: sin sección «Cómo llegué aquí» (F1, F3, F4, F5, F6, F7 y F8 sí; el archivo termina en «Preguntas para Wilmer»). Tampoco la tiene la nota cruda. Regla de `CLAUDE.md`.
- `F2-tarrito.md` l.403 (pregunta 9) pide habilitar `journals.sagepub.com`; `hosts-bloqueados.md` §4.2 dice que da 403 desde el propio sitio y que abrirlo no ayuda (lo comprobé: 403).

### A8. La maqueta M cambia mientras se revisa: las leyendas de las imágenes quedan desfasadas
- `git status` a las 19:24 muestra sin commit, y no por mí: `finerd/imagenes/m-deudas.jpg`, `m-noche.jpg`, `m-yapague-frases.jpg`, `m-yapague-opciones.jpg` y `maquetas/M/index.html.patch` (otro proceso arregla M tras `M/REVISION.md`).
- `m-yapague-frases.jpg` es la imagen que `para-wilmer.md` l.25–26 y `SINTESIS.md` l.34–35 muestran. La versión de las 19:24 ya no tiene el cuadro «F1 con intereses en 0 … «Pagaste ₡140,000 y todo baja tu deuda»»: ahora dice «F1 al abrir (sin tocar intereses)» y no trae frase. Las leyendas («F1 con intereses en 0 (abajo a la derecha) dice «todo baja tu deuda»», `SINTESIS.md` l.35) quedan falsas en cuanto se haga el commit. Lo que vi y describí antes (seis cuadros, el sexto con «todo baja tu deuda») es la versión de las 19:07.
- **Arreglo.** Después de que termine el arreglo de M: releer la imagen y reescribir las dos leyendas, y volver a mirar B2 contra el parche nuevo. Mientras tanto, no publicar la página de claude.ai con esa imagen.

### A9. Lo que se dice de pruebas, M y registro quedó viejo o corto
- **61 pruebas.** El conteo es cierto para esta rama (24 `.py` en `pruebas/`, 23 con Playwright, más 38 en `pruebas/v751/`: lo conté). Pero la tabla de `SINTESIS.md` §4 lo presenta como «el repo», y varias medidas salen del prototipo v7.57. En `origin/proto/l-cambiar` hay 40 `.py` (36 con Playwright) más 38 = 74. Arreglo: «61 en esta rama (v7.51); 74 en `proto/l-cambiar` (v7.57)».
- **«Este informe no pasó por revisor-entrega»** (`SINTESIS.md` §9) y **«cuántos hosts bloqueados hay»** como duda (`SINTESIS.md` §5, punto 10): los dos quedaron resueltos después. Hosts: 341 cerrados, 19 que pasan (ver abajo).
- **Registro de errores.** `SINTESIS.md` §6 dice que la coordinación «aún no ha anotado» los 11 errores. `ESTADO.md` §7b no los tiene (la regla del JSON está en §7, no en la tabla). Regla 12: van al registro. Candidatos que agrego yo: B1 (verificar mirando una sola cosa), A2 (atribuir a Wilmer una preferencia que no dijo), A4 (áreas seguras otra vez).
- **Charlie.** `cruces.md` 4: «tiene un pingüino… y la compró Chime» (presente, una sola versión). `SINTESIS.md` R5 tiene las dos versiones y el tiempo pasado. Alinear `cruces.md` 4 y `F2-tarrito.md` l.8.
- **`cruces.md`:** la numeración salta (…15, 18, 19, 16, 17, 20…). Se puede leer, pero otros archivos citan «cruces 16» y «cruces 17».

---

## Notas

1. **Las 10 decisiones y lo que dejan afuera.** Los números coinciden con `SINTESIS.md` §3 (comprobé las diez). Faltan dos cosas que pesan:
   - **Decisión 14 (regla 8: ¿recortar y ordenar capas generadas cuenta como «integrar»?).** Las decisiones 3 y 6 de `para-wilmer.md` («piezas sueltas», «el código las coloca») dependen de ella y no la mencionan.
   - **R12 (la carga del archivo).** Medido en Chromium: botones a los 3,4 s con 10 Mbps y a los 19 s con 1,6 Mbps, y 0,9 s sin el arte (`F1`/`escepticos/F1`). Toca a la beta de hoy, y `CLAUDE.md` ya lo lista como pendiente. `para-wilmer.md` no lo nombra.
   - Tampoco aparece R9 (consejos): 3 frases que salen sin que haya un pago y la frase 5 que vence en enero de 2027 (comprobé las frases 5, 14, 36 y 48 en `frases-consejos-v757.md`). Es barato y está marcado «ya».
2. **«Probar con 5 personas» se repite en casi todo** (decisiones 1, 3, 8, 21, 22, 29, 35 y R9, R10, R11). Son al menos nueve pruebas distintas. `para-wilmer.md` no dice cuántas son ni que cinco personas no alcanzan para «quién gana» (R5 lo admite: «sirve para descartar»). Convendría una línea: qué se puede y qué no se puede concluir con cinco.
3. **«Ya pagué», qué se arregla y qué no.** El consejo 1 de la app (`frases-consejos-v757.md` l.1: «Los intereses y las pólizas no bajan tu deuda… anotá solo lo que fue al capital») tiene el mismo corte que las frases de M y no menciona comisiones. `SINTESIS.md` lo cita como respaldo del uso de «capital» (R1(d)) sin decir eso.
4. **La cuenta de las 14 horas.** `SINTESIS.md` R1: «unas 14 horas y no 17». `F4-caminos.md` l.190 dice «entre 14 y 15 horas a ₡8.382 la hora» (121.400 ÷ 8.382 = 14,48). Mejor dejar el rango.
5. **Porcentajes de la casa.** El 17 % y el 24 % son de área (331 × 172 y 390 × 203 contra 390 × 844). En alto son 172 → 203 px: +31 px. Dicho así, «La casa a todo el ancho no da más arte» se entiende mejor. `para-wilmer.md` l.9 dice «no al 40 %»: ese 40 % era un error del primer borrador que Wilmer nunca vio. Sobra.
6. **Duolingo.** `SINTESIS.md` R5: «en mayo quitó todos sus videos tras el enojo de usuarios que terminaron sus rachas en protesta». Wikipedia (leí la página): el enojo era por la decisión de «AI-first» y el reemplazo de contratistas, no por la mascota. Falta la causa.
7. **Imágenes con personas.** El moodboard (`f5-moodboard-tico.jpg`) trae fotos de prensa con personas identificables (pulpera, pintor de carreta, caminantes). Está rotulado «referencia interna». Si va a la página de claude.ai, que sea privada, y decir «no comprobado en el visor de claude.ai» (ESTADO 7b, fila del 5 oct).
8. **Nombres de personas en `F7-nativa.md` l.106–112** (los vendedores de 5 apps). Es dato público de la tienda, pero lo que importa es «persona natural»; los nombres sobran.
9. **`SINTESIS.md` mezcla «Wilmer dijo» (§4) con «vos» (resto).** No es un error de fondo.
10. **Voseo y forma.** Revisé `para-wilmer.md`, `SINTESIS.md`, `LEEME.md` y `hosts-bloqueados.md`: sin tuteo. `para-wilmer.md` cierra con «Cómo llegué aquí».
11. **Sesgo que el paquete sí nombra y que se confirma:** casi todo lo tico sale de San José y de 2014–2015; todo lo visual sale de Chromium y WebKit de Linux.

---

## Comprobé y está bien

- **`SINTESIS.md` = copia de `reports/Bienvenida arte compañero y hojas.md`.** `diff` completo: solo cambian la línea de aviso inicial, 5 rutas de imágenes y 15 rutas de enlaces. Todas resuelven (M, LENGUAJE, vanguardia, servidor, `m-yapague-frases.jpg`).
- **Cifras de la casa.** 1.410 × 734 → 1,92:1; 390 × 734/1410 = 203 px = 24 % de 844; 172 px = 17 % de área; B1 sube el arte 255 → 425 (+170 px) y deja la casa 9 % más chica (299/330 = 0,906). Origen: `escepticos/F1` y `escepticos/F5`, copiado bien a `cruces.md`, `SINTESIS.md` y `para-wilmer.md`. A 375 × 667 y 360 × 740 el botón de B1 queda en 784 y 765 (fuera). Medido en Chromium sin áreas seguras (ver A4 para 390 × 844).
- **96 × 72 px.** `.card-art{float:right;width:96px;height:72px…}` y `art('lamp')` aparece una sola vez (en la hoja del camino).
- **Comisiones y cargos.** Bajé los dos PDF y los pasé por `pdftotext`. Popular: pago de contado «más los intereses de financiamiento y las comisiones o cargos»; BCR: pago mínimo «amortización al principal… más los intereses de la tarjeta, las comisiones y los cargos vigentes». Código: `shPay` solo muestra «Pólizas y cargos incluidos» (`pIns`) si `debtType(d)==='loan'`. `pay_hint` de hoy: «Tu comprobante los muestra. Solo el resto baja la deuda…».
- **La noche de `noche_nueva.py`.** Copié `convertir()` sin tocar el repo y pasé colores: rojo (200,40,40) → (255,140,125) salmón; verde (40,140,60) → (211,255,202) menta pálido; gris (140,140,140) → (247,242,230) casi papel. La tinta y el índigo pasan a sus valores de noche. Coincide con `cruces.md` 6.
- **Las dos «correcciones» falsas de F8.** Abrí la ficha de Effective Expenses (`apps.apple.com/us/app/id6677000206`): el `<li>` de la 2026.4.0 (20 abr) trae «Added support for automated import of Apple Wallet transactions via Shortcut and App Intents»; la 2026.7.0 (9 jul) dice «iPad support, Bugfixes». Ficha del BN Móvil (id1083667456): 98.1 (18 ago) «Mejoras en la autenticación y en las notificaciones de transacciones»; 98.2 (10 set) es otra cosa. Las seis versiones entre el 4 jun y el 3 oct también cuadran (96.8, 97, 98, 98.1, 98.2, 98.3). La regla del JSON de la ficha está en `ESTADO.md` §7 (l.166).
- **Pruebas.** 24 + 38 = 62 `.py`; 23 + 38 = 61 con Playwright. Cierto para esta rama (ver A9).
- **Peso.** `app/index.html` = 5.333.692 B; `proto/l-cambiar` = 5.467.509 B (exactos).
- **Las tres «correcciones de la coordinación».** (1) `support.google.com` y `support.apple.com` dan 200 con `curl`; Wilmer los abrió el 6 oct (`finerd/hosts-bloqueados.md` l.7). Cierta. (2) `data_hint`: **falsa** (B1). (3) La regla del JSON de la ficha está en `ESTADO.md` §7 y `SINTESIS.md` no copia los datos falsos: cierta.
- **La Nación 2023.** Leí la nota en vivo: las dos citas de «frascos» y «tarritos» son exactas; el pie «quizá la imagen de la alcancía de chancho más conocida» es de la foto de Castro. **La Nación 2015 (Holalola):** la cita «ranas de ojos saltones, tucanes, mariposas morpho, o el volcán Arenal en llamas» es exacta (ver A5 sobre «regalos para viajeros»).
- **HIG de hojas.** Leí el JSON del sitio: «Display only one sheet at a time from the main interface» y «The Cancel (or Close) button… common in most sheets».
- **Android settings.** «For 15 or more settings, group related settings under a subscreen».
- **Duolingo en Wikipedia.** «end their learning streaks in protest» y «took down all videos from both channels» están (el escéptico de F6 tenía razón sobre el de F2).
- **R9.** Frases 5, 14, 36 y 48 (tope legal 36,48 % / 30,11 %; las tres de pago reciente).
- **Población.** 500.166 + 470.383 + 412.808 = 1.383.357 = 27,4 % de 5.044.197.
- **Prompts de F5.** 4 primero, 6 después, 2 reescribir, 6 no usar: coincide con la tabla de F5.
- **`hosts-bloqueados.md`.** Probé los 360 hosts, no 15, con el mismo `curl -sS -o /dev/null -m 15 -w '%{http_code}'`:
  - Total 360 únicos; 349 si se juntan `www.x` y `x` (11 pares).
  - 341 dan `000` con CONNECT 403 (cerrados) y están todos fuera de la sección 4. Los 15 de la sección 2 dan `000`, y los 15 de `para-wilmer.md` son exactamente esos, en el mismo orden.
  - Los 19 de la sección 4 coinciden uno por uno: 7 con 200, `github.com` 400, `discussions.apple.com` 301, 8 con 403 del sitio, `link.springer.com` 303 y `www.bncr.fi.cr` `000` (CONNECT 200 y el sitio corta; con `-v` lo vi). 326 de la sección 3 = 13 + 30 + 23 + 23 + 14 + 14 + 26 + 17 + 57 + 49 + 20 + 12 + 9 + 19.
  - De los 341, 44 ya estaban en la lista del 5 oct (47 en mi extracción; los 3 de diferencia son los que ese archivo daba por «respondieron»).
- **`LEEME.md`.** Existen todos los archivos que nombra (salvo este). 129 JPG en `imagenes/`, ninguno pasa de 400 KB (el mayor, 383.603 B). Todas las imágenes citadas existen (las de `maquetas`/`finerd` están en `2026-10-05/finerd/imagenes/`). «No se tocó `app/`, `pruebas/`, `servidor/`, `arte/`, el spec»: `git log --since=2026-10-07` sobre esas rutas y `CLAUDE.md`, vacío.
- **Contenido perdido de las notas crudas a F1–F8:** ninguno. Comparé URLs (todas están; F6 y F7 «faltan» una por un paréntesis o un punto al final), imágenes y encabezados (solo cambian títulos y «Cited Findings» → «Hallazgos citados»). Los informes casi duplican el tamaño porque agregan correcciones, no porque cambien lo original.
- **Tachados con «[corregido: …]» contra su escéptico.** F8: Effective Expenses, BN Móvil, «deben» → «should/must» (todo igual al escéptico, y las dos primeras repetidas por mí contra la tienda). F5: Aguirre (`escepticos/F5` fila 1, 28 nov y no 29), libreta de fiado (fila 4), «un verde o un gris se convierte mal» (fila de la noche; lo repetí). F2: peso del tarrito (`escepticos/F2` fila 12: 5.333.692, 406.910 y 437.212 B), Puerquito (monóculo, 29 calificaciones en CR; `cruces.md` 3), cinco familias. Todas calzan.
- **Ningún nombre de modelo de IA** (solo ChatGPT, «OpenAI cookbook» como fuente, y «claude.ai»/`CLAUDE.md`/la rama como lugares y archivos). Nada del Excel ni de apellidos de Wilmer. Nada de `const WEBP=` con contenido (el escéptico de F1 cuenta que imprimió 260 caracteres; en ningún archivo hay base64). Las fotos de prensa están como referencia interna. `para-wilmer.md` cierra con «Cómo llegué aquí».
- **Nada en `main`.** La rama es `claude/investigacion-finerd`; `origin/main` sigue en «Update README.md».

---

## No pude comprobar

- **Nada en iPhone, Android, con personas ni en ChatGPT** (lo dice el paquete; yo tampoco). **No comprobado en el visor de claude.ai** (todavía no hay página).
- **Foro de Apple 703944** (el rechazo que escribió «must»): la página pide verificación humana; no la pude leer. La decisión 50 depende de eso, con marca [V\*].
- **Medina (RFS 2021):** no hallé la URL; la cifra (−14 % mora, +9 % sobregiro) queda como la dejó el escéptico de F4.
- **Charlie** y otros [R] de prensa: los hosts están cerrados.
- **Los 5 planificadores de la App Store** (`F7-nativa.md` §5): la tabla no trae enlaces ni ids y no pude ubicar las fichas.
- **iOS 27 (14 set 2026) y Android 17 (junio)** (`cruces.md` 19): mi conocimiento llega hasta junio de 2026. Vi «Android 17» en el menú de developer.android.com, nada más.
- **El «must» de Google para cuentas de organización** y todo lo de `play.google`: sigue [R].
- **Lo que no abrí:** las 8 hojas de «Tabla de imágenes» de cada F, las secciones 3, 4 y 7 de F7 y los 18 prompts de F5 (el escéptico tampoco los revisó, `SINTESIS.md` §7).
- **Cifras de pantalla** (24 %, 17 %, 170 px, 51 px): reproduje la aritmética, no volví a medir la app en Chromium.
- **`maquetas/M/REVISION.md`:** lo leí solo hasta el hallazgo 8. El parche de M cambia en este momento (A8); no corrí M ni comprobé que los arreglos funcionen.

---

## Cómo llegué aquí

- **Supuse** que lo que importa es lo que Wilmer va a leer primero (`para-wilmer.md`) y lo que decide (`SINTESIS.md` §3). Empecé por ahí y por lo que el paquete mismo dice que hay que revisar (las tres correcciones de la coordinación, las dos de F8, los números de la casa).
- **Pesé más** lo que pude abrir en la fuente en vivo (Apple, La Nación, Wikipedia, PDF de bancos, App Store, `curl` a los 360 hosts, el código de la app) que lo que dice un informe sobre otro.
- **Dudas.** B1 es el hallazgo del que estoy más seguro (código y spec lo dicen). A1: el «must» de 3.2.1(viii) es del texto de Apple de hoy; lo que Apple haga con él en un rechazo no lo sé. A2 y A3 son «no encontré la fuente», no «no existe»: Wilmer pudo decirlo en una conversación que no está en `docs/`.
- **Sesgos.** Vine a refutar y eso me hace ver agujeros donde el paquete a veces solo fue prudente: casi todo lo que dice el paquete es cierto, y lo dejé en «Comprobé y está bien» con la misma extensión que los errores. No miré lo que ninguno miró. Soy el mismo tipo de modelo que escribió buena parte del paquete: puedo compartir sus puntos ciegos (por ejemplo, la lectura de «preferencia» o de «lo tico»).
- **Skills (regla 11).** No cargué ninguno: el entregable es un `.md` en el repo; `docs`, `artifact-design` y los de gráficos no aplican.
