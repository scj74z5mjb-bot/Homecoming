# Capturas de Wilmer · Contraste medido en píxeles: finerd vs Homecoming

*Corregido el 6 oct con el veredicto del escéptico (`esceptico.md`): 6 correcciones aplicadas, 0 no aplicadas (ver su informe).*

6 oct 2026. Solo investigación: no toca la app. Marcas: **[V medido]** = medido en la captura con Pillow · [V CSS] = calculado de los tokens o estilos reales de Homecoming · [V código] = leído en el código de una fuente primaria · [I] inferencia · [NV] no verificado.

**No comprobado en iPhone.** finerd: tus 4 capturas de su ficha en la App Store (5:49–5:50 p. m.). Son imágenes de venta, no la app. Homecoming: las capturas base a 390 px (Chromium, día y noche).

Script: `scratchpad/wilmer/contraste.py` (fuera del repo). Recortes de cada par, con las cajas dibujadas: `scratchpad/wilmer/pares/`. Datos completos: `scratchpad/wilmer/contraste.json`.

---

## 0. En corto

1. **Todo el texto medido pasa AA (4,5:1) en los dos.** [V medido] finerd: 45 pares, el peor da **5,10:1** (las etiquetas grises «Groceries» y «Flowers»; no son chips: no tienen fondo). Homecoming: 19 pares de texto, de día y de noche. El peor da **5,78:1** de día y 6,16:1 de noche.
2. **El gris de Homecoming es más fuerte que el de finerd.** [V medido] finerd: 5,10–5,54:1. Homecoming: 6,59:1 de día y 9,00:1 de noche.
3. **Con APCA la diferencia crece.** APCA es un método nuevo, en prueba, y no es norma. [V código] El gris de finerd da Lc ≈ 40. Según la tabla de APCA, para leerlo de corrido haría falta letra de unos 60 px. El gris de Homecoming da Lc 80 de día y 75 de noche. [V medido + V código]
4. **Lo más débil de Homecoming no es el gris: es el índigo sobre celeste** de la tarjeta «Tu próximo pago», en el rótulo y en «Ver los 3 pagos del mes». Da 5,78:1 de día y 6,16:1 de noche. [V medido]
5. **Lo que no es letra:** el «›» pasa el mínimo de 3:1 por poco (3,52:1 de día) porque lleva opacidad 0,75. La parte vacía de la barra del ahorro no pasa: 1,48:1. Igual se entiende, porque «2.2 meses» va escrito. [V medido; I sobre la regla]
6. **Para E:** no hay que copiar el gris de finerd. Hay que evitar `--line` y `--hair` en letras, `--faint` sobre tarjetas de color, opacidad en palabras y letra blanca sobre el rojo de noche. Detalle en §6.
7. **El método aguanta en Homecoming.** Lo medido calza con el CSS real: diferencia máxima 0,4 %. Con un método malo a propósito, la comprobación falla (92,5 %). En finerd no hay CSS contra qué comparar.

---

## 1. Cómo medí

- **Color del texto:** en un recorte chico del texto, tomé el 5 % de píxeles más extremos: los más claros si la letra es clara y los más oscuros si es oscura. El color es la mediana de esos píxeles. Es el «percentil 95» del encargo. [V medido]
- **Fondo:** mediana de uno o dos recortes vecinos sin texto. Las coordenadas de cada par están en el anexo. [V medido]
- **Contraste:** WCAG 2, luminancia relativa: (L1 + 0,05) / (L2 + 0,05). Las capturas de finerd traen perfil **Display P3**, que es lo normal en un iPhone. La luminancia sale con los primarios P3. Si se leen como sRGB «a lo bruto», cambia hasta 2,2 %. Si se convierten a sRGB, hasta 1,0 %. Ningún veredicto cambia. [V medido]
- **Sensibilidad:** también calculé con el percentil 90 y el 99, y contra el punto más claro y el más oscuro del fondo. Va en la columna «rango». [V medido]
- **Tamaño:** medí la altura de una mayúscula o un dígito en píxeles. Tus capturas van a 3x: 1320 px = 440 pt. Para pasar a tamaño de letra supuse que la mayúscula mide 0,72 de la letra, como en Inter o SF. [I] En Homecoming el tamaño sale exacto del CSS: 1 px CSS = 1 pt en el iPhone.
- **Letra de finerd dentro de la app:** el teléfono dibujado mide 893 px (297,7 pt) y la isla 285 px (95 pt). La proporción 3,13 calza con un iPhone Pro de 393 pt (393/126 = 3,12). Escala: **0,758**. [V medido; I el modelo] Las filas «Fun» y «Shopping» salen 1,27 veces más grandes. La altura de letra de «Fun» contra «Food» da 1,29, así que calza. [V medido]
  - Dos pruebas de esa escala: el título «Transactions» da 17,7 pt y la hora «9:41» da 16,5–17,1 pt. En iOS los dos van a 17 pt. Error ≈ ±5 %. [V medido; I los 17 pt de iOS]
- **«Texto grande» en WCAG** es de 18 pt tipográficos (24 px CSS), o 14 pt negrita (18,7 px CSS). Con menos que eso pide 4,5:1. A partir de ahí, 3:1. Para íconos y barras el mínimo es 3:1 (criterio 1.4.11). [I; norma conocida, no la bajé hoy]
- **Comprobación que puede fallar:** volví a sacar las capturas de Homecoming desde la copia (`scratchpad/copia/app`) y salieron iguales: 0 píxeles distintos en las 6. Después leí los colores reales con Playwright. Lo medido calza con el CSS: diferencia máxima 0,4 %. Con `MALO=1` el color sale de la mediana del recorte y la comprobación **falla** con 92,5 % de diferencia, como debe. [V medido]

---

## 2. finerd: 45 pares [V medido en la captura]

«Letra en tu pantalla» es lo que medía en tu iPhone, en el visor de la App Store. «En la app» es una estimación con la escala del teléfono dibujado. [I] «Rango» va del percentil 90 al 99, y después del punto «·» viene el contraste contra el punto peor del fondo.

