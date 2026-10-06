**Ruta destino:** `docs/investigacion/2026-10-05/finerd/escepticos/revisor-entrega-3.md`. **No la escribí.** Mis instrucciones me prohíben crear informes .md y cambiar archivos. El informe completo está abajo para que lo guardes tal cual con ese nombre.
- Bloquea: 0
- Arreglar: 7
- Nota: 10
- Pasada 2 (20 filas): 16 arregladas · 2 a medias (11, 16) · 1 no (19) · 1 explicada sin revertir (9)
- Verificaciones A2/A3/C1: lo que muestreé coincide con la fuente (sin fallas de fondo)

---

# Revisor de entrega · tercera pasada · `finerd/`

Leí el árbol de `claude/investigacion-finerd` en **`b2c0a1e`** (6 oct, 04:42 UTC). El autor siguió commiteando mientras yo revisaba: pasó `76849fb` → `a87e5f8` → `5b36ba4` → `d0517c0` (respaldo automático) → `b2c0a1e`. **C1 y A1 los leí en `b2c0a1e`**, ya sin cambios pendientes (`git status` limpio). Líneas citadas = las de `b2c0a1e`. No cambié ningún archivo, no abrí .xlsx ni imprimí `const WEBP=`, no hice commit. Lo temporal está en el scratchpad (`rev3/`).

**Sobre la fecha.** Mi encargo hablaba del «7 oct». El autor descubrió que era error suyo (el reloj del contenedor marca 6 oct UTC). En `b2c0a1e` cambió «7 oct» por «6 oct» en 21 archivos. Eso arregló la fecha pero abrió el hallazgo 2 abajo.

## Veredicto (tres líneas)
1. **No puede llegar a Wilmer tal cual, pero no hay bloqueos.** Las verificaciones contra Apple, Google y el blog de finerd aguantan, y lo que se afirma de las capturas se ve en los recortes (las 20 imágenes que abrí coinciden).
2. **Antes de mostrarlo, arreglar 7 cosas de texto (≈ 40 min):**
   - `para-wilmer.md` creció de 1 242 a 1 686 palabras.
   - El cambio global de fechas dejó frases contradictorias y notas absurdas.
   - «Avance por deuda»: «Tabs y YNAB» y «ninguna otra de las 26» son falsos.
   - «Corre sin preguntar» sobrepasa lo que dice la guía.
   - Hay frases viejas de «no vimos capturas».
   - finerd tiene dos sets de capturas y solo se cita uno.
   - Quedan toques «2–3» y «3–4».
3. **Cuento: 0 bloquea · 7 arreglar · 10 notas.** Ninguno cambia la recomendación ni la decisión de fondo.

## A. Pasada 2: estado de cada fila

