# Carga de Homecoming v8 — medición (solo lectura)

Rama `claude/project-thread-lni42k`, commit 0ed1af8c. No toqué el repo. Todo lo que medí está en
`/tmp/claude-0/-home-user/d2b8e905-4c19-5387-b17f-460fab7f15e4/scratchpad/carga/` (lo llamo `carga/`).

## Resumen en cinco líneas

1. En la primera visita la pantalla queda vacía (fondo oscuro, sin texto ni botón) hasta que baja **todo** el `index.html`: **~49 s en 4G lento**, ~9,5 s en 4G rápido, ~173 s en 3G lento.
3. Sacar WEBP del HTML (cota inferior medida con `WEBP={}`): la bienvenida usable pasa de **50,2 s a 6,2 s** en 4G lento con CPU 4×.
4. La opción «arte a 480×360» baja a 20,7 s: ayuda, pero no arregla y pierde nitidez en pantallas de alta densidad.
5. Cada versión nueva obliga a todos a bajar otra vez 8,7 MB, aunque el arte no cambie (medido: actualizar de v7.115 a v8 = 8,72 MB).

## Cómo medí

- Servidor local que imita a Netlify: `carga/servidor.js` (brotli o gzip según `Accept-Encoding`, ETag + 304, `Cache-Control: public, max-age=0, must-revalidate`). Puerto 8301. Chromium pidió `br`; el HTML de la v8 viaja en 8 675 290 bytes (brotli 11).
- Chromium 153 (headless de Playwright), ventana 440×956, móvil, `deviceScaleFactor` 1. Perfil en disco nuevo en cada corrida (caché HTTP en disco, como un teléfono; el modo incógnito guarda en memoria y puede no guardar 13 MB).
- Red por CDP `Network.emulateNetworkConditions`: 4G rápido 9 Mbps / 165 ms; 4G lento 1,44 Mbps / 562,5 ms; 3G lento 400 kbps / 2000 ms. CPU por `Emulation.setCPUThrottlingRate`: 4× y 1×.
- **El 4× es un sustituto (el de Lighthouse) de un Android de gama media, no un teléfono real.** El 1× en esta máquina se parece más a un iPhone 17 Pro Max, pero tampoco es ese teléfono. Supongo (no lo medí) que la mayoría del público de Homecoming usa Android de gama media o baja, no un iPhone de gama alta.
- Cada caso: 5 corridas o más, mediana (mín–máx). Anoté `loadavg` antes de cada corrida (otros dos agentes usaban la misma máquina de 4 núcleos; la carga llegó a 8). Los tiempos de red casi no varían; los de CPU sí.
- Descarté 2 fases de corrida en que mi propio servidor se trabó comprimiendo un archivo nuevo (se ven en «Excluidas»). Agregué 2 corridas extra de v8 4G lento 4× para reponerlas.
- **Definición de «usable»:** el primer momento en que el botón «Empezar» (`#view section.onb-barrio [data-action=onb-next]`, lo arma `app/index.html:3537`) está en el DOM, dentro de la pantalla, con opacidad efectiva > 0,5, **y** el hilo principal está libre para correr un temporizador de 50 ms (si el hilo está ocupado, el temporizador no corre). Al final de la visita repetida toco el botón de verdad (`page.mouse.click`) y mido cuánto tarda en llegar al manejador.
- **«Quieto»:** desde DOMContentLoaded, fin de la última tarea larga (≥ 50 ms) seguida de 2 s sin tareas largas. En todos los casos dio casi igual que «usable».
- Visita repetida: mismo navegador, después de que el SW toma la página, recargar.
- Scripts: `carga/medir.js` (métricas), `carga/trazar.js` (traza CDP y cuadros), `carga/desglose.js` (bytes por bloque), `carga/desplazamientos.js` (dónde cae cada bloque), `carga/webp_parse.py` (93 entradas), `carga/uso_webp.js` (qué arte pide cada pantalla), `carga/reducir_webp.py` (480×360), `carga/hacer_copias.py` (copias modificadas en `carga/sitio/`), `carga/actualizacion.js` (costo de una actualización), `carga/bytes_resumen.py`, `carga/resumen.py`, `carga/trazas_resumen.py`. Datos crudos en `carga/raw/`.

Para repetir todo:

```
cd carga
node servidor.js sitio 8301 raw/server.jsonl &      # sitio/v8 es un enlace a app/; las demás son copias
python3 hacer_copias.py                              # sinwebp, sinarte, reducida, proxy (necesita raw/reducir_q80_webp.js)
./serie_a.sh; ./serie_b.sh; ./serie_c.sh; ./serie_d.sh; ./bytes.sh; node actualizacion.js
python3 resumen.py; python3 trazas_resumen.py; python3 bytes_resumen.py
```

## Tabla de métricas (segundos salvo donde dice; mediana (mín–máx); n = corridas)

«fin HTML» = `responseEnd` del documento. «kB página» = bytes que vio la página por CDP (sin la instalación del SW). `v8` = la rama; `v7115` = `beta-prueba`; `sinwebp`, `sinarte`, `reducida` = copias con arreglos (ver C1, C3, C6).

### Visita primera

