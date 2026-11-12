# ¿Un respaldo del iPhone se restaura en Android? (T072, 16 oct)

**En la computadora, sí. En teléfonos reales: no comprobado** (ni en iPhone ni en Android).

Se probó la **v7.62** (`proto/v762` @ `59aabf6`), que todavía no está publicada. La v7.61 que está en `beta-prueba` no se probó, ni un archivo de la v7.62 restaurado en la v7.61. No se cambió nada de la app.

## Qué se probó

Chromium haciéndose pasar por iPhone y por Android:

- Un teléfono baja el respaldo con Ajustes › Más › «Descargar respaldo».
- El otro teléfono es nuevo. Primero hay que pasar la bienvenida con cualquier número, porque la bienvenida no tiene «Restaurar» y Ajustes no abre durante ella. Después se restaura con Ajustes › Más › «Restaurar un respaldo».
- Datos de prueba inventados: tarjeta, préstamo con póliza, compra a cuotas, ahorro con movimientos, gastos del año, aguinaldo, nombre con ñ y tildes, y un «Ya pagué» hecho con clics.
- Se probaron 5 casos:
  - iPhone → Android y Android → iPhone;
  - en español y en inglés;
  - de día y de noche;
  - un teléfono en inglés con la app en español.
- **Resultado:** los datos quedan iguales campo por campo, también después de recargar. Hoy, Deudas, Tu plata y Progreso dicen lo mismo (se comparó el texto, no las capturas). No hubo errores de consola.

## Algo que vi y que es para vos

En la prueba, la tarjeta «Ponela en tu inicio» no salió en el iPhone que restauró. La causa: el respaldo lleva las fechas de las tarjetas del teléfono viejo. Bajar el respaldo esconde las tarjetas 7 días, y eso viaja en el archivo. Lo mismo pasa con un «Ahora no».

Para la persona: si restaura en un iPhone nuevo un respaldo de ese mismo día, no ve «Ponela en tu inicio» durante 7 días.

Decidís vos si en un teléfono nuevo la tarjeta tiene que salir igual. Hoy no sale.

## WhatsApp y correo

**El camino de la persona** (no comprobado en Android ni en iPhone):

1. Se manda el archivo a sí misma.
2. En el teléfono nuevo, tocar el adjunto no abre Homecoming. Tiene que guardarlo.
3. Abre la app, pasa la bienvenida, va a «Restaurar un respaldo» y lo busca.

En Android, WhatsApp guarda los documentos en su propia carpeta.

**Lo que hace la app con el archivo:** no mira ni el nombre ni el tipo, solo lo que trae adentro. Restaura igual con el nombre cambiado («(1).json»), con «.JSON», sin extensión y con los finales de línea de Windows. Un archivo que no es un respaldo (vacío, cortado o una página web) se rechaza con «Ese archivo no es un respaldo de Homecoming.» y no cambia nada.

**Dos riesgos:**

1. **El selector de archivos puede esconder el respaldo.**
   - El campo solo pide archivos JSON (`application/json,.json`).
   - Si WhatsApp o el correo lo guardan sin «.json» y con un tipo genérico, el selector puede no mostrarlo.
   - En Android viejo (9 o menos), quizás pase también con un «.json» normal. Es una hipótesis.
   - En la computadora no se ve, porque la prueba entrega el archivo directo. **No comprobado en Android.**
2. **Un archivo convertido a otra codificación (la de Windows viejo) entra con los nombres dañados** («Jos� Pe�a»), sin aviso.
   - Es raro.
   - Que WhatsApp no convierte el archivo lo digo de memoria, sin fuente.

## Propuesta (no se construye sin tu sí)

- **Riesgo 1:** que el campo acepte también los tipos genéricos (`application/json,.json,application/octet-stream,text/plain`).
  - El campo es el mismo en los dos teléfonos. En iPhone, eso probablemente deja elegir cualquier archivo, fotos incluidas. Lo digo de memoria, **no comprobado en iPhone**.
  - La app igual rechaza lo que no es un respaldo.
  - Es una línea, sin texto nuevo.
  - **Costo:** el spec primero, versión y caché nuevos, una prueba, subirlo a `beta-prueba` y mirarlo en un iPhone y un Android reales.
- **Riesgo 2:** si el archivo trae «�», no restaurarlo y usar el mensaje de error que ya existe.
  - Es más trabajo: una regla nueva en el spec.
  - Recomiendo esperar a ver si pasa con personas reales.

## Lo que falta en teléfonos reales

1. Bajar el respaldo desde Safari **y desde la app instalada en el inicio**, y encontrarlo en «Archivos». La app instalada es justo lo que pide la tarjeta nueva. Que la descarga funcione ahí lo dudo, de memoria y sin fuente. **No comprobado en iPhone.**
2. Que el selector de Android muestre el archivo que llegó por WhatsApp o por correo, también con su nombre original «.json».
3. Que las tildes y la ñ lleguen bien desde WhatsApp.

Además, la app marca la copia como hecha cuando la descarga no da error. Si Safari falla sin avisar, la app no se entera. **No comprobado en iPhone.**

## Archivos

Script y salidas (datos inventados): `docs/investigacion/2026-10-16/respaldo-iphone-android/` en la rama App. Uso: `CHROME=… python3 -I respaldo_entre_telefonos.py <carpeta app> <salidas>`.

La comparación de pantallas sí se vio fallar (cuando la tarjeta cambiaba). La comparación campo por campo nunca se vio fallar.

## Cómo llegué aquí

- Un agente rápido escribió y corrió la prueba en la computadora.
- Un revisor aparte la comparó con el código y con las salidas, y encontró cuatro errores en mi primer informe:
  - la explicación de la tarjeta estaba mal;
  - faltaba el paso de la bienvenida;
  - faltaba la versión;
  - faltaba qué pasa en iPhone con el riesgo 1.
- Lo que más pesé es que aquí no hay teléfonos ni Safari, así que todo lo de WhatsApp, del selector y de iPhone es de memoria o queda sin comprobar.
- Skills: revisé la lista; ninguno aplicaba a una prueba del respaldo.