| # | Estado | Prueba |
|---|---|---|
| 1 · toques | **Arreglada, con restos** (hallazgo 7) | Una sola regla en los cinco sitios: `para-wilmer.md` l.8 «3 toques; 4 si…» y pie de la imagen l.17 «cuenta 2 toques sin el de confirmar»; `A-pagos-solos.md` l.16 y l.49 «3 contando el de confirmar»; `A2-iphone.md` l.160 «2 sin contar… (3 con él)»; `SINTESIS.md` l.30. El `.png` sigue diciendo «2 toques… Revisás y listo» (la vi); el pie lo aclara. |
| 2 · «ni Android» | **Arreglada** | `para-wilmer.md` l.3, `SINTESIS.md` l.7, `LEEME.md` l.3: «No comprobado en iPhone ni en Android». |
| 3 · «10 minutos / 6 pruebas» | **Arreglada** | `grep` sin resultados. `SINTESIS.md` l.43 y l.102 y `LEEME.md` l.39 dividen: pruebas 1, 2 y 4 de 3 minutos; la 5 «todavía no existe». |
| 4 · «Refutado [V]» | **Arreglada** | `SINTESIS.md` l.15 y l.31 y `A-pagos-solos.md` l.15 y l.47: [V guía de Atajos] para Safari, [NV] en iPhone. Comprobé la frase en `support.apple.com/guide/shortcuts/share-actions-apdaf74d75a5` (ver hallazgo 17). |
| 5 · «solo ve Apple Pay» | **Arreglada** | `A-pagos-solos.md` l.13 y l.38: [I] para los campos, «cuando se usa sin contacto», aviso del banco «no probado». |
| 6 · cuotas en E1/E2 | **Arreglada** | `para-wilmer.md` l.56 y l.59 («línea de cuotas de Hoy»), l.62 («de Deudas»). |
| 7 · «cero toques» sin MacroDroid | **Arreglada** | `para-wilmer.md` l.11: «en Android también con un automatizador… no es para el barbero». |
| 8 · horas sin base | **Arreglada, con matiz** | `para-wilmer.md` l.12 y l.37 dicen «sin plan contra el código». l.37 aún da «1–2 semanas / 3–5 días». ESTADO 7b pide «nunca un rango sin base»; mejor quitar el número. |
| 9 · `revisor-entrega-1.md` reescrito | **Explicada, no revertida** | `LEEME.md` l.49 dice que el agente revisor siguió editando su archivo. No lo puedo comprobar. En `git` el cambio es de 9 líneas (`ef223f3` → `4cd561b`). El nombre de modelo sigue (hallazgo 14). |
| 10 · lista de hosts | **Arreglada** | `SINTESIS.md` l.106 y `LEEME.md` l.41 apuntan a `hosts-bloqueados.md` §2. Pero `LEEME.md` l.53–54 es nuevo (hallazgo 13). |
| 11 · estado de vanguardia | **A medias** | Arreglado en `D-veredicto.md` l.5, l.83, l.167 y `SINTESIS.md` l.5. Quedan `D-veredicto.md` l.3 («barridos 1–6») y l.36 («7 y los escépticos en camino»). |
| 12 · «cuatro años» | **Arreglada** | `D-veredicto.md` l.85: «ninguno… salvo accesibilidad… y la bienvenida… por la lista de nombres». |
| 13 · LEEME/E y las maquetas | **Arreglada, con un resto** | `E-direcciones.md` l.178 («los parches sí reproducen»), `LEEME.md` l.33 (lista `e-par-hoy-*`) y l.36 (dónde va la línea). La frase final de l.36 quedó rota («…junto a ellos (…), el brief… y mis dos verificaciones:»). |
| 14 · `contraste.py` | **Arreglada** | Encabezado de 3 líneas con lo que necesita (`herramientas/contraste.py`). |
| 15 · «38 de 38» | **Arreglada** | `A-pagos-solos.md` l.20 y l.74 con el matiz (conteo del escéptico, repositorio ajeno, una plantilla). |
| 16 · cifras sueltas | **A medias** | Arreglado: «≈42–46» y «≈48/39/30», «12 más» y «E1 y E3 la maquetan» ya no están. Quedan «todo el texto medido pasa AA» (`D-veredicto.md` l.18 y l.55, `SINTESIS.md` l.78) junto a `--red` 4,28–4,49 en la misma fila, y «₡140,000 a 56 px» (`E-direcciones.md` l.114) contra «55 px» (`SINTESIS.md` l.90). |
| 17 · «mantener el aviso» | **Arreglada** | `para-wilmer.md` l.9: «copiar el SMS y pegarlo». |
| 18 · «en ningún informe» | **Arreglada** | `SINTESIS.md` l.129: «salvo una cita de 20 caracteres en el escéptico de D». |
| 19 · E «6 contra 7» | **No** (sin cambio) | `E-direcciones.md` l.16 igual. Los conteos 6/≥9/7 y 4/7/4 son coherentes entre E y `SINTESIS.md` l.94. |
| 20 · numeración de B | **Arreglada** | `para-wilmer.md` l.22 «Numerados como en `B-funciones.md` §3»; `spec-borrador.md` l.15, l.31 y l.37 coinciden con la tabla 1–8 de `B-funciones.md`. |

## B. Hallazgos nuevos