| versión | red | CPU | n | FCP s | fin HTML s | DCL s | LCP s | usable s | quieto s | load s | hilo ocupado s | tareas largas n | tareas largas s | tarea más larga s | kB página |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reducida | 4g-lento | 1× | 5 | 1.3 (1.2–1.3) | 19.7 (19.7–19.7) | 19.9 (19.9–20.0) | 19.9 (19.9–20.0) | 19.9 (19.9–20.0) | 19.9 (19.9–20.0) | 27.2 (27.2–27.3) | 0.80 (0.73–0.88) | 2 (1–2) | 0.19 (0.12–0.22) | 0.14 (0.12–0.14) | 4046 (4046–4046) |
| reducida | 4g-lento | 4× | 5 | 1.4 (1.3–1.4) | 19.7 (19.7–19.8) | 20.7 (20.7–20.9) | 20.5 (20.5–20.6) | 20.7 (20.7–20.9) | 20.7 (20.7–20.9) | 27.7 (27.6–28.0) | 3.51 (3.12–4.30) | 3 (3–4) | 0.97 (0.85–1.12) | 0.62 (0.57–0.66) | 4046 (4040–4046) |
| sinarte | 4g-lento | 4× | 5 | 1.4 (1.3–1.4) | 2.6 (2.6–2.6) | 2.9 (2.8–3.0) | 2.8 (2.8–2.9) | 2.9 (2.8–3.0) | 2.9 (2.8–3.0) | 10.3 (10.3–10.4) | 1.17 (1.04–1.53) | 3 (1–3) | 0.35 (0.22–0.45) | 0.23 (0.21–0.32) | 966 (966–966) |
| sinwebp | 4g-lento | 1× | 5 | 1.3 (1.3–1.3) | 5.6 (5.6–5.6) | 5.7 (5.7–5.7) | 5.7 (5.7–5.7) | 5.7 (5.7–5.7) | 5.7 (5.7–5.7) | 13.1 (13.1–13.2) | 0.53 (0.50–0.55) | 1 (1–1) | 0.09 (0.07–0.09) | 0.09 (0.07–0.09) | 1506 (1506–1506) |
| sinwebp | 4g-lento | 4× | 5 | 1.4 (1.4–1.4) | 5.6 (5.6–5.7) | 6.2 (6.2–6.6) | 6.3 (6.1–6.5) | 6.2 (6.2–6.6) | 6.2 (6.2–6.6) | 13.6 (12.7–13.6) | 2.46 (2.37–2.83) | 3 (2–4) | 0.57 (0.46–0.95) | 0.39 (0.35–0.64) | 1506 (1165–1506) |
| v7115 | 4g-lento | 1× | 5 | 0.8 (0.8–0.8) | 45.3 (45.3–45.4) | 45.6 (45.5–45.6) | 50.6 (49.5–50.7) | 46.4 (46.3–46.4) | 45.6 (45.5–45.6) | 57.2 (57.1–57.3) | 2.27 (2.05–2.46) | 2 (2–2) | 0.28 (0.26–0.32) | 0.17 (0.16–0.21) | 9846 (9846–9923) |
| v7115 | 4g-lento | 4× | 5 | 0.9 (0.9–0.9) | 45.6 (45.4–45.7) | 46.9 (46.7–47.0) | 51.6 (51.4–52.2) | 47.4 (47.1–47.9) | 47.0 (46.7–48.0) | 58.6 (58.3–59.2) | 10.29 (9.20–11.77) | 11 (10–15) | 1.97 (1.73–2.13) | 0.74 (0.73–0.82) | 9846 (9829–9846) |
| v8 | 3g-lento | 1× | 5 | 4.3 (4.3–4.3) | 175.5 (175.5–175.6) | 175.9 (175.8–176.1) | 175.9 (175.8–176.0) | 175.9 (175.8–176.1) | 175.9 (175.8–176.1) | 202.2 (202.1–202.4) | 2.58 (2.16–2.95) | 2 (2–3) | 0.37 (0.31–0.50) | 0.23 (0.19–0.26) | 9289 (9282–9289) |
| v8 | 3g-lento | 4× | 5 | 4.4 (4.4–4.5) | 175.6 (175.6–175.9) | 177.5 (177.0–177.9) | 177.2 (176.9–177.7) | 177.5 (176.9–177.9) | 177.5 (177.0–177.9) | 203.4 (202.8–209.4) | 9.77 (8.18–10.91) | 31 (28–37) | 3.78 (2.86–4.17) | 1.07 (0.82–1.17) | 9276 (9276–9296) |
| v8 | 4g-lento | 1× | 5 | 1.3 (1.2–1.3) | 48.9 (48.8–49.0) | 49.3 (49.2–49.4) | 49.2 (49.1–49.4) | 49.3 (49.2–49.4) | 49.3 (49.2–49.4) | 56.6 (56.5–56.8) | 1.73 (1.56–1.83) | 2 (2–2) | 0.36 (0.32–0.43) | 0.22 (0.21–0.23) | 9282 (9282–9282) |
| v8 | 4g-lento | 4× | 6 | 1.3 (1.3–1.3) | 48.8 (48.8–48.9) | 50.2 (50.1–50.4) | 49.8 (49.7–50.3) | 50.2 (50.1–50.4) | 50.2 (50.1–50.4) | 57.2 (57.0–57.5) | 4.91 (4.73–5.07) | 10 (8–12) | 1.83 (1.55–1.97) | 0.83 (0.79–0.89) | 9282 (9276–9282) |
| v8 | 4g-rapido | 1× | 5 | 0.4 (0.3–0.4) | 8.7 (8.2–8.7) | 9.0 (8.6–9.2) | 9.0 (8.5–9.1) | 9.0 (8.6–9.2) | 9.0 (8.6–9.2) | 10.9 (10.4–11.0) | 1.31 (1.17–1.40) | 2 (2–3) | 0.40 (0.32–0.44) | 0.24 (0.21–0.25) | 9306 (9293–9349) |
| v8 | 4g-rapido | 4× | 5 | 0.4 (0.4–0.4) | 8.5 (8.3–8.8) | 10.0 (9.9–10.3) | 9.6 (9.3–10.4) | 9.9 (9.3–10.3) | 10.1 (9.9–12.2) | 11.4 (11.3–12.2) | 3.46 (3.34–4.01) | 4 (4–7) | 1.63 (1.51–1.82) | 0.89 (0.81–0.94) | 9282 (9282–9282) |

