## Resultado contra 475c08b (`contra-475c08b.txt`)

- **17 casos fallan, todos por valor** (claves `ok_*` falsas; ninguno por excepción, selector, consola ni `inconcluso`): l01 l02 l04 l06 l07 l08 l10 l12 l13 l14 l16 l18 l19 l21 l23 l24 l25.
- **12 controles pasan**: l03 l05 l09 l11 l15 l17 l20 l22 l26 l27 l28 l29. Cada grupo tiene al menos uno: 2 (l03), 5 (l05, l27), 11 (l09, l26), 4 (l11), 1 (l15), D9 (l17), D7 (l20, l28), D2 (l22, l29).
- l21, l22 y l29 midieron en el primer intento (`info_intentos` = 1), con la máquina cargada (carga 5 a 8 en 4 núcleos).

HEAD84

### Que también pueden pasar, y que los controles pueden fallar (regla 12)
Fuera de la carpeta, en el scratchpad (no se entrega): `lista6l-verif/` (del autor) y `autor6l/mut/` (segunda vuelta). Los mutantes de la crítica están en `critica6l/mut/`.
- **Pueden pasar:** con el parche de verificación del autor (`lista6l-verif/parche.py`, unas 20 líneas que hacen lo que dice el spec; no es el arreglo) **pasan los 29** (`autor6l/rparche.json`).
- **Los controles pueden fallar:** con el mutante «se pasó de la raya» (`lista6l-verif/parche-mal.py`), 10 de los 12 controles fallan, cada uno por su valor: l03 l05 l09 l11 l15 l17 l20 l22 l26 l27. l28 y l29 pasan ahí, porque ese mutante no toca lo suyo; cada uno cae con su propio mutante (tabla de abajo).
- **Cada forma equivocada cae donde tiene que caer** (53 corridas más las 12 de los controles con parche-mal, `autor6l/mut/mutantes.json`). Todos sobre el parche de verificación. En cada fila, las demás pruebas del grupo pasan:

  | Forma equivocada | De quién | La atrapa (por valor) |
  |---|---|---|
  | 11 solo con la tasa supuesta, no con empates | crítica (m11a) | l24 (paso 4, Deudas y Tu plan) |
  | 11 con una tasa supuesta en cualquier deuda | crítica (m11b) | l26 |
  | 11 sin la variante de compras a cuotas | crítica (m11c) | l25 (Deudas) |
  | 5 mira también las deudas en ₡0 o terminadas | crítica (m5) | l27 (ES y EN) |
  | D7 pone el último tipo en todo formulario de Deudas | crítica (m7) | l28 (a) |
  | D7 pone compra a cuotas al corregir en el paso 1 | autor | l28 (b) |
  | D2 transparente pero se sigue tocando | crítica (mD2a) | l21 (`ya_no_se_toca` y vuelve un instante al subir) |
  | D2 sin píldora en toda la bienvenida | crítica (mD2b) | l23 (guardia) |
  | D2 un solo reloj para todas las pantallas | crítica (mD2c) | l29 |
  | D2 se va a los 3 s | autor | l21 (`a_los_5s_sigue`) y l29 |
  | D2 se va a los 10 s | autor | l21 (`a_los_7_6s_se_fue`) |
  | D2 vuelve al cambiar el tema | autor | l21 (tema y tamaño) |
  | 2 el campo del paso 1 dice 30 | autor | l03 (`wiz_campo_dice_31`) |

- **Máquina lenta no es un valor:** con una copia del parche que traba la página unos 0,6 s cada 1,2 s (`autor6l/mut/z_lenta`), l21 sale `inconcluso` después de 3 intentos (no `valor`). l22 y l29 pasan (sus ventanas cortas sí se alcanzaron a medir).
- Ojo: el parche de verificación y mis mutantes los escribí yo, el mismo que escribió las pruebas. Los de la crítica, no. Muestran que se puede pasar y que cada clave puede fallar, no que el arreglo de verdad vaya a pasar.
