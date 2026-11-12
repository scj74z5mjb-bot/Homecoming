# 07-ajustes-respaldo · Tester en inglés · Settings y respaldo (v7.49, 2026-09-30)

App en inglés (`S.lang='en'`), Playwright con Chromium 1194, 390×844 (también 360 y 320), día y noche. Reloj fijo en **2026-09-30 10:00 (America/Costa_Rica)** en t1, t4–t7. En t2 (respaldo con servidor) no fijé el reloj, porque el reloj falso frena los temporizadores del respaldo; ahí la app dijo «Tuesday, September 29» por la hora real del contenedor. Para la bóveda levanté `servidor/local.mjs` con node en un puerto al azar entre 20000 y 29999, con `window.HC_API` apuntando a él. Al final lo apagué.

Scripts, JSON y capturas: esta carpeta (`t0.py`…`t7.py`, `t*.json`, `shots/`).

## Hallazgos

### 07-ajustes-respaldo-T1 · media · CONFIRMADO — Con el respaldo apagado, dos frases seguidas se contradicen: «stored on our server» y «Stored only on this phone»
- **Dónde:** Settings, bloque «Backup and other phones» y luego «Your data» (`sy_off_hint` y `data_hint`, index.html:1955 y 1876).
- **Repro:** datos de ejemplo, respaldo apagado, abrir Settings y bajar.
- **Se ve (t1.json, `390_light.text`):**
  - «Your numbers are stored locked on our server, with a key that only your phones have. We cannot open it. …»
  - dos líneas más abajo: «Stored only on this phone. Download a backup from time to time.»
- En presente, la primera frase dice que tus números **ya** están en el servidor. Con el respaldo apagado no es cierto. Una persona sin educación financiera lee dos cosas opuestas seguidas. En español pasa lo mismo («Tus números se guardan cerrados…»), pero en inglés «are stored» suena todavía más a un hecho.
- **Arreglo:** que `sy_off_hint` hable en condicional: «If you turn it on, your numbers are stored locked on our server…», y lo mismo en ES («Si lo encendés, tus números se guardan…»). Cambia texto visible: lo decide Wilmer.

### 07-ajustes-respaldo-T2 · baja · CONFIRMADO — «Remove the other phones» muestra la clave nueva con el mismo texto de la primera vez; no dice que la clave vieja ya no sirve
- **Dónde:** `sync-rot` → `shSyncKey(syncPend.r)` (index.html:2051 y 1957); textos `sy_rot_confirm` y `sy_key_h`/`sy_key_b`.
- **Repro (t2.py):** encender el respaldo, tocar «Remove the other phones» y luego «Create new key».
- **Se ve:**
  - La confirmación dice «A new key is created and the other phones stop getting changes. What they already have stays on those phones…». No dice que la clave de rescate anterior, la que la persona anotó en papel, deja de servir.
  - Después sale la misma hoja «Your rescue key / Write it on paper or keep it somewhere other than this phone…». Es la misma función con los mismos textos. Al terminar, el aviso es «Done: your backup is on.», igual que al encenderlo.
  - Alguien que ya tiene la clave anotada puede creer que es la misma y tocar «I saved it» sin copiarla. Lo frena la confirmación de los 4 últimos caracteres. Aun así, el papel viejo queda como si sirviera, y la bóveda vieja se borra (`p.old` → DELETE, :1966).
- **Arreglo:** que al rotar la hoja diga que es una clave **nueva** y que la anterior ya no sirve, y que el aviso final diga que se sacaron los otros teléfonos. Son textos nuevos en ES y EN: los decide Wilmer.

### 07-ajustes-respaldo-T3 · baja · CONFIRMADO — Si el servidor falla con internet, «Connect another phone» y «Delete my copy from the server» dicen «Offline»
- **Dónde:** `syncPair` catch (:1968) y `sync-del` catch (:2053). Los dos usan `sy_err_net`.
- **Repro (t2.py, caso `down_*`):** con el respaldo encendido, apagar el servidor local. `navigator.onLine` sigue en `true`.
- **Se ve:** tocar «Connect another phone» da el aviso «Offline. Try again when you have internet.». «Delete my copy from the server» → «Delete the copy» da el mismo aviso. La línea de estado, en cambio, dice bien: «Could not back up. It will try again on its own.»
- Es el mismo tipo de error que R4 (ui-01, el `catch` de `syncJoin`), pero en otros dos caminos que R4 no nombra. Con un servidor caído o un 5xx en Netlify, la persona revisa su wifi sin sentido.
- **Arreglo:** usar `navigator.onLine===false ? 'sy_err_net' : 'sy_st_err'` o un texto propio del servidor, como ya hace `syncNow` con `syncMsg`. Si se usa `sy_st_err`, no cambia ningún texto. Si se escribe uno nuevo, lo aprueba Wilmer.

