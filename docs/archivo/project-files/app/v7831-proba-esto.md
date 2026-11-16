# v7.83.1 · probá esto (5 minutos)

Lo que cambia: arreglos de lo que viste en la v7.83 y la guía corta.

**Antes de empezar:** cerrá la app del todo y abrila otra vez para que baje la versión nueva.

## 1. El gesto atrás desde el álbum (lo de la pantalla en blanco)
1. En Progreso, bajá hasta «Tus logros» y tocalo.
2. Mirá el álbum y volvé con el gesto desde el borde izquierdo.
3. Mientras arrastrás, a la izquierda tiene que verse Progreso, no un fondo vacío. Al soltar, Progreso queda a la misma altura, sin pantalla en blanco.

## 2. Pagar lo del mes
1. En Hoy, pagá los pagos del mes con «Ya pagué», uno por uno, hasta el último.
2. Con el último, la tarjeta cambia a «Todo lo de este mes está pagado». Hoy no brinca y el consejo no tapa las pestañas de abajo.
3. El aviso «Pago anotado…» se lee entero. Si ganás un logro, su aviso sale después.

## 3. Pagar una deuda entera
1. «Anotar un pago extra» por el saldo completo de una deuda.
2. «Tu próximo pago» cambia sin destello.

## 4. Lo demás
1. En Hoy, tocá la cajita «Ahorro de emergencia»: te lleva a Progreso, a la tarjeta del ahorro.
2. En Progreso, «Tus logros» ya no tiene raya abajo.
3. La guía corta: https://beta-prueba--nacatamal.netlify.app/guia.html

Lo que ya sé:
- No comprobado en iPhone: todo se midió en Chromium. El punto 1 es el que más me importa que mirés: la causa la saqué del código de Safari, no de un iPhone.
- Lo de deshacer pagos que no aparecían en Hoy no está arreglado: no lo pude repetir. Si te vuelve a pasar, decime en qué segundo del video.
- El pago extra que se pasa de la deuda va en la versión siguiente (v7.84), cuando me digás sí a los textos.

---
Para el registro (no hace falta leerlo):
- Rama proto/v7831. Spec 6z.3 a 6z.10. Tus tarjetas: 31 oct 01:49Z («está en Progreso»), 02:05:31Z (cajita a Progreso), 02:05:35Z y 03:28:32Z (guía corta).
- Pruebas nuevas en pruebas/v7831/ (otro agente): pasan con la v7.83.1 y fallan con la v7.83. Pruebas viejas puestas al día con 6z.6 y 6z.7.
- Dos revisores independientes (otro modelo, esfuerzo alto), nada bloquea: app/revisor-v7831-codigo-2026-10-31.md y app/revisor-v7831-pruebas-2026-10-31.md.
