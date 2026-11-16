# v7.113: lista completa de pruebas sobre 8d9642f6

La lista es la de CLAUDE.md, más las pruebas de versión hasta `v7113/`, más 4 pruebas de subcarpetas que halló el revisor de entrega: `v795/an4.py`, `v797/an5.py`, `v795/an.py` y `rev761/ronda2/ronda2test.py`. Las pruebas de medidas se corren también con la letra angosta.

- **Total:** 165 corridas.
- **En verde:** 160.
- **En rojo:** 5.

Corredor: `python /tmp/claude-0/v787s/todas.py /tmp/claude-0/w7113run /tmp/claude-0/v7113s/run3 /tmp/claude-0/v7113s/lista3.txt`. Corre 3 carriles en paralelo. Un `.rc` y un `.log` por corrida.

## Las 5 rojas

1. **tourtest.** El marco del recorrido queda corrido 2,98 px con el teléfono acostado, en debts1. Falla igual con la v7.112 (Revisión, `revision/v7113-ultima-vuelta-revision-2026-11-10.md`). Wilmer eligió S el 10 nov a las 15:14:52Z: la versión sube así y la causa se busca para la v7.114 (K070).
2. **tuitest, u10.** Se apagan el marco y la tarjeta en el viaje del recorrido, en el caso `_wk`.
   - Corrida sola sobre 8d9642f6: `SOLO=u10,u16 python tuitest.py`. Sale rc=0, u10 ok y u16 ok.
   - Salida: `/tmp/claude-0/v7113s/aisladas/tuitest.txt`.
3. **tuitest con la letra angosta, u16.** Es la misma prueba de animación.
   - Corrida sola: `SOLO=u10,u16 FONTCONFIG_FILE=$PWD/letra-angosta.conf python tuitest.py`. Sale rc=0, las dos ok.
   - Salida: `/tmp/claude-0/v7113s/aisladas/tuitest-angosta.txt`.
4. **v751test, R9-05.** Dio `[Errno 98] Address already in use`: chocó con otra prueba por el mismo puerto.
   - Corrida sola: `SOLO=r9-05 python v751test.py`. Sale rc=0, ok.
   - Salida: `/tmp/claude-0/v7113s/aisladas/v751-r9-05.txt`.
5. **rev761/ronda2/ronda2test.** Fallan 5 de 19 casos: h2-34, h2-34s, c3, h3-34 y c4. Esperan el texto viejo «Esa plata va a…», y ¿Y si…? hoy dice «Va a…».
   - La prueba vieja (5131573a) con la app de la v7.112 da las mismas 5 rojas.
   - Salida: `/tmp/claude-0/v7113s/aisladas/ronda2-vieja-con-v7112.txt`.
   - No lo trajo la v7.113. Queda para Tablero.

## Sin comprobar

- Todo se corrió en Chromium. Nada en iPhone ni en WebKit.
- Netlify real se comprueba después de subir.
