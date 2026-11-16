# modelosindependientes.py en rojo con la v7.107: el modelo de «Ya pagué» (U2)

6 nov 2026. Sobre `origin/proto/v7107` (2302b53d, v7.107), en `/tmp/claude-0/wmod`, sin tocar código de la app ni el modelo.

## Veredicto: (b), la app está bien

La app muestra el número correcto. Lo viejo es **cómo arma cada caso el modelo**, no la fórmula del interés.

- La regla del interés no cambió. Con la pregunta pendiente descartada, el modelo y la app coinciden en los 900 casos (semillas 4242, 1 y 2) y no hay errores de consola.
- Lo que cambió es la v7.70.4 (spec 6t.8 A, aprobada): cerrar «¿Pagaste todo?» sin elegir guarda el pago como «No, me falta pagar».
- El modelo, en cada caso, a veces guarda un pago a medias con `payConfirm`. Ahí sale «¿Pagaste todo?» y queda abierta. Al armar el caso siguiente, el modelo cambia `S.debts` y `S.payments` y llama `closeSheet(true)`. Desde la v7.70.4 ese cierre guarda el pago pendiente del caso anterior **dentro del caso nuevo**, porque la deuda se llama `d0` en todos los casos. La app termina con un pago de más que el modelo no conoce.
- La persona real nunca llega a eso: no puede cambiar los datos por debajo de una hoja abierta.

**La diferencia visible en la app real es ₡0.** Las diferencias del informe salen de un estado que solo arma la prueba.

## 1. Reproducción (v7.107)

Se corrió `python modelosindependientes.py` con `CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`. Tardó 2 min 11 s. Da lo mismo que el informe de K063:

| corrida | rc | nbad | errores de consola |
|---|---|---|---|
| mp sim 600 11, d1 300 12, p6 300 13, p6 300 14 | 0 | 0 | ninguno |
| u2 300 4242 | 1 | 7 | 2 × «Transition was skipped. New ViewTransition started» |
| u2 300 1 | 1 | 0 | 2 × lo mismo (falla solo por la consola) |
| u2 300 2 | 1 | 2 | 1 × lo mismo |

Los registros están en la carpeta de trabajo, `/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad/u2/` (`run1.log`, `u2_4242_v7107.log`, `u2_2_v7107.log`).

## 2. Dónde se pone rojo

Se probó el modelo de hoy contra versiones viejas de la app (`APP_HTML`), con las semillas 4242 y 2:

| versión | rama | resultado |
|---|---|---|
| v7.65 | proto/v765 015aad15 | 0 y 0, pasa |
| v7.70.1 | proto/v7702 3fcf1638 | 0 y 0, pasa |
| v7.70.3 | proto/v7703 c7c15b2e (ya trae «¿Pagaste todo?», 6t.4) | 0 y 0, pasa |
| **v7.70.4** | proto/v7704 78174e6d | **7 y 2, más los errores de ViewTransition** |

Entre v7.70.3 y v7.70.4, `app/index.html` cambia en un solo commit:

**96668673**, «v7.70.4 (spec 6t.8 A): cerrar «¿Pagaste todo?» sin elegir guarda el pago como «No, me falta pagar»». Agrega esto al inicio de `closeSheet`:
`if(payPend&&sheetOpen()&&$('paCajitas')){const P=payPend;payPend=null;payCommit(P.id,P.tot,P.i,P.ins,P.date,false);return;}`

## 3. El cambio estaba aprobado

Spec, `docs/HOMECOMING-v7-SPEC.md`, «6t.8 · Cerrar «¿Pagaste todo?» sin elegir guarda «No, me falta pagar» (v7.70.4) · DECIDIDO A»:

> Wilmer, project chat, 28 oct 20:19:01Z: «ok toma la recomendada entonces», a la pregunta de la coordinadora de las 20:18:46Z: «Si alguien abre «¿Pagaste todo?» y la cierra tocando afuera, sin elegir nada, ¿qué hace la app? A (recomendada): guarda el pago como «No, me falta pagar». […]»

> 2. **Con A:** cerrar la pregunta de cualquier forma que use la persona (tocar afuera, arrastrar la hoja hacia abajo, el gesto o el botón de atrás, la tecla Esc) es lo mismo que tocar «No, me falta pagar» […]

> 6. **Sin texto nuevo.** No cambia la matemática […]

La regla del interés de «Ya pagué» (U2 y 8e.4) es la misma. Lo que quedó viejo es el armado de los casos en `modelo_ind_u2.py`: llama `closeSheet(true)` como si cerrar no guardara nada.

## 4. Prueba de que la causa es esa

