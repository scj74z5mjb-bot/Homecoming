
## Cierre (3 oct, después de las tres verificaciones de los arreglos)

**Estado:** `proto/l-cambiar` quedó en **e6f8b37**, con push después de cada commit. Hay 17 commits nuevos sobre 980269d. El caché sigue en `homecoming-v7.55` (ver «Lo que no arreglé»). No toqué `main` ni `claude/dreamy-faraday-wt46rh`.

La evidencia está en `revq/cierre/`:
- `antes-q47.txt` … `antes-q50.txt`: cada caso fallando antes de su arreglo.
- `run/q47-52-v980.out`: q47–q52 contra una copia de 980269d (`v980/`).
- `mut/`: los dos mutantes de q51 y q52, y `run/q51-m10.out` y `run/q52-m11.out`.
- `antes-esperas.txt` y `flake.py`: las esperas del respaldo con la bóveda lenta.
- `run/cazatest-*.out`: el modelo independiente contra la punta, 980269d y 475c08b.
- `suite/`: la suite completa con d6bc2b9; tourtest y cazatest, otra vez con e6f8b37.

### Commits nuevos

Cada prueba entró en su propio commit antes de su arreglo.

| Commit | Qué hace | Hallazgo |
|---|---|---|
| d5c8650 | qtest q47 | caza 1 |
| 9317623 | **Deshacer** el pago que dejó «Faltan de anotar» en cero la trae de vuelta, con lo que falta y su pago | caza 1 |
| cff7e5c | qtest q48 | verificación, cosas nuevas 1 |
| 60286d0 | Una deuda guardada **sin b0** por una versión anterior cuenta con su saldo más lo que ya le pagaste | verificación 1 |
| 4dba6b6 | qtest q49 | verificación 5 |
| 553b056 | Lo guardado de la que se fue (`onbGone`) también pasa al **nombre nuevo** al abrir | verificación 5 |
| 05d1296 | qtest q50 | caza 3 |
| e4defbd | En dólares, lo de más guarda sus **céntimos** en «Revisar mi plan» y en «Cambiar mi pago» | caza 3 |
| fff0fa8 | qtest q51: subir un saldo no trae «Faltan de anotar». Solo prueba | Sonnet 5 (m10) |
| 8dbc7a9 | qtest q52: llega un pago más alto de otro teléfono con Armá tu plan abierto. Solo prueba | Sonnet 5 (m11) y 7 |
| 1aa72c9 | Pruebas de dos teléfonos sin esperas fijas (`respaldo_y_codigo`, `unirse`) | verificación 6 |
| a8612ba | q16 con un nombre que se nota inventado | Sonnet 4 |
| 84a609a | primerusotest con la pantalla del nombre (6l N) | Sonnet 6 |
| 0e66302 | **cazatest**: «Faltan de anotar» y Armá tu plan contra un modelo que escribió otro agente | Sonnet 3 |
| d6bc2b9 | CLAUDE.md y la cabecera de qtest | — |
| e6f8b37 | cazatest guarda el detalle en `CAZA_OUT`, no en `OUT`. El corredor de la suite exporta `OUT` con su carpeta, y la prueba caía al final aunque pasaba | — |

### Qué fallaba y qué da ahora

