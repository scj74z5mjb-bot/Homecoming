# 04-tu-plata · Adversario (v7.49)

Reloj fijo: **2026-09-30 10:00 (America/Costa_Rica)**. Chromium 1194, 390×844. Datos: `loadDemo('base')` con `S.lang` en `en` y después en `es` (mismo camino que el tester). Todo lo demás por la interfaz: agregar el gasto del año con el formulario, «I used» con el formulario, escribir el aguinaldo con `type()` tecla por tecla, y en dólares anotar 1234.50 con «I added» (no puse el saldo a mano como el tester).
Script: `adv/a1.py`, salida `adv/a1.json`, capturas `adv/*.png`. Sin errores de consola en inglés ni en español.

## Veredictos

### T1 · EXAGERADO — «1 month to go» + «₡60,000 a month»
- Lo reproduje igual: «Due in October: 1 month to go.» / «If you start from zero today, you need ₡60,000 a month until October.»; Marchamo «3 months to go» / «₡52,500 a month».
- **No es de inglés:** en español sale igual («faltan 1 mes» / «₡60,000 al mes hasta octubre»; «faltan 3 meses» / «₡52,500»).
- **Es lo que pide el spec:** 6e8 (spec l.331) define textualmente «Se paga en diciembre: faltan 3 meses.» y «Si empezás hoy de cero, necesitás {amount} al mes hasta {month}», y 6e7 (l.261) ya anota que «con la fórmula hoy son 4 meses de ₡52,500; "3" solo cuadra como distancia a diciembre». O sea: la cuenta (contar el mes actual) está decidida y la ambigüedad está documentada. «hasta diciembre» incluye diciembre; la suma cierra si se lee así.
- Lo que sí queda: el spec corrigió la fila a «en 3 meses» por esta misma confusión, pero la hoja siguió con «faltan». Eso es una observación de textos para Wilmer (ES y EN a la vez), no un bug media del inglés. Severidad: baja.
- De paso (no es de este informe): en español sale «**faltan 1 mes**» (verbo en plural). R2 dice que «sale en singular»; es a medias: solo el sustantivo.

### T2 · SE SOSTIENE (baja), con dos recortes
- Confirmadas en el diccionario EN: `dv_data` «Its details», `yv_monthly` «Set aside a month», `mn_week` «…for what is not in your essentials.», `yearly_empty` «…and we tell you…», `agui_sub` «20 December» frente a `date_long` «{month} {day}, {year}», `tip12`.
- Recortes: «what you can» en minúscula es igual en español («lo que puedas»), así que es decisión de diseño, no del inglés. Y «What you have left: about ₡9,000 a week» repetido es estilo, no error. Nada de esto está en R6.

### T3 · SE SOSTIENE (baja); no es de inglés
- Escribiendo 900000 tecla por tecla, el campo dice 900000 y la frase sigue «With ₡1,450,000, I suggest: ₡600,000…». Al salir: «With ₡900,000…». En español igual.
- No es diseño parejo de la app: las otras vistas previas se actualizan con `input` (l.1541, 1556, 1694, 1695, 1811, 1841); el aguinaldo solo con `change` (l.2081). Es una inconsistencia real.

### T4 · SE SOSTIENE (baja); no es de inglés; misma familia que R1-03
- Por la interfaz (I added → 1234.50): saldo 1234.5, se ve «$1,235», «$1,500», «You need $266 more». En español «Te faltan $266». Faltan $265 con lo que se ve.
- R1-03 nombra solo el recibo y el aguinaldo y dice «En dólares podrían ser más comunes, pero no lo medí»; su arreglo no toca `vSavings` (l.1402). No es duplicado exacto: conviene sumarlo a R1-03 como tercer lugar.

### T5 · DUPLICADO de R8-07
- Reproducido: después de «You can't use more than you have saved (₡1,800,000).», con «abc» y con «0» sigue el mismo texto. En español igual.
- La causa es la línea que R8-07 ya nombra (l.2073 `if(v<=0)return;`): sale sin tocar `#fErr`. El arreglo de R8-07 («mostrar un error» cuando el monto no sirve) reemplaza ese texto viejo. Es la misma falla vista con un error previo en pantalla; conviene agregarlo como paso de prueba a R8-07, no como hallazgo aparte.

### T6 · EXAGERADO
- «nunca se explica» no es cierto: los consejos en inglés lo explican (tip02 «the aguinaldo is what you earned from December to November, divided by 12», tip13 «paid within the first 20 days of December», tip38). Es el nombre legal en Costa Rica y el público es de Costa Rica.
- Lo que queda: la tarjeta en sí no lo aclara y los consejos rotan. Además es incoherente con «marchamo», que sí se tradujo («Car tax»). Es una pregunta de criterio para Wilmer, no un defecto.

## Cómo llegué aquí
- Supuse, como el tester, que `loadDemo()` + `S.lang` equivale a «Sample data» e idioma en Ajustes; el resto lo hice por la interfaz para no depender de estado puesto a mano.
- Pesé más dos cosas: si pasa igual en español (T1, T3, T4, T5 sí: no son del inglés) y si el spec lo pide (T1 sí, con la ambigüedad anotada en el propio spec).
- Dudas: T1 puede leerse como bug real de texto; lo bajé porque el spec lo aprobó y lo documentó, no porque la frase sea clara. T4 lo dejé en pie y no como duplicado porque el arreglo de R1-03 no llega a esa tarjeta; otro revisor podría juntarlos.
- Sesgo posible: como adversario busqué motivos para bajar; en T2 y T3 no encontré evidencia suficiente y los dejé.
