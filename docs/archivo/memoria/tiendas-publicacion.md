---
name: tiendas-publicacion
description: Publicar Homecoming en App Store y Google Play: documento de referencia y restricciones clave (13 nov 2026)
metadata:
  type: project
  modified: 2026-11-14T08:27:47.869Z
---

Documento para Wil: «Homecoming en App Store y Google Play» https://claude.ai/artifact/8Q63vzAiV1XzAmrgiQoJLW (13 nov 2026, hilo «Explicar cómo publicar en App Store y Google Play»). Fuentes oficiales leídas ese día; comprobar de nuevo si pasan meses.

Restricciones que cambian el plan:
- Google, cuenta personal nueva: prueba cerrada obligatoria, 12 testers con Android, 14 días seguidos, y luego solicitud de producción (hasta ~7 días). Además verificar un teléfono Android real. Wil usa iPhone: necesita un Android.
- Google exige cuenta de organización (D-U-N-S, hasta 30 días) a «productos y servicios financieros» (gestión de dinero, consejo personalizado). Apple 5.1.1(ix) parecido. Homecoming es zona gris. DECIDIDO (Wil, tarjeta 13 nov 22:31Z): cuentas PERSONALES ya, y en paralelo preguntar al soporte de Google Play si cuenta como finanzas.
- Mac: ESTADO dice no usar la Mac del trabajo; sin Mac propia, compilar iOS en una Mac en la nube. «Tu respaldo» (6j, con servidor) debe seguir apagado para declarar «no recogemos datos».
- Cada update se revisa en las dos tiendas. Envuelta → nativa es update si se mantiene el mismo bundle ID / application ID y la firma.
- Datos: guardar con almacenamiento nativo (Capacitor Preferences) desde la 1.0 empacada, si no la nativa no los encuentra. Usuarios de la PWA pasan con el respaldo.
- Apple rechaza la palabra «beta» en la tienda (2.2): usar TestFlight.

- EMPAQUE (14 nov): rama `claude/tiendas` (sobre beta-prueba v7.115), carpeta `tiendas/`: Capacitor 8, assets desde ICONO-A, ficha-es.md (espera sí de Wil), PrivacyInfo.xcprivacy, prueba `tiendas/herramientas/revisar.py`. Cambios que necesita la app (hilo App, spec primero): recordatorios sin /api/cal/, PRO sin precio o con compra de tienda, modo tienda sin BETA/WhatsApp, descargas con compartir nativo, service worker apagado en la app, guardado en Preferences. Tarjetas del 14 nov: íconos A–D (APROBADOS, Wil 08:00:26Z), ficha (APROBADA 08:00:31Z), identificador cr.homecoming.app (DECIDIDO, Wil 08:26:15Z; no cambiar nunca), PRO (ESCONDIDO en la versión de tienda de diciembre, Wil 08:02:44Z).

**Why:** Wil quiere mostrarla en diciembre 2026 y pasar a nativa después sin perder usuarios.
**How to apply:** antes de empacar o abrir cuentas, leer el documento y la decisión de cuenta. Ver [[plan-beta]].

- GUARDADO (14 nov 09:41Z, Wil: «quiero que se puedan guardar datos siempre de forma local y segura»; plan de tiendas completo, después de la beta v8): `tiendas/guardado/` en claude/tiendas (06ebb734). HCStore = dos copias (WebView + Capacitor Preferences), sobres con n y suma, ~abrir, ~danado, lápidas, escape para XML de Android, solo lectura si la nativa no se lee. Pruebas de un agente que no construye: estres.js 3000/3000 (10000/10000 semillas 1–4), seguridad.js 74/74, red.py 4/4. Hallazgo A1: hoy load() pisa un JSON dañado con el ejemplo. D1 cifrado propio: NO, solo el del teléfono (Wil, tarjeta 14 nov 14:37:03Z). Pendiente de Wil:, D2 copias del sistema encendidas (recomendado), texto nuevo «No pude abrir tus datos. Cerrá la app y abrila otra vez.» (va al spec del hilo de App). Copia del plan: /mnt/project-files/tiendas/guardado-PLAN.md.
