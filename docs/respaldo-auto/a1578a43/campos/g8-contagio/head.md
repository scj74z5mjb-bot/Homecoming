# g8-contagio · Ataque: qué pasa DESPUÉS de meter basura

Revisado sobre v7.49 (`3e01769`), sin tocar el repo. Chromium 1194 con Playwright, app servida con `python3 -m http.server` (puerto al azar, service worker bloqueado), respaldo con `servidor/local.mjs`. Scripts, JSON y capturas en esta carpeta.
Líneas = `app/index.html` **sin** la línea WEBP (`src.html` de esta carpeta).

## Los campos y cómo se leen
Todos los campos de la app son `<input>` de texto: **ninguno tiene `type=number`**, ni `pattern`. Por eso `page.fill`, `keyboard.type` y pegar dan el mismo valor (t0_metodos.py, t0.json: 47 cargas × 3 formas en `sSal` y `sName`; lo único distinto es que pegar/fill cambia el salto de línea por espacio y `keyboard.type` lo quita; `num()` da lo mismo).

| Campo (pantalla) | type / inputmode / maxlength | Lo lee |
|---|---|---|
| sSal Salario (Ajustes) | text / decimal / — | `settings-save` 2039: `num('sSal')`, solo si > 0 |
| sHrs Horas al mes (Ajustes) | text / decimal / — | 2039: `num('sHrs')‖173` |
| sEss Lo básico (Ajustes) · eEss (hoja «Lo básico») | text / decimal / — | 2039 y `ess-save` 1995: `num()` sin revisar |
| sPay Día de pago (Ajustes) | text / decimal / — | 2039: `min(31,max(1,num‖1))` |
| sFund Ahorro al mes (Ajustes) | text / decimal / — | 2039: `num()` |
| sName Tu nombre (Ajustes) | text / — / 30 | 2039: `.trim().slice(0,30)` |
| dName, dBal, dApr, dMin, dDue, dIns (hoja de deuda) | text / decimal (dDue numeric) / **sin maxlength** | `debtSave` 1800 |
| pTotal, pInt, pIns, pDate (Ya pagué) | text / decimal; pDate `type=date` | `payConfirm` 1541, `okDate` 1547 |
| xAmt, xDate (Me cayó plata extra) | text / decimal; date | `extraConfirm` 1556 |
| fAmt (Agregar/usar ahorro) | text / decimal | `fund-save` 2072 |
| bAmt (Cambiar mi pago) | text / decimal | `budget-save` 2067 |
| yName, yAmt, yMon (gasto del año) | text **sin maxlength** / decimal / select | `yearly-save` 2077 |
| agui (Tu plata, aguinaldo) | text / numeric | evento `change` 2080 |
| Motor | — | `simulate` 1191, `cents` 1188, `hourly` 1164, `hoursFloor` 1175 |
| Logros | — | `ACH` 1715-1734, `achievements` 1763 (lo ganado no se pierde), `checkAchievements` 1776 |
| Respaldo | — | `SH_KEYS` 1885 (**incluye `earned`**), `okShared` 1908, `syncNow` 1933 |
| CSV / .ics | — | `csv` 1463, `icsEsc` 1697, `remindersICS` 1700 |

Ya conocido y no repetido: R8-01 (`num()`: «¢150.000»→150, «abc»→0, «-5000»→5000), R8-02 (saldo inválido en «Cambiar» → 0 y stickers `debt1`/`debtall`; lo vi otra vez: 15 cargas en `dBal`), R8-05, R8-06, R8-10 (montos absurdos que se salen de pantalla: 272 px con 30 nueves, hasta 5.638 px con 308), R3-01 (guardar falla en silencio), R3-03 (forma rota en localStorage → pantalla en blanco), R3-04, R3-07.

## Hallazgos
