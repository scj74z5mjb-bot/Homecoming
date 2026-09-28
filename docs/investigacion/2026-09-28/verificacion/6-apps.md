# V6 · Veredicto del escéptico sobre R6 (apps comparables y qué cobran)

Fecha: 2026-09-28. Revisé R6-apps.md contra fuentes abiertas hoy con leer.py. Priorité: lo que 6e9 usa o podría usar, lo marcado [V] que decide algo, lo tico y las reglas de las tiendas.
Copias de lo que abrí: `scratchpad/v6/*.txt`.

## Qué pude abrir y qué no
- Abiertas hoy: nequi.com.co/personas/usa-tu-plata; ynab.com/pricing; Google Play de EZer, Monefy, Wallet, Spendee y CashUp; App Store CR de BAC, BN, BCR y BPDC; App Store EE. UU. de Goodbudget; Apple App Review Guidelines (dice «Last Updated: June 8, 2026»); Apple Small Business Program; developer.apple.com/programs; El Financiero (13 jun 2026, Carlos Cordero Pérez); Delfino (31 ago 2021).
- No abrieron (429 o sin respuesta; un reintento): App Store EE. UU. de YNAB, Monefy (dos veces), Copilot, Wallet, Spendee; API de búsqueda de iTunes; blog de Nu; La Gaceta y MDZ (Mercado Pago); mizaldo.com; diquis.cachollolabs.com; ayuda de Google Play; fiskil y openbankingtracker (banca abierta CR).

## Afirmaciones, una por una

### Confirmadas (con la fuente abierta hoy)
1. **Nequi: hasta 10 bolsillos; Colchón con tiempo límite, permiso de alguien de confianza o preguntas de cultura general; Metas con nombre, fecha y descuento automático.** Confirmado en la página oficial. Ojo: R6 pone la cita en voseo («ponele nombre y definí»); el original dice «Ponle nombre a tu Bolsillo y define cuánta plata le vas a meter». Una cita entre comillas tiene que ser literal.
   - La frecuencia «quincenal» de las Metas NO está en esa página: sigue sin verificar.
