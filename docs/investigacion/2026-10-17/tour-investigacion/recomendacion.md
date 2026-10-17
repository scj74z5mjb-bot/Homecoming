# El tour y el deslizar: recomendación

17 oct 2026, hilo de App. Junta dos investigaciones hechas por separado y su discusión. Están en esta carpeta: `informe-a.md` e `informe-b.md`, y `discusion-a.md` y `discusion-b.md`. Las dos las hicieron asesores distintos, como pediste; quién hizo cuál te lo digo en el chat.

Responde a tu respuesta 7 de la tanda v7.64 (17 oct, 4:16 p. m. hora de Costa Rica). Pediste tres cosas:
- cómo enseñan sus funciones las apps con tour;
- si conviene un video o un paso a paso corto;
- que el deslizar se enseñe con una demo que después deje la app limpia.

## 1. Cómo lo hacen las apps

- **Hay siete formas, y conviven:**
  - carrusel al abrir la app por primera vez;
  - globos paso a paso sobre la pantalla real (es lo que hace Homecoming);
  - una pista en el lugar, la primera vez que llegás a algo;
  - una demo animada que se limpia sola;
  - pantallas vacías que explican qué va ahí;
  - video;
  - «ver de nuevo» en Ajustes.
- **Apple, en sus guías para hacer apps:**
  - lo mejor es aprender usando la app;
  - si hay bienvenida, que sea corta y se pueda saltar;
  - mejor pistas en el momento que un recorrido largo;
  - una pista es 1 o 2 frases, como mucho una cada 24 horas.
- **El deslizar en Mail de Apple y en Gmail:** no lo enseñan con un tour. Confían en la costumbre, y las dos dejan cambiarlo en Ajustes. No encontramos cómo lo enseñan los bancos.
- **Lo que mide:** casi no hay estudios serios. Los números que hay son de empresas que venden tours, y dicen que cada paso de más hace que menos gente termine. Hay conflicto de interés, y son páginas web, no apps de teléfono.

## 2. Video o paso a paso

**Video dentro de la app, no.** Las dos investigaciones coinciden:
- pesa mucho, y la v7.63 ya va en casi 6 MB;
- necesita dos idiomas y dos temas, y queda viejo con cada versión;
- solo se mira: no deja practicar, y nadie sube el volumen en la calle;
- el lector de pantalla no lo ve.

Un video sí sirve afuera de la app, para mostrarla por WhatsApp o en una página.

**Paso a paso corto, sí, y mejor en el lugar.** En un estudio de NN/g, una empresa de investigación de uso, 70 personas usaron 4 apps de iPhone. La mitad vio un carrusel al entrar y la otra mitad no. Los resultados:
- terminaron casi igual: 91 % con el carrusel y 94 % sin él;
- con el carrusel, la tarea se sintió más difícil.

Ese estudio probó un carrusel al entrar, no globos sobre la pantalla como los de Homecoming. Sirve para decir «video no» y «poco al entrar». No alcanza para decidir cuántas tarjetas lleva el tour.

## 3. Lo que te sugiero para Homecoming

1. **El deslizar no va en el tour de Hoy.** Va en Deudas, la primera vez que ves la lista con una deuda. Es casi tu «¡pup!»:
   - la fila de verdad se corre sola unos 44 px, muestra «Ya pagué» y vuelve (en menos de 2 segundos);
   - una frase corta te invita a probar con el dedo;
   - se cierra al deslizar, al tocar la pantalla o con «Listo» (ese texto ya existe), y la app queda limpia;
   - sale una sola vez, y nunca más después de que deslizaste de verdad.
   - «Ver el recorrido otra vez», en Ajustes, la vuelve a mostrar. Las dos investigaciones lo recomiendan.
2. **La demo no anota nada.** Deslizar solo muestra el botón: el pago se anota al tocar «Ya pagué». El botón no va en rojo, porque en muchas apps deslizar a la izquierda es borrar, y la gente puede temer borrar la deuda (es lo que dice la investigación B, sin fuente).
3. **No se juntan pistas el mismo día.** Deudas ya trae 2 consejos la primera vez. La sugerencia de Apple es «una pista cada 24 horas». Por eso la demo sale la primera vez que abrís la lista después del día de esos consejos, no detrás de ellos.
4. **Accesibilidad:**
   - con «reducir movimiento», la fila sale abierta y quieta, con la misma frase;
   - con lector de pantalla no hay demo, y «Ya pagué» sigue en Hoy (para el próximo pago) y en «Pagos de este mes», fila por fila;
   - Apple pide eso: un gesto es un atajo, nunca la única forma de hacer algo importante.
5. **Ojo: esto cambia algo que aprobaste.** El tour de Hoy con 4 tarjetas es tuyo (v7.29). Las investigaciones proponen bajarlo a 3 y sacar la de la pestaña Deudas. La pestaña ya se ve, y Deudas trae sus propios consejos.
   - Una de las dos cedió en la discusión. La otra dice que es un empate y propone probar las dos versiones con las 5 personas de la beta.
   - No hay estudio que lo decida.
   - Igual el tour de Hoy se rehace en la v7.64, porque Hoy cambia (H2).
6. **Progreso:** su consejo sale con el primer pago, no con la pestaña vacía. Las dos investigaciones coinciden.

## 4. Lo que falta

- **Antes de tu prueba en el iPhone hay que construir el deslizar.** Hoy no existe en la app, solo en la maqueta. Va primero a un enlace de prueba aparte, no a tu enlace.
- **La prueba:** que deslizar una fila no dispare «atrás». En especial, cerrar la fila deslizando a la derecha desde el borde de la pantalla. No comprobado en iPhone: el contenedor no tiene Safari.
- **Texto nuevo:** la frase de la demo, en español y en inglés. Te la muestro con foto antes de construir.
- **En la beta, con 5 personas:** pedirles «anotá que pagaste la tarjeta» y contar:
  - quién desliza;
  - quién va por Hoy;
  - quién no encuentra cómo;
  - si alguien temió borrar la deuda.

## Cómo llegué aquí

- **Qué pesé más:** las guías de Apple, que comprobé en la web, y el estudio de NN/g, que comprobé con sus números. Esos dos sostienen «video no» y «pista en el lugar».
- **Lo que no está confirmado:**
  - Un estudio de 2025 que la investigación B cita en contra de las animaciones: probó pistas animadas en los cambios de pantalla y no ayudaron a descubrir botones escondidos. La A no lo encontró, y la B solo leyó resúmenes.
  - «Hace falta la frase y un intento con el dedo» es la lectura de los investigadores, no un resultado.
  - El estudio a favor de la animación para enseñar movimientos tampoco lo pudimos abrir.
- **Sesgo:** casi todo viene de EE. UU. y Europa. Ningún estudio es de Costa Rica ni de personas sin educación financiera.
- **Fuentes:** las listas evaluadas, con quién y cómo, están al final de cada informe.
- **Skills:** no usé ninguno; ninguno de la lista trata de investigar tours.
