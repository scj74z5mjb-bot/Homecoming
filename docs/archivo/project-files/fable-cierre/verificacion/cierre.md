# Verificación del grupo «cierre» (P059, K062, P124, P047)

9 nov 2026. Solo lectura. Informe atacado: `/mnt/project-files/fable-cierre/analisis/cierre.md`.

## Hechos: qué comprobé

Se sostienen (abrí la fuente o lo medí):
- Producción en v7.16 (`nacatamal` y `main--` dan `homecoming-v7.16`); `origin/main` = 3ab95358.
- `beta-prueba` en v7.111 (49e133fd); v7.112 sin subir (`sw.js:2`).
- 2351 / 1 commits entre main y beta-prueba; merge-base f4146a12; lo propio de main es una línea de README.
- beta-prueba no es ancestro de proto/v7112 (70 / 73). PR #1 abierto desde dreamy-faraday (542 propios).
- `netlify.toml` idéntico en las tres; `index.html:939` `BETA=true`; spec 1795, 1870, 2213 dicen lo citado.
- 27 filas frenan (18 abierto, 8 en curso, 1 sin comprobar); las 11 del paquete del 29 oct siguen abiertas.
- Ronda chica: 1.089.039 tokens, 11 reales (A 1, B 5, C 0, D 5).
- 12.131.589 bytes; sin el arte, 995.033 en 4388 líneas. Sin etiquetas; `beta--` da 404; ESTADO.md no está en proto/v7112.
- P006 y P007 sí están en las preguntas del domingo (`/mnt/project-files/app/preguntas-domingo/LEEME.md`).

Corrijo:
1. **noindex.** El spec no lo da por puesto: 1550 y 1555 dicen que *falta* (medido 6 oct) y que entraba en v7.57. Solo 2213 lo dice en presente. Es un compromiso sin cumplir, igual que `presupuesto.html` (U1 pruebas 3 y 6 fallan hoy, sigue 200).
2. **Candado.** Es cierto en las copias de `claude/tablero` y dreamy-faraday, pero proto/v7112 y beta-prueba no traen `.claude/settings.json`. Además el `matcher` es solo `Bash`: unir con la herramienta de GitHub (merge_pull_request, push_files) no lo dispara.
3. **9 hilos.** De los 9 sin resolver, uno es este mismo hilo de cierre y 4 ya están en «done» (solo falta resolverlos). Quedan 2 trabados (Lista única, Carro de noche) y 2 trabajando.

Lo nuevo que encontré:
- 3ab95358 (README de main) la hizo la cuenta de Wil desde la web de GitHub («Update README.md»). Ya usó GitHub web: baja la duda de si puede unir un PR.
- El repo es privado: el otro LLM de Wil no puede leer el commit por enlace.
- main no tiene `netlify/functions` ni `package.json`. Con el árbol de la final, producción instala dependencias y publica funciones por primera vez (`/api/cal`, `sync` con la bóveda `boveda`).
- WebKit no está en el contenedor (`/opt/pw-browsers` solo tiene chromium). Los recorridos corren solo en Chromium; Wil usa Safari.

## Veredictos

**P059 · no de acuerdo.** La lista de 13 recorridos sirve. Pero «Chica» contradice lo que Wil ya pidió: «revisión gigante adversarial» (4 nov 06:04:09Z), «esfuerzo maximo, llamado ultracode» (4 nov 00:13:25Z) y «salva guarda ante cualquier problema» (00:36:06Z). Además, la ronda chica ya se hizo. Y su otro LLM (P124) no reemplaza una segunda pasada: Wil pidió las dos.
Decisión: preguntarle solo Mediana o Grande, con horas y no solo tokens, porque él ve %. Recomendada: Grande, si su % semanal alcanza (CLAUDE.md regla 12: «el costo no importa»). Correr a esfuerzo máximo. Escribir los recorridos ya, en paralelo con lo que falta construir; no hay que esperar a la versión final. Decir «no comprobado en Safari».

**K062 · no de acuerdo.**
- El mecanismo choca con lo aprobado. «Árbol idéntico al probado» con `git diff U F` vacío no puede cumplirse con `BETA=false`, que exige el spec (U4, Wil 6 oct; 1795 y 2213). Lo que va a main es F más un commit que solo cambia `BETA`. Sobre ese árbol corren U4 prueba 2 y una pasada corta.
- Por dónde entra: no hace falta preguntarle. Un PR nuevo que une Wil no cambia nada aprobado, es lo que pide el candado («que lo haga él») y GitHub le da «Revert» de un toque. Nadie usa la herramienta de GitHub para unir.
- La pregunta real para Wil es otra: qué enlace usan las 5 a 8 personas.
  - El spec (1496) dice `beta--`, con `BETA=true`, donde sale «Contanos».
  - Wil, 4 nov: «a main pensaba».
  - Si las personas usan main, `BETA=false` les quita «Contanos». Eso cambia lo que Wil aprobó el 6 oct.
- Además: el noindex no viaja a main (2213), funciones nuevas en producción, y «Publish deploy» en Netlify puede frenar la publicación automática (no comprobado).

**P124 · de acuerdo.** El orden sale de las palabras de Wil (9 nov 07:09:18Z; 4 nov 06:04:09Z). Falta un detalle: el repo es privado y Wil no tiene computadora. El texto de 1 MB tiene que estar en un archivo o una página que él pueda pasar desde el teléfono. Que su LLM lo lea: no comprobado.

**P047 · no de acuerdo.** El criterio es circular:
- P047 es una de las 27 filas, y también P059, P124 y K062.
- `PUERTA_BETA=1` frena con cualquier fila «abierto» o «en curso» (`tools/pendientes-check.sh:182`). Por eso la compuerta no puede decir ABIERTA con P047 abierta, ni antes de que K062 y P124 se cierren.

Decisión: P047 se cierra con las otras 23 filas cerradas y los 8 hilos ajenos resueltos. K062 pasa a «hecho» cuando se decide, con su evidencia. P124 se cierra después de la pasada corta. La compuerta corre al final, justo antes del «listo».

## Lo que falta
- No corrí `pendientes-check.sh`: pide `git fetch` y lo dejé así para no tocar el repo. El conteo de 27 lo hice con mi propio script.
- No leí los hilos enteros. No pude ver la protección de main (403).
- El orden de cierre no nombra P107 (la captura de Wil) ni K063 como entrada fija de la ronda. K063 tiene el inventario de 79 cifras y el informe lo menciona solo en el paso 1.
- No comprobado en Netlify real: la rama de producción, la publicación automática ni las funciones.