### Visita repetida

| versión | red | CPU | n | FCP s | fin HTML s | DCL s | LCP s | usable s | quieto s | load s | hilo ocupado s | tareas largas n | tareas largas s | tarea más larga s | kB página |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reducida | 4g-lento | 1× | 5 | 0.1 (0.1–0.2) | 0.2 (0.1–0.2) | 0.4 (0.3–0.5) | 0.4 (0.4–0.4) | 0.4 (0.3–0.5) | 0.4 (0.3–0.5) | 0.4 (0.4–0.5) | 0.37 (0.35–0.44) | 2 (2–2) | 0.14 (0.12–0.21) | 0.08 (0.07–0.12) | 27 (27–27) |
| reducida | 4g-lento | 4× | 5 | 0.2 (0.2–0.6) | 0.5 (0.4–0.9) | 1.6 (1.3–2.0) | 1.3 (1.1–2.0) | 1.6 (1.3–2.0) | 1.6 (1.3–2.0) | 1.6 (1.3–2.0) | 1.42 (1.31–1.82) | 4 (2–4) | 0.81 (0.63–0.96) | 0.34 (0.33–0.41) | 27 (27–27) |
| sinarte | 4g-lento | 4× | 5 | 0.2 (0.2–0.3) | 0.3 (0.2–0.3) | 0.6 (0.4–0.7) | 0.6 (0.4–0.8) | 0.6 (0.4–0.7) | 0.6 (0.4–0.7) | 0.6 (0.5–0.7) | 0.59 (0.54–0.68) | 2 (1–2) | 0.16 (0.13–0.20) | 0.11 (0.07–0.18) | 27 (27–27) |
| sinwebp | 4g-lento | 1× | 5 | 0.1 (0.1–0.1) | 0.1 (0.1–0.1) | 0.3 (0.2–0.3) | 0.3 (0.2–0.4) | 0.2 (0.2–0.3) | 0.3 (0.2–0.3) | 0.3 (0.2–0.4) | 0.28 (0.22–0.37) | 1 (0–1) | 0.07 (0.00–0.09) | 0.07 (0.00–0.09) | 27 (27–27) |
| sinwebp | 4g-lento | 4× | 5 | 0.3 (0.2–0.4) | 0.5 (0.2–0.5) | 1.3 (0.8–1.5) | 1.4 (0.8–1.5) | 1.3 (0.8–1.5) | 1.4 (0.8–1.5) | 1.4 (0.8–1.5) | 1.34 (0.81–1.49) | 3 (2–6) | 0.65 (0.31–0.72) | 0.24 (0.20–0.36) | 27 (27–27) |
| v7115 | 4g-lento | 1× | 5 | 0.1 (0.1–0.1) | 0.3 (0.2–0.4) | 0.6 (0.5–0.8) | 1.0 (0.8–1.0) | 0.7 (0.5–0.9) | 0.6 (0.5–0.8) | 0.6 (0.5–0.9) | 0.59 (0.46–0.89) | 2 (2–2) | 0.22 (0.21–0.34) | 0.11 (0.11–0.21) | 0 (0–0) |
| v7115 | 4g-lento | 4× | 5 | 0.3 (0.2–0.4) | 0.7 (0.6–0.9) | 1.9 (1.8–2.4) | 2.0 (1.9–2.5) | 2.0 (1.8–2.5) | 1.9 (1.8–2.4) | 2.0 (1.8–2.5) | 2.06 (1.90–2.58) | 3 (3–4) | 1.00 (0.93–1.39) | 0.50 (0.43–0.69) | 0 (0–0) |
| v8 | 3g-lento | 1× | 5 | 0.1 (0.1–0.1) | 0.3 (0.2–0.4) | 0.6 (0.5–0.8) | 0.6 (0.4–0.9) | 0.6 (0.5–0.8) | 0.6 (0.5–0.8) | 0.7 (0.5–0.9) | 0.58 (0.46–0.79) | 2 (2–2) | 0.25 (0.22–0.35) | 0.13 (0.12–0.21) | 27 (27–27) |
| v8 | 3g-lento | 4× | 5 | 0.2 (0.2–0.3) | 0.9 (0.6–1.0) | 2.3 (1.8–2.9) | 2.1 (1.8–2.4) | 2.3 (1.8–2.9) | 2.4 (1.8–2.9) | 2.4 (1.8–2.9) | 2.15 (1.75–2.66) | 4 (2–6) | 1.21 (0.91–1.76) | 0.53 (0.47–0.85) | 27 (27–27) |
| v8 | 4g-lento | 1× | 5 | 0.1 (0.1–0.2) | 0.4 (0.3–0.6) | 0.8 (0.7–1.1) | 0.7 (0.7–0.9) | 0.8 (0.7–1.1) | 0.8 (0.7–1.1) | 0.8 (0.7–1.1) | 0.72 (0.62–0.82) | 2 (2–3) | 0.34 (0.25–0.41) | 0.17 (0.13–0.24) | 27 (27–27) |
| v8 | 4g-lento | 4× | 6 | 0.2 (0.2–0.4) | 0.8 (0.7–1.0) | 2.3 (2.0–2.4) | 2.0 (1.7–2.5) | 2.1 (1.7–2.4) | 2.3 (2.0–2.4) | 2.3 (2.0–2.5) | 2.12 (1.96–2.20) | 4 (3–6) | 1.27 (1.09–1.49) | 0.58 (0.52–0.66) | 27 (27–27) |
| v8 | 4g-rapido | 1× | 5 | 0.1 (0.1–0.3) | 0.3 (0.3–0.4) | 0.7 (0.6–0.9) | 0.7 (0.6–0.8) | 0.7 (0.6–0.9) | 0.7 (0.6–0.9) | 0.8 (0.7–1.0) | 0.64 (0.57–0.79) | 2 (2–2) | 0.26 (0.22–0.35) | 0.14 (0.11–0.21) | 27 (27–27) |
| v8 | 4g-rapido | 4× | 5 | 0.3 (0.2–0.4) | 0.7 (0.7–0.8) | 1.7 (1.7–2.2) | 1.9 (1.4–2.2) | 1.9 (1.7–2.2) | 1.7 (1.7–2.2) | 1.9 (1.7–2.2) | 1.86 (1.69–2.06) | 3 (3–4) | 1.05 (1.05–1.11) | 0.52 (0.49–0.52) | 27 (27–27) |

