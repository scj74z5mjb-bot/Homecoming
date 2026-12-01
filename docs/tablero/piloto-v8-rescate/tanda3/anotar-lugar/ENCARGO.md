# Encargo · Dónde vive «Anotar» y qué botones repetidos se quitan (13 nov 2026, 04:17Z)

Leé primero, completos: `../../tanda1/LEEME-AGENTES.md` (reglas de los agentes, puerto y carpeta propios, nombres sin marca, «todo con su espacio») y `../../tanda2/anotar/MEDIDAS-anotar.md` (el inventario de las 7 acciones de anotar y cómo se armó la maqueta aprobada).

Tu carpeta: `tanda3/anotar-lugar/`. Tu puerto: **8130** (`HC_PUERTO=8130 bash ./con-servidor-p.sh node …` desde `v8-piloto/`, con `HC_SCRATCH` exportado). Guía de tiempo: 90 minutos. Si a los 90 no terminaste, entregá lo que haya con lo que falta dicho.

## Qué decidió Wil (sus palabras)
- 13 nov 03:28Z: «Me gusta un solo anotar… Eso nos ayuda a colapsar un montón de… Anotar que se ha tirado por toda la aplicación.»
- 13 nov 03:29:46Z, tarjeta: «Atajo ya, repetidos después». Aprobó el acceso «Anotar» en Hoy y la hoja «¿Qué querés anotar?». **Hoy no quita ningún botón.** Qué botones repetidos se van es un voto aparte, dibujado. Ese dibujo es este encargo.
- 13 nov 03:30Z: «Seguí… pensando opciones outside of the box… Quiero que sigamos innovando». Y: «Quiero que todo tenga siempre su espacio».
- Criterio de la v8: «es orden lo que siento que le falta a homecoming y demasiada competencia interna».

## El problema que hay que mostrar con medidas
Si «Anotar» vive solo en Hoy y se quita un botón de Tu plata o de Progreso, esa acción queda MÁS lejos desde su pestaña (ir a Hoy, «Anotar», fila). Por eso propongo una opción nueva: «Anotar» en la barra de pestañas, igual desde las cuatro pestañas.

## Tres versiones (nombres exactos; van así en imágenes, texto y tarjeta)
1. **«Anotar solo en Hoy»** = lo aprobado, sin cambios. Es `tanda2/anotar/` versión `anotar`. No se quita nada. Es el «antes» de todas las imágenes.
2. **«Anotar en la barra»**: un botón «Anotar» en el centro de la barra de pestañas (orden: Hoy, Deudas, **Anotar**, Tu plata, Progreso), visible en las cuatro pestañas. Abre la misma hoja «¿Qué querés anotar?», con las mismas filas. Se quitan de la vista: el acceso redondo «Anotar» de Hoy y la fila «Anotar a mano» de Tu plata. «Agregué» y «Usé» se quedan en Progreso.
3. **«Anotar en la barra, sin repetidos»**: igual que la 2 y además salen de Progreso las filas «Agregué» y «Usé» (el bloque del ahorro conserva monto, marcas, «Siguiente paso», «Entradas y salidas» y «¿Querés ahorrar? Acá te ayudo»).

En las tres se quedan siempre: «Ya pagué» de la tarjeta de Hoy (es la acción principal, D10), «Ya pagué» de las filas y hojas de deuda, «Ya lo pagué» dentro de la hoja de un gasto del año, y la fila «Lo básico» de «Tu mes» (es un renglón de la cuenta, no un botón repetido).

Los botones que salen de la vista siguen en la página, escondidos, y la fila de la hoja los toca (mismo mecanismo que `tanda2/anotar/anotar.js` usa para «Anotar un pago extra»). No cambiés ninguna función de la app.

## El botón de la barra (decisiones de diseño ya tomadas; medí y decime si alguna no cabe)
- No es una pestaña: es un `button`, nunca queda «seleccionado», no cambia de pantalla.
- Mismo dibujo que el acceso «Anotar» aprobado (el de `tanda2/anotar/`), dentro de un círculo albaricoque (`--apricot` de la app; es el color de la acción principal) de 48 px, con el rótulo «Anotar» debajo en la misma letra que los rótulos de las pestañas. Nada de «+» genérico ni emoji.
- Toque de 44 × 44 o más. 8 px o más entre su tinta y la de las pestañas vecinas, en los 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440), de día y de noche, en español y en inglés («Log»; las pestañas en inglés son más largas). Ningún rótulo cortado ni en dos renglones. Si a 320 no cabe con esa regla, mostrá el caso, proponé la salida más chica (por ejemplo círculo de 44) y medila.
- Donde hoy la barra no sale (hojas, Ajustes, bienvenida, Armá tu plan, recorrido), sigue sin salir.
- En Hoy, al salir el acceso redondo «Anotar», queda un solo acceso («Ver los N pagos del mes»). Mostrá cómo queda con lo que la base ya hace con un solo acceso; si queda un círculo solo en el centro, armá también la alternativa de fila («Ver los 3 pagos del mes ›» bajo la tarjeta, como en el diseño «Corredor» de `corredor.js`) y dejá captura de las dos.
- Sin deudas (estado vacío): hoy no hay «Anotar» en Hoy. En la barra el botón sale siempre; la hoja muestra solo las filas cuyo botón existe. Capturá ese estado.

