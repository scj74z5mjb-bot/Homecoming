# Copilot Money: «To Review» e Intelligence, contra la ayuda oficial (2026-10-12)

15 lecturas con `curl -sS -L` (todas 200). WebSearch solo para hallar URLs. Fecha = `dateModified` de la página. Guardadas en `captura-verificacion/cop/`. No probado en la app.

| # | Afirmación del research | Veredicto | Cita exacta (fuente) |
|---|---|---|---|
| 1 | Predice la categoría solo tras 30 transacciones revisadas | **Confirmado con matiz** | «If you're new to Copilot, you'll see that you need to review 30 transactions before this is enabled for your account.» [1] / «Once you've reviewed at least 30 transactions, Copilot Intelligence will start showing a suggested transaction type and category for each transaction.» [2]. Matiz: vale para cuentas nuevas; sugiere tipo y categoría (la ayuda no dice «grupo»); y pasados los 30 solo aplica si está seguro: «it won't apply it» [1]. |
| 2 | Pide dejar «To Review» en 0 | **Confirmado** | «Copilot Intelligence gets smarter with every transaction you review, so make sure to keep your To Review inbox at 0!» [1] (es un consejo, no una regla). |
| 3 | Las nuevas llevan un punto celeste | **Confirmado** | «Blue dots indicate transactions that need to be reviewed.» [3]; «The light-blue unreviewed transaction indicator will show next to any transactions for review throughout the app» [4]. |
| 4 | Se marcan revisadas de a varias | **Confirmado** | «Transactions can also be marked as reviewed in bulk.» [3][4]; en Inicio: «you can tap MARK AS REVIEWED and they will be dismissed.» [5]; web: «Apply actions to multiple transactions at once, including changing the category, review status…» [4]. |
| 5 | En la web, la tecla R marca revisada | **Confirmado** | «R for marking it as Reviewed» [4]. Matiz menor: también en Mac e iPad [8]. |
| 6 | Si nunca revisás, el modelo no aprende | **Confirmado con matiz** | No hay frase literal. Lo que dice: «better predict your transactions' categories based on the transactions you've reviewed in the past» [1]; sin 30 revisadas no se activa [1]; «the system will learn from your edits» [6]. Es consecuencia lógica, no texto. |

**Resultado: 4 confirmados, 2 con matiz, 0 falsos, 0 sin verificar.**

## Extra: ¿una transacción que nunca revisás cuenta en el presupuesto?
**No se pudo verificar: la ayuda no lo dice.** «To Review» muestra «new transactions that have been imported but have not been marked as reviewed by you» [5]; «Review Status» aparece solo como filtro [4]. Lo único documentado para sacar un gasto de los totales es excluirlo: «you can exclude transactions to prevent them from affecting your spending totals across the app» [7]. Inferencia mía (no escrita): revisar y contar son cosas aparte, o sea, lo importado cuenta antes de revisarlo. Además, sin predicción Intelligence, «Copilot will take care of categorizing the transaction as normal» [1].

## Fuentes (todas help.copilot.money/en/articles/, salvo [9])
[1] 8182433-copilot-intelligence-for-spending (2026-08-20; igual en intercom.help/copilotmoney/en/articles/8182433-…) · [2] 11157550-quick-start-guide (2026-08-27) · [3] 9834380-transaction-dot-color-guide (2025-03-27) · [4] 11780342-copilot-money-for-web (2026-08-20) · [5] 6045480-dashboard-tab-overview (2026-04-14) · [6] 10761907-transactions-faq (2026-08-26) · [7] 9718801-excluding-transactions (2026-02-20) · [8] 7668990-bulk-editing-transactions (2026-03-10) · [9] www.copilot.money/dispatch/copilot-intelligence (5 sep 2023, lanzamiento). Leídas sin aportar: transactions-tab-overview, dashboard-faq, copilot-money-for-macos (repite [4]), categories-tab-overview. Todas son fuente primaria (la empresa); no hay prueba independiente de cómo se comporta la app.