### 07-ajustes-respaldo-T4 · baja · CONFIRMADO — Restaurar un archivo cambia el idioma (y el tema) sin avisar
- **Dónde:** `restoreFromFile`, `S=Object.assign(sample(),d)` (:1464). El archivo trae `lang`, `theme`, `tips` y `toured`.
- **Repro (t4.py, `restore_es_lang`):** con la app en inglés, restaurar un respaldo hecho con la app en español (el mismo archivo con `"lang":"es"`).
- **Se ve:** `S.lang` pasa a `es` y el aviso sale en español: «Respaldo restaurado.». La confirmación anterior, en cambio, estaba en inglés («Restore this backup? It replaces the data you have now.»). El tema también toma el del archivo.
- El caso real: la pareja le pasa su archivo, o la persona cambió de idioma después de descargarlo. Nada en el texto avisa que cambia el idioma.
- **Arreglo:** al restaurar, mantener `lang` y `theme` del teléfono, como ya hace `loadDemo` con `l` y `th`. Es un cambio de comportamiento: lo decide Wilmer.

### 07-ajustes-respaldo-T5 · baja · CONFIRMADO — En inglés, a 360 px, «Export payments (CSV)» ocupa 3 líneas, y en los dos botones de la fila el texto queda pegado a la izquierda
- **Dónde:** Settings → «Your data», fila `.btnrow` con `backup` y `csv` (:1877).
- **Medido (t6.py):**
  - A 360 px, en inglés, «Export payments (CSV)» ocupa 3 líneas y la fila mide 97 px de alto. En español son 2 líneas y 75 px.
  - A 390 px, en los dos idiomas, el texto partido queda alineado a la izquierda y no centrado. En «Download backup» hay 19 px de margen a la izquierda y 72 a la derecha. Los botones de una línea, arriba y abajo, están centrados.
- **Evidencia:** `shots/data-360-en.png` y `shots/set-390-light-2.png`.
- **Arreglo:** `text-align:center` en los botones de la fila, o acortar el texto a «Export CSV» / «Payments (CSV)». Es visual: lo decide Wilmer.

### 07-ajustes-respaldo-T6 · baja · CONFIRMADO en Chromium — «To work well on iPhone, add Homecoming to your Home Screen…» sale en cualquier navegador y también con el respaldo ya encendido
- **Dónde:** `syncBlock` (:1952–1954). Se muestra si la app no está instalada, sin mirar si el teléfono es un iPhone.
- **Se ve (t2.json, `light_block_on`):** la frase sale en Chromium de escritorio, con el respaldo encendido, encima de «Backed up a moment ago.». A una persona con Android le habla de Safari y «Share › Add to Home Screen».
- **Arreglo:** mostrarla solo con `/iP(hone|ad|od)/` en `userAgent`, que ya se usa en `downloadReminders`. Lo decide Wilmer.

## Ya reportado, visto igual en inglés (no lo cuento)
- **CSV:** encabezado «Capital» (en inglés sería «Principal») y «h» a secas (R3-07). Decimal con punto en las horas (R6-09). Nombres de archivo en español: `homecoming-respaldo-2026-09-30.json`, `homecoming-pagos.csv`, `homecoming-recordatorios.ics` (R6-05).
- **.ics:** «This month's payment: ₡55,500» con el mínimo, no con el pago de Today (R2-07). «Pay Tarjeta BAC», porque los datos de ejemplo vienen en español (R6-03 y 02-hoy-T1).
- **Datos de ejemplo y restaurar con el respaldo encendido** suben a todos los teléfonos; la confirmación en inglés no lo menciona. Espera decisión de Wilmer (R4, «Abierto de antes»).
- **«What I call you»** en Settings frente a la pregunta de la bienvenida (01-bienvenida-T5).
- **Tocar Theme, Language o Currency** borra lo escrito en Settings (R7-02).
- **«New achievement: Your plan built»** al cargar un ejemplo, y el aviso que tapa al siguiente (05-progreso-T1 y T8).

