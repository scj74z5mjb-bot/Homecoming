# Prueba independiente de los stickers 01 a 26

Archivo: `stk26test.py` (en esta carpeta). Uso: `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python3 stk26test.py RAIZ [--control RAIZ_CONTROL] [--capturas CARPETA]`.
Control por defecto: `.../scratchpad/w761`. No importa nada del repo, no lee `integrar_stickers.py`, no imprime base64. Imprime un JSON y sale con error si algo falla. Dura unos 45 s.

## Que mide cada parte

| # | Que verifica |
|---|---|
| 0 | El orden fijo de la prueba (01 plan ... 26 s_dec) es igual a la linea «Orden» del spec 6i que viene en `RAIZ/docs`. |
| 1 | La linea `const WEBP=` (parseada con json) tiene exactamente las 26 claves `stk_<id>`, ni una mas. |
| 2 | Cada `stk_<id>` tiene solo la version `day`, es `data:image/webp;base64`, decodifica a 288x288, con alfa: minimo 0, maximo 255, 4 esquinas transparentes y al menos 10 % transparente. |
| 3 | Parecido a su original (reducido a 288) y distintividad (3b): se parece mas a su propio PNG que a cualquiera de los otros 25. |
| 4 | `app/stk/` tiene exactamente `stk-01.webp` a `stk-26.webp` (4a), todos 960x960 con transparencia (4b), parecidos al original (4c y 4d, igual que 3) y el mismo dibujo que el de 288 (4e). |
| 5 | Contra el control, claves no `stk_` identicas (5a) y `stk_` 01 a 08 identicas byte a byte (5b). |
| 6 | Chromium, localStorage vacio de verdad (se mide con un script de inicio, antes del codigo de la app), reloj fijo. `S=sample()` y `S.earned=` todos los ids de `ACH`, se abre el album (`shAlbum()`). 6a: los 26 de la hoja son `<img>` de 288 (naturalWidth), `alt=""`, el `src` es el del mapa y no hay `<svg>` dentro; 6b: la tarjeta de Progreso (`#stkCard`) solo trae `<img>`; 6c: sin errores de consola ni de pagina, ni peticiones fallidas ni HTTP >= 400, de dia y de noche; 6d: al tocar cada uno de los 26 se abre de cerca y `#stkBig` pasa a `stk/stk-NN.webp` de 960. |

Capturas del album completo (hoja alta de 780x5742): `album.png` (dia) y `album-noche.png` (noche). Detalle por sticker: `detalle-wstk.json`, `detalle-w761.json`.

## Medida y umbrales

Distancia = diferencia media absoluta por canal RGB sobre los pixeles opacos (alfa >= 250) en ambas imagenes, mas la diferencia media del alfa en toda la imagen; escala 0 a 255. El original (2048 px o 1024/1254 para 01-08) se reduce con LANCZOS (Pillow premultiplica el alfa al reducir).

- **Propio <= 12.** Medido contra wstk: peor caso 5,12 a 288 (sticker 23) y 2,81 a 960; el de 288 contra el de 960 como mucho 4,56. Un umbral de 12 deja mas del doble de margen sobre lo normal (la perdida del webp y el remuestreo) y aun asi es muy bajo frente a un sticker equivocado.
- **Distintividad: la distancia al propio * 3 < la distancia al mas cercano de los otros 25** (matriz 26x26 a 96 px). Peor caso real: 5,7 veces (sticker 19, que se parece algo al 15) a 96 px, 17 veces a 960. El 3 deja margen sobre el peor caso real y falla si dos quedan cambiados.

Las pruebas de la prueba (mutaciones en una copia, wstk intacto): (a) `stk_fund1` y `stk_fund2` cambiados de lugar en el mapa y `stk-20.webp` reemplazado por el 14: fallan 3, 3b, 4c, 4d y 4e. (b) Un caracter cambiado en el base64 de `stk_ess`: fallan 2, 3, 3b, 4e y 5b. (c) Clave `stk_extra` de mas y una clave que no es stk quitada: falla 1 y 5a. Cada caso fallo con el error que busca. Ojo: en la primera version de (b) el cambio no cambiaba nada (la cadena ya terminaba en A) y la prueba pasaba; se rehizo con un cambio real.

## Salida contra wstk (proto/v761-stk): PASA

`resultado: PASA`, `fallan: []`. 19 comprobaciones, todas ok: 26 claves, 26 webp de 288, 26 archivos de 960, peor parecido 5,12 / 2,81, peor distintividad 5,7x / 17x, 38 claves no stk identicas al control, 01 a 08 identicas, 26 `<img>` y 0 `<svg>` en el album de dia y de noche, tarjeta con 3 `<img>`, 0 errores, 26 de cerca cargan a 960. Salida completa: `salida-wstk.txt`.

## Salida contra w761 (control): FALLA

`resultado: FALLA`. `1_claves_stk_exactas`: cuantas 8, faltan 18 (stk_fund0 ... stk_s_dec). `4a_stk_dir_exacto`: hay 8, faltan stk-09.webp ... stk-26.webp. Lo pedido (1 y 4) falla. Tambien fallan por arrastre, porque faltan 18 stickers: 2, 3, 3b, 4b, 4c, 4d, 4e, 6a (dia y noche: los 18 logros son `<svg>`), 6b (la tarjeta de Progreso trae `<svg>`) y 6d (de cerca). Pasan en el control: 0, 5a, 5b y 6c (sin errores de consola), porque 01 a 08 estan bien y el resto del mapa es el mismo (el control se compara consigo mismo). Salida completa: `salida-w761.txt`.

## Ambiguedades del spec y limites

- El spec dice que los PNG de 09 a 26 se copian a `arte/stickers/`; la prueba pidio compararlos con `/mnt/project-files/diseno/weave-15oct/listos/` y no con `RAIZ/arte/stickers`, asi que no detecta si la copia en el repo difiere de la aprobada.
- El spec dice «1024x1024» para los archivos en un punto y 2048 en otro; no afecta a la prueba (se reduce de cualquier tamano).
- «Parecerse» no esta definido en el spec; los umbrales son mios (arriba). No mide calidad visual (bordes, texto, ortografia): eso se mira en `album.png`.
- El spec no define cuales logros muestra la tarjeta de Progreso; la prueba solo exige que los que muestre sean `<img>`.
- La captura es de Chromium en Linux; no comprobado en iPhone.
- La captura del album se hace con la hoja sobre la pantalla de Progreso (fondo atenuado), con una ventana alta para ver los 26.
