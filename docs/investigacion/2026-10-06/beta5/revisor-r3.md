# Revisor r3 (pasada nueva)

Rehecho y bien: 96,314 y 158,709 (simulados 12 meses), 18,600, 88,167, 121,400 (el plan del ejemplo da 140,000 a la BAC), 3,600, 20,000, 650,000, 266 h, 16/5/3 claves de paridad, 8x7x3,66 MB. Claves y funciones del codigo (ob_join, sy_install, pInt, pDate sin escucha, monthStart, SH_KEYS, RATE_CAP l. 2072) existen en proto/l-cambiar. Fuentes: BITACORA leccion 14, PLAN-PRUEBAS l. 279, SPEC 6j l. 635-636 dicen lo citado. Capturas W3, W8, W10 muestran lo descrito. Sin nombres de modelos, sin xlsx, sin apellidos, sin lookbehind. Las 3 correcciones de r2 y las 2 de r1 estan aplicadas.

Hallazgo que obliga a cambiar:
1. spec-borrador.md U2, texto pay_int_over y prueba 5 (l. 118 y 125-127). El primer pago de una quincena (15,000 contra 18,600 de interes) saca "en el banco, la deuda sube", y la misma prueba dice que el segundo pago del mes cubre los 3,600 que faltan: el texto es falso en el caso que el propio spec usa. Cambiar el texto (que no afirme que la deuda sube cuando hay otro pago del mes) o sacar pay_int_over del primer pago cuando el mes se puede completar.
