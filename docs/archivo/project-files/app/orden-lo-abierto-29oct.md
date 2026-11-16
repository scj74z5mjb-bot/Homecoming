# App: lo abierto, metido en el orden (29 oct, 20:10Z)

Paquete de Tablero: `docs/tablero/paquetes/2026-10-29-lo-abierto.md` (rama `claude/tablero`, d5178e76), sección App. Cada fila que se cierre va «hecho» con su commit.

## El orden
| Paso | Versión | Qué lleva | Filas de lo abierto |
|---|---|---|---|
| 1 | v7.80.2 | «Pegar lo del banco» sin la burbuja | **Subida a beta-prueba hoy, 20:06Z** |
| 1b | (sin versión) | Orden de la casa, sin cambio visible | **Hechos (29 oct):** K008 avisos A112–A114 (830190f4), K011 prueba L mide Ajustes (0be479da), K019 spec y CLAUDE.md (33d72574), K022 imagen `window` fuera, 134 KiB menos (377abc43). **K012 no se pudo:** el entorno no me deja borrar ramas; las dos ramas no tienen nada que no esté en otra (comprobado) |
| 1c | (sin versión) | Mirados: ninguno está hecho, los tres van a tanda | K013 («toca pagar el 20» sigue sin mes; adónde va la plata al terminar), K016 (con el pago igual a los intereses el aviso dice «así la deuda crece», y no crece: `S.budget<=mi`), K026 (el ✓ de deudas usa el mes del calendario y el del ahorro el período de pago) |
| 2 | v7.81 | Pantallas completas (las 20) y el ícono nuevo (la H de la app sobre papel) | Ya construida; falta la pasada y el revisor. **P050** ícono (elegiste A, 21:49:22Z): hecho en 163d84a2. Al subirla, para ver el ícono hay que quitar la app del inicio y agregarla otra vez; en iOS eso puede borrar los datos de prueba de esa app |
| 2b | v7.81.1 | Rojo más claro en las palabras de noche (#F47C7C; el botón rojo no cambia), «en {grupo}» debajo de cada color ya usado en la hoja de colores, y arreglos de la cuenta que no cambian lo que se ve | **K007** (Wil eligió A en las dos, 20:54:14Z y 20:54:37Z; notas de Diseño `diseno/abierto-29oct/PARA-APP-rojo.md` y `PARA-APP-colores.md`), K003 (último mes sin ✓), K002 céntimos (con Revisión en xhigh; si cambia un número visible, va con pregunta) |
| 3 | v7.82 | Hojas con campos que no se cierran, total encima del teclado, nombre del grupo como texto | K006 (O2, O3, H4 y «<» con teclado) |
| 4 | v7.83 | «Lo que trae el PRO» y su tour | — |
| 5 | v7.84 | «¿Ya pagaste?» binario | P006 |
| 6 | v7.85 | Progreso, «En qué orden se van» | P005, cuando contestes la tanda |
| 7 | v7.86 | Las 16 hojas en cajitas | K025 (el número de «Por día») |
| 8 | antes de `beta` | Bienvenida (v7.72), «Lista para la beta» (v7.74), textos en español con tu sí | P010, K005 |
| — | diciembre | Tope nuevo del BCCR | P013 |
| — | después de la beta | BCCR y dólares; respaldo, abogado, parejas, nativa; peso | P012, P031, P040 |

## Preguntas para vos (tandas de máximo 4, con foto)
La de Progreso sigue abierta. Cuando la contestes, mando estas tres, una por vez:
- **Tanda A (cuentas):** K001 quincena con el alquiler el 30; K004 la pregunta del gasto del año; K016 el aviso con el pago igual a los intereses; K026 el ✓ por mes o por período.
- **Tanda B:** K017 la fila «A {name}» con ₡0; K023 lo que pidieron los revisores de la v7.70.1 y v7.70.2; K013 «toca pagar el 20» sin mes y adónde va la plata al terminar; P038 textos de error de la v7.50 y el IBAN.
- **Tanda C:** P039 «Me cayó plata extra» que reparta sola; K027 pareja con dos salarios; K025 si no entra en la de cajitas.

## Lo que no está en mis manos
- P007 (color de cada deuda en sus barritas) y P010 (Bienvenida): los marcaste «Ya se hizo». Tablero te pregunta qué viste. En el código de beta-prueba solo los grupos tienen color.
