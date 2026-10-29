# Handoff de App, 29 oct 2026 09:40Z (3:40 a. m. CR)

Lo deja el hilo «Llevar la App a la beta» en un punto limpio. Un hilo nuevo de App empieza leyendo esto, CLAUDE.md y el spec 6u.

## Dónde quedó
- **beta-prueba = v7.80.1.** Unión `ce42b63d` de `proto/v780-wip` en `beta-prueba`. Comprobado con curl a las 09:37Z: el md5 del index publicado es `d6ce1998…`, igual al probado. sw.js = `homecoming-v7.80.1`. `presupuesto.html` da 404.
- Antes: v7.80 (`f57a8929`, 07:46Z) y v7.70.4 (`abdafe33`).
- Rama de trabajo: `proto/v780` = `origin/proto/v780-wip` (las dos al día). Desde la rama local ya se puede hacer push. Si vuelve el error «missing necessary objects»: clonar aparte y pasar los commits con format-patch/am.
- Wil todavía no la probó en el iPhone.

## Qué trae la v7.80.1 (spec 6u)
- El presupuesto del PRO por cajitas de grupos. Wil aprobó la cuenta («1A 2B 3Sí 4B», 00:27:32Z) y los textos («1A 2B 3B 4Sí», 03:38:12Z).
- Decisiones de quien construye: 80-Q1 a 80-Q12 (6u.5b).
- Lo que dejó el revisor, que Wil decidió a las 08:14:42Z («1A 2B 3A 4A»):
  - 1A: «Ver los {n} gastos ›» sale solo con más de 2 gastos.
  - 2B: «Log in» queda igual en inglés.
  - 3A: el nombre del grupo lleva borde de campo.
  - 4A: «No alcanza por» en el total de «Tu mes».
- Arreglos de la noche:
  - el círculo de color mide 48 px con borde por dentro;
  - `eyeLines` cuenta solo los renglones del texto;
  - «<» y «>» no entran en el nombre de un grupo;
  - H1–H3 del revisor (restos de pfBar, el color sin aplicar, nombres hechos solo de invisibles).

## Pruebas
- Pasada completa en las dos letras, solo Chromium (no hay WebKit).
- La prueba independiente `pruebas/v780test.py` pasa 13/13. La escribió quien no construye; su rama es `proto/v780-pruebas`. Ver `pruebas/v780/LEEME.md`, con las dudas 25 a 33 del spec.
- Pruebas viejas del PRO puestas al día: v770, v7702 t12, t70-c01.
- Revisión de la cuenta: `/mnt/project-files/revision/v780-revision-cuenta-construida-2026-10-29.md`, sin errores.
- Revisores: `/mnt/project-files/app/v780/revisor-final.md` y `revisor-v7801.md`. Ninguno bloqueó.

## Lo abierto
- **Progreso.** Pedido de Wil del 29 oct 01:07:00Z: borrador, después la crítica de Fable sin contexto, después las decisiones para Wil. Ver `/mnt/project-files/app/consulta-29oct/progreso-lo-conversado.md`. Arreglos de texto ya vistos: «56 h / horas a casa» y «para Un mes».
- **6u.7 abierto:** la quincena con el alquiler el 30 da un «no alcanza» falso (observación O1 del revisor).
- **Observaciones del revisor para más adelante:**
  - O2: en B0, pegar un gasto no cambia nada visible.
  - O3: «Qué podés mover › Lo básico» lleva a la tarjeta.
  - H4: la hoja de un grupo con monto 0 dice «sin monto».
- **Sospecha sin comprobar:** con un teclado que compone (IME), un «<» puede quedar visible en el campo aunque no se guarde.
- **Ramas que no se pudieron borrar:** `proto/prueba-push-borrar` y `proto/v780-prueba-push`.

## Uso
47 % de la semana a las 05:47Z del 29 oct. Freno: el viernes, si pasa de 75 %. El límite se reinicia el lunes 2 nov a las 13:00Z.
