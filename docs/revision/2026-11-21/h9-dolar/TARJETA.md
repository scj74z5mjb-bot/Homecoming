# Duda de H9 en dólares: tarjeta para Wil (21 nov)

## Mensaje que acompaña la imagen
Wil, una decisión de matemática, solo en dólares. En ¿Y si…? › «Me entra más», «Terminás antes» cuenta la mitad exacta del aumento, y «Va al plan» la muestra en dólares enteros. En la imagen, la app dice «1 mes» con $8.50; con los $8 que se ven, el mes no cambia. Pasa en 241 de 5,548 casos al azar en dólares, casi siempre por 1 mes. En colones no pasa. Te recomiendo dejarlo para después de la beta, con K124.

## Tarjeta (request_decision)
Pregunta: ¿Cambiamos «Terminás antes» para que cuente los dólares que se ven?
Opción 0 (recomendada): «Después de la beta, con K124» → Hasta entonces, en dólares, a veces dice que terminás 1 o 2 meses antes de lo que dan los dólares que se ven.
Opción 1: «Antes de la beta» → Se cambia la regla en el spec, Kimi lo construye con su prueba y Revisión lo revisa. No sé si mueve la fecha de la beta.
Razón: No guarda nada ni toca saldos: es solo ¿Y si…?, en dólares y casi siempre por 1 mes. En colones no pasa.

## De dónde sale cada cifra
- 241 de 5,548: salidas/realistas-99.txt (dólares, salario $700 a $3,000, aumento 1 a 10 %, 1 a 3 tarjetas o préstamos, semilla 99). Por meses: 216 dicen 1 mes de más, 22 dicen 1 mes de menos y 3 dicen 2 meses de más. El guion lo escribió el revisor independiente; yo lo corrí otra vez y dio lo mismo.
- Con otra muestra más amplia (salarios desde $20, aumentos hasta 100 %): 36 de 1,888 en dólares y 0 de 1,903 en colones (salidas/azar-4000-7.txt). La frecuencia cambia según cómo se armen los casos; la recomendación no se apoya en lo rara que es, sino en que solo cambia una proyección.
- «Va al plan» = floor(round(amt)/2): a veces queda arriba de la mitad exacta (2 de los 36).
- La imagen: salidas/foto.txt (las dos pantallas, su texto y 0 errores de la página; hay un 404 de recurso en la consola, no lo revisé). La copia de prueba cambia una sola cosa: simulate(S.budget+half) pasa a simulate(S.budget+plan).
- El caso de la imagen (salario $1,700, 1 %, tarjeta $2,031 al 24 %, pago $150) lo busqué para que se vea; no es un caso al azar.
- La v8 con H9 no está en el teléfono de Wil (beta-prueba = v7.116).
- No comprobado en iPhone ni en Safari/WebKit (ni en Netlify).
- Skills: la lista de data:validate-data (denominadores, casos forzados contra uso real), cargada hoy. dataviz no aplica: no hay gráfico.