Excluidas: [["v8", "4g-lento", 4, 1, "repetida"], ["v8", "4g-lento", 4, 2, "primera"]]

Carga del sistema (loadavg 1 min) por caso: reducida/4g-lento/1×: 3.10,3.18,2.25,1.91,2.18; reducida/4g-lento/4×: 7.71,8.60,6.97,6.58,6.10; sinarte/4g-lento/4×: 7.35,7.20,7.01,6.33,6.34; sinwebp/4g-lento/1×: 5.88,5.19,5.16,4.44,3.60; sinwebp/4g-lento/4×: 5.51,6.72,7.38,7.61,8.07; v7115/4g-lento/1×: 6.33,5.16,2.93,2.29,1.91; v7115/4g-lento/4×: 4.26,6.72,7.99,6.97,6.64; v8/3g-lento/1×: 7.29,2.36,3.54,2.64,0.90; v8/3g-lento/4×: 0.83,3.49,4.71,5.70,7.38; v8/4g-lento/1×: 4.46,4.66,5.37,4.96,4.79; v8/4g-lento/4×: 0.56,1.82,2.70,3.06,4.08,2.21,2.64; v8/4g-rapido/1×: 4.42,4.44,4.14,4.50,4.44; v8/4g-rapido/4×: 5.98,5.70,5.31,5.09,4.84

Clic en «Empezar» (al final de la visita repetida): reducida/4g-lento/1×: el clic llegó al manejador en 5/5, retraso mediana 3 ms (máx 4); reducida/4g-lento/4×: el clic llegó al manejador en 5/5, retraso mediana 13 ms (máx 20); sinarte/4g-lento/4×: el clic llegó al manejador en 5/5, retraso mediana 9 ms (máx 25); sinwebp/4g-lento/1×: el clic llegó al manejador en 5/5, retraso mediana 3 ms (máx 5); sinwebp/4g-lento/4×: el clic llegó al manejador en 5/5, retraso mediana 28 ms (máx 38); v7115/4g-lento/1×: el clic llegó al manejador en 5/5, retraso mediana 4 ms (máx 4); v7115/4g-lento/4×: el clic llegó al manejador en 5/5, retraso mediana 18 ms (máx 40); v8/3g-lento/1×: el clic llegó al manejador en 5/5, retraso mediana 3 ms (máx 4); v8/3g-lento/4×: el clic llegó al manejador en 5/5, retraso mediana 14 ms (máx 32); v8/4g-lento/1×: el clic llegó al manejador en 5/5, retraso mediana 3 ms (máx 7); v8/4g-lento/4×: el clic llegó al manejador en 6/6, retraso mediana 19 ms (máx 28); v8/4g-rapido/1×: el clic llegó al manejador en 5/5, retraso mediana 3 ms (máx 4); v8/4g-rapido/4×: el clic llegó al manejador en 5/5, retraso mediana 24 ms (máx 27)

