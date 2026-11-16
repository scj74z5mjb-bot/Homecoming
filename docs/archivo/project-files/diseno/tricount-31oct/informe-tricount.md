# Tricount: cómo gana plata y qué cobrar en Homecoming

31 oct 2026. Pedido de Wil (20:38:39Z): «veo cosas ahí que es gratis y que yo estoy cobrando, entonces como hacen ellos para poder monetizar algo, por que si no, mejor solo cobro como ellos». App que mandó: App Store id349866256 = «tricount: Split & Settle Bills», vendedor Tricount SA (comprobado en la ficha).

## 1. Cómo gana plata Tricount

**Hoy no le cobra nada al usuario.** La ficha de la App Store dice «100% free, unlimited» y «No subscription, no hidden fees, no limit on tricounts or expenses». No lista compras dentro de la app. Dice tener más de 21 millones de usuarios.

**La plata la pone el dueño, que es un banco.** bunq (banco digital holandés) compró Tricount en mayo de 2022, cuando tenía 5,4 millones de usuarios (TechCrunch, 3 may 2022). TechCrunch lo describe así: Tricount «could act as the top of the funnel for Bunq products and services», y «has a large audience but doesn't generate as much revenue per user as Bunq». En palabras simples: Tricount es la puerta de entrada al banco. Cada persona que divide una cuenta es un posible cliente de bunq.

**Cómo gana bunq** (cifras de 2024, según Sifted, no leí el informe anual): 17 millones de usuarios, más de €8.000 millones en depósitos, €352 millones de ingresos por intereses y €85,3 millones de ganancia. Además cobra planes de cuenta: gratis, Core €3,99, Pro €9,99 y Elite €18,99 al mes (precios de sitios de reseñas; bunq.com no se pudo abrir).

**Cómo se conecta Tricount con el banco** (lo que encontré):
- Se puede ligar la cuenta bunq y los gastos con la tarjeta bunq entran solos al tricount (centro de ayuda de Tricount, leído solo en el resumen del buscador).
- Cuando quitaron el Premium, a quien lo pagaba le regalaron 6 meses de un plan de bunq (ayuda de Tricount, por el buscador; una página dice «Easy Money» y otra «Pro», que es el mismo plan con otro nombre).
- La ficha de la App Store declara «Data Used to Track You: Identifiers» y datos ligados a la persona (correo, nombre, teléfono) con fines de «developer advertising or marketing».

**Antes de bunq, Tricount cobraba.** Tenía anuncios y una suscripción Premium que quitaba anuncios y daba exportar a CSV y estadísticas (TechCrunch 2022; blog de Tricount, por el buscador). Un artículo belga dice que tardó hasta ~2021 en ser rentable, unos 11 años después de nacer (La Libre, solo en el resumen del buscador; no lo pude abrir). Con la «app nueva», bunq quitó el Premium y también quitó funciones: exportar CSV y PDF, modo personal, estadísticas y divisiones guardadas (ayuda de Tricount, por el buscador).

**Conclusión de la sección:** Tricount es gratis porque un banco con €352 millones al año en intereses lo paga para conseguir clientes. No es un modelo que una app independiente pueda copiar.

## 2. La comparación justa: Splitwise

Splitwise hace lo mismo que Tricount, pero es una empresa independiente (Splitwise, Inc.), sin banco detrás. Cobra:
- Ficha de la App Store (EE. UU.): «Splitwise Pro» con compras de US$2,99 a US$39,99; la ficha no dice qué precio es de qué plan; **US$4,99 al mes y US$39,99 al año parecen ser los planes de EE. UU.** (lo mismo dicen dos blogs; no comprobado en la app). «If you don't buy Splitwise Pro, you can keep using Splitwise for free.»
- Lo que cobra (según la ficha): gráficos de gasto por categoría, escaneo de recibos, respaldo en JSON, conversión de moneda, búsqueda en todo el historial, 10 GB para recibos.
- Lo que deja gratis: dividir y anotar gastos. Reseñas y blogs dicen que la versión gratis tiene anuncios y un tope de 3 a 5 gastos por día; Splitwise no publica la cifra (no comprobado).

**Tu precio (US$4,99 al mes, US$29,99 al año) parece igual al de Splitwise al mes, y más barato al año.** Splitwise sirve de referencia porque tampoco tiene un banco que le pague. Pero divide cuentas; no es una app de deuda ni de presupuesto. Las apps de presupuesto (YNAB, Monefy, Spendee, Wallet) no las revisé en este informe.

## 3. Lo que Tricount da gratis y Homecoming cobra