| Caso | Con 980269d | Ahora |
|---|---|---|
| q47 a | Bienvenida 100 000; Tarjeta 60 000; «Ya pagué» 40 000 a «Faltan de anotar»; Deshacer: queda solo la Tarjeta, total 60 000 | Vuelve con 40 000 y pago 8 000, total 100 000; igual al recargar |
| q47 b | La que ya no le faltaba nada (le pagaste los 100 000): Deshacer deja la app sin deudas | Vuelve «Todas mis deudas» 100 000 con pago 20 000 |
| q48 a | Préstamo sin b0 al que pagaste 20 000; corregir la Tarjeta: vuelve con 40 000, total 100 000 | Vuelve con 20 000 (pago 4 000), total 80 000. Es lo que esperaba el verificador |
| q48 b | Datos de antes de K con la Tarjeta pagada en parte: «Faltan de anotar» 70 000, total 100 000 | 50 000 (pago 25 000), total 80 000 |
| q49 | En inglés, después de recargar volvía como «Still to write down»; sin recargar, «Faltan de anotar» | «Faltan de anotar» en los dos casos (el nombre no cambia de idioma, 6l N) |
| q50 | En $: el campo traía 5 y lo guardado pasaba de 65.41 a 65, tanto en «Revisar mi plan» como en «Cambiar mi pago» | 5.41 y 65.41 en los dos |
| q51 | Pasa | Pasa. Con el mutante m10 (el error de dedo con cualquier corrección) vuelve con 19 000 y falla |
| q52 | Pasa | Pasa. Sin la subida de `renderWiz` (m11) el paso 4 dice «Con ₡0 al mes ya empieza a bajar. Usar ₡0» y falla |

Sobre q52: es el camino que ni el revisor ni el constructor encontraron para la frase con ₡0. Pasa así: otro teléfono le cambia el pago a «Faltan de anotar» mientras este tiene Armá tu plan abierto, y se toca «‹ Atrás». La subida de lo del mes a pagos + lo de más en los pasos 4 y 5 lo evita. Por eso no la quité; ahora una prueba la exige.

### Las otras pruebas que arreglé

- **Esperas del respaldo (q10, q35, q39 y k3 de iniciotest):** ahora esperan la primera subida, el código y que el otro teléfono tenga el plan, hasta 60 s.
  - Con la bóveda respondiendo 3 s más lento, la espera fija de 3,5 s dejaba al segundo teléfono sin conectar: `"B_unido": false`. Con las nuevas conecta.
  - Frenar la CPU con CDP no lo reproduce, porque PBKDF2 corre fuera de JavaScript.
  - synctest tiene el mismo patrón y no lo toqué.
- **primerusotest:** fallaba desde 62c6c0e, cuando volvió la pantalla del nombre. Los pasos corren uno, y la parte «nombre» ahora mide 6l N: sale después de «Empezar», trae «Saltar» y saltarla lleva a «Paso 1 de 3».
  - Con 5a8901a (sin la pantalla) la parte nueva falla por valor.
  - Con la punta pasan todas sus partes: idioma, nombre, q3, recorrido, consejos y «Más abajo».
- **q16:** el nombre ahora es «Fulanita de Tal Menganita Zeta», de 30 letras (el tope). Pasa a 320, 360 y 390, de día y de noche.
- **cazatest (`pruebas/cazatest.py` + `cazamodelo.py`):** el modelo y el arnés son del agente cazador.
  - Lo que cambié al traerlos:
    - rutas, tres tandas por defecto (40 normales, 20 con pagos chicos que obligan a «Usar», 20 que terminan con «Revisar mi plan» sin tocar nada) y `assert`;
    - la regla de Deshacer (R10);
    - el control de lo de más en dólares, que ahora mira los céntimos;
    - tres diferencias que eran del arnés y no de la app: con todas las deudas en cero no hay plan (aparece dos veces), y la de la bienvenida sigue llamándose «Todas mis deudas» si nada anotado cuenta.
  - Resultados:
    - **Con la punta:** 0 de 80, dos veces.
    - **En tandas de exploración (270 escenarios):** 1 diferencia, que era del arnés (todo en cero) y ya está arreglada.
    - **Con 980269d:** 5 de 80, todas por los céntimos.
    - **Con 475c08b:** 7 de 12.
  - Arma los escenarios con clics por JavaScript (los mismos `data-action`), no con el mouse.

### Lo que no arreglé y por qué

1. **El caché (verificación 4).** Lo dejé en v7.55:
   - 475c08b nunca se publicó: ESTADO dice que el enlace de prueba tiene 5a8901a, y la tarea de publicar 6l Q sigue abierta.
   - El prototipo se publica sin service worker.
   - Subir a v7.56 choca con el nombre que el spec ya le da a la tanda de la lista 6l.
   - **Antes de publicar:** si alguna versión de v7.55 ya llegó a un enlace, hay que subirlo.
