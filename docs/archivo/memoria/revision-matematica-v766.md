---
name: revision-matematica-v766
description: Revisión de la matemática de la v7.66 «Tu mes» (código e7b0af2, unida con la v7.65.1), 20 oct: veredicto, hallazgo P1 de pruebas, mutantes k01–k14 y cómo correr las pruebas
metadata:
  type: project
  modified: 2026-10-20T20:31:27.547Z
---

- Informe: `/mnt/project-files/revision/v766-revision-2026-10-20.md` (20:30Z, xhigh con get_session 19:16Z). Pruebas: `revision/v766-pruebas-codigo/` (la carpeta `v766-pruebas/` es de la revisión del borrador, no mezclar).
- Veredicto: nada de la matemática bloquea beta-prueba. «Por día» 418/418, hoja del ingreso y aguinaldo 406/406, horas 169/169, 11 bordes en pantalla y 6 del aviso de ₡500. Unión: 200/200 iguales a 3c8adde; R1–R5 sin cambios; mathcheck 0 diferencias.
- Abierto (P1, conviene arreglar, solo pruebas): las pruebas de App no miden C8 (aguinaldo fuera de «Por día» y la hora): k05 y k06 pasan v766test. Propuesta: copiar la comparación C8 de r66_ing.py a t66-ing. **Why:** v7.67 y PRO tocan «Tu mes». **How to apply:** al revisar la v7.67 o la v7.70, mirar si ya está.
- Nota N1: el borde exacto de ₡500 / $1 del aviso no tiene prueba en App (k14 pasa); r66_aviso.py lo cubre.
- Nota N4 (diseño): en la hoja «Por día» el primer monto no se alinea con los otros dos por el dibujo.
- B1 sigue abierto (ver [[revision-matematica-v765]]); la memoria del proyecto dice que va en el PRO como P8, no lo vi en el spec.
- Lección: los estados al azar no tocan bordes de redondeo ,50 (k03 pasó mis 406 hasta que armé el caso a mano). **Why:** los montos al azar casi nunca caen en ,5. **How to apply:** en cada regla con round(), armar un caso fijo que caiga justo en ,50.
- Cómo correr aquí: v766test toma `APP=carpeta SOLO=… N=…`; mis r66_* toman `V766=archivo`. La línea `const WEBP=` es la 697 en e7b0af2: no imprimirla.