| # | Qué | Texto / fondo (sRGB) | Contraste | Rango p90–p99 · peor fondo | Letra en tu pantalla | Letra en la app (est.) | ¿Grande? | AA |
|---|---|---|---|---|---|---|---|---|
| F01 | «Planned» gris sobre verde oscuro | `#7F918E` / `#011915` | **5,46:1** | 5,39–5,64 · 5,32 | 16,2 pt (mayúscula 35 px) | 21,4 pt | no | ✓ normal |
| F02 | «Spent» gris sobre verde oscuro | `#7F8F8D` / `#011B16` | **5,30:1** | 5,23–5,51 · 5,22 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F03 | «Remaining» gris sobre verde oscuro | `#7F8D8C` / `#001411` | **5,54:1** | 5,42–5,73 · 5,46 | 16,2 pt (mayúscula 35 px) | 21,4 pt | no | ✓ normal |
| F04 | «$6,500» blanco (Planned) | `#F0F6F8` / `#021714` | **16,93:1** | 16,77–17,47 · 16,25 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F05 | «$1,235» verde (Remaining) | `#3FFDA9` / `#011512` | **14,20:1** | 13,97–14,33 · 13,97 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F06 | «81%» blanco en el anillo | `#EEF6F7` / `#011512` | **17,15:1** | 16,90–17,53 · 17,12 | 15,7 pt (mayúscula 34 px) | 20,8 pt | no | ✓ normal |
| F07 | «Expenses» rótulo gris | `#7D8A88` / `#000F0D` | **5,46:1** | 5,33–5,68 · 5,45 | 12,5 pt (mayúscula 27 px) | 16,5 pt | no | ✓ normal |
| F08 | «Total» blanco sobre la barra verde | `#EFFAF1` / `#143E2E` | **11,19:1** | 11,09–11,40 · 11,03 | 15,7 pt (mayúscula 34 px) | 20,8 pt | no | ✓ normal |
| F09 | «$5,265» blanco sobre la barra verde | `#EFFAF4` / `#164130` | **10,69:1** | 10,59–10,95 · 10,69 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F10 | «6,500» blanco sobre el resto gris oscuro | `#F0F7F7` / `#0E1C19` | **16,15:1** | 15,87–16,54 · 16,15 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F11 | «Home» blanco sobre la barra verde | `#F0F9F1` / `#163C2B` | **11,43:1** | 11,22–11,66 · 11,43 | 16,2 pt (mayúscula 35 px) | 21,4 pt | no | ✓ normal |
| F12 | «Fun» blanco sobre naranja (fila agrandada) | `#F8F6F2` / `#78410F` | **7,56:1** | 7,51–7,71 · 7,56 | 20,8 pt (mayúscula 45 px) | 21,6 pt | no | ✓ normal |
| F13 | «$210 / $350» blanco sobre gris oscuro (fila agrandada) | `#F1F6F6` / `#0E1413` | **17,08:1** | 16,79–17,49 · 16,17 | 21,3 pt (mayúscula 46 px) | 22,1 pt | no | ✓ normal |
| F14 | «Shopping» blanco sobre rojo (fila agrandada) | `#FAF3F1` / `#75190F` | **10,09:1** | 9,99–10,33 · 10,09 | 21,3 pt (mayúscula 46 px) | 22,1 pt | no | ✓ normal |
| F15 | «$460 / $400» blanco sobre rojo (fila agrandada) | `#FBF4F2` / `#75190F` | **10,18:1** | 10,03–10,43 · 10,18 | 21,3 pt (mayúscula 46 px) | 22,1 pt | no | ✓ normal |
| F16 | «Food» blanco sobre la barra verde | `#EFFAF2` / `#163C2B` | **11,46:1** | 11,32–11,70 · 11,46 | 16,2 pt (mayúscula 35 px) | 21,4 pt | no | ✓ normal |
| F17 | «$1,000» blanco sobre el resto gris oscuro | `#F0F6F6` / `#0D1312` | **17,18:1** | 16,99–17,76 · 16,95 | 16,7 pt (mayúscula 36 px) | 22,0 pt | no | ✓ normal |
| F18 | Titular «Find where» blanco sobre negro | `#F1F1F1` / `#000000` | **18,59:1** | 18,59–18,93 · 18,59 | 31,0 pt (mayúscula 67 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F19 | Pastilla «CATEGORISATION» blanco sobre azul | `#FEFEFE` / `#003D65` | **11,22:1** | 11,22–11,24 · 11,06 | 19,0 pt (mayúscula 41 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F20 | Pastilla «ADD BY VOICE» blanco sobre vino | `#FEFEFE` / `#400017` | **16,95:1** | 16,92–16,99 · 16,88 | 18,5 pt (mayúscula 40 px) | no aplica (texto de la tienda) | no | ✓ normal |
| F21 | Pastilla «ORDERS FROM EMAIL» blanco sobre verde | `#FBFFFE` / `#00401E` | **11,92:1** | 11,91–11,92 · 11,58 | 19,4 pt (mayúscula 42 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F22 | Pastilla «LEARNS FROM EDITS» blanco sobre morado | `#FDFFFE` / `#310840` | **16,92:1** | 16,84–16,89 · 16,76 | 18,5 pt (mayúscula 40 px) | no aplica (texto de la tienda) | no | ✓ normal |
| F23 | Pastilla «RECEIPT SCANNER» blanco sobre café | `#FEFEFE` / `#402D00` | **13,05:1** | 13,05–13,07 · 12,80 | 18,1 pt (mayúscula 39 px) | no aplica (texto de la tienda) | no | ✓ normal |
| F24 | «Transactions» título blanco | `#EEF7F9` / `#01211B` | **15,73:1** | 15,48–16,10 · 15,46 | 13,4 pt (mayúscula 29 px) | 17,7 pt | no | ✓ normal |
| F25 | «Saturday, 26 September» fecha gris | `#7D918E` / `#011E18` | **5,26:1** | 5,14–5,46 · 5,11 | 12,5 pt (mayúscula 27 px) | 16,5 pt | no | ✓ normal |
| F26 | «Coles» blanco sobre la tarjeta | `#EEF7F7` / `#0E2521` | **14,89:1** | 14,63–15,26 · 14,41 | 12,5 pt (mayúscula 27 px) | 16,5 pt | no | ✓ normal |
| F27 | «$84.52» blanco sobre la tarjeta | `#EFF7F7` / `#0E2521` | **14,89:1** | 14,61–15,27 · 14,41 | 12,5 pt (mayúscula 27 px) | 16,5 pt | no | ✓ normal |
| F28 | Etiqueta «Groceries» gris sobre la tarjeta | `#819290` / `#0D231F` | **5,10:1** | 4,92–5,30 · 4,93 | 11,1 pt (mayúscula 24 px) | 14,7 pt | no | ✓ normal |
| F29 | Etiqueta «Flowers» gris sobre la tarjeta | `#819391` / `#0D231F` | **5,10:1** | 5,03–5,35 · 4,94 | 10,6 pt (mayúscula 23 px) | 14,1 pt | no | ✓ normal |
| F30 | «Friday, 25 September» fecha gris | `#7C8B8A` / `#01110E` | **5,46:1** | 5,34–5,60 · 5,38 | 12,0 pt (mayúscula 26 px) | 15,9 pt | no | ✓ normal |
| F31 | Titular «The most» blanco sobre negro | `#F1F1F1` / `#000000` | **18,59:1** | 18,59–18,93 · 18,59 | 37,0 pt (mayúscula 80 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F32 | Titular «automated» verde sobre negro | `#0CBD9B` / `#000000` | **8,75:1** | 8,75–8,94 · 8,75 | — (sin mayúscula) | no aplica (texto de la tienda) | sí, a ojo | ✓ normal |
| F33 | Sankey «Net Change» sobre el bloque verde | `#9FB8A9` / `#12331D` | **6,53:1** | 5,55–7,63 · 6,39 | — (perspectiva) | — | — | ✓ normal |
| F34 | Sankey «$21,600» sobre el bloque verde | `#F0FBEF` / `#12331D` | **13,08:1** | 12,57–13,49 · 12,78 | — (perspectiva) | — | — | ✓ normal |
| F35 | Sankey «Housing» sobre la cinta rojiza | `#B4A9A7` / `#2E201D` | **6,79:1** | 6,03–7,77 · 6,71 | — (perspectiva) | — | — | ✓ normal |
| F36 | Sankey «$34,800» sobre la cinta rojiza | `#FAF3F0` / `#2E201D` | **14,20:1** | 13,49–14,77 · 14,03 | — (perspectiva) | — | — | ✓ normal |
| F37 | Sankey «Expenses» sobre la cinta café | `#B5ADA8` / `#291C17` | **7,49:1** | 6,67–8,49 · 7,30 | — (perspectiva) | — | — | ✓ normal |
| F38 | Sankey «Other» gris sobre fondo oscuro | `#AAB0B0` / `#181B1C` | **7,87:1** | 7,01–8,83 · 7,64 | — (perspectiva) | — | — | ✓ normal |
| F39 | Sankey «$8,400» sobre fondo oscuro | `#F3F6F8` / `#181B1C` | **15,96:1** | 15,23–16,65 · 15,49 | — (perspectiva) | — | — | ✓ normal |
| F40 | Sankey «Debts» sobre la cinta azul | `#A0B2BE` / `#082229` | **7,62:1** | 7,04–8,51 · 7,53 | — (perspectiva) | — | — | ✓ normal |
| F41 | Sankey «Investments» sobre la cinta morada | `#B3A6B8` / `#211323` | **7,69:1** | 6,83–9,27 · 7,58 | — (perspectiva) | — | — | ✓ normal |
| F42 | «CommBank» blanco sobre la tarjeta de arriba (dibujada como aviso, [I]) | `#F4F4F4` / `#212121` | **14,64:1** | 14,51–15,03 · 14,29 | 21,3 pt (mayúscula 46 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F43 | «Coles» blanco negrita sobre la tarjeta | `#F3F3F3` / `#121212` | **16,88:1** | 16,88–17,33 · 16,88 | 23,1 pt (mayúscula 50 px) | no aplica (texto de la tienda) | sí | ✓ normal |
| F44 | «$118.36» blanco sobre la tarjeta | `#F4F4F4` / `#121212` | **17,03:1** | 16,73–17,49 · 17,03 | 23,1 pt (mayúscula 50 px) | no aplica (texto de la tienda) | no | ✓ normal |
| F45 | «Groceries» naranja sobre la tarjeta | `#F7BF7F` / `#121212` | **11,35:1** | 10,08–13,04 · 11,35 | 21,3 pt (mayúscula 46 px) | no aplica (texto de la tienda) | no | ✓ normal |

Lo que se lee en la tabla:
- **finerd tiene tres niveles:** blanco 10,7–17,2:1, color 7,6–14,2:1 y gris 5,1–5,5:1. El gris queda a un tercio del blanco. Más que el tamaño, lo que ordena la vista es el color. [V medido; I la lectura]
- **El gris va casi pegado al mínimo.** En la etiqueta «Groceries», contra la parte más clara del fondo, baja a 4,93:1. Con el percentil 90, a 4,92:1. Sigue pasando. [V medido]
- **El blanco de finerd no es blanco puro:** ronda `#F0F6F8`. Puede ser diseño o puede ser la compresión. [V medido; I la causa]
- **El naranja de «Groceries» tiene halos.** Los píxeles más claros llegan a `#F7DCAA`, probablemente por la escala y la compresión de la tienda. Por eso su rango es ancho: 10,1–13,0. [V medido; I la causa]
- **Las etiquetas del flujo de caja son finas y van en perspectiva.** Solo 10–17 % del recorte es letra, así que el color real se escapa: rango 5,55–9,27. [V medido]

---

## 3. Homecoming: 21 pares, de día y de noche [V medido en la captura]

La letra sale del CSS real. «¿Calza?» es la diferencia contra el color que da Playwright en la copia, que es idéntica pixel por pixel a las capturas base.

| # | Qué | Letra (CSS = pt en iPhone) | Día: texto / fondo | Día | Noche: texto / fondo | Noche | ¿Calza con el CSS? |
|---|---|---|---|---|---|---|---|
| H01 | Rótulo «TU PRÓXIMO PAGO» sobre la tarjeta azul | 14 px peso 650 | `#304DB5` / `#DBE5F1` | **5,78:1** ✓ AA | `#B5C6FF` / `#343F60` | **6,16:1** ✓ AA | sí (0,1 % / −0,1 %) |
| H02 | Número «₡140,000» | 33,6 px negrita | `#252B3A` / `#DBE5F1` | **11,10:1** ✓ AA | `#F6F1E7` / `#343F60` | **9,21:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H03 | «Toca pagar el 5.» | 17 px normal | `#252B3A` / `#DBE5F1` | **11,10:1** ✓ AA | `#F6F1E7` / `#343F60` | **9,21:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H04 | Botón «Ya pagué» | 17 px peso 600 | `#F6F1E7` / `#304DB5` | **6,54:1** ✓ AA | `#202B52` / `#B5C6FF` | **8,17:1** ✓ AA | sí (0,1 % / 0,0 %) |
| H05 | Puerta «Ver los 3 pagos del mes» | 17 px peso 600 | `#304DB5` / `#DBE5F1` | **5,78:1** ✓ AA | `#B5C6FF` / `#343F60` | **6,16:1** ✓ AA | sí (0,1 % / −0,1 %) |
| H06 | Rótulo gris «TU DEUDA, EN HORAS DE TRABAJO» | 14 px peso 650 | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H07 | Cifra gris «₡16,220,000 · a ₡8,382 la hora» | 17 px peso 600 | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H08 | Pestaña sin elegir «Deudas» (barra de abajo) | 14 px normal | `#53596A` / `#F6F1E7` | **6,21:1** ✓ AA | `#CFD2DC` / `#202532` | **10,13:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H09 | Rótulo gris «LO QUE TE QUEDA» | 14 px peso 650 | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H10 | «Por semana: unos ₡9,000, para lo que…» | 17 px normal | `#252B3A` / `#FBF8F1` | **13,33:1** ✓ AA | `#F6F1E7` / `#272E3D` | **12,08:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H11 | Fila: título «Lo básico» | 17 px normal | `#252B3A` / `#FBF8F1` | **13,33:1** ✓ AA | `#F6F1E7` / `#272E3D` | **12,08:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H12 | Fila: bajada gris «Casa, comida, pasajes y…» | 14 px normal | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H13 | Fila: monto «₡800,000» | 17 px peso 650 | `#252B3A` / `#FBF8F1` | **13,33:1** ✓ AA | `#F6F1E7` / `#272E3D` | **12,08:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H14 | Fila de deuda: bajada gris «mínimo ₡55,500 · 36% · toca» | 14 px normal | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H15 | Gris negrita «En 3 deudas.» | 17 px peso 600 | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H16 | Chevrón «›» de «Ver los 3 pagos» (ícono; opacidad 0,75) | 22 px peso 600 | `#5A73C4` / `#DBE5F1` | **3,52:1** ✓ 3:1 | `#94A4D7` / `#343F60` | **4,22:1** ✓ 3:1 | sí (0,2 % / −0,4 %) |
| H17 | «58 h» verde (Horas a casa; la barra lo corta en la captura) | 17 px peso 650 | `#285F55` / `#FBF8F1` | **6,93:1** ✓ AA | `#A8D4C8` / `#272E3D` | **8,36:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H18 | Gris negrita «Apartado ✓» | 14 px negrita | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H19 | Escalón gris «3 meses» | 14 px normal | `#53596A` / `#FBF8F1` | **6,59:1** ✓ AA | `#CFD2DC` / `#272E3D` | **9,00:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H20 | Escalón verde «1 mes» | 14 px peso 650 | `#285F55` / `#FBF8F1` | **6,93:1** ✓ AA | `#A8D4C8` / `#272E3D` | **8,36:1** ✓ AA | sí (0,0 % / 0,0 %) |
| H21 | Barra del ahorro: parte vacía sobre la tarjeta (no es letra) | barra de 8 px de alto | `#D3CEC4` / `#FBF8F1` | **1,48:1** ✗ 3:1 | `#424C60` / `#272E3D` | **1,58:1** ✗ 3:1 | sí (0,1 % / 0,2 %) |

Lo que se lee en la tabla:
- **Toda la letra medida sale de 5 colores de letra sobre 4 fondos.** Letras: tinta o papel, gris, índigo, verde y la del botón. Fondos: tarjeta, celeste, fondo de página y botón. Por eso el contraste es parejo y predecible. [V medido + V CSS]
- **De día, gris e índigo quedan casi iguales** (6,59 y 5,78). La jerarquía la dan el tamaño y las mayúsculas, no el color. [V medido; I la lectura]
- **De noche, el gris se acerca al texto principal:** 9,00 contra 12,08, o sea 1,3 veces. En finerd la distancia es de 3 veces. No es un problema de lectura. Sí le quita fuerza a «una cifra manda» de noche. [V medido; I el efecto]
- **El «›» lleva opacidad 0,75.** De día queda en 3,52:1, apenas sobre el mínimo de 3:1 para íconos. Si fuera letra, no pasaría. [V medido + V CSS]
- **La barra vacía (`--hair`) casi no se ve:** 1,48:1. La regla 1.4.11 pide 3:1 solo si hace falta para entender. Acá la cifra «2.2 meses» y los escalones van escritos, así que creo que no la rompe. [V medido; I la regla]

---

## 4. Segunda mirada con APCA (método en prueba, no es norma)

APCA es el método que se estudia para WCAG 3. Su README dice que la cuenta de WCAG 2 «no es exacta respecto a la percepción humana». [V código: README de apca-w3 0.1.9] Saqué las constantes del código del paquete. Mi versión en Python reproduce las pruebas del código oficial: 63,06 y −68,54. La letra mínima sale de la función `fontLookupAPCA` del mismo paquete, que usa la letra Barlow como referencia. [V código]

| Par | WCAG 2 | APCA Lc | Letra mínima que pide APCA para leer de corrido (peso 400 / 600) |
|---|---|---|---|
| Gris de finerd («Planned», fechas, chips) | 5,10–5,54:1 | 38–40 | 60–74 px / 42–49 px |
| Blanco de finerd sobre casi negro («$6,500») | 16,93:1 | 100 | 15 / 13,5 px |
| Verde de finerd «$1,235» | 14,20:1 | 88 | 16,5 / 14,6 px |
| Naranja de finerd «Groceries» (imagen 4) | 11,35:1 | 74 (p90: 67) | 18,5 / 15,5 px |
| Etiquetas del flujo de caja | 6,53–7,87:1 | 54–58 | 26–29 / 19,5–22 px |
| Gris de Homecoming (`--muted`) sobre tarjeta | día 6,59 · noche 9,00 | día 80 · noche 75 | día 17,3 / 14,8 px · noche 18,5 / 15,5 px |
| Índigo sobre celeste («TU PRÓXIMO PAGO», «Ver los 3 pagos») | día 5,78 · noche 6,16 | día 69 · noche 63 | día 20,3 / 16,5 px · noche 23 / 17,5 px |
| Tinta o papel sobre tarjeta («Lo básico») | día 13,33 · noche 12,08 | día 97 · noche 94 | día 15,5 / 14 px · noche 16 / 14,5 px |
| Botón «Ya pagué» | día 6,54 · noche 8,17 | día 81 · noche 68 | día 17,3 / 14,8 px · noche 20,8 / 16,5 px |
| Verde «58 h» | día 6,93 · noche 8,36 | día 81 · noche 70 | día 17,3 / 14,8 px · noche 19,5 / 16 px |
| Chevrón «›» (ícono) | día 3,52 · noche 4,22 | día 55 · noche 44 | (no es letra) |

Qué dice esto:
- **WCAG 2 aprueba el gris de finerd. APCA no:** pediría unos 60 px para leerlo de corrido. Como texto de apoyo, APCA deja bajar Lc 15, pero nunca de Lc 30. Ni así llega a sus ~16–22 pt estimados. [V medido + V código; I la lectura] O sea, en tema oscuro WCAG 2 le da más nota de la cuenta a ese gris. [I]
- **En Homecoming los dos métodos coinciden.** El par más débil es el índigo sobre celeste. «Ver los 3 pagos del mes» (17 px, peso 600) llega de día (pide 16,5) y queda corto de noche (pide 17,5). El rótulo de 14 px queda corto en los dos temas para lectura de corrido. Como es un rótulo y no un párrafo, es aceptable. [V medido + V código; I lo aceptable]
- **14 px a peso normal no llega a «lectura de corrido» en APCA con casi ningún contraste.** Para 15 px necesita Lc 100. Las bajadas grises (14 px, 400) sirven como apoyo, no para textos largos. Eso ya es así hoy. [V código; I]

---

## 5. Tabla final: finerd vs Homecoming

| | finerd (tienda, 45 pares) | Homecoming de día | Homecoming de noche |
|---|---|---|---|
| **Peor texto** | Etiquetas grises «Groceries» / «Flowers»: **5,10:1** (rango 4,92–5,30) | Índigo sobre celeste («TU PRÓXIMO PAGO», «Ver los 3 pagos»): **5,78:1** | Los mismos: **6,16:1** |
| **Mejor texto** | Dentro de la app: blanco sobre casi negro, 17,2:1 («$1,000»). Titular de la tienda: 18,6:1 | Tinta sobre tarjeta: **13,33:1** | Papel sobre tarjeta: **12,08:1** |
| **Gris de apoyo** | `#7F8F8D` aprox. sobre verde casi negro: **5,1–5,5:1** · APCA 38–40 | `#53596A` sobre tarjeta: **6,59:1** (6,21 sobre el fondo de página) · APCA 80 | `#CFD2DC` sobre tarjeta: **9,00:1** (10,13 en la barra) · APCA 75 |
| **Distancia texto principal / gris** | 17 / 5,3 ≈ **3,2×** | 13,3 / 6,6 ≈ **2,0×** | 12,1 / 9,0 ≈ **1,3×** |
| **Letra sobre color lleno** | «Fun» sobre naranja 7,56; «Shopping» sobre rojo 10,09; pastillas 11–17 | «Ya pagué» 6,54 | «Ya pagué» 8,17 |
| **Color como letra** | Verde «$1,235» 14,2; naranja 10,1–13,0; verde del titular 8,75 | Verde «58 h» 6,93 | 8,36 |
| **No es letra** | (no medí) | «›» 3,52 ✓; barra vacía 1,48 ✗ | «›» 4,22 ✓; barra vacía 1,58 ✗ |
| **Letra más chica** | Etiquetas: 10,6–11,1 pt en tu pantalla, ~14–15 pt en la app [I] | 14 px = 14 pt (rótulos, bajadas, pestañas) | igual |

Todo [V medido], salvo los tamaños de finerd dentro de la app [I].

**Veredicto:** en contraste, Homecoming no tiene nada que aprenderle a finerd. Lo que se ve «limpio» en finerd es tema oscuro casi negro, blanco a 17:1 y un gris que pasa raspando. Si algo se trae de finerd, es la **distancia** entre el texto principal y el de apoyo. Esa distancia se logra con tamaño y aire, no aclarando el gris. [I]

---

## 6. Qué significa para la dirección E: qué grises evitar

Contrastes calculados de los tokens de `app/index.html` (líneas 17–32; son iguales en la copia v7.55 de las capturas). Los que también medí en captura dan lo mismo. [V CSS] ✗ = no pasa 4,5:1 como letra normal.

| Token como letra | Sobre papel (`--ink`) | Sobre tarjeta (`--card`) | Sobre celeste (`--accent-soft`) | Sobre verde suave (`--green-soft`) |
|---|---|---|---|---|
| `--text` día / noche | 12,56 / 13,60 | 13,33 / 12,08 | 11,10 / 9,21 | 11,60 / 9,67 |
| `--muted` día / noche | 6,21 / 10,13 | 6,59 / 9,00 | 5,49 / 6,86 | 5,73 / 7,21 |
| `--faint` día / noche | 5,34 / 8,83 | 5,67 / 7,85 | **4,72** / 5,98 | **4,93** / 6,29 |
| `--accent` día / noche | 6,54 / 9,10 | 6,94 / 8,08 | 5,78 / 6,16 | 6,04 / 6,48 |
| `--red` día / noche | 5,81 / 6,31 | 6,16 / 5,61 | 5,13 / **4,28 ✗** | 5,36 / **4,49 ✗** |
| `--line` día / noche | **2,33 ✗** / **3,06 ✗** | **2,48 ✗** / **2,72 ✗** | **2,06 ✗** / **2,08 ✗** | **2,15 ✗** / **2,18 ✗** |
| `--hair` día / noche | **1,39 ✗** / **1,77 ✗** | **1,48 ✗** / **1,58 ✗** | **1,23 ✗** / **1,20 ✗** | **1,29 ✗** / **1,26 ✗** |

Otros pares: letra blanca sobre `--red` de noche **2,42:1 ✗** (es el error que ya conocíamos); `--on-apricot` sobre `--apricot` 7,79:1 (sirve para el botón de E3); `--on-cta` sobre `--cta` 6,54 / 8,17. [V CSS]

Qué evitar en las maquetas E1, E2 y E3:
1. **`--line` y `--hair` nunca como letra.** Tampoco en una barra o una raya que haga falta para entender algo: dan 1,2–3,1:1. Si E1 pone barras finas de avance de 2 px, la parte vacía en `--hair` no se ve (1,48:1). La parte llena (`--cta`) tiene que decir lo suyo sola, o llevar la cifra escrita al lado. [V CSS + V medido en H21]
2. **`--muted` es el piso, como ya dice el brief de E1.** `--faint` pasa sobre papel y tarjeta, pero **no va sobre las tarjetas de color**: sobre celeste da 4,72 de día, a 0,22 del mínimo, y sobre verde suave 4,93. [V CSS]
3. **El punto débil es el índigo sobre celeste, no el gris.** E2 pone la fila destacada sobre `--accent-soft`. Ahí el título y el monto deben ir en `--text`. El índigo solo va en letra de 17 px o más, semibold. Si E1 cambia el rótulo de 14 px a minúsculas sin espaciado, pasa igual (5,78), pero se lee menos. [V medido; I la lectura]
4. **Nada de opacidad en palabras.** El «›» a 0,75 baja a 3,52:1. Para un ícono alcanza; para letra no. [V medido]
5. **Rojo de noche:** nada de letra blanca o papel sobre `--red` (2,42 / 2,15). Tampoco `--red` como letra sobre tarjetas de color de noche (4,28 / 4,49). Sobre tarjeta normal sí pasa (5,61). [V CSS]
6. **E3, letra sobre arte:** ningún token asegura contraste sobre una ilustración. En la maqueta hay que medir el texto contra **el punto más claro** del arte bajo el velo, como la columna «peor fondo» de §2, y usar `--text`, no `--muted` ni `--accent`. En finerd, el mismo gris pierde ~3 % entre la parte oscura y la clara de su degradado (5,10 → 4,93). [V medido; I para E3]
7. **No copiar el gris de finerd.** Para que E se vea «más aireada», que lo den el tamaño, el espacio y menos palabras. Si se quiere más distancia de noche (hoy 1,3×), es decisión de tokens y la toma Wilmer. Ojo: `--faint` de noche daría 7,85 sobre tarjeta, pero de día baja a 4,72 sobre celeste. [I]

---

## 7. Límites

- **Antialias:** la letra fina casi nunca llega a su color puro en los píxeles. El percentil 95 lo compensa en letra normal. En letra fina y chica, como las etiquetas del flujo (10–17 % del recorte), queda la duda: por eso va el rango. [V medido]
- **Compresión y escala de la tienda:** la App Store muestra la imagen achicada (la tarjeta ocupa ≈1090 de 1320 px) y quizá recomprimida. Eso explica los halos del naranja. [V medido el tamaño; I la recompresión]
- **No es la app de finerd:** son imágenes de venta. El teléfono dibujado va con brillos, degradados y, en la imagen 3, en perspectiva. La app real puede usar otros colores. [I]
- **No es Homecoming en un iPhone:** las capturas son de Chromium en Linux, con otra letra (no SF Pro). Los colores son los mismos del CSS, así que el contraste debería dar igual en Safari. **No comprobado en iPhone.** Tampoco medí con «Aumentar contraste» ni con True Tone. [I]
- **Perfil P3:** medí con los primarios P3. Si alguien pasa el cuentagotas de una app cualquiera por tus capturas, le puede dar hasta 2,2 % distinto. [V medido]
- **WCAG 2 solo mira colores.** No mira grosor de letra, brillo de pantalla ni tema oscuro. APCA sí lo intenta, pero está en prueba. [V código README; I]
- **La captura de página completa** pinta la barra de abajo y «Más abajo» a media página. Por eso «58 h» sale cortado. Medí la parte visible y calza con el CSS. [V medido]

---

## Anexo: coordenadas usadas (px de la captura original)

Las cajas están dibujadas en cada recorte de `scratchpad/wilmer/pares/<id>.png`: magenta = texto, celeste = fondo, amarillo = altura. Homecoming usa las mismas cajas de día y de noche.

| # | Imagen | Caja del texto (x0,y0,x1,y1) | Caja(s) del fondo | Caja de la altura |
|---|---|---|---|---|
| F01 | tienda-1-presupuesto.png | (556, 1280, 735, 1322) | (556, 1328, 735, 1354) | (556, 1282, 582, 1322) |
| F02 | tienda-1-presupuesto.png | (556, 1360, 686, 1402) | (556, 1328, 686, 1354) | (556, 1358, 584, 1402) |
| F03 | tienda-1-presupuesto.png | (556, 1437, 789, 1485) | (556, 1490, 789, 1520) | (556, 1437, 584, 1482) |
| F04 | tienda-1-presupuesto.png | (885, 1280, 1045, 1320) | (885, 1328, 1045, 1354) | (990, 1278, 1045, 1322) |
| F05 | tienda-1-presupuesto.png | (895, 1437, 1045, 1480) | (895, 1490, 1045, 1520) | (985, 1435, 1045, 1482) |
| F06 | tienda-1-presupuesto.png | (336, 1365, 420, 1398) | (350, 1405, 405, 1420) | (336, 1363, 380, 1400) |
| F07 | tienda-1-presupuesto.png | (283, 1610, 447, 1650) | (283, 1572, 447, 1600) | (283, 1608, 306, 1645) |
| F08 | tienda-1-presupuesto.png | (285, 1735, 388, 1772) | (430, 1735, 630, 1772) | (285, 1733, 312, 1774) |
| F09 | tienda-1-presupuesto.png | (683, 1730, 833, 1775) | (683, 1685, 833, 1722) | (775, 1728, 833, 1776) |
| F10 | tienda-1-presupuesto.png | (915, 1730, 1027, 1775) | (915, 1682, 1040, 1722) | (970, 1728, 1027, 1776) |
| F11 | tienda-1-presupuesto.png | (428, 1920, 555, 1960) | (562, 1920, 675, 1960) | (428, 1918, 458, 1962) |
| F12 | tienda-1-presupuesto.png | (373, 2130, 470, 2178) | (490, 2130, 730, 2178) | (373, 2126, 400, 2180) |
| F13 | tienda-1-presupuesto.png | (805, 2128, 1140, 2180) | (780, 2062, 1150, 2112) | (840, 2124, 930, 2182) |
| F14 | tienda-1-presupuesto.png | (373, 2360, 633, 2420) | (645, 2360, 780, 2415) | (373, 2356, 408, 2410) |
| F15 | tienda-1-presupuesto.png | (792, 2360, 1140, 2415) | (645, 2360, 780, 2415) | (830, 2356, 925, 2414) |
| F16 | tienda-1-presupuesto.png | (428, 2578, 535, 2618) | (550, 2578, 710, 2618) | (428, 2576, 452, 2620) |
| F17 | tienda-1-presupuesto.png | (885, 2575, 1030, 2620) | (880, 2527, 1050, 2567) | (975, 2573, 1030, 2621) |
| F18 | tienda-1-presupuesto.png | (380, 538, 940, 610) | (380, 505, 940, 530) | (380, 536, 418, 612) |
| F19 | tienda-2-aburrido.png | (377, 902, 943, 944) | (390, 875, 910, 892); (390, 952, 910, 972) | (377, 898, 410, 948) |
| F20 | tienda-2-aburrido.png | (435, 1076, 885, 1117) | (450, 1047, 870, 1065); (450, 1128, 870, 1146) | (435, 1072, 470, 1121) |
| F21 | tienda-2-aburrido.png | (315, 1243, 1005, 1285) | (320, 1217, 1000, 1235); (320, 1295, 1000, 1313) | (315, 1239, 352, 1289) |
| F22 | tienda-2-aburrido.png | (328, 1410, 993, 1452) | (330, 1382, 990, 1400); (330, 1462, 990, 1480) | (328, 1406, 356, 1456) |
| F23 | tienda-2-aburrido.png | (362, 1578, 958, 1621) | (360, 1552, 960, 1568); (360, 1632, 960, 1648) | (362, 1574, 395, 1625) |
| F24 | tienda-2-aburrido.png | (537, 2033, 773, 2072) | (537, 2088, 773, 2120) | (537, 2031, 562, 2074) |
| F25 | tienda-2-aburrido.png | (287, 2150, 697, 2185) | (287, 2112, 697, 2140) | (287, 2148, 312, 2186) |
| F26 | tienda-2-aburrido.png | (413, 2245, 505, 2278) | (540, 2245, 890, 2278) | (413, 2243, 440, 2280) |
| F27 | tienda-2-aburrido.png | (916, 2245, 1029, 2278) | (540, 2245, 890, 2278) | (990, 2243, 1029, 2280) |
| F28 | tienda-2-aburrido.png | (452, 2297, 591, 2332) | (780, 2297, 1040, 2327) | (452, 2295, 476, 2329) |
| F29 | tienda-2-aburrido.png | (651, 2297, 764, 2327) | (780, 2297, 1040, 2327) | (651, 2295, 674, 2329) |
| F30 | tienda-2-aburrido.png | (287, 2405, 649, 2440) | (287, 2368, 649, 2395) | (287, 2403, 308, 2441) |
| F31 | tienda-3-flujo.png | (360, 715, 955, 795) | (360, 672, 955, 705) | (360, 713, 410, 797) |
| F32 | tienda-3-flujo.png | (280, 825, 1035, 900) | (170, 830, 265, 900) | — |
| F33 | tienda-3-flujo.png | (370, 1520, 542, 1575) | (390, 1632, 530, 1668) | — |
| F34 | tienda-3-flujo.png | (418, 1575, 543, 1622) | (390, 1632, 530, 1668) | — |
| F35 | tienda-3-flujo.png | (865, 1772, 970, 1815) | (800, 1822, 850, 1860) | — |
| F36 | tienda-3-flujo.png | (852, 1815, 973, 1855) | (800, 1822, 850, 1860) | — |
| F37 | tienda-3-flujo.png | (425, 1940, 562, 1985) | (430, 1892, 560, 1928) | — |
| F38 | tienda-3-flujo.png | (928, 2308, 1002, 2342) | (870, 2312, 920, 2345) | — |
| F39 | tienda-3-flujo.png | (900, 2348, 1007, 2388) | (870, 2312, 920, 2345) | — |
| F40 | tienda-3-flujo.png | (498, 2325, 580, 2362) | (420, 2318, 490, 2350) | — |
| F41 | tienda-3-flujo.png | (418, 2580, 592, 2622) | (375, 2585, 412, 2620) | — |
| F42 | tienda-4-applepay.png | (517, 912, 845, 963) | (870, 920, 960, 965) | (517, 910, 548, 965) |
| F43 | tienda-4-applepay.png | (437, 1365, 610, 1418) | (630, 1370, 830, 1415) | (437, 1363, 472, 1420) |
| F44 | tienda-4-applepay.png | (852, 1365, 1082, 1420) | (630, 1370, 830, 1415) | (1030, 1363, 1082, 1421) |
| F45 | tienda-4-applepay.png | (520, 1455, 793, 1510) | (810, 1455, 1090, 1510) | (520, 1453, 553, 1505) |
| H01 | hoy-390-dia.png (y noche) | (87, 513, 380, 540) | (50, 513, 80, 540) | (87, 513, 104, 540) |
| H02 | hoy-390-dia.png (y noche) | (87, 565, 348, 625) | (360, 565, 520, 625) | (300, 563, 348, 627) |
| H03 | hoy-390-dia.png (y noche) | (87, 703, 328, 738) | (340, 703, 520, 738) | (87, 701, 105, 740) |
| H04 | hoy-390-dia.png (y noche) | (316, 808, 465, 845) | (120, 800, 290, 850) | (316, 806, 341, 847) |
| H05 | hoy-390-dia.png (y noche) | (87, 923, 471, 958) | (480, 923, 660, 958) | (87, 921, 111, 960) |
| H06 | hoy-390-dia.png (y noche) | (87, 1285, 640, 1310) | (87, 1250, 640, 1278) | (87, 1283, 104, 1312) |
| H07 | hoy-390-dia.png (y noche) | (87, 1388, 280, 1422) | (220, 1338, 640, 1370) | (112, 1386, 140, 1424) |
| H08 | hoy-390-dia.png (y noche) | (248, 1628, 343, 1657) | (350, 1628, 430, 1657) | (248, 1626, 266, 1659) |
| H09 | plata-390-dia.png (y noche) | (87, 568, 373, 595) | (390, 568, 500, 595) | (87, 566, 103, 597) |
| H10 | plata-390-dia.png (y noche) | (87, 727, 670, 763) | (410, 782, 690, 817) | (87, 725, 105, 765) |
| H11 | plata-390-dia.png (y noche) | (87, 1280, 231, 1315) | (250, 1280, 480, 1315) | (87, 1278, 103, 1317) |
| H12 | plata-390-dia.png (y noche) | (87, 1332, 390, 1362) | (400, 1332, 500, 1362) | (87, 1330, 106, 1364) |
| H13 | plata-390-dia.png (y noche) | (512, 1325, 658, 1358) | (400, 1325, 500, 1358) | (610, 1323, 658, 1360) |
| H14 | deudas-390-dia.png (y noche) | (87, 3878, 450, 3908) | (230, 3920, 480, 3950) | — |
| H15 | deudas-390-dia.png (y noche) | (87, 675, 295, 708) | (310, 675, 500, 708) | (87, 673, 105, 710) |
| H16 | hoy-390-dia.png (y noche) | (680, 936, 694, 957) | (640, 936, 670, 957) | — |
| H17 | hoy-390-dia.png (y noche) | (626, 1506, 693, 1527) | (520, 1506, 600, 1527) | — |
| H18 | plata-390-dia.png (y noche) | (87, 1735, 238, 1765) | (260, 1735, 500, 1765) | (87, 1733, 107, 1767) |
| H19 | plata-390-dia.png (y noche) | (583, 2938, 688, 2965) | (100, 2938, 195, 2965) | (583, 2936, 598, 2967) |
| H20 | plata-390-dia.png (y noche) | (205, 2938, 282, 2963) | (100, 2938, 195, 2965) | (205, 2936, 218, 2965) |
| H21 | plata-390-dia.png (y noche) | (560, 2904, 690, 2916) | (560, 2878, 690, 2893) | — |

Diferencia con `D-interfaz.md` (también de hoy): da índigo sobre celeste 5,9 (el CSS exacto da 5,78), pestaña 6,3 / 9,9 (6,21 / 10,13), «Shopping» 10,6 (10,09; a lo bruto 10,31) y «$1,235» 14,5 (14,20; a lo bruto 14,45). En los pares de finerd las diferencias son de hasta 5 % y no cambian ningún veredicto; parte viene de leer el P3 como sRGB y parte del percentil. [V medido] En los de Homecoming de noche, D da un rango de 6,2–9,9 contra 6,16–12,08 del CSS, y «cifras de noche 9,2» contra 9,21–12,08: esas diferencias sí pasan del 20 % (D ya quedó corregido con los valores del CSS).

---

## Fuentes evaluadas

| Fuente | Qué aporta | ¿Primaria? | ¿Confiable? | Límite |
|---|---|---|---|---|
| Tus 4 capturas (PNG 1320×2868, perfil Display P3) | Los colores de finerd tal como los mostró tu iPhone | Sí, del marketing de finerd | Sí para lo que muestran | No es la app; la tienda achica y quizá recomprime |
| Capturas base de Homecoming (`scratchpad/base/`, 780 px, 2x) | Los colores de Homecoming | Sí | Sí: las saqué otra vez desde la copia y salieron idénticas (0 píxeles distintos) | Chromium en Linux, no un iPhone |
| Estilos calculados de la copia (Playwright, `scratchpad/wilmer/dom/estilos.py`) | Color, fondo, tamaño y peso reales de cada texto | Sí | Sí | Es la copia v7.55, no `app/` publicada (no la toqué) |
| Tokens CSS de `app/index.html` (líneas 17–32) | La tabla de §6 | Sí | Sí: comparé esas líneas con las de la copia v7.55 y son iguales | Solo lo que ya está en el código. `app/sw.js` del repo dice v7.51; la copia, v7.55 |
| `apca-w3` 0.1.9 (código y README, bajados de jsDelivr) | Fórmula APCA, constantes, tabla de letra mínima; matriz P3 → luminancia | Sí | Sí como método en prueba | Beta; no es norma; licencia W3 |
| WCAG 2 (fórmula de luminancia y umbrales 4,5 / 3 / texto grande / 1.4.11) | La regla que se usa hoy | Norma | Sí | La escribí de memoria; no la bajé hoy. Calza con los valores conocidos (los 6,59 del CSS) |
| `capturas-wilmer/D-interfaz.md` (hermano de hoy) | Números para comparar | No | Parcial: marcados [I] | Diferencias ≤5 %, explicadas arriba |

---

## Lo que no sé

- Cuánto contraste tiene la app real de finerd. Solo vi imágenes de venta. [NV]
- El tamaño real de la letra de finerd. Lo estimé con la escala del teléfono dibujado y una proporción de mayúscula supuesta (0,72). Las dos pruebas de 17 pt calzan con ±5 %, pero no es medición de la app. [I]
- Si la App Store recomprime las imágenes, y cuánto. [NV]
- Si Night Shift, True Tone o «Reducir punto blanco» cambian los colores de una captura de pantalla. Creo que no, pero no lo comprobé. [NV]
- Cómo se ve Homecoming en tu iPhone con SF Pro y con «Aumentar contraste». **No comprobado en iPhone.**
- Los botones, pestañas e íconos de finerd. No están en estas imágenes, o están muy chicos para medirlos.

---

## Cómo llegué aquí

- **Supuestos:** que el perfil P3 de las capturas es real, porque así guarda el iPhone. Que el teléfono dibujado es un iPhone Pro de 393 pt. Que la mayúscula mide 0,72 de la letra. Que 1 px CSS es 1 pt en el iPhone. Que el «texto grande» de WCAG son 24 px, o 18,7 px en negrita.
- **Qué pesé más:** la comprobación contra el CSS real de Homecoming. Si el método no daba los colores que yo sé que están ahí, no servía para finerd. Por eso corrí también el método malo (mediana), para ver que la prueba sí puede fallar. Falló con 92,5 %.
- **Dónde dudo:** en finerd no hay contra qué comparar. Las etiquetas finas del flujo y el naranja con halos tienen rangos anchos. APCA está en prueba. Le di espacio porque explica algo que WCAG 2 no ve: el gris de finerd «pasa» pero se ve flojo.
- **Sesgos posibles:** trabajo para Homecoming, y el resultado favorece a Homecoming. Para compensar, puse el punto débil de Homecoming (índigo sobre celeste, barra vacía, «›») tan arriba como lo de finerd. El método y la prueba los diseñé yo solo, así que falta la revisión independiente que pide la regla 12 (agente `revisor-entrega`). Además, tenía en la mano el borrador de E: puede que haya leído los números pensando en E1, E2 y E3.
- **Errores míos:** una búsqueda con `grep -n 'const WEBP'` imprimió los primeros 30 caracteres de esa línea (solo el nombre, sin datos de imagen). No lo repetí; después solo usé el número de línea. Corrí dos comandos de git que solo leen (`git log -1` y `git branch`) para ubicar la versión; ningún cambio. Las primeras búsquedas de texto en el DOM agarraron mal «LO QUE TE QUEDA» y «Lo básico», porque las encontraba dentro de otra frase. Lo corregí buscando el texto exacto antes de medir.
- **Skills:** no cargué ninguno. `dataviz` no aplica, porque no hay gráfico, solo tablas. `artifact-design` tampoco, porque es un `.md` del repo y no un Artifact. No instalé nada, no abrí ningún .xlsx y no toqué `app/`, `pruebas/`, `servidor/` ni el spec.
