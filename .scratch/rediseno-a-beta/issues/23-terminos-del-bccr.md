# Leer los términos del servicio web del BCCR y, si dejan, pedir el token.

Nombre: Términos del BCCR
Type: task
Blocked by: 22
Lo lleva: Wilmer.
Frena: que la función use el BCCR. Si los términos no dejan, usa solo Hacienda, sin token.

## Question

Leer los términos del servicio web del BCCR y, si dejan, pedir el token.

## Contexto

- `propuesta-spec-X1-tipo-de-cambio.md` §2 y §6 (rama de Diseño): no se encontró el costo, los términos ni el límite de consultas. El BCCR está bloqueado en la red de los chats.
- El token va como variable de entorno del sitio en Netlify. Nunca en el chat.
- Solo hace falta si X1-a es «a» o «b» («Tipo de cambio», 22).