| # | Archivo · lugar | Qué está mal (prueba) | Gravedad | Qué hacer |
|---|---|---|---|---|
| 1 | `para-wilmer.md` completo | Mide **1 686 palabras** (1 616 sin imágenes). En la pasada 2 eran 1 242: **+36 %** después de que se pidió acortar. Por sección: §1 = 519, §4 = 295, §5 = 420, §3 = 97. El encargo §7 dice «muy corto» y ESTADO §7 «menos palabras». §3 «tres líneas» es un párrafo y §4 «cinco líneas» son cinco ítems de ~60 palabras. | **arreglar** | Dejar en §1 lo que Wilmer decide (iPhone: se puede con prueba; Android: sí con duda; costo) en ≈ 250 palabras. Mover Play, Apple y los disparadores a `SINTESIS.md`. §4 en cinco renglones. |
| 2 | `SINTESIS.md` l.7; `D-veredicto.md` l.123; `para-wilmer.md` l.76 | El cambio global «7 oct»→«6 oct» (`b2c0a1e`) dejó frases contradictorias. Ejemplo: «**Hasta el 6 oct** no vi ni una captura… **El 6 oct** abriste los hosts»; «valía lo que valía el texto hasta el 6 oct; desde el 6 oct hay capturas». También dejó **notas de cotejo sin sentido**: `A2-apple-verificado.md` l.7 y l.277 «(el encargo dice 6 oct)»; `A3-google-verificado.md` l.3 y l.200; `C1-blog-finerd-verificado.md` l.3 y l.292; `escepticos/D3-capturas.md` l.205; `escepticos/D2-capturas.md` l.3 y l.57 («Ojo: el reloj marca 6 oct» frente a «6 oct según el encargo»). Además el autor editó con `sed` **tres informes independientes** (`D2/D3/D4-capturas.md`, +18, +30 y +14 líneas), lo mismo que la pasada 2 le objetó con el informe del revisor. | **arreglar** | Reescribir esas 3 frases: «hasta que abriste los hosts (6 oct, ~03:00 UTC)». En los escépticos, restaurar el original de `a87e5f8` y poner «Nota del autor: …» aparte. Borrar los «(el encargo dice…)» que ya no cotejan nada. |
| 3 | `para-wilmer.md` l.44; `SINTESIS.md` l.20 y l.79; `D-veredicto.md` l.19 y l.52; `E-direcciones.md` l.15 | «**De las 26, solo Tabs** / ninguna otra de las 26» tiene tres fallas. (a) **Tabs no está entre las 26** (`D-veredicto.md` l.11 y l.37: 26 = D2+D3+D4; Tabs, Desdeuda y QuitaAí van aparte). (b) **Desdeuda también lo muestra** por deuda: «Pagado el 24 %», barra y «Fin estimado noviembre de 2026» (`cap-la-desdeuda-1.jpg`, la vi; `D4-sudamerica.md` l.254). (c) `D-veredicto.md` l.83 y `SINTESIS.md` l.81 dicen «que **Tabs y YNAB** sí muestran en lista». Eso contradice a las otras líneas. Las barras de YNAB son **por categoría** («Funded», «Fully Spent»: `cap-eu-ynab-1.jpg` y `vanguardia/SINTESIS-vanguardia.md` l.33). | **arreglar** | «Lo muestran Tabs y Desdeuda (apps de deudas, fuera de las 26); ninguna de las 26.» Sacar a YNAB de l.83 y l.81. Es un argumento a favor de traerlo: las dos competidoras cercanas lo tienen. |
| 4 | `para-wilmer.md` l.8; `SINTESIS.md` l.15; `A-pagos-solos.md` l.13; `spec-borrador.md` l.25 | «El disparador de Wallet… **corre sin preguntar**» y «Mensaje… corre sin preguntar». La guía (la leí) dice que esas automatizaciones «**can be run automatically**» si se activa «Allow Running When Locked». Añade: «**You also may need to set individual actions to run automatically**». Eso toca justo la acción «Abrir app» (nadie sabe si pide un toque). `SINTESIS.md` l.13 sí dice «puede correr». El `.png` rotula «automático» los pasos 2 y 3. | **arreglar** | «Puede correr sin preguntar (hay que activarlo, y quizá también cada acción)». Es lo que lee Wilmer. |
| 5 | `para-wilmer.md` l.41; `SINTESIS.md` l.21; `D-veredicto.md` l.31–33, l.36, l.3, l.164–165, l.180 | Frases de «no vimos capturas» sin fechar, que contradicen la actualización. `para-wilmer.md` l.41: «(Tabs y Desdeuda, **solo por la ficha**)», pero l.45 y D2 dicen que ya vimos 3 y 9 capturas. `SINTESIS.md` l.21: «Tabs… [V fichas, **sin capturas**]». En `D-veredicto.md`: la tabla «Qué se vio de verdad» dice «Nada visual» (D4) y «solo finerd… el resto, texto» (D3); l.36 «7 y los escépticos en camino»; l.164 «sin capturas salvo finerd»; l.180 «la mitad de la tabla» sin ver. | **arreglar** | Un «(hasta el 6 oct)» o «ahora con capturas de venta» en cada una. En `para-wilmer.md` l.41 decir «(solo capturas de venta, no por dentro)». |
| 6 | `D-veredicto.md` l.18, l.50, l.55; `SINTESIS.md` l.78 | «finerd 5,1–5,5:1» y «en la tienda finerd **no usa** el número grande» valen **solo para el set que vio Wilmer**. `D3-europa-internacional.md` l.309 y l.320 (con su escéptico) muestran **otro set** en la App Store de EE. UU.: gris **1,8:1** y «$4,620» más grande que todo. Ninguno de D, SINTESIS ni para-wilmer menciona «set» (`grep` vacío). | **arreglar** | Una cláusula: «en el set que viste; en el de EE. UU., 1,8:1 y cifra grande». |
| 7 | `SINTESIS.md` l.148; `A-pagos-solos.md` l.141–142, l.63–64; `A2-iphone.md` l.18 y l.30; `A3-android.md` l.165–166 | Restos de toques que no siguen la regla «contando el de confirmar». l.148: «camino iPhone de **2–3** toques». `A-pagos-solos.md` l.142: «dos o tres toques, no cero». Android: «**3–4**» en A y A3 contra **4 (5)** en `SINTESIS.md` l.16 y l.34 y «4 o 5» en `para-wilmer.md` l.9. A3 l.166 cuenta «mantener SMS, Reenviar, Homecoming», que según la ayuda de Google va a contactos. | **arreglar** | La misma regla en las tablas de A §3 y A3 §5. Cambiar «2–3» por «3 (4)» en l.148 y l.142. |
| 8 | `D-veredicto.md` l.65 | «faltan el botón grande al centro (BAC, BCR, Popular y **BN** lo tienen [V cap])». `D2-costa-rica.md` l.302 (corregida por su escéptico) dice «**no es la regla**»: BAC solo en la imagen del sitio del banco, BN solo en el ingreso, Davivienda/Coopenae/BN adentro con pestañas iguales. | nota | Alinear con D2 l.302. |
| 9 | `D-veredicto.md` l.68 y l.49 | «número grande con rótulo chico en **7 de 9**»: `D4-sudamerica.md` l.276 lista siete nombres e incluye QuitaAí, que no es de las 9; son 6. «Hay medida de palabras **para las 26**»: Nubank BR «no se puede contar entero» (`D4-sudamerica.md` l.246); son 25. | nota | Corregir los dos números. |
| 10 | `D-veredicto.md` l.18 | Los contrastes de Monzo 2,2, Emma 2,1–2,4, Fintonic 2,4, DaviPlata 3,2 y Organizze 2,95 van marcados **[V cap]**. D3 y D4 los marcan **[I medición]** (JPG de venta comprimidos). | nota | Poner [I medición]. |
| 11 | `D-veredicto.md` l.65 y l.135; `spec-borrador.md` l.3 y l.33 | «las 9 apps lo traen con un ojo **junto al saldo** [V cap]». `D4-sudamerica.md` l.199 y l.277: 2 en el encabezado, Yape con «Mostrar saldo», y «que el ojo oculte los montos es **[I]**». `spec-borrador.md` l.33 sigue «Yape [R]» y no menciona las 9 ni Tabs. l.3 dice que lo de Tabs «no está aquí», pero §6.7 lo usa. | nota | Poner el [I], y en spec-borrador «9 apps de Sudamérica y Tabs [V cap]». |
| 12 | `para-wilmer.md` l.47 | La imagen de Tabs (`van-tabs-1.jpg`) **no tiene su pregunta**; Wilmer pidió «una foto por cosa, con su pregunta». | nota | Una pregunta, por ejemplo: «¿Una barra y una fecha de fin por deuda, como Tabs?» |
| 13 | `LEEME.md` l.36, l.22 y l.53–54; `hosts-bloqueados.md` l.7 | «Hosts bloqueados en esta sesión» lista como bloqueados `is1-ssl`, `play-lh`, `lh3`, `support.apple.com`, `discussions.apple.com`, `github.com`, `blog.finerd.ai` y `support.google.com`. Esos se abrieron (`hosts-bloqueados.md` l.7). l.36 tiene la frase rota. l.22 dirá «dos pasadas» cuando haya tres. En `hosts-bloqueados.md`, l.7 dice que `github.com` «respondió» y su tabla §1 «hoy da 403». | nota | Fechar la lista («hasta el 6 oct; ver `hosts-bloqueados.md`»), arreglar l.36 y agregar la pasada 3. |
| 14 | `escepticos/revisor-entrega-1.md` l.55; `docs/respaldo-auto/8abb48eb/E-brief.md` l.1 | Los dos tienen un nombre de modelo («lo escribe [nombre de modelo]»). ESTADO §7 lo prohíbe en documentos. El primero **viaja con** `git checkout <rama> -- …/finerd/`; el segundo no, pero está en el repo. El 2.º respaldo (`d0517c0`) subió 32 archivos de terceros (~10 000 líneas: CHANGELOG, LICENSE, guías de Material). | nota | Cambiar la cita por «[nombre de modelo]». Decidir si se borra `respaldo-auto` (el autor ya lo dice en `SINTESIS.md` l.134). |
| 15 | `escepticos/D4-capturas.md`; `A-pagos-solos.md` l.116–122 | `D4-capturas.md` no tiene «Fuentes evaluadas» (D2 y D3 capturas sí). La «Fuentes evaluadas» de A no lista la guía de Atajos ni la ayuda de Google, que sostienen los [V] nuevos (están en los `*-verificado.md`). | nota | Una línea en cada una. |
| 16 | `LEEME.md` l.46; `D4-sudamerica.md` l.313 | Las mediciones de contraste y los conteos de D2–D4 salen de scripts que **no están en git** (`scratchpad/d4cap/`; D4 lo dice y lo deja pendiente). LEEME dice «Scripts chicos de las mediciones: `herramientas/`», que solo trae `contraste.py` de las capturas de Wilmer. | nota | Decir «las de D2–D4 no se pueden repetir». |
| 17 | `SINTESIS.md` l.31; `A2-apple-verificado.md` fila 2 | La cita «Abrir direcciones URL… opens them in Safari» mezcla español e inglés y corta la **segunda oración** de la guía: «Open URLs also supports **URL schemes provided by other apps you've installed**». `A-pagos-solos.md` l.48 deja `webapp://` en [NV], así que la conclusión aguanta. | nota | Citar el párrafo entero. |