## Nombres de las filas (segundo tema, mismo trabajo)
Armá la hoja «¿Qué querés anotar?» con dos juegos de nombres, para una imagen «Nombres de hoy» contra «Nombres propuestos»:
| Fila hoy | Propuesto | ¿Texto nuevo? |
|---|---|---|
| «Ya pagué» + línea chica con la deuda | igual | no |
| «Anotar un pago extra» | igual | no |
| «Ya lo pagué» + «Gastos del año» | «Pagué un gasto del año», sin línea chica | SÍ (EN «I paid a yearly expense») |
| «Anotar a mano» | «Anotar un gasto», sin línea chica | SÍ (EN «Log an expense») |
| «Lo básico» | igual | no |
| «Agregué» + «Ahorro de emergencia» | «Agregué a mi ahorro» (`sh_fund_add`), sin línea chica | no, ya existe |
| «Usé» + «Ahorro de emergencia» | «Usé mi ahorro» (`sh_fund_use`), sin línea chica | no, ya existe |
Comprobá en el diccionario (`$HC_SCRATCH/idx-nowebp.html`, NUNCA la línea `const WEBP=`) que «Pagué un gasto del año» y «Anotar un gasto» no existen ya con otra clave; si existe un texto equivalente, decímelo. No pintés el inglés salvo en la medida de la barra.

## Qué entregás
1. `lugar.css`, `lugar.js` (versiones 2 y 3 sobre la base de `tanda2/anotar/`; copiá lo que necesités, no cambiés nada de esa carpeta ni archivos comunes: `corredor.js`, `corredor.css`, `textos-lib.js`, `espacio-lib.js`, `motor.js`).
2. `toques.js`: tabla de toques con clics reales, **acción × pestaña de salida** (Hoy, Deudas, Tu plata, Progreso) para las tres versiones, 7 acciones. Además comprobá que cada fila abre la MISMA hoja que el botón de verdad (huella de texto), como hace `tanda2/anotar/toques.js`. Vista fallar una vez.
3. `medir.js`: 9 anchos × día y noche × español e inglés × estados normal, nombres largos, sin gastos del año y vacío. Comprueba: nada fuera de pantalla, cortado ni encimado; toques ≥ 44; contraste del rótulo ≥ 4,5:1 y del círculo y dibujo ≥ 3:1 contra la barra (peor píxel, `contraste8.py`); «no se pierde nada» contra la versión 1 con lista de permitidos EXACTA (cada texto o toque que sale o entra, con su cuenta); y «todo con su espacio» con `../../espacio-lib.js` (mínimo 8 px) en la barra, en Hoy, Tu plata, Progreso y en la hoja. Vista fallar con una falla a propósito de cada tipo.
4. Capturas en `capturas/`, nombre `<version>-<pantalla>-<ancho>-<dia|noche>[-en].png`, pantalla entera y alto completo: las tres versiones en Hoy, Deudas, Tu plata, Progreso y la hoja, a 440, 390 y 320, día y noche; la hoja con los dos juegos de nombres a 440 y 320; el estado vacío a 440.
5. `MEDIDAS-anotar-lugar.md`: la tabla de toques, las medidas, cuántos renglones o píxeles de alto gana cada pestaña en cada versión, qué habría que cambiar en la app de verdad (spec, I18N, funciones, recorrido: ¿algún paso del recorrido apunta a un botón que sale?, pruebas que tocan esos botones), lo no comprobado (iPhone, Safari, VoiceOver) y tus dudas. Al final, tu opinión en cinco líneas: cuál de las tres sirve más a una persona sin educación financiera y por qué; decí también lo que hable en contra de la opción nueva.

## Reglas
- Español de Costa Rica en lo que se ve. Nada de marcas en datos inventados.
- No armés la página para Wil ni le escribás: eso lo hago yo. No hagás commit ni push.
- Carpeta de red: barra al final en las rutas, nunca buscar en toda la carpeta, volver a leer un archivo compartido unos 10 segundos después de escribirlo.
- Una prueba tiene que poder fallar: mostrá cada una fallando una vez y guardá la salida en `datos/`.
- Informe final corto: qué hay, «X de Y» de cada prueba, lo que no cupo o no se pudo, minutos que tardaste.