## Qué revisé sin defecto
- **Settings a 390 y 320, día y noche:** ningún elemento sale de la pantalla y ningún botón queda cortado. No hay palabras en español salvo «Español», que es el botón del idioma. Cero errores de consola (t1).
- **Encender el respaldo:**
  - La clave de 32 va en grupos de 4 y «Copy» copia exactamente lo que se ve.
  - La confirmación con 4 caracteres equivocados dice «They do not match. Check your key.».
  - Escribirlos en minúscula funciona, y el aviso final es «Done: your backup is on.».
- **Estado del respaldo en inglés:**
  - recién hecho: «Backed up a moment ago.»
  - hoy: «Backed up today at 9:00 AM.»
  - otro día: «Backed up on September 28.»
  - sin internet: «Offline: it backs up when you are back online.»
- **Conectar otro teléfono:**
  - El código de 10 va en dos grupos de 5.
  - En el otro teléfono, desde la bienvenida, el botón «I already use Homecoming on another phone» coincide con el texto de la hoja.
  - Entradas malas:
    - «abc»: «That does not look like a code…»
    - un código que no existe: «That code does not exist or has expired…»
    - 32 ceros: «We found no data with that key…»
  - El código en minúscula y con espacio funciona: llega el plan en inglés, con 3 deudas, y el aviso es «Done: your data arrived.». Usar el código dos veces da «does not exist or has expired».
- **Sacar a los otros teléfonos:** el otro teléfono, al respaldar, avisa «This phone is no longer connected to the backup.» y vuelve a mostrar «Turn on automatic backup».
- **Confirmaciones:** los textos de «Turn off», «Delete the copy», «Erase» (con y sin respaldo), «Load the sample» y «Restore» se entienden y sus botones coinciden.
- **Datos de ejemplo:**
  - Un ejemplo sin tocar se cambia sin preguntar.
  - Un ejemplo cambiado o datos propios piden confirmación.
  - El aviso es «We loaded the “Expensive card” sample.» y la app pasa a Debts.
- **Archivos:**
  - Un archivo que no es de Homecoming da «That file is not a Homecoming backup.».
  - El respaldo JSON se descarga y se vuelve a restaurar bien.
- **Moneda en $:** el .ics sale con $ y el CSV sin símbolo.
- **Nombre y borrado:** guardar el nombre pone «Hi, Anna». «Erase everything» vuelve a la bienvenida en inglés, también después de recargar.
- **.ics:** CRLF, líneas plegadas a 75 bytes, alarmas de 2 días antes y del mismo día, como dice «Adds a reminder… (2 days before and on the day…)».
- **Errores de consola en t2:** solo los 404 esperados (bóveda nueva, código inexistente) y `ERR_CONNECTION_REFUSED` con el servidor apagado. Son del navegador, no de la app. No hubo `pageerror`.

## No cubierto
- iPhone real: descarga del .json/.csv en la app instalada, apertura del .ics en Safari, gesto de atrás, teclado.
- Netlify real y la expiración de 10 minutos del código (la cubre `synctest.py`).
- Dos teléfonos editando a la vez: ya lo revisó R4.

## Cómo llegué aquí
- **Qué supuse:** que la persona anglohablante llega a Settings con datos de ejemplo y prueba cada botón en orden. El respaldo lo probé con dos y tres «teléfonos» (contextos) contra `local.mjs`, con la misma lógica que Netlify.
- **Qué pesé más:** los textos que la persona lee justo antes de decidir algo que no se deshace: encender, rotar, borrar, restaurar. Por eso T1 y T2 van arriba aunque no rompan nada.
- **Dudas:**
  - T1 puede ser una decisión de estilo: en español, «se guardan» se lee más como una descripción.
  - T4 quizá es a propósito: el archivo es una copia de todo.
  - T6 depende de si la beta es solo con iPhone.
- **Sesgos:**
  - Leo inglés como no nativo exigente: puedo marcar como raro algo que un nativo acepta.
  - Descarté cosas ya reportadas leyendo solo títulos y buscando palabras en R*.md; puede que algo de T3 ya esté en el detalle de R4 con otro nombre.
