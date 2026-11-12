# 01-bienvenida · tester en inglés (v7.49, 2026-09-30)

Carpeta: `/tmp/claude-0/-home-user-Homecoming/a1578a43-80b8-53b9-834a-5835530c6961/scratchpad/en/01-bienvenida/` (scripts `t1.py`–`t4.py`, salidas `t1.json`, `t2.json`, capturas en `shots/`).
Servidor: `python3 -m http.server` en puerto al azar (20000–29999), apagado al final. Chromium 1194, locale `en-US` (la app arranca en inglés sola), 390×844 día y noche; 320 y 360 de noche.
Reloj: `t1.py` con el reloj real (30 set 2026); `t2`–`t4` con `page.clock.set_fixed_time('2026-10-02T10:00:00-06:00')`.

## Hallazgos

### 01-bienvenida-T1 · media · CONFIRMADO — «25k», «1.2M» o «25 mil» se leen como ₡25 / ₡1.2 sin aviso
- **Dónde:** pasos 1–3 de la bienvenida (`onbNext`, `app/index.html:1272`, usa `num('onbIn')`).
- **Repro (t2.py, t3.py):** Begin → Skip → en «How much do you owe, all together?» escribir `25k` → Next. Pasa sin error. Medido `onbData.debt`: `25k`→25, `1.2M`→1.2, `25 mil`→25, `1e6`→16, `$1,200`→1200 (bien), `2.500.000`→2500000 (bien).
- **Evidencia:** con `25k / 10k / 500k` la revelación dice «9 h · ₡25 · ₡3 an hour» (`shots/H-reveal-25k.png`). El aviso de salario bajo salta, pero la deuda de ₡25 no la frena nada: con salario bien escrito y deuda `2.5M` la persona ve casi 0 h en la primera pantalla importante.
- **Relación:** misma causa que R8-01 (la limpieza del número bota letras). Allí era «¢» en hojas; aquí es la bienvenida y el hábito anglo de escribir «k»/«M» (y el tico «mil»). No lo cuento como nuevo si R8-01 se arregla con «si queda una letra, error».
- **Arreglo:** si el texto trae letras después de limpiar `₡$€£`, espacios y separadores, mostrar `ob_err` y no avanzar (texto ya existe). Opcional: entender `k`/`mil` (eso sí es decisión).

### 01-bienvenida-T2 · baja · CONFIRMADO — Los botones de la barra dicen «Tema» y «Ajustes» en inglés
- **Dónde:** `app/index.html:354–355` (`aria-label="Tema"`, `aria-label="Ajustes"` fijos en el HTML).
- **Repro (t3.py):** app en inglés, bienvenida y después de «Explore with sample data». `getByRole('button',{name:'Tema'})` = 1; `name:'Theme'` = 0. `<html lang="en">`, así que VoiceOver lee «Tema» con voz en inglés.
- **Arreglo:** poner el `aria-label` con `t()` en `render()` (claves nuevas en ES y EN; regla 7).

### 01-bienvenida-T3 · baja · CONFIRMADO — «Explore with sample data» en inglés trae deudas y gastos en español
- **Dónde:** `sample()` `app/index.html:1100–1105`.
- **Repro (t3.py):** inglés → «Explore with sample data». `S.debts`: «Tarjeta BAC», «Préstamo Popular», «Carro»; `S.yearly`: «Marchamo», «Riteve», «Regalos de diciembre». El nombre del ejemplo sí está traducido («Card, loan and car»). Captura `shots/F-demo.png`: «NEXT UP Tarjeta BAC · ₡140,000».
- **Nota:** Marchamo y Riteve son nombres propios ticos y pueden quedarse; «Carro» y «Regalos de diciembre» son frases en español. Puede ser intencional (por eso lo marco para Wilmer).
- **Arreglo:** nombres por idioma al cargar el ejemplo (p. ej. «Car», «December gifts»), sin tocar los números (las pruebas de matemática no dependen de los nombres).

