# F5 · Dirección de arte tica: referencias, escenas y paquete de prompts (con las correcciones del escéptico)

7 oct 2026. Informe final del frente F5. Marcas: [V] fuente primaria leída · [R] solo resumen del buscador · [I] inferencia · [NV] no verificado.

- **De dónde sale.** De las notas del investigador (`research_notes/Bienvenida arte compañero y hojas/arte-tico.md`: unas 15 000 palabras, 20 imágenes, 18 prompts). Quien aplicó las correcciones no abrió fuentes ni miró imágenes nuevas: las marcas son las del investigador y las del escéptico.
- **Revisión.** Un escéptico (`escepticos/F5-arte-tico.md`) entregó 12 hallazgos numerados, más la revisión de los 18 prompts, de la prueba de apilar y restar, del chanchito, del sesgo regional y 9 omisiones. Se aplicaron los 12 y todo lo demás. De `cruces.md` se aplicaron los puntos 1 a 9, 18 y 19; los otros no tocan a este frente.
- **Cuatro correcciones que cambian decisiones.** (1) La «cita directa» de Priscilla Aguirre es narración de la periodista. (2) La libreta de fiado «sin vergüenza» estaba incompleta: la misma fuente la cuenta también como último recurso; «lo más tico para una app de deudas» es [I] sin probar. (3) B1 no agranda la casa (queda un 9 % más chica) y empuja «Empezar» unos 170 px: sale de la primera pantalla en 375 × 667 y 360 × 740; C1 no se lee en el hueco de 96 × 72. (4) El paquete de capas (T0) pide piezas que calcen al píxel y la prueba de apilar y restar no ve lo que queda escondido.
- **Otras correcciones.** La Luisa deja de ser «el retrato más fiel» (proyecto patrocinado por una inmobiliaria). «Lo tico no es fauna» pasa a decisión de gusto y de marca. La «decisión de Wilmer» sobre la Navidad no consta en ningún registro. El barro natural es terracota café, no durazno. PNG-8 se quita de las opciones. En el Caribe no vale «verano e invierno».
- **Un conflicto entre revisiones.** El escéptico de F5 vio lentes de sol sobre la frente en el ícono de Puerquito; el de F6 y `cruces.md` 3 dicen que el ícono no lleva lentes (cejas gruesas; monóculo solo en las metas). Se sigue `cruces.md`; no se reabrieron las capturas. [Verificado 7 oct: las dos lecturas son ciertas según el tamaño. En el ícono de 512 px hay dos manchas marrones planas sobre la frente, sin puente, marco ni brillo: no son lentes, pero a tamaño de ícono (200 px) se leen fácil como lentes de sol levantados. `cruces.md` 3 acierta en el detalle y el escéptico de F5 en la impresión a tamaño de pantalla de inicio. Lectura visual y subjetiva.]
- **Prompts.** De 18: 4 probar primero, 6 probar después, 2 reescribir antes de usar y 6 no usar todavía (sección «Prompts: estado»). No se reescribió ninguno: el texto final es de Wilmer y probarlo es de ChatGPT. P1 a P3 (chanchito) dependen de dos fotos de Wilmer (amarillo con rojo y verde) que nadie vio.
- **Qué cambia con la app nativa** (`cruces.md` 1). El límite del archivo único (de ahí las cifras de ≤ 960 px) deja de mandar. Las piezas para animar pueden ir a 1170–1440 px con Lottie o Rive; para Lottie se mide en PNG, no en WebP. El hueco de 96 × 72 y el botón «Empezar» son de la web de hoy y no se midieron en nativo. La noche por capas necesita código nuevo.
- **Preguntas para Wilmer** (al final): excepción de paleta, formato de la bienvenida, hueco del camino (va al spec primero), Navidad, si ensamblar capas generadas cuenta como «integrar» (regla 8) y cuatro más.
- **No comprobado en iPhone ni en ChatGPT.** Ningún prompt corrió. Las medidas de pantalla son de Chromium de escritorio, sin áreas seguras ni barras de Safari. Nadie vio las fotos de chanchitos de Wilmer.

