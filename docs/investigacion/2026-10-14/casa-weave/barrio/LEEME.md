# Bienvenida con el barrio de fondo (maqueta de prueba, 14 oct)

Wilmer (14 oct, 08:12Z): «haz una maqueta en donde todo el barrio sea el fondo de bienvenida, el texto flotando en la calle y toda la animación pasando». Es una prueba aparte: no está en la Q ni en la app, no pasó por el spec y no hay texto nuevo (usa los de ob_eyebrow, ob_h1, ob_lead, ob_promise, ob_start, ob_demo y ob_privacy de la v7.60, solo en español).

**Qué hay:** `bienvenida-barrio.html` (página sola; las imágenes van al lado). Escena de calle (el modelo A, ronda 4 de `../NOTAS.md`) sin el perro, de día y de noche; el perro es una pieza aparte. Código solo coloca y mueve; no dibuja (regla 8).
**Animación:** la cámara se desliza despacio de lado a lado (70 s), el perro respira, de noche titilan las estrellas y respiran las ventanas. Con «reducir movimiento» todo queda quieto y centrado.
**Cómo se hicieron las capas:** la escena vacía = la escena con perro, con el parche de la escena sin perro solo donde estaba el perro (los bordes del resto de la imagen se mueven un píxel entre corridas, por eso no se usa la imagen entera); el perro, la máscara de lo que cambió entre las dos; estrellas y ventanas, píxeles de la propia noche. Todo a 1400 px de ancho.
**Medidas (`probar.py`, solo Chromium):** a 390, 360, 320 y 430, de día y de noche: el texto cabe, el botón mide 52 px, sin scroll horizontal, imágenes cargan, sin errores de consola; la cámara y el perro se mueven; con reducir movimiento no hay animación. Con una copia rota a propósito (sin animación, letra grande, una imagen que no existe) la prueba falla.
**No comprobado:** iPhone, Safari de iOS, WebKit (`mask-image`, `color-mix`, `dvh` y `mix-blend-mode` se usan tal cual), visor de claude.ai.
**Pendiente (arte nuevo con el modelo A, cada corrida con tarjeta):** nubes que pasan, pájaros en los cables, alguien o algo que cruce la calle, el humo o la luz de la puerta. No hay versión en inglés ni el botón «English».
