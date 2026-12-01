# Encargo: Ajustes con grupos que se abren y se cierran, de ejemplo a maqueta probada (13 nov 2026)

Tu carpeta: `/mnt/project-files/diseno/v8-piloto/tanda2/ajustes/`. Tu puerto: 8127 (solo tuyo).

PRIMERO leé completo `/mnt/project-files/diseno/v8-piloto/tanda1/LEEME-AGENTES.md` (reglas comunes: qué es una maqueta, cómo correr con tu puerto, no tocar archivos fuera de tu carpeta, no leer la línea `const WEBP=`, reglas de la carpeta de red, no hay git). Después leé en tu carpeta `ENCARGO.md`, `MEDIDAS-ajustes.md`, `comun.js`, `medir.js`, `toques.js`, `vuelta.js`, y lo nuevo: `plegable.css`, `plegable.js`, `plegable-captura.js`, `plegable-toque.js`. Anotá `date -u` al empezar y al terminar.

CARGA DE LA MÁQUINA: hay otras pruebas corriendo. Corré UN solo proceso de Playwright a la vez y no dejés procesos de fondo al terminar.

## Qué decidió Wil (el dueño), 12 nov en la noche, hora de Costa Rica
- Ajustes va agrupado y sin el dibujo de la llave (sus palabras), con grupos que se abren y se cierran.
- Tarjeta «Solo «Tus números» abierto»: al entrar a Ajustes solo ese grupo está abierto.
- Tarjeta «Sí, esos nombres»: «Tus números», «La app», «Ayuda» (inglés «Your numbers», «The app», «Help»). «Tus datos» ya existía.
- RESUELTO 13 nov 01:59:11Z: el segundo grupo se llama «Preferencias» (inglés «Preferences»), NO «La app». Wil lo eligió en tarjeta después de ver los ejemplos. Cambialo en la maqueta (español e inglés) y medí con ese nombre.
- Lo que él vio: `pagina-plegable/` (`plegable.json` trae todo el texto; `imagenes/`). No cambiés cómo se ve sin decirlo.

## Qué hay hoy
`plegable.css` y `plegable.js` son un EJEMPLO que armó el hilo de diseño encima de `ajustes-agrupado.css/js` (que pasó `medir.js` 38 de 38). Solo tiene `plegable-toque.js` (5 pasos, 440 px, de día). Tu trabajo es llevarlo a maqueta probada y decir todo lo que encontrés. Podés cambiar `plegable.css` y `plegable.js` (guardá copia `*.antes-encargo`); no cambiés `ajustes-agrupado.css/js` ni `comun.js` salvo que haga falta, y decilo.

## Comportamiento que tiene que cumplir (y probarse)
1. Al entrar a Ajustes desde cualquier pestaña: «Tus números» abierto, los otros tres cerrados. SIEMPRE igual: si el usuario abrió otro grupo, salió de Ajustes y volvió a entrar, vuelve a esa forma. (Hoy el ejemplo NO lo hace: recuerda lo abierto mientras la página viva. Arreglalo.)
2. Mientras está en Ajustes, lo que abrió sigue abierto: al volver de una hoja (Tema, Idioma, Moneda, un dato, «Datos de ejemplo»), al cambiar tema y al cambiar idioma.
3. Tocar el encabezado abre o cierra ese grupo en su lugar. Los demás no cambian. Nada se mueve arriba del grupo tocado.
4. Encabezado: un `button` con `aria-expanded` dentro del título del grupo; el cuerpo escondido no se lee ni recibe foco; Tab llega a cada encabezado; Enter y Espacio lo abren y lo cierran; anillo de foco visible (3:1). Decí qué anuncia un lector de pantalla según el árbol de accesibilidad de Chromium (no hay VoiceOver: decí «no comprobado en VoiceOver»).
5. En inglés los tres rótulos salen en inglés (hoy la maqueta los deja en español: `vuelta.js` lo anota). Ponelos en la maqueta.
6. Ajustes abierto como hoja desde Armá tu plan (si la 7.114 lo permite: buscá cómo se llega; `MEDIDAS-ajustes.md` lo menciona): los grupos se portan igual, o decí qué pasa.
7. Con `prefers-reduced-motion` no hay animación (hoy no hay ninguna: si agregás una, que sea de 200 ms o menos y que se apague).

## Qué entregar
1. `plegable.css`, `plegable.js` corregidos.
2. `plegable-medir.js` (sale con 1 si falla), 9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440), día y noche, estados normal, nombres largos y datos propios, en la forma de entrada y con cada grupo abierto y todos abiertos: nada fuera de pantalla, cortado ni encimado; zonas de toque de 44 × 44; contraste de texto 4,5:1 (peor píxel, `contraste8.py`) y 3:1 lo que no es texto (la flecha, el anillo de foco); «no se pierde nada» con `textos-lib.js`: con todos los grupos abiertos, los mismos textos y toques que el agrupado sin plegar (diferencia permitida: ninguna); alto de la pantalla por ancho en la forma de entrada. Vela fallar y decí qué imprimió.
3. `plegable-toques.js`: con clics reales, para CADA acción de la tabla de toques de `MEDIDAS-ajustes.md`, cuántos toques desde Hoy en la 7.114, en agrupado sin plegar y en la forma elegida; y que cada fila abra lo mismo. El hilo de diseño le dijo a Wil estas cuentas hechas a mano: los 5 de «Tus números» 2/2/2; los 4 de «La app» 2/2/3; respaldo, exportar, restaurar y borrar 3/2/3; ver el recorrido 3/2/3; «Datos de ejemplo» y «Contanos» 2/2/3; cargar un ejemplo 3/3/4. Decí cuál está mal, si alguna.
4. Los puntos 1 a 7 de arriba probados con clics y teclado (`plegable-toque.js` ampliado o uno nuevo). Cada prueba vista fallar.
5. Capturas de la forma de entrada en los 9 anchos, día y noche (carpeta `capturas-plegable/`).
6. Lista de lo que habría que cambiar en la app de verdad (spec 8f 9 y 6m.13 a, claves I18N nuevas en los dos idiomas, recorrido si algún paso apunta a una fila de Ajustes que ahora puede estar escondida, botón Atrás, pruebas que buscan filas de Ajustes): buscalo y decí qué hallaste, sin arreglarlo.
7. Sección nueva en `MEDIDAS-ajustes.md` («Grupos que se abren») e informe final corto: qué hiciste, «X de Y», qué no comprobaste («no comprobado en iPhone ni en Safari»), dudas, defectos que viste, hora de inicio y fin. No inventés números.

Textos: ninguno nuevo fuera de los tres rótulos aprobados. Ninguna cifra cambia. Diseño: `SISTEMA.md` (7 tamaños, 3 radios, 4 pesos, espacios 4·8·12·16·20·24·32); Ajustes es pantalla oscura de día y de noche.

Tiempo guía: 60 minutos. Si a los 60 no terminaste, entregá lo que tengás con lo que falta dicho. No armés páginas ni imágenes compuestas: eso lo hace el hilo de diseño.