### Hilo principal sin límite de red (solo CPU, primera visita, milisegundos)

Tiempo propio por tipo de evento en la traza (`carga/trazar.js`, `carga/raw/trazas_cpu.jsonl`).

| versión | CPU | n | DOMContentLoaded ms | hilo principal ocupado ms | ParseHTML ms | decodificar texto ms | script grande (EvaluateScript) ms | V8.ParseProgram ms | v8.compile ms | tarea más larga ms | loadavg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reducida | 1× | 5 | 390 (343–485) | 447 (438–506) | 176 (159–189) | 40 (37–46) | 103 (88–112) | 37 (35–43) | 20 (19–28) | 147 (133–169) | 2.28,2.09,2.00,2.41,2.41 |
| reducida | 4× | 5 | 1876 (1535–2012) | 2009 (1674–2165) | 955 (666–976) | 179 (161–227) | 643 (398–688) | 232 (146–282) | 148 (76–165) | 835 (549–868) | 2.40,2.37,2.26,2.16,2.39 |
| sinarte | 1× | 5 | 159 (133–273) | 256 (226–313) | 91 (74–107) | 11 (9–11) | 70 (54–85) | 19 (18–26) | 0 (0–0) | 81 (65–100) | 2.76,2.54,2.54,2.66,2.52 |
| sinarte | 4× | 5 | 1146 (913–1221) | 1251 (992–1312) | 424 (309–483) | 57 (37–74) | 280 (213–389) | 98 (83–136) | 55 (53–77) | 315 (244–417) | 2.22,2.68,2.87,2.80,2.65 |
| sinwebp | 1× | 5 | 317 (245–390) | 420 (351–445) | 123 (98–214) | 17 (16–19) | 92 (67–174) | 22 (22–33) | 13 (12–21) | 122 (93–197) | 2.99,2.75,2.53,2.33,2.33 |
| sinwebp | 4× | 5 | 1226 (997–1397) | 1346 (1179–1525) | 545 (482–635) | 75 (73–93) | 415 (360–460) | 135 (95–191) | 76 (48–112) | 510 (435–617) | 3.16,3.16,2.99,2.91,3.07 |
| v7115 | 1× | 5 | 522 (448–577) | 637 (621–953) | 236 (214–251) | 77 (72–90) | 94 (81–100) | 67 (56–69) | 37 (32–40) | 179 (161–190) | 3.19,3.66,3.77,3.54,3.26 |
| v7115 | 4× | 5 | 2353 (2124–2523) | 2971 (2843–3447) | 966 (913–1068) | 311 (269–343) | 397 (347–493) | 280 (241–308) | 159 (133–184) | 722 (649–800) | 2.29,2.31,2.29,3.15,3.30 |
| v8 | 1× | 5 | 674 (620–696) | 714 (690–741) | 322 (296–330) | 87 (75–96) | 158 (141–172) | 79 (71–85) | 49 (40–50) | 269 (239–283) | 2.57,2.45,2.33,2.22,2.22 |
| v8 | 4× | 5 | 2697 (2383–2946) | 2785 (2539–3049) | 1190 (1176–1452) | 340 (320–357) | 576 (510–808) | 296 (242–409) | 165 (136–231) | 989 (916–1257) | 1.29,1.35,1.64,1.59,1.58 |

### Bytes de la primera visita (registro del servidor, 4G lento 4×, 1 corrida por versión)

```
== /v8b/
  primera (página): 58 pedidos, 9.241 MB, estados {200: 23, 304: 35}; más grandes: index 8675 kB br, stk/barrio-escena-dia.webp 152 kB , stk/barrio-nube-dia-1.png 77 kB , stk/barrio-nube-dia-2.png 45 kB 
  primera (instalación del SW): 66 pedidos, 1.519 MB, estados {200: 43, 304: 23}; más grandes: stk/barrio-carro-cuerpo-noche.png 225 kB , stk/barrio-carro-cuerpo.png 165 kB , stk/barrio-escena-noche.webp 133 kB , stk/barrio-luces-noche.webp 84 kB 
  repetida: 2 pedidos, 0.000 MB, estados {304: 2}; más grandes: index 0 kB , sw.js 0 kB 
  arte de la calle pedido por la página: 57 archivos, 0.566 MB (de noche: 22, 0.000 MB)
  pedidos del index: [(200, 8675290, 'navigate', 'document', False), (304, 0, 'cors', 'empty', True), (304, 0, 'navigate', 'empty', True)]
== /v7115b/
  primera (página): 58 pedidos, 9.831 MB, estados {200: 51, 304: 7}; más grandes: index 8043 kB br, stk/barrio-carro-cuerpo-noche.png 225 kB , stk/barrio-carro-cuerpo.png 165 kB , stk/barrio-escena-dia.webp 152 kB 
  primera (instalación del SW): 66 pedidos, 0.295 MB, estados {200: 15, 304: 51}; más grandes: stk/barrio-luces-noche.webp 84 kB , stk/barrio-carro-luz-noche.png 66 kB , stk/barrio-nube-noche-2.png 40 kB , stk/barrio-nube-noche-5.png 32 kB 
  repetida: 2 pedidos, 0.000 MB, estados {304: 2}; más grandes: index 0 kB , sw.js 0 kB 
  arte de la calle pedido por la página: 57 archivos, 1.788 MB (de noche: 22, 0.816 MB)
  pedidos del index: [(200, 8042997, 'navigate', 'document', False), (304, 0, 'cors', 'empty', True), (304, 0, 'navigate', 'empty', True)]
```

