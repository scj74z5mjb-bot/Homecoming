# Adversario · F5 Ajustes B (prototipo proto/union)

Comparado contra la v7.51 (`v751.html`, rama claude/dreamy-faraday-wt46rh). Scripts: `adv1.py` (320 día/noche, puertas, valores sin guardar), `adv2.py` (respaldo encendido con servidor/local.mjs, moneda, segundo teléfono, ejemplo, borrar todo, rescate), `adv3.py` («Cambiar» desde el recibo, Escape, atrás, inglés a 320), `adv4.py` (recargar, atrás en la clave, respaldo que falla). Chromium 1194, 320 × 568.

## Veredicto
No encontré nada que bloquee y sea del prototipo. Todo lo que estaba en Ajustes de la v7.51 sigue alcanzable: nombre, idioma, tema, los 5 números, Guardar, moneda, 4 ejemplos, respaldo (activar, código, clave, rotar, apagar, borrar copia), descargar, CSV, restaurar, recorrido y Borrar todo. Con el respaldo encendido, moneda, ejemplo, borrar todo y rescate dan **exactamente los mismos valores** en el prototipo y en la v7.51.

## Lo que pasó (valores leídos)
- 320 día y noche: idioma y tema a la vista al abrir (5/5 botones dentro de la pantalla); 0 desbordes en Ajustes y en Más, también en inglés. Ajustes pasa de 2513 a 1085 px de alto.
- «Borrar todo y empezar de cero» es el último botón de Más, 44 px, rojo: 6,2:1 de día (#B3261E sobre #FBF8F1) y 5,6:1 de noche (#F08A82 sobre #272E3D), como dice el spec.
- Atrás del navegador y Escape: Más → Ajustes → cerrado. Tu respaldo → Ajustes → cerrado.
- «Cambiar» del salario en «Te quedan…»: abre Ajustes con el foco en el salario; Guardar vuelve al recibo con el número nuevo (₡41,292 → ₡591,292). Igual que la v7.51.
- Respaldo: activar desde «Tu respaldo ›» a 320 funciona; moneda $ desde Más sube (ver 2) y el teléfono B la recibe; Borrar todo pide la confirmación con respaldo («La copia cerrada sigue en el servidor…»), apaga el respaldo y vuelve a la bienvenida; con la clave se recupera todo. Mismo resultado en las dos versiones.
- Atrás en la hoja de la clave (antes de confirmar): en el prototipo vuelve a «Tu respaldo» sin activar nada; en la v7.51 cerraba todo. Mejor, sin riesgo (nada se activa antes de confirmar).
- Sin errores de consola del prototipo (el 404 de la prueba de unión sale igual en la v7.51).

## Hallazgos del prototipo
1. **MENOR · el respaldo que falla ya no se ve en Ajustes.** Con el respaldo encendido y el servidor caído, `syncStatus()` = «No se pudo respaldar. Se intenta de nuevo solo.». En la v7.51 esa frase salía en Ajustes (`#syncSt`); en el prototipo la puerta «Tu respaldo ›» no dice nada y solo se ve entrando. El spec pide «sin estado» por el apagado (no ofrecer «Conectar otro teléfono»); el error con el respaldo encendido es otra cosa. Decide Wilmer si la puerta muestra solo el error. Capturas: `proto-ajustes-respaldo-fallando-320.png`, `proto-tu-respaldo-fallando-320.png`, `v751-ajustes-respaldo-fallando-320.png`. Reproducir: `adv4.py`.
2. **MENOR · lo que escribiste sin guardar se pierde al tocar «Más ›» o «Tu respaldo ›».** Escribís 987654 en el salario, tocás «Más ›» y volvés: el campo dice 1450000 otra vez, sin aviso. La v7.51 ya lo perdía al tocar idioma, tema o moneda (las tres siguen igual en el prototipo); lo nuevo son las dos puertas. Lo pesa que la puerta queda justo debajo de Guardar. Reproducir: `adv1.py` (`unsaved_after_more`, `unsaved_after_sync-sheet`).
3. **MENOR · la razón que da el spec para «sin estado» no calza con la hoja.** 6l F5 dice que la puerta no lleva estado porque el spec no ofrece «Conectar otro teléfono» a la beta, pero detrás, con el respaldo encendido, la hoja ofrece «Conectar otro teléfono» y «Tengo un código o una clave». Ya era así en la v7.51; lo único nuevo es la frase del spec. Captura: `proto-tu-respaldo-fallando-320.png`.
4. **MENOR · la clave `set_sync_h` («Tu respaldo» como título) quedó sin usar** en el diccionario (0 usos; ahora el título es `set_sync_door`). No rompe nada.

## Lo que ya pasaba en la v7.51 (no es del prototipo)
- **Cargar un ejemplo con el respaldo encendido le pisa los datos al otro teléfono.** A carga «Tarjeta, préstamo y carro» → sube (ver 3) → B pierde «MiTarjeta» y queda con los datos del ejemplo, sin la marca de ejemplo (`S.demo` no viaja). El texto de Más solo habla del archivo de respaldo. Idéntico en las dos versiones (`adv2.py`). Ya está en Pendientes (decisión de Wilmer: datos de ejemplo y restaurar con el respaldo encendido); lo dejo anotado porque Más lo deja a dos toques. Si se califica, BLOQUEA para ofrecer el respaldo a la beta, no para el prototipo.
- Borrar todo vuelve el tema a «Auto» (el idioma sí se queda). Lo mismo en las dos.
- Después de rescatar con la clave el nombre no vuelve (`name` no está en SH_KEYS). Lo mismo en las dos.
- Recargar con una hoja abierta deja entradas de historial vacías: el primer «atrás» no hace nada visible y el segundo sale de la app. En el prototipo hay una entrada más si Más estaba abierta (4 contra 3).
- El aviso «Logro nuevo» queda sobre la hoja a 320 (capturas de la noche).

## Capturas
`proto-dia|noche-ajustes-arriba|abajo.png`, `proto-dia|noche-mas-arriba|abajo.png`, `proto-dia|noche-respaldo.png`, `proto-moneda-dolar-320.png`, `proto-ejemplo-confirma-320.png`, `proto-borrar-confirma-320.png`, `proto-tras-borrar-320.png`, `proto-en-mas-320.png`, `proto-en-ajustes-abajo-320.png`, `proto-cambiar-salario-320.png`, y sus pares `v751-*`.
