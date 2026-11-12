# Prototipo 6l: prueba con personas simuladas y adversarios (2026-10-02)

Workflow `wf_ad926c86-66e` (32 agentes, ~10,5 h, 0 errores) sobre `proto/union` @ 17ec9cb. El prototipo publicado es d6efcec (suma el anillo animado, caché v7.53).

**Veredicto:** la pantalla quedó más corta, con letra más grande y más clara, pero las 10 personas vieron el pago contado dos veces al terminar Armá tu plan (bug que ya está en v7.51, no en la app publicada v7.16). No está listo para gente real. 13 bloqueantes (10 del prototipo, 1 de antes, 2 traídos por las personas). Suite 27/27 sin errores, y no ve ninguno de los bloqueantes.

- Página de resultados: https://claude.ai/artifact/BZButdaEDYUjUm6kB3gnjf (generada por `pagina/gen.py` desde `datos.json`)
- Prototipo para probar: https://claude.ai/artifact/CK7ei7Vd3XkQqp75rb82nx (selector A–E del resalte de «Tu plan» arriba)

| Archivo | Qué es |
|---|---|
| `SINTESIS.md` | Lo central: 8 golpes, tareas por persona, bloqueantes, medición, decisiones D1–D11, límites |
| `MEDICION.md` | Antes y después, v7.51 contra el prototipo, mismo script |
| `SUITE.md` | Suite completa, prueba por prueba |
| `datos.json` | Los datos de la página de resultados |
| `personas/*.md` | Un informe por persona simulada (T1, T2 y 8 más) |
| `adversarios/*.md` | Un informe por frente (letra, primer uso, nombres, una cosa, Ajustes, Tu plata, recorrido, cuotas) |
| `recorrido/` | Investigación del recorrido que se corría, informe del constructor y tres rondas de adversario |
| `maquetas/*.md` | Camino C, Ajustes y compra a cuotas: tres rediseños cada uno (B.3–B.5) |
| `UNION-v751.md`, `adversario-union-1.md` | Unión de v7.51 con el prototipo. Ojo: `UNION-v751.md` quedó viejo en R2-09; lo vigente es 13dfeae (el año solo en pagos de otro año), según `adversario-union-1.md` |
| `UNION-recorrido.md` | Unión del recorrido arreglado |
| `workflow/` | El script del workflow y los 10 perfiles |

Todo es simulación: el mismo modelo construyó y probó, todo en Chromium (no iPhone), reloj fijo, teléfono en en-US. Ver «Qué sigue siendo simulación» en `SINTESIS.md`.