Actualización de un teléfono con v7.115 instalada a la v8 (`carga/actualizacion.js`, `carga/raw/actualizacion.json`):

```
{"instalar_v7115":{"pedidos":124,"MB":10.126,"index":[[200,8042997,"navigate"],[304,0,"cors"]]},"actualizar_a_v8":{"pedidos":67,"MB":8.721,"index":[[200,8675290,"navigate"],[304,0,"cors"]]},"cachesDespues":["homecoming-v8.0-vista2"]}
```

### Qué pesa dentro de `index.html` (bytes; `carga/raw/desglose_v8.json`)

| bloque | líneas | crudo | gzip -9 | brotli 11 | v7.115 brotli |
|---|---|---|---|---|---|
| WEBP | 1 | 11,136,556 | 8,295,125 | 7,780,818 | 7,780,818 |
| V8_FLOTA_ARTE | 1 | 956,973 | 574,741 | 539,987 | – |
| js | 3888 | 696,341 | 243,677 | 195,679 | 172,084 |
| css | 2280 | 274,228 | 70,853 | 57,658 | 31,528 |
| i18n | 870 | 137,637 | 43,074 | 34,832 | 34,850 |
| JAR(svg) | 1 | 77,716 | 25,339 | 15,764 | 15,764 |
| fuentes | 2 | 65,956 | 49,540 | 49,192 | – |
| css-keyframes-carro | 4 | 53,779 | 6,673 | 4,353 | 4,353 |
| ART(svg) | 1 | 13,941 | 1,851 | 1,554 | 1,554 |
| SHAPES(svg) | 1 | 9,048 | 3,453 | 2,561 | 2,561 |
| html-body | 21 | 3,609 | 1,101 | 932 | 932 |
| head | 17 | 803 | 379 | 284 | 196 |
| **total** | | 13,426,586 | | | |

Líneas: {"style": [15, 2300], "fuentes": [913, 914], "body": 2302, "script": [2322, 7084], "i18n": [2350, 3219], "WEBP": 2341, "ART": 2340, "JAR": 4213, "FLOTA": 6524, "SHAPES": 2344}. WEBP tiene 93 entradas (`carga/raw/webp_entries_v8.txt`): 27 `pila_*` (3,40 MB), 10 `jar*` (1,12 MB), 26 `stk_*` (0,65 MB), `deudas` 0,99 MB, `wallet` 0,82 MB, y el resto. Tamaños en caracteres base64.

---

## Hallazgos

### C1 · Pantalla vacía hasta que baja todo el HTML — **bloquea la beta**


**Evidencia.**
- Cuadros de la traza (4G lento, 4×, `carga/cuadros/`): a 1,3 s se pinta un fondo oscuro liso; ese es el «FCP». No hay texto, ni logo legible, ni botón. El siguiente cuadro distinto aparece a los ~50 s y ya trae la bienvenida completa.
- Pantalla vacía (de FCP a usable, medianas): **4G lento 4×: 1,3 → 50,2 s (≈ 49 s)**; 4G lento 1×: 1,3 → 49,3 s; 4G rápido 4×: 0,4 → 9,9 s; 4G rápido 1×: 0,4 → 9,0 s; **3G lento 4×: 4,4 → 177,5 s (≈ 173 s)**; 3G lento 1×: 4,3 → 175,9 s.
- «usable» llega 0,4–1,6 s después de `responseEnd`: la red manda, no la CPU.
- `<body>` llega tras ~122 kB comprimidos (2,9 % del archivo); el fin de WEBP tras ~7,9 MB comprimidos (86 %). (`carga/raw/desplazamientos_v8.json`.)
- La bienvenida y la pantalla del nombre no leen **ninguna** clave de WEBP (Proxy en la copia `carga/sitio/proxy`, `carga/raw/uso_webp.json`). Hoy con datos de ejemplo lee 6 (`sunrise`, `pila_t5`, `jarE`, `jarF`, `jarLid`, `jarL1` = 625 kB en base64); Deudas suma `deudas` (991 kB); Progreso suma `piggy`.
- Cota inferior del arreglo, copia `sinwebp` (`WEBP={}`, HTML de 2,29 MB / 0,9 MB brotli): usable **6,2 s** (6,2–6,6) en 4G lento 4×, 5,7 s en 1×. **Es una cota inferior**: no incluye bajar el arte que después sí se necesita.