1. **Se miró el estado de la app en cada caso que falla.** En los 9 casos la app tenía **un pago más** que el modelo, con fecha 1 o 3 de octubre. Era el pago a medias del caso anterior, guardado al cerrar (tabla de abajo).
2. **Se descartó la pregunta pendiente antes de armar cada caso** (`payPend=null`). Con eso dio 0 diferencias y 0 errores de consola en las semillas 4242, 1 y 2. También pasa con la v7.70.3.
3. **La prueba arreglada todavía puede fallar.** Se cambió el redondeo del interés en colones de `Math.round` a `Math.floor`, en una copia de la app. Con esa copia, la prueba da 32 diferencias y rc=1.

## 5. Los 9 casos, uno por uno

Hoy es el 3 oct 2026. Si la fecha del pago es futura o está vacía, se usa hoy. Interés estimado = base × tasa ÷ 1200, donde base = saldo + el capital de los pagos normales de este mes. En colones se redondea a ₡1 y en otras monedas a céntimos. El campo muestra lo menor entre lo que falta de interés este mes y (total − póliza).

«Pago colado» es el pago del caso anterior que la app guardó en el caso nuevo. «Correcto» es lo que dice el spec, calculado a mano. La app da lo mismo cuando no hay pago colado (punto 4.2).

| caso | datos | pago colado | app (con el pago colado) | correcto (spec, a mano) |
|---|---|---|---|---|
| 4242/50 | $, préstamo, saldo 1,190, 20 % supuesta, sin pagos, total $0.01 | 1 oct, $150, interés $150 | campo $0; «Los intereses de este mes ya están en tu pago del 1 de octubre» | 1190×20/1200 = $19.83 de interés; el total no alcanza, así que el campo es **$0.01** y la línea dice «Este pago no alcanza… (unos $20)» |
| 4242/194 | £, tarjeta, saldo 2,455.88, 18.5 %, sin pagos, total £5,000, fecha 15 nov (pasa a hoy) | 1 oct, 300, interés 139.31, póliza 70 | campo £0; «ya están en tu pago del 1 de octubre» | 2455.88×18.5/1200 = **£37.86**; la línea es «Calculado con tu tasa (18.5%)…» |
| 4242/204 | €, tarjeta, saldo 4,051.24, «No la sé» 30.11 %; pagos 2 sep (300/153.57) y 2 oct (120/101.65); total €0.01 | 3 oct, 15,000, todo interés | campo €0; «ya están en tu pago del 3 de octubre» | base 4051.24+18.35 = 4069.59; interés €102.11; falta 102.11−101.65 = €0.46; el campo es **€0.01** y la línea dice «no alcanza… (unos €102)» |
| 4242/237 | ₡, préstamo, saldo 1,600,000, 36.48 %, póliza ₡11,000; pagos 15 ago ×2 (con póliza) y 2 oct (30,000/22,405, sin póliza); total ₡15,000; fecha 1 oct | 3 oct, 30,000, interés 0, póliza 10,000 | intereses ₡14,000, póliza ₡1,000 | póliza que falta: **₡11,000**; base 1,607,595; interés ₡48,871, falta ₡26,466; hay ₡4,000 disponibles, así que intereses son **₡4,000** («no alcanza», igual que la app) |
| 4242/295 | ₡, tarjeta, saldo 2,000,000, 20 % supuesta, sin pagos, total ₡113,235, fecha 15 nov (pasa a hoy) | 3 oct, 300, interés 66.43 (pago de otra moneda) | **₡33,266.57** | 2,000,000×20/1200 = 33,333.33, que redondea a **₡33,333**. La app muestra 33,333 − 66.43 del interés del pago colado |
| 4242/50 y 4242/204 (2.ª fila) | los mismos casos | igual | «Los intereses de este mes ya están…» queda en `#pHint`, donde debería estar vacío | con la línea «no alcanza» afuera (`#pOver`), `#pHint` va vacío (6n.10 f, g) |
| 2/107 | $, préstamo, saldo 6,890, 20 % supuesta; pagos 2 sep (300/114.83), 1 oct (50/17.17), 3 oct extra; total $300 | 1 oct, 30,000, interés 23,110 (deja el saldo en 0) | campo $0; «ya están en tu pago del 1 de octubre» | base 6890+32.83 = 6922.83; interés $115.38; falta 115.38−17.17 = **$98.21** |
| 2/258 | $, préstamo, saldo 19,430, 2.38 %, póliza $110; pago 20 sep (con póliza); total $300 | 3 oct, 150, interés 0, póliza 110 | intereses $38.54, póliza **$0** | póliza que falta: **$110** (no hay pagos de octubre); intereses 19430×2.38/1200 = $38.54 |

En los 9 casos la app tiene razón con los datos que de verdad tenía. El modelo tiene razón con los datos que creía haber puesto. Ninguna de las dos fórmulas está mal.