## C. Lo que sí está bien
- **Reglas del encargo.** `git diff --stat 1335138 HEAD` sobre `app/`, `pruebas/`, `servidor/`, spec, `CLAUDE.md`, `ESTADO.md`, `BITACORA.md`, `.claude` y `netlify` está vacío. No hay `.xlsx`, `.gif` ni video. No hay correo ni apellido de Wilmer (`LC_ALL=C grep`). No hay datos de imagen en los `.md`. Hay 94 commits, todos en español, sin nombre de modelo fuera de los trailers.
- **Imágenes.** 128 archivos; el mayor pesa 391 349 B. Los 42 `cap-*` miden ≤ 420 px y cada uno tiene su URL en las tablas de D2 (13), D3 (13) y D4 (16). No falta ninguna referencia de los `.md`.
- **Capturas contra lo afirmado.** Abrí 20 imágenes y todo coincide:
  - BCR: botón rojo al centro, sobres, punto de miles.
  - BN: «¿Olvidó su contraseña?», «Afíliese».
  - Promerica: cifra grande con céntimos chicos.
  - DAVIbank: «¢1.200.000.00» y «¢383,082.40» en la misma pantalla.
  - Tabs: barra y fecha de fin por deuda, «Si continúas así», oscura con amarillo, «¢», un ojo, «Cancelar/Aplicar».
  - Yape: «Mostrar saldo». Nu, Ualá, Nequi y Organizze: el ojo.
  - Desdeuda: tres capturas.
  - N26: «8.873,26 €».
  - YNAB: barras por categoría.
