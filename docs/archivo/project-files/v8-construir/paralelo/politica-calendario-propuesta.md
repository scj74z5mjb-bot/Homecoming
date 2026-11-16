# Política de privacidad: dos frases para el calendario (APROBADAS: Wil, tarjeta B, 14 nov 16:13:46Z, «Sí, las dos»)

14 nov. Las pide el cambio S2 del otro constructor (spec 6v8.11 g, commit ce4341e2). Ese cambio hace dos cosas:
- borra un calendario que pasa 90 días sin que nadie lo lea;
- guarda una huella del IP para el tope de 20 calendarios nuevos por hora.

La política v3 no dice ninguna de las dos.

## 1. «Recordatorios en el calendario del iPhone»

Antes:
> El archivo queda ahí hasta que toqués «Borrar todo» o «Quitar los recordatorios del servidor», en Ajustes.

Propuesta:
> El archivo queda ahí hasta que toqués «Borrar todo» o «Quitar los recordatorios del servidor», en Ajustes, o hasta que pasen 90 días sin que ningún calendario lo lea; entonces el servidor lo borra solo.

## 2. «Datos técnicos»

Antes:
> Netlify entrega la app. Como todo sitio, recibe tu dirección de internet (IP) y datos de tu navegador. No los usamos para identificarte.

Propuesta: se agregan dos frases al final.
> Cuando encendés los recordatorios, el servidor guarda una huella de tu IP (no el IP) para que nadie pueda crear cientos de calendarios. La borra en menos de dos días.

(Cambio de las 10:20Z: la limpieza corre una vez al día, a la medianoche UTC, y una huella puede vivir hasta unas 48 h. Por eso dice «en menos de dos días» y no «al día siguiente».)

## La huella

Ya no es un problema. Primero era SHA-256 sin secreto, y se podía revertir probando todos los IP. El otro constructor la cambió a HMAC con una sal diaria (8842212f).

## Cómo se comprueba

`pruebas/politica_vs_codigo.py` ahora lee también `servidor/calendario.mjs` y `app/privacidad.html`, con dos grupos nuevos:
- **Grupo 9:** el número de días sin uso es el mismo en el servidor y en la política.
- **Grupo 10:** el servidor usa el IP solo dentro de la huella, las huellas se borran cada día, y la política lo dice.

| Dónde se corrió | Resultado |
|---|---|
| Unión de las dos ramas, sin las frases | falla (2 avisos) |
| Unión, con las frases | pasa |
| Sabotaje: 60 días en el servidor | falla |
| Sabotaje: el IP crudo guardado en una variable | falla |
| Sabotaje: sin el borrado de las huellas | falla |
| Sabotaje: el IP guardado en la tienda | falla |
| Sabotaje: la política dice «al día siguiente» | falla |

Falta: si Wil aprueba, actualizar también `legal/privacidad.frag.html`, que `pruebas/v8/legal.cjs` compara con la página.


## Aplicado (14 nov)

En `claude/v8-paralelo`: 7b59abf6 (app/privacidad.html y spec 6v8.10 punto 5 b) y 7b828792 (prueba más estricta). `legal/privacidad.frag.html` actualizado. En la unión con la otra rama: politica_vs_codigo.py 10 grupos OK y legal.cjs 619 de 619. En la rama sola fallan los grupos 9 y 10, porque el servidor de S2 está en la otra rama.
