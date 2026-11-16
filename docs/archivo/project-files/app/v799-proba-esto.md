# v7.99: probá esto en el iPhone

Enlace: https://beta-prueba--nacatamal.netlify.app (caché `homecoming-v7.99`). Si sigue la versión vieja, cerrá la app del todo y abrila otra vez.

## 1. La bienvenida (spec 6ax)
- Ya no sale «Tu compañero financiero». Lo primero es «Tu ritmo. Tu plan.».
- Fijate si el título sale entero, sin cortarse arriba. Probalo en español y en inglés, y de día y de noche.
- Fijate si en español ya se ven los postes y los cables. Esto no lo pude comprobar: en Chromium el español y el inglés miden igual.

## 2. El carro de noche (spec 6ay)
- Poné la app en modo noche y esperá en la bienvenida. El carro pasa una vez por minuto, unos 4 segundos después de abrir, con los focos encendidos.
- La luz va delante del carro y salta con él en el hueco. La poza se tiene que ver a través de la luz.

## 3. Hojas con campos y el teclado (spec 6aw)
- **Arrastrar con algo escrito:** abrí «Ya pagué», escribí un monto y arrastrá la hoja hacia abajo. No se cierra: vuelve a su lugar. Sin escribir nada, sí se cierra, como antes.
- **Con el teclado abierto:** la hoja termina justo encima del teclado y el botón («Anotar el pago», «Guardar») se queda pegado abajo, a la vista.
- **«Ya pagué» de un préstamo:** abrí «Cambiar intereses o fecha» y escribí en intereses. El campo tiene que quedar a la vista mientras escribís.
- **Cuánto va a cada grupo (PRO):** con el teclado abierto, «Lo básico al mes» y el total quedan pegados encima del teclado, como la foto A que elegiste.
- **El nombre del grupo:** ahora es texto gris con una raya de puntos debajo, sin caja. Al tocarlo aparece la caja para escribir.

## No comprobado en el iPhone
Todo lo de arriba lo probé solo en Chromium, con un teclado simulado de 378 px. Lo que más puede cambiar en el iPhone es cómo Safari corre la pantalla al tocar un campo.
