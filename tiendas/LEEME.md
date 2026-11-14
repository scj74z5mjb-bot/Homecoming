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
| `capacitor.config.json` | Configuración: identificador, nombre, `webDir: app`, sin `server.url` (archivos dentro de la app). El identificador `cr.homecoming.app` es una **propuesta**: no se puede cambiar después de la primera subida. |
| `recursos/` | Fuentes para `npx capacitor-assets generate`: `icon-only.png` (el ícono aprobado ICONO-A, 1024, copiado sin cambios de la rama Diseño), `icon-foreground.png` y `icon-background.png` (ícono adaptable de Android), `splash.png` y `splash-dark.png` (arranque). Se generan con `herramientas/recursos.py`, que pinta la marca con el CSS real de la app, como `css_marca.py` de Diseño. |
| `ficha-es.md` | Borrador de la ficha en español. **Espera el sí de Wil.** |
| `capturas.md` | Qué capturas, en qué tamaños. |
| `herramientas/revisar.py` | Prueba: tamaños, transparencia, zona segura, límites de caracteres, palabras prohibidas y marcas. Se vio fallar con un título de 31 caracteres y un ícono opaco. |

## Lo que le toca al hilo de App (spec primero, nada de esto está hecho)

1. **Guardado:** `localStorage` (17 llamadas) a Preferences, o una capa que copie a Preferences. El sistema puede borrar el `localStorage` de la app (docs de Capacitor).
2. **Service worker apagado dentro de la app.** Hoy se registra si el protocolo empieza con `http`; en Android, Capacitor sirve desde `https://localhost`, así que se registraría y podría servir una versión vieja después de un update de la tienda.
3. **Descargas:** el respaldo, el CSV y el `.ics` usan `a.download`, que dentro de la app no baja nada. Hace falta compartir nativo (Share y Filesystem).
4. **«Tu respaldo» (6j, con servidor) apagado** en la app empacada. Si no, App Privacy y Data safety no pueden decir «no recogemos datos».
5. **Piezas nativas para la regla 4.2 de Apple:** avisos locales en vez de `.ics`, y compartir nativo. Face ID, opcional.
6. Quitar la palabra «beta» de lo que se ve (regla 2.2 de Apple).

## Pasos cuando haya Mac y cuentas

```
npm init -y && npm i @capacitor/core @capacitor/cli @capacitor/ios @capacitor/android
npm i -D @capacitor/assets
npx cap add ios && npx cap add android
cp -r tiendas/recursos assets && npx capacitor-assets generate
npx cap sync
```
Comandos sin probar: este contenedor no tiene Xcode ni Android SDK.

## No comprobado
- Nada se armó ni se abrió en un iPhone o un Android.
- Que el nombre «Homecoming: tus deudas» esté libre en App Store Connect (la búsqueda pública del 15 oct no halló otra app llamada «Homecoming»).
- El arranque en Android 12 o más usa el ícono, no `splash.png`.
