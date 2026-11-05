# Hojas sin cajitas: dos versiones de cada una (5 nov 2026)

Lo pidió Wil el 5 nov a las 06:47:34Z. Quiere dos versiones sin cajitas de Pagos de este mes, Qué podés mover, Historial de pagos y ¿Cuál me conviene?. Si no lo convencen, se quedan como las hizo App en proto/v7101 (2e4776a5, spec 6ba).

Son solo maquetas. `mock.js` redefine las cuatro hojas sobre una copia de la app de proto/v7101. No hay texto nuevo: todo usa claves que ya existen. `fotos.py` saca las fotos a 440×956 (2x), de día y de noche, con los datos de ejemplo. Para Qué podés mover sube lo básico hasta que no alcance por ₡383,708, como en las fotos de App.

- Pagos de este mes. V1: «Por pagar» como titular, con «Pagaste» y una barra debajo. V2: como un recibo, con «Pagaste» y «Por pagar» al pie de la lista y una raya gruesa encima.
- Qué podés mover. V1: «No alcanza por» como titular, con el número grande. V2: el número en una fila, igual que la fila de Tu plata que abre la hoja.
- Historial. V1: «Pagaste en total» como titular y el resto en filas. V2: el titular y una barra partida en lo que bajó la deuda (índigo) y los intereses y pólizas (albaricoque), con la leyenda al lado.
- ¿Cuál me conviene?. V1: «Empezás por» y el nombre grande. V2: la frase «Tu plan empieza por {name}.» de antes y las dos explicaciones separadas por una raya.

Opinión de un revisor sin contexto (Fable): Pagos V2, Mover V1, Historial V2, Cuál V2. Regla que propone: el celeste solo marca algo que se toca o que está elegido. Esa regla choca con 6m.2 c (las cajitas celestes de las hojas solo muestran).

Sin comprobar: no se probó en el iPhone, ni a 320 o 360, ni con nombres largos.

## Lo que eligió Wil (5 nov, 07:02:39Z)
- Pagos de este mes: versión 1.
- Qué podés mover: versión 1. Pidió revisar la ilustración. Fable sin contexto: «se ve bien… no le cambiaría nada».
- Historial: versión 2.
- ¿Cuál me conviene?: versión 1 con las rayas de la versión 2. En `mock.js` es `MV=3`; la foto es `why-v1-con-rayas.jpg`.
- Para que quede igual en toda la app, falta decidir: el grupo del PRO, el álbum y el historial de una deuda (shHist), que tiene las mismas cuatro cajitas 2×2 que Historial.