| Función | Tricount | Splitwise | Homecoming hoy |
|---|---|---|---|
| Anotar un gasto | Gratis | Gratis (con tope diario, según reseñas) | PRO (v7.70: «anotar un gasto y ver cuánto te queda») |
| Ver por categoría / gráficos | Estadísticas quitadas con la app nueva (dicen que vuelven) | Pro | PRO (presupuesto por grupo, después de la beta, spec 6k) |
| Varios teléfonos, compartir con otros | Gratis (lo paga bunq) | Gratis | PRO (regla del 29 set: necesita servidor) |
| Respaldo automático | Gratis (todo vive en su servidor) | Respaldo JSON es Pro | PRO; el respaldo a mano es gratis |
| Exportar | Quitado | Pro (JSON) | Exportación gratis (CLAUDE.md, v7.16) |
| El plan para salir de la deuda | No existe | No existe | Gratis (regla del 29 set) |

Dos cosas salen de la tabla:
1. **Lo que se ve «gratis» en Tricount es lo que más le cuesta a una app sin banco:** el servidor para compartir y sincronizar. Tricount lo regala porque bunq lo paga. Homecoming hoy no tiene servidor; si lo tiene, cuesta cada mes.
2. **Anotar un gasto es gratis en las dos apps.** En Homecoming es PRO. Esa es la diferencia real que viste.

## 4. Los números

Meta (memoria del project, 14 oct): que lo que entra pague las herramientas (~US$138 al mes) más mantener la app viva. Cuenta: US$138 + cuenta de Apple (US$99 al año = US$8,25 al mes) + dominio ≈ **US$150 al mes**.

Lo que te queda por persona, con la comisión de Apple de 15 % (Small Business Program, menos de US$1 millón al año; página de Apple):

| | US$4,99 al mes | US$29,99 al año |
|---|---|---|
| Neto al mes, sin IVA dentro del precio | US$4,24 | US$2,12 |
| Neto al mes, si el IVA de 13 % sale del precio | US$3,75 | US$1,88 |

Personas pagando para llegar a US$150 al mes:

| Mezcla | Sin IVA dentro | Con IVA dentro |
|---|---|---|
| Todos anuales | 71 | 80 |
| 70 % anual, 30 % mensual | 55 | 62 |
| Mitad y mitad | 48 | 54 |
| Todos mensuales | 36 | 40 |

Las cifras están redondeadas hacia arriba (36 × US$4,24 = US$152,64 llega; 35 no).

**Unas 36 a 80 personas pagando cubren la meta.** Cuántas personas usando la app hace falta depende de cuántas pagan. No tengo una fuente para Costa Rica. Con el 2 % que supuso Tablero el 14 oct (supuesto del project, no un dato): 1.800 a 4.000 personas activas. Con 5 %: 720 a 1.600.

**Ningún precio cubre los US$150 durante la beta.** La beta es chica y no cobra. Hasta tener unos miles de personas usando la app, las herramientas las pagás vos, cobrés o no.

El 15 % de Apple no es automático: hay que inscribirse al Small Business Program. Si no, la comisión es 30 %.

Sobre el IVA: Hacienda cobra 13 % a servicios digitales del exterior que estén en su lista, y lo cobra el banco de la tarjeta, encima del precio (crhoy, Observador, La Nación). Si Apple está en la lista, la persona paga ~US$5,64 al mes o ~US$33,89 al año, y a vos te llega el neto sin IVA. No comprobé que Apple esté en la lista de hoy (en 2020 estaba iTunes, según el titular de La Nación). Es pregunta para el contador, que ya está en la lista de antes de lanzar.

**Anuncios en vez de cobrar:** no tengo una fuente de cuánto paga un anuncio en una app de Costa Rica. Si fuera US$1 a US$3 por cada 1.000 anuncios vistos (supuesto mío, sin dato), US$150 al mes pide 50.000 a 150.000 anuncios vistos al mes. Pero el problema no es el número: en una app de finanzas, los anunciantes más probables son prestamistas y tarjetas. Eso choca con una app que saca a la gente de la deuda. No lo recomiendo.

## 5. Recomendación

**Decisión de Wil (31 oct 2026, 22:23:34Z, tarjeta «¿Pasamos a gratis anotar un gasto y ver cuánto te queda?»): «Sí, gratis; PRO lo demás».** Anotar un gasto y ver cuánto te queda pasa a gratis. El PRO queda con el presupuesto por grupo, el respaldo automático, varios teléfonos y la pareja, a US$4,99 al mes y US$29,99 al año. Falta: spec (App) y libro de decisiones (Tablero y Diseño).

**No cobrés «como ellos».** «Como ellos» es cobrar cero al usuario, y eso solo funciona porque un banco paga la cuenta para ganar clientes. Homecoming no tiene ese banco. Con cero, no llegás a los US$150.

