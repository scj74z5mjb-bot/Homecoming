# Leer correos, comprobantes y recibos: síntesis

Para Wilmer · 2026-09-28 · Sale de los informes A (correos) y B (comprobantes) y del veredicto escéptico; donde refuta, manda el veredicto. **[V]** verificado en la fuente · **[P]** plausible, solo resumen o fuente secundaria · **[N]** no encontrado o la fuente no abrió.

## En corto

1. **En la beta, nada nuevo:** «Pegar» el mensaje del banco (ya en 6e9 B, fase 3). Lo que sí toca ya: **juntar muestras reales**.
2. **Lo más útil no es el recibo del súper: es el estado de cuenta de la tarjeta.** Trae saldo, mínimo, tasas y fechas [V]: lo que hoy la persona copia a mano.
3. **Leer una foto en el servidor es barato:** ~US$0,003 con Claude Haiku 4.5 (cuenta sobre precios [V]). Google Document AI Expense: US$0,10 [V]. No.
4. **Correos: ni la API completa de Gmail ni IMAP.** El reenvío es barato, pero en iPhone sin computadora quizá no se puede configurar [P].
5. **Apple Pay:** FinanceKit no existe en Costa Rica [V]. Con una PWA, solo un Atajo armado a mano: no es para este público.
6. **Choque con el spec:** 6e9 B dice «Nunca: OCR en la nube (la foto sale del teléfono)». Hay que cambiarlo antes de construir (regla 1).

## Por qué

**Estado de cuenta.** El folleto de BAC (v9) confirma: pago de contado, mínimo partido en capital e intereses, corte, fecha de pago y tasas anuales [V]. **Refutado:** que arregle «Ya pagué» con intereses «con un dato real». El desglose es el del mínimo de ese corte y BAC cobra por días; si pagás otro monto u otro día, cambia. Sirve como **aproximado**.

**Fotos.** Una captura de la app del banco es el caso fácil (texto limpio). Tiquete térmico arrugado: **ningún dato** con recibos ticos [N]. En MDPBench (académico), Sonnet 4.6 baja de 85,0 a 69,3 con documentos fotografiados [V]; es el promedio de todos los idiomas, no del español. Por eso: **30 comprobantes reales antes de cobrar**. Meta: 29 de 30 exactos y ninguno equivocado sin aviso.

**XML de Hacienda 4.4** (obligatorio desde setiembre de 2025 [V]). Se lee exacto en el teléfono, sin IA: total, fecha, comercio, medio de pago [V]. Pero «02 Tarjeta» no separa crédito de débito [V]; no dice si subió la deuda. Cuántas compras llegan con XML al correo: [N].

**Correos.** API de Gmail completa: auditoría anual [P] y un servidor que lee **todo** el correo. IMAP: acceso total y en Outlook.com ya no sirve [V, foro oficial]. **Reenvío a Cloudflare:** recibir es gratis e ilimitado [V], pero en Gmail probablemente pide computadora [P], y **Cloudflare rechaza el correo que falla el DMARC del banco** [V]: si la firma no llega entera tras reenviar, no llega nada. Outlook a veces apaga el reenvío solo [V]. Zaldo (tica) usa un complemento de Gmail, un toque por correo [V]: para la persona, casi igual que «Pegar».

## Gratis, PRO y qué necesita

| Qué | Dónde | Necesita |
|---|---|---|
| «Pegar» mensaje del banco | Gratis | Nada; 15 muestras de 5 bancos |
| Abrir un XML de Hacienda | Gratis | Nada; ~5 pasos en iPhone [P] |
| «Subí tu estado de cuenta» | **Decidís vos** | Servidor, proveedor de visión, cambio de spec |
| Comprobante en «Ya pagué» | PRO | Igual |
| Foto de tiquete o SINPE | PRO | Igual, y la fase 3 de Tu plata |
| Reenvío de correos | PRO | Servidor y dominio; solo si pasa la prueba |
| Apple Pay como Spent | — | App en la App Store (US$99/año) |
| API Gmail completa, IMAP, FinanceKit | Nunca | — |

**El estado de cuenta no calza en la regla de 6e9 C** («PRO nunca toca el plan»): leer saldo y tasa cambia el plan. Si es PRO, rompe la regla; si es gratis, lo gratis necesita servidor y cuenta.

## Costos

