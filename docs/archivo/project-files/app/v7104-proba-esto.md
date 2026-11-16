# v7.104: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.104`). Si ves la versión vieja, cerrá la app del todo y abrila otra vez.

La v7.104 trae todo lo de la v7.103 (lista en `v7103-proba-esto.md`), más dos cosas. Fuera de eso, la app es igual a la v7.103: otra prueba comparó 309 estados y solo cambian estas dos cosas.

## 1. «La deuda no empieza a bajar» (K053, elegiste la B)
- En ¿Y si…?, con un pago que no alcanza para que la deuda baje, la frase ahora dice: «Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.»
- En inglés: «With your current payment, the debt won't start going down. You need to raise your payment first.»
- Una hipoteca a 23 años normal no lleva ningún aviso en ninguna pantalla, en español ni en inglés. Hay una prueba fija para eso.

## 2. Montos con céntimos que se reparten (P074)
- En «Me cayó plata extra», cuando sobra plata y la app te sugiere repartirla entre otras deudas, las partes ahora suman exacto el total que dice la frase.
- Ejemplo: sobran ₡1,400.80, con ₡1,400.40 para B y ₡0.40 para C. Antes decía «₡1,401 … ₡1,400 a B y ₡0 a C». Ahora dice «₡1,401 … ₡1,400 a B y ₡1 a C».
- Ninguna parte dice más de lo que esa deuda debe.
- Sin céntimos todo queda igual que antes.

## Lo que NO trae
- **K038** («Pagos de este mes» contra Tu mes con céntimos): lo saqué. Queda como en la v7.103. La forma de dejarlo en ₡0 de diferencia espera tu decisión, porque es matemática nueva.

## Revisado
- Pruebas nuevas de otro agente: la hipoteca a 23 años y los céntimos (las dos fallan con la v7.103). La prueba de 309 estados la escribió el revisor del modelo grande.
- `mathcheck`: 0 diferencias.
- Revisiones aparte: `revision/v7104-revisor-2026-11-06.md` (Fable) y `revision/v7104-revisor2-2026-11-06.md` (modelo grande). Los arreglos que salieron de la primera revisión los volvió a mirar el modelo grande.
- Pruebas relacionadas (unas 20, no la tanda completa): en verde.

## No comprobado en el iPhone
Todo lo probé en Chromium. La frase en inglés puede partirse distinto con la letra de Apple.