- **Verificación de Apple** (`curl`, contra `support.apple.com`; leí las 93 páginas de la guía de Atajos que bajé):
  - «Open URLs… opens them in Safari».
  - «Notification trigger» está en iOS 27 y no en la página de iOS 26.
  - La lista de 20 automatizaciones que pueden correr solas no incluye «Notification».
  - «Transaction» solo tiene «When I tap»; la página existe en la guía de iOS 17 y no en la de iOS 16.
  - «Local Only» y «Expire At» existen.
  - «Message»: Sender y Message Contains.
  - Apple Pay en Costa Rica: 13 entidades.
  - «web app» **no aparece en ninguna** de las 93 páginas y «Open App» aparece una vez.
- **Verificación de Google** (8 páginas): US$25 y sin tarjetas prepago; 12 probadores × 14 días; Android físico con Android 10 o más; declaración de funciones financieras desde el 31 ago 2023; organización para «financial products and services»; verificación desde el 30 set 2026; «Forward»/«Copy» sin «compartir a otras apps»; Wallet con pago sin contacto en Costa Rica.
- **Verificación del blog de finerd:**
  - El feed tiene 20 ítems y el sitemap 4 entradas visibles.
  - 3 de 3 URL de traducción dan 404.
  - La entrada del lunes habla de una tarea programada por MCP, y el blog no menciona Apple, Wallet ni iOS.
