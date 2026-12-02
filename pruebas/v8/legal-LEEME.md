# legal.cjs · spec 6v8.10 (Términos y privacidad), prueba independiente

La escribí desde el spec y desde `/mnt/project-files/legal/` sin abrir `v8/js/51-legal.js`, `v8/css/51-legal.css` ni las dos páginas. Los abrí después, solo para armar los mutantes 13 a 19. Hay una excepción: antes de escribirla, un `grep` sobre `app/index.html` me mostró una línea armada con `data-action="lg-legal"`. La prueba no usa ese nombre: busca la fila por su texto.

Uso, desde `pruebas/`: `NODE_PATH=$(npm root -g) CHROME=… node v8/legal.cjs`
- `APP=` prueba otra app.
- `DETALLES=40` muestra más detalle de cada falla.
- `MUTANTE=` (vacío) lista los mutantes. `MUTANTE=n` corre uno sobre una copia en la carpeta temporal: nunca toca el repo.

Cómo lee el texto aprobado: lo toma de los `.frag.html` cada vez que corre, no de una copia fija, porque la política puede cambiar otra vez.

Encuesta:
- Exige que, de los campos de 567352ea~1, falten exactamente `pago`, `rebajo` y `bancos`.
- Las preguntas nuevas del hilo de la encuesta (hoy `citar`, `ndecir`, `npiensa`, `nsabe`, `pareja`) solo se anotan como «(nota)»: no se juzgan aquí.

`LEGAL_MARCA` (hasta el 2 dic `LEGAL_FECHA`; spec 6v8.10, cuarta vuelta d) vive dentro de una función que se llama al cargarse. Por eso la prueba la busca en el código fuente y no en la página.

Lo que no mide:
- un iPhone real ni WebKit;
- Safari con la app instalada (la ventana con «OK»);
- el gesto de volver del iPhone (se aproxima con `history.back()`);
- un lector de pantalla;
- que la hoja suba desde abajo (animación);
- la letra SF Pro.
