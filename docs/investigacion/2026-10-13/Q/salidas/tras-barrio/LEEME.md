# Salidas tras la bienvenida del barrio (14 oct, tarde)

Q `c29cd37e` sin WEBP / `cdf0928e` con WEBP; publicable `f68af58c`. Chromium de este contenedor; reloj fijo donde la medida lo usa. No hay iPhone, Safari de iOS, WebKit ni visor de claude.ai.

- `q-func.txt` y `q-func-romper.txt`: las 64 comprobaciones, normal y con sabotaje (cada sabotaje tiene que fallar con la etiqueta de lo que rompe). Las líneas con sangría traen los números: dónde queda «Empezar» al abrir, los cuadros de la entrada y de la cámara, y el contraste en píxeles.
- `q-func-barrio-romper-1.txt` y `-2.txt`: las corridas con sabotaje solo de la bienvenida que se usaron para arreglar las medidas (en la 1, la entrada reventó por un sabotaje que buscaba un texto viejo, `entra?1500:0`; la 2 corre lo que faltaba). Lo que vale es `q-func-romper.txt`.
- `q-desbordes.txt` y `-romper.txt`: desbordes de todos los casos a 320/360/390, día y noche, es y en; el caso de la bienvenida ahora es `bienvenida-barrio`.
- `q-igual.txt` y `-romper.txt`: la Q contra la O y contra PF (no abre la bienvenida). En la corrida con sabotaje, «es/dark progress» salió distinta además de las 4 de siempre (en la normal es igual: algo de tiempo en Progreso; no lo toca este cambio).
- `probar_Q.txt`: la publicable servida por http y envuelta como en el visor (120 de 120). `probar_Q-copia-rota.txt`: la misma prueba sobre una copia sin `stk/barrio-perro-noche.png` y con la escena vieja en `stk/`: fallan 13 de 97, donde tienen que fallar.
- `pf-desbordes.json`: el detalle que escribe `q-desbordes` (el de la corrida con sabotaje, 0,5 MB, no se sube).

Ojo con los cuadros: en este Chromium sin GPU, animar `left` en vez de `transform` (un sabotaje) NO dio cuadros de más de 50 ms; ese defecto lo ve la medida «solo transform y opacity», no el contador de cuadros. El contador sí falla con el hilo ocupado (25 cuadros de más de 50 ms en 3 s).
