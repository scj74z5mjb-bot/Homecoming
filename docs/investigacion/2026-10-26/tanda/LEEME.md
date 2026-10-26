# Tanda del lunes · 26 oct 2026

Página para Wilmer con 4 preguntas (`index.html`, fotos en `fotos/`, rutas relativas). No está publicada: la publica quien coordina después de la revisión independiente.

| # | Pregunta | Recomendada | Por qué, en una línea |
|---|---|---|---|
| 1 | Choques, punto 1 (70-Q1): con el PRO, ¿la frase del ✓ sale del consejo del recorrido? | Sí | Con el PRO la frase sale dos veces; con «Sí», una. |
| 2 | Barritas de «Tu mes»: A para todos, B solo con el PRO | B | Sin el PRO, 2 de las 4 barritas no tienen número. |
| 3 | Hojas de Ajustes: A hoja abajo con Ajustes atrás oscurecido, B ventanita al centro | A | Es la hoja de toda la app; solo deja de esconder lo de atrás. **Sin regla de 24 h.** |
| 4 | «¿Ya pagaste?» binario: A «Recordame» vuelve en 2 días, B hojita 1/2/3 días, C «Todavía no» | A | Su idea con un toque, sin hojita. «Sí» queda como su 2 B·a en las tres. |

## De dónde sale cada foto
Todas a 440×956 CSS px (880×1912 o más alto, escala 2), Chromium 1194, `es-CR`, hora de Costa Rica, reloj fijo. Datos: los de ejemplo de la app (`loadDemo('base')`, salario ₡1,450,000, lo básico ₡800,000, día de pago 24, ahorro ₡60,000), nombre «Ana», sin tarjetas de instalar ni de copia. En todas se escondió el control «Más abajo» y el aviso («Logro nuevo…»); en la app real salen.

| Foto | Rama y commit | Qué se cambió (solo en la página abierta, el archivo no cambia) |
|---|---|---|
| `q2-pro` | `proto/v770` @ `c6fc96e` | Nada. 28 oct; un pago anotado (Tarjeta BAC), ₡30,000 apartados el 25, PRO prendido con 3 gastos (₡180,000 y ₡45,000 de lo básico, ₡12,000 de gustos). Barras: 28.1 %, 26.9 %, 50 %, 29.1 %. |
| `q1-consejo-hoy` | igual | Nada: paso 2 de 2 del recorrido de Tu plata, con el PRO. |
| `q1-consejo-si` | igual | **Maqueta:** `I18N.es.ct_mn2_b` = «Lo que te llega, menos lo que sale, es lo que te queda.» |
| `q2-sinpro` | igual | Nada: el mismo estado con `S.pro.on=false`. |
| `q2-a-sinpro` | igual | **Maqueta:** sin el PRO, con `pfBar` agregada solo a «Tus deudas» (26.9 %) y «Ahorro de emergencia» (50 %), con los números de `proBars()`, que no usan gastos del PRO. |
| `q3-video-antes`, `q3-video-hoy` | video de Wilmer (21 oct 15:00Z, `uploads/hearth/06a9d5bd…`, 1320×2868, 6.5 s) | Cuadros a 0.3 s y 1.9 s, a 660 px de ancho. |
| `q3-a-dia`, `q3-a-noche` | `proto/v7661` @ `19f379c` | **Maqueta:** CSS `body.set-dato .set-scr .set-rows{visibility:visible}` y `.shade` más oscuro (`rgba(10,12,18,.55)`; el de hoy casi no se ve de noche). Hoja «Horas que trabajás a la semana». |
| `q3-b-dia`, `q3-b-noche` | igual | **Maqueta:** lo de A más la hoja al centro (`top:50%`, ancho mín(330 px, 100 % − 48 px), esquinas de 20 px, sin manija). |
| `q4-*` (9) | `proto/v770` @ `d4dcacb` | Copiadas de `docs/investigacion/2026-10-21/yapagaste-binario/fotos/` (script `tomar.py` de esa carpeta). La banda azul de cada una dice si es maqueta; la tarjeta, el aviso y la hojita no existen en la app. |

