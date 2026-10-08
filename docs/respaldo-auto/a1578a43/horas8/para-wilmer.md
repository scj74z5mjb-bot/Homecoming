# Última pregunta de la bienvenida: las horas

Tres opciones. Las tres llevan arriba un dibujo que ya está en la app (el reloj de arena) y el contador «Paso 4 de 4». «No sé» deja 40 horas a la semana (173 al mes, como hoy) y la revelación lo dice.

## Lo que más cambia para la persona

Con ₡650,000 de ingreso y ₡1,000,000 de deuda, la deuda en horas es:

- «No sé» (40 h a la semana): **266 h**
- 54 horas a la semana: **360 h**
- 60 horas a la semana: **400 h**

Quien trabaja más ve más horas de deuda. Es lo correcto para la idea del producto, pero puede asustar. Así se ve la revelación:

![Revelación después de «No sé»: 266 h, y la frase que dice que supusimos 40 horas a la semana](capturas/revelacion-no-se-dia.png)

![Revelación con 54 horas a la semana: 360 h](capturas/revelacion-54-dia.png)

---

## A · Una última, con calma

![Opción A de día](capturas/opcion-A-dia.png)

- Reloj de arena, y «Paso 4 de 4»
- «¿Cuántas horas trabajás a la semana?»
- «La última, con calma. Con eso medimos tu deuda en horas de tu vida. Las tuyas, no las de otra persona.»
- Campo «Horas a la semana», con la nota «Un número aproximado sirve. Si trabajás por día, sumá todos tus días: 6 días de 9 horas son 54.»
- Botones: «Ver mis horas» y «No sé»

**Se contesta:** escribís un número y tocás «Ver mis horas».

---

## B · Tocá la que más se parezca

![Opción B de día](capturas/opcion-B-dia.png)

- Reloj de arena, y «Paso 4 de 4»
- «¿Cómo es tu semana de trabajo?»
- «Tocá la que más se parezca a la tuya. Con eso medimos tu deuda en horas de tu vida.»
- Tarjetas: «20 h · 5 días de 4 horas», «40 h · 5 días de 8 horas», «48 h · 6 días de 8 horas», «60 h · 6 días de 10 horas», y «Otro número»
- Botones: «Ver mis horas» y «No sé»

**Se contesta:** tocás una tarjeta y «Ver mis horas». Si ninguna calza, «Otro número» abre el campo.

**Lo que cuesta:** si tocás la tarjeta más cercana en vez de escribir, te equivocás poco entre 40 y 60 horas (a lo más 11 %: con 54 h y la tarjeta de 48 h ves 320 h en vez de 360 h). Fuera de ese rango, más: 30 h dan 33 % y 80 h dan 25 %. «Otro número» lo evita.

**A 320 px** no cabe todo sin deslizar, y la frase de la tarjeta de 60 h baja a dos renglones (Chromium). Con la letra del iPhone, que es más ancha, puede bajar también a 390 px: no comprobado en iPhone.

![Opción B a 320 px, pantalla completa (el botón «Más abajo» que tapa un renglón es de la app)](capturas/opcion-B-320-completa.png)

---

## C · Número directo con atajos

![Opción C de día](capturas/opcion-C-dia.png)

- Reloj de arena, y «Paso 4 de 4»
- «¿Cuántas horas trabajás a la semana?»
- «Última pregunta, ya casi. Con eso sabemos cuánto te llega por cada hora de trabajo.»
- Campo «Horas a la semana», con los atajos «20 h», «40 h», «48 h», «60 h» y la nota «Si trabajás por tu cuenta, contá también las horas de espera.»
- Botones: «Ver mis horas» y «No sé»

**Se contesta:** escribís un número, o tocás un atajo que lo escribe por vos.

---

## El dibujo

Es aparte de A, B y C. Usé el reloj de arena que ya está en la app (el de «Debés en total»). También hay un reloj de pared dentro del archivo de la app, aunque hoy no sale en ninguna pantalla. El código no dibuja nada.

![B con el reloj de pared, de noche](capturas/opcion-B-reloj-noche.png)

Si querés uno nuevo para esta pregunta, lo genera ChatGPT/Astra. Concepto: una semana de siete hojitas de calendario, con las de trabajo pintadas en índigo.

---

## Recomendada: B

Porque no tenés que sumar un total que nunca has sumado: reconocés tu semana («6 días de 8 horas») y tocás.

**¿Cuál te gusta, o mezclamos? ¿Reloj de arena o reloj de pared?**

---

## Cómo llegué aquí

- **Supuse:** horas para todos, al final, antes de la revelación. Que «No sé» = 40 h es lo menos raro, porque da lo mismo que hoy. Que las capturas de una maqueta (copia de la app con parche, fuera del repo) valen como la pantalla real.
- **Pesé más:** que sea fácil para quien no sabe de finanzas, y que el barbero (gana por día) no tenga que multiplicar solo. Eso me llevó a B.
- **Dudas:**
  - No sé si las tarjetas se sienten «cute» o de formulario. El dibujo ayuda, pero lo juzgás vos.
  - No sé si 20/40/48/60 son los valores. El 48 sale del artículo 136 del Código de Trabajo. Lo vi en vLex, SALTRA (UNA) y CIJUL (UCR); el texto oficial no lo pude abrir desde aquí (el sitio está bloqueado). Confianza media-alta.
  - Si el barbero trabaja 6 días de 9 horas (54), en B puede tocar la de 48 y ver 320 h en vez de 360 h. Tiene «Otro número», pero no sé si lo encuentra.
  - A 320 × 568 px el botón «Ver mis horas» queda bajo el borde en las tres. En 390 × 844 entra en las tres. En Safari con barras el alto visible es menor: no comprobado.
- **Sesgos:** me incliné por B porque es la que más trabajo da y la que resuelve mejor el fondo; las ideas de origen también la preferían, y eso refuerza el sesgo. A es la barata y segura.
- **Qué se comprobó y qué no:** corrí la maqueta en Chromium (320, 360, 375, 390, 393 y 430 px de ancho) y en el WebKit del contenedor solo para B. El flujo se prueba con un script que falla si el código se rompe (lo vi fallar con el cálculo roto y con el espacio de «No sé» roto). **No comprobado en iPhone, ni en el visor de claude.ai, ni con personas.** Los jueces de las ideas fueron simulados. No se tocó el repo.
- **Revisión y skills:** un revisor independiente ya encontró 8 problemas; los arreglé. Falta que pase por `revisor-entrega`, lo corre quien orquesta. Miré la lista de skills: ninguno aplica a un `.md` de texto con capturas, y no cargué ninguno.
- **Con v7.57:** esto se escribió sobre v7.56. v7.57 cambia Ajustes a pantalla completa y la pregunta del ingreso, y no comprobé cómo choca. Antes de construir hay que repetir la búsqueda de líneas.
