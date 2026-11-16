---
name: v8-objetos-weave
description: v8, arte nuevo en Weave (13 nov 2026): estilo «Juego plano»; 30 íconos planos (6 + 24 que reutilizan temas del arte viejo); modelos, costos, archivos, lecciones y cómo correr Weave
metadata:
  type: project
  modified: 2026-11-13T19:11:31.321Z
---

Todo en `/mnt/project-files/diseno/v8-piloto/tanda4/objetos-weave/`. `PEDIDO.md` trae cada pedido, modelo, corrida y las palabras de Wil.

- HISTORIA: ronda 1 «Juego suave» y «Juego con brillo» (15:41Z, 21 créditos). Wil 16:38Z: «Juego suave pero haz otra ronda de imagenes flat como las cushion». Ronda plana (22 créditos): «Juego plano» (`plano/`) y «Juego plano con una capa» (`plano-capa/`). Página https://claude.ai/artifact/U124TxnRBsM36zoBFEKbPa; su tarjeta (cmsg_…GQe7GjGCUMotNs7M7ZAvQWC) sigue sin toque.
- WIL 18:55:58Z (cmsg_0133ZathTTJuAGqCPyYETvPGN1wuHTLUmnJi7TXsaUFiQo): «genera mas iconos para los objetos, como los que ya hemos generado antes pero en el estilo suave plano que tenemos ahora, es reutilzarlos». 18:58Z: «El costo es equis dale». Leí «suave plano» como «Juego plano» y se lo dije; no objetó.
- 24 ÍCONOS NUEVOS (18:59Z, 44 créditos, quedan unos 347): GPT Image 2.6, 1536×1024, transparente, con `crudo/juego-plano.png` como imagen de referencia de estilo (salieron muy parejos). Hojas en `crudo-iconos/`, piezas a tamaño natural en `iconos/<hoja>/` (`cortar-iconos.py`), pedidos en `pedidos-iconos.json`. plata: billetera, tarjetas, recibo, calculadora, sobre, tarrito. casa: lámpara, ventana, mecedora, planta, taza, tendedero. tiempo: calendario, reloj de arena, sol, sombrilla, balanza, dominó. camino: puerta entreabierta, mapa, alas, moneda en paracaídas, eslabón roto, colchón. Fuera: tamal (pide verde) y gallo (personaje).
- Página «Íconos planos v8»: `pagina-iconos/`, revisada y PUBLICADA 19:12Z: https://claude.ai/artifact/Sww3x3RvQ5hnXHNu1sQ7go. Tarjeta abierta: «Sí, y pedí los tres que faltan» (11 créditos) / «Sí, sirven los 30» / «Cambiar algunos». ERROR MÍO dicho a Wil: «alas» sobra; el dibujo viejo (`wings`) es un avioncito de billete. Faltan avioncito de billete, bolsa del súper y mano con la moneda. Sobre índigo de día se pierde la tarjeta de atrás de «Tarjetas».
- LÍMITES: sobre crema se pierden las partes crema (llave, recibo, taza, dominó, eslabón): en pantallas claras piden fondo de color u otra versión. Piezas de 285 a 444 px: nítidas hasta unos 130 px de CSS en un teléfono 3x; para piezas grandes pedir versión más grande a Weave.
- LECCIONES: el candado de Cushion lleva banda CLARA y la estrella es lisa; no decir que «la capa» se parece a Cushion. El logo no muestra puerta abierta ni cerrada.
- Recraft 4.1 Vector no corre hasta que Wil lo acepte dentro de la app de Weave.
- Cómo correr Weave: `weave_find_model`; `weave_run_model` sin `acknowledgedCost` cotiza; tarjeta Aprobar/Cancelar a Wil con el total (una tarjeta cubre varias corridas; la herramienta la exige aunque él diga «dale»); misma llamada con `acknowledgedCost`; `weave_get_model_run_output` y curl. Las imágenes de referencia van en `images` como el objeto de salida de una corrida anterior.

**Why:** Wil pidió arte nuevo por Weave al estilo de Cushion, sin copiarla; el arte solo queda elegido con su toque o sus palabras.
**How to apply:** usar el «Juego plano» y estos íconos en la v8; el uso en cada pantalla se le muestra antes. Ver [[v8-bienvenida-cuatro-opciones]], [[v8-bienvenida-primera-pantalla]], [[weave-luz-verde-sin-preguntar]], [[v8-letra-plus-jakarta]].
