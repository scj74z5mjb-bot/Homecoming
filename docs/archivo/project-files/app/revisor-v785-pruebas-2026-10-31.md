# Segunda revisión independiente · v7.85 · recordatorios por suscripción (webcal)

Revisor 2 (regla 12 de CLAUDE.md; otro modelo que el autor y que el revisor 1). Fecha: 2026-10-31. Rama `proto/v785`. Solo leí y corrí; no cambié la app ni hice commits.

**Ojo con la versión:** mientras revisaba, la rama avanzó de `07cb9809` a **`a24f78bb`** («tocar otra vez sube dentro de calSync…», 18:07Z), que no estaba en la lista que me dieron. Todo lo de abajo está contra `a24f78bb` (HEAD) con copias fijas sacadas con `git archive`; mi primera corrida contra el árbol de trabajo pilló el cambio a medias y la descarté. La prueba revisada es `pruebas/v785/calendario.py` en `ec432725` (md5 `8345f82e…`, igual al árbol).

## Veredicto

**Se puede entregar diciendo X.** No encontré nada que bloquee ni que mienta sobre los datos del usuario. Antes de subir a `beta-prueba` conviene cerrar P1 (la prueba no cubre lo que cambiaron los dos últimos commits). Y al entregar hay que decir con esas palabras lo que nadie puede comprobar aquí (N1–N3).

## 1. La prueba `pruebas/v785/calendario.py`

**Corridas** (Chromium 1243, cuatro a la vez con `PUERTO=9311/9321/9331/9341`, máquina cargada; cada una ~3 min):

| Contra | Resultado |
|---|---|
| HEAD `a24f78bb`, corrida 1 | `fallan: []`, exit 0, 0 errores de consola |
| HEAD `a24f78bb`, corrida 2 | `fallan: []`, exit 0, 0 errores de consola |
| `32fab6c2` (antes de los arreglos del revisor 1) | exit 1; fallan **exactamente las 14** que la cabecera de la prueba anuncia: `ok_s_sin_nuevo_no_crea, ok_s_rezagado_no_revive, ok_s_cr_lf_sueltos_400, ok_s_parametros_400, ok_s_action_solo_display, ok_s_sin_vevent_400, ok_s_64kb_en_bytes, ok_i_primer_put_nuevo, ok_e_borrar_espera_la_subida, ok_e_borrar_no_revive, ok_e_quitar_espera_la_subida, ok_e_quitar_no_revive, ok_c_cambio_durante_subida_llega, ok_qi_avisa_cal_fail` |
| `/tmp/claude-0/s785-base/app` (= `e22f885d`, la v7.84 sin la función) | exit 1; 35 fallan (servidor 404 en todo, hoja, iPad, textos…); Android y computadora pasan, como dice la cabecera |

**Mutaciones mías sobre HEAD** (copias en el scratchpad, `SOLO=iphone`): monto en `DESCRIPTION` → fallan `ok_i_desc_cal_desc, ok_i_sin_montos`; subir sin esperar 3 s → fallan `ok_i_espera_3s_del_ultimo, ok_i_sube_una_vez_al_cambiar`; quitar el `calOpenLink()` del segundo toque → falla `ok_i_otra_vez_mismo_enlace`. La prueba falla con el error que busca en los tres.

**Lo que está bien:** el servidor arranca leyendo «listo» (sin espera fija); `suscribir` sondea hasta 6 s en vez de dormir; el orden «espera la subida» se mide con tiempos reales de la ruta (`fin` del PUT retenido contra `llega` del DELETE), no con un sleep; los valores se leen todos (`fallan` + `assert` al final, `ok_cero_errores_de_consola`); los avisos de red de los tramos sin internet se separan (`red_*`, 1 por tramo, los vi); los montos ausentes se buscan por símbolo, `%` y cada número del ejemplo en cuatro formatos; las esperas fijas son generosas (1 s de margen en la de 3 s; 8 s tras una retención de 5 s; 13 s tras una de 6 s) y aguantaron cuatro corridas en paralelo.

### P1 · La prueba no cubre lo que cambiaron `07cb9809` y `a24f78bb` — arreglar antes de subir
- **Dónde:** `pruebas/v785/calendario.py` (`ec432725`) se escribió antes de esos dos commits y no cambió después.
- **Qué falta** (spec 6ab.2, puntos 2 y 4, frases nuevas): (a) al terminar de subir, el botón `#calGo` pasa a ser `<a href="webcal://…">` con el mismo texto, y la hoja se cierra al esconderse la app; (b) en el segundo toque el `webcal:` sale **antes** del PUT (la prueba solo mira que salga; mi mutación m3 prueba que se note si desaparece, no si cambia de orden); (c) con el servidor vacío, tocar otra vez lo recrea con el mismo id (`PUT` 404 → `PUT ?nuevo=1`); (d) «Borrar todo» mientras esa subida está retenida: nada revive; (e) segundo toque sin internet → `cal_fail`.
- **Comprobado por mí:** sonda `/tmp/claude-0/-home-user-Homecoming/0eba196e-fdd3-5797-a57c-dd20704efd35/scratchpad/rev785b/sonda785b.py` (reutiliza `Tel` y los textos de la prueba): P1–P6 pasan en `a24f78bb`, 0 errores de página. En P4 se ve la secuencia `PUT ?nuevo=1` (alta), `PUT` (404, retenido), `DELETE`: el `?nuevo=1` del revive **no** sale porque `c.del` ya estaba puesto; servidor 404 al final.
- **Arreglo:** pasar esas cinco sondas a `calendario.py` (son ~80 líneas; la `Tel` ya está) y anotar en la cabecera cuáles fallan con `07cb9809`.