2. **Dos teléfonos: «lo borrado gana» se come lo que falta (caza 2).** Es real y viene de 475c08b, no de los arreglos.
   - **Con los números del cazador:** bienvenida 1 000 000 y Tarjeta 600 000; A paga 400 000 a «Faltan de anotar» y B corrige la Tarjeta a 100 000. Después de juntarse el total queda en 100 000, y tendría que dar 600 000: la Tarjeta más 500 000 de «Faltan de anotar».
   - No lo arreglé por tres razones:
     - cambia la regla de fusión de 6j (v7.43, syn-09) para una deuda que se calcula, y la regla 1 pide el spec primero (no puedo tocar la rama del spec);
     - el respaldo todavía no se ofrece a la beta;
     - pide dos teléfonos cambiando a la vez sin internet.
   - **Propuesta:** en la fusión, «Faltan de anotar» no se fusiona como una deuda más. Si un lado la dejó ir sola (no a mano, sin `onbNo`) y el otro la cambió, se queda, y `dropOnb` la recalcula con los pagos y lo anotado ya juntos. Si lo anotado la alcanza, se va igual. En el caso del cazador da 500 000.
   - Reproducción: `revq/trabajo-caza/sonda_sync.py`.
3. **`paidGone` dentro de `onbBack` (Sonnet 5b).** No lo quité.
   - Hace que `onbBack` decida con la misma cuenta que `dropOnb`. Sin él, la mete, `dropOnb` la saca otra vez y reescribe `onbGone` con un saldo que no es.
   - En pantalla no cambia nada; por eso ninguna prueba lo distingue.
4. **«Con ₡0…» (Sonnet 7).** Ver q52. Con la subida, la frase solo podría salir si el motor no fuera monótono; el verificador no lo vio en 4000 planes. No agregué otra guarda.
5. **El nombre en el historial (Sonnet 4).**
   - Sigue en 241cbc7, que solo está en `proto/l-cambiar`.
   - Reescribir la rama es un push forzado sobre historia ya publicada: no lo hice. Lo decide Wilmer (nunca `main`).
6. **Los 16 casos de cambiartest, campostest a1 y v750-9 (Sonnet 3).** No los revertí, por lo mismo que dijo el constructor: miden L y nombres con todas las filas tocables. En su lugar, cazatest compara Armá tu plan con «Faltan de anotar» contra un modelo independiente.
7. **El spec (Sonnet 1, verificación 7).** No toqué `claude/dreamy-faraday-wt46rh`. Abajo dejo el texto listo para pasarlo **antes** de mostrar esto a Wilmer.
8. **`revisor-entrega` (regla 12).** No puedo lanzar agentes; tiene que pasarlo quien junte esto.
9. **Puertos.** Mis servidores usaron puertos al azar entre 20 000 y 60 000. Los de la suite usan el puerto que da el sistema (`servir()` con 0: entre 32 768 y 60 999), que no choca pero puede pasar de 60 000. No lo cambié.
10. **`/home/user/Homecoming/mc2.py`.** Está sin seguimiento en la carpeta principal; no es mío y no lo toqué.

### Para Wilmer (necesitan decisión)

- **A qué deuda va lo de más (k22-04 y verificación 2).** Con bola de nieve puede ir a «Faltan de anotar», y el paso 4 dice «Te sugiero empezar por Faltan de anotar», aunque K la llama «una deuda que no existe». En la simulación de la verificación pasa en 524 de 1299 perfiles. Mandarla al final cambia el motor y mathcheck.
- **«Usar ₡1,000» puede dejar un plan de 153 meses (verificación 3).** Cumple «ya empieza a bajar». ¿Se le muestra a alguien así?
- **El error de dedo con montos chicos.** q36 B trae ₡1,000, y la variante del verificador ₡10,000. ¿Hace falta un umbral?
- **El 23 después de quitar una deuda.** Corregir la Tarjeta ₡1,000 abajo trae «Faltan de anotar» con ₡21,000, que incluye el Préstamo quitado (N 1 b dice que al quitar no vuelve).
- **900 000 o 905 000 (k22-05).** Está construido «por la diferencia», como dice el spec: 900 000.
- **Lo que se ve distinto y no tiene visto bueno (Sonnet 2).** Va primero al enlace de prueba:
  - una fila fija «Faltan de anotar» en el paso 5;
  - el paso 4 cuando hay «Faltan de anotar» y una deuda tuya;
  - «Nada por ahora» ya no sale cuando 0 no alcanza;
  - la primera fila de Ajustes baja unos 22 px;
  - «Día de pago 1» y «Horas … —»;
  - Deshacer trae de vuelta «Faltan de anotar».
