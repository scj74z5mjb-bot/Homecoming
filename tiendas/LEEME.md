# Empaque de Homecoming para App Store y Google Play

Rama `claude/tiendas`, sobre `beta-prueba` v7.115. No toca `app/`. Explicación general para Wil: documento «Homecoming en App Store y Google Play» (13 nov 2026).

## Herramienta: Capacitor 8, para iPhone y Android

| Opción | Por qué sí o no |
|---|---|
| **Capacitor 8 (elegida)** | Mete `app/` dentro de la app: funciona sin internet y no depende de Netlify. Un solo proyecto para las dos tiendas. Trae las piezas nativas que pide la revisión de Apple (4.2): guardado nativo (Preferences), avisos locales, compartir y archivos. Es lo que la investigación ya suponía. |
| Envoltorio de Android que abre la web (TWA, PWABuilder) | Carga la página de internet: sin internet o con Netlify caído no abre. Solo sirve para Android. |
| Cordova | Más viejo; Capacitor es su sucesor del mismo origen. |
| Nativa completa (SwiftUI y Kotlin) | De 2 a 4 meses y tres motores de matemática. No cabe en diciembre. |

Requisitos de Capacitor 8 (docs oficiales, 14 nov 2026): Xcode 26, Node 22 o más, Android Studio 2025.2.1, iOS 15 o más, Android minSdk 24 y targetSdk 36 (lo que Google exige desde el 31 ago 2026).

## Qué hay en esta carpeta

| Archivo | Qué es |
|---|---|
| `capacitor.config.json` | Configuración: identificador, nombre, `webDir: ../app`, sin `server.url` (archivos dentro de la app). El proyecto nativo vive en `tiendas/`, y Capacitor resuelve `webDir` desde ahí. El identificador `cr.homecoming.app` lo eligió Wil (tarjeta, 14 nov 08:26:15Z); no se puede cambiar después de la primera subida. |
| `privacidad/PrivacyInfo.xcprivacy` | Archivo de privacidad de Apple: sin rastreo, sin datos, UserDefaults con razón CA92.1 (Preferences lo usa). Va dentro del proyecto de Xcode. |
| `privacidad/respuestas-tiendas.md` | Borrador de App Privacy, Data safety y funciones financieras, con las condiciones para que valgan. |
| `assets/` | Fuentes para `npx capacitor-assets generate`: `icon-only.png` (el ícono aprobado ICONO-A, 1024, copiado sin cambios de la rama Diseño), `icon-foreground.png` y `icon-background.png` (ícono adaptable de Android), `splash.png` y `splash-dark.png` (arranque). Aprobados por Wil (foto A–D, 14 nov 08:00:26Z). Se generan con `herramientas/recursos.py`, que pinta la marca con el CSS real de la app, como `css_marca.py` de Diseño. |
| `ficha-es.md` | Ficha en español, aprobada por Wil (14 nov 08:00:31Z). |
| `capturas.md` | Qué capturas, en qué tamaños. |
| `herramientas/revisar.py` | Prueba: tamaños, transparencia, zona segura, fondo y colores del arranque, límites de caracteres, palabras prohibidas, marcas y avales falsos. Se vio fallar con: título de 31 caracteres, ícono opaco, ícono agrandado, arranque de noche con fondo de día, y «Visa», «Mastercard», «WhatsApp», «número 1», «aprobada por la SUGEF». No revisa si lo que dice la ficha es cierto en la app: eso lo revisa una persona. |

## Lo que le toca al hilo de App (spec primero, nada de esto está hecho)

1. **Guardado:** `localStorage` (26 llamadas) pasa a `HCStore`, una capa con dos copias (WebView y Preferences). El sistema puede borrar el `localStorage` de la app (docs de Capacitor). Plan, prototipo y pruebas: [`guardado/PLAN.md`](guardado/PLAN.md). Necesita `@capacitor/preferences` en el proyecto. Wil pidió (14 nov) que el guardado sea siempre local y seguro; va completo, después de la beta v8.
2. **Service worker apagado dentro de la app.** Hoy se registra si el protocolo empieza con `http`; en Android, Capacitor sirve desde `https://localhost`, así que se registraría y podría servir una versión vieja después de un update de la tienda.
3. **Descargas:** el respaldo, el CSV y el `.ics` usan `a.download`, que dentro de la app no baja nada. Hace falta compartir nativo (Share y Filesystem).
4. **Recordatorios sin servidor.** En iPhone, el calendario sube nombre de cada deuda y fecha a `/api/cal/` (Netlify). Dentro de la app el protocolo es `capacitor:` y esa dirección no existe: hoy cae al archivo que «se abría en blanco» (v7.85). Hace falta pasarlo a avisos del teléfono. Mientras exista ese envío, App Privacy y Data safety no pueden decir «no recogemos datos». «Tu respaldo» ya viene apagado (`SW_RESPALDO`).
5. **PRO escondido en la versión de tienda de diciembre** (Wil, tarjeta, 14 nov 08:02:44Z): ni precio ni PRO. Hoy la app muestra «US$4,99 al mes o US$29,99 al año».
6. **Modo beta:** `const BETA=true` enciende «Contanos» por WhatsApp; el texto del PRO dice «En la beta es gratis». Apple rechaza «beta» (2.2). Hace falta un modo tienda.
7. **Archivos que no van:** con `webDir: ../app` entran `encuesta.html` (número de WhatsApp y «beta») y `sw.js`. Mejor un paso que copie solo lo necesario.
8. **Piezas nativas para la regla 4.2 de Apple:** avisos locales y compartir nativo. Face ID, opcional.

## Pasos cuando haya Mac y cuentas (dentro de `tiendas/`)

```
cd tiendas
npm init -y && npm i @capacitor/core @capacitor/cli @capacitor/ios @capacitor/android @capacitor/preferences
npm i -D @capacitor/assets
npx cap add ios && npx cap add android
npx capacitor-assets generate
npx cap sync
```
Después, en Xcode: dejar la app solo para iPhone (familia de dispositivos 1; creo que la plantilla trae iPhone y iPad, no comprobado) y agregar `privacidad/PrivacyInfo.xcprivacy`.

Comandos sin probar: este contenedor no tiene Xcode ni Android SDK. Que `webDir` acepte una carpeta fuera del proyecto (`../app`) tampoco está comprobado.

## No comprobado
- Nada se armó ni se abrió en un iPhone o un Android.
- Que el nombre «Homecoming: tus deudas» esté libre en App Store Connect (la búsqueda pública del 15 oct no halló otra app llamada «Homecoming»).
- El arranque en Android 12 o más usa el ícono, no `splash.png`.
