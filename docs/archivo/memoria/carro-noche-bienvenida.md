---
name: carro-noche-bienvenida
description: Carro de noche con focos de la bienvenida viva (P101, 4 nov): piezas, colocación de la luz, estado y qué espera
metadata:
  type: project
  modified: 2026-11-04T16:31:20.097Z
---
Pedido: Wil eligió «carro de noche con focos» (P101) en la tarjeta de App, 4 nov 15:58:31Z. Coordinadora: mostrarle a Wil las fotos a 440 de día y de noche, y después avisarle a App.

- Paquete: docs/investigacion/2026-11-04/carro-noche/ (rama claude/investigacion-finerd, commit b95eba4a). Imágenes para Wil: /mnt/project-files/diseno/carro-noche-4nov/.
- Base: piezas de día app/stk/barrio-carro-* de proto/v799 (e3d8ad28). Cada pieza de noche tiene el mismo tamaño y alfa que la de día; el pozo se reusa.
- Pieza nueva barrio-carro-luz-noche.png (1131×196): haz, charco y stop. Va como primer hijo de .bz-carro en su propio .bz-carro-c. CSS en % de la caja .bz-carro (683×310): left -4.1%, top 36.774%, width 165.593%.
- Estado 4 nov ~16:45Z: mostrado a Wil y pasado a App vía coordinadora. Esperan dos decisiones de Wil: charco que salta con el carro (hoy sí) y mix-blend-mode:screen en .bz-carro-luz (recomendado, para que no tape la poza).
- El charco salta y gira con el carro (0,3 s, 3,9°). Si se quiere fijo en la calle, Wil decide.
- Weave: versión c elegida (run 45a9d2d0). 50 créditos gastados; quedan 563,9.
- Lección: la entrada a Weave tiene que ser la caja completa de la app. Las ruedas van en % de la caja (310 de alto), no del cuerpo (262). Con el error, el charco quedó 11 px arriba de las llantas. Relacionado: [[canoa-casa-bienvenida]], [[pila-mas-dibujos]].
