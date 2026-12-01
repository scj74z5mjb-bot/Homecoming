#!/bin/bash
# Arma las imágenes de la página de «Revisar mi plan paso a paso» con herramientas/paneles.py, desde ../reacomodo-revisar/capturas/. Uso: bash imagenes.sh
# Palabras fijas en los rótulos: «Como está» = la app de hoy (v8), «Lo que viste» = la maqueta que Wil vio el 14 nov a las 07:35Z, «Ahora» = la maqueta corregida, «Propuesta» = lo que se propone.
# Las capturas c3-*.png salen de ../reacomodo-revisar/cap3.js; las demás, de ver.js y hoy.js.
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-revisar
C=/mnt/project-files/diseno/v8-piloto/tanda5/reacomodo-revisar/capturas
T=$P/herramientas/paneles.py
cd $P/ || exit 1
set -e
p() { python3 $T "$@" | tail -c 40; }
# ---- lo que no cambió desde que Wil la vio (solo cambian los rótulos: «Como está» en vez de «Antes»)
p $P/r-hoy-a.png "Como está: 1 de 6|a|$C/v8-hoy-paso0-440-dia.png|0,956" "Como está: 2 de 6|a|$C/v8-hoy-paso1-440-dia.png|0,956" "Como está: 3 de 6|a|$C/v8-hoy-paso2-440-dia.png|0,956"
p $P/r-hoy-b.png "Como está: 4 de 6|a|$C/v8-hoy-paso3-440-dia.png|0,956" "Como está: 5 de 6|a|$C/v8-hoy-paso4-440-dia.png|0,956" "Como está: 6 de 6|a|$C/v8-hoy-paso5-440-dia.png"
p $P/r-deudas.png "Como está|a|$C/v8-hoy-paso1-440-dia.png" "Propuesta: «Tus deudas primero»|d|$C/deudas-primero-deudas-440-dia.png"
p $P/r-noche.png "«Tus deudas primero», de noche|d|$C/deudas-primero-deudas-440-noche.png" "«El plan primero», de noche|d|$C/plan-primero-abre-440-noche.png"
p $P/r-angosta.png "Como está, angosta (320)|a|$C/v8-hoy-paso1-320-dia.png|0,900" "«Tus deudas primero», angosta|d|$C/deudas-primero-deudas-320-dia.png" "«El plan primero», angosta|d|$C/plan-primero-abre-320-dia.png"
p $P/r-orden.png "Con dos caminos: «Cambiar» en «Empezás por»|d|$C/dos-plan-primero-abre-440-dia.png" "Ese «Cambiar» abre la elección|d|$C/dos-plan-primero-orden-440-dia.png|0,600"
# ---- «El plan primero» completo: el resumen de hoy contra el nuevo, y el formulario de una deuda nueva entero
p $P/r-resumen.png "Como está: la última de seis pantallas, con «Empezar mi plan»|a|$C/v8-hoy-paso5-440-dia.png" "Propuesta «El plan primero»: es la primera pantalla|d|$C/plan-primero-abre-440-dia.png"
p $P/r-nueva.png "Deuda que ya existe: «Volver a tu plan» y «Cancelar»|d|$C/plan-primero-deuda-440-dia.png" "Deuda nueva: el formulario de hoy, con sus botones|d|$C/plan-primero-agrega-440-dia.png"
# ---- correcciones (lo que viste contra ahora)
p $P/r-c1-gesto.png "Lo que viste: con un cambio sin guardar, deslizar atrás llevaba a esta pantalla|a|$C/c3-gesto-vieja.png" "Ahora: deslizar atrás pregunta antes de salir|d|$C/c3-gesto-nueva.png"
p $P/r-c2-listo.png "Lo que viste: abrir una deuda y volver, sin tocar nada, dejaba «Guardar cambios»|a|$C/c3-sincambio-vieja.png|530,1130" "Ahora: queda «Listo»|d|$C/c3-sincambio-nueva.png|530,1130"
p $P/r-c3-volver.png "Formulario de una deuda. Lo que viste: «Guardar cambios»|a|$C/c3-volver-vieja.png" "Ahora: «Volver a tu plan»|d|$C/c3-volver-nueva.png"
p $P/r-c4-seguir.png "Lo que viste: después de «Seguir aquí» quedaba así, sin cómo guardar|a|$C/c3-seguir-vieja.png" "Ahora: el monto nuevo y «Guardar cambios»|d|$C/c3-seguir-nueva.png"
p $P/r-c5-aque.png "Lo que viste: «+ Agregar una deuda» en medio|a|$C/c3-aque-vieja.png|0,620" "Ahora: sin ese botón|d|$C/c3-aque-nueva.png|0,620"
p $P/r-c6-notermina.png "Plan que no termina. Lo que viste: un plan vacío|a|$C/c3-notermina-vieja.png|0,720" "Ahora: abre los pasos de hoy|d|$C/c3-notermina-nueva.png|0,720"
p $P/r-c7-camino.png "Lo que viste: elegías Tarjeta y «Cambiar» abría con la otra|a|$C/c3-camino-vieja.png|0,600" "Ahora: abre con la que elegiste|d|$C/c3-camino-nueva.png|0,600"
# ---- preguntas
p $P/r-p1-paso.png "Lo que viste: con «Paso 3 de 4»|a|$C/c3-paso-vieja.png" "Ahora: sin ese renglón|d|$C/c3-paso-nueva.png"
p $P/r-p2-color.png "Ahora: «Salir» de color, como en Ajustes|d|$C/c3-color-como.png|530,956" "Otra opción: «Seguir aquí» de color|d|$C/c3-color-otra.png|530,956"
p $P/r-p3-senal.png "Ahora, sin cambios: «Listo»|d|$C/c3-sincambio-nueva.png|530,1130" "Ahora, con un cambio: «Guardar cambios»|d|$C/c3-seguir-nueva.png|530,1130"
p $P/r-p4-mas.png "Ahora: «Lo de más» abierto, otro monto y «Listo»|d|$C/c3-mas-abierto.png" "Tocar «Listo» pregunta esto|d|$C/c3-mas-pregunta.png"
p $P/r-p5-bajo.png "Lo que viste: el plan dice ₡435,500 y «Listo»|a|$C/c3-bajo-plan-vieja.png" "Después de «Listo», Deudas dice ₡395,500|a|$C/c3-bajo-deudas-vieja.png|780,1195" "Ahora: «Guardar cambios» guarda ₡435,500|d|$C/c3-bajo-plan-nueva.png"
p $P/r-p6-forzada.png "Ahora: agregás una deuda y aparece esta elección|d|$C/c3-forzada-eleccion.png|0,600" "«‹ Atrás» vuelve al plan, con la deuda nueva|d|$C/c3-forzada-vuelve.png"
p $P/r-p7-cero.png "Como está: sin ahorro, no hay fila de ahorro|a|$C/c3-cero-como.png|530,1015" "Ahora: «Ahorro al mes ₡0» con «Cambiar»|d|$C/sinah-plan-primero-abre-440-dia.png|530,1130"
p $P/r-p8-atras.png "Formulario de una deuda: «‹ Atrás» bota lo escrito, sin preguntar|d|$C/c3-form-saldo.png" "Pregunta del ahorro: «‹ Atrás» conserva lo escrito|d|$C/c3-ahorro-80.png"
# ---- lo corregido, de noche y en pantalla angosta
p $P/r-noche3.png "De noche: «¿Salir sin guardar?»|d|$C/plan-primero-pregunta-440-noche.png|530,956" "De noche: «Volver a tu plan»|d|$C/plan-primero-deuda-440-noche.png|1054,1336"
p $P/r-angosta3.png "Angosta (320): «¿Salir sin guardar?»|d|$C/plan-primero-pregunta-320-dia.png" "Angosta (320): «Volver a tu plan»|d|$C/plan-primero-deuda-320-dia.png|1084,1378"