*Revisado por un escéptico el 7 oct con el repo y las fuentes abiertas: 12 hallazgos numerados, todos aplicados.*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VB-leyes-marcas.md`): 1 cambio (0 suben, 1 baja o es falsa).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VC-prensa-redes.md`): 8 cambios (6 suben, 1 baja o es falsa, 1 precisa sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VD-animacion-nativa.md`): 13 cambios (10 suben, 0 bajan o son falsas, 3 precisan sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VE-tiendas.md`): 6 cambios (5 suben, 0 bajan o son falsas, 1 precisa sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VF-cultura-leyes.md`): 6 cambios (4 suben, 0 bajan o son falsas, 2 precisan sin cambiar de marca).*

*Verificado el 7 oct con fuentes que Wilmer abrió (`verificacion/VG-arte-diseno.md`): 11 cambios (10 suben, 0 bajan o son falsas, 1 precisa sin cambiar de marca).*

---

## 0. Alcance, marcas y fuentes

*El «yo» de esta sección y de las secciones 1 a 7 es el del investigador, salvo donde diga «escéptico», «corregido» o «`cruces.md`».*

Fecha de las notas: 2026-10-07. Quien lee: el redactor del informe. Otros investigadores cubren los patrones de bienvenida, la evidencia sobre compañeros y las pantallas; estas notas cubren solo la dirección de arte.

**Cómo leer las marcas.** [V] = abrí la fuente con WebFetch (que la resume con un modelo chico; no leí el HTML crudo, salvo metadatos de fecha y crédito) o miré yo mismo la imagen o el código del repo. [I] = lo infiero de lo anterior. [NV] = no lo pude verificar (la página está bloqueada o solo vi el resumen del buscador). El escéptico usa las mismas marcas con más rigor: solo marca [V] lo que abrió y devolvió el texto en español entre comillas. Donde su revisión baja una marca, se dice en el lugar.

**Lo que no se comprobó.** Ningún prompt de este documento se probó en ChatGPT: [NV] en el lugar real de uso. No vi las dos fotos de chanchitos que mandó Wilmer (no están en el repo). Las páginas oficiales (UNESCO, Ministerio de Cultura, Museo de Arte Costarricense, MADC, Behance, Instagram, Wikimedia) están bloqueadas: ver «Hosts bloqueados». Tampoco se probó nada en un iPhone: las medidas de pantalla del escéptico son de Chromium de escritorio, sin áreas seguras ni barras de Safari y con la interfaz en inglés.

**Aviso posterior de Wilmer (mismo día):** «esto se va a volver un app nativo entonces no pensemos solo en web app». Cambia dos cosas: el peso del archivo único deja de mandar (aunque conviene que cada escena siga liviana) y las animaciones pueden hacerse con Lottie o Rive. Por eso agregué la sección 7 (qué capas hacen falta, con pesos medidos) y una línea «Capas para animar» en cada prompt, más un prompt de piezas sueltas del tarrito (T0) y un bloque de capas. Las cifras de «≤ 960 px» de las secciones 2 y 3 y de los prompts son para la versión web; en nativo ver la sección 7.

**Qué cambia con la app nativa** (`cruces.md` 1). Todo lo que este informe dice de los límites de la web (archivo único, hueco de 96 × 72 en el camino, botón «Empezar» en la primera pantalla) se lee como «hoy, en la PWA». Con la app nativa: el peso del archivo único deja de mandar; las piezas para animar pueden ir a 1170–1440 px; la pantalla de bienvenida y el hueco del camino se pueden rediseñar, pero cualquier cambio de pantalla va primero al spec (regla 1); el equivalente de `prefers-reduced-motion` es el ajuste de movimiento reducido del sistema [I, notas de F7]. De F7 se leyeron solo sus notas (`app-nativa.md`); no hay informe final de F7 ni de F8 en esta carpeta.

**Evaluación rápida de las fuentes.**
- La Nación (diario grande): sirve para hechos, fechas y créditos; las fotos son © del medio. Fuente principal. [escéptico] Es una sola fuente grande, de San José, y las dos notas que sostienen «lo cotidiano» (Holalola, 2014; productos de diseño, 2015) tienen 12 y 11 años.
- Teletica (noticiero): hechos básicos, buenas notas de oficios y tradiciones; sus imágenes están en un host bloqueado.
- Delfino.cr (medio digital que reproduce comunicados de instituciones): sirve para fechas y nombres; poca profundidad; el buscador lo rotula «Referencia del BCCR», no hagas caso.
- El Financiero (semanario de negocios): confiable en lo suyo.
- Wikipedia (terciaria): solo para orientar; la dejé donde no hubo mejor.
- Cuaderno de OpenAI (el repositorio de ejemplos de OpenAI, abierto en `raw.githubusercontent.com`): documentación del fabricante, fechada «a abril de 2026». No sé qué modelo usa hoy el ChatGPT de Wilmer [NV].
- Documentación de Rive (repositorio `rive-app/rive-docs`) y especificación de Lottie (`lottie/lottie-spec`), también por `raw.githubusercontent.com`: documentación de los propios fabricantes, fuente primaria; las páginas web de ambos están bloqueadas.
- **Agregadas por el escéptico (7 oct):**
  - La Nación, nota de Holalola (2014): la frase «cansada de dibujar monos y mariposas» es de la periodista (Eunice Báez Sánchez), no de Aguirre. Calidad: media. Fecha: 28 de noviembre, no 29.
  - La Nación, La Luisa (2017): los hechos son ciertos, pero el proyecto lo patrocinó Garnier & Garnier Desarrollos Inmobiliarios como responsabilidad social y las fotos llevan ese crédito. Calidad: media; solo referencia interna.
  - La Nación, direcciones (2025): crónica de un periodista argentino (La Nación de Argentina, GDA) que cuenta su desconcierto. Sirve como mirada de un visitante, no como descripción del país.
  - La Nación, 12 y 16 de mayo de 2019 (pulperías y fiado): la cita del investigador es exacta, pero copió una sola mitad (ver la sección 1).
  - Delfino 2023, con resultados del INEC (población por provincia): [V escéptico]; el censo logró solo un 61 % de cobertura, así que las cifras tienen margen.
  - OpenAI cookbook: es la guía de la API; Wilmer usa el chat, que no tiene parámetros de transparencia ni de tamaño (ver «Prompts: estado»).

---

## 1. Base visual tica: ilustradores, estudios, campañas y motivos de hoy

### Takeaway
~~Lo que los ticos reconocen hoy como «de aquí» son objetos y costumbres de barrio (rejas, zinc, pulpería con su libreta de fiado, aguacero de la tarde, direcciones por referencias, faroles del 14 de setiembre), no fauna.~~ [corregido: una corriente de diseñadores (notas de 2014 y 2015) prefiere los objetos y las costumbres de barrio (rejas, zinc, pulpería con su libreta de fiado, aguacero de la tarde, direcciones por referencias, faroles del 14 de setiembre) a los íconos de turista. La fauna sigue siendo un género fuerte del oficio local. No poner fauna en Homecoming es una decisión de gusto y de marca (no repetir el souvenir), no un hecho sobre «lo tico de hoy». Ojo: el chanchito aprobado ya trae un perezoso.] ~~Una ilustradora tica lo dijo así: estaba «cansada de dibujar monos y mariposas para representar a nuestro país».~~ [corregido: la periodista cuenta que la ilustradora Priscilla Aguirre estaba cansada de dibujar monos y mariposas para representar a nuestro país; no es una cita de Aguirre.] La casa aprobada de Homecoming ya está en ese camino.

### Cited Findings

**Ilustradores, estudios y colectivos**
- [V] Priscilla Aguirre y Wálter Calienno fundaron Holalola hacia 2013; ilustran ciudades y provincias, ~~«cansada de dibujar monos y mariposas»~~ [corregido: esa frase abre la nota como narración de la periodista («Cansada de dibujar monos y mariposas para representar a nuestro país, Priscilla Aguirre tuvo un golpe de genialidad…»); lo que Aguirre dice entre comillas es otra cosa: «estábamos cansados del modelo del estudio de diseño»], con el lema «Felizmente ilustrado en Costa Rica»; tienda en Los Yoses — [La Nación, ~~2014-11-29~~ 2014-11-28](https://www.nacion.com/revista-perfil/vida/holalola-ilustrado-en-costa-rica-felizmente/AI3DXO3NPRBLRMLO4JNJYXLLJA/story/) [corregido: nota de Eunice Báez Sánchez, 28 de noviembre de 2014, 6:43 p. m.]. Calidad de la fuente: ~~alta (cita directa)~~ [corregido: media; no hay cita directa de Aguirre sobre la fauna. Holalola nació como salida de un estudio (lacabeza, desde 2000) y vende tazas, libretas, pines, afiches y camisetas: es una marca de recuerdos con diseño [V escéptico]. Las siete provincias se completaron en el transcurso de un año [V, vía resumen]].
- [V] En la exposición «Ópera Print» (2015) su estilo se describe como detallado y colorido, escenas de «lo que se vive al llegar» al Teatro Nacional (niños y palomas, filas de boletería) — [La Nación, 2015-09-30](https://www.nacion.com/viva/cultura/exposicion-de-estampados-inspirados-en-el-teatro-nacional-lo-tinen-de-color/DMDYYRTFW5HNNE34INYAND5BAM/story/).
- [V] Miré las imágenes: los pósteres de Holalola (Cartago, Heredia, Limón, San José) son línea negra fina con un solo color de acento; el bus amarillo de Heredia, los taxis rojos de San José y el pick-up de Cartago son los «personajes» de cada ciudad (`f5-holalola-posters-ciudades.jpg`). [V imagen, escéptico] El mismo collage trae también afiches de Alajuela, del Caribe (casas de madera sobre pilotes, una bicicleta, fondo naranja) y una libreta de Guanacaste; los afiches de Cartago y Heredia traen basílica e iglesia. Ver «Sesgo regional».
- [V] 123Queso (Bárbara Roverssi) usa arquitectura art déco (Hospital Calderón Guardia, Botica Solera, Estación al Pacífico) y los mosaicos del piso de la estación; Holalola y otros se alejan a propósito de los souvenirs de ranas, tucanes, mariposas morfo y volcán Arenal — [La Nación, 2015-09-15](https://www.nacion.com/el-pais/patrimonio/productos-de-diseno-exploran-la-costa-rica-cotidiana/NBJZ2DNPXJHOXKCWIFVZREZHIQ/story/). [V escéptico, matiz] La nota dice: «En vez de ranas de ojos saltones, tucanes, mariposas morpho, o el volcán Arenal en llamas, los diseños exploran asuntos más cercanos al día a día de los ticos». La misma nota nombra a Nomellamo, que hace peluches de fauna local, y dice que el problema de muchos souvenirs es que son «genéricos». Es de 2015: tiene 11 años.
- [V] Cuatro ilustradores ticos (2019): Vicky Ramos (editorial; Premio Nacional Aquileo J. Echeverría de Dibujo 1997; más de 80 textos), María José Da Luz (personajes juguetones, formas curvas, paletas atrevidas), Leonor Parra («Fauna y flora ilustrada de Costa Rica») y Esteban López (Sipidipi, libros emergentes) — [La Nación Áncora, 2019-05-25](https://www.nacion.com/ancora/que-es-ser-un-ilustrador-estos-son-cuatro-ticos/UIE7XFBVNVDBBHB5LNFWBFSJH4/story/). Miré el collage: dos de las cuatro obras llevan tucán o perezoso, es decir, la fauna sigue siendo un género fuerte del oficio local (`f5-ilustradores-cuatro-ticos.jpg`). [V imagen, escéptico] El escéptico cuenta en el mismo collage tucán, jaguar, mono y perezoso. No sé qué obra es de quién [NV].
- [V] Edo Brenes (1985): ilustrador, escritor y animador; «Puerto Langosta» (2019), «Memorias de Limón» (2021), «Aparthotel Deluxe» (2024), «Turistas en La Habana» (2025); exposición en el Museo de Arte Costarricense del 9 de octubre al 30 de noviembre de 2025 — [Delfino, 2025-10-07](https://delfino.cr/2025/10/edo-brenes-llega-al-museo-de-arte-costarricense-con-turistas-en-la-habana-una-mirada-ilustrada-a-la-vida-cotidiana). Homenaje en la Fiesta de la Lectura 2026 (12 de setiembre) y sello propio Pulpo Press — [Delfino, 2026-09-11](https://delfino.cr/2026/09/fiesta-de-la-lectura-2026-inicia-con-homenaje-a-edo-brenes-y-nuevos-libros-para-las-bibliotecas-publicas). Su dibujo no lo pude ver [NV].
- [V] Día Nacional de la Historieta (1 de setiembre; decreto 44686-C, octubre de 2024) con el MCJ, el MADC, el Archivo Nacional y el SINABI; la muestra «Viñetas desde adentro» reúne a Quel, Gomaloca, Chabela Sancocho, ~~Condimiento~~ Condimento Sabroso y Ocho Doodles — [Delfino, 2026-09-01](https://delfino.cr/2026/09/costa-rica-celebra-el-dia-nacional-de-la-historieta-con-actividades-durante-septiembre). [Verificado 7 oct, fuente oficial [V]: la efeméride y la nota del MCJ del 1 set 2026 confirman el Decreto N.° 44686-C «promulgado en octubre de 2024» y a los organizadores (MCJ, MADC, Archivo Nacional y SINABI). La muestra es de cinco historietistas: Quel (Raquel Mora Vega), Gomaloca (Daniel Gómez), Chabela Sancocho (Chabela Lazo), **Condimento** Sabroso (Pedro Cordero; Delfino lo escribe «Condimiento») y Ocho Doodles (María José Mora); del 1 al 30 de septiembre de 2026 en el lobby del MADC, o sea que ya terminó. El ministro la llamó «un puente extraordinario entre la literatura, el diseño y la identidad costarricense».] No encontré portafolios abiertos de ellos [NV].
- [V] Ilustración de píxeles de Carlos Zhou (Colorblind Pixel) y diseño de la editorial Pupila en «Costa Rica Curiosa» (2025) — [Delfino, 2025-12-19](https://delfino.cr/2025/12/libro-costa-rica-curiosa-recopila-100-historias-insolitas-que-retratan-la-identidad-nacional).
- [V] Hugo Díaz, caricaturista (1930–2001 según el resumen del buscador [NV]): miré una caricatura grupal de 1946 en tinta china, línea gruesa y rellenos planos (`f5-hugo-diaz-caricatura-1946.jpg`); la nota es de [La Nación Áncora, 2025-11-04](https://www.nacion.com/ancora/hugo-diaz-fue-cronista-de-la-costa-rica-del-siglo/HBQSBLKWI5EE5EBDVGBH6GEE3U/story/) (solo titular y pie de foto).
- ~~[I]~~ [V, verificado 7 oct: El Observador, 31 may 2019] Priscilla Aguirre ilustró las etiquetas «Rica Inspiración» de Salsa Lizano, premiadas con bronce en los Latin American Design Awards: ~~lo vi solo en resúmenes del buscador~~ [verificado 7 oct: la nota de El Observador se leyó entera: «ilustrado por la artista Priscilla Aguirre de la marca Hola Lola… tres pilares: las tradiciones, la gastronomía y los paisajes»; ganó Bronce en la categoría Packaging (premiación en Lima), «la única firma centroamericana»; la primera temporada «se ejecutó en 2017»; el medio escribe «Hola Lola»] — [El Observador, 2019-05-31](https://observador.cr/etiquetas-de-salsa-costarricense-ganan-premio/); antes: resúmenes del buscador de [Revista Estrategia y Negocios](https://www.revistaeyn.com/empresasymanagement/etiquetas-de-salsa-lizano-ganan-bronce-en-premios-de-diseno-latinoamericano-DREN1289183) y de [La República](https://www.larepublica.net/noticia/artista-que-ilustro-botellas-de-lizano-representara-a-costa-rica-en-competencia-latina); las páginas completas no abrieron. Si se confirma, es la campaña de marca de consumo más visible con ilustración «tica» de barrio.
- [NV] Dan Mora (DC Comics) aparece como «ilustrador tico» en un titular de [La Nación](https://www.nacion.com/viva/entretenimiento/dan-mora-ilustrador-tico-que-trabaja-en-dc-comics/KWMVITYAP5DLXGPXBIWPZCHH6U/story/); no abrí la nota.

**Diseño y campañas recientes**
- [V] Costa Rica fue el primer país invitado en la historia del Abierto de Diseño CDMX (2 al 4 de octubre de 2026), con estudios y marcas como Autóctono, Pampa, Pez Cocinado, Sipidipi, Tomo 77, Pacto, Plinc y Silvestre; la nota resume el trabajo como «ligado al territorio, los materiales, las comunidades y la biodiversidad» — [La Nación](https://www.nacion.com/viva/costa-rica-destaca-como-el-primer-pais-invitado-de/JOYBSC3TZFDX5HWBB3QTGUG77U/story/). La nota escribe «Holoalola», casi seguro por Holalola [I]. [escéptico] La descripción de ese trabajo incluye «biodiversidad»: otra señal de que la fauna no desapareció del diseño tico de 2026.
- [V] Murales: «Carnaval Chepeño» de Luis Diego Fournier Soto (Tríclope), más de 200 m², pared sur del edificio Sion de la Asamblea Legislativa; mascaradas, monos, plantas, máscaras, hongos, armadillos, cas y pitangas; acrílico; parte del primer concurso de muralismo de la Municipalidad de San José — [Delfino, 2026-08-26](https://delfino.cr/2026/08/carnaval-chepeno-transforma-un-muro-de-san-jose-en-un-homenaje-a-la-identidad-y-biodiversidad-costarricense) y [La Nación, 2026-09-14](https://www.nacion.com/viva/carnaval-chepeno-nuevo-mural-de-mas-de-200-m-llena/4DHKTIJQDNBMDM2T3JU6YWKIQE/story/). Miré la foto: pared azul con personajes planos, contorno grueso y estrellitas (`f5-mural-carnaval-chepeno.jpg`). [V imagen, escéptico] Los personajes incluyen monos, un jaguar y una flor.
- [V] Barrio La Luisa (Mata Redonda, San José), 2017: 120 fachadas y techos, 16.000 m², fachadas en azul, rojo y amarillo; techos en café, azul, color teja y blanco; «tejidos» que unen a los vecinos; Pausa Urbana, artista Carlos Fernández; hubo una mascarada en la inauguración — [La Nación, 2017-01-28](https://www.nacion.com/el-mundo/interes-humano/vecinos-convierten-su-barrio-en-el-mural-mas-grande-de-costa-rica/BHXGPTLE2NB4XPY7VUZFEGMPRA/story/). Miré las fotos: corredor con reja azul de arabescos, escalera de ladrillo, portón negro, zinc turquesa y azul, cables, un edificio alto al fondo (`f5-laluisa-*.jpg`). ~~Es el retrato más fiel de «barrio tico de hoy» que encontré, y se parece mucho a la casa aprobada.~~ [corregido: es una referencia de tipología (reja, corredor, zinc, cables) en una barriada intervenida con un mural. Datos [V escéptico]: 120 casas, calle de 250 m, 6 pintores y 150 familias, 850 galones de pintura y 6 meses; Pausa Urbana (Carlos Fernández); **patrocinado por Garnier & Garnier Desarrollos Inmobiliarios como responsabilidad social**, y las fotos llevan ese crédito. Los colores los eligieron los vecinos y el artista: el zinc turquesa es pintura de ese proyecto, no el color típico, y no sirve como prueba de «lo tico». La reja con arabescos, el corredor y la escalera de ladrillo sí son rasgos reales de barrio [V imagen]. Las fotos son de la inmobiliaria para La Nación: solo referencia interna.]
- [V] La exposición «Entre Fiado, Risas y Paredes de Colores»: 51 óleos de fachadas de pulperías, colectivo Pintal (Ricardo Jiménez Salazar); ha pasado por San José, Heredia, Puntarenas y Limón y sigue a Alajuela, Guanacaste y Cartago — [Delfino, 2026-09-09](https://delfino.cr/2026/09/exposicion-sobre-pulperias-costarricenses-avanza-en-su-gira-nacional). [V escéptico] La exposición dibuja las «tradicionales libretas del fiado» como nostalgia: el objeto es de todo el país.
- [V] Marca país «Esencial Costa Rica»: expertos criticaron el costo (650.000 dólares), que el proceso empezó en 2008 y que la palabra «esencial» necesita explicación — [El Financiero](https://www.elfinancierocr.com/economia-y-politica/expertos-en-marcas-critican-y-alaban-la-marca-pais-esencial-costa-rica/ZBLA67DYAJFJ3MHI7P3XIP3JBE/story/). No dice nada de animales ni de imágenes.
- ~~[NV] Crítica académica a la «excepcionalidad verde» y al «pura vida» como imagen única (revistas de la UCR): solo resúmenes del buscador ([ejemplo](https://revistas.ucr.ac.cr/index.php/ciep/article/view/958)); la página está bloqueada.~~ [verificado 7 oct, [V] parcial: la página abre (`revistas.ucr.ac.cr/index.php/ciep/article/view/958`; leí el resumen y los pasajes citados, no las 37 páginas). Es Navarro Cerdas, «El (auto) tropicalismo en Costa Rica», Anuario CIEP n.º 11, 2020, que sostiene que el ICT vende a turistas de EE. UU., Canadá y Europa una población «feliz», «tranquila», «pura vida» y una naturaleza «paradisíaca». Habla de «excepcionalismo costarricense»; el término «excepcionalismo verde» está en otro artículo del mismo número (Ramírez Cover, `.../article/view/955`). No dice que «pura vida» sea «imagen única» para los ticos: «pura vida» sale una vez, en las conclusiones.] 

**Motivos cotidianos, con su fuente**
- Casa. [V] En 1950 el 71 % de las casas tenía techo de zinc y el 25 % teja; paredes de madera en el 69 % — [La Nación, 2011](https://www.nacion.com/archivo/las-casas-de-teja-y-bahareque-y-su-estela-de-nostalgia/E6FVVDTJLNCOBICW7WSFG5U3XU/story/). [V] La casa colonial tenía «corredores de caedizo» — [Wikipedia, Arquitectura de Costa Rica](https://es.wikipedia.org/wiki/Arquitectura_de_Costa_Rica). [V] Portones, alambre de navaja y cámaras cambiaron las fachadas; un robo en casa cada 20 minutos — [Teletica, 2023-05-12](https://www.teletica.com/amp/calle-7/casas-y-comercios-cambian-su-fachada-por-la-inseguridad_334707). [V] Las casas de madera de Limón van sobre pilotes, con corredores amplios y techos inclinados — [Teletica, 2025-11-25](https://www.teletica.com/amp/65-aniversario/casas-victorianas-en-limon-la-belleza-silenciosa-que-aun-resiste-el-olvido_397695). [cruces.md 18, V escéptico de F1] La Ley 10.693 declara símbolo a la casa de adobe y bahareque, no a la casa de barrio. La casa aprobada tiene cemento y techo de lámina; ~~solo calza el corredor~~ [verificado 7 oct: ni el corredor calza. El artículo 1 dice solo «Se declara la casa de adobes y bahareque costarricense como símbolo nacional» y el articulado no describe paredes, techo ni corredor [V, texto leído el 7 oct en una copia de tercero; CRHoy tampoco los describe]. Nada en la ley respalda ni contradice la casa aprobada]. No citar esa ley como respaldo de la casa aprobada.
- Pulpería. [V] La libreta de fiado es «un cuaderno en el que el pulpero anota los abarrotes que su cliente se lleva a crédito»; hay 2.224 pulperías (censo Fundes 2018) dentro de unos 9.600 comercios de barrio; abren de 5:30 a. m. a 9 p. m.; mucha gente «compra al día» — [La Nación, 2019-05-12](https://www.nacion.com/el-pais/servicios/2200-pulperias-sobreviven-manteniendo-atencion/7LI7EX4WJVA5LLLZGNJALSFT4M/story/). [V] El fiado se describe como «uno de los actos de fe y solidaridad» entre el pulpero y su clientela — [La Nación, 2019-05-16](https://www.nacion.com/opinion/columnistas/buenos-dias-la-pulperia-de-chus/5XGJV4O3HFELLE7NMIUPHP7V4E/story/). Miré la foto: pulpera con la libreta en la mano, estantes llenos de cosas chicas y una vitrina de golosinas (`f5-pulperia-libreta-fiado.jpg`). **Lo que el investigador no copió de las mismas fuentes** [V escéptico]: la nota del 12 de mayo dice que la libreta es «para los clientes más chineados» (es selectiva) y cuenta de una clienta con deudas por el desempleo de su familia que tuvo que contarle su situación a la pulpera para pagar poco a poco; la columna de Ronald Matute (16 de mayo) dice que «pedir fiado significaba… la solución más desesperada a la que podía acudir una persona a quien no le alcanzaba el dinero para terminar la quincena», y que la libreta se reservaba «para los compradores de más confianza». Las fuentes cubren sobre todo el lado de los pulperos y los columnistas, no el de los deudores [escéptico].
- Direcciones. [V, con matiz] ~~No hay nombres de calle:~~ [corregido: la nota dice que «las direcciones no incluyen números ni nombres de calles»; la escribe un periodista argentino que cuenta su desconcierto, así que es la mirada de un visitante. En la práctica, lo normal es dar señas. El centro de San José tiene avenidas y calles numeradas [I, escéptico, conocimiento general; no lo verificó].] Se usa un punto de referencia conocido, una distancia y un rumbo («700 metros al oeste de…»), y la descripción visual (color de la casa, un árbol) — [La Nación, 2025-10-02](https://www.nacion.com/viva/periodista-de-argentina-expone-el-enigma-de-las/7UZ7CNFW3JCOHANZJAIF7MFKRY/story/). Que 100 metros sea «una cuadra» es [I]: lo sabe cualquier tico, pero no encontré la fuente.
- Lluvia. [V] «Verano» es la época seca (diciembre a abril) e «invierno» la lluviosa (mayo a noviembre); en el Valle Central la mañana suele ser clara y la lluvia llega por la tarde; el «veranillo de San Juan» a fines de junio dura unos 5 o 6 días — [Wikipedia, Clima de Costa Rica](https://es.wikipedia.org/wiki/Clima_de_Costa_Rica). [I] El «aguacero de los cafetaleros» (cerca del 19 de marzo): vi solo resúmenes del buscador y el titular de [La Nación, 2013](https://www.nacion.com/sucesos/aguacero-de-los-cafetaleros-sorprende-a-los-josefinos/COBDIXNHDRAX7LWYYP776ETL4A/story/). Miré la foto de un aguacero vespertino en San José: sombrillas de colores, calle mojada, luces rojas (`f5-lluvia-san-jose-sombrillas.jpg`). [V escéptico, misma página de Wikipedia] Esa definición de verano e invierno vale para el Valle Central y el Pacífico norte (en Guanacaste la época seca va de diciembre a abril). En el Caribe «no existe una estación seca bien definida» y sus períodos más secos son febrero–marzo y septiembre–octubre. El aguacero de la tarde es un patrón del Valle Central. Ver «Sesgo regional».
- Hora de luz. [V] El atardecer cae cerca de las 5:30 p. m. en diciembre y cerca de las 6 p. m. en junio — [Teletica, 2023-06-21](https://www.teletica.com/curiosidades/por-que-hoy-en-costa-rica-sera-el-dia-con-mas-horas-sol-del-ano_337303). [V escéptico] La frase literal: «atardecerá a eso de las 6 p. m., contrario a lo que pasa en diciembre, que el sol cae a las 5:30 p. m.» (21 de junio de 2023). [I, escéptico, cálculo astronómico aproximado de la NOAA] En San José el 21 de diciembre el sol cae cerca de las 5:20 p. m. y el 21 de junio cerca de las 5:58 p. m.: el «5:30» sobra unos 10 minutos y el «6» calza. Conviene decir «poco antes de las 5:30 en diciembre y poco antes de las 6 en junio». En Liberia, Limón y San Vito la diferencia con San José es de menos de 10 minutos: la hora es de todo el país. «La gente vuelve a esa hora» es [I] sin fuente.
- Faroles. [V] El 14 de setiembre a las 6 p. m.; desfile organizado desde 1953; los faroles eran «casas sencillas y carretas típicas iluminadas con velitas» y hoy hay superhéroes de cartón reciclado — [Teletica, 2025-09-12](https://www.teletica.com/masqn/del-carton-al-reciclaje-asi-evolucionan-los-faroles-que-iluminan-la-independencia-en-costa-rica_392106).
- Romería. [V] «Caminando lento se llega lejos» titula el fotorreportaje del 1 de agosto de 2026 sobre la caminata a Cartago: gorras y sombreros como «uniforme extraoficial», sol y lluvia, gente de todas las edades en la calle — [La Nación](https://www.nacion.com/revista-dominical/caminando-lento-se-llega-lejos-imagenes-de-la/I7QXUGAI45CG3LMRW42DPPO3HI/story/). Es un tema religioso: lo uso solo como resonancia de «ir a casa a tu ritmo», no como imagen.
- Navidad. [V] Luces de colores, árbol, portal, corona de adviento, pastoras (flor de Pascua), villancicos y tamaleadas — [La Nación, 2013-12-15](https://www.nacion.com/revista-dominical/senales-de-que-llego-navidad/5EIOWDW655BSHF36Z3QLD6JNOE/story/).
- Carreta. [V] La carreta pintada es uno de los símbolos más conocidos; se asocia con «humildad, paciencia, sacrificio y constancia» — [Wikipedia, Folclore de Costa Rica](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica). [V] Símbolo nacional del trabajo desde el 22 de marzo de 1988; los vaqueros pintaban ruedas desde 1903 y en 1915 ya se pintaba la rueda entera — [Wikipedia, Costa Rican oxcarts](https://en.wikipedia.org/wiki/Costa_Rican_oxcarts). [V] Una rueda de un metro puede llevar hasta 15 horas de pintura; los artesanos dicen que falta relevo y que la pandemia golpeó porque viven del turismo — [Teletica, 2022-03-19](https://www.teletica.com/cultura/dia-del-artesano-hay-que-luchar-con-unas-y-dientes-para-que-esta-tradicion-no-muera_307507). [V] En 2024 una comisión legislativa aprobó declarar patrimonio la pintura estilo Sarchí y el colocho — [Delfino, 2024-09](https://delfino.cr/2024/09/congreso-declara-la-pintura-y-el-colocho-tipico-sarchiseno-como-patrimonio-cultural-inmaterial-costarricense). Fechas de la UNESCO: [V] proclamación el 25 de noviembre de 2005 según [La Nación, 2005](https://www.nacion.com/archivo/desfile-de-boyeros-y-carretas-brillo-tras-declaratoria-de-unesco/I2ENUPO47JGVTFD5TXEQ73QSDM/story/) y [Delfino, 2025](https://delfino.cr/2025/11/sarchi-celebrara-este-fin-de-semana-20-anos-del-boyeo-y-la-carreta-como-patrimonio-de-la-humanidad), contra 24 de noviembre en Wikipedia (inglés); y [Delfino, 2024](https://delfino.cr/2024/09/congreso-declara-la-pintura-y-el-colocho-tipico-sarchiseno-como-patrimonio-cultural-inmaterial-costarricense) dice «2018», que es casi seguro un error [I]. Inscripción en la Lista Representativa en 2008: [NV], solo por el resumen del buscador de la página de la UNESCO, que está bloqueada. [V escéptico] El conflicto de fechas se resuelve: La Nación del lunes 28 de noviembre de 2005 dice que la UNESCO la declaró Obra Maestra «el pasado viernes», o sea el viernes 25 (Delfino 2025 coincide; Wikipedia en inglés dice 24). Escribir «proclamada en 2005 (25 de noviembre según la prensa de la época)» y no poner el día en nada que Wilmer vaya a publicar. [Verificado 7 oct: una tercera fuente repite el día: CRHoy, 25 nov 2023, «día en que la Unesco declaró la tradición tica del boyeo y la carreta como obras maestras» (no da el año) [V]. La carreta figura en la lista de 19 símbolos nacionales de CRHoy del 27 feb 2024 [V]; el año 1988 no está ahí. La inscripción de 2008 sigue [NV]: `ich.unesco.org` responde 200 pero le pone al programa una prueba de «soy humano», que no se resolvió. Una persona puede abrir la ficha en un navegador y copiar el año de «Inscribed in». Además, CRHoy (17 may 2024) cuenta que la camiseta de local de la Selección está inspirada en la carreta típica: el motivo es muy visible y compite con algo que mucha gente ya tiene.] Delfino 2025 agrega que Sarchí es Ciudad Creativa de la UNESCO en artes populares. La ficha de la UNESCO no abrió.
- Café. [V] Es «uno de los motivos más representados en las artes, las artesanías, el folclor y la cultura popular»; la imagen idealizada del Valle Central son labriegos «afanados en la cogida de café» — [Wikipedia, Folclore](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica) (la misma página advierte que es una imagen «idealizada y estereotipada»).
- Mascarada. [V] Máscaras y gigantes sobre armazón de hierro con trajes de colores, herederas de los «gigantes y cabezudos» — [Wikipedia, Folclore](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica).
- Paradas de bus. [V] En 2009 no había reglamento que exigiera bancas, techo ni mapas, y las aceras angostas hacían chocar a los pasajeros — [La Nación, 2009-08-03](https://www.nacion.com/el-pais/pasajeros-enfrentan-peligro-y-suciedad-en-paradas-de-bus/GSCIX7LTDBFQVDJMIQVCMINYHA/story/) (nota vieja). [V] En abril de 2026 la Asamblea aprobó una ley para hacer las paradas «más seguras, accesibles y dignas» y el Ejecutivo la vetó — [Delfino, 2026-09-07](https://delfino.cr/2026/09/de-pasos-de-fauna-paradas-de-transporte-publico-y-la-oportunidad-de-repensar-nuestras-carreteras). [I] Una parada con techo y banca, dibujada bonita, es un deseo y no un recuerdo.
- Camino de lastre. [V] Miré una foto de un camino de lastre agrietado entre setos (`f5-camino-lastre.jpg`, nota de 2006 de La Nación sobre vecinos de El Pizote de La Unión que piden repararlo). Estadísticas de la red vial cantonal: [NV].

### Tabla: qué entra al arte y qué no

| Motivo | ¿Suena a hoy? | Evidencia | Cómo entra en la paleta de 6 colores | Riesgo |
|---|---|---|---|---|
| Reja con arabescos, portón, corredor | Sí | [V] fotos de La Luisa, Teletica 2023 | ya está en la casa aprobada | ninguno |
| Zinc (turquesa, azul, a veces pintado) | Sí | [V] fotos, La Nación 2011 | índigo (ya) | el zinc real es más verde; es una decisión de paleta; el turquesa de La Luisa es pintura de ese proyecto, no el color típico [V escéptico] |
| Libreta de fiado y pulpería | Sí, como objeto candidato [I] | [V] La Nación 2019 (dos notas) | libreta con renglones sin letras | fiado puede leerse como vergüenza; ~~la fuente lo cuenta como confianza~~ [corregido: las fuentes lo cuentan como confianza entre vecinos y también como «la solución más desesperada»; la libreta es del acreedor; ver hallazgo] |
| Aguacero de la tarde, paraguas, charcos | Sí, en el Valle Central | [V] Wikipedia clima, foto | rayitas índigo, charcos celeste | no es patrón del Caribe [V escéptico] |
| Dirección por referencias (hitos) | Sí | [V] crónica de un visitante, La Nación 2025 | árbol, parada, pulpería como hitos | ninguno |
| Faroles del 14 de setiembre | Sí, de temporada | [V] Teletica 2025 | farol de cartón en durazno y albaricoque | solo una semana al año |
| Carreta pintada | Es patrimonio, pero es postal | [V] Wikipedia, Teletica 2022 | rueda en 6 colores | souvenir; el relevo artesanal viene del turismo |
| Chorreador, café | Sí | [V] Wikipedia | ya hay prompt (`plan-v753`) | idealización del Valle Central |
| Tucán, perezoso, rana, mariposa, volcán | Para turistas; la fauna sigue siendo género fuerte del oficio local [V escéptico] | [V] La Nación 2014 y 2015; collage y mural de 2026 | no | cliché; es decisión de gusto y de marca, no un hecho; ver nota del perezoso en la sección 6 |
| «Pura vida» escrito | Para turistas | [NV] solo académico | no (y «sin texto») | cliché |
| Buses, taxis | Sí, vistos desde afuera | [V] pósteres Holalola | silueta simple | marcas y rutas reales: no copiar |

### Inferences
- [I] El estilo aprobado (línea tinta uniforme, plano, 3/4, índigo grande) calza con lo que hacen hoy Holalola (línea fina más un color) y los murales de La Luisa y Tríclope (plano, colorido, contorno claro). No hace falta cambiar de estilo para sonar tico: hace falta elegir bien los objetos. [V escéptico] Ojo: Holalola vende recuerdos de ciudades con monumentos (basílicas, un teatro, un mercado), no solo escenas de barrio.
- [I] La casa aprobada ya tiene lo que las fotos de La Luisa muestran: zinc azul, reja con arabescos, corredor con columnas, acera, azulejo en la entrada. La paleta tiene un solo azul (índigo) y ningún verde: el zinc turquesa de las fotos queda traducido a índigo y celeste.
- [I] ~~La libreta de fiado es el objeto más propio para una app de deudas: es la deuda de barrio por excelencia y la fuente la presenta como confianza, no como culpa. Encaja con el tono «sin juicios».~~ [corregido: la cita es exacta, pero la lectura «sin vergüenza» es incompleta y «el objeto más propio para una app de deudas» es [I] sin probar. Las fuentes la presentan como confianza entre vecinos y también como último recurso. El escéptico buscó vergüenza, rótulos de «no se fía» y morosos en fuentes de Costa Rica y no encontró ninguna que lo documente (el rótulo «Hoy no fío, mañana sí» que salió es de la República Dominicana); ausencia de evidencia no es evidencia de que no exista [NV]. Dos riesgos de diseño [I]: (a) la libreta es del acreedor; en la app la deuda es de tarjeta o préstamo, no de pulpería; (b) tachar la línea es cosa del pulpero: aquí tacha quien debía. No llamarlo «fiado» en pantalla.]

### Gaps
- No pude abrir UNESCO, MCJ, MAC, MADC, Museos del Banco Central, Behance, Instagram ni Wikimedia: no hay portafolios ni textos oficiales de primera mano.
- No vi el dibujo de Edo Brenes ni de los autores de «Viñetas desde adentro».
- No hay estudio de cómo reciben los ticos la ilustración «tica» (qué les parece auténtico). Es una pregunta para las pruebas con 5 personas.
- No encontré fuente para «mojones» ni para «100 metros = una cuadra».
- Las fotos de buses y paradas que conseguí son pocas; el bus es un recorte de una foto de un edificio.
- [escéptico] Las dos notas que sostienen «lo cotidiano» son de 2014 y 2015, y la de direcciones es de un visitante. Falta la voz del deudor en lo del fiado. [Verificado 7 oct: hay dos señales más nuevas de que la ilustradora de Holalola sigue activa: las etiquetas de Lizano (2017–2019, El Observador) y su charla en la Semana del Diseño de 2022 (Semanario, 23 mar 2022). Ninguna dice que su estilo sea «lo tico de hoy»: eso sigue [I].]

---

## 2. Más arte para la bienvenida, sin perder la casa: tres escenas

### Takeaway
La recomendación del investigador es la escena 1: la misma casa, ~~igual de grande~~ [corregido: a 88 % del ancho queda un 9 % más chica que hoy], dentro de su calle al atardecer, con ~~cerros del Valle Central~~ [corregido: cerros sin nombre; ver «Sesgo regional»], poste, un bus y una pulpería chiquitos al fondo, en formato vertical. ~~Es lo que menos arriesga~~ [corregido: no cabe donde dice: el formato vertical empuja «Empezar» fuera de la primera pantalla en tres de los cuatro teléfonos medidos (en dos de ellos hoy sí cabe), y el escéptico pide quitarle piezas y probar el formato antes; B1 queda en «no usar todavía»], reutiliza las tres piezas animadas que ya existen y suma dos o tres nuevas. Wilmer pidió ver la casa más grande: la escena 1 suma arte alrededor, pero **la casa no crece**; una casa más grande necesita arte nuevo con otra proporción (`cruces.md` 7).

### Cited Findings (hechos del repo y de la documentación)
- [V] La bienvenida de hoy: casa arriba, titular «Tu ritmo. Tu plan.», dos botones; Wilmer pidió ver la casa más grande y siente que «le falta más arte» (`l-bienvenida-1.jpg`, `l-bienvenida-2.jpg`, encargo). [V escéptico] `.onb-art` mide como máximo 340 px de ancho (`.onb-art{max-width:340px}`) y el arte de hoy es 4:3: 340 × 255 a 390, 335 × 251 a 375, 320 × 240 a 360, 280 × 210 a 320.
- [V escéptico; `cruces.md` 7] La casa aprobada mide 1,92 : 1: lo dibujado ocupa 1411 × 734 dentro del lienzo de 1448 × 1086 (97 % del ancho, 68 % del alto; el escéptico de F1 midió 1410 × 734: 1 px de diferencia, misma proporción). A 390 px de ancho mide unos 203 px de alto, el 24 % de la pantalla.
- [V] La casa se mueve con piezas recortadas de la casa aprobada (mecedora, arbusto, agave) y un fondo «sin piezas» que generó Wilmer; las piezas se aíslan por diferencia de píxeles contra ese fondo — `herramientas/casa_v740.py`.
- [V] La noche se calcula leyendo cada píxel como mezcla de dos colores de la paleta y cambiándolo por su color de noche (tinta pasa a crema, índigo a #2D52B6, celeste a #31405E, etc.) — `herramientas/noche_nueva.py`. Consecuencia: **todo arte de día ~~tiene que~~ debería usar solo los seis colores**; ~~un verde o un gris se convierte mal~~ [corregido: técnicamente corre con cualquier color y no se rompe, pero los lava: el verde sale menta pálido, los grises casi papel y el rojo salmón (`cruces.md` 6; escépticos de F5 y F6, que corrieron la función en una copia)]. `cortes()` y `tarrito_niveles.py` encuentran la tapa por el color índigo: cambiar ese color rompe el corte.
- [V] Peso medido en `app/index.html` (sin imprimir el contenido; en caracteres base64, por variante día y noche): `house` 155 KB cada una; `houseBase` 140 KB; una pieza típica de v7.32 entre 85 y 111 KB (día); las piezas de la casa 11 a 17 KB cada una; la tapa del tarrito 12 KB. En binario es cerca de tres cuartos de eso. La página pesa unos 5,3 MB (CLAUDE.md).
- [V] Para ≤ 960 px: la guía de OpenAI para la API del modelo de imagen pide un mínimo de 655.360 píxeles totales y lados múltiplos de 16; 960×720 son 691.200, entra — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb). Para 960×540 (16:9) no entra: habría que pedirlo más grande y reducir. [corregido por el escéptico: ese límite es de la API; en el chat que usa Wilmer solo se pide la proporción, y los tamaños que el repo recibió (1448 × 1086 y 1254 × 1254) no son múltiplos de 16: 1448 = 8 × 181 y 1254 = 2 × 3 × 11 × 19.]
- [V] Atardecer a las 5:30 p. m. en diciembre y a las 6 p. m. en junio (Teletica 2023): la «hora dorada» tica es temprano, ~~justo cuando la gente vuelve~~ [corregido: «la gente vuelve a esa hora» es [I] sin fuente; el cálculo del escéptico da unos 5:20 p. m. el 21 de diciembre y unos 5:58 p. m. el 21 de junio en San José: decir «poco antes de las 5:30» y «poco antes de las 6»].

### Inferences (las tres escenas)

**Escena 1. «La casa y su calle a la hora de llegar» (recomendada)**
- Qué es: vertical 4:5. La casa ~~igual de grande (88 % del ancho)~~ [corregido: la imagen aprobada ocupa el 97 % del ancho del lienzo; a 88 % la casa mide 299 × 156 px contra 330 × 172 hoy (a 340 px de ancho): un 9 % más chica], ~~cerros del Valle Central~~ [corregido: cerros sin nombre] detrás, sol bajo albaricoque, calle de asfalto celeste con línea discontinua, poste con cables, un bus de ruta y una pulpería de esquina chiquitos al fondo.
- Día y noche: de día, cielo durazno y papel con sol bajo; de noche, luna, estrellas, ventanas albaricoque y farol encendido. La noche se hace en dos pasos, igual que la ventana con luna: primero el código convierte el día, luego ChatGPT cambia solo sol por luna y enciende luces (precedente: `prompt-ventana-luna.md`). [escéptico] Depende de que el chat redibuje la imagen de noche sin cambiar colores: es el mismo método de la ventana con luna, no probado.
- Piezas que se mueven: las tres que ya existen (mecedora, arbusto, agave) más el bus que cruza el fondo y el farol que se enciende de noche [I]. Cada pieza nueva ronda 10 a 20 KB.
- Peso para la web [I] (en nativo ver la sección 7): una imagen de 960×1200 tiene casi la misma cantidad de píxeles que la casa actual (1200×900), así que se espera algo parecido a `house` (155 KB base64 por variante), con más elementos quizás 190 a 200 KB; día más noche, cerca de 0,4 MB base64.
- Pros: la casa no cambia; sube la sensación de lugar; se entiende solo, sin texto. Contras: más elementos en 390 px de ancho; si se hace chico, se pierde lo que le gustó a Wilmer; ~~hay que decidir si cabe el formato vertical con los botones~~ [corregido: ya se midió y no cabe en todos los teléfonos; ver la tabla de abajo].

  **Medido por el escéptico** [V, copia de `app/index.html` en Chromium de escritorio, sin áreas seguras ni barras de Safari, interfaz en inglés; no comprobado en iPhone]:

  | Teléfono | Botón «Empezar» hoy (y, en px) | Con arte vertical 4:5 (B1) | ¿Cabe en la primera pantalla? |
  |---|---|---|---|
  | 390 × 844 | 570–620 | 740–790 | Sí, sin barras; con 34 px de área segura inferior, no cabe: con los 47 px de arriba la cuenta da 837 contra 810 (el botón termina en 790, más 47); con las barras de Safari, tampoco [I] [corregido tras la segunda revisión] |
  | 375 × 667 | 566–616 | 733–784 | **No** (hoy sí) |
  | 360 × 740 | 555–605 | 715–765 | **No** (hoy sí) |
  | 320 × 568 | 565–615 | 705–755 | No (hoy tampoco) |

  La página ya hace scroll (946 px de alto del documento a 390 × 844). B1 sube el arte de 255 a 425 px: **+170 px**. La casa no crece (299 × 156 px contra 330 × 172 hoy); lo que crece es el cielo. Es decisión de Wilmer; ver «Preguntas para Wilmer».

**Escena 2. «La casa en las épocas de los ticos»**
- Qué es: la misma casa y la misma cámara, con una capa de clima y una o dos piezas por época: verano (seca, diciembre a abril), invierno (aguacero de la tarde, mayo a noviembre), Navidad (luces en el borde del techo, pastoras en la maceta) y 14 de setiembre (farol de cartón en forma de casita colgado de la baranda).
- Cómo se elige: por la fecha del teléfono, no por el avance del plan; ~~así no promete nada falso~~ [corregido: se equivoca en una provincia de siete: en el Caribe no hay estación seca bien definida, y «verano» en diciembre es falso en Limón; ver «Sesgo regional»] [I].
- Peso [I]: la casa base no cambia; cada época es una capa de unos 25 a 40 KB base64.
- Pros: da un motivo para volver a mirar; usa costumbres con fuente [V]. Contras: son varias imágenes por aprobar y por llevar a noche; la Navidad tiene portal y figuras religiosas: lo dejé fuera a propósito ~~(decisión de Wilmer)~~ [corregido: es decisión del investigador; lo decidió el investigador de F5, no Wilmer: no consta en ESTADO, BITACORA ni el spec (`cruces.md` 19; V grep del escéptico). Va como pregunta. [corregido tras la segunda revisión: se quitó una atribución sin fuente]]; y un cambio de estación no es una función del producto.
- [escéptico] «Navidad» como época fija para todos no es neutra: hay quienes no la celebran, y lo que importa en la app de esa fecha es el aguinaldo. El 14 de setiembre es patriótico por definición: el farol aparecería solo cada setiembre, y tendría que ser decisión de Wilmer, no un efecto de la fecha.

**Escena 3. «El barrio que crece»**
- Qué es: la casa más árbol, parada de bus, pulpería y poste con luces, que aparecen de a uno.
- Dónde calza: mejor en Progreso o en el camino (sección 3) que en la bienvenida, porque en la primera apertura todavía no hay avance que contar. En la bienvenida puede quedar como la promesa «tu casa sola, el barrio llega».
- Cómo se hace: igual que la casa v7.40: una imagen del barrio completo y otra «sin piezas» que Wilmer genera, y el código aísla cada pieza por diferencia [V] (`casa_v740.py`).
- Pros: un mundo único para toda la app; las piezas se reusan en el camino. Contras: mucho trabajo de recorte; ChatGPT casi siempre redibuja toda la imagen al editar [V] (`arte-v729.md`), así que la diferencia saldrá sucia hasta que alguna toma calce. [V escéptico] En la casa v7.40 quedaron dos recortes descartados (`mecedora-descartada.png`, `plantas-descartada.png`) antes de que calzaran los tres que se usan; el único precedente que sí funcionó es una imagen base más una variante «sin piezas» y la diferencia hecha por código.

### Gaps
- ~~No sé si la bienvenida aguanta una imagen vertical~~ [corregido: el escéptico midió que no aguanta sin mover el botón en 375 × 667 y 360 × 740; ver la tabla de la escena 1]. Sigue pendiente la maqueta a 390, 360 y 320 px (regla de CLAUDE.md) y en un iPhone real.
- El tamaño real de descarga con v7.57 en 4G no está medido.
- No hay fuente de cuántos ticos ven el cielo de Valle Central «dorado»: es una decisión de ambiente, no un dato.

---

## 3. El arte del camino: tres conceptos ticos para «Cuánto del camino llevás»

### Takeaway
El mejor para el nombre «Homecoming» es el concepto 1, un camino de lastre que llega a la casa de la bienvenida, con hitos como los de una dirección tica (la parada, la pulpería, un árbol, el poste). Lo vuelve un solo mundo con la bienvenida y deja al tarrito como marcador. [corregido por el escéptico y `cruces.md` 8] El arte del camino vive hoy en un hueco de 96 × 72 px (`.card-art`); ahí un camino con hitos no se lee. Un hueco más grande es cambio de pantalla y va primero al spec.

### Cited Findings
- [V] Hoy esa hoja usa una lámpara sobre una figura con hoodie en un puf (`lamp-day.png`, se ve en `inventario-v757-*.jpg` y en `i-progreso-390-dia.jpg`: en Progreso el tarrito muestra «Cuánto del camino llevás 3 %» como enlace). [V escéptico, código] `.card-art{width:96px;height:72px}`; la tarjeta «Cuánto del camino llevás» usa `art('lamp')` dentro de ese hueco.
- [V] Los hitos como idea: las direcciones ticas se dan por puntos de referencia, distancia y rumbo (La Nación 2025: crónica de un visitante; ver sección 1). Es una buena idea de diseño [I], no un dato.
- [V] «Caminando lento se llega lejos» como titular de una de las caminatas más masivas del país (La Nación 2026).
- [V] La carreta carga «paciencia y constancia» (Wikipedia, Folclore) pero también es patrimonio y souvenir: los artesanos dependen del turismo (Teletica 2022).
- [V] Las paradas de bus no tienen techo ni banca obligatorios y la ley que lo corregía fue vetada (La Nación 2009; Delfino 2026).
- [V] La pieza del tarrito sobre el que se pondría el marcador se alinea con el vacío aprobado por escala y corrimiento, y su tapa es una pieza aparte que salta (`herramientas/tarrito_niveles.py`).

### Inferences

| | 1. Camino de lastre a la casa | 2. La carreta pintada que avanza | 3. La parada de bus rumbo a casa |
|---|---|---|---|
| Qué se ve | Una curva de lastre (durazno con piedritas albaricoque) de la esquina de abajo a la casa de arriba; cinco hitos parejos; cerros | Dos bueyes blancos con yugo y una carreta índigo con ruedas de estrella en 6 colores, sobre un camino | Poste, techito de zinc, banca; un bus llega; la casa en una loma al fondo |
| Cómo marca el avance | Un marcador (el tarrito) sobre el camino; los hitos ya pasados quedan «prendidos» | La carreta se mueve | El bus se acerca a la parada |
| Lo mejor | Es la misma casa de la bienvenida: «volver a casa» literal. Los hitos son la forma tica de dar una dirección. El camino de lastre es cotidiano, no souvenir | Muy reconocible y con orgullo. Calza con «paciencia y constancia». La rueda es arte propio de verdad | Es el viaje diario a casa de muchísima gente. Se entiende sin explicar |
| Lo peor | Hay que cuidar el ancho del camino para que el marcador quepa en cualquier punto. El lastre dibujado puede verse vacío | Es postal: se parece al souvenir y a las etiquetas turísticas. Es historia, no el día de hoy. Los bueyes van lento: puede leerse como constancia (así lo dice el titular de la romería) o como atraso; hay que probarlo. No lleva a la casa | Una parada bonita con techo es un deseo, no un recuerdo; la espera es pasiva y el avance lo hace el bus, no la persona. Pocas fotos propias para guiar el dibujo |
| Lazo con «Homecoming» | Fuerte | Débil | Medio |
| Día y noche | Se convierte bien; de noche el poste y la casa se encienden | Se convierte bien (6 colores) | Se convierte bien; de noche la parada con farol |
| Peso [I] | Una imagen 4:3; las piezas del camino se reusan de la escena 3 | Una imagen; el detalle de la rueda pesa | Una imagen; el bus es pieza móvil |

**Lo que el escéptico calculó a 96 × 72** [I, aritmética; no comprobado en pantalla]: el camino «de 14 % del ancho» son 13 px; la casa «de 28 %», 27 px; el marcador (el tarrito reducido) unos 13 × 19 px; el 3 % del ancho que el propio informe fija como mínimo son 2,9 px; las piedritas del lastre quedan por debajo. Cinco hitos de unos 11 px en una curva en S no se distinguen de manchas. **C1 necesita un hueco nuevo y más grande en Progreso: spec primero.**

**Una cuarta idea, descartada por ahora:** la caminata a Cartago (La Nación 2026) encaja con «a tu ritmo» pero es una peregrinación religiosa. Se usa solo como idea, nunca como imagen.

**Recomendación [I].** Concepto 1. Del 3 se reusa la parada como primer hito. De la carreta se usa el diseño de la rueda como sticker aparte, no como camino. El «mojón» de Wilmer no lo pude verificar: sirve la palabra «hito» o «punto de referencia». [escéptico] Los cinco hitos de C1 (parada, pulpería, árbol, poste, portón) funcionan en todo el país; lo que es del Valle Central es el chorreador, el café y la carreta como símbolo de Sarchí.

### Gaps
- No hay prueba con personas de cuál de los tres «promete más» (la queja de Wilmer sobre el hoodie).
- ~~No sé cómo se ve el marcador a 96×72: depende del tamaño final de la hoja.~~ [corregido: ya hay cuenta, unos 13 × 19 px, y no se lee; depende de decidir el hueco].

---

## 4. El tarrito como compañero: poses y expresiones

### Takeaway
Lo que se puede pedir al modelo es solo la cara: el tarrito no tiene brazos ni cejas, y la tapa ya salta por código (en nativo la moverá la animación). Con boca, lentes y una moneda o un paraguas alcanzan seis expresiones y tres escenas.

[`cruces.md` 2] El tarrito es personaje de marca, no el centro de la app. Pierde peso lo de «estados de ánimo dentro de la app»; gana peso lo de marca: redes, animación corta, ícono y distintividad. Las caras y escenas de esta sección se leen con ese peso.

### Cited Findings
- [V] Miré el tarrito aprobado: frasco de vidrio celeste con reflejo blanco a la izquierda, tapa índigo con perilla y ranura, lentes ovalados oscuros con puente fino, nariz en forma de C, sonrisa chica, sombra elíptica albaricoque; sin cejas, brazos ni ojos visibles (`jar-empty-day.png`, `jar-full-day.png`, `nivel-34-day.png`).
- [V] Siete niveles de monedas que se alinean con el vacío; la tapa es la misma para todos y salta por código; de noche el contorno, la nariz y la boca sobre el vidrio pasan a crema, los lentes quedan oscuros con borde crema fino y lo de adentro de las monedas queda como de día — `herramientas/tarrito_niveles.py`.
- [V] «Edita: cambiá solo X y mantené todo lo demás; repetí la lista de lo que no cambia en cada intento» y «referí cada imagen por número y por función»; para personajes, un «ancla» y luego «mismo personaje, no lo rediseñes» — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb).
- [V] En ediciones, hay que pedir de nuevo el fondo transparente, porque si no el modelo mete uno; JPEG no tiene transparencia (misma fuente).

### Inferences
- [I] Los lentes tapan los ojos: el tarrito comunica con boca, inclinación de lentes y accesorios. Eso lo hace distinto, pero también más limitado que un personaje de ojos grandes.
- [I] Seis caras bastan: reposo, contento, tranquilo (lentes un poco abajo, boca recta; es la cara de «seguimos», sin tristeza ni culpa), sorpresa linda (lentes arriba con dos puntitos como ojos; ojo: es el único caso que inventa ojos), dormido (lunita) y pensando (moneda flotando). [escéptico] La cara 4 («lentes levantados hasta la frente») le pareció copia del gesto del ícono de Puerquito. **Conflicto:** el escéptico de F6 y `cruces.md` 3 dicen que ese ícono no lleva lentes; el motivo «copia a Puerquito» no se sostiene con `cruces.md`. El otro motivo sigue en pie: es el único caso que inventa ojos, y el tarrito comunica con boca, inclinación de lentes y accesorios. Queda como duda para Wilmer.
- [I] Escenas con accesorio: recibe una moneda (la acción más repetida de la app), celebra un nivel (chispas), bajo el aguacero (paraguas índigo) y frente a la casa (arte para redes, sin texto).
- [I] Para animar en nativo conviene no pedir seis tarritos completos sino piezas sueltas: el vidrio, el reflejo, la tapa, los lentes, la nariz, varias bocas, las monedas y la sombra (prompt T0 y sección 7). Con las piezas, una cara nueva es solo una boca nueva (unos pocos KB), y los lentes pueden resbalar sin redibujar nada.
- [I] Riesgo de tono: en una app de deudas, un tarrito triste castiga. La cara «tranquilo» es la de un respiro, no la de un fracaso. Otros investigadores cubren la evidencia de compañeros; yo solo fijo la regla de arte.

### Gaps
- No probé si ChatGPT mantiene el frasco idéntico en 6 caras a la vez; si no, se pide cada cara sola.
- No sé cómo se ven los lentes de noche con las caras nuevas (hay que revisar con la regla de borde crema fino). [escéptico] La luna crema sobre fondo oscuro de la cara 5 (dormido) es nueva para la noche, y la noche por capas necesita código nuevo para los lentes (ver sección 7).

---

## 5. Personaje de marca: tarrito o chanchito tico

**Pedido de Wilmer** (mensaje de la coordinación): usar el tarrito en redes y en animaciones chicas, no que todo gire alrededor de él, y que sirva como «loguito»; si no, pensar en «los chanchitos multicolores ticos». Describió los chanchitos de barro como pintados de amarillo con rojo y verde. No vi sus fotos. [`cruces.md` 2] Las palabras de Wilmer: «el tarrito mi idea es poder usarlo en redes sociales en su momento o como una pequeña animación… no que todo gire alrededor de él, pero sí que cuando piensen en el compañero financiero, pueden pensar en él como loguito, o worst case scenario en vez del tarrito podemos también pensar en los chanchitos multicolores ticos». Las dos fotos de alcancías de barro amarillas con rojo y verde no están en el repo y ningún agente las vio, ni el investigador ni el escéptico.

### Takeaway
Para loguito y animación, el tarrito gana en todo lo que depende de la paleta y de lo ya construido; el chanchito tico gana en memoria cultural, pero es más difícil de hacer propio y se choca con la paleta. Recomiendo: tarrito como personaje principal, chanchito tico como sello secundario para momentos tradicionales, y probar el chanchito en silueta antes de decidir.

[`cruces.md` 5; V escéptico de F6] **El tarrito también tiene raíz tica.** La Nación 2023 dice que los ticos guardaban la plata en «frascos» y que las primeras alcancías de banco eran «tarritos». Eso pesa contra la idea de que el tarrito no tiene identidad tica y matiza que el chanchito gane en memoria cultural [I]. [`cruces.md` 4] Hay otras mascotas en apps de finanzas: Charlie (2021; un pingüino, hace planes de deuda; la compró Chime) [R: solo resúmenes de buscador de cinco medios bloqueados] y Dave (un oso con anteojos, pero de adelantos de salario). No son cerditos. [Verificado 7 oct, La Teja, 24 ago 2022 [V]: el Banco Central ya tiene un chanchito personaje, «Papudo», «un chanchito experto en ahorro que trabaja en el Banco Central de Costa Rica» que se iba a volver la estrella de una exposición en uno de sus museos. Es una sola nota de hace cuatro años; no sé si sigue en uso ni si está registrado. Va a la lista de anterioridades para el abogado. Y el mismo taller de Alajuelita dice que «desde que llegó el SINPE comenzaron a bajar las ventas» de chanchitos, porque la gente ahora usa sobres digitales (La Teja, 16 dic 2024; voz de un solo taller [V la cita, I la generalización]): el chanchito puede ser tradición que pasa al teléfono más que un hábito actual.]

### Cited Findings (de dónde viene el chanchito de barro)
- [V] En Costa Rica el chanchito se vuelve ícono del ahorro en la segunda mitad del siglo XX, sobre todo después de 1950 (Manuel Chacón, curador de numismática); antes se ahorraba en botijas (vasijas de barro con tapa de cuero, enterradas) y también en libros huecos que repartían los bancos; José Antonio Madrigal Chaves (76 años, Santa Ana) lleva 60 años haciéndolos en torno — [La Nación, 2023-02-05](https://www.nacion.com/revista-dominical/como-han-guardado-los-ticos-su-platita-historia-de/L7RSXE7EP5B7RIGVJVUDQA24RA/story/). [V escéptico] La misma nota dice que Santa Ana tenía 35 talleres de alfarería en 1985 y hoy quedan 6 o 7.
- [V] En Alajuelita, el taller La Estrella del Sur (Miguel Ortega, tercera generación; su hijo Israel moldea y su hija Karen Paola pinta) hace hasta 500 piezas por semana en un horno de leña, en nueve tamaños numerados del 1 al 9 y precios de 1.000 a 14.000 colones — [Teletica, 2024-11-26](https://www.teletica.com/masqn/los-chanchitos-de-barro-de-la-estrella-del-sur-40-anos-de-tradicion-artesanal-en-alajuelita_371879). Otra nota habla de Jorge Ortega y Ana Chavarría (más de medio siglo, Artesanía Dayani) — [Teletica, 2025-09-01](https://www.teletica.com/masqn/como-un-simple-chancho-de-barro-se-convirtio-en-simbolo-de-ahorro-y-prosperidad_391584). Son talleres distintos o la misma familia; las notas no lo aclaran [NV]. [Verificado 7 oct: segunda fuente del taller La Estrella del Sur, La Teja, 16 dic 2024 [V]: confirma tercera generación, la hija que pinta, «más de cuatro décadas» y «nueve tamaños». No repite las «500 piezas por semana» (dice que cada chanchito tarda «un poquito más de una semana»): esa cifra sigue solo en Teletica.] [V escéptico] Ortega y Chavarría trabajan en Alajuelita, no en Santa Ana.
- [V] **Color:** hoy predomina el amarillo; antes era el color natural del barro; el cambio fue para «llamar más la atención de los compradores» (misma nota de 2025). ~~Esta nota no menciona rojo ni verde: eso es de las fotos de Wilmer, [NV] en fuentes.~~ [verificado 7 oct: la nota de 2025 no los menciona, pero La Teja (16 dic 2024) sí [V]: en La Estrella del Sur «se le pasa una mano de amarillo como base y después los otros colores»; «el amarillo se pasa con brocha gorda y el rojo, verde o azul con pistola». La foto de los chanchos terminados de esa nota muestra cuerpo amarillo, hocico, orejas y franjas rojas, y vetas verdes y azules de borde suave, de pistola [V imagen, 7 oct; la foto es © de La Teja y no se guardó]. El modelo «Coqueta» sigue [NV]. Las fotos de Wilmer siguen sin verse. Ojo para el arte: el color sale de pistola con degradado, no de franjas limpias, y eso choca con la regla de línea tinta uniforme del arte aprobado; decide Wilmer si se traduce o se imita.]
- [V] Alajuelita tiene la alfarería en su escudo (1976): en la calle Cambronero, «La Alfarera», había unas diez fábricas — [Wikipedia, Cantón de Alajuelita](https://es.wikipedia.org/wiki/Cant%C3%B3n_de_Alajuelita).
- [V] Anécdotas (La Nación, 2009): comprado en el mercado de Puntarenas en 1970; se sacaban las monedas con un alambrito «para no dañarlo»; hermanas que robaban monedas con un gancho de pelo — [La Nación, 2009-10-18](https://www.nacion.com/archivo/yo-me-acuerdo-anecdotas-de-aquel-chanchito-de-barro/HARIPUNMI5FJ3ALN2ASIA26MNM/story/). [I] Sugieren que lo normal era romperlo para sacar la plata.
- [V] El origen del cerdito: Teletica y La Nación repiten la historia del «pygg» (arcilla) confundido con «pig»; Wikipedia dice «probablemente» y que viene de un juego de palabras; también cita el cerdo chino de la abundancia — [Wikipedia, Alcancía](https://es.wikipedia.org/wiki/Alcanc%C3%ADa_(recipiente)). Es una teoría, no un hecho [I].
- [V] Otra nota (2017) lo llama «el mejor método de ahorro que teníamos en Costa Rica durante los años 50 y 60» — [Teletica](https://www.teletica.com/test-1/alcancia-de-barro-el-metodo-de-ahorro-mas-antiguo-en-costa-rica_154721).
- [V] Competencia con cerdito: la app Puerquito usa un cerdo rosado ~~con lentes redondos y saco negro~~ [corregido: con un monóculo (un solo lente redondo con cordón) en las metas, saco negro y corbatín rojo; el ícono es un cerdito rosado de ojos cerrados en arco, con cejas gruesas y una moneda, sin lentes (`cruces.md` 3; escéptico de F6, que amplió cinco capturas)] en fondo oscuro (`f2-puerquito-chanchito.jpg`, la miré) [verificado 7 oct, viendo las 5 capturas de la ficha de Costa Rica [V]: el saco negro y el lente redondo sobre un ojo se confirman; la interfaz mezcla español e inglés y usa «$»]. **Conflicto entre revisiones:** el escéptico de F5 había leído en el ícono «lentes oscuros levantados sobre la frente» y un guiño; `cruces.md` sigue al de F6. Quien aplicó las correcciones no reabrió las capturas (`f2-puerquito-chanchito.jpg`, `f2-puerquito-metas.jpg`): queda así hasta que alguien las mire otra vez [verificado 7 oct: alguien las miró; ver la nota de arriba, las dos lecturas son ciertas según el tamaño del ícono]. Puerquito tiene 29 calificaciones en Costa Rica (4,9), 2 927 en EE. UU. y 1 339 en México (`cruces.md` 3) [verificado 7 oct: confirmadas por consulta directa por país; suman 4 815 en ocho tiendas con el mismo id. Es de la categoría Utilidades y no se actualiza desde el 5 ago 2024: pesa menos como competencia viva]. El chanchito aprobado de Homecoming es un cerdito durazno sobre una cómoda índigo (`piggy-day.png`, la miré; la variante con perezoso en el cuadro es la de `4-nuevas-v732`).
- ~~[NV] «Hay muchos cerditos en marcas de finanzas»: lo creo, pero solo comprobé uno.~~ [verificado 7 oct, [V] en la tienda de Costa Rica (apps, no bancos): de 38 apps con piggy, alcancía, chanchito, hucha o frasco en el nombre, 24 son un cerdito en el ícono y 5 un frasco de vidrio con monedas o brillos; ninguna es de un banco y casi todas tienen 0 calificaciones en CR.]

### Comparación (juicio mío, [I] salvo donde diga lo contrario)

| Criterio | Tarrito con lentes | Chanchito tico |
|---|---|---|
| ¿Se reconoce? | Poco antes de conocerlo; dentro de la app ya tiene siete niveles y noche | Mucho para ticos adultos (recuerdo de infancia, [V] La Nación 2009). Un cerdito como alcancía se lee en cualquier país |
| ¿Es propio? | Alto: no vi otro frasco con lentes como marca de finanzas, pero no busqué a fondo [NV] [verificado 7 oct: no hay un frasco con lentes entre los 38 íconos, pero sí un cerdito-alcancía con lentes de sol puestos en la tienda de CR, «Mi Alcancía: Alcanza tus metas» (id 6749067642; categoría Finanzas, primera salida 2 ago 2025) [V]; va a la lista de anterioridades para el abogado. La búsqueda de marcas sigue sin hacerse] | Medio-bajo como cerdito (hay uno ~~con lentes~~ [corregido: con monóculo en las metas] en Puerquito [V]); alto solo si se vuelve «barro tico» reconocible |
| ¿Sirve para animar? | La tapa salta, las monedas caen, los lentes resbalan; el vidrio no se deforma, así que se anima por piezas | Cuerpo rígido de barro: se anima moviendo la pieza entera, moneda que entra, saltito, cola; la tradición lo vuelve un objeto, no un animalito blando |
| Paleta | Nativo: índigo, celeste, albaricoque | El amarillo, rojo y verde chocan con índigo y albaricoque (F6 dice que chocan menos de lo que parece, por unos ΔE de 37,2 y 32,2; su propio escéptico responde que un ΔE de 30 a 40 es una diferencia grande y que la medida es de una foto de museo con luz de estudio). ~~El color natural del barro [V] es durazno y albaricoque: ese sí calza~~ [corregido: [V] antes predominaba el color natural del barro (Teletica 2025); [V imagen, escéptico] en las fotos ese barro es terracota café, no durazno. Traducirlo a durazno y albaricoque es una decisión de paleta, no un hecho] |
| Deuda y no solo ahorro | El tarrito es el colchón de emergencia: lo que impide volver a endeudarse (así lo usa la app) | El chanchito es ahorro puro; «romperlo» para pagar es una imagen fuerte pero destructiva. La imagen tica de deuda es la libreta de fiado, no el cerdito |
| Riesgo de postal | Bajo | Alto: souvenir amarillo y rojo; los colores se vendieron para llamar la atención [V]; el rojo-amarillo-verde juntos pueden leerse como otros países [I] [corregido: ahora [V] según el escéptico de F6 con en.Wikipedia y `cruces.md` 6: juntos son la bandera de Bolivia (y los colores panafricanos), no un código tico; la bandera de Costa Rica es azul, blanco y rojo] |
| Como loguito a 48 px | Silueta de frasco + tapa: simple y distinta | Silueta de cerdito: se confunde con otros cerditos |

### Inferences
- [I] El **barro natural** es la clave: lo que se pintaba antes del amarillo [V] ~~cae en durazno y albaricoque~~ [corregido: en las fotos es terracota café; se puede traducir a durazno y albaricoque, y eso es una decisión de paleta]. Una versión «en paleta» del chanchito tico ~~no necesita inventar nada: usa el color de barro de antes y pinta flores en índigo y celeste~~ [corregido: las flores no están en la foto más parecida del repo (`f6-nacion-chancho-pintado-castro.jpg`: amarillo con manchas rojo-anaranjadas y una franja verde, sin flores); la foto de barro natural con flores es de otra fuente (`f6-nacion-chancho-barro-flores.jpg`: barro terracota con un panel gris azulado con flores); las fotos de Wilmer nadie las vio].
- [I] No ponerle lentes: ese sería el tarrito ~~y también Puerquito~~ [corregido: el escéptico de F6 dice que esto exagera, porque unos lentes oscuros ovalados no son un monóculo; pero sí existe un cerdo con anteojos en el mercado] [verificado 7 oct: y hay un cerdito-alcancía con lentes de sol puestos en la tienda de Costa Rica (id 6749067642)].
- [I] Dos personajes pueden convivir si cada uno tiene un trabajo: el tarrito es el compañero del día a día (progreso, ahorro); el chanchito tico aparece en momentos tradicionales (aguinaldo, Navidad, un sticker de logro) y en redes como guiño. [escéptico de F6] F6 dice que dos personajes dividen el reconocimiento; no hay evidencia de ninguno de los dos lados [I].
- [I] Decisión de Wilmer con una prueba barata: ponerlos en una sola tinta a 48 px y a tres personas (prompt P4).

### Gaps
- No vi sus fotos: la forma exacta y el reparto del rojo y el verde salen de lo que él dijo [NV].
- No encontré el pueblo de origen más antiguo: las notas ponen la fabricación en Alajuelita y Santa Ana, y la compra en Puntarenas en 1970; no hay fuente de dónde empezó [NV].
- «Chancho» tiene usos feos en el habla; no verifiqué cómo suena en logos [NV].

---

## 6. Arte chico en las hojas: cómo no perderlo y mantenerlo parejo

### Takeaway
Las hojas ya tienen arte chico lindo; lo que hay que cuidar es que las nuevas piezas salgan de la misma familia (bloque de estilo, 3/4, sombra albaricoque, seis colores) y que pesen poco. Se resuelve con una hoja de objetos (un solo archivo) y piezas simples.

### Cited Findings
- [V] En las hojas de `inventario-v757-1.jpg`: «Pagos de este mes» lleva un mapa con calendario chico arriba a la derecha; «Me cayó plata extra» lleva el avioncito sobre libros; «Lo básico», un monedero con plato; «Historial», un sobre; «Ya pagué», «Deuda», «Tu mes» y «Agregué a mi ahorro» no llevan arte (Wilmer: «hay arte muy lindo que no me gustaría perder»).
- [V] El tamaño real de esas piezas es `.card-art` de 96×72 px — `arte/prompts/arte-v729.md`.
- [V] Las piezas simples de v6 pesan poco (taza 21 KB, sobre 21 KB, planta 18 KB, base64, día y noche juntos), las de v7.32 más (85 a 111 KB por variante) — medido en `app/index.html`.
- [V] CLAUDE.md anota la opción de reducir a 480×360 sin cambiar dibujos, para el peso.

### Inferences
- [I] Regla: cada hoja puede llevar una sola pieza y siempre la misma ubicación (arriba a la derecha), sin texto. Si una hoja no tiene arte, no se inventa uno por inventar.
- [I] A 96×72 el detalle se pierde: pocas formas grandes, nada menor al 3 % del ancho (la misma regla que ya usan los prompts).
- [I] Una hoja de 8 objetos en una imagen (prompt H2) baja el trabajo de aprobar y da coherencia; el código la recorta (integrar, no dibujar).
- [I] «Ya pagué» tiene un objeto propio: la libreta de fiado con una línea tachada (prompt H1). ~~Es lo más tico de todo el pack y cuenta «ya quedó» sin vergüenza.~~ [corregido: «lo más tico» y «sin vergüenza» son [I] sin probar. El fiado era confianza entre vecinos y, para quien lo pedía, el último recurso (ver sección 1). Dos riesgos de diseño [I]: (a) la libreta es del acreedor, y en la app la deuda es de tarjeta o préstamo, no de pulpería; (b) tachar la línea es cosa del pulpero: aquí tacha quien debía. En inglés, «ledger» no es «libreta de fiado» (regla 7: la interfaz es bilingüe y el objeto cambia de sentido). Antes de poner H1 en «Ya pagué», probar con las 5 personas la libreta contra un objeto neutro, preguntando qué sienten. No llamarlo «fiado» en pantalla.]
- [I] El perezoso del cuadro en el chanchito aprobado es un guiño ya aprobado; no lo extendería a más piezas (sección 1: es motivo de postal). La decisión es de Wilmer.

### Gaps
- No medí cuánto pesaría una hoja de 8 objetos ni sus recortes.
- Si Wilmer prefiere quitar el arte de alguna hoja, falta la comparación con otras apps (la hacen otros investigadores).

---

## 7. App nativa: peso, resolución y piezas separadas para animar con Lottie o Rive

### Takeaway
Con app nativa se cae el límite del archivo único de la web, pero conviene no gastarlo: una escena completa pesa 60 a 115 KB en WebP. Lo que sí cambia es que el arte tiene que llegar en **piezas sueltas, registradas y completas por detrás**, para poder moverlas; una imagen plana no sirve para animar. [escéptico] Pedirle eso al modelo es justo lo que el repo ya vio que no sale (piezas que calcen al píxel): ver «La prueba que puede fallar» y T0. [F7, notas del investigador, sin su escéptico] Con arte que dibuja un modelo de imagen, lo más barato y seguro son piezas recortadas con transparencia y movimiento en código (SwiftUI, Compose); Lottie y Rive valen si alguien va a armar el personaje con capas o huesos; el peso lo ponen las imágenes, no el formato [I] [verificado 7 oct: Rive misma dice que las imágenes, el audio y las fuentes son «often the biggest source of bloat in .riv files»; y las cifras de «10 a 15 veces más chico» de Rive y de «12 veces» de LottieFiles son de vendedores, contra un JSON sin comprimir y ninguna con arte raster, así que no sirven para decidir entre Rive y dotLottie].

### Cited Findings
- [V] Pedido de Wilmer: «esto se va a volver un app nativo entonces no pensemos solo en web app». La coordinación agrega: el arte puede ir dentro de la app instalada, y las animaciones del personaje y de la casa pueden hacerse con Lottie o Rive; hay que listar las capas necesarias.
- [V] **Pesos medidos** con Pillow en esta sesión, sobre arte aprobado (PNG original → WebP calidad 80 → PNG-8 de 64 colores; no revisé a ojo la calidad del PNG-8):

| Pieza aprobada | PNG original | a 960 px: WebP / PNG-8 | a 1440 px: WebP / PNG-8 |
|---|---|---|---|
| Casa (`house-fondo-day.png`) | 857 KB | 69 KB / 31 KB | 115 KB / 56 KB |
| Tarrito vacío (`jar-empty-day.png`) | 724 KB | 33 KB / 17 KB | 57 KB / 32 KB |
| Tendedero (`tendedero-day.png`) | 539 KB | 61 KB / 21 KB | 99 KB / 34 KB |
| Ventana (`window-day.png`) | 302 KB | 23 KB / 13 KB | 38 KB / 25 KB |

  El WebP sin pérdida de la casa a 960 px pesa 350 KB: con seis colores planos conviene el WebP con pérdida ~~o el PNG-8~~, no el sin pérdida.

  [V escéptico] Reprodujo estas cifras con las imágenes de `arte/aprobadas/` y coinciden dentro de 1 KB (casa a 960: 68 KB WebP y 30 KB PNG-8; a 1440: 115 y 55; tarrito vacío a 960: 32 y 17; a 1440: 56 y 32; tendedero a 960: 61 y 21; a 1440: 98 y 34; ventana a 960: 23 y 13; a 1440: 37 y 24; WebP sin pérdida de la casa a 960: 349 KB). Tres matices: (a) ~~PNG-8 de 64 colores~~ [corregido: no es utilizable, porque cambia los colores. El papel (250, 240, 224) pasa a (229, 229, 228), un gris; el 98 % de los píxeles de papel y el 82 % de los de durazno se desvían más de 12 por canal; índigo y albaricoque casi no cambian. Los 31 KB son de una imagen con el fondo gris. Solo valdría con una paleta de los seis colores más sus mezclas, no con una genérica]; (b) el tarrito mide 1254 × 1254, así que «1440 px» es una **ampliación** del 15 %; (c) todo es de una sola imagen plana: **el peso de «10 a 20 capas» sigue sin medirse**.
- [V] Rive: una malla deforma una imagen raster moviendo vértices; los huesos pueden mover una imagen entera (pieza rígida, sin deformarla) o deformar una imagen con malla; el contorno de la malla se traza con un umbral de alfa y «solo se renderiza el área dentro del contorno» — [Rive docs, Meshes](https://raw.githubusercontent.com/rive-app/rive-docs/main/editor/manipulating-shapes/meshes.mdx) y [Bones](https://raw.githubusercontent.com/rive-app/rive-docs/main/editor/manipulating-shapes/bones.mdx) (leídos en el repositorio de documentación; el sitio rive.app estaba bloqueado) [verificado 7 oct: reproducido en `rive.app/docs`, que ya abre; el repositorio dice lo mismo. «Alpha» es «the transparency threshold used to detect the image edge». Huesos: para deformar una imagen hay que agregarle una malla y atar sus vértices a uno o más huesos. [V]].
- [V] Lottie: la especificación tiene el activo «Image» y la capa «Image Layer», y dice que los formatos de imagen soportados dependen del reproductor, con JPEG, GIF, PNG y SVG como comunes — [lottie-spec, assets](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/assets.md) y [layers](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/layers.md). [V escéptico, especificación] La frase literal: «Image formats supported vary depending on the player. Some commonly supported formats are JPEG, GIF, PNG and SVG». **WebP no está entre los comunes.** Todos los pesos de arriba son de WebP o de PNG-8: para Lottie, medir en PNG; si el reproductor nativo no abre WebP, el peso real es de 3 a 12 veces el medido [I]. [Verificado 7 oct: la frase de la especificación se reproduce en `lottie.github.io/lottie-spec` [V] y en las páginas de Assets y Layers no aparece «webp». Matiz: la estructura de un `.lottie` en la documentación de LottieFiles usa un `logo.webp` como ejemplo y su importador universal acepta WebP, pero ninguna página dice si el reproductor de iPhone lo decodifica: no está probado. Medir el peso en PNG y en WebP y probar en el reproductor elegido. Rive sí admite WebP.] Rive [V escéptico, documentación]: las mallas deforman imágenes raster moviendo vértices; los huesos mueven partes rígidas sin deformarlas; para deformar una imagen hay que primero agregarle una malla; ~~los formatos de imagen que admite quedan [NV]~~ [verificado 7 oct: Rive admite imágenes JPEG, PNG y WebP y recomienda WebP para casi todas las imágenes raster; en Unity, por ahora solo PNG y JPEG. También importa archivos PSD por capas (las capas llegan ya colocadas; las ocultas no entran) y deja elegir si las imágenes van dentro del `.riv` (por defecto) o se cargan aparte [V]].
- ~~[NV]~~ [V, verificado 7 oct] Lottie con imágenes embebidas en base64 infla el JSON: la documentación de LottieFiles dice que el JSON lleva las imágenes «As Data URIs only» («Image data is embedded as a base64 PNG inside the Lottie JSON, which inflates file size») y que dotLottie las guarda aparte en la carpeta `i/`. Medido el 7 oct con dos piezas aprobadas (a 960 px): el base64 pesa ×1,33 del binario, y Deflate sobre un PNG o WebP ya comprimido gana solo 0,4 a 2 % (casa en WebP: 73 774 B → 73 301 B), así que el «92 % menos» de LottieFiles no se puede esperar con arte raster; no armé un `.lottie` real. Si alguna vez se usa Lottie con arte raster, que sea dotLottie y no JSON. [NV] Que `lottie-ios` no soporte algunas funciones de After Effects sigue sin leerse: lo que se leyó es de la **exportación**. La matriz de LottieFiles dice que las expresiones, las capas de cámara, de luz y de ajuste, el brillo (Glow) y el audio no se exportan a Lottie y que el 3D queda a medias [V], pero esa página está marcada «[needs testing]» (borrador). Y las fuentes de LottieFiles no coinciden entre sí: otra página dice «Cross-Platform Expressions: Fully Supported» para dotLottie, y la de ThorVG lista «Expressions: JavaScript expression evaluation». La matriz por reproductor está en hosts que siguen cerrados (`airbnb.io` redirige a `lottie.airbnb.tech`; `lottie.canilottie.com`, 403).
- ~~[NV]~~ [V, verificado 7 oct] Rive tiene runtime nativo para iOS (UIKit y SwiftUI; iOS 14 o más) y para Android, sobre un núcleo común en C++, y máquinas de estado: [Rive, runtime de Apple](https://rive.app/docs/runtimes/apple/apple). ~~Con entradas~~ [verificado 7 oct: las «entradas» (inputs) están en desuso: para trabajo nuevo la documentación recomienda el enlace de datos (propiedades de un modelo de vista: números, booleanos, disparadores, textos, enumeraciones, colores, imágenes, listas); los archivos con entradas siguen funcionando]. Tamaño del runtime (documentación de Rive, enero de 2026): iPhone ~1,67 MB de descarga y ~4,66 MB instalado; Android ARM-v8a 2,40 MB y 7,03 MB; es decir, cerca del triple de los ~0,6 MB de los siete niveles del tarrito [V, cifra de Rive, sin medir en Homecoming]. Rive misma avisa que las imágenes, el audio y las fuentes son lo que más pesa en un `.riv`.
- [V, verificado 7 oct] **Rive, licencia y costo.** Los runtimes son de código abierto con licencia MIT, para uso personal y comercial. El editor es un servicio con cuenta; para exportar un `.riv` sin la pantalla de presentación de Rive hace falta un plan pago: Cadet (hasta 3 puestos) cuesta 108 USD por puesto al año (9 USD al mes pagando el año; 17 USD al mes pagando mes a mes, según la documentación). **Las páginas de Rive no coinciden entre sí:** la página de precios dice que el plan Free exporta con una pantalla de Rive y la documentación dice que exportar para runtime es de planes de pago; tampoco coinciden en Voyager (304 USD al año contra 32 USD al mes): no citar Voyager. Exportar el archivo fuente de respaldo (`.rev`) también es de planes de pago: quien deja de pagar puede quedarse con el `.riv` pero no con una copia editable. Importar archivos `.lottie` a Rive es solo del plan Enterprise, así que cambiar de motor después no sale gratis. Los términos del editor (`rive.app/docs/legal/terms-of-service`, actualizados el 20 may 2026) traen una cláusula contra contenido «machine- or randomly-generated», que por el contexto parece contra el spam; con arte hecho por un modelo de imagen, lo lee el abogado antes de pagar [I]. (Otro verificador buscó `/terms`, `/legal` y `/privacy` en la raíz de rive.app, dio 404 y no halló los términos: están bajo `/docs/legal/`.) Antes de comprar, preguntarle a Rive qué hace hoy el plan Free.
- [V, verificado 7 oct] **Rive tiene una línea de comandos pensada para agentes de código** (`rive.app/docs/cli/agents`): la escena se escribe en texto («Rive Markup Language»), se compila a `.riv` y «a project is a folder of text and assets», así que se guarda en git; en la carpeta, `.png`, `.jpg`, `.jpeg` y `.webp` se vuelven imágenes. Para un `.riv` sin marca hace falta iniciar sesión y un plan Cadet o más. Que esto abarate el «armar» es inferencia [I] y no se probó; y abre una pregunta para la regla 8 (ver la pregunta 5).
- [V] El arte de hoy ya se arma con piezas: la casa es un fondo «sin piezas» más tres piezas aisladas por diferencia de píxeles (`herramientas/casa_v740.py`); el tarrito tiene la tapa aparte y los niveles alineados por escala y corrimiento (`herramientas/tarrito_niveles.py`).
- [V] OpenAI: para ediciones, repetir lo que no cambia y pedir el fondo transparente otra vez; el PNG o WebP conserva el alfa y el JPEG no — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb).

### Inferences
- **Resolución [I].** Un iPhone muestra 390 pt con 3× = 1170 px de ancho. Conviene generar a 1448 (como hoy) y entregar entre 1170 y 1440 px de ancho. Los 960 px eran por el archivo único. [corregido por el escéptico] Los tamaños de los prompts son los que el repo recibió del chat; en el chat solo se pide la proporción. Y el tarrito mide 1254 × 1254: 1440 es ampliarlo.
- **Peso [I].** Una escena completa ronda 60 a 115 KB (WebP). Un juego de 10 a 20 capas planas debería caber entre 150 y 400 KB por escena; no lo medí. [escéptico] Sigue sin medirse: todos los pesos medidos son de una imagen plana.
- **Lottie o Rive [I].** Rive calza mejor con el tarrito y el chanchito: cambiar de boca con ~~entradas de la máquina de estados~~ [verificado 7 oct: una propiedad de enumeración del modelo de vista (enlace de datos); las «entradas» están en desuso], tocar al personaje, y (si se quiere) una malla para un respiro suave. Lottie calza con escenas pasivas y en bucle: viento en la casa, bus que cruza, lluvia. Ninguna de las dos es obligatoria; la elección es de Wilmer y de quien programe. No probé ningún runtime. [Verificado 7 oct: Rive necesita una cuenta y un plan de pago para publicar sin su marca (ver arriba); Lottie solo mueve capas de imagen («Position, scale, rotate», opacidad, máscaras vectoriales; sin malla), y Rive las deforma con malla y huesos: calza con la idea de Lottie para piezas rígidas y pasivas, y Rive si el chanchito tiene que doblarse. No se probó con un reproductor real.]
- **Regla 8 [I].** Recortar, ordenar y mover capas que generó el modelo es integrar. Convertir el arte en vectores con un trazador automático, o dibujar piezas con código, sería otra cosa: que lo decida Wilmer antes. **Va como pregunta para Wilmer.** [F7, notas] «Mover piezas del modelo es compatible; redibujar formas en Rive o Lottie no, salvo que solo "arme" el arte aprobado» [I]. Caso a decidir: si el modelo no entrega la parte escondida (el vidrio detrás de los lentes), ¿vale que el código la rellene? La regla 8 dice que el código no dibuja.
- **Qué cambia en cada prompt [I]:** (1) piezas sueltas, cada una en su PNG; (2) todas registradas: mismo lienzo y misma posición, para que apiladas den la imagen completa; (3) cada pieza completa por detrás (el sol entero aunque los cerros lo tapen, el vidrio liso detrás de los lentes) y con un borde extra de unos 12 px donde se superpone; (4) sombras y reflejos en su propia capa; (5) las piezas rígidas se mueven enteras (mover, rotar, escalar, mostrar u ocultar), y lo orgánico (el chanchito) puede usar malla en Rive; (6) un solo juego de partes de cara en vez de seis tarritos completos. [V escéptico] Ojo con (3): lo escondido no existe en la imagen aprobada; el modelo tiene que inventarlo sin referencia (por ejemplo, el vidrio detrás de los lentes).
- **Capas por personaje o escena [I]:**

| Qué | Capas mínimas | Cómo se mueve |
|---|---|---|
| Tarrito | vidrio, reflejo, tapa, lentes, nariz, 6 bocas, sombra, monedas (montón y una suelta de frente y de canto) | tapa salta; lentes resbalan o suben; la boca cambia; la moneda cae; el montón sube de nivel |
| Escena de la casa | cielo, sol entero, 2 nubes, cerros de atrás y de adelante, casa sin piezas, mecedora, arbusto, agave, calle, poste, cables, luz del farol, bus, pulpería | mecedora, arbusto y agave se mecen (ya existe); nubes y bus cruzan; el sol baja; el farol y las ventanas se encienden |
| Camino | cinta del camino (con su trayecto), 5 hitos sueltos, casa, cerros, cielo, nubes | el marcador (el tarrito) recorre el trayecto; los hitos pasados se «prenden» |
| Chanchito tico | cuerpo liso, pintura (flores y puntos), 2 orejas, ojos abiertos y cerrados, cola, moneda, sombra | saltito, orejas, ojos que se cierran al recibir la moneda |
| Hoja «Ya pagué» | libreta, raya tachada aparte, lápiz, 2 monedas | la raya se dibuja de izquierda a derecha |

- **La prueba que puede fallar [I].** Apilar todas las capas de una pieza y restarlas contra la imagen completa aprobada: ~~si se ve a ojo una línea corrida o un hueco, esa capa se repite~~ [corregido: a ojo no se ve 1 px; hace falta un umbral numérico, por ejemplo más del 0,3 % de píxeles con diferencia > 24/255 = falla]. Hay que verla fallar al menos una vez antes de confiar. ChatGPT casi siempre redibuja al editar [V] (`arte-v729.md`), así que el registro perfecto no está garantizado: el código alinea por escala y corrimiento [V], pero no corrige líneas redibujadas ni inventa lo que está escondido.
  - [V escéptico, simulación en una copia con el tarrito aprobado; no con piezas salidas del modelo] **Sensibilidad.** Una capa corrida 1 px hace que el 2,3 % de los píxeles del dibujo difiera más de 24/255; 2 px, 3,5 %; 5 px, 7,2 %; una escala de 1,005, 5,3 %. Volver a suavizar los bordes sin mover nada da 0,00 %. Con el umbral numérico detecta un píxel de error.
  - **Punto ciego.** Con una capa de lentes y un vidrio con un hueco donde van los lentes (el modelo no dibujó lo escondido), apilar y restar da 0 píxeles de diferencia: pasa. Al subir los lentes 60 px queda un hueco de 25 118 píxeles (el 60 % de la zona de los lentes) donde se ve el papel. La prueba no ve lo que está debajo de otra pieza, justo lo que la animación va a descubrir.
  - **Falta una segunda prueba:** mover cada pieza móvil (tapa +60 px, lentes ±30 px, boca) y ver que no aparece fondo ni un borde donde no hay (`cruces.md` 9).
  - **Probablemente nunca pase** con piezas redibujadas por el modelo: un error de 3 a 5 px es lo normal (ver T0 en «Prompts: estado»).
  - **Antes de apilar,** limpiar el alfa < 13 como hace `noche_nueva.py`: varios PNG aprobados tienen hasta 1,3 % de píxeles con alfa entre 1 y 12; con 9 capas encima se acumulan en una neblina [I].
- **Noche [I].** Cada capa pasa por el mismo mapa de paleta que hoy (`noche_nueva.py`), una por una; ~~las reglas del tarrito (contorno, nariz y boca en crema; lentes oscuros con borde crema fino) valen por capa~~ [corregido: `convertir()` solo manda la tinta a crema; una capa de lentes sola quedaría crema sobre vidrio oscuro, al revés de la regla. Los lentes oscuros con borde crema salen de máscaras que dependen del vidrio (`tarrito_niveles.py`, `tarrito_v736.py`). La noche por capas necesita código nuevo para los lentes y quizá para la nariz y la boca, que están sobre el vidrio]. Ningún color fuera de los seis.
  - [V escéptico, corrió `convertir()` en una copia, sin scipy] Cada píxel se proyecta sobre la línea entre **dos** de los seis colores (15 pares), se interpola entre los dos colores de noche y se suma el residuo. No se cae con colores ajenos, pero sale mal: verde hoja (60, 150, 70) → (217, 255, 201); verde oscuro (30, 90, 50) → (227, 255, 213), así que los tres verdes terminan casi iguales y claros; gris medio (128, 128, 128) → (249, 242, 229), casi el papel; negro → (209, 198, 173); rojo (200, 40, 40) → (255, 140, 126), salmón; café (120, 80, 50) → (255, 213, 165); amarillo (240, 200, 40) → (251, 213, 48), que casi sobrevive.
  - Prueba nueva: pasar cada capa por una comprobación de colores (todos a menos de 12 del conjunto de seis) antes de convertir.

### Gaps
- No probé Lottie ni Rive con arte raster de este tipo; no sé cuánto pesa un `.riv` o un `.json` armado con estas capas.
- No sé si ChatGPT entrega 9 capas del tarrito que calcen entre sí; es lo primero que hay que probar (T0). [escéptico] Lo más barato es una prueba mínima de dos piezas (vidrio sin lentes y tapa); ver «Prompts: estado».
- [escéptico] Falta decir que toda animación nueva respeta el movimiento reducido: la app ya tiene `prefers-reduced-motion` en la casa; en nativo, el ajuste del sistema, con fundido o pose fija [I, notas de F7].
- No sé qué motor elegirá el equipo de la app nativa ni si habrá un diseñador de movimiento.
- Las páginas de Lottie y de Rive en la web están bloqueadas; cité la especificación y el repositorio de documentación. [Verificado 7 oct: `rive.app`, `lottiefiles.com`, `docs.lottiefiles.com` y `lottie.github.io` abren con `curl` (la herramienta de lectura los rechaza); `help.rive.app` redirige a `rive.app/docs`, `docs.rive.app` da 000, `airbnb.io` redirige a `lottie.airbnb.tech` (CONNECT 403).]

---

## 8. Prompts: estado

Quien aplicó las correcciones **no reescribió ningún prompt**: decidir el texto final es de Wilmer y probarlo es de ChatGPT. Acá va el estado de cada uno y qué corregir según el escéptico y `cruces.md`. El texto original, sin tocar, está en la sección 9, con la misma lista de correcciones bajo cada título. Ningún prompt corrió en ChatGPT: [NV].

**Estados.**
- **probar primero:** se puede correr, con el ajuste que dice la fila; su resultado informa decisiones grandes.
- **probar después:** espera el resultado de otro prompt.
- **reescribir antes de usar:** el texto tiene un error o una contradicción.
- **no usar todavía:** espera una decisión de Wilmer o un cambio de pantalla en el spec.

**Cuántos hay en cada estado (de los 18, sin contar los dos bloques):** probar primero 4 (T0, T1, H1, P2) · probar después 6 (T2, T3, T4, T5, P3, P4) · reescribir antes de usar 2 (H2, P1) · no usar todavía 6 (B1, B2, B3, C1, C2, C3).

**Los del chanchito (P1, P2 y P3, y P4 que usa la salida de P1) dependen de dos fotos que Wilmer mandó (alcancías de barro amarillas con rojo y verde). Nadie las vio**: no están en el repo, y ni el investigador ni el escéptico las miraron. Lo que se sabe de forma y color sale de lo que Wilmer dijo y de fotos de prensa de otras fuentes. La más parecida del repo, `f6-nacion-chancho-pintado-castro.jpg`, es un cerdito de barro amarillo con manchas rojo-anaranjadas en la cabeza y el lomo y una franja verde, envuelto en plástico, sin flores [V imagen, escéptico]. Las flores vienen de otra foto (`f6-nacion-chancho-barro-flores.jpg`: barro terracota con un panel gris azulado con flores). Teletica 2025 dice «predomina el amarillo» y no menciona rojo ni verde [verificado 7 oct: La Teja 2024 sí los nombra; ver la sección 5]. Si las fotos de Wilmer son como la de Castro, P1 produce un chanchito que no se parece a ninguna de ellas. Antes de mandar nada hay que mirar las fotos de Wilmer.

### Tabla de los 18 prompts

| Código | Para qué | Estado | Qué corregir (escéptico y `cruces.md`) |
|---|---|---|---|
| B1 | Escena principal de la bienvenida: la casa en su calle al atardecer (vertical 4:5) | **no usar todavía** | (1) Primero decide Wilmer el formato (pregunta 2): el vertical 4:5 sube el arte de 255 a 425 px, empuja «Empezar» unos 170 px y lo saca de la primera pantalla en 375 × 667 y 360 × 740. Una casa más grande necesita arte nuevo con otra proporción (`cruces.md` 7). (2) Cambiar «88 % del ancho… igual de grande que en la imagen 1» por «cabe el 97 % del ancho, como en la imagen 1»: a 88 % la casa queda un 9 % más chica. (3) Quitar bus, pulpería y cables: en el 12 % que sobra no caben; «al fondo de la calle» detrás de una casa vista de frente es ambiguo; los cables de 1–2 px incumplen el 3 %. Dejarlos para una segunda capa o para el camino. (4) Cambiar «cerros del Valle Central» por «cerros» sin nombre, o un horizonte neutro (sesgo regional). (5) Pedir proporción, no píxeles: el 4:5 probablemente llegue como 2:3 o 3:4. (6) El segundo mensaje (noche) depende de que el chat redibuje la imagen sin cambiar colores: es el método de la ventana con luna, no probado. (7) Choca con el BLOQUE COMÚN (escena contra objeto) y es largo: 573 palabras con el bloque, contra 120–150 de los prompts del repo. |
| B2 | La misma escena con lluvia, más tres variantes: verano, Navidad y 14 de setiembre | **no usar todavía** | (1) No pedirlo hasta que B1 esté aprobado: depende de una imagen aprobada que no existe; «el mismo encuadre píxel por píxel» no se puede exigir al chat. (2) Dejar solo la lluvia (la lluvia de la tarde ya es parte de la identidad del tarrito en T4). Tensión en el escéptico: también dice que el aguacero de la tarde es un patrón del Valle Central; si se deja, que no se presente como la época de todo el país [I]. (3) Verano e invierno no valen en el Caribe; elegir la época por la fecha del teléfono se equivoca en una provincia de siete. (4) Navidad: dejar fuera el portal y las figuras religiosas fue decisión del investigador, no de Wilmer (`cruces.md` 19), y «Navidad» como época fija no es neutra. Alternativa del escéptico: «diciembre» o «fin de año» con el aguinaldo como motivo, sin celebración (pregunta 4). (5) 14 de setiembre: es patriótico por definición y saldría solo cada setiembre; tendría que ser decisión de Wilmer, no un efecto de la fecha. |
| B3 | El barrio (pulpería, parada, árbol, poste) y la misma imagen «sin piezas», para que el código aísle cada pieza | **no usar todavía** | (1) Usar solo el método que funcionó (imagen base, variante «sin piezas» y diferencia por código) y con la casa a tamaño completo: «42 % del ancho» es una casa redibujada, no la aprobada. (2) El segundo mensaje («EXACTAMENTE la misma imagen» sin piezas) no se puede garantizar: en la casa v7.40 quedaron dos recortes descartados (`mecedora-descartada.png`, `plantas-descartada.png`) antes de que calzaran los tres que se usan. |
| C1 | Reemplazar el arte de «Cuánto del camino llevás»: camino de lastre con cinco hitos hasta la casa | **no usar todavía** | (1) No se lee en el hueco de 96 × 72 donde vive el arte del camino hoy: camino de 13 px, casa de 27 px, marcador de 13 × 19 px, hitos de unos 11 px, y el 3 % del ancho son 2,9 px. Necesita un hueco nuevo y más grande en Progreso: es cambio de pantalla y va primero al spec (pregunta 3; `cruces.md` 8). (2) Pide «misma casa, mismas rejas» y a la vez que mida el 28 % del ancho: es redibujar la casa. (3) Demasiadas piezas para una sola imagen (curva en S, cinco hitos, cerros, nubes, marcador). Si va grande, pedir solo el camino (una cinta y cinco hitos sueltos, como piezas) y que el código los coloque. |
| C2 | Alternativa del camino y sticker: carreta pintada tirada por bueyes | **no usar todavía** | (1) No adjuntar `f5-carreta-pintando-rueda.jpg`: es una foto de La Nación con derechos; meterla en un prompt de arte para una app comercial es riesgo de obra derivada [I]. Es pregunta para el abogado: el escéptico no concluye. Decir «la rueda de Sarchí» sin foto, o adjuntar una foto propia. (2) Riesgo de postal, que ya marcaba el investigador: probarlo solo si Wilmer quiere la alternativa. |
| C3 | Alternativa del camino: parada de bus al final de la tarde, con la casa chiquita al fondo | **no usar todavía** | (1) Dejarlo para después (escéptico); depende del tamaño del hueco del camino. (2) Dice «la imagen 2 es el estilo de la lluvia y el paraguas» y a la vez pide un sol bajo y ninguna lluvia. (3) El bus «de perfil entrando a la parada» y la casa al 22 % en una loma: otra casa redibujada. |
| T0 | Tarrito por capas (nueve piezas sueltas) para animar con Lottie o Rive | **probar primero (solo las piezas 1 y 3)** | (1) Correr primero una prueba mínima de dos piezas (vidrio sin lentes y tapa), con el umbral numérico y la prueba de mover, antes de gastar los otros 8 mensajes y los de B, C y P3. (2) Si falla (probable), cambiar el método: pedir un solo tarrito «sin lentes, sin nariz, sin boca, sin tapa» (una edición) y sacar las piezas por diferencia con el aprobado, como la casa v7.40 y la tapa de `tarrito_niveles.py`. Pedir al modelo solo lo que no existe: el vidrio liso y las bocas. (3) Pide el vidrio «completo» detrás de los lentes: eso no se ve en la imagen aprobada y el modelo lo inventa sin referencia. (4) «Mismo lienzo» y «lugar exacto» no se pueden exigir al chat: hay que alinear por escala y corrimiento al integrar. (5) La pieza 6 (hoja de bocas) no depende del lugar y es la más segura. (6) No pegar el BLOQUE COMÚN (contradice las piezas sueltas). El prompt tiene 346 palabras; con el BLOQUE COMÚN son 588, y 761 con el BLOQUE DE CAPAS. (7) La noche por capas necesita código nuevo para los lentes, la nariz y la boca. `cortes()` y `tarrito_niveles.py` encuentran la tapa por el color índigo: no cambiar ese color (`cruces.md` 6). |
| T1 | Hoja de seis caras del tarrito, para redes y animación chica | **probar primero (quinto en el orden del escéptico)** | (1) Cara 4 («lentes levantados hasta la frente»): inventa ojos. El motivo «copia el ícono de Puerquito» no se sostiene con `cruces.md` 3 [verificado 7 oct: queda menos descartado: a tamaño de ícono las dos manchas marrones de Puerquito se leen como lentes levantados]. Duda para Wilmer. (2) Pedir cada cara sola, con la cara 1 como ancla: el modelo tiende a variar el frasco entre celdas. El escéptico se contradice: dice «cada cara sola» en 3.2 y «en una hoja, y cada cara sola si sale despareja» en 3.5. El orden de 3.5 es el más barato. (3) Cara 5: la luna crema sobre fondo oscuro es nueva para la noche. (4) `cruces.md` 2: las caras como estados de ánimo dentro de la app pesan menos; para redes y animación corta siguen valiendo. |
| T2 | El tarrito recibe una moneda («Agregué a mi ahorro»); animación corta | **probar después** | (1) Esperar a que el tarrito base calce (T0). (2) Cambiar «a un dedo de distancia» por «medio ancho de la tapa». |
| T3 | El tarrito celebra un nivel; redes | **probar después** | (1) Esperar a que el tarrito base calce (T0). (2) Cambiar «la tapa levantada un dedo» por «medio ancho de la tapa». |
| T4 | El tarrito bajo el aguacero; estados vacíos y época de lluvia | **probar después** | (1) Esperar a que el tarrito base calce (T0). (2) El aguacero de la tarde es un patrón del Valle Central, no del Caribe. (3) `cruces.md` 2: los estados vacíos dentro de la app pesan menos. |
| T5 | Imagen cuadrada de marca para redes: el tarrito frente a la casa | **probar después** | (1) Esperar a que el tarrito base calce (T0). (2) «Parado en la acera» choca con «sin piso más allá de la sombra» del BLOQUE COMÚN; es media escena. (3) `cruces.md` 2: lo de redes gana peso, así que puede subir de lugar cuando T0 pase. |
| H1 | Libreta de fiado con una línea tachada, para «Ya pagué» y «Historial» | **probar primero** | (1) Es el mejor de los 18 en forma (un objeto, 127 palabras, transparente, sombra albaricoque, sin texto). Sirve para mirar el riesgo de las letras y para la comparación español contra inglés. (2) Revisar a mano que las rayitas no sean letras: los modelos de imagen suelen escribir garabatos que parecen letras en un cuaderno aunque se pida «sin letras» [I]. Si lo son, repetir con «rayas onduladas». (3) No integrarlo en «Ya pagué» hasta probar con las 5 personas la libreta contra un objeto neutro, preguntando qué sienten (pregunta 6). (4) No llamarlo «fiado» en pantalla; en inglés, «ledger» no es «libreta de fiado» (regla 7). (5) Riesgos de diseño [I]: la libreta es del acreedor, y tachar la línea es cosa del pulpero. |
| H2 | Atlas de ocho objetos chicos para las hojas; el código recorta cada uno | **reescribir antes de usar** | (1) Quitar la sombrilla: repite `umbrella-day.png`, ya usada en «¿Y si…?» (el repo dice que no se repitan objetos de otras ilustraciones). (2) Quitar el chorreador: es el candidato no aprobado de `plan-v753.md`, y es un motivo del Valle Central. (3) Sacar el tamal: se pinta en hoja de plátano verde, y la traducción a durazno puede leerse como cualquier paquete. (4) Observación de quien aplicó las correcciones, no del escéptico: el farolito de cartón en forma de casita es el mismo objeto de la variante del 14 de setiembre de B2, que es decisión de Wilmer. |
| P1 | Chanchito de barro tico dibujado en la paleta de la app (pasa a noche por código) | **reescribir antes de usar** | (1) Inventa la pintura: dice «copiá la silueta de las fotos 1 y 2» y después pide «tres flores grandes y una franja de puntos», que no salen de las fotos de Wilmer (P2 sí dice «los mismos adornos en los mismos lugares»). Arreglo propuesto por el escéptico [I]: «traducí las manchas rojas y verdes de las fotos a índigo y celeste en las mismas posiciones; no inventes flores», o dos variantes (P1-manchas y P1-flores) para que Wilmer elija entre la foto y la tradición de las flores. (2) La traducción rojo a índigo y verde a celeste cambia la temperatura: un cuerpo cálido con manchas cálidas pasa a un cuerpo albaricoque con flores frías. Queda muy cerca del chanchito ya aprobado (durazno sobre cómoda índigo). Lo que Wilmer llamó «multicolores ticos» es justo lo que P1 quita. (3) La sombra celeste «excepción solo para este personaje» es una excepción a la sombra albaricoque que nadie aprobó. (4) El barro natural en las fotos del repo es terracota café, no durazno. (5) Depende de las dos fotos de Wilmer, que nadie vio. Si son de internet o de un taller, adjuntarlas a un generador tiene el mismo asunto de derechos que C2 [I]. |
| P2 | Chanchito fiel a la artesanía, con los colores de las fotos, para redes y material impreso | **probar primero (con reserva)** | (1) Es la única que conserva lo que pidió Wilmer, y no entra a la app: usa amarillo, rojo y verde (la regla de las dos paletas no lo permite) y no pasa por `noche_nueva.py`. De noche el amarillo casi sobrevive ((240, 200, 40) a (251, 213, 48)), pero el rojo sale salmón y el verde menta. (2) Necesita que Wilmer apruebe una excepción de paleta («sello de marca fuera de la app») antes de pedirlo; la regla 1 (spec antes del código) aplica (pregunta 1). Reserva: el escéptico dice «antes de pedirlo» en 3.4 y lo pone segundo entre los que probaría primero en 3.5. Una imagen de prueba no integra nada, pero queda como decisión de Wilmer. (3) Rojo, amarillo y verde juntos son la bandera de Bolivia, no un código tico (`cruces.md` 6). (4) Depende de las dos fotos de Wilmer, que nadie vio, y de dónde son (derechos). (5) P2 y P1 se prueban cada uno en una sola imagen: resuelven la duda del chanchito multicolor y revelan si los prompts leen bien las fotos. |
| P3 | Tres poses del chanchito para animar: reposo, recibe una moneda y saltito | **probar después** | (1) Esperar a que P1 esté aprobado. (2) Contradicción chica: «el cuerpo es de barro y no se deforma» y «la cola un poco levantada». Que la cola sea una pieza. (3) Repite la sombra celeste, la excepción que nadie aprobó. (4) Depende de las fotos de Wilmer. Observación de quien aplicó las correcciones: P3 también usa «un dedo» («despegado del piso un dedo»), como T2 y T3. |
| P4 | Prueba de loguito: tarrito y chanchito en una sola tinta, a 48 px | **probar después** | (1) Esperar a que P1 o P2 estén aprobados: usa el chanchito de P1. (2) Evaluar bajando el resultado a 48 px y viendo si se distinguen, no a ojo en grande: el modelo no garantiza la legibilidad a ese tamaño. (3) Es solo para decidir; no entra a la app. |

### Los dos bloques (no cuentan entre los 18)

| Bloque | Para qué | Estado | Qué corregir |
|---|---|---|---|
| BLOQUE COMÚN | Bloque que se pega primero en cada prompt: estilo, formato y lo que no va | **reescribir antes de usar** | (1) Dividir en dos: uno de objeto (el de hoy) y otro de escena; T0 no pega ninguno. (2) Con las piezas de T0 contradice: pide «una sola sombra plana en el piso», «al menos una masa grande de índigo» y «que se lea a 96×72»; un reflejo, una nariz o una boca sueltos no pueden cumplirlo. (3) Con las escenas contradice: «fondo transparente… sin piso más allá de la sombra» y «bodegón chiquito» chocan con cielo, cerros y calle. La guía de OpenAI que el informe cita dice, para fondos transparentes: «Explicitly request an isolated subject on a fully transparent background, with no scenery» (pedir un sujeto aislado, sin escenario). (4) Restituir tal cual la línea de la regla 9 que está en `arte-v729.md`: «Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker». Hoy queda «nada de etiquetas ovaladas ni de calcomanías», que cubre la idea pero sin el ejemplo. |
| BLOQUE DE CAPAS | Bloque para pedir una pieza suelta de una imagen ya aprobada | **no usar todavía** | (1) Esperar a que pase la prueba mínima de T0 (vidrio sin lentes y tapa, con umbral numérico y prueba de mover). (2) Pide «el MISMO lugar exacto» y la pieza «completa» por detrás: el chat no entrega lo primero y lo segundo no existe en la imagen aprobada. (3) Método alterno si falla: una variante «sin piezas» y la diferencia hecha por código. |

### Orden de prueba (el del escéptico, 3.5)

1. **T0, versión mínima:** vidrio sin lentes y tapa, con umbral numérico y prueba de mover. Es lo más barato y decide todo el plan de capas. Si falla (probable), se cambia al método de variante más diferencia antes de gastar los otros 8 mensajes y los de B, C y P3.
2. **P2 y P1 con las fotos de Wilmer,** cada uno en una sola imagen. Resuelven la duda del chanchito multicolor y revelan si los prompts leen bien las fotos. P1 se corrige antes (por eso figura en «reescribir antes de usar»); P2 queda con la reserva de la excepción de paleta.
3. **H1 (libreta):** un solo objeto con las convenciones del repo. Sirve para mirar el riesgo de las letras y, con las 5 personas, para probar si la libreta pesa.
4. **Español contra inglés con el mismo prompt** (por ejemplo H1): es el único experimento que dice si el idioma importa.
5. **T1:** una hoja; si sale despareja, cada cara sola con ancla.

Los demás esperan: B1, B2 y las variantes de época, B3, C1 y C3 (hasta decidir el hueco y el formato), C2 (y sin foto adjunta), H2, T2 a T5 (dependen de que el tarrito base calce), P3 y P4 (dependen de P1 o P2 aprobado). Los 18 se entregaron en el orden del tema (B, C, T, H, P), no en el orden de riesgo.

### Correcciones que valen para todos los prompts

1. **Idioma.** El repo tiene tres archivos de prompts en inglés (`arte-v729.md`, `plan-v753.md`, `stickers-astra.md`) y un solo precedente en español, `maquetas/prompt-ventana-luna.md` (7 oct), que no consta que se haya corrido [V escéptico]. No hay prueba de que el español rinda igual (`cruces.md` 9).
2. **Escena contra objeto y transparencia.** Los prompts aprobados piden PNG transparente y naturaleza muerta, es decir, grupos aislados. Seis de los 18 piden escenas (cielo, cerros, calle; B1, B2, B3, C1, C2 y C3) y T5 es media escena. La transparencia se activa con un parámetro de la API; en el chat no hay parámetro, solo el texto del prompt [I].
3. **«Versiones idénticas».** T0 (nueve piezas «en el mismo lugar exacto»), B2, B3, T1, T2 a T5, P3 y los dos mensajes de noche piden lo que el chat no entrega. Evidencia del repo [V escéptico]: `arte-v729.md` («casi siempre redibuja toda la imagen»), `prompt-ventana-luna.md` («casi nunca da 1448 × 1086 exactos»), `tarrito_niveles.py` (tuvo que buscar escala y corrimiento) y la casa v7.40 (dos recortes descartados). El único precedente que sí funcionó es una imagen base más una variante «sin piezas» y la diferencia hecha por código (`cruces.md` 9).
4. **Tamaños.** Los prompts mandan «1254 × 1254», «1448 × 1086», «1024 × 1280» y «1536 × 1024» y piden «mismo tamaño de lienzo». Con el chat solo se pide la proporción: esos tamaños no son múltiplos de 16 y la regla de OpenAI es de la API.
5. **Largo.** Los prompts del repo andan en 120–150 palabras; estos, en 570 a 760 con el bloque. La guía de OpenAI dice «Iterate instead of overloading» (empezar con una base limpia y refinar de a un cambio). B1, T0 y T1 son los que más se pasan.
6. **Criterio de aceptación.** Ninguno tiene uno numérico (alfa limpio, solo seis colores, tolerancia de registro, texto sí o no). Los prompts dicen cómo pedir, no cómo recibir. Propuesta del escéptico: todos los colores a menos de 12 del conjunto de seis, alfa menor que 13 limpiado y el umbral de apilar y restar de la sección 7.
7. **Derechos.** No adjuntar fotos de prensa (C2) ni las de Wilmer sin saber de dónde son. Es pregunta para el abogado: el escéptico no concluye.
8. **Movimiento reducido.** Toda animación nueva tiene que respetarlo (sección 7).

### Detalle: el chanchito (3.4 del escéptico)

1. **P1 inventa la pintura** (ver la fila P1).
2. **La traducción rojo a índigo y verde a celeste cambia la temperatura** y quita lo «multicolor» que pidió Wilmer.
3. **P2 es la única que conserva lo que Wilmer pidió, y no entra a la app.** Usa colores fuera de la paleta y no pasa por `noche_nueva.py`. Para usarlo en redes o como loguito, Wilmer tiene que aprobar una excepción de paleta antes (pregunta 1). La alternativa es una regla por pieza («esta pieza queda como de día»), que el escéptico de F6 simuló (`cruces.md` 6).
4. **La «sombra celeste, excepción solo para este personaje»** de P1 y P3 es una excepción más a la sombra albaricoque que nadie aprobó.
5. **Fotos de Wilmer en el prompt:** no se sabe de dónde son; adjuntarlas a un generador tiene el mismo asunto de derechos que C2 [I].
6. **P3:** «el cuerpo no se deforma» y «la cola levantada» se contradicen; que la cola sea una pieza.

---

## 9. Pack de prompts (en español): texto original, sin cambios

Lo que sigue es el texto original del investigador. **No usar tal cual los que están en «reescribir antes de usar» o «no usar todavía».** Bajo cada título va el estado y la lista de correcciones (la misma de la tabla); el texto del prompt no se tocó.


Los prompts siguen el patrón de OpenAI: estructura fija (escena, sujeto, detalles, restricciones), cada imagen adjunta nombrada por número y función, «cambiá solo X y mantené todo lo demás» en las ediciones, repetir lo que no cambia en cada intento, pedir de nuevo el fondo transparente en cada edición, y cambios de a uno en las iteraciones — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb) [V]. Los prompts anteriores del repo estaban en inglés; el de la ventana con luna ya está en español: no sé si el español rinde igual [NV]. [V escéptico] Es el único precedente en español y no consta que se haya corrido.

**Cómo usarlos.** (Si la pieza se va a animar en la app nativa, además de lo de abajo pedí las capas: pegá el BLOQUE DE CAPAS y leé la línea «Capas para animar» de cada prompt.) 1) Pegá el BLOQUE COMÚN. 2) Pegá el prompt de la pieza. 3) Adjuntá las imágenes que dice cada uno. 4) Mirá el resultado a 96×72 y contra la referencia. 5) Si la tinta o la casa cambió, repetí con la lista de «no cambia» arriba. El día se genera; la noche la hace el código (`noche_nueva.py`), salvo donde se dice.

### BLOQUE COMÚN (se pega primero, siempre)

> **Estado: reescribir antes de usar.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Dividir en dos: uno de objeto (el de hoy) y otro de escena; T0 no pega ninguno.
> 2. Con las piezas de T0 contradice: pide «una sola sombra plana en el piso», «al menos una masa grande de índigo» y «que se lea a 96×72»; un reflejo, una nariz o una boca sueltos no pueden cumplirlo.
> 3. Con las escenas contradice: «fondo transparente… sin piso más allá de la sombra» y «bodegón chiquito» chocan con cielo, cerros y calle. La guía de OpenAI que el informe cita dice, para fondos transparentes: «Explicitly request an isolated subject on a fully transparent background, with no scenery» (pedir un sujeto aislado, sin escenario).
> 4. Restituir tal cual la línea de la regla 9 que está en `arte-v729.md`: «Price tags, labels or sticker shapes; any oval blue-and-yellow label like a banana brand sticker». Hoy queda «nada de etiquetas ovaladas ni de calcomanías», que cubre la idea pero sin el ejemplo.

```
ESTILO — igualá las imágenes de referencia adjuntas tal como son:
- Ilustración de línea limpia, hecha a mano. Un solo contorno tinta #252B3A, del mismo grosor que en las referencias, con puntas redondeadas. Sin líneas dobles ni temblorosas, sin rayado, sin textura, sin grano.
- Rellenos planos. Sin degradados ni sombreado interno. Solo estos seis colores: índigo #304DB5, celeste #DBE5F1, albaricoque #F2A97E, durazno #F8DCC8, papel #F6F1E7 y la tinta #252B3A. Nada de verde, café, gris ni negro puro como relleno. Los árboles y las plantas son masas planas de índigo, como el arbusto de la casa.
- Vista 3/4 desde un poco arriba, como un bodegón chiquito. Una sola sombra plana albaricoque en el piso, bajo el grupo principal.
- Al menos una masa grande de índigo #304DB5.
- Tiene que leerse a 96×72 px: pocas formas, grandes. Nada de detalle menor al 3 % del ancho de la imagen.

SIN TEXTO: ninguna letra, número, símbolo de moneda (₡ $), logo, marca, rótulo ni letrero con letras. Si aparece una libreta, un cartel o un letrero, va en blanco o con rayitas.

FONDO: PNG con transparencia real (alfa). Sin rectángulo de papel, sin marco, sin piso más allá de la sombra.

SOLO DE DÍA. La versión de noche la hace el código.

NO PONGAS: tucanes, perezosos, ranas, mariposas, volcanes, palmeras, personas con cara, ni objetos de otras ilustraciones salvo los que el prompt pide. Nada de etiquetas ovaladas ni de calcomanías.
```

### BLOQUE DE CAPAS (para las piezas que se van a animar en la app nativa)

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que pase la prueba mínima de T0 (vidrio sin lentes y tapa, con umbral numérico y prueba de mover).
> 2. Pide «el MISMO lugar exacto» y la pieza «completa» por detrás: el chat no entrega lo primero y lo segundo no existe en la imagen aprobada.
> 3. Método alterno si falla: una variante «sin piezas» y la diferencia hecha por código.

Se usa después de que la imagen completa quedó aprobada, una pieza por mensaje. Cada prompt trae su lista en «Capas para animar». El bloque sirve para Rive y para Lottie por igual.

```
La imagen 1 es la imagen completa aprobada. Voy a animar cada pieza por separado en una app, así que necesito la pieza suelta, no una imagen plana.

Quiero SOLO la pieza «[PIEZA]», en su propio PNG con fondo transparente, del MISMO tamaño de lienzo que la imagen 1 y en el MISMO lugar exacto: si pongo todas las piezas una encima de otra, tienen que dar otra vez la imagen 1.

- Dibujá la pieza completa, incluso la parte que otra pieza tapa en la imagen 1 (por ejemplo, el sol entero aunque los cerros lo tapen, o el vidrio liso detrás de los lentes). Agregá un borde extra de unos 12 px por donde se superpone con otra pieza, para que no aparezcan rendijas al moverla.
- Sin sombra pegada ni reflejo pegado: van en su propia pieza. Sin ninguna otra pieza ni fondo.
- Mismo contorno tinta #252B3A, mismo grosor, mismos seis colores, sin degradados, sin texto.
- Las piezas son rígidas: no las deformes ni las cambies de forma.
```

**Reglas del bloque [I]:** pedir una pieza por mensaje; adjuntar siempre la imagen completa aprobada como imagen 1; si una pieza sale corrida, repetirla con «mismo lugar exacto que en la imagen 1»; al final apilar y restar contra la imagen completa (sección 7). No está probado en ChatGPT [NV].

---

### BIENVENIDA

#### B1 · La casa y su calle a la hora de llegar

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Primero decide Wilmer el formato (pregunta 2): el vertical 4:5 sube el arte de 255 a 425 px, empuja «Empezar» unos 170 px y lo saca de la primera pantalla en 375 × 667 y 360 × 740. Una casa más grande necesita arte nuevo con otra proporción (`cruces.md` 7).
> 2. Cambiar «88 % del ancho… igual de grande que en la imagen 1» por «cabe el 97 % del ancho, como en la imagen 1»: a 88 % la casa queda un 9 % más chica.
> 3. Quitar bus, pulpería y cables: en el 12 % que sobra no caben; «al fondo de la calle» detrás de una casa vista de frente es ambiguo; los cables de 1–2 px incumplen el 3 %. Dejarlos para una segunda capa o para el camino.
> 4. Cambiar «cerros del Valle Central» por «cerros» sin nombre, o un horizonte neutro (sesgo regional).
> 5. Pedir proporción, no píxeles: el 4:5 probablemente llegue como 2:3 o 3:4.
> 6. El segundo mensaje (noche) depende de que el chat redibuje la imagen sin cambiar colores: es el método de la ventana con luna, no probado.
> 7. Choca con el BLOQUE COMÚN (escena contra objeto) y es largo: 573 palabras con el bloque, contra 120–150 de los prompts del repo.
- **Para qué:** escena principal de la bienvenida; mantiene la casa y suma lugar.
- **Tamaño y formato:** vertical 4:5, por ejemplo 1024×1280 (si el modelo solo da 2:3, 1024×1536, que deje aire arriba y abajo; se recorta al integrar). Se usa a ≤ 960 px de ancho. PNG con alfa.
- **Adjuntar:** imagen 1 = `arte/aprobadas/casa-v740/house-fondo-day.png` (la casa con arbusto, agave y mecedora).
- **Día y noche:** el día se genera. La noche, en dos pasos: el código convierte el día; después se le pasan a ChatGPT las dos y se pide solo la luna y las luces (segundo mensaje).
- **Capas para animar:** cielo (las dos franjas), sol entero (el disco completo, sin cerros delante), nube 1, nube 2, cerros de atrás, cerros de adelante, la casa «sin piezas» (el fondo aprobado), mecedora, arbusto, agave, calle, poste, cables, la luz del farol, bus, pulpería, y las sombras. Se mueven: el sol baja, las nubes y el bus cruzan, la mecedora, el arbusto y el agave se mecen, el farol y las ventanas se encienden. Pedir cada una con el BLOQUE DE CAPAS.

```
La imagen 1 es la casa aprobada. NO se toca: misma casa, mismos colores, misma línea, mismas rejas, mismo portón azul, mismo piso de azulejo, misma acera, mismo arbusto, agave y mecedora, misma vista desde arriba.

Quiero esa misma casa dentro de su calle, a la hora en que la gente vuelve a casa: el atardecer tico, un poco antes de las 6 de la tarde.

ENCUADRE
- Vertical 4:5. La casa va en el tercio de abajo y ocupa cerca del 88 % del ancho: igual de grande que en la imagen 1. No la achiques para meter más cosas.

QUÉ SE AGREGA (todo plano, con el mismo contorno tinta)
1. Arriba de la casa: dos filas de cerros del Valle Central con silueta suave. La fila de atrás en celeste #DBE5F1; la de adelante en índigo #304DB5. Un sol bajo, un disco albaricoque #F2A97E sin rayos, medio escondido entre los cerros. Cielo en dos franjas planas: durazno #F8DCC8 junto a los cerros y papel #F6F1E7 arriba. Dos nubes alargadas, planas, en papel con contorno tinta.
2. Abajo de la acera: una calle de asfalto en celeste #DBE5F1 con una línea central discontinua en papel. El borde de la acera sigue igual que en la imagen 1.
3. A la derecha, sobre la acera: un poste de luz de concreto en durazno con contorno tinta, el farol apagado, y dos cables que cruzan el cuadro hacia la izquierda.
4. Al fondo de la calle, chiquitos y separados entre sí (cada uno de menos del 12 % del ancho, sin tocar la casa, el poste ni los cables): un bus de ruta de perfil, índigo con una franja albaricoque, sin letras; y una pulpería de esquina con toldo albaricoque y la puerta abierta, sin letreros.
5. Una sola sombra plana albaricoque bajo la casa, como en la imagen 1.

NO CAMBIES nada de la casa. No agregues personas, animales, verde, rayos de sol ni degradados. Fondo transparente fuera de la escena.
```

**Segundo mensaje (noche), después de convertir el día con el código:**
```
Te adjunto la imagen 1 (la escena de día) y la imagen 2 (la misma escena ya pasada a noche, con los colores de noche de la app). Quiero la imagen 2 otra vez, pero con luna en vez de sol y con las luces de una casa habitada.

Mantené el dibujo igual que en la imagen 2: mismo encuadre, los mismos objetos en el mismo lugar, las mismas líneas color crema y los mismos colores.

Cambiá solo esto:
1. En vez del sol, una luna llena sin rayos, en el mismo lugar y del mismo tamaño del disco del sol, color crema.
2. Cuatro o cinco estrellas pequeñas y simples cerca de la luna. Que no toquen la luna ni los cerros.
3. Las ventanas de la casa y la puerta de la pulpería con luz cálida: relleno albaricoque plano. El farol del poste encendido, con un círculo plano durazno alrededor.
4. Las ventanas del bus encendidas en albaricoque.
Sin texto. El fondo, transparente.
```

#### B2 · El aguacero de la tarde (la misma escena en invierno)

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. No pedirlo hasta que B1 esté aprobado: depende de una imagen aprobada que no existe; «el mismo encuadre píxel por píxel» no se puede exigir al chat.
> 2. Dejar solo la lluvia (la lluvia de la tarde ya es parte de la identidad del tarrito en T4). Tensión en el escéptico: también dice que el aguacero de la tarde es un patrón del Valle Central; si se deja, que no se presente como la época de todo el país [I].
> 3. Verano e invierno no valen en el Caribe; elegir la época por la fecha del teléfono se equivoca en una provincia de siete.
> 4. Navidad: dejar fuera el portal y las figuras religiosas fue decisión del investigador, no de Wilmer (`cruces.md` 19), y «Navidad» como época fija no es neutra. Alternativa del escéptico: «diciembre» o «fin de año» con el aguinaldo como motivo, sin celebración (pregunta 4).
> 5. 14 de setiembre: es patriótico por definición y saldría solo cada setiembre; tendría que ser decisión de Wilmer, no un efecto de la fecha.
- **Para qué:** primera de las épocas del año (escena 2). Cambia solo la capa de clima.
- **Tamaño y formato:** el mismo de B1, con el mismo encuadre píxel por píxel en lo posible (para que las capas calcen).
- **Adjuntar:** imagen 1 = la salida aprobada de B1 (día).
- **Día y noche:** el día se genera; la noche se convierte con el código (la lluvia en índigo se ve en noche).
- **Capas para animar:** las de B1 y además: las nubes de lluvia, una sola rayita de lluvia que se repite en bucle, cada charco por separado, el paraguas y las botas. La lluvia es una capa que se desplaza en diagonal.

```
La imagen 1 es la escena aprobada de la casa en su calle. Quiero la MISMA imagen en época de lluvia: un aguacero de la tarde en el Valle Central.

Mantené exactamente igual: el encuadre y la proporción, la casa con todos sus detalles, la acera, el poste con sus cables, los cerros, la calle, el bus y la pulpería del fondo, la línea tinta y los colores.

Cambiá solo esto:
1. El cielo: sin sol. Nubes grandes y planas que lo tapan, en celeste #DBE5F1 y papel #F6F1E7 con contorno tinta. La franja durazno junto a los cerros queda, más angosta.
2. La lluvia: rayitas diagonales cortas en índigo #304DB5, parejas y separadas, sobre el cielo, los cerros y la calle; no tapan la casa ni la puerta.
3. Charcos en la calle y en la acera: óvalos planos en celeste con un anillito tinta.
4. Un paraguas índigo cerrado apoyado contra una columna de la casa, con un par de botas de hule celestes al lado (si no caben, solo el paraguas).

No cambies nada más. Sin texto, sin personas, sin relámpagos. Fondo transparente fuera de la escena.
```

**Variantes (mismo prompt, cambiando solo el bloque «Cambiá solo esto»):**
- **Verano (diciembre a abril):** cielo limpio con una sola nube, sol alto albaricoque sin rayos, calle seca; sin lluvia ni paraguas.
- **Navidad:** una tira de luces en el borde del techo (puntitos alternados albaricoque y papel) y una maceta con pastoras (tres flores albaricoque, hojas índigo). Sin portal ni figuras religiosas.
- **14 de setiembre:** un farol de cartón en forma de casita (papel y albaricoque, ventanitas durazno, luz plana) colgado de la baranda; el cielo queda como en B1.

#### B3 · El barrio completo, y la misma imagen «sin piezas»

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Usar solo el método que funcionó (imagen base, variante «sin piezas» y diferencia por código) y con la casa a tamaño completo: «42 % del ancho» es una casa redibujada, no la aprobada.
> 2. El segundo mensaje («EXACTAMENTE la misma imagen» sin piezas) no se puede garantizar: en la casa v7.40 quedaron dos recortes descartados (`mecedora-descartada.png`, `plantas-descartada.png`) antes de que calzaran los tres que se usan.
- **Para qué:** el mundo único (camino y bienvenida). Se genera completo y luego «sin piezas», para que el código aísle cada pieza por diferencia, como en la casa v7.40.
- **Tamaño y formato:** horizontal 3:2, por ejemplo 1536×1024; se reduce a ≤ 960 px. PNG con alfa.
- **Adjuntar:** imagen 1 = `arte/aprobadas/casa-v740/house-fondo-day.png`.
- **Día y noche:** día; la noche por código; las luces de noche (poste, pulpería) se piden aparte como en B1.
- **Capas para animar:** ya salen separadas por diseño la pulpería, la parada, el árbol y el poste con el farol; la casa y el fondo «sin piezas» son la base. El árbol, en dos capas: copa y tronco, para que la copa se mueva con el viento.

```
La imagen 1 es la casa aprobada. NO se toca: misma casa, mismos colores, misma línea, misma vista 3/4.

Quiero un barrio chiquito alrededor de esa casa, en un solo plano, sin cielo ni cerros: la casa a la izquierda (ocupa cerca del 42 % del ancho), una acera y una calle que siguen hacia la derecha.

PIEZAS, cada una separada de las demás por un espacio claro y sin tocar la casa:
1. Una pulpería chiquita de esquina, techo de zinc índigo, toldo albaricoque, puerta abierta, sin letreros.
2. Una parada de bus: un poste con un techito de zinc índigo y una banca en durazno.
3. Un árbol grande: copa de masa plana índigo y tronco en durazno, con una sola sombra albaricoque.
4. Un poste de luz de concreto con un farol y dos cables.
Todo con el mismo contorno tinta y la misma vista 3/4.

NO CAMBIES la casa. No agregues personas, animales, verde ni texto. Fondo transparente.
```

**Segundo mensaje (el fondo «sin piezas»):**
```
Te adjunto la imagen que acabás de hacer. Quiero EXACTAMENTE la misma imagen, pero sin la pulpería, sin la parada de bus, sin el árbol y sin el poste con el farol: solo la casa, la acera y la calle vacía.

No cambies nada más: el mismo encuadre, la misma casa, la misma línea y los mismos colores, el mismo piso. Donde estaban las piezas dejá la acera o la calle continuas. Sin texto. Fondo transparente.
```

---

### CAMINO

#### C1 · El camino de lastre hasta la casa (recomendado)

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. No se lee en el hueco de 96 × 72 donde vive el arte del camino hoy: camino de 13 px, casa de 27 px, marcador de 13 × 19 px, hitos de unos 11 px, y el 3 % del ancho son 2,9 px. Necesita un hueco nuevo y más grande en Progreso: es cambio de pantalla y va primero al spec (pregunta 3; `cruces.md` 8).
> 2. Pide «misma casa, mismas rejas» y a la vez que mida el 28 % del ancho: es redibujar la casa.
> 3. Demasiadas piezas para una sola imagen (curva en S, cinco hitos, cerros, nubes, marcador). Si va grande, pedir solo el camino (una cinta y cinco hitos sueltos, como piezas) y que el código los coloque.
- **Para qué:** reemplazar el arte de «Cuánto del camino llevás».
- **Tamaño y formato:** 4:3, por ejemplo 1448×1086; se usa a ≤ 960 px. PNG con alfa. El camino va de la esquina de abajo a la izquierda hasta la casa arriba a la derecha.
- **Adjuntar:** imagen 1 = `arte/aprobadas/casa-v740/house-fondo-day.png`; imagen 2 = `arte/aprobadas/tarrito-v736/jar-empty-day.png` (solo como escala del marcador).
- **Día y noche:** día; la noche por código; de noche el poste y la casa se encienden (aparte).
- **Capas para animar:** la cinta del camino (una sola pieza, con el trayecto medido por el código para mover el marcador), los cinco hitos sueltos, la casa, los cerros, el cielo, las nubes y las sombras. El marcador es el tarrito de T0.

```
La imagen 1 es la casa aprobada. NO se toca: misma casa, mismos colores, misma línea, misma vista 3/4. La imagen 2 es el tarrito; NO lo dibujes en la escena: solo te sirve para saber qué tan ancho tiene que ser el camino.

ESCENA: el camino para volver a casa. Un camino de lastre que sube en una curva suave en forma de S, desde la esquina de abajo a la izquierda hasta la casa, que queda arriba a la derecha sobre una loma baja, chiquita (cerca del 28 % del ancho).

EL CAMINO
- Una cinta de lastre en durazno #F8DCC8 con contorno tinta y piedritas albaricoque #F2A97E en rayitas cortas; los bordes con pasto de papel #F6F1E7.
- Ancho parejo de punta a punta, de unos 14 % del ancho de la imagen, sin cruces: tiene que caber un tarrito del tamaño de la imagen 2, reducido, en cualquier punto.
- Sin marcas de avance, sin letreros, sin flechas.

CINCO HITOS a lo largo del camino, parejos en la distancia, cada uno a un lado del camino y sin tocarlo, de abajo hacia arriba:
1. Una parada de bus: poste y techito de zinc índigo, una banca.
2. Una pulpería de esquina con toldo albaricoque, sin letreros.
3. Un árbol grande: masa plana índigo.
4. Un poste de luz de concreto con un farol.
5. El portón de la casa, abierto, al final del camino.

DETRÁS: una fila de cerros índigo y otra más lejana celeste #DBE5F1; cielo plano en dos franjas, papel y durazno; dos nubes alargadas.

No pongas personas ni animales. Una sola sombra plana albaricoque bajo cada hito. Fondo transparente fuera de la escena.
```

#### C2 · La carreta pintada que avanza

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. No adjuntar `f5-carreta-pintando-rueda.jpg`: es una foto de La Nación con derechos; meterla en un prompt de arte para una app comercial es riesgo de obra derivada [I]. Es pregunta para el abogado: el escéptico no concluye. Decir «la rueda de Sarchí» sin foto, o adjuntar una foto propia.
> 2. Riesgo de postal, que ya marcaba el investigador: probarlo solo si Wilmer quiere la alternativa.
- **Para qué:** alternativa del camino; también sirve de sticker. Úsala solo si Wilmer quiere probarla (riesgo de postal).
- **Tamaño y formato:** 4:3, 1448×1086.
- **Adjuntar:** `arte/aprobadas/4-nuevas-v732/tendedero-day.png` (de línea y color) y, si querés, `f5-carreta-pintando-rueda.jpg` solo como guía de la rueda.
- **Día y noche:** día; noche por código.
- **Capas para animar:** cada buey en tres piezas (cuerpo, cabeza, cola), el yugo, la caja de la carreta, cada rueda entera (para que gire), el camino, los cerros y las nubes.

```
SUJETO: una carreta típica costarricense tirada por dos bueyes, vista de perfil en 3/4 desde un poco arriba, yendo hacia la derecha por un camino de lastre en durazno. Sin boyero ni personas.
- Los bueyes: cuerpo en papel #F6F1E7 con contorno tinta, yugo en índigo #304DB5 con una franja albaricoque.
- La carreta: caja índigo #304DB5 con una franja albaricoque #F2A97E; dos ruedas grandes con una estrella de ocho puntas y un anillo de pétalos, en índigo, albaricoque, celeste y durazno: pintura de estilo Sarchí simplificada, sin detalle menor al 3 % del ancho. Que la rueda sea la masa más vistosa.
- Detrás: una fila de cerros celeste y un cielo en dos franjas planas, durazno y papel.
- Una sola sombra plana albaricoque bajo bueyes y carreta.
Tono: paciente y orgulloso, no souvenir. Nada de ramos de café, canastos ni sombreros típicos; nada de letras.
```

#### C3 · La parada de bus rumbo a casa

> **Estado: no usar todavía.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Dejarlo para después (escéptico); depende del tamaño del hueco del camino.
> 2. Dice «la imagen 2 es el estilo de la lluvia y el paraguas» y a la vez pide un sol bajo y ninguna lluvia.
> 3. El bus «de perfil entrando a la parada» y la casa al 22 % en una loma: otra casa redibujada.
- **Para qué:** alternativa del camino (viaje diario a casa); el bus que se acerca marca el avance.
- **Tamaño y formato:** 4:3, 1448×1086.
- **Adjuntar:** `arte/aprobadas/casa-v740/house-fondo-day.png` y `arte/aprobadas/1-nuevas-11-dia/umbrella-day.png` (por la lluvia).
- **Día y noche:** día; noche por código.
- **Capas para animar:** la parada (poste, techito y banca), el bus (cuerpo y cada rueda aparte, para que giren), el paraguas, la casa, los cerros, el sol, el camino y la calle.

```
La imagen 1 es la casa aprobada; NO se toca. Aparece chiquita (cerca del 22 % del ancho) en una loma al fondo a la derecha. La imagen 2 es el estilo de la lluvia y el paraguas.

SUJETO: una parada de bus de barrio al final de la tarde.
- Primer plano a la izquierda: un poste con un techito de zinc índigo #304DB5 y una banca en durazno #F8DCC8, con un paraguas índigo cerrado apoyado en la banca.
- A la derecha de la parada, un bus de ruta de perfil entrando a la parada: índigo con una franja albaricoque #F2A97E, ventanas celestes, sin letras ni número de ruta.
- La calle: asfalto celeste con línea central discontinua en papel; un camino de lastre en durazno sale de la calle y sube hasta la casa del fondo.
- Detrás: cerros celeste e índigo, cielo en dos franjas planas, durazno y papel, con un sol bajo albaricoque sin rayos.
- Sombras planas albaricoque cortas bajo la parada y el bus.
Tono: calma, volver a casa. Sin personas, sin letras, sin marcas de buses reales.
```

---

### TARRITO COMPAÑERO

#### T0 · El tarrito por capas (el esqueleto del compañero)

> **Estado: probar primero (solo las piezas 1 y 3).** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Correr primero una prueba mínima de dos piezas (vidrio sin lentes y tapa), con el umbral numérico y la prueba de mover, antes de gastar los otros 8 mensajes y los de B, C y P3.
> 2. Si falla (probable), cambiar el método: pedir un solo tarrito «sin lentes, sin nariz, sin boca, sin tapa» (una edición) y sacar las piezas por diferencia con el aprobado, como la casa v7.40 y la tapa de `tarrito_niveles.py`. Pedir al modelo solo lo que no existe: el vidrio liso y las bocas.
> 3. Pide el vidrio «completo» detrás de los lentes: eso no se ve en la imagen aprobada y el modelo lo inventa sin referencia.
> 4. «Mismo lienzo» y «lugar exacto» no se pueden exigir al chat: hay que alinear por escala y corrimiento al integrar.
> 5. La pieza 6 (hoja de bocas) no depende del lugar y es la más segura.
> 6. No pegar el BLOQUE COMÚN (contradice las piezas sueltas). El prompt tiene 346 palabras; con el BLOQUE COMÚN son 588, y 761 con el BLOQUE DE CAPAS.
> 7. La noche por capas necesita código nuevo para los lentes, la nariz y la boca. `cortes()` y `tarrito_niveles.py` encuentran la tapa por el color índigo: no cambiar ese color (`cruces.md` 6).
- **Para qué:** piezas sueltas del tarrito para Rive o Lottie. Con estas capas, una cara nueva es solo una boca nueva y no hace falta dibujar el tarrito entero otra vez.
- **Tamaño y formato:** una imagen por pieza, todas de 1254×1254 (el mismo lienzo que el tarrito aprobado), misma posición, transparentes. La hoja de bocas es 3:2.
- **Adjuntar:** imagen 1 = `arte/aprobadas/tarrito-v736/jar-empty-day.png` (completo y vacío); imagen 2 = `jar-full-day.png`; imagen 3 = `coin-day.png`.
- **Día y noche:** día; la noche por código, pieza por pieza (contorno, nariz y boca pasan a crema; lentes oscuros con borde crema fino: regla de `tarrito_niveles.py`).
- **Capas para animar:** las nueve de abajo. La tapa salta; los lentes resbalan, suben o se ladean; la boca se cambia por otra; la moneda cae; el montón sube de nivel.
- **Verificación (puede fallar):** apilar las nueve y restar contra la imagen 1; si se ve una línea corrida o un hueco, repetir esa pieza. No probado [NV].

```
La imagen 1 es el tarrito aprobado, completo y vacío; la imagen 2 es el mismo tarrito lleno y la imagen 3 es su moneda. Voy a animarlo pieza por pieza, así que te pido las piezas sueltas, una por mensaje, empezando por la 1. Cada pieza va en su propio PNG transparente, del MISMO tamaño de lienzo que la imagen 1 (1254×1254) y en el MISMO lugar exacto: si pongo todas las piezas una encima de otra, tienen que dar otra vez la imagen 1.

Para todas: mismo contorno tinta #252B3A, mismo grosor, mismos colores, sin degradados, sin texto. Cada pieza completa, incluso la parte que otra pieza tapa en la imagen 1, y con un borde extra de unos 12 px por donde se superpone con otra pieza. Sin sombra pegada, sin ninguna otra pieza, sin fondo.

LAS PIEZAS:
1. EL VIDRIO: el frasco celeste sin tapa, sin lentes, sin nariz, sin boca y sin reflejo: vidrio liso con su contorno tinta y la boca del frasco completa (su borde de arriba).
2. EL REFLEJO: solo la franja blanca curva de la izquierda.
3. LA TAPA: la tapa índigo con su perilla y su ranura, completa, incluido el borde de abajo que el frasco tapa.
4. LOS LENTES: solo los dos lentes ovalados con su puente fino, completos, sin la nariz.
5. LA NARIZ: solo la nariz en forma de C.
6. LAS BOCAS: una hoja 3:2 con seis bocas en cuadrícula de 3×2 (sonrisa chica, sonrisa grande, boca chiquita y recta, óvalo chiquito, boca relajada, línea ondulada corta), cada una del tamaño que tiene en el tarrito, fondo transparente. Aquí no hace falta el lugar exacto: el código las pone donde va la boca.
7. LA SOMBRA: solo la elipse albaricoque del piso, en su lugar.
8. EL MONTÓN DE MONEDAS: monedas albaricoque amontonadas como el fondo del tarrito de la imagen 2, sin vidrio ni cara, cada moneda completa (sin cortarse).
9. LA MONEDA SUELTA: la moneda de la imagen 3, completa, una vez de frente y otra de canto (dos imágenes).
```

#### T1 · Hoja de seis caras

> **Estado: probar primero (quinto en el orden del escéptico).** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Cara 4 («lentes levantados hasta la frente»): inventa ojos. El motivo «copia el ícono de Puerquito» no se sostiene con `cruces.md` 3 [verificado 7 oct: queda menos descartado: a tamaño de ícono las dos manchas marrones de Puerquito se leen como lentes levantados]. Duda para Wilmer.
> 2. Pedir cada cara sola, con la cara 1 como ancla: el modelo tiende a variar el frasco entre celdas. El escéptico se contradice: dice «cada cara sola» en 3.2 y «en una hoja, y cada cara sola si sale despareja» en 3.5. El orden de 3.5 es el más barato.
> 3. Cara 5: la luna crema sobre fondo oscuro es nueva para la noche.
> 4. `cruces.md` 2: las caras como estados de ánimo dentro de la app pesan menos; para redes y animación corta siguen valiendo.
- **Para qué:** las expresiones del tarrito para redes y animación chica (modelo de cara).
- **Tamaño y formato:** 3:2, 1536×1024, cuadrícula de 3 columnas × 2 filas, transparente. Cada celda se recorta a 1254×1254 al integrar.
- **Adjuntar:** imagen 1 = `arte/aprobadas/tarrito-v736/jar-empty-day.png`; imagen 2 = `arte/aprobadas/tarrito-v736/jar-full-day.png`.
- **Día y noche:** día; en noche, contorno, nariz y boca pasan a crema y los lentes quedan oscuros con borde crema fino (regla ya usada en `tarrito_niveles.py`).
- **Capas para animar:** esta hoja muestra las caras ya terminadas, sirve para decidir. Para animar se piden las piezas con T0 (vidrio, tapa, lentes, nariz, bocas, sombra).

```
La imagen 1 es el tarrito aprobado, vacío; la imagen 2 es el mismo tarrito lleno (solo para ver las monedas). Es el MISMO personaje en las dos: un frasco de vidrio celeste, con tapa índigo, lentes oscuros ovalados, nariz y sonrisa chica.

Hacé una hoja con 6 caras del mismo tarrito, en una cuadrícula de 3 columnas por 2 filas, con fondo transparente. Cada tarrito del mismo tamaño y en el mismo lugar de su celda, centrado, con su sombra elíptica albaricoque debajo. Celdas bien separadas: nada se toca.

LO QUE NO CAMBIA en ninguna celda: la silueta del frasco, el grosor de la línea, la tapa índigo con su perilla y su ranura, el reflejo blanco a la izquierda, el celeste, los lentes (misma forma y mismo negro tinta), la nariz en forma de C, la sombra. Sin brazos, sin piernas, sin cejas, sin manos. El frasco está vacío, sin monedas.

LO ÚNICO QUE CAMBIA es la cara:
1. Reposo: igual que la imagen 1.
2. Contento: sonrisa más grande, una curva ancha, sin dientes; lentes en su lugar.
3. Tranquilo: boca chiquita y recta; los lentes un poco más abajo sobre la nariz. Es la cara de «respirá, seguimos». Nada de tristeza: sin lágrimas, sin ceño, sin gotas de sudor.
4. Sorpresa linda: boca en un óvalo chiquito; los lentes levantados hasta la frente del frasco, dejando ver dos puntitos tinta como ojos (solo dos puntos).
5. Dormido: lentes puestos, boca chiquita y relajada, una luna creciente chiquita arriba a la derecha de la tapa, fuera del frasco.
6. Pensando: lentes en su lugar, boca en una línea ondulada corta, una moneda albaricoque chiquita flotando a la derecha de la tapa.
Sin texto, sin letras, sin signos de pregunta.
```

#### T2 · Recibe una moneda

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que el tarrito base calce (T0).
> 2. Cambiar «a un dedo de distancia» por «medio ancho de la tapa».
- **Para qué:** la acción más repetida de la app («Agregué a mi ahorro»); animación corta.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Adjuntar:** imagen 1 = `jar-empty-day.png`; imagen 2 = `arte/aprobadas/tarrito-v736/coin-day.png`.
- **Día y noche:** día; noche por código (la moneda se queda como de día).
- **Capas para animar:** la moneda suelta (una sola pieza que cae), las dos rayitas de movimiento aparte y el tarrito por capas de T0.

```
La imagen 1 es el tarrito aprobado, vacío; la imagen 2 es su moneda. Quiero el MISMO tarrito en la misma posición y con el mismo tamaño, recibiendo una moneda.

Mantené exactamente igual: el frasco, la tapa con su ranura, el reflejo, los lentes, la nariz, la línea, el color, el encuadre, la sombra albaricoque. Sin monedas dentro.

Cambiá solo esto:
1. Una moneda como la de la imagen 2, cayendo hacia la ranura de la tapa, a un dedo de distancia, un poco inclinada, con dos rayitas curvas de movimiento en tinta detrás.
2. La cara «contento»: sonrisa más grande, sin dientes; lentes en su lugar.
Sin texto. Fondo transparente.
```

#### T3 · Celebra un nivel

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que el tarrito base calce (T0).
> 2. Cambiar «la tapa levantada un dedo» por «medio ancho de la tapa».
- **Para qué:** cuando el tarrito pasa de nivel o se llena; redes.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Adjuntar:** `jar-empty-day.png` y `arte/aprobadas/tarrito-niveles/nivel-63-day.png`.
- **Día y noche:** día; noche por código.
- **Capas para animar:** la tapa, cada moneda que salta, una sola chispa (que se duplica y parpadea) y el tarrito por capas de T0.

```
La imagen 1 es el tarrito aprobado, vacío; la imagen 2 es el tarrito con el 63 % de monedas. Quiero el MISMO tarrito, mismo tamaño y misma posición, celebrando.

Mantené igual: el frasco, los lentes, la nariz, la línea, los colores, la sombra, el nivel de monedas de la imagen 2.

Cambiá solo esto:
1. La cara «contento»: sonrisa grande, sin dientes.
2. La tapa levantada un dedo sobre el frasco, un poco ladeada, con dos monedas albaricoque saltando fuera hacia arriba.
3. Cuatro chispitas en forma de estrella de cuatro puntas, en albaricoque y papel, alrededor de la tapa. Nada de confeti de otros colores.
Sin texto. Fondo transparente.
```

#### T4 · Bajo el aguacero

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que el tarrito base calce (T0).
> 2. El aguacero de la tarde es un patrón del Valle Central, no del Caribe.
> 3. `cruces.md` 2: los estados vacíos dentro de la app pesan menos.
- **Para qué:** estados vacíos y época de lluvia; guiño a la lluvia de la tarde.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Adjuntar:** `jar-empty-day.png` y `arte/aprobadas/1-nuevas-11-dia/umbrella-day.png`.
- **Día y noche:** día; noche por código.
- **Capas para animar:** el paraguas entero (con su mango), una sola gota que se repite, cada charco y el tarrito por capas de T0.

```
La imagen 1 es el tarrito aprobado, vacío; la imagen 2 trae el paraguas aprobado. Quiero el MISMO tarrito, mismo tamaño y misma posición, esperando un aguacero.

Mantené igual: el frasco, la tapa, los lentes, la nariz, la línea, los colores, la sombra. Sin brazos.

Cambiá solo esto:
1. Un paraguas índigo abierto, parecido al de la imagen 2, plantado al lado del frasco con el mango en el piso e inclinado para taparlo.
2. La cara «tranquilo»: boca chiquita y recta, lentes apenas más abajo.
3. Unas diez rayitas diagonales cortas en índigo y dos charcos celestes con un anillito tinta en el piso.
Sin texto. Fondo transparente.
```

#### T5 · El tarrito frente a la casa (para redes)

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que el tarrito base calce (T0).
> 2. «Parado en la acera» choca con «sin piso más allá de la sombra» del BLOQUE COMÚN; es media escena.
> 3. `cruces.md` 2: lo de redes gana peso, así que puede subir de lugar cuando T0 pase.
- **Para qué:** imagen cuadrada de marca para redes; une al tarrito con la casa.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Adjuntar:** `jar-empty-day.png` y `arte/aprobadas/casa-v740/house-fondo-day.png`.
- **Día y noche:** día; noche por código.
- **Capas para animar:** el tarrito por capas de T0, la casa (fondo «sin piezas» más mecedora, arbusto y agave), la moneda y las sombras.

```
La imagen 1 es el tarrito aprobado; la imagen 2, la casa aprobada. Los dos se quedan tal cual: mismo dibujo, misma línea, mismos colores.

Armá una imagen cuadrada: el tarrito grande, del lado izquierdo, parado en la acera; la casa chiquita atrás a la derecha, a la altura de la tapa. Una moneda albaricoque chiquita en el piso al lado del tarrito.
- El tarrito ocupa cerca del 45 % del alto; la casa, cerca del 40 % del ancho.
- Cara «contento»: sonrisa más grande, lentes en su lugar.
- Una sola sombra plana albaricoque bajo cada uno.
Sin texto, sin personas, sin cerros ni cielo. Fondo transparente.
```

---

### HOJAS

#### H1 · «Ya pagué»: la libreta de fiado con una línea tachada

> **Estado: probar primero.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Es el mejor de los 18 en forma (un objeto, 127 palabras, transparente, sombra albaricoque, sin texto). Sirve para mirar el riesgo de las letras y para la comparación español contra inglés.
> 2. Revisar a mano que las rayitas no sean letras: los modelos de imagen suelen escribir garabatos que parecen letras en un cuaderno aunque se pida «sin letras» [I]. Si lo son, repetir con «rayas onduladas».
> 3. No integrarlo en «Ya pagué» hasta probar con las 5 personas la libreta contra un objeto neutro, preguntando qué sienten (pregunta 6).
> 4. No llamarlo «fiado» en pantalla; en inglés, «ledger» no es «libreta de fiado» (regla 7).
> 5. Riesgos de diseño [I]: la libreta es del acreedor, y tachar la línea es cosa del pulpero.
- **Para qué:** arte chico para la hoja «Ya pagué» (hoy sin arte) y para el «Historial»; es el objeto más tico del pack.
- **Tamaño y formato:** 4:3, 1448×1086 (se baja a 480×360 en la app). PNG con alfa.
- **Adjuntar:** `arte/aprobadas/4-nuevas-v732/tendedero-day.png`, `arte/aprobadas/4-nuevas-v732/calc-day.png` y `arte/aprobadas/1-nuevas-11-dia/hourglass-day.png`.
- **Día y noche:** día; noche por código.
- **Capas para animar:** la libreta (con su tapa índigo), la raya albaricoque en una pieza aparte (se dibuja de izquierda a derecha al marcar «pagado»), el lápiz (se mueve) y cada moneda.

```
SUJETO: una libreta de fiado de pulpería, abierta, en vista 3/4 desde arriba, con una línea ya tachada.
- Libreta de espiral abierta, con las hojas en papel #F6F1E7 y renglones hechos con rayitas tinta; ni letras ni números. La tapa índigo #304DB5 asoma por detrás como masa grande.
- Una de las líneas de la página, tachada de lado a lado con un trazo grueso albaricoque #F2A97E (el fiado ya pagado).
- Un lápiz albaricoque con la punta tinta atravesado sobre la libreta.
- Dos monedas albaricoque apiladas al lado.
- Una sola sombra plana albaricoque debajo.
Sentimiento: confianza tranquila, «ya quedó». Sin personas, sin estantes, sin mostrador, sin letras.
NO PONGAS objetos de otras ilustraciones: calculadora, billetera, reloj de arena, calendario, sobre, recibo, tarjetas, llave.
```

#### H2 · Hoja de ocho objetos chicos

> **Estado: reescribir antes de usar.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Quitar la sombrilla: repite `umbrella-day.png`, ya usada en «¿Y si…?» (el repo dice que no se repitan objetos de otras ilustraciones).
> 2. Quitar el chorreador: es el candidato no aprobado de `plan-v753.md`, y es un motivo del Valle Central.
> 3. Sacar el tamal: se pinta en hoja de plátano verde, y la traducción a durazno puede leerse como cualquier paquete.
> 4. Observación de quien aplicó las correcciones, no del escéptico: el farolito de cartón en forma de casita es el mismo objeto de la variante del 14 de setiembre de B2, que es decisión de Wilmer.
- **Para qué:** atlas único para las hojas: una imagen, un archivo, un estilo; el código recorta cada objeto.
- **Tamaño y formato:** 3:2, 1536×1024, cuadrícula de 4 columnas × 2 filas, transparente. Cada objeto en su celda, sin tocar los bordes.
- **Adjuntar:** las mismas tres de H1 y `arte/aprobadas/1-nuevas-11-dia/key-day.png`.
- **Día y noche:** día; noche por código.
- **Capas para animar:** ya sale como atlas: cada objeto de su celda es una pieza. Ninguno se anima salvo un cambio de opacidad o un movimiento chico; en el farolito, la luz va aparte.

```
Hacé una hoja de 8 objetos chicos de uso diario en una casa tica, en cuadrícula de 4 columnas por 2 filas, fondo transparente. Cada objeto del mismo tamaño aproximado (cerca del 60 % de su celda), centrado, con su sombra plana albaricoque; celdas bien separadas, nada se toca. Mismo estilo de las imágenes adjuntas.

Los 8, de izquierda a derecha y de arriba abajo:
1. Una libreta de fiado cerrada, tapa índigo, con un lápiz.
2. Un chorreador de café: soporte índigo con la bolsita de tela en papel y una olla chiquita debajo.
3. Un farolito de cartón en forma de casita, papel y albaricoque, con ventanitas durazno.
4. Una bolsa de malla de la feria con cuatro naranjas albaricoque.
5. Una sombrilla cerrada, índigo con mango albaricoque.
6. Una moneda sola, albaricoque, de canto y un poco inclinada.
7. Un tamal envuelto: paquete en durazno amarrado con un cordel tinta.
8. Una parada de bus chiquita: poste con techito de zinc índigo.
Sin texto, sin letras, sin números, sin etiquetas. Nada menor al 3 % del ancho de su celda.
```

---

### CHANCHITO TICO (pedido de Wilmer, 2026-10-07)

Para los cuatro: adjuntar las dos fotos de chanchitos de barro que mandó Wilmer (imágenes 1 y 2) y el chanchito aprobado (imagen 3 = `arte/aprobadas/1-nuevas-11-dia/piggy-day.png`). Yo no vi las fotos de Wilmer: los prompts dependen de ellas para la forma [NV].

#### P1 · El chanchito de barro tico, colores traducidos a la paleta

> **Estado: reescribir antes de usar.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Inventa la pintura: dice «copiá la silueta de las fotos 1 y 2» y después pide «tres flores grandes y una franja de puntos», que no salen de las fotos de Wilmer (P2 sí dice «los mismos adornos en los mismos lugares»). Arreglo propuesto por el escéptico [I]: «traducí las manchas rojas y verdes de las fotos a índigo y celeste en las mismas posiciones; no inventes flores», o dos variantes (P1-manchas y P1-flores) para que Wilmer elija entre la foto y la tradición de las flores.
> 2. La traducción rojo a índigo y verde a celeste cambia la temperatura: un cuerpo cálido con manchas cálidas pasa a un cuerpo albaricoque con flores frías. Queda muy cerca del chanchito ya aprobado (durazno sobre cómoda índigo). Lo que Wilmer llamó «multicolores ticos» es justo lo que P1 quita.
> 3. La sombra celeste «excepción solo para este personaje» es una excepción a la sombra albaricoque que nadie aprobó.
> 4. El barro natural en las fotos del repo es terracota café, no durazno.
> 5. Depende de las dos fotos de Wilmer, que nadie vio. Si son de internet o de un taller, adjuntarlas a un generador tiene el mismo asunto de derechos que C2 [I].
- **Para qué:** versión «en casa»: sirve en la app, pasa a noche por código y calza con el índigo y el albaricoque.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Día y noche:** día; noche por código (hay que revisar que las flores índigo no se pierdan).
- **Capas para animar:** el cuerpo liso (barro sin pintura), la pintura (flores y puntos en una pieza aparte), las dos orejas, los ojos abiertos y los ojos cerrados (dos piezas), la cola, la moneda y la sombra. El cuerpo es rígido: se mueve entero.

```
Las imágenes 1 y 2 son fotos reales de chanchitos de barro de Costa Rica; la imagen 3 es el chanchito aprobado de la app. Quiero UN chanchito de barro tico dibujado en el estilo de la imagen 3: no un cerdito rosado genérico.

FORMA: copiá la silueta de las fotos 1 y 2: cuerpo, hocico, orejas, ranura para las monedas en el lomo, cola y patitas, como son en las fotos. Con base plana, sin lentes ni accesorios.

COLORES, traducidos a la paleta:
- El amarillo del barro pintado pasa a albaricoque #F2A97E (cuerpo).
- Lo rojo y lo verde de la pintura pasan a índigo #304DB5 (flores grandes, puntos y rayas) y a celeste #DBE5F1 (hojitas y bordes).
- Orejas y hocico en durazno #F8DCC8; ojos y nariz en tinta #252B3A.
Pintura sencilla: tres flores grandes y una franja de puntos en el costado; nada de detalle fino.

LÍNEA Y SOMBRA: contorno tinta #252B3A uniforme, rellenos planos, sin brillo de cerámica, sin textura. Para que el cuerpo albaricoque no se pierda, la sombra del piso va en celeste #DBE5F1 y no en albaricoque (excepción solo para este personaje).

No agregues texto, monedas de fondo, mesas ni plantas. Fondo transparente.
```

#### P2 · Fiel a la artesanía (colores de las fotos)

> **Estado: probar primero (con reserva).** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Es la única que conserva lo que pidió Wilmer, y no entra a la app: usa amarillo, rojo y verde (la regla de las dos paletas no lo permite) y no pasa por `noche_nueva.py`. De noche el amarillo casi sobrevive ((240, 200, 40) a (251, 213, 48)), pero el rojo sale salmón y el verde menta.
> 2. Necesita que Wilmer apruebe una excepción de paleta («sello de marca fuera de la app») antes de pedirlo; la regla 1 (spec antes del código) aplica (pregunta 1). Reserva: el escéptico dice «antes de pedirlo» en 3.4 y lo pone segundo entre los que probaría primero en 3.5. Una imagen de prueba no integra nada, pero queda como decisión de Wilmer.
> 3. Rojo, amarillo y verde juntos son la bandera de Bolivia, no un código tico (`cruces.md` 6).
> 4. Depende de las dos fotos de Wilmer, que nadie vio, y de dónde son (derechos).
> 5. P2 y P1 se prueban cada uno en una sola imagen: resuelven la duda del chanchito multicolor y revelan si los prompts leen bien las fotos.
- **Para qué:** redes y material impreso, donde el color tradicional es la gracia. **No pasa a noche con el código** (usa colores fuera de la paleta) y no entra en la app tal cual.
- **Tamaño y formato:** cuadrado 1254×1254, transparente.
- **Día y noche:** solo día; para noche habría que hacer una propia.
- **Capas para animar:** las mismas piezas que P1, con los colores de la artesanía.

```
Las imágenes 1 y 2 son fotos reales de chanchitos de barro de Costa Rica; la imagen 3 solo te da el estilo de línea. Quiero el chanchito de las fotos, fiel a su artesanía, pero dibujado con línea limpia y colores planos.

FORMA Y PINTURA: copiá lo que ves en las fotos 1 y 2: la silueta, la ranura, la cola, y la manera de pintarlos: el amarillo de fondo, el rojo y el verde de los adornos, los mismos adornos en los mismos lugares.
COLORES: igualá los de las fotos con rellenos planos (sin brillo, sin sombreado). Tinta #252B3A en contorno, ojos y nariz.
ESTILO: contorno uniforme del mismo grosor que la imagen 3, sin textura de cerámica, sin brillo de esmalte, sin sombra interna. Una sola sombra plana en el piso. Sin lentes ni accesorios.
NO lo hagas de postal: sin paisaje, sin carreta, sin café, sin letras ni «pura vida».
Fondo transparente.
```

#### P3 · Tres poses para animar (versión en paleta)

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que P1 esté aprobado.
> 2. Contradicción chica: «el cuerpo es de barro y no se deforma» y «la cola un poco levantada». Que la cola sea una pieza.
> 3. Repite la sombra celeste, la excepción que nadie aprobó.
> 4. Depende de las fotos de Wilmer. Observación de quien aplicó las correcciones: P3 también usa «un dedo» («despegado del piso un dedo»), como T2 y T3.
- **Para qué:** animación chica: reposo, recibe una moneda, saltito.
- **Tamaño y formato:** 3:2, 1536×1024, tres celdas en fila (cada una recorta a 1254×1254), transparente.
- **Día y noche:** día; noche por código.
- **Capas para animar:** no se piden tres dibujos completos: las tres poses reusan las piezas de P1 y solo cambian la posición del cuerpo, los ojos y la moneda. Esta hoja sirve de guía de movimiento.

```
La imagen 1 es el chanchito de barro tico en versión de paleta (el resultado aprobado de P1). Es el MISMO personaje en las tres poses, sin rediseñarlo.

Hacé una hoja con 3 poses en una fila, fondo transparente, cada una centrada en su celda, del mismo tamaño y con su sombra en celeste debajo. Celdas bien separadas.

LO QUE NO CAMBIA: la silueta, la pintura (flores, puntos, rayas), los colores, el grosor de línea, el tamaño. El cuerpo es de barro y no se deforma: no se estira ni se achata.

LO QUE CAMBIA, solo esto:
1. Reposo: igual que la imagen 1, ojos abiertos.
2. Recibe una moneda: una moneda albaricoque cayendo hacia la ranura del lomo, con dos rayitas de movimiento; los ojos cerrados contentos (dos arcos).
3. Saltito: el cuerpo despegado del piso un dedo, la sombra más chica y más angosta, la cola un poco levantada, ojos abiertos.
Sin texto. Fondo transparente.
```

#### P4 · Prueba de loguito: tarrito y chanchito en una sola tinta

> **Estado: probar después.** Qué corregir (no aplicado al texto de abajo; fuente: escéptico y `cruces.md`):
> 1. Esperar a que P1 o P2 estén aprobados: usa el chanchito de P1.
> 2. Evaluar bajando el resultado a 48 px y viendo si se distinguen, no a ojo en grande: el modelo no garantiza la legibilidad a ese tamaño.
> 3. Es solo para decidir; no entra a la app.
- **Para qué:** decidir con una prueba barata (3 personas, a 48 px) cuál sirve de loguito. Es solo para decidir; no entra en la app.
- **Tamaño y formato:** 3:2, 1536×1024, dos símbolos lado a lado, mismo tamaño, sobre papel #F6F1E7 (aquí sí fondo papel).
- **Adjuntar:** `jar-empty-day.png` (imagen 1) y el chanchito de P1 (imagen 2).
- **Capas para animar:** ninguna: es una prueba de silueta.

```
La imagen 1 es el tarrito aprobado; la imagen 2 es el chanchito de barro tico. Quiero una prueba de loguito: los dos como símbolos de una sola tinta.

Dos símbolos lado a lado, del mismo tamaño, sobre papel #F6F1E7. Cada uno es una silueta llena en índigo #304DB5, con dos o tres detalles interiores recortados en papel (en el tarrito: el reflejo, la ranura y los lentes; en el chanchito: la ranura, el ojo y una flor). Sin contorno tinta aparte, sin degradados, sin sombra.
Tienen que leerse a 48 px de ancho. Separados, sin texto, sin marco.
```

---

### Cómo iterar (OpenAI)
- Si cambió algo que no debía, repetí la lista de «no cambia» y pedí un solo cambio por vez [V].
- En ediciones, pedí otra vez «fondo transparente»; sin eso aparece un fondo [V].
- Si la hoja de caras (T1) o de poses (P3) sale desigual, generá cada cara por separado con el mismo prompt, adjuntando la mejor ya aprobada como ancla [V: «anclaje de personaje»].
- Después: mirar a 96×72, contar los colores (solo seis), comparar con la referencia y recién entonces integrar con los scripts.
- [escéptico] Falta un criterio numérico de aceptación (ver «Prompts: estado», punto 6): contar los colores con tolerancia de 12, limpiar el alfa y aplicar el umbral de apilar y restar.

---

## 10. Sesgo regional y cultural

**Las escenas miran desde el Valle Central.** El investigador lo admitió: se apoyó en una fuente grande, La Nación, de San José. El escéptico encontró más.

- **Lo que tenía en su carpeta y no usó** [V imagen, escéptico]. En `f5-holalola-posters-ciudades.jpg` hay afiches de **Limón** (una lancha y un puente), del **Caribe** (casas de madera sobre pilotes, una bicicleta, fondo naranja) y una libreta de **Guanacaste**, además de Cartago, Heredia, San José y Alajuela. La nota de 2014 dice que las siete provincias se completaron en un año. El investigador concluyó ~~«no vi nada de Guanacaste, Limón ni la zona sur como arte visual propio»~~ [corregido: los vio; no los miró como arte regional]. Su propia fuente (Teletica 2025) describe las casas de madera de Limón, elevadas sobre pilotes y con amplios corredores [V]; tampoco aparecen en ningún prompt.
- **Números** [V, Delfino 2023, resultados del INEC; el censo logró solo un 61 % de cobertura, así que hay margen]: Costa Rica, 5 044 197 habitantes en 2022. San José 1 601 167, Alajuela 1 035 466, Cartago 545 092, Heredia 479 117, Puntarenas 500 166, Limón 470 383 y Guanacaste 412 808. **Puntarenas, Limón y Guanacaste suman 1 383 357: el 27 % del país.** [NV, resumen del buscador] La Gran Área Metropolitana tendría 2,6 millones, el 60 %. [NV, resumen del buscador] Censo 2011: 2,4 % se identificó como indígena y 7,8 % como negro, afrodescendiente o mulato; [V, Teletica 2022] un artículo sobre el Día Nacional del Afrocostarricense dice que esa población «representa entre un 15 y un 20 %» y que el vacío de información es el principal obstáculo, así que el censo podría subcontarla [I]. [I, de memoria, sin fuente abierta] Costa Rica reconoce ocho pueblos indígenas en 24 territorios.
- **«Verano e invierno» no vale en el Caribe** [V, la misma página de Wikipedia que usó el informe]. En el Caribe «no existe una estación seca bien definida» y sus períodos más secos son febrero–marzo y septiembre–octubre; en Guanacaste la época seca sí va de diciembre a abril. Una escena de «verano» en diciembre es falsa en Limón, y el aguacero de la tarde es un patrón del Valle Central. Elegir la época por la fecha del teléfono (escena 2) se equivoca en una provincia de siete.
- **B1 dice «cerros del Valle Central»** en la primera pantalla para todos. Quien abra la app en Limón, Liberia o Golfito ve un paisaje que no es el suyo y, de la casa, solo la reja y el zinc. La luz de las 5:30 es del país entero; el horizonte no. Arreglo [I, escéptico]: «cerros» sin nombre, o un horizonte neutro.
- **Hitos del camino.** Los cinco de C1 (parada, pulpería, árbol, poste, portón) funcionan en todo el país; la exposición de pulperías pasó por Puntarenas y Limón [V, Delfino 2026]. Lo que sí es del Valle Central: el chorreador (H2), el café como motivo y la carreta como símbolo de Sarchí. Lo que falta: una casa de madera sobre pilotes o una bicicleta, algo del mar o de la llanura, una cancha de fútbol. (El escéptico cita como seña «frente a la iglesia católica, al lado de la cancha de fútbol»: esa frase no está en las notas del investigador y no la verifiqué. La cancha es del país; la iglesia no se pidió.)
- **Religión y patria.** [V, el escéptico leyó los 18] Ningún prompt pide iglesia, cruz, santo ni bandera. Pero los afiches de Holalola de Cartago y Heredia traen basílica e iglesia: si se adjuntan como estilo, el modelo puede copiarlas. Navidad y 14 de setiembre: ver la escena 2 y la pregunta 4. La romería a Cartago se dejó fuera como imagen: bien.
- **Sesgo de método.** (a) Las dos notas que sostienen «lo tico de hoy» son de 2014 y 2015. (b) No existe un estudio de cómo reciben los ticos la ilustración «tica»; el informe lo marca. (c) Holalola vende recuerdos de ciudades con monumentos (basílicas, un teatro, un mercado), no solo escenas de barrio.

---

## 11. Lo que el informe dejó afuera, y lo que se sostiene

**Lo que faltaba** (escéptico, sección 5; lo ya aplicado arriba lleva la referencia):

1. Criterio numérico de aceptación de cada pieza: ver «Prompts: estado», punto 6.
2. El chat de imágenes no es la API: el informe apoya los prompts y los tamaños en una guía de la API, y Wilmer usa el chat (sin parámetro de transparencia ni de tamaño). Lo que sale de ahí, el repo ya lo sabe: otros tamaños y fondos a veces con basura de alfa.
3. La libreta en inglés: «ledger» no es «libreta de fiado» (regla 7).
4. Los derechos de las fotos de referencia (C2 y las fotos de Wilmer).
5. Reducir movimiento: toda animación nueva lo respeta (sección 7).
6. Evidencia a favor y en contra de la libreta: faltó la columna de Matute y la selectividad del fiado (sección 1).
7. La región: Limón, Guanacaste, la zona sur y los pueblos indígenas no aparecían ni en el moodboard ni en un prompt (sección 10).
8. Un orden de prueba por riesgo, no por tema («Prompts: estado»).
9. Peso de las capas y qué reproductor abre WebP (sección 7).

**Lo que se sostiene y queda igual** [V escéptico]: comprobó unas 25 afirmaciones contra su fuente (La Nación, Teletica, Delfino, la documentación de Rive y Lottie, la guía de OpenAI, el código y el arte del repo) y ninguna es inventada. Las cifras de peso se reproducen con diferencia de 1 KB o menos. Los seis hex del BLOQUE COMÚN son exactos. Los hex de noche del segundo mensaje de B1 (#2D52B6 y #31405E) coinciden con `NOCHE` del código. Todas las rutas de `arte/aprobadas/` que citan los prompts existen. La regla 8 se cumple (ningún prompt pide que el código dibuje). El aviso «no probado» está en su lugar, la noche se plantea como un paso de código y hay un prompt para decidir el loguito (P4). Las cifras de población las abrió él (ver «Sesgo regional»).

---

## Hosts bloqueados

Registrados sin rodearlos. Lo que buscaba en cada uno:

| Host | Qué se iba a verificar | Quién lo encontró |
|---|---|---|
| `ich.unesco.org` | la ficha de la tradición de la carreta y el boyeo (fechas, descripción, créditos de foto). [7 oct: responde 200 pero pone una prueba de «soy humano»; no se resolvió] | investigador; el escéptico también la encontró bloqueada (`EGRESS_BLOCKED`) |
| `commons.wikimedia.org`, `upload.wikimedia.org` | fotos con licencia libre de carretas, pulperías, casas de barrio y paradas | investigador |
| `www.mcj.go.cr`, `www.musarco.go.cr`, `www.madc.cr`, `www.museosdelbancocentral.org` | textos oficiales sobre ilustración, historieta y patrimonio. [7 oct: `www.mcj.go.cr` abrió con `curl` (cinco páginas sueltas y su mapa); su `robots.txt` dice `Disallow: /` para los programas; los otros siguen sin probar] | investigador |
| `www.behance.net`, `www.instagram.com`, `www.pinterest.com`, `www.flickr.com` | portafolios de ilustradores y estudios ticos. [7 oct: Instagram abre con `curl` solo el perfil, sin lista de publicaciones] | investigador |
| `unsplash.com`, `www.pexels.com`, `pixabay.com` | fotos libres de lugares de Costa Rica | investigador |
| `openai.com`, `platform.openai.com`, `cookbook.openai.com`, `developers.openai.com` | la guía oficial de prompts (se resolvió con `raw.githubusercontent.com`) | investigador |
| `d1qqtien6gys07.cloudfront.net` (imágenes de Delfino), `teletica-static.ray.media`, `assets-teletica.ray.media`, `assets.nacion.com` | las fotos de las notas de Delfino y de Teletica. [7 oct: `assets.nacion.com` responde 200 en la raíz, pero ninguna afirmación depende de él; `teletica-static.ray.media` sigue en 403] | investigador |
| `www.ticotimes.net`, `semanariouniversidad.com`, `observador.cr`, `www.elobservador.cr`, `www.revistaeyn.com`, `www.timeoutmexico.mx`, `www.repretel.com` | notas sobre Holalola, Lizano, Día de la Historieta y el pabellón de Costa Rica en CDMX. [7 oct: abrieron `observador.cr` (la nota de Lizano de 2019) y `semanariouniversidad.com` (la Semana del Diseño de 2022); `www.elobservador.cr` da 000: el sitio real es `observador.cr`; `historico.semanariouniversidad.com` sigue cerrado] | investigador |
| `revistas.ucr.ac.cr`, `revistas.utn.ac.cr`, `kimuk.conare.ac.cr`, `www.kerwa.ucr.ac.cr`, `www.researchgate.net`, `old.lambiek.net`, `nobrow.net`, `pupila.co` | los estudios sobre «pura vida» y marca país, el catálogo de ilustración científica y los portafolios de Edo Brenes y Pupila. [7 oct: abre `revistas.ucr.ac.cr/index.php/ciep/` (números 955 y 958); `archivo.revistas.ucr.ac.cr` sigue cerrado (Pensamiento Actual 57627, Estudios 58052)] | investigador |
| `www.ice.go.cr`, `www.visitcostarica.com`, `www.britannica.com`, `www.loc.gov`, `www.atlasobscura.com`, `ticotimes.net` | imagen turística oficial y notas sobre la carreta | investigador |
| `rive.app`, `help.rive.app`, `docs.lottiefiles.com`, `lottiefiles.com`, `lottie.github.io`, `airbnb.io` | la documentación de Rive y de Lottie sobre imágenes, mallas y funciones no soportadas (se resolvió con los repositorios `rive-app/rive-docs` y `lottie/lottie-spec` en `raw.githubusercontent.com`). [7 oct: abrieron `rive.app` (con `/docs`), `lottiefiles.com`, `docs.lottiefiles.com` y `lottie.github.io`; `help.rive.app` redirige a `rive.app/docs`; `airbnb.io` redirige a `lottie.airbnb.tech`, cerrado] | investigador |
| `github.com`, `api.github.com` | daba 403; `raw.githubusercontent.com` sí abrió | investigador |
| `elmundo.cr` (`EGRESS_BLOCKED`) | la nota sobre la cobertura parcial del censo 2022 (61 %): porcentajes de población indígena y afrodescendiente | escéptico |

**Cuenta final: 52 entradas de host bloqueado (51 sitios distintos: `ticotimes.net` y `www.ticotimes.net` son el mismo sitio).** El escéptico sumó un host nuevo (`elmundo.cr`); `ich.unesco.org` ya estaba. No rodeó ningún bloqueo. `es.wikipedia.org/wiki/Carreta_típica_costarricense` dio 404: no es un bloqueo, y usó la página en inglés. La búsqueda web le devolvió resúmenes de `semanariouniversidad.com`, `elmundo.cr` y otros que no abrió: lo que dependió de ellos está marcado [NV]. No abrió el censo de 2022 ni el de 2011 en el INEC.

Abiertos y usados: `www.nacion.com`, `delfino.cr`, `www.teletica.com`, `www.elfinancierocr.com`, `es.wikipedia.org`, `en.wikipedia.org`, `raw.githubusercontent.com` (cuaderno de OpenAI, documentación de Rive, especificación de Lottie).

---

## Cómo llegué aquí (investigador)

- **Qué supuse:** que «arte tico» quiere decir objetos y costumbres de barrio de hoy, no fauna; que la paleta de seis colores se respeta por la conversión a noche (lo confirmé en el código); que las fotos de La Nación sirven como referencia interna.
- **Qué pesé más:** lo que se puede verificar en el repo (código de noche, pesos, tamaños) y las fuentes abiertas de La Nación y Teletica; después, mi juicio de arte, siempre marcado [I].
- **Dónde tengo dudas:** si ChatGPT mantiene el tarrito idéntico en seis caras a la vez; si el español rinde igual que el inglés en los prompts; cómo es de verdad el chanchito de Wilmer (no vi sus fotos); las dos notas de Teletica sobre talleres distintos de chanchitos; si el atardecer dorado es lo que quiere Wilmer.
- **Lo que cambió a mitad de trabajo:** Wilmer avisó que la app será nativa y que el tarrito sirve para redes y animaciones chicas; moví el criterio de peso (ya no es el archivo único) y agregué capas para animar, el prompt T0 y la sección del chanchito tico. No probé ningún runtime de animación ni ninguno de los prompts.
- **Sesgos posibles:** me apoyé en una sola fuente grande (La Nación), que es de San José y del Valle Central; ~~no vi nada de Guanacaste, Limón ni la zona sur como arte visual propio~~ [corregido: sí tenía afiches de Limón, del Caribe y una libreta de Guanacaste en `f5-holalola-posters-ciudades.jpg`; no los miré como arte regional]; me atrajo la libreta de fiado por lo que encaja con una app de deudas, y puede ser que a una persona con deudas el objeto le pese más de lo que yo supongo; las fotos son de medios, no de vecinos.
- **Skills:** usé las instrucciones del skill de investigación profunda (`researcher.md`). No apliqué `artifact-design` ni `docs`: el entregable es un archivo `.md` en la ruta pedida, no una página publicada. No pasó por `revisor-entrega` (regla 12 de CLAUDE.md): lo hace la coordinación antes de llevárselo a Wilmer.

## Cómo llegué aquí (escéptico)

- **Qué supuso:** que el chat de imágenes que usa Wilmer se comporta como indica el repo (redibuja, no respeta tamaños), no como la guía de la API; que las citas de WebFetch son fieles cuando devuelven la frase literal.
- **Qué pesó más:** lo que pudo reproducir con el repo (código de noche, pesos, tamaños, CSS) y lo que dice la fuente primaria al lado de lo que el informe copió.
- **Dudas:** no corrió ningún prompt; la simulación de «apilar y restar» usa un recorte hecho por él, no piezas salidas del modelo; las mediciones de pantalla son de Chromium sin áreas seguras; el cálculo de la puesta de sol es una aproximación; la lectura de «sin vergüenza» depende de fuentes que solo cubren el lado de los pulperos y los columnistas, no el de los deudores.
- **Sesgos:** vino a refutar y eso lo hace ver agujeros donde el informe a veces solo fue prudente (marcó [NV] casi todo lo dudoso). Los casos de la cita de Aguirre y de la libreta son errores reales; el de «lo tico no es fauna» es de énfasis. Buscó evidencia de vergüenza con tres consultas y poco material: puede que exista y no la encontró.

## Cómo llegué aquí (quien aplicó las correcciones)

- **Qué supuse:** que el escéptico acierta donde cita texto literal entre comillas y donde reprodujo una medida. No abrí fuentes nuevas, no miré las 20 imágenes y no corrí nada; todas las marcas [V] y [I] son heredadas.
- **Qué pesé más:** `cruces.md` sobre el escéptico de F5 cuando chocan (los lentes del ícono de Puerquito); el orden de prueba del escéptico para asignar estados.
- **Dónde tengo dudas:** (a) los estados de la tabla son mi lectura. T1 podría pasar a «probar después» por `cruces.md` 2 (el tarrito deja de ser el centro de la app); lo dejé en «probar primero» porque el escéptico lo pone quinto de cinco. P2 queda en «probar primero» con reserva, porque el escéptico dice dos cosas (probarlo segundo y aprobar la excepción antes de pedirlo). (b) No sé cuál de los dos escépticos tiene razón con el ícono de Puerquito. (c) No leí informes finales de F7 ni de F8; solo las notas de F7, y solo el tramo de animación.
- **Lo que quité sin tachar:** en la sección 2, el nombre del modelo de imagen que el investigador citaba de la guía de la API, porque este archivo no nombra modelos. Todo lo demás que salió del texto original está tachado en su lugar.
- **Sesgos que pudieron influir:** me inclino a seguir al escéptico porque trae más números y más citas literales; eso puede restarle peso a lo que el investigador no dudó. No reescribí prompts a propósito, y eso deja a Wilmer con más decisiones juntas.
- **Skills:** revisé la lista y no cargué ninguno. El entregable es un `.md` en la ruta pedida: `docs` y `artifact-design` no aplican a un archivo local, y `deep-research` pide lanzar subagentes y yo no tengo cómo. Lo que falta, lo hace la coordinación: la revisión con `revisor-entrega` (regla 12) y la página en claude.ai.

---

## Tabla de imágenes de referencia

Todas están en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/` (la ruta de cada una es esa carpeta más el nombre de la primera columna). Son referencias internas: © de cada medio o autor, no se usan en la app ni se republican. Las imágenes grandes se redujeron a 1100 px y JPG de 380 KB o menos. «Crédito» es el que traen los metadatos de la página; donde dice «no confirmado» no vi el pie de foto.

| Archivo | Qué muestra | Autor o institución | URL | Fecha |
|---|---|---|---|---|
| f5-moodboard-tico.jpg | Moodboard: paleta aprobada, casa, tarrito y chanchito aprobados, y 12 de las referencias | Composición propia (arte aprobado de Homecoming; fotos de abajo) | — | 2026-10-07 |
| f5-pulperia-libreta-fiado.jpg | Pulpera con la libreta de fiado; estantes y vitrina de golosinas | La Nación (crédito A. Gamboa Madrigal, no confirmado) | https://www.nacion.com/el-pais/servicios/2200-pulperias-sobreviven-manteniendo-atencion/7LI7EX4WJVA5LLLZGNJALSFT4M/story/ | 2019-05-12 |
| f5-carreta-pintando-rueda.jpg | Artesano pintando una rueda de carreta con estrella y anillo; fábrica de Sarchí (foto con derechos: no adjuntarla a un prompt, ver C2) | La Nación (crédito José Cordero, no confirmado) | https://www.nacion.com/revista-dominical/fabrica-en-sarchi-cumple-100-anos-con-la-carreta-a/IEVRPRININCLVFTP42HXM6WH4E/story/ | 2023-01-15 |
| f5-yugo-pintado-buey.jpg | Yugo rojo con adornos y buey blanco (fotorreportaje de boyeros; bueyes de Upala) | La Nación (Roger Bolaños Vargas) | https://www.nacion.com/revista-dominical/fotorreportaje-costa-rica-sobre-dos-ruedas-y-ocho/KZO5ZDSYPZCK5KQRI7ZIKPZECI/story/ | 2025-02-09 |
| f5-feria-agricultor-verduras.jpg | Puestos de feria del agricultor bajo toldo: verduras en cajas azules | La Nación (crédito M. Morales, no confirmado) | https://www.nacion.com/revista-perfil/vida/top-7-de-ferias-del-agricultor/FGTQGS4OURFTRLXRUVT543FI3Y/story/ | 2018-05-28 |
| f5-camino-lastre.jpg | Camino de lastre agrietado entre setos | La Nación (Redacción) | https://www.nacion.com/el-pais/vecinos-de-el-pizote-de-la-union-piden-reparar-camino/Y7OM2GR6EVFB7OV7VCRKONHVOU/story/ | 2006-09-05 |
| f5-romeria-caminantes.jpg | Caminantes de la romería con gorras en una calle de concreto | La Nación (Rafael Pacheco Granados) | https://www.nacion.com/revista-dominical/caminando-lento-se-llega-lejos-imagenes-de-la/I7QXUGAI45CG3LMRW42DPPO3HI/story/ | 2026-08-01 |
| f5-noche-faroles-parque-central.jpg | Noche en el Parque Central de San José: multitud, llama y luces del desfile de faroles | La Nación (José Cordero) | https://www.nacion.com/el-pais/patrimonio/canto-del-himno-dio-paso-a-los-faroles-en-una/JBQ6CB4FGFAKRHSUP3AEH4C4OM/story/ | 2019-09-14 |
| f5-holalola-posters-ciudades.jpg | Pósteres de Holalola (Cartago, Heredia, Limón, San José, Alajuela, Caribe) y cuadernos, uno de ellos de Guanacaste; los de Cartago y Heredia traen basílica e iglesia [V imagen, escéptico] | Holalola (Priscilla Aguirre); foto de La Nación | https://www.nacion.com/revista-perfil/vida/holalola-ilustrado-en-costa-rica-felizmente/AI3DXO3NPRBLRMLO4JNJYXLLJA/story/ | ~~2014-11-29~~ 2014-11-28 |
| f5-holalola-panuelo-teatro-nacional.jpg | Pañuelo con la estampa «Ópera Print» (Teatro Nacional) | Priscilla Aguirre (Holalola); foto de La Nación | https://www.nacion.com/viva/cultura/exposicion-de-estampados-inspirados-en-el-teatro-nacional-lo-tinen-de-color/DMDYYRTFW5HNNE34INYAND5BAM/story/ | 2015-09-30 |
| f5-laluisa-reja-corredor.jpg | Casa con corredor enrejado azul, escalera de ladrillo y mural | Garnier&Garnier para La Nación | https://www.nacion.com/el-mundo/interes-humano/vecinos-convierten-su-barrio-en-el-mural-mas-grande-de-costa-rica/BHXGPTLE2NB4XPY7VUZFEGMPRA/story/ | 2017-01-28 |
| f5-laluisa-calle-zinc-reja.jpg | Calle de barrio: portón, zinc turquesa y azul, cables y torre al fondo | Garnier&Garnier para La Nación | mismo enlace | 2017-01-28 |
| f5-laluisa-aerea-techos.jpg | Vista aérea de techos de zinc pintados de azul y café | Garnier&Garnier para La Nación | mismo enlace | 2017-01-28 |
| f5-laluisa-pared-rombos.jpg | Pared con mural de rombos, portón negro y zinc | Garnier&Garnier para La Nación | mismo enlace | 2017-01-28 |
| f5-mural-carnaval-chepeno.jpg | Mural «Carnaval Chepeño»: personajes planos sobre pared azul con estrellas | Luis Diego Fournier Soto (Tríclope); foto Cortesía / La Nación | https://www.nacion.com/viva/carnaval-chepeno-nuevo-mural-de-mas-de-200-m-llena/4DHKTIJQDNBMDM2T3JU6YWKIQE/story/ | 2026-09-14 |
| f5-lluvia-san-jose-sombrillas.jpg | Aguacero vespertino en el centro de San José, con sombrillas | La Nación (Rafael Pacheco Granados) | https://www.nacion.com/sucesos/imn-pronostica-aguaceros-y-tormentas-electricas/A7JHEAM3FZF6FM4KNUDE6VRFIE/story/ | foto 2023-09-20 (nota 2026-10-07) |
| f5-valle-central-cielo-indigo.jpg | El Valle Central con luces y cielo índigo, larga exposición (el pie de foto exacto no se pudo confirmar; el fotorreportaje habla de amaneceres) | La Nación (Esteban Bermúdez) | https://www.nacion.com/revista-dominical/fotorreportaje-vecinos-vigilan-cerros-de-escazu-y/IWJZQ7FATNGZ3MIC2544YHFMFA/story/ | 2026-07-11 |
| f5-ilustradores-cuatro-ticos.jpg | Cuatro obras de ilustradores ticos: libro emergente de paisaje, conejo, fauna y flora, perezoso (no se sabe cuál es de quién) | La Nación Áncora (obras de V. Ramos, M. J. Da Luz, L. Parra y E. López) | https://www.nacion.com/ancora/que-es-ser-un-ilustrador-estos-son-cuatro-ticos/UIE7XFBVNVDBBHB5LNFWBFSJH4/story/ | 2019-05-25 |
| f5-hugo-diaz-caricatura-1946.jpg | Caricatura grupal en tinta china, Liceo de Costa Rica, 1946 | Hugo Díaz; Colección Museo UCR / La Nación | https://www.nacion.com/ancora/hugo-diaz-fue-cronista-de-la-costa-rica-del-siglo/HBQSBLKWI5EE5EBDVGBH6GEE3U/story/ | 1946 (nota 2025-11-04) |
| f5-bus-rayas-turquesa-rojo.jpg | Bus de ruta turquesa con franja roja (recorte de una foto) | La Nación (Rafael Pacheco Granados) | https://www.nacion.com/el-pais/servicios/paradas-de-buses-frente-a-edificio-central-de-la/LTNKURZTHNEJRA4H4OK5CNDSMY/story/ | 2022-02-15 |

**Notas del escéptico sobre las imágenes.** Las cuatro fotos de La Luisa son de Garnier&Garnier para La Nación: el proyecto lo patrocinó una inmobiliaria como responsabilidad social, así que son solo referencia interna. El zinc turquesa que se ve es pintura de ese proyecto.

**Imágenes de otros frentes que este informe cita** (están en la misma carpeta; este informe no las miró, las citó el escéptico o el investigador): `f2-puerquito-chanchito.jpg` y `f2-puerquito-metas.jpg` (Puerquito; la tabla de URL está en F2); `f6-nacion-chancho-pintado-castro.jpg` y `f6-nacion-chancho-barro-flores.jpg` (chanchitos de barro de La Nación; la tabla de URL está en F6).

---

## Preguntas para Wilmer

Cada una con la recomendación y el porqué. Las decisiones son tuyas; las recomendaciones salen del escéptico, de `cruces.md` y de las notas. Nada de esto se probó en iPhone ni en ChatGPT.

1. **Excepción de paleta para el chanchito.** ¿Aprobás una excepción para el chanchito amarillo con rojo y verde (P2), como «sello de marca fuera de la app» para redes e impreso? *Recomendación:* sí, acotada. Solo fuera de la app, sin pasar por `noche_nueva.py`, y cuidando que los tres colores no se lean como tricolor (en una tapa o en franjas se leen como la bandera de Bolivia, no como un código tico). Si algún día entra a la app, una regla por pieza («esta pieza queda como de día»). Antes de generar nada, hay que mirar tus dos fotos: no están en el repo, y decime de dónde son. Con las fotos a la vista, se elige entre P2 (fiel), P1 con manchas como la foto y P1 con flores como la tradición. *Porque:* P2 es el único prompt que conserva lo que pediste («chanchitos multicolores ticos»); P1 lo quita al traducir a índigo y celeste, y la noche lava el rojo (sale salmón) y el verde (sale menta). La regla 1 pide spec antes del código.
2. **Formato de la bienvenida.** ¿Querés la casa más grande o más arte alrededor de la casa de hoy? *Recomendación:* no pedir B1 hasta ver una maqueta a 390, 360 y 320 px, y en un iPhone real. *Porque:* B1 vertical 4:5 sube el arte de 255 a 425 px, empuja «Empezar» unos 170 px (sale de la primera pantalla en 375 × 667 y 360 × 740) y deja la casa un 9 % más chica. Para una casa más grande hace falta arte nuevo con otra proporción: la actual mide 1,92 : 1 y a 390 px son unos 203 px de alto, no 335 (`cruces.md` 7).
3. **El hueco del camino (va al spec primero).** El arte del camino vive en 96 × 72 px y C1 no se lee ahí. *Recomendación:* decidir en el spec dónde va y de qué tamaño (el escéptico propone un hueco más grande en Progreso) antes de generar C1 o C3. *Porque:* un hueco más grande es cambio de pantalla (regla 1), y hoy la casa mediría 27 px y el marcador 13 × 19 (`cruces.md` 8).
4. **Navidad sin símbolos religiosos.** ¿Dejamos fuera el portal y las figuras, y hablamos de «fin de año» en vez de «Navidad»? *Recomendación:* sí a lo primero; y no incluir épocas fijas (ni Navidad ni 14 de setiembre) en la primera versión. Si querés diciembre, «fin de año» con el aguinaldo como motivo, sin celebración. *Porque:* lo decidió el investigador de F5, no vos: no consta en ESTADO, BITACORA ni el spec. Va como pregunta (`cruces.md` 19). [corregido tras la segunda revisión: se quitó una atribución sin fuente] Hay quienes no celebran; el 14 de setiembre es patriótico por definición y saldría solo cada año; y «verano e invierno» no vale en el Caribe.
5. **Regla 8 y las capas.** ¿Recortar, ordenar y mover capas que generó el modelo cuenta como «integrar»? *Recomendación:* sí, mientras el código no dibuje ni vectorice nada. Caso a decidir: si el modelo no entrega la parte escondida (el vidrio detrás de los lentes), pedirla de nuevo; no taparla con código. *Porque:* es la lectura del investigador de F5 y de las notas de F7 [I]; el método que ya funcionó (la casa v7.40) recorta por diferencia. Conviene decidirlo antes de pedir T0. [Verificado 7 oct: pregunta nueva para esta regla: la línea de comandos de Rive deja que un agente de código arme la escena en texto. Armar piezas aprobadas es integrar; que el agente dibuje formas vectoriales no. Lo decide Wilmer antes de probar.]
6. **La libreta en «Ya pagué».** ¿Probamos H1 como imagen y la integramos solo si las 5 personas la reciben bien? *Recomendación:* sí; comparar la libreta con un objeto neutro y preguntar qué sienten; no llamarla «fiado» en pantalla. *Porque:* el fiado fue confianza entre vecinos y también «la solución más desesperada»; la libreta es del acreedor y tachar la línea es cosa del pulpero; en inglés, «ledger» cambia el sentido.
7. **Fotos con derechos en los prompts.** C2 adjunta una foto de La Nación; P1 a P3 adjuntan las tuyas. *Recomendación:* no adjuntar fotos de prensa (decir «la rueda de Sarchí» en palabras); de las tuyas, decime de dónde son y se consulta al abogado antes de usarlas para redes. *Porque:* riesgo de obra derivada [I]; el escéptico no concluye y lo deja como pregunta al abogado.
8. **La mirada regional.** ¿Pedimos «cerros» sin nombre en la bienvenida y un hito de otra región (casa de madera sobre pilotes, bicicleta, cancha de fútbol)? *Recomendación:* sí. *Porque:* Puntarenas, Limón y Guanacaste son el 27 % del país, «verano e invierno» no vale en el Caribe, y el moodboard trae afiches de Limón, del Caribe y de Guanacaste que no se usaron.
9. **Español o inglés en los prompts.** ¿Hacemos la comparación con H1? *Recomendación:* sí; es barata. *Porque:* el repo tiene tres archivos de prompts en inglés que funcionaron y un solo precedente en español, sin prueba; es el único experimento que dice si el idioma importa.
