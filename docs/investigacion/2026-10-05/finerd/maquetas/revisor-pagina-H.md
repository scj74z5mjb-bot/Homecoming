# Revisión independiente de la página H (7 oct)

Revisor: agente `revisor-entrega` (otro modelo que el autor), una pasada sobre `pagina-f/build_h.py` @ 1e1c3fc. Veredicto: no se entrega todavía (1 bloquea, 3 arreglar, 2 notas). Guiones del revisor: `scratchpad/rev-h/`.

| Hallazgo | Qué se hizo |
|---|---|
| **Bloquea:** la tabla y «solo H1 compacta muestra las cuatro» se midieron sin áreas seguras; la app usa `viewport-fit=cover` y `env(safe-area-inset-*)`. Con 47/34 px: H1 normal 2, H1 compacta 2, H2 normal 0, H2 compacta 0; G1 0 de 2. | Confirmado por el autor con `tmpg/h-sinbajar-sa.py --sa --sel html` (mismos números; G1: cajitas 522–756, barra 730). La fila pasa a «con la app instalada (menos 47 arriba y 34 abajo)», el texto dice que la compacta no cambia cuántas se ven, y las capturas llevan aviso. Va al registro de errores de ESTADO (las tablas de F y G tenían el mismo defecto). |
| Arreglar: «la fila de arriba cortada» en pantallas bajas es falso para H2 | Corregido: solo H1; H2 no deja ver ninguna. |
| Arreglar: el aro más grueso no sube el contraste | Quitado de las opciones. |
| Arreglar: los % adentro no los pidió Wilmer | La página dice que esa opción la agregó el autor al encargo. |
| Nota: cajita de ahorro con ₡0 abre una lista vacía en H2 | Va en «Lo que conviene que sepás» como decisión pendiente. |
| Nota: publicar H en el enlace de G | Se mantiene (es la misma página de opciones, con historial de versiones; `build_g.py` la rehace). Se dice en el mensaje. |

Las correcciones no pasaron por una segunda revisión (Wilmer pidió cuidar el uso); el autor las midió o las comprobó en las copias.
