# Dirección de arte tica para Homecoming: moodboard, personaje de marca y pack de prompts

Fecha de las notas: 2026-10-07. Quien lee: el redactor del informe. Otros investigadores cubren los patrones de bienvenida, la evidencia sobre compañeros y las pantallas; estas notas cubren solo la dirección de arte.

**Cómo leer las marcas.** [V] = abrí la fuente con WebFetch (que la resume con un modelo chico; no leí el HTML crudo, salvo metadatos de fecha y crédito) o miré yo mismo la imagen o el código del repo. [I] = lo infiero de lo anterior. [NV] = no lo pude verificar (la página está bloqueada o solo vi el resumen del buscador).

**Lo que no se comprobó.** Ningún prompt de este documento se probó en ChatGPT: [NV] en el lugar real de uso. No vi las dos fotos de chanchitos que mandó Wilmer (no están en el repo). Las páginas oficiales (UNESCO, Ministerio de Cultura, Museo de Arte Costarricense, MADC, Behance, Instagram, Wikimedia) están bloqueadas: ver «Hosts bloqueados».

**Aviso posterior de Wilmer (mismo día):** «esto se va a volver un app nativo entonces no pensemos solo en web app». Cambia dos cosas: el peso del archivo único deja de mandar (aunque conviene que cada escena siga liviana) y las animaciones pueden hacerse con Lottie o Rive. Por eso agregué la sección 7 (qué capas hacen falta, con pesos medidos) y una línea «Capas para animar» en cada prompt, más un prompt de piezas sueltas del tarrito (T0) y un bloque de capas. Las cifras de «≤ 960 px» de las secciones 2 y 3 y de los prompts son para la versión web; en nativo ver la sección 7.

**Evaluación rápida de las fuentes.**
- La Nación (diario grande): sirve para hechos, fechas y créditos; las fotos son © del medio. Fuente principal.
- Teletica (noticiero): hechos básicos, buenas notas de oficios y tradiciones; sus imágenes están en un host bloqueado.
- Delfino.cr (medio digital que reproduce comunicados de instituciones): sirve para fechas y nombres; poca profundidad; el buscador lo rotula «Referencia del BCCR», no hagas caso.
- El Financiero (semanario de negocios): confiable en lo suyo.
- Wikipedia (terciaria): solo para orientar; la dejé donde no hubo mejor.
- Cuaderno de OpenAI (el repositorio de ejemplos de OpenAI, abierto en `raw.githubusercontent.com`): documentación del fabricante, fechada «a abril de 2026». No sé qué modelo usa hoy el ChatGPT de Wilmer [NV].
- Documentación de Rive (repositorio `rive-app/rive-docs`) y especificación de Lottie (`lottie/lottie-spec`), también por `raw.githubusercontent.com`: documentación de los propios fabricantes, fuente primaria; las páginas web de ambos están bloqueadas.

---

## 1. Base visual tica: ilustradores, estudios, campañas y motivos de hoy

### Takeaway
Lo que los ticos reconocen hoy como «de aquí» son objetos y costumbres de barrio (rejas, zinc, pulpería con su libreta de fiado, aguacero de la tarde, direcciones por referencias, faroles del 14 de setiembre), no fauna. Una ilustradora tica lo dijo así: estaba «cansada de dibujar monos y mariposas para representar a nuestro país». La casa aprobada de Homecoming ya está en ese camino.

### Cited Findings