- **El aviso del 23 en inglés.** Dice «“Still to write down” is back», pero la deuda conserva «Faltan de anotar» si se creó en español (el nombre no cambia de idioma). Ya era así antes del cierre.
- **El historial de la rama con un nombre que puede ser el suyo.**
- **La propuesta de fusión** del punto 2 de arriba.

### Texto para el spec

Va en 6l Q, debajo de «Arreglos de la revisión de v7.55». Hay que pasarlo antes de mostrar esto:

- **Reglas que salieron al arreglar la revisión de v7.55 (`proto/l-cambiar`, 980269d y cierre e6f8b37; esperan el visto bueno de Wilmer):**
  - Lo que le pagaste a una deuda tuya que después quitaste sigue contando como anotado. Lo de la bienvenida no cambia, así que el pago de «Faltan de anotar» en proporción tampoco.
  - Si quitás «Faltan de anotar» a mano, queda una marca que viaja en el respaldo: no vuelve en ningún teléfono.
  - Lo que sale del teléfono (lo guardado, el respaldo y el archivo) lleva el nombre de antes, «Lo que falta anotar», para que una versión anterior no la tome como deuda tuya. Al abrir pasa a «Faltan de anotar», también lo guardado de la que se fue.
  - Paso 2 cuando 0 no alcanza: la pista queda en su primera frase, sin «Si ahora no podés, poné 0». No hay texto nuevo.
  - Pasos 4 y 5: si lo que pagás al mes quedó por debajo de los pagos (llegó algo de otro teléfono con Armá tu plan abierto), sube a los pagos más lo de más.
  - Con «Faltan de anotar» y una deuda tuya hay paso 4. Lo de más puede ir a «Faltan de anotar»; queda abierto.
  - «Deshacer» el pago que dejó «Faltan de anotar» en cero la trae de vuelta con lo que falta y su pago (6e5). Si la quitaste a mano, no.
  - Una deuda guardada sin lo anotado por una versión anterior cuenta con su saldo más lo que ya le pagaste. Una deuda en 0 sigue sin contar (K1, K4).
  - En dólares, lo de más guarda sus céntimos: «Revisar mi plan» y «Cambiar mi pago» sin tocar nada no cambian el plan.
  - Ajustes: sin día de pago dice el que usa la app (1); sin horas, «—»; el valor de cualquier fila baja de renglón si no cabe.
- **Corregir** en «Reglas que salieron al construir 6l Q»: «el paso 5 puede decir ₡15,000 y guardarse ₡19,000» ya no pasa. El paso 5 cuenta «Faltan de anotar» y se guarda lo que dice; solo puede subir si llega algo de otro teléfono con Armá tu plan abierto.

### Para el registro de errores de ESTADO (regla 12)

Va en `claude/dreamy-faraday-wt46rh`, que no toqué:

| Fecha | Error | Por qué se escapó | Regla que lo evita |
|---|---|---|---|
| 3 oct | Deshacer no devolvía «Faltan de anotar» cuando el pago la dejaba en cero (desde v7.54) | Ningún caso de Deshacer probaba con la de la bienvenida | Cada regla de 6e5 (Deshacer exacto, horas, logros) se prueba también con «Faltan de anotar» |
| 3 oct | primerusotest en rojo desde 62c6c0e | Se aceptó «falla desde antes» en dos entregas | Si un cambio aprobado rompe una prueba, la prueba se pone al día en el mismo commit |
| 3 oct | Pruebas de dos teléfonos con esperas fijas (q39 cayó con la máquina cargada) | Se copió el patrón de synctest | Esperar la condición (el código, `SY.ver`), no un tiempo |

