# v7.87 · Revisores (1 nov 2026)

Tipo de agente `revisor-entrega` no existe en esta sesión: se lanzaron como `general-purpose`, `model: fable`, `effort: high`, solo lectura por instrucción, con el texto de `.claude/agents/revisor-entrega.md`. Copia revisada: proto/v787 @ 67dd0352 contra v7.86 98d4c3f3.

## Revisor 1 · código contra el spec 6ad (07:41Z–07:50Z)
Veredicto: se puede entregar diciendo X. Cuenta de 6ad.2 bien en todas las pantallas; 22 estados raros sin errores; reglas 5, 6, 7 y caché bien.
- H1 (medio, spec): desde el 16, «Pasá ₡X de la otra quincena» usa el plan y la cajita dice q2 − G. → tarjeta a Wil (recom. A: usar la cajita).
- H2 (bajo): con qh − G un gasto de octubre sale en «Del 1 al 15» de noviembre. Decidido por Wil; se le muestra con foto.
- H3 (bajo): proQuin() daba números con lo básico en 0. Arreglado en 6bb544dd.
- H4 (bajo): variable `pro` sin uso. Arreglado en 6bb544dd.
- H5 (proceso): textos y cuenta en un commit (79838d29). Aceptado por 6ad.6 N1.

## Revisor 2 · pruebas (07:41Z–08:05Z)
Veredicto: se puede entregar diciendo X. Ninguna comprobación aflojada en las 16 viejas. gratis.py pasa con la v7.87 y falla los 10 con la v7.86. Mutantes: 10, atrapados 7, equivalente 1, NO atrapados 2:
- H1 (medio): pegar no exige «Otros» ni que el número grande quede quieto (gratis.py B3, c06 Q6). Mutante m6.
- H2 (medio): esc() en «Lo que anotaste» no lo cubre la prueba nueva (lo cubre v780 c07). Mutante m5.
- H3 (menor): t70-r10b no exige ausencia de la fila con G = 0.
- H4 (nota): los mutantes del autor no están escritos en el repo.
→ El autor de gratis.py los está cerrando (pedido 08:00Z).

## Comprobado por App en copia congelada 67dd0352
v780test 13/13, v770test 17/17, gratis.py 10/10 (68,883 comprobaciones), sin errores de consola. N4 (journey, onbtest, wiztest, v710, achtest, las dos letras) igual que la v7.86.