## 6. Cambio que propongo al modelo (no aplicado)

Solo cambia el armado de cada caso. El modelo queda igual. Lo probé en una copia: 0 diferencias en las semillas 4242, 1 y 2, sin errores de consola; 0 con la v7.70.3; 32 con la mutación de `Math.floor`.

```diff
--- a/pruebas/modelo_ind_u2.py
+++ b/pruebas/modelo_ind_u2.py
@@ -5,6 +5,8 @@
 # en sus pagos normales (no «extra») del mes de la fecha del pago, sin bajar de 0 (`poliza_falta`). Además compara ese campo con la app (antes no se miraba).
+# Cambio del 6 nov (spec 6t.8 A, v7.70.4): cerrar «¿Pagaste todo?» guarda el pago; el caso anterior podía dejar esa pregunta abierta y closeSheet(true) guardaba su pago
+# en el caso siguiente (misma deuda d0). Se descarta la pregunta pendiente antes de armar cada caso. Sin cambio en el modelo.
 # SUPUESTO: «el mes de la fecha del pago» es el del campo de fecha después de cambiarlo (como el interés de U2), no el del día en que se abre la hoja.
@@ -70,7 +72,7 @@
-            r=await pg.evaluate("""([d,pays,cur,total])=>{S.cur=cur;S.lang='es';S.debts=[{...d}];S.payments=pays.map(p=>({...p}));S.budget=Math.max(d.min*2,1000);S.planDone=true;closeSheet&&closeSheet(true);shPay('d0',total);
+            r=await pg.evaluate("""([d,pays,cur,total])=>{if(typeof payPend!=='undefined')payPend=null;S.cur=cur;S.lang='es';S.debts=[{...d}];S.payments=pays.map(p=>({...p}));S.budget=Math.max(d.min*2,1000);S.planDone=true;closeSheet&&closeSheet(true);shPay('d0',total);
```

Otra opción, más fiel a lo que haría una persona: después de `payConfirm`, si sale `#paCajitas`, tocar «No, me falta pagar» y revisar el saldo. Así el modelo también cubriría el saldo en la rama de «¿Pagaste todo?», que hoy no revisa, porque `saved` queda en falso y se salta. Es más trabajo y necesita un modelo de esa rama escrito por quien no la construyó (regla 12).

Lo tiene que hacer un agente que no construyó la v7.70.4. Antes de subirlo hay que confirmar que falla con la v7.107 sin el cambio (ya está visto: 7 y 2).

## 7. Los errores de ViewTransition

- **Dónde nacen.** En `transition()` (línea 2271), que llama `document.startViewTransition(fn)` sin atrapar la promesa `ready`. La llamada sale del `setTimeout(…,260)` del final de `payCommit` (línea 3234), que redibuja con el fundido. Si empieza otra transición antes de que termine la primera, Chromium salta la primera y rechaza su `ready`. Playwright cuenta ese rechazo sin atrapar como error de la página.
- **En la prueba.** Pasan por el pago colado: el pago del caso anterior y el pago colado arman dos redibujos con fundido seguidos. Con el arreglo del punto 6 salen 0 transiciones saltadas en 900 casos (rastreé cada llamada a `startViewTransition`).
- **En la app real.** Puede pasar, pero solo si dos transiciones arrancan con menos de unos 0.3 s de diferencia. Por ejemplo, guardar un pago y tocar «Ahora no» en una tarjeta de Hoy casi al mismo tiempo. Lo único que pasa es que se salta el fundido. El redibujo se hace igual, porque el navegador corre `fn` aunque salte la transición, y queda un «Uncaught (in promise) AbortError» en la consola. No cambia ningún número. No comprobado en iPhone (Safari 18 también tiene `startViewTransition`). Si se quiere una consola limpia, el arreglo sería atrapar `ready` en `transition()`. Eso es código de la app, así que espera el sí de Wilmer y no lo toqué.

## Cómo llegué aquí

- **Supuse** que el modelo de hoy sirve para probar versiones viejas. Lo confirma que pase en v7.65, v7.70.1 y v7.70.3.
- **Pesé más** la prueba directa: el estado real de la app en cada caso que falla, y la corrida con el arreglo que da 0. El razonamiento lo puse en segundo lugar.
- **Dudas.** La propuesta toca `payPend`, una variable interna de la app. El modelo ya usa otras (`S`, `shPay`, `payConfirm`), pero si un día cambia de nombre, el `typeof` no avisa. Solo corrí las semillas 4242, 1 y 2, las del script.
- **Sesgo posible.** Buscaba un error de la prueba y lo encontré. Por eso hice también la mutación: la prueba arreglada sí ve un error real del interés.
- No hay revisión independiente de este informe ni de la propuesta.
