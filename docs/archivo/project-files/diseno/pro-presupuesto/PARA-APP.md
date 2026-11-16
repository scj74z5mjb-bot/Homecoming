# Para App: presupuesto del PRO, lo que Wil eligió (28 oct 2026)

Diseño entrega. App escribe primero el spec, después las pruebas y la cuenta revisada, y por último construye (regla 1). No hay código de Diseño en `app/`.

## Decisiones de Wil (con hora)
| Hora (UTC) | Pregunta | Elección |
|---|---|---|
| 06:15:18Z | ¿Qué forma? | **B · cajitas por grupo** (escrito: «B y recuerda que si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior») |
| 06:16:05Z | ¿Dónde va el color que elige la persona? | **Las dos**: deudas y grupos de gasto; la barra grande de arriba queda azul |
| 06:25:43Z | ¿Qué pasa con lo que sobra? | **Arranca limpio** (escrito: «ok, entonces arranca limpio»): cada mes empieza con el mismo monto por grupo |
| 06:27:16Z | ¿Colores del anillo para los grupos? | **Otros colores** (escrito: «usemos la C primero…») |
| 06:42:29Z | ¿Qué colores? | **C · paleta nueva** |
| 06:51:27Z | ¿Qué grupos al empezar? | **Los 5 de B**: Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos. Deudas y ahorro siguen en su lugar de la app. 06:51:48Z pidió ver qué traen otras apps; se le contestó con fuentes |
| 06:54:49Z–06:55:08Z | ¿Qué pasa con lo que no calza? | **«Otros» como fila sin monto** (reemplaza «Sin grupo»): debajo de las cajitas sale «Otros este mes ₡X» solo si se anotó algo; suma al total. Cada grupo se puede renombrar en «Cambiar montos y colores», sin pedírselo a la persona |

## Qué se construye (ver `opcion-B.jpg` y `colores-B-contra-C.jpg`)
1. **Tarjeta «Lo básico este mes» en Tu plata:** número grande con lo que te queda del mes, «te quedan de ₡X», barra total en el azul de la app (`--cta`), y una cajita por grupo (`.cajitas.papel`): punto de color, nombre, lo que le queda, «de ₡X» y su barrita del color del grupo. La sexta cajita, «Lo básico al mes», lleva a «Cambiar montos y colores».
2. **Tocar una cajita** abre la hoja del grupo: «Te quedan ₡X de ₡Y», barrita, campo «¿Cuánto gastaste?», «Anotar en {grupo}», «Lo último» y «Ver los N gastos». Anotar: 2 toques y el monto.
2b. **«Otros»:** se elige al anotar (desde «Anotar un gasto» u otra entrada sin grupo). Sin cajita ni monto propio; una fila debajo de las cajitas, solo cuando tiene algo.
3. **Si te pasás:** la cajita muestra «−₡X» y «te pasaste» en negrita; la barrita queda llena en el color del grupo.
4. **«Cuánto va a cada grupo»:** el nombre de cada grupo se puede tocar para cambiarlo; un campo por grupo, con un botón de color de 48 px a la izquierda; abajo la suma «Lo básico al mes»; «Guardar».
5. **«Color de {grupo}»:** 5 círculos con su nombre debajo (Dorado, Verde, Rosado, Celeste, Violeta), el elegido con borde de 3 px en `--text`, una cajita de muestra y «Listo». El azul no se ofrece.
6. **Tocar «Lo básico» en Hoy y «Anotá lo que gastás»** deberían llevar a esta tarjeta. Hoy abren la hoja de siempre y la del PRO sin presupuesto. Es propuesta de Diseño; confirmalo en el spec.

## Colores de los grupos (paleta C), por grupo al empezar
| Grupo | Nombre del color | Día | Noche |
|---|---|---|---|
| Casa | Dorado | #A77612 | #B17F21 |
| Comida | Verde | #297A4F | #37875A |
| Pasajes o gasolina | Celeste | #3D93BF | #2794C6 |
| Familia y salud | Rosado | #C0688E | #D06C98 |
| Gustitos | Violeta | #8867DA | #7B5FC3 |
Validados con el validador de color del skill `dataviz` (`--pairs all`, cajita #F6F1E7 de día y #202532 de noche): pasan, con aviso de daltonismo entre dorado y verde (ΔE 7,0). Por eso cada cajita y cada color llevan nombre. Son colores nuevos en la interfaz: el spec tiene que nombrarlos (hoy dice «sin colores nuevos en `:root`»).

## Deudas con su color
Wil quiere que el color que la persona elige para cada deuda vaya en sus barritas, menos en la barra principal de arriba. Eso es del carrusel de Deudas y de la pregunta que App le hizo ayer. Diseño no lo maquetó.

## Cambios al spec que esto pide
- Los 6 colores del anillo quedan solo para el anillo; los grupos usan la paleta C.
- Un solo juego de grupos (los 5 de arriba) más «Otros» reemplaza a Comida, Pasajes o gasolina, Recibos, Gustitos y «Sin grupo» de la v7.70.
- Lo que sobra no pasa al otro mes.
- Frases nuevas, para el diccionario ES/EN: «Lo básico este mes», «te quedan de {x}», «Lo que te queda en cada grupo. Tocá uno para anotar ahí.», «te pasaste», «Lo básico al mes», «Cambiar montos y colores», «Anotar en {grupo}», «Lo último», «Ver los {n} gastos», «Cuánto va a cada grupo», «Al mes. Tocá el color para cambiarlo.», «Color de {grupo}», «Se ve en su cajita y en su barrita.», «Listo», «Otros», «Otros este mes {x}» y los 5 nombres de color. Son propuestas: el texto final lo aprueba Wil.

## No comprobado
- No comprobado en iPhone. Medido solo a 440 px (Chromium, DPR 3); falta 390, 360 y 320.
- La hoja de colores no marca los que ya usa otro grupo.
- El dorado de noche y el rojo de «faltante» se parecen para daltónicos; importa solo si quedan juntos.

## Archivos
- Maquetas y notas: esta carpeta (`LEEME.md`, `opcion-B.jpg`, `opcion-B-colores.jpg`, `colores-B-contra-C.jpg`, `investigacion-apps.md`).
- Rama `claude/investigacion-finerd`, `docs/investigacion/2026-10-28/pro-presupuesto/` (script `maq.py`; con `PAL=nueva` arma la paleta C).
