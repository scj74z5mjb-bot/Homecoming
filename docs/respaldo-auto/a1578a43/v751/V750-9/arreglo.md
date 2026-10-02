# V750-9 · «Todas mis deudas» guardada por v7.49 ya no se borra en Armá tu plan

**Estado: listo.** Sin cambio visible. No toca textos, diseño ni matemática.

## Qué pasaba
- `isOnbDebt` reconocía por el nombre cualquier deuda sin la marca `onb`.
- v7.49 guardaba sin marca las deudas que la persona anotaba. Por eso una deuda propia llamada «Todas mis deudas» pasaba por la de la bienvenida.
- `wizOpen` la sacaba de la lista y `wizFinish` la borraba.
- Lo reproduje en este worktree antes de tocar nada:
  - (b) restaurar el archivo: solo queda `["Tarjeta"]`.
  - (c) el mismo teléfono que pasa de v7.49 a v7.50: queda `[["Tarjeta",false]]`.

## Arreglo (una línea, `app/index.html` 1581)
```js
function isOnbDebt(d){return d.onb!=null?!!d.onb:(S.planDone!==true&&(d.name===I18N.es.ob_debt_name||d.name===I18N.en.ob_debt_name));}
/* v7.51 · V750-9 · … */
```
- Con el plan ya terminado, el nombre deja de contar: una deuda sin marca no es la de la bienvenida. Esa deuda lleva `onb:true` desde el primer commit (a5b90f3, v7.16), y Armá tu plan la quita al terminar.
- `needsPlan` no cambia: con `planDone===true` ya devolvía `false` antes de llamar a `isOnbDebt`.
- Lo único que cambia es `wizOpen`, cuando `planDone===true`:
  - la deuda queda en la lista;
  - el paso 2 trae lo de más ya escrito, como con cualquier plan terminado.
- Elegí la primera opción del hallazgo y no «quitar el respaldo por nombre». Si hubo versiones antes de git (v7.0–v7.15) sin la marca, una bienvenida sin terminar el plan se sigue reconociendo por el nombre (control d).

## Prueba nueva: `pruebas/v751/v750-9.py`
Usa `APP` y `CHROME` del entorno, `assert`, reloj fijo (2026-10-01) e imprime JSON. Con `SOLO=b` corre un solo caso.

Para simular v7.49, hace la bienvenida y Armá tu plan con «Todas mis deudas» y «Tarjeta». Después borra `onb` de cada deuda, igual que el `wizFinish` de v7.49 (`delete x.onb`).

Casos:
- **b:** se restaura el archivo desde Ajustes y se termina Armá tu plan. Las dos deudas siguen, también después de recargar.
- **c:** se carga el localStorage de v7.49, se recarga y se termina Armá tu plan. Las dos deudas siguen.
- **a (control):** un archivo recién salido de la bienvenida (`onb:true`) se restaura, y Armá tu plan lo reemplaza por «Tarjeta BCR».
- **d (control):** con el plan sin terminar, una deuda de bienvenida sin marca se reconoce por el nombre (`needsPlan` da true y la lista de Armá tu plan queda vacía).

Resultados:
- **Sin el parche:** exit 1. Falla en b con `en_arma_tu_plan: ['Tarjeta']`. Con `SOLO=c` falla con `tras_terminar: [['Tarjeta', False]]`.
- **Con el parche:** exit 0, los cuatro casos dan lo esperado y no hay errores de consola.

## Pruebas existentes
Corrí todas con el parche y leí sus valores, no solo el código de salida:
- **Sin servidor:** campostest, wiztest, onbtest, invariantes, journey, hoytest, v725test, v727test, v729test, v734test, mathcheck y nametest. Todas dan exit 0.
  - campostest a1 sigue igual: `["Todas mis deudas","All my debts"]`, y el control da `["Tarjeta BCR"]`.
  - mathcheck: 240 escenarios y 0 diferencias; 400 escenarios nuevos y 0 diferencias.
- **Con servidor:** synctest, syncfix y seguridadtest. Corrieron en una copia en el scratchpad con puertos al azar (41673, 43157 y 33156). Esa copia tiene enlaces a `app/` y `servidor/` del worktree.
  - Las tres dan exit 0, sin `false` inesperados y con 0 errores.
  - synctest falló en la primera corrida porque a mi copia le faltaba `servidor_unidad.mjs`. Fue culpa del arnés, no de la app. Con el archivo, pasó.
- Los `false` que aparecen en los logs son los esperados: rechazos de datos malos en campostest a3, seguridadtest y `after/onb`.

## Lo que queda fuera (no es de este hallazgo)
- **H3:** un teléfono con v7.49 junto a uno con v7.50 sigue borrando la deuda. Ese código corre en el teléfono viejo y no se arregla desde aquí.
- Un caso raro: la persona, en v7.49 y antes de terminar Armá tu plan, anotó desde Deudas otra deuda con el mismo nombre que la de la bienvenida. Esa todavía se trata como la de la bienvenida.
- No subí el caché ni toqué el spec ni CLAUDE.md: eso va con el cierre de la versión v7.51.

## Skills
- **Usé `code-review`** en nivel bajo, sobre el diff. No encontró nada. Confirmó que `needsPlan` no cambia.
- **No aplicaban:** artifact-design, dataviz, artifact-diagramming, docs y docx. El entregable es un parche y un .md en una ruta fija.

## Cómo llegué aquí
- **Qué supuse:**
  - Que v7.49 es el mismo código que la copia `rf/v749` del verificador (`557af4a^`). Simulé sus datos con la app actual quitando `onb`, para que la prueba no dependa del scratchpad ni de la historia de git.
  - Que `planDone` existe desde el primer commit. Lo vi en a5b90f3: `planDone`, `onb:true` y `needsPlan` ya estaban ahí.
- **Qué pesé más:** no perder datos. Con el guardia, lo peor que puede pasar es que una deuda vieja de bienvenida aparezca en la lista de Armá tu plan. Eso solo pasaría en una versión antes de git, con el plan terminado. Se ve y se puede quitar, mientras que antes se borraba sin aviso.
- **Dudas:**
  - Cómo guardaban la deuda de bienvenida las versiones de antes de git. No hay forma de verlo desde el repo.
  - No probé en iPhone, solo en Chromium.
- **Sesgos posibles:** seguí la primera opción que traía el hallazgo. Pude darle más peso del debido por venir ya escrita. La comparé con la otra opción y la elegí por el caso de antes de git.