### Suite completa

La corrí con d6bc2b9, de a 3 en paralelo, y repetí tourtest y cazatest con e6f8b37. Leí cada salida y comparé todos los pares `"clave": true/false` contra la suite de 980269d (`arreglos/suite/`), con `compara.py` y `compara2.py`.

**Todas pasan:** 34 de 34 con código 0.
- **qtest:** 52 de 52.
- **cazatest:** 80 de 80. La primera vez cayó al final por `OUT`; ver e6f8b37.
- **primerusotest:** pasa. Antes fallaba.
- **Pasan también:** cambiartest, iniciotest, ntest, v751test, tourtest, todas las de v7.xx, synctest, syncfix, seguridadtest, margenestest y botonestest.
- **mathcheck:** 0 diferencias en 240, 400, 88 y 288 escenarios.
- **Diccionario:** 862 de 862, sin texto nuevo.

**Iguales a 980269d**, par por par: todas las demás. Sus «false» son los mismos que en la base; son valores que se esperan en false, como `"tapa": false`. Errores de consola: ninguno.

**Diferencias:** qtest solo suma los casos nuevos, q47–q52, y primerusotest pasa.

Otros datos:
- `achtest` «ajustes_abajo»: 97, igual que antes.
- `index.html`: 5 449 368 bytes; antes 5 443 936.
- No se corrió en esta suite: el modelo de dos teléfonos del cazador (`sync_caza.py`), que no traje.

### Correcciones a lo de arriba

- En «Arreglo 6», la primera fila de Ajustes mide **10 px** en la punta, no 9: la prueba tolera 3.
- El mensaje de 980269d dice «campostest a12»; el caso es **a5**.

### No comprobado

- **iPhone y Safari:** no comprobado. Todo corrió en Chromium.
- **VoiceOver:** no comprobado.
- **Visor de claude.ai, bóveda real de Netlify y service worker activo:** no comprobado.
- **El inglés:** solo q49 y la parte de idioma de primerusotest.
- **cazatest:** con 80 escenarios fijos por corrida. La fecha cambia cada día, así que los meses del plan cambian. Si un día falla, hay que leer el guion que guarda en `CAZA_OUT` antes de culpar a la app: así salieron las tres diferencias del arnés.

### Skills

No cargué ninguno. Son arreglos de código y pruebas, y ninguno de la lista aplica. Este informe no es un artefacto publicado.

### Cómo llegué aquí

- **Lo que más pesé:**
  - Que cada prueba nueva fallara por valor antes de confiar en que pasara: q47–q50 y cazatest con 980269d, cazatest también con 475c08b, y q51 y q52 con un mutante.
  - Los números del spec, no los de la versión de antes: Deshacer vuelve exacto (6e5) y lo pagado nunca vuelve.
- **Supuestos:**
  - Que guardar `onbGone` también cuando ya no le faltaba nada no cambia el 23. Lo que falta da 0 o menos, y q06–q10 pasan.
  - Que con el interruptor SW_DEDO apagado Deshacer puede quedarse como antes: q07 exige que no se guarde nada nuevo.
  - Que en los datos sin b0, lo pagado a una deuda en 0 no cuenta (K1, K4), aunque «lo pagado nunca vuelve» diría lo contrario. Elegí no tocar esa regla.
- **Dudas:**
  - La propuesta de fusión del punto 2.
  - Si Wilmer quiere que Deshacer funcione también con el 23 apagado. Hoy depende de `onbGone`.
- **Sesgo posible:** traje el arnés del cazador y yo mismo corregí tres de sus diferencias. Lo que corregí es solo el nombre y el caso de todo en cero; el modelo de la matemática no lo toqué, salvo R10.
