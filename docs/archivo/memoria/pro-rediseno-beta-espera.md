---
name: pro-rediseno-beta-espera
description: 28 oct Wil eligió «La beta espera»: el PRO se rediseña como presupuesto por categorías antes de la beta
metadata:
  type: project
  modified: 2026-10-28T05:56:53.110Z
---

Wil, hilo App, 28 oct 05:45:58Z: activó el PRO v7.70 y no vio «el presupuesto de forma clara»; no hay categorías con monto. Tarjeta 05:56:20Z: eligió «La beta espera» (no la recomendada «Beta sin PRO»). El PRO se rediseña como presupuesto por categorías y la beta no sale hasta que esté listo. La fecha de la beta se corre.

Plan: Diseño investiga apps de presupuesto (y bancos ticos) y trae 3 maquetas en cajitas a 440, día y noche; Wil elige; después spec, prueba independiente, revisión de la cuenta y construcción. Base: borrador 6k (app/presupuesto.html, forma de su Excel). Contexto: /mnt/project-files/app/pro-hoy/que-trae-el-pro.md.

Wil 05:48:22Z: «lo del banco, si no está terminado, se quita… prefiero… un producto más consolidado». Pegar está construido pero no probado en iPhone con aviso real.

28 oct 06:15:18Z Wil eligió **B · Cajitas por grupo** (cmsg_0133ZathTTJuAGqCPyYETvPGLRCwVvx2BubQ18ZkX7UDAT) y agregó: «si la gente escoge colores para sus deudas, ese color debe de ir en las barritas, excepto en la principal superior». 06:16:05Z tarjeta: «Las dos» (deudas y grupos con el color que elige la persona; la barra grande de arriba queda azul). 06:25:43Z «ok, entonces arranca limpio» (lo que sobra NO pasa al otro mes). 06:42:29Z colores de grupos: «C · Paleta nueva» (día/noche: Casa dorado #A77612/#B17F21, Comida verde #297A4F/#37875A, Familia y salud rosado #C0688E/#D06C98, Pasajes celeste #3D93BF/#2794C6, Gustitos violeta #8867DA/#7B5FC3; nombre en cada color; azul reservado a la barra grande). Hoja: colores-B-contra-C.jpg (commit 9d560613). 06:51:27Z grupos: los 5 de B (Casa, Comida, Pasajes o gasolina, Familia y salud, Gustitos); 06:55:08Z «Otros» = fila sin monto (reemplaza «Sin grupo»), nombres editables. TODO DECIDIDO; paquete a App vía coordinadora: /mnt/project-files/diseno/pro-presupuesto/PARA-APP.md (commit a2da7656). App: spec primero, frases nuevas con sí de Wil. Maqueta: opcion-B-colores.jpg (commit 60bc58e7). Maquetas: /mnt/project-files/diseno/pro-presupuesto/ (commit bda96e1b).

28 oct ~08:30Z App: borrador del spec v7.80 `docs/investigacion/2026-10-28/pro-presupuesto/spec-borrador.md` (rama App @ b67a293), revisor + Revisión 3 y 4 (xhigh) aplicados. Página con 4 preguntas (1A quitar Por semana/barras/Esta semana · 2B arranca el día de pago · 3Sí lo básico = suma · 4B Otros y lo de más bajan «Lo que te queda»; 2A obliga 1A y 4A): https://claude.ai/artifact/TnExTE1Komp7yKKPv9DuWY. Sin mandar a Wil todavía: va DESPUÉS de la tanda de la v7.70.2 (tope de 4 preguntas). Después: quincena con gasto grande en una mitad y color de cada deuda, aparte.

**Why:** para Wil el PRO que se vende tiene que verse como un presupuesto de verdad; prefiere esperar a sacar algo a medias.
**How to apply:** no construir el PRO nuevo sin su elección de maqueta. Lo vendido lleva recorrido ([[pro-necesita-recorrido]]). Relacionado: [[meta-del-pro-extra-sin-perder]].

29 oct 00:27:31Z Wil (hilo App «Llevar la App a la beta»): «de acuerdo con todas las … recomendadas» = 1A 2B 3Sí 4B (sí escrito a P3 y P4). ABIERTO: dónde va la tarjeta («no recuerdo haber aprobado que esa tarjeta estuviera arriba encima de la que tiene la imagen»; la maqueta B no traía las repisas). Pidió consulta Fable sin contexto + skill de diseño. También duda del tarrito y los stickers de Progreso (para pensar). Aviso A110, borrador @ 2c379188.
29 oct 00:44:02Z tarjeta: **B · abajo de «Lo que te queda»**. Spec 6u en proto/v780.
