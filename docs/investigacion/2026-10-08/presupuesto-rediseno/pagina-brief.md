# Encargo: la página de decisiones del presupuesto y Progreso (8 oct 2026)

## Lo que pidió Wilmer
> «como siempre, monta el artifact y me gusta que tenga la opcion de lo que yo elija, poder copiar mis decisiones al final, simplifica mi proceso de toma de decisiones.»

También dijo:
- «no puedo entenderlo con solo texto»;
- «utilicemos todos los skills que se deban de usar a nivel de diseño y UI-UX».

Eligió «Página + maqueta final» y «Solo copiar»: la página **no** guarda las elecciones en el servidor.

## De dónde salen las decisiones
El informe `../../2026-10-05/finerd/reports/Rediseño del presupuesto y Progreso.md`, sección «Decisiones para Wilmer»: 14 decisiones con 41 opciones (1a…14x), cada una descrita para dibujarla a 390 px, más la recomendación.

**El informe está en revisión independiente al mismo tiempo que armás la página.** Por eso:
- Pasá las decisiones a un archivo de datos aparte (`decisiones.json` en la carpeta del guion), con estos campos por opción:
  - código;
  - una línea para la opción;
  - qué se dibuja;
  - si cambia texto visible (ES y EN);
  - si es la recomendada.
- La página se arma desde ese archivo. Si la revisión cambia algo, se toca solo el JSON.

## Cómo se ve
- **Arriba:** título corto, una línea de cómo usarla y la línea de la recomendación completa («1a · 2a · 3b …»).
- **Tres secciones:**
  - Tu plata (para todos), decisiones 1 a 7;
  - El PRO, aparte, decisiones 8 a 11;
  - Progreso, decisiones 12 a 14.

  Cada sección empieza con la captura «antes» de la v7.60 (`imagenes/f1-*.jpg`, achicada) y la etiqueta «Así está hoy».
- **Cada decisión es una tarjeta:**
  - el número y la pregunta en una línea;
  - debajo, las opciones como **teléfonos chicos lado a lado** (uno debajo del otro si no caben);
  - cada opción con su código, una línea, la etiqueta «Recomendada» donde toque (sin preseleccionar) y «Cambia texto» si cambia texto visible;
  - abajo, el porqué de la recomendada en una línea.
- **Abajo de todo:** el resumen de lo elegido y **«Copiar mis decisiones»**. El texto copiado sale así: «1a · 2b · …» y una línea con los nombres cortos.

## Las maquetas chicas
- **Son la pantalla de la app de verdad:** el CSS y los tokens de la v7.60. Sacá la app con `git show origin/proto/v760:app/index.html` y hacé una copia **sin la línea `const WEBP=`**, que nunca se imprime. Encima, solo cambia lo que dice cada opción.
- **Arte (regla 8):** solo el que ya existe (la franja de «Lo que te queda», el tarrito, los stickers). Sacalo del mapa del arte con un guion que nunca imprima esa línea, como hizo `docs/investigacion/2026-10-08/bienvenida-viva/maqueta/capas.py`. Lo que no exista va en caja punteada con su nombre. Nada se dibuja con código.
- **Barras y gráficos:**
  - cargá el skill `dataviz` antes del primero;
  - barras simples, de 18 px como en LENGUAJE;
  - nada de pasteles ni barras apiladas, salvo donde la opción muestra el PRO de hoy para compararlo.
- **Textos:**
  - en español de Costa Rica, como los dice el informe;
  - los textos que el informe propone nuevos van tal cual, marcados «Cambia texto».
- **Datos de ejemplo:** los de `loadDemo('base')` de la app. Nada de montos inventados que parezcan de Wilmer, y su Excel nunca se abre.

## Reglas del visor y de la página
- Cargá `artifact-design` antes de escribir la página.
- **Contrato del visor:**
  - sin `<html>`, `<head>` ni `<body>`;
  - `<title>` arriba;
  - claro y oscuro con los tokens de la app;
  - `localStorage` solo con try/catch, para recordar lo elegido en ese teléfono;
  - sin descargas ni `alert`;
  - menos de 5 MB;
  - a 320, 360 y 390 px nada se sale;
  - botones de 44 × 44 o más.
- «Copiar mis decisiones» usa `navigator.clipboard.writeText` dentro del toque. Si falla, deja el texto seleccionado.
- **Pruebas que puedan fallar**, cada una vista fallar una vez:
  - nada se sale de pantalla;
  - botones de 44 × 44 o más;
  - consola sin errores;
  - las 41 opciones se pueden elegir;
  - lo copiado sale en el formato pedido;
  - modo noche;
  - y que cada opción marcada «Recomendada» coincida con la línea de la recomendación del informe.
- No toqués `app/`, `pruebas/`, `servidor/`, `arte/` ni el spec. No hagas commit. No escribas nombres de modelos de IA. No abras ningún `.xlsx`.
