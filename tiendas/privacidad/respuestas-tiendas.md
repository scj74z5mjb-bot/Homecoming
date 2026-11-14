# Respuestas de privacidad para las tiendas (BORRADOR)

Valen solo si la app empacada cumple las tres condiciones de abajo. Si cambia una, cambian las respuestas.

**Condiciones:** (1) «Tu respaldo» apagado (hoy lo está: `SW_RESPALDO` solo se enciende con `window.HC_RESPALDO===true`); (2) recordatorios con avisos del teléfono, **sin** el calendario que sube nombres de deudas y fechas a `/api/cal/`; (3) sin analítica ni reportes de fallos de terceros.

| Tienda | Pregunta | Respuesta |
|---|---|---|
| Apple, App Privacy | ¿Recogés datos de esta app? | No |
| Apple, archivo de privacidad (`PrivacyInfo.xcprivacy`) | Rastreo / datos / APIs con razón | Sin rastreo; sin datos; UserDefaults con razón CA92.1 (lo usa Preferences, según la doc de Capacitor) |
| Google, Data safety | ¿Recoge o comparte datos? | No recoge, no comparte |
| Google, funciones financieras | ¿Qué ofrece? | «La app no ofrece funciones financieras». Ojo: la lista trae «Consejo financiero» y «Otro»; un plan de pago personalizado podría leerse así. Se decide con la respuesta del soporte de Google |
| Las dos | URL de la política | Pendiente del hilo legal. El borrador de la beta dice «Tus números se quedan en tu teléfono»; para la app hay que reescribirlo (lo dice el mismo borrador) |
