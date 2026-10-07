# Research del 7 oct 2026: bienvenida, arte tico, personaje, pantallas y app nativa

**Encargo:** lo que pidió Wilmer, con sus palabras, está en `encargo.md`. La rama es `claude/investigacion-finerd`.

**Qué no se tocó:**
- No se instaló ni se pagó nada.
- `app/`, `pruebas/`, `servidor/`, `arte/` y el spec quedaron igual.

**Nada se comprobó en un iPhone, en un Android, con personas ni en ChatGPT.**

**Marcas en todos los informes:**
- [V]: fuente primaria leída.
- [V\*]: leída con una herramienta que resume.
- [R]: solo el resumen del buscador.
- [I]: inferencia.
- [NV]: no verificado.

## Empezá por acá
- **`para-wilmer.md`**: lo corto. Lo esencial, cuatro imágenes y las 10 decisiones que más pesan.
- **`SINTESIS.md`**: las 12 recomendaciones en orden, las 55 decisiones por tema, lo que cambia con la app nativa, lo que no se sabe, los errores de la investigación, los sesgos y las fuentes. Es copia de `docs/investigacion/2026-10-05/finerd/reports/Bienvenida arte compañero y hojas.md`, que sale del skill de investigación; solo cambian las rutas.
- **`hosts-bloqueados.md`**: los sitios que la red no deja pasar, por prioridad, y qué abre cada uno. Aparte van los que la red sí deja pasar pero la herramienta de lectura rechazaba.
- **`cruces.md`**: lo que un frente o un escéptico corrige de otro, y dos decisiones de Wilmer que llegaron después de lanzar los frentes (app nativa; el tarrito como personaje de marca).

## Un informe por frente
Cada uno trae arriba una nota con lo que corrigió su escéptico. Lo falso queda tachado y lleva «[corregido: …]» al lado: nada se borró en silencio. Al final van las preguntas para Wilmer.

| Frente | Informe | Notas crudas (`../../2026-10-05/finerd/research_notes/Bienvenida arte compañero y hojas/`) | Escéptico |
|---|---|---|---|
| F1 · Bienvenida y más arte | `F1-bienvenida.md` | `bienvenida-y-arte.md` | `escepticos/F1-bienvenida.md` |
| F2 · El tarrito como compañero | `F2-tarrito.md` | `tarrito-companero.md` | `escepticos/F2-tarrito.md` |
| F3 · Las pantallas rediseñadas («Ya pagué», «el resto», Ajustes, cajitas, consejos, barras) | `F3-pantallas.md` | `pantallas-redisenadas.md` | `escepticos/F3-pantallas.md` |
| F4 · Caminos nuevos y la posición contraria | `F4-caminos.md` | `caminos-nuevos.md` | `escepticos/F4-caminos.md` |
| F5 · Dirección de arte tica y 18 prompts | `F5-arte-tico.md` | `arte-tico.md` | `escepticos/F5-arte-tico.md` |
| F6 · Personaje de marca: tarrito o chanchito | `F6-personaje.md` | `personaje-de-marca.md` | `escepticos/F6-personaje.md` |
| F7 · App nativa: qué cambia | `F7-nativa.md` | `app-nativa.md` | `escepticos/F7-nativa.md` |
| F8 · Captura automática en app nativa | `F8-captura.md` | `captura-nativa.md` | `escepticos/F8-captura.md` |

**Las notas crudas no se corrigen:** son el registro de lo que dijo cada investigador. Cuando chocan, manda el informe del frente.

## Imágenes
`imagenes/` tiene 129 JPG de 400 KB o menos. El prefijo dice de qué frente es cada una (`f1-` a `f8-`), y cada informe trae una tabla con lo que muestra, el autor, la URL y la fecha. **Las fotos de prensa son de cada medio:** se guardan solo como referencia interna y no se usan en la app. Las filas «mock» de `f6-esceptico-tamano.jpg` son recolores para una prueba, no arte (regla 8).

## Con qué se conecta
- **La maqueta M** (`../../2026-10-05/finerd/maquetas/M/`): junta las rondas I, J, K y L con lo que Wilmer decidió el 7 oct. F3 y la síntesis dicen qué ya hizo M y qué choca con M. Lo más importante: las frases de «Ya pagué» son falsas cuando la tarjeta cobra comisión.
- **El lenguaje de diseño** (`../../2026-10-05/finerd/maquetas/LENGUAJE.md`): las decisiones de Wilmer, puntos 1 a 21.
- **La investigación anterior** (`../../2026-10-05/finerd/LEEME.md`): finerd, los pagos que se anotan solos, el servidor y la vanguardia de interfaz.

## Cómo se hizo
1. **Investigadores.** Ocho frentes, cada uno con un investigador que usó el método del skill de investigación (`deep-research`). F4 se agregó para ir más allá de lo que pidió Wilmer («no solo mi vista tiene que ser la que manda»). F5 y F6 se sumaron por la aclaración del tarrito. F7 y F8, por la decisión de app nativa.
2. **Escépticos.** Un escéptico por frente intentó refutar los 10 a 12 hallazgos que más pesan y midió en el repo lo que se podía medir.
3. **Informes finales.** Un informe por frente, con las correcciones aplicadas y `cruces.md`.
4. **Síntesis.** La escribió un agente con el método del skill. La coordinación le corrigió tres cosas, y están marcadas en el texto.
5. **Verificación con los sitios que abrió Wilmer (7 oct).** Siete agentes revisaron 242 afirmaciones que estaban sin fuente primaria (127 subieron, 18 eran falsas). Sus archivos están en `verificacion/` (VA a VG) y los cambios van marcados «[verificado 7 oct: …]» en cada informe, en `cruces.md` (23 a 33) y en la síntesis (sección «Verificación del 7 oct»). `para-wilmer.md` lo resume en «Verificación con los sitios que abriste».
6. **Revisión.** Pasó tres veces por el revisor independiente (`revisor-entrega`, regla 12): `escepticos/revisor-entrega.md`, `escepticos/revisor-entrega-2.md` y `escepticos/revisor-entrega-3.md` (la tercera, sobre la verificación). Lo que encontraron está arreglado y marcado en el texto («[corregido tras la revisión…]»).
7. **Página.** `pagina/build.py` arma la página de claude.ai (https://claude.ai/artifact/5me4ZTSMYboPnDzepoYLob) con `para-wilmer.md`, las 12 recomendaciones y las 55 decisiones de `SINTESIS.md`.
