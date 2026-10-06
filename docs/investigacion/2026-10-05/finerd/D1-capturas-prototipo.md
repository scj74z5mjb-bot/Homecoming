# D1 · Capturas del prototipo v7.55

Fecha: 2026-10-05. Qué: la app que Wilmer probó (v7.55; `sw.js` dice `homecoming-v7.55`), a 390×844, de día y de noche, con los datos de ejemplo.

## Lo esencial

- 22 imágenes en `imagenes/`: 10 pantallas × día y noche, más Tu plata entera (día y noche). [V]
- Cero errores de consola y cero errores de página. Solo 20 avisos «Service Worker registration blocked by Playwright», uno por carga: los puse yo al bloquear el service worker a propósito. [V]
- «Tu mes» no existe en la v7.55. En Tu plata la lista se llama «Cuando te pagan, en este orden» (clave `mn_order_eb`). La capturé así. [V]
- «¿Cuál me conviene?» existe (clave `why_h`, la abre `shWhy()`). «¿Por qué este orden?» (`why_order_door`) es la fila que abre esa misma hoja, no una hoja aparte. [V]
- Todas pesan ≤ 400 KB (ls -l abajo). [V]
- Sacadas en Chromium de escritorio. No comprobado en iPhone. [I]

## Imágenes

Todas a 780×1688 px (390×844 con escala 2), salvo las dos de Tu plata entera.

| Archivo (día / noche) | Qué muestra |
|---|---|
| `homecoming-bienvenida-dia.png` / `-noche.png` | Primera pantalla sin datos: la casa, «Tu ritmo. Tu plan.», Empezar, «Ver con datos de ejemplo», «Ya uso Homecoming en otro teléfono», botón English. |
| `homecoming-hoy-dia.png` / `-noche.png` | Hoy: «Hola, Wilmer», «Hoy es lunes 5 de octubre.», tarjeta «Tu próximo pago» ₡140,000 Tarjeta BAC con «Ya pagué», «¿Te cayó plata extra?», arranque de «Tu deuda, en horas de trabajo». |
| `homecoming-deudas-dia.png` / `-noche.png` | Deudas: «Debés en total» ₡16,220,000 en 3 deudas, «Tu plan» ₡520,000 al mes (tus pagos ₡435,500 + lo de más ₡84,500). |
| `homecoming-tuplata-dia.png` / `-noche.png` | Tu plata, primera pantalla: «Lo que te queda» ₡41,292, por semana unos ₡9,000; arranca «Cuando te pagan, en este orden». |
| `homecoming-tuplata-completa-dia.jpg` / `-noche.jpg` | Tu plata de arriba abajo (702×5092, JPG calidad 85): la lista «Cuando te pagan» completa (lo básico, tus deudas, ahorro con «Apartado ✓», gastos del año), «¿Sabías que…?», Ahorro de emergencia, Gastos del año, Tu aguinaldo. Para esta escondí la barra de pestañas y la burbuja «Más abajo» (son fijas y en la captura larga tapaban el medio). |
| `homecoming-progreso-dia.png` / `-noche.png` | Progreso: tarrito con lentes, 58 h a casa, «Tu tarrito hacia Un mes de trabajo», 3 % del camino. |
| `homecoming-armatuplan-inicio-dia.png` / `-noche.png` | Armá tu plan, portada: «Vamos paso a paso», Empezar. |
| `homecoming-armatuplan-paso1-dia.png` / `-noche.png` | Paso 1 de 4 · Tus deudas. Con los datos de ejemplo sale «Deuda 4» y la lista «Ya anotaste» con las 3 deudas, porque ya hay deudas. No es lo que ve alguien nuevo (ver «Lo que no sé»). |
| `homecoming-cualmeconviene-dia.png` / `-noche.png` | Hoja «¿Cuál me conviene?» abierta sobre Deudas: la más cara vs. la más pequeña, sugerencia con la regla de una semana de trabajo (₡335,260), «Con tus deudas, empieza por Tarjeta BAC», Entendido. |
| `homecoming-ajustes-dia.png` / `-noche.png` | Hoja Ajustes: Cómo te llamo, Lo que te llega al mes, Horas, Lo básico, Día de pago, Ahorro al mes, Idioma, Tema, Tu respaldo, Más. |
| `homecoming-yapague-dia.png` / `-noche.png` | Hoja «Ya pagué» abierta tocando el botón real de Hoy: monto 140000 ya puesto, intereses 0, fecha, «Bajan ₡140,000 de Tarjeta BAC. Eso son 17 horas a casa.», Anotar el pago. |