- **Visión** (precios de lista [V]; el veredicto rehízo las cuentas): Haiku 4.5 ~US$0,0027 por foto; Sonnet 5.5 ~US$0,007–0,012. 1.000 personas × 30 fotos al mes ≈ **US$80** con Haiku; US$3.000 con Document AI; ~US$300 con Textract o Azure [P].
- **Estado de cuenta mensual:** menos de US$0,01 por persona.
- **Correo:** Cloudflare, recibir gratis; Workers, US$5/mes mínimo [V]; más dominio y almacenamiento (sin calcular).
- **Referencia:** Zaldo cobra US$4,99/mes o US$35,88/año [V].
- **Personas:** 30 comprobantes; 5 con solo iPhone (reenvío); 5 para «Esto leí. ¿Está bien?». **Abogado** por la Ley 8968 (imágenes a un proveedor fuera del país): sin cifra.

## Riesgos

1. **Número mal leído que parece bien** (el pago de contado como saldo) cambia el plan. Siempre confirmar; preguntar aparte si cambia mucho; moneda explícita.
2. **Promesa.** Foto y correo pasan abiertos por servidor y proveedor: rompe «nadie más que vos lo puede leer»; cabe en «no usamos tu información para mercadeo ni ventas» si se dice en el momento. **Refutada** la frase «no los leemos»: revisar remitente y códigos es leer.
3. **Retención.** Anthropic: hasta 2 años lo marcado; no entrena sin permiso [V]. «No retiene por defecto»: [N], la política comercial no abrió; leerla o pedir retención cero. Azure borra a las 24 h [V]. AWS usa el contenido salvo exclusión [V].
4. **HEIC:** Claude no lo acepta [V]; si Safari lo convierte al elegir la foto, [N]. Si no, lo de fotos falla en iPhone. **Probarlo primero.**
5. **PDF con contraseña** [N]; **códigos de seguridad** que un filtro reenviaría [P]; **correos falsos** «del banco».
6. **Zaldo usa el píxel de Meta** [V]. Es diferencia real solo si Homecoming no usa ninguno, tampoco en la página de PRO.
7. **Lectores por banco:** cambian sin avisar. Trabajo para siempre.

## Lo que tenés que decidir

1. ¿Cambiamos el «Nunca: OCR en la nube» de 6e9 B para PRO? Si no, solo queda «Pegar».
2. Estado de cuenta: ¿gratis con cuenta o PRO? Las dos tocan la regla de 6e9 C.
3. ¿Sumamos a la beta las **muestras** (10 estados, 20 capturas, 10 tiquetes, correos de 5 bancos, tapados) y **4 preguntas** (¿computadora?, ¿Gmail, Hotmail o iCloud?, ¿Apple Pay?, ¿mandarías la foto del estado de cuenta?)?
4. **15 min en tu iPhone:** ¿la foto llega HEIC o JPEG?, reenvío de Gmail desde Safari «versión de escritorio», qué abre el QR de un tiquete, ¿tu estado de cuenta trae contraseña?
5. **Frases:** «Para leer el comprobante, la foto sí sale de tu teléfono. La leemos, te devolvemos el monto y la borramos.» Correo: «Una máquina nuestra revisa quién lo manda y si trae códigos, y lo cierra con la llave de tu teléfono. Nadie lo guarda abierto ni lo usa para mercadeo.»
6. ¿Probamos el reenvío con 5 personas o lo dejamos fuera?
7. ¿Intereses del estado de cuenta en «Ya pagué» como «aproximado»?

## Fuentes clave

- **Vendedores, abiertas (sesgo comercial):** Anthropic, Google Document AI, Cloudflare (docs en GitHub), Microsoft Learn, AWS, Apple (FinanceKit).
- **Primarias ticas:** Anexos y XSD 4.4 de Hacienda (copia en npm, no del sitio oficial); presentación 4.4 de Hacienda y folleto BAC v9 (copias bajadas; hoy no reabrieron); Banco Popular.
- **Otras:** código y política de Zaldo en GitHub (publicidad y legal propio); Presupuesto Familiar (código abierto tico); MDPBench (académico; documentos, no recibos); foros oficiales de Microsoft; Wikipedia.
- **No abrieron, no deciden nada:** todo Google, precios de AWS, Azure, OpenAI y Gemini, support.apple.com, FTC.

Nada de esto es una prueba con comprobantes ticos.

## Cómo llegué aquí

- **Supuse** que decide: si funciona en iPhone sin computadora, cuánto cuesta y si cabe en la promesa.
- **Pesé más** el veredicto y lo abierto. B aguanta mejor (el estado de cuenta, con «aproximado»); el camino principal de A (reenvío) choca con el iPhone.
- **Dudas:** lo de Google quedó sin abrir, y decide si el reenvío sirve en iPhone. La retención normal de Anthropic no quedó clara. Los costos son cuentas, no facturas.
- **Sesgos:** soy Claude y solo se abrieron los precios de Anthropic: la comparación se carga hacia Claude. Lo que vale es «el que pase la prueba de 30». Además prefiero cambiar poco, y eso me empuja a «Pegar».