### 01-bienvenida-T4 · baja · CONFIRMADO — Tocar el tema en la bienvenida borra el error o el aviso, y el siguiente toque pasa sin verlo
- **Dónde:** `case 'theme'` (`app/index.html:2032`): guarda los `input` pero no `#onbErr`.
- **Repro (t2.py):** paso 1, Next vacío → «Enter an amount above zero.» → tema → el mensaje desaparece (el número escrito sí se conserva). Paso 3 con salario 60000 → «With that salary, one hour of your work would be worth ₡347. Check the number; if it is right, tap “See my hours” again.» → tema → aviso borrado, pero `onbWarned` queda en `true`: «See my hours» entra directo sin el aviso en pantalla (`shots/A-q3-warn-after-theme.png` es el estado siguiente).
- **Arreglo:** en `theme`, guardar y reponer también el texto de `#onbErr` (y `#wErr`, `#syErr` si están).

### 01-bienvenida-T5 · baja · CONFIRMADO — Pregunta del nombre mezcla «me» y «we»
- **Texto exacto:** h1 «What would you like me to call you?» y debajo «Your name or a nickname, so we can say hi. It's optional.» El resto de la bienvenida habla en «we/us» («It tells us what one hour…», «We start with one total…»).
- **Arreglo propuesto (Wilmer decide):** «What should we call you?» o dejar «me» y cambiar el hint a «…so I can say hi». En español es «¿Cómo te gustaría que te llame?» (primera persona), así que la raíz es la misma.

### 01-bienvenida-T6 · baja · CONFIRMADO — La misma cifra se dice distinto en la revelación y en Today
- **Texto exacto:** revelación «₡2,500,000 · ₡3,468 an hour»; Today «₡2,500,000 · at ₡3,468 an hour» (t1.json). La versión de Today se lee mejor.
- **Arreglo:** usar «at» también en `ob_reveal_body` (o lo contrario). Texto: Wilmer.

## Ya reportado, visto igual en inglés (no lo cuento)
- **R3-06:** navegador en español, tocar «English» y recargar → vuelve a «Tu ritmo. Tu plan.» (t2.py, bloque B). Si antes se tocó el tema, sí queda en inglés.
- **R7-04:** recargar en «STEP 1 OF 3» vuelve a «Your pace. Your plan.» y borra nombre y montos (t2.py).
- **R1-04:** con el reloj real (30 set), la persona recién llegada ve «Due on the 15th. This month you have paid ₡0 of ₡150,000.» El 15 lo pone la app (`onbFinish`, `due:15`), nunca se preguntó; ya pasó.
- **R7-03** (atrás con la hoja «Bring your data») no lo repetí.

## Qué revisé sin hallazgos
- Todos los textos en inglés de bienvenida, nombre, 3 pasos, avisos (`ob_err`, `ob_warn_pay`, `ob_warn_low`), revelación, Today y el primer paso del recorrido: ninguna frase en español salvo T3; ortografía bien.
- Horas: 2,500,000 ÷ (600,000 ÷ 173) = 720.8 → «721 h» en revelación y Today.
- Nombre con espacios se recorta («Mary-Jane»); nombre de 30 letras sin espacios a 320 px: sin desborde (scrollWidth = 320).
- Sin desborde horizontal en ningún paso a 320, 360 y 390, día y noche.
- Tema en cada paso: no saca de la bienvenida, conserva lo escrito y el paso. Atrás (botón y navegador) conserva los valores.
- «I already use Homecoming on another phone»: hoja «Bring your data / Code or rescue key / Continue»; errores en inglés («That does not look like a code or a key…», «That code does not exist or has expired…»). Sin bóveda real (servidor estático) el 404 da «code does not exist»; no lo probé contra Netlify.
- Cero errores de consola en la bienvenida (solo el 404 esperado de `/api/sync` en la prueba de la hoja).

## Cómo llegué aquí
- **Supuse** que un angloparlante escribe montos con «k»/«M» y comas de miles; por eso probé formatos. Probé con el servidor estático para que apareciera el botón de otro teléfono.
- **Pesé más** lo que cambia el número de la primera pantalla (T1) sobre los textos.
- **Dudas:** T3 puede ser a propósito (ejemplo tico). T1 comparte causa con R8-01; si el arreglo de R8-01 cubre letras, T1 se cierra solo. No probé en iPhone ni con VoiceOver real (T2 es por el árbol de accesibilidad de Chromium).
- **Sesgos:** leí las revisiones antes de probar, así que pude buscar menos donde ya había hallazgos (recargar, idioma).