![Bienvenida, día](imagenes/homecoming-bienvenida-dia.png)
*Bienvenida, primera pantalla sin datos, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Bienvenida, noche](imagenes/homecoming-bienvenida-noche.png)
*Bienvenida, primera pantalla sin datos, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Hoy, día](imagenes/homecoming-hoy-dia.png)
*Hoy, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Hoy, noche](imagenes/homecoming-hoy-noche.png)
*Hoy, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Deudas, día](imagenes/homecoming-deudas-dia.png)
*Deudas, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Deudas, noche](imagenes/homecoming-deudas-noche.png)
*Deudas, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Tu plata, día](imagenes/homecoming-tuplata-dia.png)
*Tu plata, primera pantalla, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Tu plata, noche](imagenes/homecoming-tuplata-noche.png)
*Tu plata, primera pantalla, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Tu plata completa, día](imagenes/homecoming-tuplata-completa-dia.jpg)
*Tu plata de arriba abajo, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Tu plata completa, noche](imagenes/homecoming-tuplata-completa-noche.jpg)
*Tu plata de arriba abajo, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Progreso, día](imagenes/homecoming-progreso-dia.png)
*Progreso, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Progreso, noche](imagenes/homecoming-progreso-noche.png)
*Progreso, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Armá tu plan, portada, día](imagenes/homecoming-armatuplan-inicio-dia.png)
*Armá tu plan, portada, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Armá tu plan, portada, noche](imagenes/homecoming-armatuplan-inicio-noche.png)
*Armá tu plan, portada, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Armá tu plan, paso 1, día](imagenes/homecoming-armatuplan-paso1-dia.png)
*Armá tu plan, paso 1 de 4, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Armá tu plan, paso 1, noche](imagenes/homecoming-armatuplan-paso1-noche.png)
*Armá tu plan, paso 1 de 4, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![¿Cuál me conviene?, día](imagenes/homecoming-cualmeconviene-dia.png)
*Hoja «¿Cuál me conviene?», día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![¿Cuál me conviene?, noche](imagenes/homecoming-cualmeconviene-noche.png)
*Hoja «¿Cuál me conviene?», noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Ajustes, día](imagenes/homecoming-ajustes-dia.png)
*Hoja Ajustes, día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Ajustes, noche](imagenes/homecoming-ajustes-noche.png)
*Hoja Ajustes, noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Ya pagué, día](imagenes/homecoming-yapague-dia.png)
*Hoja «Ya pagué», día · captura del prototipo v7.55 en Chromium de escritorio · [V]*

![Ya pagué, noche](imagenes/homecoming-yapague-noche.png)
*Hoja «Ya pagué», noche · captura del prototipo v7.55 en Chromium de escritorio · [V]*

Pesos (ls -l, bytes):

```
134050 homecoming-ajustes-dia.png        136502 homecoming-ajustes-noche.png
128017 homecoming-armatuplan-inicio-dia.png  127018 homecoming-armatuplan-inicio-noche.png
169683 homecoming-armatuplan-paso1-dia.png   171002 homecoming-armatuplan-paso1-noche.png
339624 homecoming-bienvenida-dia.png     338774 homecoming-bienvenida-noche.png
211435 homecoming-cualmeconviene-dia.png 212848 homecoming-cualmeconviene-noche.png
170899 homecoming-deudas-dia.png         171777 homecoming-deudas-noche.png
164689 homecoming-hoy-dia.png            165007 homecoming-hoy-noche.png
244865 homecoming-progreso-dia.png       252813 homecoming-progreso-noche.png
391349 homecoming-tuplata-completa-dia.jpg   381668 homecoming-tuplata-completa-noche.jpg
174678 homecoming-tuplata-dia.png        175503 homecoming-tuplata-noche.png
128606 homecoming-yapague-dia.png        130794 homecoming-yapague-noche.png
```

## Cómo se sacaron

Script: `/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/d1-capturas.py` (fuera del repo). Salida JSON: `.../scratchpad/d1-salida.json`.

```
cd /tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/copia/app
python3 -m http.server 8765 &        # servir la copia v7.55
cd ..; cd ..; python3 d1-capturas.py > d1-salida.json
```

Lo que hace, copiado de `pruebas/hoytest.py` y `pruebas/v734test.py`:
- Chromium en `/opt/pw-browsers/chromium-1194/chrome-linux/chrome`; contexto nuevo por captura, 390×844, `device_scale_factor=2`, `locale='es-CR'`, `timezone_id='America/Costa_Rica'`, `reduced_motion='reduce'` (para que no salgan carretes ni animaciones a medio camino), `service_workers='block'`.
- Reloj fijo: `page.clock.set_fixed_time` en 2026-10-05 10:00 hora de Costa Rica (patrón de v734test).
- Datos de ejemplo como en hoytest: `S=sample();S.onboarded=true;S.toured=true;S.name='Wilmer';S.theme='light'|'dark';S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();applyTheme()`. `S.earned` evita el aviso «Logro nuevo: Tu plan armado», que en la primera tanda tapaba media pantalla. `S.toured=true` evita el recorrido.
- Pantallas: `tab='today'|'debts'|'savings'|'progress';render()`; Armá tu plan con `wizOpen()` y un toque a `[data-action=wiz-next]` para el paso 1; `shWhy()` sobre Deudas; `shSettings()`; «Ya pagué» con un toque real al botón `[data-action=pay]` de Hoy.
- Bienvenida: carga limpia, sin datos (es lo que ve alguien nuevo); el tema sale de `color_scheme` del contexto (el tema de la app arranca en «auto»).
- Espera: 1,5 s al cargar y 2,5 s después de cada cambio.