2. **Goodbudget: gratis, sin anuncios, con 10 sobres normales y 10 anuales; Premium US$9.99/mes y US$79.99/año; Plus US$5.99–7.99 y US$49.99–69.99; 4,6 con unos 13 mil votos.** Confirmado en la App Store de EE. UU. Además, una reseña cuenta que cobran «twice a month» y lo manejan programando cada pago. Sirve para la quincena de 6e9.
3. **YNAB: US$14.99/mes o US$109/año (US$9.08/mes); 34 días gratis sin tarjeta; aviso una semana antes de que termine la prueba; «No need to cancel».** Confirmado en ynab.com/pricing. Matiz que R6 no dice: el «sin tarjeta» y el «no hay que cancelar» valen solo si te suscribís directo con YNAB. La página dice que las tiendas de apps pueden pedir la tarjeta.
4. **Monefy: «you don't need to fill out anything except the amount».** Confirmado en Google Play (actualizada el 16 ago 2026). Lo de sincronizar con el Google Drive o Dropbox del propio usuario sale del resumen del buscador de la ficha de Apple, que no pude abrir. En Google Play la ficha solo dice «safely synchronize data across multiple devices», y un reseñador escribe «I wish it had gdrive or onedrive sync». Por eso lo bajo a **plausible**; puede depender de la plataforma.
5. **EZer: «Gasto seguro» calcula cuánto podés gastar hoy; sin cuenta, sin nube, sin anuncios, sin conexión; Plus «menos que un café»; el desarrollador está en Kanchipuram, India.** Confirmado en Google Play. **R6 no dice lo que más pesa:** en Play tiene **2,9 estrellas con 8 reseñas y más de 5 mil descargas**, y su ficha en español es de España (€, FNAC, Metro, Barcelona). Además dice «Sin suscripción» y a la vez vende Plus. La frase «la app de gastos más privada de Costa Rica» no la pude ver (el sitio está bloqueado): queda **sin verificar**.
6. **Diquis: Android desde el 13 de mayo; iPhone «antes de finalizar el año 2026»; no pide correo, teléfono ni cuenta bancaria; «100 % offline»; respaldo en el Google Drive del usuario; ₡499 al mes en CR (US$0,99 en EE. UU.) para elegir categorías; «medio centenar de usuarios».** Todo está en El Financiero. Pero es lo que dice el fundador, sin verificación independiente.
7. **El Financiero le pone a Wallet los precios de YNAB (US$9,08 y US$14,99).** Confirmado. **Y hay más:** la misma nota pone a **Mint «sin costo»** entre las apps populares, y Mint cerró en 2024 (lo sé de memoria; no lo abrí hoy). Como fuente de precios, esa nota no sirve.
8. **Deudas en CR según El Financiero** (más de la mitad de los hogares, según Actualidades 2025 de la UCR e INEC; más de ₡10 millones de deuda promedio por persona, 2014–2024, según Cefsa y la Academia de Centroamérica; más de ₡4 millones en tarjetas por persona a fines de 2024, según Sugef). Confirmado que la nota lo dice. No abrí las fuentes originales.
9. **BAC «Mis Finanzas»: 12 categorías, 48 subcategorías, dividir un gasto, excluir movimientos, hasta 50 reglas.** Confirmado en Delfino. **Pero corrijo cómo R6 describe la fuente:** R6 la llama «casi un comunicado», y la página dice **«Presentado por BAC»**: es contenido pagado por el banco, de 2021. En la ficha de la App Store de hoy, Mis Finanzas solo dice «Revise los gastos e ingresos… Recategorice los pagos», y no da el número de categorías.
10. **Calificaciones en la App Store de CR: BAC 4,5 (4,4 mil), BCR 3,4 (2 mil), BN 2,9 (4,3 mil), BPDC 2,9 (976).** Confirmado. Detalle: **BCR Móvil sí tiene «ahorros automáticos»** (notas de versión) y R6 no lo lista. Eso no cambia que ningún banco tenga un presupuesto.
11. **Apple 3.1.1** (para desbloquear funciones hay que usar la compra dentro de la app; prohíbe llaves de licencia y códigos QR), **4.2** («beyond a repackaged website») y **5.1.1(ix)** (banca y servicios financieros los publica una entidad legal). Confirmado, guías del 8 de junio de 2026. Sobre las propinas, 3.1.1 dice «may use in-app purchase» y 3.2.1(vii) dice que un regalo ligado a contenido digital tiene que usar la compra de Apple. La conclusión de R6 se sostiene. **Faltó decir** que 3.1.1(a) y 3.1.3 permiten enlaces a otros pagos solo en la tienda de EE. UU.; para Costa Rica no aplica. Y 3.1.3(e) obliga a cobrar *fuera* de Apple los servicios que se consumen fuera de la app, lo que calza con la opción C, el acompañamiento humano.
12. **Comisión del 15 % para quien gana menos de US$1 millón; membresía de US$99 al año.** Confirmado: Small Business Program y developer.apple.com/programs («$99 annual membership»). R6 tenía los US$99 como plausibles; los subo a confirmados.
13. **CashUp: «No se recogen datos», respaldo cifrado.** Confirmado. **R6 omite** que la ficha dice **«Contiene anuncios»** y tiene más de mil descargas.

### Plausibles (no pude subirlas a verificadas)
- **Nu México: hasta 10 Cajitas** (la Cajita Turbo y la de la tarjeta garantizada no cuentan). Lo vi en el resumen del buscador del blog oficial de Nu; el blog no abrió.
- **Mercado Pago: Reservas programables en una fecha** («si cobrás el sueldo el 5…»). Coinciden el resumen del buscador, un tuit oficial de @MercadoPago («podés programar las reservas») y la prensa argentina. No abrí ninguna página.
- **Google Play: las cuentas personales creadas después del 13 nov 2023 necesitan 12 probadores durante 14 días** (eran 20 hasta diciembre de 2024). La ayuda de Google no abrió; varias fuentes secundarias coinciden.
- **Monefy sincroniza con el Drive o Dropbox del usuario** (ver el punto 4).
- **Sin banca abierta en CR para una app pequeña.** El buscador dice que el BCCR y la Sugef la están evaluando, sin un reglamento vigente. Los rastreadores no abrieron.
- **Zaldo tiene plan gratis y Pro** (resumen del buscador de mizaldo.com; el precio no aparece; el sitio no abrió).

### No pude verificar (tienda de EE. UU. con 429)
- Las listas de compras dentro de la app y las calificaciones de YNAB (4,8 con 61.669), Copilot (US$13/US$95; «US only»), Monefy (US$59.99), Wallet (US$5.99–49.99; entrar con Facebook o correo) y Spendee (US$44.99 de por vida). Están en R6 como [V] y no las pude repetir. Úsense solo como rango.

