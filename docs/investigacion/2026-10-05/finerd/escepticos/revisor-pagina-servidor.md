# Revisor (modelo grande) · página «finerd y Homecoming», versión 3 (con servidor)

6 oct 2026. Revisó el HTML generado por `pagina/build.py` desde `servidor/escenarios.json` y `servidor/SINTESIS-servidor.md`, antes de publicarlo. Capturas en el scratchpad de la sesión (`revisor3/shots/`).

**Cuento: 0 bloquean · 9 para arreglar · 6 notas.**

## Arreglar
1. **No dice arriba qué decidir primero.** «Empezá por la 1, la 2 y la 12» solo sale al final; la premisa «Diseño con la opción (b)» suena a cosa decidida. → En la cabecera: «Te toca, en este orden: decisión 1, 2 y 12; después la prueba 3. Diseñé con (b) porque te la recomiendo; decidís vos.»
2. **Fase 0 «La destraba: 1 a 6 y 11»: falta la 12** (con un «no» la fase 2 desaparece). → «1 a 6, 11 y 12», en el JSON y en la síntesis.
3. **Decisión 1:** «En ninguna se puede decir «el servidor no ve el aviso»»: con (a) sí se puede. → «Ni con (b) ni con (c)…; con (a) sí».
4. **Decisión 10:** «el plan gratis se pausa a los 300 créditos» suena menor; S5 dice que se pausa la app entera. → «al llegar a 300 créditos Netlify pausa la app entera [R]».
5. **Fase 2:** «de cuatro textos de código, dos pasan y dos caen mal»: son dos códigos de seguridad con monto que pasan y dos avisos buenos que se botan (S2 y su escéptico).
6. **Decisión 13:** el push se llama «Hoy vence…»; «¿Ya pagaste?» es la tarjeta sin servidor; «no puede ser PRO» cierra algo que decide Wilmer.
7. **Diagrama:** «viaja abierto» sin decir que va por https y que es solo el camino del atajo.
8. **La parte de abajo** contradice los toques de arriba sin aviso (otra regla de toques; «Sigue valiendo para lo que no es el camino del correo» viene de A5).
9. **«Lo que te pido», prueba 2:** choca con el escenario 2 («Pegar» no depende de esa prueba); «camino 2» de A5 se confunde con el escenario 2.

## Notas
- El paso 3 de «Cómo funciona» de la síntesis debería decir lo mismo que el del JSON (hora, tamaño, IP).
- Escenario 5 sin «hora, tamaño e IP»; escenario 10 sin «un instante; guarda el sobre sellado».
- Escenario 7: «Cloudflare (registro de 30 días)» parece que guarda el correo; guarda remitente, dirección y SPF/DKIM/DMARC; el cuerpo, [NV].
- «Quedan 119»: decir «con 100 esperando, 20 a la vez dejan 119».
- Escenario 6, «si pasa la prueba»: su compuerta es «5 personas aceptan». Decisión 12 en tercera persona.
- Falta «Lo que no se sabe»: si el envío no acepta `Authorization`, el código va en la ruta y queda en los registros de Netlify.

## Lo que sí está bien
- Los 11 escenarios, 13 decisiones, 4 fases, 5 pruebas, a/b/c, costo y flujo salen del JSON tal cual; «En corto» igual a la síntesis.
- El diagrama es fiel a S1 (candado y huellas, sobre cerrado, la llave queda en el teléfono, borrar el sobre) y se lee en claro y oscuro.
- Contrato del visor cumplido; a 390 y 320 px sin scroll horizontal ni errores de consola.
- Voseo, sin nombres de modelos, sin «7 oct»; ninguna marca subió respecto del JSON.
- «Nada se probó en iPhone, Android ni Netlify real» en la primera línea.

## Cómo llegué aquí
Supuso que el JSON manda sobre la página y la síntesis sobre el JSON, salvo los cambios hechos a propósito; comparó contra S1, S2, S3, S5, S6, sus escépticos y A-pagos-solos §6; capturas en Chromium a 390×844 ×2, no en iPhone ni en el visor de claude.ai; pesó más lo que Wilmer tiene que decidir y probar que lo cosmético; duda: los arreglos 8 y 9 tocan la parte de abajo, que se pidió dejar igual, por eso propone cambiar solo el aviso, el subtítulo y «Lo que te pido».

*Nota del autor: los 9 arreglos y las 6 notas se aplicaron antes de publicar la versión 3 (ver el commit siguiente).*