**Ilustradores, estudios y colectivos**
- [V] Priscilla Aguirre y Wálter Calienno fundaron Holalola hacia 2013; ilustran ciudades y provincias, «cansada de dibujar monos y mariposas», con el lema «Felizmente ilustrado en Costa Rica»; tienda en Los Yoses — [La Nación, 2014-11-29](https://www.nacion.com/revista-perfil/vida/holalola-ilustrado-en-costa-rica-felizmente/AI3DXO3NPRBLRMLO4JNJYXLLJA/story/). Calidad de la fuente: alta (cita directa).
- [V] En la exposición «Ópera Print» (2015) su estilo se describe como detallado y colorido, escenas de «lo que se vive al llegar» al Teatro Nacional (niños y palomas, filas de boletería) — [La Nación, 2015-09-30](https://www.nacion.com/viva/cultura/exposicion-de-estampados-inspirados-en-el-teatro-nacional-lo-tinen-de-color/DMDYYRTFW5HNNE34INYAND5BAM/story/).
- [V] Miré las imágenes: los pósteres de Holalola (Cartago, Heredia, Limón, San José) son línea negra fina con un solo color de acento; el bus amarillo de Heredia, los taxis rojos de San José y el pick-up de Cartago son los «personajes» de cada ciudad (`f5-holalola-posters-ciudades.jpg`).
- [V] 123Queso (Bárbara Roverssi) usa arquitectura art déco (Hospital Calderón Guardia, Botica Solera, Estación al Pacífico) y los mosaicos del piso de la estación; Holalola y otros se alejan a propósito de los souvenirs de ranas, tucanes, mariposas morfo y volcán Arenal — [La Nación, 2015-09-15](https://www.nacion.com/el-pais/patrimonio/productos-de-diseno-exploran-la-costa-rica-cotidiana/NBJZ2DNPXJHOXKCWIFVZREZHIQ/story/).
- [V] Cuatro ilustradores ticos (2019): Vicky Ramos (editorial; Premio Nacional Aquileo J. Echeverría de Dibujo 1997; más de 80 textos), María José Da Luz (personajes juguetones, formas curvas, paletas atrevidas), Leonor Parra («Fauna y flora ilustrada de Costa Rica») y Esteban López (Sipidipi, libros emergentes) — [La Nación Áncora, 2019-05-25](https://www.nacion.com/ancora/que-es-ser-un-ilustrador-estos-son-cuatro-ticos/UIE7XFBVNVDBBHB5LNFWBFSJH4/story/). Miré el collage: dos de las cuatro obras llevan tucán o perezoso, es decir, la fauna sigue siendo un género fuerte del oficio local (`f5-ilustradores-cuatro-ticos.jpg`). No sé qué obra es de quién [NV].
- [V] Edo Brenes (1985): ilustrador, escritor y animador; «Puerto Langosta» (2019), «Memorias de Limón» (2021), «Aparthotel Deluxe» (2024), «Turistas en La Habana» (2025); exposición en el Museo de Arte Costarricense del 9 de octubre al 30 de noviembre de 2025 — [Delfino, 2025-10-07](https://delfino.cr/2025/10/edo-brenes-llega-al-museo-de-arte-costarricense-con-turistas-en-la-habana-una-mirada-ilustrada-a-la-vida-cotidiana). Homenaje en la Fiesta de la Lectura 2026 (12 de setiembre) y sello propio Pulpo Press — [Delfino, 2026-09-11](https://delfino.cr/2026/09/fiesta-de-la-lectura-2026-inicia-con-homenaje-a-edo-brenes-y-nuevos-libros-para-las-bibliotecas-publicas). Su dibujo no lo pude ver [NV].
- [V] Día Nacional de la Historieta (1 de setiembre; decreto 44686-C, octubre de 2024) con el MCJ, el MADC, el Archivo Nacional y el SINABI; la muestra «Viñetas desde adentro» reúne a Quel, Gomaloca, Chabela Sancocho, Condimiento Sabroso y Ocho Doodles — [Delfino, 2026-09-01](https://delfino.cr/2026/09/costa-rica-celebra-el-dia-nacional-de-la-historieta-con-actividades-durante-septiembre). No encontré portafolios abiertos de ellos [NV].
- [V] Ilustración de píxeles de Carlos Zhou (Colorblind Pixel) y diseño de la editorial Pupila en «Costa Rica Curiosa» (2025) — [Delfino, 2025-12-19](https://delfino.cr/2025/12/libro-costa-rica-curiosa-recopila-100-historias-insolitas-que-retratan-la-identidad-nacional).
- [V] Hugo Díaz, caricaturista (1930–2001 según el resumen del buscador [NV]): miré una caricatura grupal de 1946 en tinta china, línea gruesa y rellenos planos (`f5-hugo-diaz-caricatura-1946.jpg`); la nota es de [La Nación Áncora, 2025-11-04](https://www.nacion.com/ancora/hugo-diaz-fue-cronista-de-la-costa-rica-del-siglo/HBQSBLKWI5EE5EBDVGBH6GEE3U/story/) (solo titular y pie de foto).
- [I] Priscilla Aguirre ilustró las etiquetas «Rica Inspiración» de Salsa Lizano, premiadas con bronce en los Latin American Design Awards: lo vi solo en resúmenes del buscador de [Revista Estrategia y Negocios](https://www.revistaeyn.com/empresasymanagement/etiquetas-de-salsa-lizano-ganan-bronce-en-premios-de-diseno-latinoamericano-DREN1289183) y de [La República](https://www.larepublica.net/noticia/artista-que-ilustro-botellas-de-lizano-representara-a-costa-rica-en-competencia-latina); las páginas completas no abrieron. Si se confirma, es la campaña de marca de consumo más visible con ilustración «tica» de barrio.
- [NV] Dan Mora (DC Comics) aparece como «ilustrador tico» en un titular de [La Nación](https://www.nacion.com/viva/entretenimiento/dan-mora-ilustrador-tico-que-trabaja-en-dc-comics/KWMVITYAP5DLXGPXBIWPZCHH6U/story/); no abrí la nota.

**Diseño y campañas recientes**
- [V] Costa Rica fue el primer país invitado en la historia del Abierto de Diseño CDMX (2 al 4 de octubre de 2026), con estudios y marcas como Autóctono, Pampa, Pez Cocinado, Sipidipi, Tomo 77, Pacto, Plinc y Silvestre; la nota resume el trabajo como «ligado al territorio, los materiales, las comunidades y la biodiversidad» — [La Nación](https://www.nacion.com/viva/costa-rica-destaca-como-el-primer-pais-invitado-de/JOYBSC3TZFDX5HWBB3QTGUG77U/story/). La nota escribe «Holoalola», casi seguro por Holalola [I].
- [V] Murales: «Carnaval Chepeño» de Luis Diego Fournier Soto (Tríclope), más de 200 m², pared sur del edificio Sion de la Asamblea Legislativa; mascaradas, monos, plantas, máscaras, hongos, armadillos, cas y pitangas; acrílico; parte del primer concurso de muralismo de la Municipalidad de San José — [Delfino, 2026-08-26](https://delfino.cr/2026/08/carnaval-chepeno-transforma-un-muro-de-san-jose-en-un-homenaje-a-la-identidad-y-biodiversidad-costarricense) y [La Nación, 2026-09-14](https://www.nacion.com/viva/carnaval-chepeno-nuevo-mural-de-mas-de-200-m-llena/4DHKTIJQDNBMDM2T3JU6YWKIQE/story/). Miré la foto: pared azul con personajes planos, contorno grueso y estrellitas (`f5-mural-carnaval-chepeno.jpg`).
- [V] Barrio La Luisa (Mata Redonda, San José), 2017: 120 fachadas y techos, 16.000 m², fachadas en azul, rojo y amarillo; techos en café, azul, color teja y blanco; «tejidos» que unen a los vecinos; Pausa Urbana, artista Carlos Fernández; hubo una mascarada en la inauguración — [La Nación, 2017-01-28](https://www.nacion.com/el-mundo/interes-humano/vecinos-convierten-su-barrio-en-el-mural-mas-grande-de-costa-rica/BHXGPTLE2NB4XPY7VUZFEGMPRA/story/). Miré las fotos: corredor con reja azul de arabescos, escalera de ladrillo, portón negro, zinc turquesa y azul, cables, un edificio alto al fondo (`f5-laluisa-*.jpg`). Es el retrato más fiel de «barrio tico de hoy» que encontré, y se parece mucho a la casa aprobada.
- [V] La exposición «Entre Fiado, Risas y Paredes de Colores»: 51 óleos de fachadas de pulperías, colectivo Pintal (Ricardo Jiménez Salazar); ha pasado por San José, Heredia, Puntarenas y Limón y sigue a Alajuela, Guanacaste y Cartago — [Delfino, 2026-09-09](https://delfino.cr/2026/09/exposicion-sobre-pulperias-costarricenses-avanza-en-su-gira-nacional).
- [V] Marca país «Esencial Costa Rica»: expertos criticaron el costo (650.000 dólares), que el proceso empezó en 2008 y que la palabra «esencial» necesita explicación — [El Financiero](https://www.elfinancierocr.com/economia-y-politica/expertos-en-marcas-critican-y-alaban-la-marca-pais-esencial-costa-rica/ZBLA67DYAJFJ3MHI7P3XIP3JBE/story/). No dice nada de animales ni de imágenes.
- [NV] Crítica académica a la «excepcionalidad verde» y al «pura vida» como imagen única (revistas de la UCR): solo resúmenes del buscador ([ejemplo](https://revistas.ucr.ac.cr/index.php/ciep/article/view/958)); la página está bloqueada.

**Motivos cotidianos, con su fuente**
- Casa. [V] En 1950 el 71 % de las casas tenía techo de zinc y el 25 % teja; paredes de madera en el 69 % — [La Nación, 2011](https://www.nacion.com/archivo/las-casas-de-teja-y-bahareque-y-su-estela-de-nostalgia/E6FVVDTJLNCOBICW7WSFG5U3XU/story/). [V] La casa colonial tenía «corredores de caedizo» — [Wikipedia, Arquitectura de Costa Rica](https://es.wikipedia.org/wiki/Arquitectura_de_Costa_Rica). [V] Portones, alambre de navaja y cámaras cambiaron las fachadas; un robo en casa cada 20 minutos — [Teletica, 2023-05-12](https://www.teletica.com/amp/calle-7/casas-y-comercios-cambian-su-fachada-por-la-inseguridad_334707). [V] Las casas de madera de Limón van sobre pilotes, con corredores amplios y techos inclinados — [Teletica, 2025-11-25](https://www.teletica.com/amp/65-aniversario/casas-victorianas-en-limon-la-belleza-silenciosa-que-aun-resiste-el-olvido_397695).
- Pulpería. [V] La libreta de fiado es «un cuaderno en el que el pulpero anota los abarrotes que su cliente se lleva a crédito»; hay 2.224 pulperías (censo Fundes 2018) dentro de unos 9.600 comercios de barrio; abren de 5:30 a. m. a 9 p. m.; mucha gente «compra al día» — [La Nación, 2019-05-12](https://www.nacion.com/el-pais/servicios/2200-pulperias-sobreviven-manteniendo-atencion/7LI7EX4WJVA5LLLZGNJALSFT4M/story/). [V] El fiado se describe como «uno de los actos de fe y solidaridad» entre el pulpero y su clientela — [La Nación, 2019-05-16](https://www.nacion.com/opinion/columnistas/buenos-dias-la-pulperia-de-chus/5XGJV4O3HFELLE7NMIUPHP7V4E/story/). Miré la foto: pulpera con la libreta en la mano, estantes llenos de cosas chicas y una vitrina de golosinas (`f5-pulperia-libreta-fiado.jpg`).
- Direcciones. [V] No hay nombres de calle: se usa un punto de referencia conocido, una distancia y un rumbo («700 metros al oeste de…»), y la descripción visual (color de la casa, un árbol) — [La Nación, 2025-10-02](https://www.nacion.com/viva/periodista-de-argentina-expone-el-enigma-de-las/7UZ7CNFW3JCOHANZJAIF7MFKRY/story/). Que 100 metros sea «una cuadra» es [I]: lo sabe cualquier tico, pero no encontré la fuente.
- Lluvia. [V] «Verano» es la época seca (diciembre a abril) e «invierno» la lluviosa (mayo a noviembre); en el Valle Central la mañana suele ser clara y la lluvia llega por la tarde; el «veranillo de San Juan» a fines de junio dura unos 5 o 6 días — [Wikipedia, Clima de Costa Rica](https://es.wikipedia.org/wiki/Clima_de_Costa_Rica). [I] El «aguacero de los cafetaleros» (cerca del 19 de marzo): vi solo resúmenes del buscador y el titular de [La Nación, 2013](https://www.nacion.com/sucesos/aguacero-de-los-cafetaleros-sorprende-a-los-josefinos/COBDIXNHDRAX7LWYYP776ETL4A/story/). Miré la foto de un aguacero vespertino en San José: sombrillas de colores, calle mojada, luces rojas (`f5-lluvia-san-jose-sombrillas.jpg`).
- Hora de luz. [V] El atardecer cae cerca de las 5:30 p. m. en diciembre y cerca de las 6 p. m. en junio — [Teletica, 2023-06-21](https://www.teletica.com/curiosidades/por-que-hoy-en-costa-rica-sera-el-dia-con-mas-horas-sol-del-ano_337303).
- Faroles. [V] El 14 de setiembre a las 6 p. m.; desfile organizado desde 1953; los faroles eran «casas sencillas y carretas típicas iluminadas con velitas» y hoy hay superhéroes de cartón reciclado — [Teletica, 2025-09-12](https://www.teletica.com/masqn/del-carton-al-reciclaje-asi-evolucionan-los-faroles-que-iluminan-la-independencia-en-costa-rica_392106).
- Romería. [V] «Caminando lento se llega lejos» titula el fotorreportaje del 1 de agosto de 2026 sobre la caminata a Cartago: gorras y sombreros como «uniforme extraoficial», sol y lluvia, gente de todas las edades en la calle — [La Nación](https://www.nacion.com/revista-dominical/caminando-lento-se-llega-lejos-imagenes-de-la/I7QXUGAI45CG3LMRW42DPPO3HI/story/). Es un tema religioso: lo uso solo como resonancia de «ir a casa a tu ritmo», no como imagen.
- Navidad. [V] Luces de colores, árbol, portal, corona de adviento, pastoras (flor de Pascua), villancicos y tamaleadas — [La Nación, 2013-12-15](https://www.nacion.com/revista-dominical/senales-de-que-llego-navidad/5EIOWDW655BSHF36Z3QLD6JNOE/story/).
- Carreta. [V] La carreta pintada es uno de los símbolos más conocidos; se asocia con «humildad, paciencia, sacrificio y constancia» — [Wikipedia, Folclore de Costa Rica](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica). [V] Símbolo nacional del trabajo desde el 22 de marzo de 1988; los vaqueros pintaban ruedas desde 1903 y en 1915 ya se pintaba la rueda entera — [Wikipedia, Costa Rican oxcarts](https://en.wikipedia.org/wiki/Costa_Rican_oxcarts). [V] Una rueda de un metro puede llevar hasta 15 horas de pintura; los artesanos dicen que falta relevo y que la pandemia golpeó porque viven del turismo — [Teletica, 2022-03-19](https://www.teletica.com/cultura/dia-del-artesano-hay-que-luchar-con-unas-y-dientes-para-que-esta-tradicion-no-muera_307507). [V] En 2024 una comisión legislativa aprobó declarar patrimonio la pintura estilo Sarchí y el colocho — [Delfino, 2024-09](https://delfino.cr/2024/09/congreso-declara-la-pintura-y-el-colocho-tipico-sarchiseno-como-patrimonio-cultural-inmaterial-costarricense). Fechas de la UNESCO: [V] proclamación el 25 de noviembre de 2005 según [La Nación, 2005](https://www.nacion.com/archivo/desfile-de-boyeros-y-carretas-brillo-tras-declaratoria-de-unesco/I2ENUPO47JGVTFD5TXEQ73QSDM/story/) y [Delfino, 2025](https://delfino.cr/2025/11/sarchi-celebrara-este-fin-de-semana-20-anos-del-boyeo-y-la-carreta-como-patrimonio-de-la-humanidad), contra 24 de noviembre en Wikipedia (inglés); y [Delfino, 2024](https://delfino.cr/2024/09/congreso-declara-la-pintura-y-el-colocho-tipico-sarchiseno-como-patrimonio-cultural-inmaterial-costarricense) dice «2018», que es casi seguro un error [I]. Inscripción en la Lista Representativa en 2008: [NV], solo por el resumen del buscador de la página de la UNESCO, que está bloqueada.
- Café. [V] Es «uno de los motivos más representados en las artes, las artesanías, el folclor y la cultura popular»; la imagen idealizada del Valle Central son labriegos «afanados en la cogida de café» — [Wikipedia, Folclore](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica) (la misma página advierte que es una imagen «idealizada y estereotipada»).
- Mascarada. [V] Máscaras y gigantes sobre armazón de hierro con trajes de colores, herederas de los «gigantes y cabezudos» — [Wikipedia, Folclore](https://es.wikipedia.org/wiki/Folclore_de_Costa_Rica).
- Paradas de bus. [V] En 2009 no había reglamento que exigiera bancas, techo ni mapas, y las aceras angostas hacían chocar a los pasajeros — [La Nación, 2009-08-03](https://www.nacion.com/el-pais/pasajeros-enfrentan-peligro-y-suciedad-en-paradas-de-bus/GSCIX7LTDBFQVDJMIQVCMINYHA/story/) (nota vieja). [V] En abril de 2026 la Asamblea aprobó una ley para hacer las paradas «más seguras, accesibles y dignas» y el Ejecutivo la vetó — [Delfino, 2026-09-07](https://delfino.cr/2026/09/de-pasos-de-fauna-paradas-de-transporte-publico-y-la-oportunidad-de-repensar-nuestras-carreteras). [I] Una parada con techo y banca, dibujada bonita, es un deseo y no un recuerdo.
- Camino de lastre. [V] Miré una foto de un camino de lastre agrietado entre setos (`f5-camino-lastre.jpg`, nota de 2006 de La Nación sobre vecinos de El Pizote de La Unión que piden repararlo). Estadísticas de la red vial cantonal: [NV].

### Tabla: qué entra al arte y qué no

| Motivo | ¿Suena a hoy? | Evidencia | Cómo entra en la paleta de 6 colores | Riesgo |
|---|---|---|---|---|
| Reja con arabescos, portón, corredor | Sí | [V] fotos de La Luisa, Teletica 2023 | ya está en la casa aprobada | ninguno |
| Zinc (turquesa, azul, a veces pintado) | Sí | [V] fotos, La Nación 2011 | índigo (ya) | el zinc real es más verde; es una decisión de paleta |
| Libreta de fiado y pulpería | Sí | [V] La Nación 2019 | libreta con renglones sin letras | fiado puede leerse como vergüenza; la fuente lo cuenta como confianza |
| Aguacero de la tarde, paraguas, charcos | Sí | [V] Wikipedia clima, foto | rayitas índigo, charcos celeste | ninguno |
| Dirección por referencias (hitos) | Sí | [V] La Nación 2025 | árbol, parada, pulpería como hitos | ninguno |
| Faroles del 14 de setiembre | Sí, de temporada | [V] Teletica 2025 | farol de cartón en durazno y albaricoque | solo una semana al año |
| Carreta pintada | Es patrimonio, pero es postal | [V] Wikipedia, Teletica 2022 | rueda en 6 colores | souvenir; el relevo artesanal viene del turismo |
| Chorreador, café | Sí | [V] Wikipedia | ya hay prompt (`plan-v753`) | idealización del Valle Central |
| Tucán, perezoso, rana, mariposa, volcán | Para turistas | [V] La Nación 2014 y 2015 | no | cliché; ver nota del perezoso en la sección 6 |
| «Pura vida» escrito | Para turistas | [NV] solo académico | no (y «sin texto») | cliché |
| Buses, taxis | Sí, vistos desde afuera | [V] pósteres Holalola | silueta simple | marcas y rutas reales: no copiar |

### Inferences
- [I] El estilo aprobado (línea tinta uniforme, plano, 3/4, índigo grande) calza con lo que hacen hoy Holalola (línea fina más un color) y los murales de La Luisa y Tríclope (plano, colorido, contorno claro). No hace falta cambiar de estilo para sonar tico: hace falta elegir bien los objetos.
- [I] La casa aprobada ya tiene lo que las fotos de La Luisa muestran: zinc azul, reja con arabescos, corredor con columnas, acera, azulejo en la entrada. La paleta tiene un solo azul (índigo) y ningún verde: el zinc turquesa de las fotos queda traducido a índigo y celeste.
- [I] La libreta de fiado es el objeto más propio para una app de deudas: es la deuda de barrio por excelencia y la fuente la presenta como confianza, no como culpa. Encaja con el tono «sin juicios».

### Gaps
- No pude abrir UNESCO, MCJ, MAC, MADC, Museos del Banco Central, Behance, Instagram ni Wikimedia: no hay portafolios ni textos oficiales de primera mano.
- No vi el dibujo de Edo Brenes ni de los autores de «Viñetas desde adentro».
- No hay estudio de cómo reciben los ticos la ilustración «tica» (qué les parece auténtico). Es una pregunta para las pruebas con 5 personas.
- No encontré fuente para «mojones» ni para «100 metros = una cuadra».
- Las fotos de buses y paradas que conseguí son pocas; el bus es un recorte de una foto de un edificio.

---

## 2. Más arte para la bienvenida, sin perder la casa: tres escenas

### Takeaway
La recomendación es la escena 1: la misma casa, igual de grande, dentro de su calle al atardecer, con cerros del Valle Central, poste, un bus y una pulpería chiquitos al fondo, en formato vertical. Es lo que menos arriesga, reutiliza las tres piezas animadas que ya existen y suma dos o tres nuevas.

### Cited Findings (hechos del repo y de la documentación)
- [V] La bienvenida de hoy: casa arriba, titular «Tu ritmo. Tu plan.», dos botones; Wilmer pidió ver la casa más grande y siente que «le falta más arte» (`l-bienvenida-1.jpg`, `l-bienvenida-2.jpg`, encargo).
- [V] La casa se mueve con piezas recortadas de la casa aprobada (mecedora, arbusto, agave) y un fondo «sin piezas» que generó Wilmer; las piezas se aíslan por diferencia de píxeles contra ese fondo — `herramientas/casa_v740.py`.
- [V] La noche se calcula leyendo cada píxel como mezcla de dos colores de la paleta y cambiándolo por su color de noche (tinta pasa a crema, índigo a #2D52B6, celeste a #31405E, etc.) — `herramientas/noche_nueva.py`. Consecuencia: **todo arte de día tiene que usar solo los seis colores**; un verde o un gris se convierte mal.
- [V] Peso medido en `app/index.html` (sin imprimir el contenido; en caracteres base64, por variante día y noche): `house` 155 KB cada una; `houseBase` 140 KB; una pieza típica de v7.32 entre 85 y 111 KB (día); las piezas de la casa 11 a 17 KB cada una; la tapa del tarrito 12 KB. En binario es cerca de tres cuartos de eso. La página pesa unos 5,3 MB (CLAUDE.md).
- [V] Para ≤ 960 px: OpenAI pide un mínimo de 655.360 píxeles totales y lados múltiplos de 16 (gpt-image-2); 960×720 son 691.200, entra — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb). Para 960×540 (16:9) no entra: habría que pedirlo más grande y reducir.
- [V] Atardecer a las 5:30 p. m. en diciembre y a las 6 p. m. en junio (Teletica 2023): la «hora dorada» tica es temprano, justo cuando la gente vuelve.

### Inferences (las tres escenas)

**Escena 1. «La casa y su calle a la hora de llegar» (recomendada)**
- Qué es: vertical 4:5. La casa igual de grande (88 % del ancho), cerros del Valle Central detrás, sol bajo albaricoque, calle de asfalto celeste con línea discontinua, poste con cables, un bus de ruta y una pulpería de esquina chiquitos al fondo.
- Día y noche: de día, cielo durazno y papel con sol bajo; de noche, luna, estrellas, ventanas albaricoque y farol encendido. La noche se hace en dos pasos, igual que la ventana con luna: primero el código convierte el día, luego ChatGPT cambia solo sol por luna y enciende luces (precedente: `prompt-ventana-luna.md`).
- Piezas que se mueven: las tres que ya existen (mecedora, arbusto, agave) más el bus que cruza el fondo y el farol que se enciende de noche [I]. Cada pieza nueva ronda 10 a 20 KB.
- Peso para la web [I] (en nativo ver la sección 7): una imagen de 960×1200 tiene casi la misma cantidad de píxeles que la casa actual (1200×900), así que se espera algo parecido a `house` (155 KB base64 por variante), con más elementos quizás 190 a 200 KB; día más noche, cerca de 0,4 MB base64.
- Pros: la casa no cambia; sube la sensación de lugar; se entiende solo, sin texto. Contras: más elementos en 390 px de ancho; si se hace chico, se pierde lo que le gustó a Wilmer; hay que decidir si cabe el formato vertical con los botones.

**Escena 2. «La casa en las épocas de los ticos»**
- Qué es: la misma casa y la misma cámara, con una capa de clima y una o dos piezas por época: verano (seca, diciembre a abril), invierno (aguacero de la tarde, mayo a noviembre), Navidad (luces en el borde del techo, pastoras en la maceta) y 14 de setiembre (farol de cartón en forma de casita colgado de la baranda).
- Cómo se elige: por la fecha del teléfono, no por el avance del plan; así no promete nada falso [I].
- Peso [I]: la casa base no cambia; cada época es una capa de unos 25 a 40 KB base64.
- Pros: da un motivo para volver a mirar; usa costumbres con fuente [V]. Contras: son varias imágenes por aprobar y por llevar a noche; la Navidad tiene portal y figuras religiosas: lo dejé fuera a propósito (decisión de Wilmer); y un cambio de estación no es una función del producto.

**Escena 3. «El barrio que crece»**
- Qué es: la casa más árbol, parada de bus, pulpería y poste con luces, que aparecen de a uno.
- Dónde calza: mejor en Progreso o en el camino (sección 3) que en la bienvenida, porque en la primera apertura todavía no hay avance que contar. En la bienvenida puede quedar como la promesa «tu casa sola, el barrio llega».
- Cómo se hace: igual que la casa v7.40: una imagen del barrio completo y otra «sin piezas» que Wilmer genera, y el código aísla cada pieza por diferencia [V] (`casa_v740.py`).
- Pros: un mundo único para toda la app; las piezas se reusan en el camino. Contras: mucho trabajo de recorte; ChatGPT casi siempre redibuja toda la imagen al editar [V] (`arte-v729.md`), así que la diferencia saldrá sucia hasta que alguna toma calce.

### Gaps
- No sé si la bienvenida aguanta una imagen vertical: pide una maqueta a 390, 360 y 320 px (regla de CLAUDE.md).
- El tamaño real de descarga con v7.57 en 4G no está medido.
- No hay fuente de cuántos ticos ven el cielo de Valle Central «dorado»: es una decisión de ambiente, no un dato.

---

## 3. El arte del camino: tres conceptos ticos para «Cuánto del camino llevás»

### Takeaway
El mejor para el nombre «Homecoming» es el concepto 1, un camino de lastre que llega a la casa de la bienvenida, con hitos como los de una dirección tica (la parada, la pulpería, un árbol, el poste). Lo vuelve un solo mundo con la bienvenida y deja al tarrito como marcador.

### Cited Findings
- [V] Hoy esa hoja usa una lámpara sobre una figura con hoodie en un puf (`lamp-day.png`, se ve en `inventario-v757-*.jpg` y en `i-progreso-390-dia.jpg`: en Progreso el tarrito muestra «Cuánto del camino llevás 3 %» como enlace).
- [V] Los hitos como idea: las direcciones ticas se dan por puntos de referencia, distancia y rumbo (La Nación 2025).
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

**Una cuarta idea, descartada por ahora:** la caminata a Cartago (La Nación 2026) encaja con «a tu ritmo» pero es una peregrinación religiosa. Se usa solo como idea, nunca como imagen.

**Recomendación [I].** Concepto 1. Del 3 se reusa la parada como primer hito. De la carreta se usa el diseño de la rueda como sticker aparte, no como camino. El «mojón» de Wilmer no lo pude verificar: sirve la palabra «hito» o «punto de referencia».

### Gaps
- No hay prueba con personas de cuál de los tres «promete más» (la queja de Wilmer sobre el hoodie).
- No sé cómo se ve el marcador a 96×72: depende del tamaño final de la hoja.

---

## 4. El tarrito como compañero: poses y expresiones

### Takeaway
Lo que se puede pedir al modelo es solo la cara: el tarrito no tiene brazos ni cejas, y la tapa ya salta por código (en nativo la moverá la animación). Con boca, lentes y una moneda o un paraguas alcanzan seis expresiones y tres escenas.

### Cited Findings
- [V] Miré el tarrito aprobado: frasco de vidrio celeste con reflejo blanco a la izquierda, tapa índigo con perilla y ranura, lentes ovalados oscuros con puente fino, nariz en forma de C, sonrisa chica, sombra elíptica albaricoque; sin cejas, brazos ni ojos visibles (`jar-empty-day.png`, `jar-full-day.png`, `nivel-34-day.png`).
- [V] Siete niveles de monedas que se alinean con el vacío; la tapa es la misma para todos y salta por código; de noche el contorno, la nariz y la boca sobre el vidrio pasan a crema, los lentes quedan oscuros con borde crema fino y lo de adentro de las monedas queda como de día — `herramientas/tarrito_niveles.py`.
- [V] «Edita: cambiá solo X y mantené todo lo demás; repetí la lista de lo que no cambia en cada intento» y «referí cada imagen por número y por función»; para personajes, un «ancla» y luego «mismo personaje, no lo rediseñes» — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb).
- [V] En ediciones, hay que pedir de nuevo el fondo transparente, porque si no el modelo mete uno; JPEG no tiene transparencia (misma fuente).

### Inferences
- [I] Los lentes tapan los ojos: el tarrito comunica con boca, inclinación de lentes y accesorios. Eso lo hace distinto, pero también más limitado que un personaje de ojos grandes.
- [I] Seis caras bastan: reposo, contento, tranquilo (lentes un poco abajo, boca recta; es la cara de «seguimos», sin tristeza ni culpa), sorpresa linda (lentes arriba con dos puntitos como ojos; ojo: es el único caso que inventa ojos), dormido (lunita) y pensando (moneda flotando).
- [I] Escenas con accesorio: recibe una moneda (la acción más repetida de la app), celebra un nivel (chispas), bajo el aguacero (paraguas índigo) y frente a la casa (arte para redes, sin texto).
- [I] Para animar en nativo conviene no pedir seis tarritos completos sino piezas sueltas: el vidrio, el reflejo, la tapa, los lentes, la nariz, varias bocas, las monedas y la sombra (prompt T0 y sección 7). Con las piezas, una cara nueva es solo una boca nueva (unos pocos KB), y los lentes pueden resbalar sin redibujar nada.
- [I] Riesgo de tono: en una app de deudas, un tarrito triste castiga. La cara «tranquilo» es la de un respiro, no la de un fracaso. Otros investigadores cubren la evidencia de compañeros; yo solo fijo la regla de arte.

### Gaps
- No probé si ChatGPT mantiene el frasco idéntico en 6 caras a la vez; si no, se pide cada cara sola.
- No sé cómo se ven los lentes de noche con las caras nuevas (hay que revisar con la regla de borde crema fino).

---

## 5. Personaje de marca: tarrito o chanchito tico

**Pedido de Wilmer** (mensaje de la coordinación): usar el tarrito en redes y en animaciones chicas, no que todo gire alrededor de él, y que sirva como «loguito»; si no, pensar en «los chanchitos multicolores ticos». Describió los chanchitos de barro como pintados de amarillo con rojo y verde. No vi sus fotos.

### Takeaway
Para loguito y animación, el tarrito gana en todo lo que depende de la paleta y de lo ya construido; el chanchito tico gana en memoria cultural, pero es más difícil de hacer propio y se choca con la paleta. Recomiendo: tarrito como personaje principal, chanchito tico como sello secundario para momentos tradicionales, y probar el chanchito en silueta antes de decidir.

### Cited Findings (de dónde viene el chanchito de barro)
- [V] En Costa Rica el chanchito se vuelve ícono del ahorro en la segunda mitad del siglo XX, sobre todo después de 1950 (Manuel Chacón, curador de numismática); antes se ahorraba en botijas (vasijas de barro con tapa de cuero, enterradas) y también en libros huecos que repartían los bancos; José Antonio Madrigal Chaves (76 años, Santa Ana) lleva 60 años haciéndolos en torno — [La Nación, 2023-02-05](https://www.nacion.com/revista-dominical/como-han-guardado-los-ticos-su-platita-historia-de/L7RSXE7EP5B7RIGVJVUDQA24RA/story/).
- [V] En Alajuelita, el taller La Estrella del Sur (Miguel Ortega, tercera generación; su hijo Israel moldea y su hija Karen Paola pinta) hace hasta 500 piezas por semana en un horno de leña, en nueve tamaños numerados del 1 al 9 y precios de 1.000 a 14.000 colones — [Teletica, 2024-11-26](https://www.teletica.com/masqn/los-chanchitos-de-barro-de-la-estrella-del-sur-40-anos-de-tradicion-artesanal-en-alajuelita_371879). Otra nota habla de Jorge Ortega y Ana Chavarría (más de medio siglo, Artesanía Dayani) — [Teletica, 2025-09-01](https://www.teletica.com/masqn/como-un-simple-chancho-de-barro-se-convirtio-en-simbolo-de-ahorro-y-prosperidad_391584). Son talleres distintos o la misma familia; las notas no lo aclaran [NV].
- [V] **Color:** hoy predomina el amarillo; antes era el color natural del barro; el cambio fue para «llamar más la atención de los compradores» (misma nota de 2025). Esta nota no menciona rojo ni verde: eso es de las fotos de Wilmer, [NV] en fuentes.
- [V] Alajuelita tiene la alfarería en su escudo (1976): en la calle Cambronero, «La Alfarera», había unas diez fábricas — [Wikipedia, Cantón de Alajuelita](https://es.wikipedia.org/wiki/Cant%C3%B3n_de_Alajuelita).
- [V] Anécdotas (La Nación, 2009): comprado en el mercado de Puntarenas en 1970; se sacaban las monedas con un alambrito «para no dañarlo»; hermanas que robaban monedas con un gancho de pelo — [La Nación, 2009-10-18](https://www.nacion.com/archivo/yo-me-acuerdo-anecdotas-de-aquel-chanchito-de-barro/HARIPUNMI5FJ3ALN2ASIA26MNM/story/). [I] Sugieren que lo normal era romperlo para sacar la plata.
- [V] El origen del cerdito: Teletica y La Nación repiten la historia del «pygg» (arcilla) confundido con «pig»; Wikipedia dice «probablemente» y que viene de un juego de palabras; también cita el cerdo chino de la abundancia — [Wikipedia, Alcancía](https://es.wikipedia.org/wiki/Alcanc%C3%ADa_(recipiente)). Es una teoría, no un hecho [I].
- [V] Otra nota (2017) lo llama «el mejor método de ahorro que teníamos en Costa Rica durante los años 50 y 60» — [Teletica](https://www.teletica.com/test-1/alcancia-de-barro-el-metodo-de-ahorro-mas-antiguo-en-costa-rica_154721).
- [V] Competencia con cerdito: la app Puerquito usa un cerdo rosado con lentes redondos y saco negro en fondo oscuro (`f2-puerquito-chanchito.jpg`, la miré). El chanchito aprobado de Homecoming es un cerdito durazno sobre una cómoda índigo (`piggy-day.png`, la miré; la variante con perezoso en el cuadro es la de `4-nuevas-v732`).
- [NV] «Hay muchos cerditos en marcas de finanzas»: lo creo, pero solo comprobé uno.

### Comparación (juicio mío, [I] salvo donde diga lo contrario)

| Criterio | Tarrito con lentes | Chanchito tico |
|---|---|---|
| ¿Se reconoce? | Poco antes de conocerlo; dentro de la app ya tiene siete niveles y noche | Mucho para ticos adultos (recuerdo de infancia, [V] La Nación 2009). Un cerdito como alcancía se lee en cualquier país |
| ¿Es propio? | Alto: no vi otro frasco con lentes como marca de finanzas, pero no busqué a fondo [NV] | Medio-bajo como cerdito (hay uno con lentes en Puerquito [V]); alto solo si se vuelve «barro tico» reconocible |
| ¿Sirve para animar? | La tapa salta, las monedas caen, los lentes resbalan; el vidrio no se deforma, así que se anima por piezas | Cuerpo rígido de barro: se anima moviendo la pieza entera, moneda que entra, saltito, cola; la tradición lo vuelve un objeto, no un animalito blando |
| Paleta | Nativo: índigo, celeste, albaricoque | El amarillo, rojo y verde chocan con índigo y albaricoque. El color natural del barro [V] es durazno y albaricoque: ese sí calza |
| Deuda y no solo ahorro | El tarrito es el colchón de emergencia: lo que impide volver a endeudarse (así lo usa la app) | El chanchito es ahorro puro; «romperlo» para pagar es una imagen fuerte pero destructiva. La imagen tica de deuda es la libreta de fiado, no el cerdito |
| Riesgo de postal | Bajo | Alto: souvenir amarillo y rojo; los colores se vendieron para llamar la atención [V]; el rojo-amarillo-verde juntos pueden leerse como otros países [I] |
| Como loguito a 48 px | Silueta de frasco + tapa: simple y distinta | Silueta de cerdito: se confunde con otros cerditos |

### Inferences
- [I] El **barro natural** es la clave: lo que se pintaba antes del amarillo [V] cae en durazno y albaricoque. Una versión «en paleta» del chanchito tico no necesita inventar nada: usa el color de barro de antes y pinta flores en índigo y celeste.
- [I] No ponerle lentes: ese sería el tarrito y también Puerquito.
- [I] Dos personajes pueden convivir si cada uno tiene un trabajo: el tarrito es el compañero del día a día (progreso, ahorro); el chanchito tico aparece en momentos tradicionales (aguinaldo, Navidad, un sticker de logro) y en redes como guiño.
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
- [I] «Ya pagué» tiene un objeto propio: la libreta de fiado con una línea tachada (prompt H1). Es lo más tico de todo el pack y cuenta «ya quedó» sin vergüenza.
- [I] El perezoso del cuadro en el chanchito aprobado es un guiño ya aprobado; no lo extendería a más piezas (sección 1: es motivo de postal). La decisión es de Wilmer.

### Gaps
- No medí cuánto pesaría una hoja de 8 objetos ni sus recortes.
- Si Wilmer prefiere quitar el arte de alguna hoja, falta la comparación con otras apps (la hacen otros investigadores).

---

## 7. App nativa: peso, resolución y piezas separadas para animar con Lottie o Rive

### Takeaway
Con app nativa se cae el límite del archivo único de la web, pero conviene no gastarlo: una escena completa pesa 60 a 115 KB en WebP. Lo que sí cambia es que el arte tiene que llegar en **piezas sueltas, registradas y completas por detrás**, para poder moverlas; una imagen plana no sirve para animar.

### Cited Findings
- [V] Pedido de Wilmer: «esto se va a volver un app nativo entonces no pensemos solo en web app». La coordinación agrega: el arte puede ir dentro de la app instalada, y las animaciones del personaje y de la casa pueden hacerse con Lottie o Rive; hay que listar las capas necesarias.
- [V] **Pesos medidos** con Pillow en esta sesión, sobre arte aprobado (PNG original → WebP calidad 80 → PNG-8 de 64 colores; no revisé a ojo la calidad del PNG-8):

| Pieza aprobada | PNG original | a 960 px: WebP / PNG-8 | a 1440 px: WebP / PNG-8 |
|---|---|---|---|
| Casa (`house-fondo-day.png`) | 857 KB | 69 KB / 31 KB | 115 KB / 56 KB |
| Tarrito vacío (`jar-empty-day.png`) | 724 KB | 33 KB / 17 KB | 57 KB / 32 KB |
| Tendedero (`tendedero-day.png`) | 539 KB | 61 KB / 21 KB | 99 KB / 34 KB |
| Ventana (`window-day.png`) | 302 KB | 23 KB / 13 KB | 38 KB / 25 KB |

  El WebP sin pérdida de la casa a 960 px pesa 350 KB: con seis colores planos conviene el WebP con pérdida o el PNG-8, no el sin pérdida.
- [V] Rive: una malla deforma una imagen raster moviendo vértices; los huesos pueden mover una imagen entera (pieza rígida, sin deformarla) o deformar una imagen con malla; el contorno de la malla se traza con un umbral de alfa y «solo se renderiza el área dentro del contorno» — [Rive docs, Meshes](https://raw.githubusercontent.com/rive-app/rive-docs/main/editor/manipulating-shapes/meshes.mdx) y [Bones](https://raw.githubusercontent.com/rive-app/rive-docs/main/editor/manipulating-shapes/bones.mdx) (leídos en el repositorio de documentación; el sitio rive.app está bloqueado).
- [V] Lottie: la especificación tiene el activo «Image» y la capa «Image Layer», y dice que los formatos de imagen soportados dependen del reproductor, con JPEG, GIF, PNG y SVG como comunes — [lottie-spec, assets](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/assets.md) y [layers](https://raw.githubusercontent.com/lottie/lottie-spec/main/docs/specs/layers.md).
- [NV] Lottie con imágenes embebidas en base64 infla el JSON, y lottie-ios no soporta algunas funciones de After Effects (expresiones, 3D, etc.): solo resúmenes del buscador; `docs.lottiefiles.com` está bloqueado.
- [NV] Rive tiene runtime nativo para iOS y Android y máquinas de estado con entradas: solo resumen del buscador de [Rive Docs](https://rive.app/docs/editor/manipulating-shapes/meshes).
- [V] El arte de hoy ya se arma con piezas: la casa es un fondo «sin piezas» más tres piezas aisladas por diferencia de píxeles (`herramientas/casa_v740.py`); el tarrito tiene la tapa aparte y los niveles alineados por escala y corrimiento (`herramientas/tarrito_niveles.py`).
- [V] OpenAI: para ediciones, repetir lo que no cambia y pedir el fondo transparente otra vez; el PNG o WebP conserva el alfa y el JPEG no — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb).

### Inferences
- **Resolución [I].** Un iPhone muestra 390 pt con 3× = 1170 px de ancho. Conviene generar a 1448 (como hoy) y entregar entre 1170 y 1440 px de ancho. Los 960 px eran por el archivo único.
- **Peso [I].** Una escena completa ronda 60 a 115 KB (WebP). Un juego de 10 a 20 capas planas debería caber entre 150 y 400 KB por escena; no lo medí.
- **Lottie o Rive [I].** Rive calza mejor con el tarrito y el chanchito: cambiar de boca con entradas de la máquina de estados, tocar al personaje, y (si se quiere) una malla para un respiro suave. Lottie calza con escenas pasivas y en bucle: viento en la casa, bus que cruza, lluvia. Ninguna de las dos es obligatoria; la elección es de Wilmer y de quien programe. No probé ningún runtime.
- **Regla 8 [I].** Recortar, ordenar y mover capas que generó el modelo es integrar. Convertir el arte en vectores con un trazador automático, o dibujar piezas con código, sería otra cosa: que lo decida Wilmer antes.
- **Qué cambia en cada prompt [I]:** (1) piezas sueltas, cada una en su PNG; (2) todas registradas: mismo lienzo y misma posición, para que apiladas den la imagen completa; (3) cada pieza completa por detrás (el sol entero aunque los cerros lo tapen, el vidrio liso detrás de los lentes) y con un borde extra de unos 12 px donde se superpone; (4) sombras y reflejos en su propia capa; (5) las piezas rígidas se mueven enteras (mover, rotar, escalar, mostrar u ocultar), y lo orgánico (el chanchito) puede usar malla en Rive; (6) un solo juego de partes de cara en vez de seis tarritos completos.
- **Capas por personaje o escena [I]:**

| Qué | Capas mínimas | Cómo se mueve |
|---|---|---|
| Tarrito | vidrio, reflejo, tapa, lentes, nariz, 6 bocas, sombra, monedas (montón y una suelta de frente y de canto) | tapa salta; lentes resbalan o suben; la boca cambia; la moneda cae; el montón sube de nivel |
| Escena de la casa | cielo, sol entero, 2 nubes, cerros de atrás y de adelante, casa sin piezas, mecedora, arbusto, agave, calle, poste, cables, luz del farol, bus, pulpería | mecedora, arbusto y agave se mecen (ya existe); nubes y bus cruzan; el sol baja; el farol y las ventanas se encienden |
| Camino | cinta del camino (con su trayecto), 5 hitos sueltos, casa, cerros, cielo, nubes | el marcador (el tarrito) recorre el trayecto; los hitos pasados se «prenden» |
| Chanchito tico | cuerpo liso, pintura (flores y puntos), 2 orejas, ojos abiertos y cerrados, cola, moneda, sombra | saltito, orejas, ojos que se cierran al recibir la moneda |
| Hoja «Ya pagué» | libreta, raya tachada aparte, lápiz, 2 monedas | la raya se dibuja de izquierda a derecha |

- **La prueba que puede fallar [I].** Apilar todas las capas de una pieza y restarlas contra la imagen completa aprobada: si se ve a ojo una línea corrida o un hueco, esa capa se repite. Hay que verla fallar al menos una vez antes de confiar. ChatGPT casi siempre redibuja al editar [V] (`arte-v729.md`), así que el registro perfecto no está garantizado: el código alinea por escala y corrimiento [V], pero no corrige líneas redibujadas ni inventa lo que está escondido.
- **Noche [I].** Cada capa pasa por el mismo mapa de paleta que hoy (`noche_nueva.py`), una por una; las reglas del tarrito (contorno, nariz y boca en crema; lentes oscuros con borde crema fino) valen por capa. Ningún color fuera de los seis.

### Gaps
- No probé Lottie ni Rive con arte raster de este tipo; no sé cuánto pesa un `.riv` o un `.json` armado con estas capas.
- No sé si ChatGPT entrega 9 capas del tarrito que calcen entre sí; es lo primero que hay que probar (T0).
- No sé qué motor elegirá el equipo de la app nativa ni si habrá un diseñador de movimiento.
- Las páginas de Lottie y de Rive en la web están bloqueadas; cité la especificación y el repositorio de documentación.

---

## 8. Pack de prompts (en español)

Los prompts siguen el patrón de OpenAI: estructura fija (escena, sujeto, detalles, restricciones), cada imagen adjunta nombrada por número y función, «cambiá solo X y mantené todo lo demás» en las ediciones, repetir lo que no cambia en cada intento, pedir de nuevo el fondo transparente en cada edición, y cambios de a uno en las iteraciones — [OpenAI cookbook](https://raw.githubusercontent.com/openai/openai-cookbook/main/examples/multimodal/image-gen-models-prompting-guide.ipynb) [V]. Los prompts anteriores del repo estaban en inglés; el de la ventana con luna ya está en español: no sé si el español rinde igual [NV].

**Cómo usarlos.** (Si la pieza se va a animar en la app nativa, además de lo de abajo pedí las capas: pegá el BLOQUE DE CAPAS y leé la línea «Capas para animar» de cada prompt.) 1) Pegá el BLOQUE COMÚN. 2) Pegá el prompt de la pieza. 3) Adjuntá las imágenes que dice cada uno. 4) Mirá el resultado a 96×72 y contra la referencia. 5) Si la tinta o la casa cambió, repetí con la lista de «no cambia» arriba. El día se genera; la noche la hace el código (`noche_nueva.py`), salvo donde se dice.

### BLOQUE COMÚN (se pega primero, siempre)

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

---

## Hosts bloqueados

Registrados sin rodearlos. Lo que buscaba en cada uno:

| Host | Qué quería ahí |
|---|---|
| `ich.unesco.org` | la ficha de la tradición de la carreta y el boyeo (fechas, descripción, créditos de foto) |
| `commons.wikimedia.org`, `upload.wikimedia.org` | fotos con licencia libre de carretas, pulperías, casas de barrio y paradas |
| `www.mcj.go.cr`, `www.musarco.go.cr`, `www.madc.cr`, `www.museosdelbancocentral.org` | textos oficiales sobre ilustración, historieta y patrimonio |
| `www.behance.net`, `www.instagram.com`, `www.pinterest.com`, `www.flickr.com` | portafolios de ilustradores y estudios ticos |
| `unsplash.com`, `www.pexels.com`, `pixabay.com` | fotos libres de lugares de Costa Rica |
| `openai.com`, `platform.openai.com`, `cookbook.openai.com`, `developers.openai.com` | la guía oficial de prompts (se resolvió con `raw.githubusercontent.com`) |
| `d1qqtien6gys07.cloudfront.net` (imágenes de Delfino), `teletica-static.ray.media`, `assets-teletica.ray.media`, `assets.nacion.com` | las fotos de las notas de Delfino y de Teletica |
| `www.ticotimes.net`, `semanariouniversidad.com`, `observador.cr`, `www.elobservador.cr`, `www.revistaeyn.com`, `www.timeoutmexico.mx`, `www.repretel.com` | notas sobre Holalola, Lizano, Día de la Historieta y el pabellón de Costa Rica en CDMX |
| `revistas.ucr.ac.cr`, `revistas.utn.ac.cr`, `kimuk.conare.ac.cr`, `www.kerwa.ucr.ac.cr`, `www.researchgate.net`, `old.lambiek.net`, `nobrow.net`, `pupila.co` | los estudios sobre «pura vida» y marca país, el catálogo de ilustración científica y los portafolios de Edo Brenes y Pupila |
| `www.ice.go.cr`, `www.visitcostarica.com`, `www.britannica.com`, `www.loc.gov`, `www.atlasobscura.com`, `ticotimes.net` | imagen turística oficial y notas sobre la carreta |
| `rive.app`, `help.rive.app`, `docs.lottiefiles.com`, `lottiefiles.com`, `lottie.github.io`, `airbnb.io` | la documentación de Rive y de Lottie sobre imágenes, mallas y funciones no soportadas (se resolvió con los repositorios `rive-app/rive-docs` y `lottie/lottie-spec` en `raw.githubusercontent.com`) |
| `github.com`, `api.github.com` | daba 403; `raw.githubusercontent.com` sí abrió |

Abiertos y usados: `www.nacion.com`, `delfino.cr`, `www.teletica.com`, `www.elfinancierocr.com`, `es.wikipedia.org`, `en.wikipedia.org`, `raw.githubusercontent.com` (cuaderno de OpenAI, documentación de Rive, especificación de Lottie).

---

## Cómo llegué aquí

- **Qué supuse:** que «arte tico» quiere decir objetos y costumbres de barrio de hoy, no fauna; que la paleta de seis colores se respeta por la conversión a noche (lo confirmé en el código); que las fotos de La Nación sirven como referencia interna.
- **Qué pesé más:** lo que se puede verificar en el repo (código de noche, pesos, tamaños) y las fuentes abiertas de La Nación y Teletica; después, mi juicio de arte, siempre marcado [I].
- **Dónde tengo dudas:** si ChatGPT mantiene el tarrito idéntico en seis caras a la vez; si el español rinde igual que el inglés en los prompts; cómo es de verdad el chanchito de Wilmer (no vi sus fotos); las dos notas de Teletica sobre talleres distintos de chanchitos; si el atardecer dorado es lo que quiere Wilmer.
- **Lo que cambió a mitad de trabajo:** Wilmer avisó que la app será nativa y que el tarrito sirve para redes y animaciones chicas; moví el criterio de peso (ya no es el archivo único) y agregué capas para animar, el prompt T0 y la sección del chanchito tico. No probé ningún runtime de animación ni ninguno de los prompts.
- **Sesgos posibles:** me apoyé en una sola fuente grande (La Nación), que es de San José y del Valle Central; no vi nada de Guanacaste, Limón ni la zona sur como arte visual propio; me atrajo la libreta de fiado por lo que encaja con una app de deudas, y puede ser que a una persona con deudas el objeto le pese más de lo que yo supongo; las fotos son de medios, no de vecinos.
- **Skills:** usé las instrucciones del skill de investigación profunda (`researcher.md`). No apliqué `artifact-design` ni `docs`: el entregable es un archivo `.md` en la ruta pedida, no una página publicada. No pasó por `revisor-entrega` (regla 12 de CLAUDE.md): lo hace la coordinación antes de llevárselo a Wilmer.

---

## Tabla de imágenes de referencia

Todas están en `docs/investigacion/2026-10-07/bienvenida-arte/imagenes/`. Son referencias internas: © de cada medio o autor, no se usan en la app ni se republican. Las imágenes grandes se redujeron a 1100 px y JPG de 380 KB o menos. «Crédito» es el que traen los metadatos de la página; donde dice «no confirmado» no vi el pie de foto.

| Archivo | Qué muestra | Autor o institución | URL | Fecha |
|---|---|---|---|---|
| f5-moodboard-tico.jpg | Moodboard: paleta aprobada, casa, tarrito y chanchito aprobados, y 12 de las referencias | Composición propia (arte aprobado de Homecoming; fotos de abajo) | — | 2026-10-07 |
| f5-pulperia-libreta-fiado.jpg | Pulpera con la libreta de fiado; estantes y vitrina de golosinas | La Nación (crédito A. Gamboa Madrigal, no confirmado) | https://www.nacion.com/el-pais/servicios/2200-pulperias-sobreviven-manteniendo-atencion/7LI7EX4WJVA5LLLZGNJALSFT4M/story/ | 2019-05-12 |
| f5-carreta-pintando-rueda.jpg | Artesano pintando una rueda de carreta con estrella y anillo; fábrica de Sarchí | La Nación (crédito José Cordero, no confirmado) | https://www.nacion.com/revista-dominical/fabrica-en-sarchi-cumple-100-anos-con-la-carreta-a/IEVRPRININCLVFTP42HXM6WH4E/story/ | 2023-01-15 |
| f5-yugo-pintado-buey.jpg | Yugo rojo con adornos y buey blanco (fotorreportaje de boyeros; bueyes de Upala) | La Nación (Roger Bolaños Vargas) | https://www.nacion.com/revista-dominical/fotorreportaje-costa-rica-sobre-dos-ruedas-y-ocho/KZO5ZDSYPZCK5KQRI7ZIKPZECI/story/ | 2025-02-09 |
| f5-feria-agricultor-verduras.jpg | Puestos de feria del agricultor bajo toldo: verduras en cajas azules | La Nación (crédito M. Morales, no confirmado) | https://www.nacion.com/revista-perfil/vida/top-7-de-ferias-del-agricultor/FGTQGS4OURFTRLXRUVT543FI3Y/story/ | 2018-05-28 |
| f5-camino-lastre.jpg | Camino de lastre agrietado entre setos | La Nación (Redacción) | https://www.nacion.com/el-pais/vecinos-de-el-pizote-de-la-union-piden-reparar-camino/Y7OM2GR6EVFB7OV7VCRKONHVOU/story/ | 2006-09-05 |
| f5-romeria-caminantes.jpg | Caminantes de la romería con gorras en una calle de concreto | La Nación (Rafael Pacheco Granados) | https://www.nacion.com/revista-dominical/caminando-lento-se-llega-lejos-imagenes-de-la/I7QXUGAI45CG3LMRW42DPPO3HI/story/ | 2026-08-01 |
| f5-noche-faroles-parque-central.jpg | Noche en el Parque Central de San José: multitud, llama y luces del desfile de faroles | La Nación (José Cordero) | https://www.nacion.com/el-pais/patrimonio/canto-del-himno-dio-paso-a-los-faroles-en-una/JBQ6CB4FGFAKRHSUP3AEH4C4OM/story/ | 2019-09-14 |
| f5-holalola-posters-ciudades.jpg | Pósteres de Holalola (Cartago, Heredia, Limón, San José, Caribe) y cuadernos | Holalola (Priscilla Aguirre); foto de La Nación | https://www.nacion.com/revista-perfil/vida/holalola-ilustrado-en-costa-rica-felizmente/AI3DXO3NPRBLRMLO4JNJYXLLJA/story/ | 2014-11-29 |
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
