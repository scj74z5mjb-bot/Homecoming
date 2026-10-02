
## 7. Archivos (al lado de este informe)

- `frases_diccionario.json`: **cada frase del diccionario** (1.013): clave I18N, frase, palabras, sílabas, sílabas por palabra, palabras de 4+ sílabas, Szigriszt, Fernández Huerta, términos, paréntesis, dos ideas, «Si…», pantallas donde salió o zona deducida.
- `frases_pantalla.json`: cada frase tal como se vio en las 103 pantallas, con su clave (si calzó), px, palabras, sílabas e índices.
- `pantallas.json`: la tabla P en datos. `terminos.json`: conteo y primera aparición de cada término. `tablas.json`: rankings, nombres del ahorro, palabras de las personas simuladas. `resumen.json`, `numeros_por_pantalla.json`.
- `i18n_es.json`: el diccionario sacado. `captura/`: script de Playwright, textos por bloque y pantallas.
- Scripts: `lectura.py` (sílabas, frases, índices), `tablas.py`, `gen_tablas_md.py`.

## 8. Fuentes y qué tan confiables son

- **Barrio-Cantalejo y otros (2008), «Validación de la Escala INFLESZ…», *Anales del Sistema Sanitario de Navarra* 31(2)** ([SciELO](https://scielo.isciii.es/scielo.php?script=sci_arttext&pid=S1137-66272008000300004)). Revista con revisión de pares; validada con textos de salud para pacientes en España. Buena para los cortes de la escala; no está hecha para pantallas de una app ni para Costa Rica.
- **Szigriszt-Pazos (1993)**, tesis doctoral (Universidad Complutense). No la leí; la fórmula la tomo de la cita en el artículo de INFLESZ y de [legible.es](https://legible.es/blog/lecturabilidad-fernandez-huerta/). Confianza media-alta: es la fórmula más citada en español.
- **Fernández Huerta (1959) y la corrección de Gwillim Law (2011)** ([LINGUIST List 22.2332](https://linguistlist.org/issues/22/2332/)). No leí el mensaje completo; la búsqueda confirma que existe y de qué trata. Usé la versión con palabras por frase (paralela a Flesch). Solo la uso de control; si estuviera mal, no cambia nada: da lo mismo que Szigriszt en orden.
- **`wordfreq` 3.1 (Robyn Speer)**, frecuencias del español de subtítulos, Wikipedia, noticias y web. Sirve para «palabra rara sí o no»; no conoce el voseo ni el habla tica («marchamo» sale rara, aunque todo tico la conoce).
- **Personas simuladas** (`prueba/voces_datos.py`): son modelos, no personas. Útiles para ver qué palabras podrían trabar; no cuentan como evidencia de uso real.
- **Relato de la tester** (`00-sesion-beta-tester.md`): una persona, contado de memoria, sin grabación. Es la única evidencia real y la puse por encima de todo lo demás.

## Cómo llegué aquí

- **Qué supuse.** Que el orden en que la persona nueva ve las pantallas es bienvenida → Hoy → Deudas → Tu plata → Progreso → hojas → Armá tu plan (el orden de M1). Si la persona entra primero a Armá tu plan desde «Tus próximos pasos», «mínimo» y «cuota» aparecerían antes y ahí sí están explicados (a 13 px). Supuse que un número vale 2 sílabas; si los leyera completos («cuatro millones ciento veinticinco mil…»), las pantallas de montos saldrían más difíciles.
- **Qué pesé más.** La tester, por encima de la fórmula. Cuando la fórmula dijo «muy fácil» en las pantallas donde ella se trabó, no lo tomé como buena noticia: lo tomé como señal de que la fórmula mide otra cosa. Por eso agregué conteos que sí se ven en su sesión: términos sin explicar, letra de las frases largas, nombres del ahorro, números por pantalla.
- **Dudas.** (1) «Mínimos»: la tester dijo no entenderlos en las 3 preguntas, pero en v7.50 (y en las 60 versiones anteriores) esa palabra no está ahí. No sé en qué pantalla la vio; puede ser memoria de Wilmer. (2) Qué cuenta como «explicado» es criterio mío; otra persona podría marcar distinto 3 o 4 de los 24. (3) El índice con pantallas de 20–60 palabras es inestable. (4) El detector de «dos ideas» es aproximado (una «y» con 3+ palabras a cada lado); cuenta enumeraciones como dos ideas. (5) 342 claves no salieron en las pantallas recorridas; sus números solo están en el diccionario.
- **Sesgos posibles.** Leo español estándar y escrito; una persona de 60 años con renta y préstamos informales lee distinto, y no tengo cómo medirlo. La «carga» de la tabla D la armé yo (términos + palabras raras + «Si» + paréntesis); cambia el orden si se pesan distinto. Las personas simuladas y yo venimos del mismo tipo de modelo, así que podemos tropezar en las mismas cosas y pasar por alto las mismas.