Scripts en `scripts/` (corren sobre worktrees del scratchpad; las rutas son de esta sesión): `ajustes.py` (fotos de la 3 y barrido), `tumes.py` (fotos de la 1 y la 2), `medir.py` (la página), `fallar.py` (la medición puede fallar). Salidas en `ajustes.json` y `tumes.json`.

## Lo que comprobé
- **Frase del ✓ (pregunta 1):** en `proto/v770`, `mn_o_hint` sale en «Tu mes» solo si `PB` existe, y `PB` sale de `pfReady()` = PRO prendido **y** lo básico > 0 **y** lo que te llega > 0 (además va dentro de `e>0`). Corrido: con el PRO y lo básico en 0, `pfReady=false`, sin frase y sin barras. El consejo (`ct_mn2_b`) la trae siempre. Al construir el «Sí», el cambio del consejo tiene que mirar `pfReady()`, no `proOn()`.
- **Barritas (pregunta 2):** `proBars()`: lo básico = gastos del PRO de grupo básico ÷ lo básico; deudas = Σ(pagado + parte) de `monthPayments()` ÷ deudas; ahorro = lo apartado desde el último día de pago ÷ ahorro al mes; lo que te queda = gastos del PRO ÷ lo que te queda. Sin el PRO no hay gastos anotados: 2 de 4 sin número.
- **Hojas que esconden el fondo (pregunta 3):** la única regla es `body.set-dato .set-scr .set-rows{visibility:hidden}` (spec 6l T4d, a propósito: «el rótulo no sale dos veces»), puesta por `openSheet` solo con Ajustes en pantalla completa y una hoja `set:*`. Barrido corrido en `proto/v7661`: esconden las filas «Cómo te llamo», «Lo que te llega al mes», «Horas que trabajás a la semana», «Lo básico al mes», «Día de pago», «Ahorro al mes», «Idioma» y «Tema» (8); no las esconden «Moneda» ni «Más». «Tu respaldo» no sale sin `HC_RESPALDO`; por la regla (`^set:`) no escondería. En las pestañas (Pagos de este mes, una deuda, Lo que te llega desde Tu plata, Lo básico, Historial de pagos) el fondo se queda: ninguna pone `set-dato`. La misma regla está en `proto/v770`.
- **Avisos (pregunta 4):** ni `proto/v7661`, ni `proto/v770`, ni `app/sw.js` usan `Notification`, `pushManager` ni `showNotification`. Lo que existe es el `.ics` («Recordármelos en el calendario», `downloadReminders`). «Recordame» solo puede volver al abrir la app.
- **Choque de la 4 con la 2 B·a:** en la tanda del 21 oct (letras «1 B2 · 2 B·a · 3 D · 4 B», 09:24:13Z) la 2 era «¿Qué hace “Sí”?» y Wilmer eligió B (abre «Pagos de noviembre»). Un «Sí» que solo cierra es la C de esa pregunta. La página lo dice y deja «Sí» igual en las tres opciones.
- **La página:** a 440, 390 y 320 px, claro y oscuro: sin desborde horizontal, fondo explícito, sin errores de consola, todas las fotos cargan; elegir letras cambia la respuesta («1 Sí · 2 A · 3 A · 4 C»), Copiar la pone en el portapapeles, la foto se agranda y se cierra. La medición de desborde falla con una cajita de 500 px a 320 (`fallar.py`: 10 elementos).
- Miré cuadro por cuadro el video (20 cuadros a 3 por segundo) y las 11 fotos de `yapagaste-binario`.

## Lo que no comprobé
- Nada en iPhone ni en el visor de claude.ai. Copiar en Safari (con la caída a seleccionar) no está probado.
- Las maquetas de la 3 con el teclado abierto.
- La letra angosta: las fotos son con la letra del contenedor.
- `/mnt/project-files/.notes/inputs.md` no existe; no había notas de archivos subidos que leer.
- Hallazgo de las fotos de la 4 (A): el 1 nov la tarjeta y «Tu próximo pago» piden lo mismo. Está dicho como costo de la A; no está pensado cómo arreglarlo.
