# Homecoming

App de finanzas personales para Costa Rica: tu deuda en horas de tu vida, un plan para pagarla y un colchón para que un imprevisto no se vuelva deuda nueva. Todo vive en el teléfono del usuario; no hay servidor, hasta el momento, si se piensa agregar servidor a futuro.

**Versión actual:** v7.35 (caché `homecoming-v7.35`).

## Qué hay aquí

| Carpeta | Qué es |
|---|---|
| `app/` | La app instalable (PWA). **Esto es lo que se publica.** `index.html` lleva todo adentro. |
| `docs/HOMECOMING-v7-SPEC.md` | La fuente de verdad. Si el código y el spec no coinciden, el bug está en el código. |
| `arte/aprobadas/` | Las 20 ilustraciones aprobadas (11 nuevas día/noche + 9 favoritas de v6), resolución completa. |
| `arte/referencias-stickers/` | Referencias para generar los 26 stickers de logro con Astra. |
| `pruebas/` | Scripts de prueba (Playwright): invariantes, recorridos, Armá tu plan, logros, matemática. |
| `netlify.toml` | Le dice a Netlify que publique `app/`. |

## Publicar

Netlify está conectado a este repositorio: cada cambio que se guarda aquí se publica solo. No hay que arrastrar zips.

## Reglas de trabajo

1. El spec se actualiza **antes** de tocar código.
2. Nunca se borra ni se sobreescribe la versión que funciona: cada cambio es un commit, y cualquier commit se puede deshacer.
3. Después de cada cambio: pruebas de invariantes, recorrido real de teléfono (tema en cada pantalla, recargar, borrar todo) y matemática.
4. Números: el motor `simulate` debe coincidir con la reimplementación de `pruebas/mathcheck.py`.
