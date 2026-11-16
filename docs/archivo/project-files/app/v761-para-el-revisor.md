# v7.61 · qué tiene que leer el revisor de la matemática (15 oct)

- **Repo:** `scj74z5mjb-bot/Homecoming`
- **Rama de prueba:** `proto/v761`
- **Commit:** `d58bcb1` (la app no cambia desde `ec088a6`; los dos últimos commits solo tocan pruebas)
- **Spec:** en la rama App `claude/dreamy-faraday-wt46rh`, `docs/HOMECOMING-v7-SPEC.md`. La copia de `proto/v761` puede estar atrás en lo que no es código.

## Pruebas (15 oct, 04:13Z–07:30Z): las 62, con las dos letras, pasan
Inter y Liberation Sans (`FONTCONFIG_FILE=pruebas/letra-angosta.conf`). Cada salida se leyó, no solo el código de salida. v761rev: 206 de 206 en cada letra. No está comprobado en iPhone (SF Pro).

## Spec: qué leer
1. **«v7.61 · Reglas exactas de la fecha quieta»**: C1–C7 y F1–F7. Wilmer las aprobó el 14 oct (20:19Z), con F5 A (21:17Z) y F6 A (15 oct, 04:35Z).
2. **17b** (¿Y si…? con compras a cuotas) y **17c** (el mismo ahorro de intereses que anotarlo), con la aclaración del 14 oct de noche.
3. **8b** (tarjetas p23–p26, 15 oct).
4. **8c**: pendientes que esperan a Wilmer. Incluye lo de más en ₡0 (qué deuda se nombra) y el bug de deshacer sobre «0», que viene de antes.
5. **8c-bis** (`list_and`).

## Código
En `app/index.html`: `simulate`, `f5Base`, `moreTo`, `targetDebt`, `planEndQ`, `wizFit` y la hoja ¿Y si…? («Pongo un pago extra»).

## Pruebas que importan
- `pruebas/mathcheck.py`: el motor contra una reimplementación aparte.
- `pruebas/fechaquieta_ref.py` y `pruebas/mesesref.py`: modelos escritos solo desde el spec.
- `pruebas/v761fecha.py`
- `pruebas/v761rev.py`: **leer el encabezado.** Quien construyó cambió `objetivo()` tres veces: ec088a6 (`vivos`, para las deudas pagadas enteras este mes), eb440cb (F6, el primer mes con lo de más a una deuda con saldo hoy) y d58bcb1 (sin lo de más este mes, el modelo no nombra deuda). El modelo ya no es del todo independiente en esos puntos.
- `pruebas/ysicuotas.py`
- `pruebas/cazatest.py`: f1c8d1b arregla el arnés. Los montos se escriben con el campo tocado y todo seleccionado, como una persona; antes chocaba con el foco a los 250 ms de `renderWiz`.

## Huecos conocidos (que el revisor los ataque)
- Con lo de más en ₡0, v761rev ya no compara nombres de deuda (spec 8c).
- F5 A con una deuda quitada que tiene pago este mes: `monthSplit` sobre la base contra «Cuánto va a cada deuda» puede no cuadrar. Es inferido, sin caso que lo muestre (8c).
- «Me cayó plata extra» y ¿Y si…? pueden nombrar deudas distintas cuando una quedó en cero hoy. Viene de antes (8c).