**Por qué bloquea.** Con 4G lento y un Android de gama media, la persona ve casi un minuto de pantalla oscura antes de la primera palabra. Supongo (sin dato propio) que buena parte del público cierra antes. En 3G lento son tres minutos.

**Arreglo propuesto (necesita spec y aprobación de Wilmer antes del código).** Todos los usos de WEBP terminan en un `src` de `<img>`. Entonces:
1. Guardar cada imagen como archivo (`app/arte/<clave>-dia.webp`, `-noche.webp`, `-cut.webp`) y dejar `WEBP` como un mapa de rutas (~5 kB). El código que arma `<img src="${…}">` no cambia.
2. El SW guarda los archivos de arte al instalar, **después** de que la bienvenida ya se ve (como hace hoy con BARRIO), así sigue funcionando sin internet.
3. Subir el caché en `app/sw.js`.
Ganancia medida (cota): 50,2 → 6,2 s en 4G lento 4×. Riesgo: una imagen que no esté en la caché sin internet se vería rota; hay que probarlo con «Borrar todo» sin red.

### C2 · Cada versión nueva vuelve a bajar 8,7 MB — **se arregla con C1; sola puede esperar**

**Evidencia.** El bloque WEBP es idéntico en v7.115 y v8 (mismo tamaño; mismo crudo, gzip y brotli en `carga/raw/desglose_*.json`). Aun así, un teléfono con v7.115 que abre la v8 bajó **8,72 MB** (index de 8 675 290 bytes con 200; `carga/raw/actualizacion.json`). Con WEBP fuera, una versión nueva costaría ~0,9 MB (brotli de la copia `sinwebp`).
**Dónde.** Igual que C1. **Arreglo.** El de C1: los archivos de arte que no cambian no se vuelven a bajar (ETag igual → 304).

### C3 · Los 34 objetos flotantes viajan dentro del HTML (957 kB) — **puede esperar, pero es el siguiente cuello**

**Evidencia.** `window.__V8_FLOTA_ARTE` pesa 956 973 bytes crudos, 539 987 brotli (`app/index.html:6524`, fragmento `v8/js/14-flotando-arte.js` línea 3). Sí lo usa la bienvenida (`v8/js/15-bienvenida-flotando.js` línea 59, `img()`). Con WEBP fuera, quitarlo también (`sinarte`) baja usable de 6,2 s a **2,9 s** (2,8–3,0) en 4G lento 4×.
**Por qué puede esperar.** Después de C1 la bienvenida ya sale en ~6 s; esto la baja a ~3 s.
**Arreglo.** Pasar los 34 íconos a archivos `<img src>` (se cachean aparte y bajan en paralelo), o mostrar texto y botón primero y que los objetos entren cuando lleguen. Revisar también su tamaño: el más grande es 673×701 px y el puesto grande mide 175×150 px CSS.

### C4 · La calle escondida baja ~2 MB igual — **puede esperar**

**Evidencia.** La v8 esconde la escena de la casa (`v8/css/34-bienvenida-flotando.css` línea 22: `.bz-escena{display:none!important}`), pero `bzEscena()` (`app/index.html:3560`, llamada en `:3536`) sigue metiendo 57 `<img>` de `stk/barrio-*` (día y noche). Un `<img>` con `display:none` se baja igual. Además el SW las guarda todas (lista `BARRIO`, `app/sw.js:5`). En la primera visita entre página e instalación del SW se bajan ~2,0 MB de esta calle que nadie ve (`carga/bytes_resumen.py`: 9,241 MB página + 1,519 MB SW, de los cuales 8,675 MB son el index). En 4G lento eso son ~11 s más de datos y el evento `load` llega a 57,3 s en vez de ~50 s.
**Por qué puede esperar.** Se pide después de que la bienvenida ya se ve; no la atrasa. Sí cuesta datos (plan prepago).
**Arreglo.** Si la calle no vuelve en la v8, no emitir `bzEscena()` y sacar `BARRIO` del SW. Ojo: la v7.98 (spec 6av) puso BARRIO para «Borrar todo» sin internet; eso lo decide Wilmer.

### C5 · Cada apertura vuelve a leer 13 MB, aunque venga de la caché — **puede esperar**

**Evidencia.** Visita repetida (sin bytes de red, solo 2 pedidos 304): usable **2,1 s** en 4× y 0,8 s en 1× (4G lento). Con `sinwebp`: 1,3 s y 0,2 s. Solo CPU, sin límite de red, la v8 en 4× ocupa el hilo principal **2,8 s** (2,5–3,0): ParseHTML 1,2 s, decodificar el texto 0,34 s, el script grande 0,58 s (de eso V8.ParseProgram 0,30 s y compilar 0,17 s). La tarea más larga dura ~1,0 s: un toque en ese momento espera hasta 1 s. En 1× son 0,7 s en total. Con WEBP fuera: 1,35 s en 4×.
**Dónde.** `app/index.html:2341`. **Arreglo.** El de C1.

### C6 · La opción medida «arte a 480×360» ayuda, pero no alcanza — **puede esperar**