### P2 · Las comillas no hacen fallar la prueba de textos — después
- **Dónde:** `caso_textos`: compara con `q()` (normaliza “ ” ’); una diferencia solo de comillas va a `t_solo_comillas_distintas`, que no es `ok_*`.
- **Hoy:** las 16 cadenas son exactas (lo comprobé aparte, ver §2). Pero si alguien vuelve a poner `"Delete everything"`, la prueba no lo marca.
- **Arreglo:** `R['ok_t_textos_exactos'] = not exacto`.

### P3 · Menor — después
- Sin casos de `HEAD`, `POST` 405, `DELETE` a `.ics` 405 ni `GET` sin `.ics` 404 (el revisor 1 los hizo con curl; están bien en el código).
- `PUERTO` usa n y n+1; con `PUERTO=9311` quedó 9312 cerrado, bien. El servidor de otra corrida (`local.mjs 8945`) estaba vivo y no estorbó.

## 2. Textos (regla 7)

- Las **8 claves `cal_*`** en ES y EN son **iguales letra por letra** al párrafo «Textos nuevos (ES / EN)» del spec (script que extrae ambos y compara: 16 de 16 `IGUAL`, comillas tipográficas incluidas; `“Erase everything”` = botón `set_reset` en EN).
- Paridad real del diccionario (Chromium, `Object.keys`): **1086 = 1086**, ninguna clave solo en un idioma, ninguna vacía. `cal_alerts` no está (spec punto 9: solo si hace falta).
- Nada armado concatenando: `shCal`, el `hint` (`t(calOn()&&calIOS()?'cal_on_hint':'rem_hint')`) y los `toast` usan `t()` con claves enteras.
- Voseo tico correcto: «Anotalo … cuando lo hagás», «Si cambiás», «Probá», «Quitá». `rem_pay_desc` («Abrí Homecoming y seguí la lista de Tu plata…») sin montos.

## 3. Spec 6ab.2 contra código (`a24f78bb`), punto por punto

| Punto | Estado |
|---|---|
| 1 Dónde | ✓ `calIOS()` = UA iPhone/iPad/iPod o MacIntel con toque; y solo si `CAL_API` empieza por `http` (desde `file://` sin `HC_API` sigue el archivo). Android, Mac sin toque y computadora bajan el archivo igual que antes (prueba `android_compu`). |
| 2 Primera vez | ✓ hoja `cal_ask_h`/`cal_ask`/`cal_ask_ok`/Cancelar; id 32 hex y llave 64 hex (`crypto.getRandomValues`); `PUT ?nuevo=1`; `webcal:`; sin internet `cal_fail` y nada guardado (`sin_servidor`); botón → `<a href=webcal>` y hoja cerrada al esconderse (sonda P1). |
| 3 Qué sube | ✓ `remindersICS(true)`: `X-WR-CALNAME:Homecoming`, `REFRESH-INTERVAL;VALUE=DURATION:PT12H`, `X-PUBLISHED-TTL:PT12H`, `cal_desc` en vez de `rem_desc`; igual al archivo de Android salvo eso (`mismo_calendario`). Cuotas: `COUNT=6` (sonda P6, con «Tele a cuotas»), lo dice el punto 8. |
| 4 Después | ✓ `save()` → `calSoon` 3 s; `calSig` quita `DTSTAMP`; sin cambio no sube; `calResume` al abrir, al volver y con `online`; `cal_on_hint`; segundo toque: `webcal:` primero y luego `calSync(true)` que sube aunque no haya cambio, recrea con `?nuevo=1` si el servidor dio 404 y solo si nadie lo borró (`!c.del`), `cal_fail` si no quedó al día (sondas P2–P5). |
| 5 No va en respaldo ni archivo | ✓ `homecoming.v7.proto.cal` fuera de `S`; `shared()`, el archivo y el CSV sin id ni llave (prueba `iphone`). |
| 6 Quitarlo | ✓ `reset` → `calDelete()` (espera `calRun`, deja `del:true` sin internet); fila `cal_off` en Ajustes › Más con `ask(…,'Borrar',true)`; `cal_off_done` solo si el servidor contestó, si no `cal_fail` y pendiente (H3); H2 y H4 con la ruta retenida. |
| 7 Servidor | ✓ `valido()`: bytes con `TextEncoder`, `BEGIN:VCALENDAR`…`END:VCALENDAR`, al menos un `VEVENT`, sin `\r`/`\n` dentro de línea, solo `;VALUE=DURATION` en `REFRESH-INTERVAL`, `ACTION:DISPLAY`, lista de 18 propiedades; `?nuevo=1` para crear, 404 si no; huella SHA-256 en tiempo constante; `onlyIfMatch`/`onlyIfNew`; cabeceras `no-store`, `nosniff`, `noindex`, `no-referrer`. `sw.js` no toca `/api/`. Un tabulador dentro de un valor pasa el filtro (la app nunca lo manda; una línea que empieza con tabulador se rechaza): no es del spec, lo anoto por si acaso. |
| 8 Lo que sabe Wilmer | ✓ texto `cal_ask` aprobado 17:41:06Z; el spec dice lo del día de pago y las cuotas. |
| 9 Por comprobar en iPhone | fuera de alcance aquí (ver N1). |