Errores de consola: ninguno. Errores de página: ninguno. Solo el aviso del service worker bloqueado (20 veces), que provoco yo.

## Lo que no pude capturar o quedó distinto

- **«Tu mes»:** no está en la v7.55. Usé «Cuando te pagan, en este orden» en Tu plata. Si «Tu mes» es un nombre de una propuesta nueva (tarea E u otra), no está en esta copia. [V]
- **«¿Por qué este orden?»:** es la fila-puerta del paso 4 de Armá tu plan y de Tu plan; abre la misma hoja «¿Cuál me conviene?». Capturé la hoja, no la fila. [V por el código; no capturé la fila]
- **Paso 1 de alguien nuevo:** con datos de ejemplo el paso 1 dice «Deuda 4» y lista las 3 ya anotadas. El paso 1 vacío («Deuda 1») solo sale empezando sin deudas; no lo capturé porque la tarea pedía datos de ejemplo. [I]
- **Tema en Ajustes:** forcé el tema, así que la fila dice «Claro» de día y «Oscuro» de noche, no «Automático» como lo tendría alguien que nunca lo tocó. [V, abrí las dos]
- **«Más abajo»:** la burbuja aparece en Hoy, Deudas, Tu plata, Progreso y paso 1. Es como la ve Wilmer al entrar; la dejé. [V]
- No revisé una por una las 22 a ojo: abrí 14 (hoy día, deudas noche, tu plata noche, tu plata entera día y noche, progreso día, paso 1 día y noche, cuál me conviene día, ajustes día y noche, ya pagué día y noche, bienvenida noche). Las otras salen del mismo script y pesan casi igual que su par. [I]

## Fuentes evaluadas

1. Copia de la app v7.55 (`scratchpad/copia/app/index.html`, sha256 empieza 5404a83ec89406a3; `sw.js` = `homecoming-v7.55`). Qué es: lo que Wilmer probó. Publica: el proyecto. Sesgo: ninguno externo. Primaria. Abierta (sin imprimir la línea `const WEBP=`).
2. `pruebas/hoytest.py` y `pruebas/v734test.py` del repo. Qué es: cómo las pruebas cargan el ejemplo, el tema y el reloj. Primaria. Abiertas (solo grep). Sesgo: escritas para la v7.51; funcionaron igual en la v7.55. [V]
3. Chromium 1194 de Playwright. Qué es: el motor que dibujó las capturas. No es Safari: letras, fecha (`10/05/2026` sale en formato de EE. UU. por el control de fecha de Chromium) y bordes pueden verse distinto en iPhone. [I]

No consulté nada en internet.

## Hosts bloqueados

Ninguno: no usé la red.

## Lo que no sé

- Cómo se ven estas mismas pantallas en Safari de iPhone: no comprobado en iPhone. El campo de fecha en Safari usa el formato del teléfono, no `10/05/2026`.
- Si el paso 1 que Wilmer quería era el de alguien nuevo (vacío) o con datos.
- Si «Tu mes» es un nombre que Wilmer usa para «Cuando te pagan, en este orden» o algo nuevo.
- Las fuentes de letra: Chromium del contenedor puede no tener la misma letra que el iPhone; los tamaños pueden variar un poco.

## Cómo llegué aquí

- Supuse que «con los datos de ejemplo» es `sample()`, la misma función que usan las pruebas y el botón «Ver con datos de ejemplo». No comprobé que el botón cargue exactamente eso en la v7.55 (hay también `demoData(k)` para los escenarios de Ajustes).
- Pesé más que la captura sea fiel a lo que Wilmer ve: por eso abrí «Ya pagué» con el botón real (la primera vez, llamando la función directo, salía el monto vacío y «Bajan ₡0», que no es lo que ve él) y quité el aviso de logro que solo sale por cómo cargué los datos.
- Dos cosas no son como en el teléfono: animaciones apagadas (reducir movimiento) y, en Tu plata entera, la barra de pestañas escondida. Lo dije en cada caso.
- Dudas: el paso 1 con «Deuda 4»; las 8 capturas que no abrí a ojo.
- Sesgo posible: copié el patrón de las pruebas del repo y confié en él porque ya funciona; si las pruebas cargan el estado de una forma que el usuario nunca llega, las capturas heredan eso.