**Evidencia.** Reencodé las 160 imágenes de WEBP con Pillow 12.3 (WebP calidad 80, `method=6`, sin cambiar dibujos; `carga/reducir_webp.py`, `carga/raw/reducir_q80.json`): el bloque pasa de 11 132 396 a 3 650 004 caracteres; el HTML queda en 5,94 MB (3,44 MB brotli). Copia `reducida`: usable **20,7 s** (20,7–20,9) en 4G lento 4× y 19,9 s en 1×. Repetida: 1,6 s en 4×.
Los tamaños originales: 45 imágenes de 1200×900, 54 de 1200×438/439, 26 de 288×288, 18 de 460×649, y otras. A 480 px de ancho, en un iPhone (densidad 3) una imagen que ocupa 400 px CSS necesita ~1200 px: se vería borrosa. No lo miré a ojo.
Con 960×720 el bloque solo baja a 7,9 MB (`carga/raw/reducir_960_q80.json`).
**Arreglo.** Hacer C1 primero. Reducir después, con tamaños por uso (no un tamaño fijo para todo) y revisando en el iPhone.

### C7 · Lo que agregó la v8 frente a la v7.115 — **puede esperar**

**Evidencia.** El HTML pasa de 12 180 962 a 13 426 586 bytes (+1,25 MB; brotli 8 042 997 → 8 675 290, +0,63 MB). WEBP es el mismo. Lo nuevo: `__V8_FLOTA_ARTE` +957 kB, CSS +135 kB, fuentes en base64 +66 kB (`v8/css/00-fuentes.css`, `app/index.html:913–914`), JS +87 kB.
En 4G lento 4×: usable 47,4 → **50,2 s** (+2,8 s); 1×: 46,4 → 49,3 s. El fondo de la primera pintura llega 0,4 s más tarde (0,9 → 1,3 s) porque ahora hay 122 kB comprimidos antes del `<body>` (antes 43 kB): CSS y fuentes crecieron en el `<head>`.
Solo CPU (4×): DOMContentLoaded 2,35 s (v7.115) → 2,70 s (v8). La diferencia es menor que el ruido entre corridas en algunos casos; la de red no.
**Arreglo.** Lo de C1 y C3.

### C8 · El SW no baja el index dos veces — **bien, pero depende de la caché HTTP**

**Evidencia.** Al instalar, `fetch('./')` (`app/sw.js:9`) salió con **304**, 0 bytes, en todas las corridas: lo saca de la caché HTTP que dejó la navegación. Instalar el SW agregó 66 pedidos (`sw.js`, `fetch('./')`, 7 de CORE y 57 de BARRIO) y entre 0,3 y 1,5 MB según cuántos dibujos de la calle ya había pedido la página (es una carrera). Total primera visita v8: **10,76 MB** (v7.115: 10,13 MB).
**Ojo.** Esto depende de que el navegador guarde una respuesta de 13 MB en su caché HTTP. En Chromium con perfil en disco sí. No sé si Safari en iOS la guarda; si no, la instalación bajaría el index otra vez (+8,7 MB). No lo pude medir.
**Ojo 2.** La red emulada por CDP en la página **no** frena los pedidos del SW (el SW quedó listo 0–2 s después de `load` incluso en 3G lento). Por eso no tengo un tiempo realista de instalación del SW; solo los bytes y la cantidad de pedidos.

### C9 · Notas sobre la medición — **informativo**

- TTFB medido por Navigation Timing: 7–39 ms en todos los perfiles. La emulación de DevTools no lo modela: en la vida real es al menos un RTT (165–2000 ms) más el tiempo de Netlify. No lo uses como dato.
- Toque en «Empezar» al final de la visita repetida: llegó al manejador en todas las corridas, con 3–4 ms de retraso en 1× y 13–28 ms en 4×.
- Las fuentes usan `font-display:block` (`v8/css/00-fuentes.css`); como están en línea no atrasan nada medible aquí.

---

## Lo que no pude medir

- **Safari / WebKit y el iPhone real.** No hay WebKit en esta máquina. No sé cómo parsea Safari un script de 13 MB ni si guarda 13 MB en la caché HTTP.
- **Un Android real de gama media o baja.** El 4× es un sustituto. Un teléfono real puede ir peor (memoria, calor) o mejor.
- **Red celular real.** La emulación de DevTools es por pedido: no tiene arranque lento de TCP, ni pérdida de paquetes, ni cambios de señal. Tampoco modela bien el TTFB. En HTTP/2 real los pedidos de la calle irían por una sola conexión.
- **El CDN de Netlify.** Usé mi servidor con brotli 11. No sé qué nivel de brotli usa Netlify ni si sirve HTTP/2 o HTTP/3 a cada teléfono; brotli 5 da 8,76 MB contra 8,68 MB, casi igual.
- **El tiempo real de instalación del SW** con red lenta (ver C8).
- **La calidad visual** de la opción 480×360: no la miré en pantalla.
- **El costo de bajar el arte después de C1** en una pantalla como Hoy (las 6 imágenes, 625 kB base64 ≈ 470 kB binario): no armé ese prototipo; la cota de C1 no lo incluye.
- La máquina estaba compartida (loadavg hasta 8). Los tiempos de CPU tienen ruido; los de red casi no.