- **Correcciones aplicadas.** Las 22 de `A3-google-verificado.md` (16 en A3 y 6 en A) y las 23 + 22 de `A2-apple-verificado.md` están en sus archivos destino (comprobé por trozos). En C1 y A1, el `diff` muestra 9 y 8 cambios, igual que las notas.
- **Forma.** Voseo sin deslices. «Cómo llegué aquí» y «Fuentes evaluadas» en cada informe, salvo el hallazgo 15. «No comprobado en iPhone ni en Android» donde hace falta. Todo mantiene «nada se guarda sin un toque». No se publicó nada y no hay enlaces de Wilmer en juego.
- **Lo que pidió Wilmer.** Está cubierto: pagos solos en iPhone y Android, qué más traer, idiomas como referencia, comparación nacional, internacional, europea y sudamericana, y tres direcciones con imágenes.
- **Fechas.** El autor encontró y corrigió su propio error de fecha y lo registró (`SINTESIS.md` error 8).

## D. Lo que no pude revisar
- **iPhone, Android, Safari, VoiceOver, táctil.** Nada comprobado por nadie. No sé si «Abrir app» lista Homecoming (prueba 2, solo Wilmer), ni qué hace «Compartir» en un Mensajes de Google real. La ayuda solo describe «Reenviar» y «Copiar», y la ausencia en una ayuda no prueba nada.
- **Skills.** No tengo la lista; «ninguno aplica» no se puede confirmar. El esquema `a2-camino-portapapeles.png` es un gráfico (regla 11).
- **Solo hay 1 recorte por app en git.** No pude ver el ojo de Nubank, las capturas 4–9 de Desdeuda ni los conteos de palabras de las 115 y 75 capturas. Los números del contraste y de palabras no los repetí.
- **La lista de 39 entradas del blog** sale de una API interna de Wix con pase de visitante. No la repetí.
- **Las maquetas.** No volví a correrlas (los parches y los scripts no cambiaron desde la pasada 2).
- **Que ningún agente abrió un .xlsx.** Solo puedo decir que ningún documento lo nombra.

## Cómo llegué aquí
- **Supuse** que Wilmer lee `para-wilmer.md` primero y que cada cifra repetida en varios documentos tiene que decir lo mismo en todos. También supuse que lo marcado [V] se puede repetir contra la fuente.
- **Pesé más** lo que pude repetir (volver a bajar las páginas de Apple, Google y el blog, abrir las imágenes, contar palabras, comparar `diff`) que lo que dice el autor. Pesé más lo que está en el archivo que Wilmer abre que en el informe de atrás.
- **Dudo** de tres cosas.
  - Si 1 686 palabras es «muy corto» lo decide Wilmer; yo solo comparo con la pasada 2 y con el encargo.
  - Mi muestreo de Apple y Google es de 7 y 8 páginas; el resto de las correcciones no las contrasté con la fuente una por una.
  - Como el autor sigue commiteando, puede que algo ya esté arreglado cuando lo leas.
- **Sesgos.** Soy otro modelo que el autor, pero leí con sus mismos documentos y el mismo contenedor. Busqué contradicciones entre documentos más de lo que busqué errores dentro de cada fuente. Soy duro con cifras y blando con el gusto de diseño. Que las capturas coincidan con el texto no prueba que la app de hoy sea así: son afiches de venta, varios de 2021–2023.
- **Qué cambié:** ningún archivo del repo. Solo bajé páginas públicas con `curl` por el proxy (Apple, Google, blog de finerd) al scratchpad.