Reglas: sin `(?<` en `index.html` ni en `calendario.mjs`; `esc()` en el `href`; nombres de deuda por `icsEsc` como antes; caché `homecoming-v7.85`; spec antes que código en los tres commits.

### C1 · Dos bordes del segundo toque — después (no mienten sobre datos)
- `calStart` con `calOn()`: si hay otra subida en camino, `calSync(true)` devuelve esa promesa (`calAgain=true`) y al terminar compara `c.last` con el calendario de ahora; si algo cambió durante esa subida, muestra `cal_fail` aunque `calAgain` lo vaya a subir solo 3 s después. Caso raro (tocar y editar en la misma ventana de red lenta).
- Primera vez: si la persona toca «Agregar» y después «Cancelar» mientras el `PUT ?nuevo=1` viaja, al terminar igual se guarda `CAL` y se navega a `webcal:`. Es consecuencia de su propio «Agregar»; lo anoto nada más.

## 4. Pruebas viejas (`v760b.py` t3-01, `v760test.py` s-01, `v764/q24.py`)

Solo cambió el valor esperado `'homecoming-v7.84'` → `'homecoming-v7.85'` (un `o.eq` exacto y un `in` con comillas, como antes). No se debilitaron. **Detalle cosmético (después):** las etiquetas de `t3-01` y `s-01` siguen diciendo «el caché es homecoming-v7.84»; en `09a34f10` (v7.84) se actualizaron etiqueta y valor juntos, aquí solo el valor.

## 5. Montos en el calendario por suscripción

Ninguno. Prueba `ok_i_sin_montos` (símbolos, `%`, cada número del ejemplo en cuatro formatos), sonda P6 con una compra a cuotas (`180000` y `30000` no aparecen; `COUNT=6` es el único número además de fechas y horas), `rem_pay_desc` y `cal_desc` sin cifras. El id y la llave tampoco salen del teléfono (prueba `iphone`).

## 6. Lo que no pude comprobar (decirlo al entregar)

- **N1 · iPhone/iPad real (sin WebKit aquí):** que `location.href='webcal://…'` abra el Calendario desde la app instalada (H0 del revisor 1; sigue siendo el supuesto central); que el `<a href=webcal>` del segundo toque lo abra si el primero quedó negado tras el `await`; «Quitar alertas»; si respeta `REFRESH-INTERVAL` 12 h; `webcal` por `http` antes del 301 (H6).
- **N2 · Netlify real:** `config.path='/api/cal/*'` con `<id>.ics`, `@netlify/blobs` con `onlyIfMatch`/`onlyIfNew` (mismo supuesto que `sync.mjs`, pendiente desde 6j), coste de lecturas.
- **N3 · Registro de errores:** `docs/ESTADO.md` no existe en `proto/v785` (solo `DECISIONES`, `SPEC`, `PRO-IDEAS`, `REVISION-2026-09-27`, `investigacion`); no pude ver si los hallazgos del revisor 1 quedaron anotados ahí con su regla.
- Mi primer lanzamiento en paralelo salió mal armado y dejó seis archivos vacíos o de 111 bytes en la raíz del contenedor (`/run_head2.json`, `/run_head2.err`, `/run_c32.*`, `/run_base.*`); el borrado me lo bloqueó la guarda del sistema. No afectan nada; se pueden borrar a mano.

## Cómo llegué aquí

Supuse que el spec 6ab.2 en `a24f78bb` es la fuente de verdad y que la prueba tenía que fallar contra `32fab6c2` con exactamente lo que anuncia: lo comprobé corriéndola, no leyéndola. Pesé más lo reproducible (corridas, mutantes, sondas) que la lectura del código. Donde dudo: la gravedad de P1 (es un hueco de prueba, no un error de la app; lo pongo «antes de subir» por la regla 12 y porque los dos commits sin prueba son justo los del camino `revive`, que es donde más fácil se cuela una regresión). Sesgos posibles: el revisor 1 ya había pasado por todo y pude dar por buenas cosas que él validó (servidor con curl, TDZ); reusé la clase `Tel` de la prueba para mis sondas, así que si `Tel` tuviera un punto ciego (por ejemplo, cómo registra `webcal:`), mis sondas lo comparten.
