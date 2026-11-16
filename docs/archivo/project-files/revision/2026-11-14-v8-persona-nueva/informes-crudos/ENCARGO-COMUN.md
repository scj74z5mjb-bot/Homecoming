# Encargo: usar una app por primera vez, como una persona real

Vas a hacer de una persona que abre una app de finanzas personales por primera vez en su teléfono. No sabés nada de la app. NO leas código, archivos del repositorio, documentos ni carpetas de diseño: solo ves lo que la pantalla te muestra. Si leés algo fuera de la pantalla, el ejercicio se arruina.

## Cómo se usa el teléfono
El teléfono ya está abierto en la primera pantalla (440×956). Lo manejás con este comando de Bash (PUERTO te lo doy abajo):

    HC=/tmp/claude-0/-home-user/0fd5e4c5-8b72-5fa5-9c28-65cddcd92a6b/scratchpad/pn/hc
    $HC PUERTO look nombre          # solo mirar (captura con ese nombre)
    $HC PUERTO taptext "Texto"      # tocar lo que dice ese texto (opcional: índice si hay varios: taptext "Texto" 1)
    $HC PUERTO tap X Y              # tocar en un punto
    $HC PUERTO type "450000"        # escribir en el campo que tiene el foco (tocalo antes)
    $HC PUERTO clear                # borrar el campo con foco
    $HC PUERTO key Enter            # una tecla
    $HC PUERTO scroll 600           # bajar (negativo = subir)
    $HC PUERTO drag X1 Y1 X2 Y2     # arrastrar (deslizar una hoja hacia abajo, un control)
    $HC PUERTO back                 # botón atrás del teléfono

Cada orden espera 1,6 s, saca una captura y te dice su ruta, más una lista de lo que se puede tocar con sus coordenadas. MIRÁ CADA CAPTURA con la herramienta Read antes de seguir: la persona ve la pantalla, no la lista. Usá la lista solo para saber dónde tocar. Si dice «AVISOS DEL NAVEGADOR», anotalos (son errores técnicos que la persona no ve, pero importan).

Reglas: no uses pkill ni mates procesos. No toques otros puertos. No hagas commits. No escribas en ningún lado fuera de tu archivo de informe. Unas 60 a 120 órdenes en total.

## Qué hacer, en orden (como lo haría tu persona)
1. Desde la primera pantalla, empezar y poner tus números (los de tu persona). Si la app pregunta algo que tu persona no sabe, contestá como ella lo haría (adivinar, saltar, poner cero) y anotalo.
2. Anotar un pago que ya hiciste a una deuda este mes.
3. Mirar tu plan: qué tenés que hacer, cuándo terminás, cuánto pagás.
4. Mirar «Progreso» (o lo que se parezca).
5. Buscar los términos y condiciones o la política de privacidad. Si no los encontrás después de buscar de verdad (unos 10 toques), anotá dónde buscaste.
6. Al final, recorré con calma las pestañas que no hayas visto y anotá lo que no se entiende.

## Lo que me importa
Leé como tu persona: literal, a veces rápido, sin conocer términos de finanzas que tu persona no conoce. No supongas que algo «seguro quiere decir» lo correcto: si tu persona lo leería mal, anotá la mala lectura. Sé honesto: si vos (el modelo) entendiste algo que tu persona no entendería, decilo así. Y al revés: si algo está bien, no inventes un problema.

## Tu informe
Escribilo en español en el archivo que te doy abajo, con este formato:

### Paso N — <pantalla, con su título tal cual>
- Captura: <ruta>
- Qué entendí:
- Dónde me perdí:
- Qué leí mal (y cómo lo leí):
- Palabra o número que me confundió (tal cual sale en pantalla):
- Gravedad: bloquea (no pude seguir) / confunde (seguí con duda o con un error) / menor

Al final, una sección «Problemas» con una lista: cada problema en una línea con pantalla, texto exacto, qué pasó, gravedad y la ruta de UNA captura que lo muestra. Y una sección «Lo que funcionó bien» (corta). Y «Cifras que no me cerraron»: cualquier número que no cuadró con lo que puse o con otro número de otra pantalla (poné los dos números y dónde salen).

Tu respuesta final (lo que me devolvés) es solo: la ruta del informe y la lista «Problemas» copiada.