### Refutadas o corregidas
1. **Recomendación 4.1-7: «Datos de ejemplo… para enseñarle la app a alguien sin enseñar tus números».** Es falso para Homecoming hoy. En `app/index.html`, cargar un ejemplo **reemplaza tus datos**; el propio texto de la app dice «Cargar un ejemplo reemplaza tus datos: antes tocá "Descargar respaldo"…». No es un «modo demo» como el de Copilot. Decirlo así haría que alguien pierda su plan.
2. **Resumen, punto 5: «Tres patrones validan lo que 6e9 ya propone».** Que una app tenga una función no prueba que funcione. Uno de los tres «validadores», el «Gasto Seguro» de EZer, es una app con 2,9 estrellas y 8 reseñas en Play, hecha para España. Lo más que se puede decir es que otros ya lo hacen, no que esté validado.
3. **4.1-3: «Lo nuestro es mejor: por semana en vez de por día».** No hay dato que compare las dos formas. Es una opinión y hay que decirlo así.
4. **Opción B de PRO (regalo cosmético, «aparece un sticker»).** Choca con la regla que propone el mismo R6: «PRO nunca toca … los logros». En Homecoming, los stickers son los logros. Además, en la App Store un regalo digital por pagar cae en 3.1.1 (compra de Apple obligatoria).
5. **Cita de Nequi en voseo.** Está traducida, no citada. La cita literal es «Ponle nombre… define».
6. **Delfino como «casi un comunicado».** La página dice «Presentado por BAC»: es contenido pagado, no prensa.
7. **H14, «Una PWA que no está en la App Store no cae bajo estas reglas».** Se sostiene como deducción. Pero R6 no mira las reglas del propio SINPE Móvil: el Reglamento del Sistema de Pagos del BCCR y los límites diarios de cada banco. Eso queda sin verificar, no refutado.

## Contra las restricciones duras
- **Opción G (App Store con Capacitor/WKWebView):** rompe «un solo index.html, sin frameworks». R6 lo reconoce («dos versiones que mantener»).
- **Opción E (pareja o dos teléfonos):** necesita servidor y cuentas. R6 la descarta.
- **Opción C (acompañamiento con el respaldo mandado por WhatsApp):** no rompe lo técnico, pero los datos salen del teléfono. Choca con la frase «Tus datos no salen de este teléfono» que el mismo R6 recomienda (4.1-8). Si entra, la frase tiene que decir «a menos que vos los mandés».
- **Opción D (desbloqueo con «código firmado a mano»):** en la PWA se puede sin servidor, con una firma que se verifica con una llave pública en el teléfono. Pero agrega una mecánica de cobro dentro de la app que va contra «la simpleza es el secreto». En la App Store estaría prohibido (3.1.1: nada de llaves de licencia).
- **Opción B:** el sticker por pagar es un premio dentro de la app que se parece a un truco de enganche. Choca con §9 y con la regla de R6 de no tocar los logros.
- **4.1-6 (respaldo por la hoja de compartir a iCloud o WhatsApp):** no rompe nada, pero en una PWA instalada en iOS no está probado. Queda como supuesto.

## Qué faltó
- **Evidencia de que usar apps de presupuesto cambia la conducta.** Hay estudios académicos: Carlin, Olafsson y Pagel, sobre apps móviles y cargos por sobregiro en Islandia; Levi y Benartzi, «Mind the App». No los abrí hoy; los cito de memoria y hay que verificarlos. R6 solo compara funciones y precios.
- **Precios en la tienda de Costa Rica.** R6 usa la de EE. UU. y lo admite.
- **Tamaño real de las apps que usa como ejemplo.** EZer tiene 8 reseñas, CashUp más de mil descargas y anuncios, Diquis unos 50 usuarios. Sin eso parecen referentes y no lo son.
- **Apps que cerraron.** Mint cerró en 2024 y dejó a millones de usuarios sin su historial. Es el argumento más fuerte a favor de «todo en el teléfono y respaldo propio», y R6 no lo usa.
- **Reglas del SINPE Móvil para recibir apoyos** (límites diarios, qué ve el que paga del receptor, Hacienda) y **si la asesoría sobre deudas está regulada** (Sugef o Conassif). R6 los marca como pendientes; siguen abiertos.
- **Otras funciones de los bancos ticos:** los «ahorros automáticos» del BCR, BAC Objetivos. Son el «apartá cuando te pagan» que ya existe en el banco. Homecoming podría decir «si tu banco tiene ahorro automático, usalo» en vez de competir.
- **Competidores ticos más:** AhorraYa (comparador de precios) y repositorios abiertos de presupuesto para CR. Tienen poco peso; solo aparecieron en el buscador.

## Cambios propuestos al spec 6e9
Ver el objeto devuelto (correcciones_al_spec_6e9).