**Mantené el precio: US$4,99 al mes y US$29,99 al año.** Parece ser lo que cobra Splitwise, que no tiene banco detrás. Bajarlo a US$2,99 pide 60 personas pagando al mes en lugar de 36 (todos mensuales), y nada indica que un precio más bajo traiga tanta gente más.

**Agregá una prueba gratis de 7 días en el plan anual** (idea de la consulta independiente). No cuesta nada. Que suba cuántos pagan es una idea común en apps, pero no tengo un dato que lo mida.

**Gratis (cambio que necesita tu sí):**
- Todo lo de salir de la deuda, como ya dice la regla del 29 set.
- **Anotar un gasto y ver cuánto te queda.** Hoy es PRO. Tricount y Splitwise lo dan gratis, y tu propia regla dice: «Si algo de PRO hace falta para salir de la deuda, pasa a lo gratis». Saber cuánto te queda en el mes es parte de no endeudarse más.
- El respaldo a mano y exportar, como hoy.

**PRO:**
- El presupuesto por grupo con montos y barras (spec 6k), cuando exista. Ojo: no necesita servidor. Va en PRO porque es lo extra, como los gráficos por categoría que cobra Splitwise, no porque cueste. La regla del 29 set no lo impide: no toca la matemática, el plan, los recordatorios ni los logros.
- Respaldo automático, varios teléfonos y la pareja. Son lo único con costo de servidor cada mes.
- Más adelante, lo que Splitwise cobra y vos no tenés: gráficos por grupo, historial largo, foto del recibo.

**Otros caminos que pesé (con la consulta independiente):**
- **Pago único** (por ejemplo US$19,99, neto ~US$17): pide unas 9 compras nuevas cada mes, para siempre, contra un costo que se repite cada mes. No.
- **Propina** (botón «Apoyá la app»): la consulta independiente estima que la deja 0,5 % a 1 % de la gente, con US$1 a US$5; con 1.000 personas, US$10 a US$50 al mes. Es su estimado, sin fuente. Puede convivir con el PRO; no alcanza sola.
- **Precio en colones:** hasta donde sé, la App Store de Costa Rica cobra en dólares y Google Play permite colones. No lo comprobé. No cambia la meta.
- **Google Play:** no lo revisé. Hasta donde sé, cobra 15 % en suscripciones, igual que Apple con el programa chico. No comprobado hoy.

**Riesgo de mi recomendación:** si anotar gastos pasa a gratis, el PRO de la beta queda casi vacío hasta que existan el presupuesto 6k y el respaldo automático. Hoy eso no cambia la plata, porque en la beta no se cobra (spec, «en la beta no se cobra»). Sí cambia qué preguntás en la beta sobre si pagarían.

## 6. Fuentes y qué tan confiables son

- **App Store, ficha de Tricount** (apps.apple.com/app/id349866256). Fuente primaria. Lo de privacidad lo declara el dueño y Apple no lo verifica.
- **App Store, ficha de Splitwise** (apps.apple.com/us/app/splitwise/id458023433). Primaria. No dice qué precio es de qué plan.
- **Apple, Small Business Program** (developer.apple.com/app-store/small-business-program/). Primaria.
- **TechCrunch, 3 may 2022, «Bunq to acquire group expenses app Tricount»**. Periodismo de tecnología, secundario; se apoya en el comunicado de bunq. Sesgo conocido: cubre startups con tono favorable.
- **Sifted, resultados 2024 de bunq** (sifted.eu/articles/bunq-profitability-us-expansion). Secundario, financiado en parte por el Financial Times. No leí el informe anual de bunq.
- **Centro de ayuda y blog de Tricount, La Libre**: solo los leí en el resumen del buscador. Las páginas tricount.com, help.tricount.com, blog.tricount.com, bunq.com y lalibre.be están bloqueadas en la red de este entorno.
- **Precios de bunq** (fintechcompass.net, winfuture.de y otros por el buscador). Sitios de reseñas, a veces con enlaces de afiliados; se contradicen en un precio.
- **Consulta independiente** (31 oct, esfuerzo high): rehízo las cuentas, corrigió 5 celdas redondeadas hacia abajo y propuso la prueba gratis, el pago único y la propina. Sus estimados de propina no tienen fuente.
- **Tope diario y anuncios de Splitwise** (getfinny.app, itvoice.in, Trustpilot por el buscador). Blogs de competidores y reseñas. Débiles; por eso digo «según reseñas».
- **IVA 13 % en Costa Rica** (crhoy.com, observador.cr, nacion.com por el buscador). Prensa costarricense; no leí la resolución de Hacienda.
