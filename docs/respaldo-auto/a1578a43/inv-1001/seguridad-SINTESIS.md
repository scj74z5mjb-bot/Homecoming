# Protección de datos al nivel de las grandes fintech: síntesis

2026-09-28 · Para Wilmer · Junta los informes A (técnico) y B (ley y confianza) con el veredicto del escéptico; donde refuta, manda el veredicto. **[V]** verificado · **[P]** plausible · **[NV]** no se pudo verificar. No es asesoría legal.

## En corto

1. Las fintech no cayeron por el cifrado. Cayeron por gente, accesos, registros y promesas exageradas [V].
2. Lo que más protege cuesta US$0: doble factor fuerte en tus cuentas y cero scripts de afuera.
3. PRO: el servidor guarda tus números **cerrados**, con una llave que vive en los teléfonos. Nosotros no la tenemos.
4. Lo difícil es **recuperar** si alguien pierde todo. Se prueba con 5 personas antes de construir.
5. Antes del código de servidor: 2 horas con un abogado. La ley tica no se pudo leer en fuente primaria.

## Qué recomendamos y por qué

**1. Primero lo aburrido.** LastPass cayó por la computadora personal de un ingeniero. Monzo dejó ~480.000 PINs en registros. Robinhood y Coinbase, por soporte engañado o sobornado. Equifax, por un parche sin poner [V]. Quien entra a tu GitHub o Netlify publica el código que llega a los teléfonos.

**2. Números cerrados en el servidor (punta a punta).**
- El 13/9/2026 salieron salarios de un buró tico en la dark web; el MICITT confirmó parte de la muestra [V]. Hay desconfianza.
- Si roban el servidor o alguien de soporte se vende, lo que sale es ilegible.
- El servidor es una **copia**: si alguien pierde todo, queda igual que hoy sin PRO. No peor (inferencia nuestra).

**El veredicto corrigió dos cosas.** «Protege más y cuesta menos» es falso: Apple, Actual y WhatsApp lo ofrecen **como opción apagada**, porque la gente pierde la clave [V, parcial]. Y tu promesa («no usamos tu información para mercadeo ni ventas») **no lo exige**: es una promesa más fuerte y más cara. Por eso es D1.

**3. Recuperar sin segunda contraseña.** El día a día sin claves. Para rescatar: otro teléfono tuyo o de tu pareja, o una clave de rescate que se muestra **una sola vez**. Face ID (passkey) solo si funciona en iPhone instalada: WebKit la anunció y MDN la marca como no soportada [V].

**4. Comprobantes, en el teléfono.** Leerlos en un servidor rompe la promesa. «Pegar» y Live Text no lo necesitan (ya en 6e9).

**5. Promesa corregida.** El texto de B («Lo que sí vemos: tu correo… Nada más») no sirve: el servidor también ve IP, cuándo sincronizás y cuántos hay en el hogar [V]. Borrador:
> **Tus números son tuyos.** No vendemos ni alquilamos tus datos. No hay anuncios ni rastreadores.
> **Sin PRO, todo se queda en este teléfono.** Con PRO, tus números se guardan cerrados con una llave que solo tienen tus teléfonos. Nosotros no tenemos esa llave.
> **Para que funcione vemos:** tu correo, cuándo sincronizás, desde qué conexión (se borra en pocos días), si pagaste PRO y cuántos son en tu hogar.

Nunca «nivel bancario» ni «100 % seguro»: la CFPB multó a Dwolla por prometer de más [V].

## Gratis y PRO

- **Gratis:** todo lo de hoy, respaldo en archivo, cero rastreadores, pedirle a iOS que no borre los datos (`persist()`).
- **PRO:** respaldo automático cifrado, varios teléfonos, pareja. Con cuenta, «Borrar mi cuenta» en la app es obligatorio.
- **Choque:** la regla de 6e9 C dice que PRO nunca toca el respaldo, y perder el teléfono es hoy el riesgo más grande (D3).

## Ya, con servidor, con app nativa

- **Ya, sin servidor:** doble factor con passkey o llave física en GitHub, Netlify, correo y dominio; `persist()` (hoy no se llama [V]); `security.txt`; plan de incidentes de una página; probar en tu iPhone.
- **Con servidor:** cuentas, respaldo, varios teléfonos, pareja, avisos push (solo instalada, iOS 16.4+, **sin montos** [V]).
- **Solo app nativa:** Apple Pay y las reglas de App Store (compra de Apple, «persona jurídica»). La protección no la necesita.

**Ojo técnico (veredicto):**
- PRO exige **instalar** la app: en Safari, los datos se borran tras 7 días sin abrirla [V].
- La invitación por **enlace de WhatsApp no sirve en iPhone**: abre Safari, que guarda aparte de la app instalada [P fuerte]. Mejor un código corto que se pega en la app.
- **ECDH P-256, no X25519**, que exige iOS 17 [V].
- **Sin bibliotecas:** `libsodium` ~424 KB, `age` ~146 KB [V, medido]; lo necesario ya viene en Safari.
- Sincronizar por registro pide una **fecha de cambio** que hoy no existe [V]: toca el spec §2.
- La CSP pide **recalcular un hash en cada versión** [V].

## Costos

- Cloudflare: **US$5/mes** [V]. Supabase Pro, con cuentas hechas: **US$25/mes** [V].
- Correo para mandar códigos: **otro proveedor**; el de Supabase «no es para producción» [V]. Costo [NV].
- Abogado ~2 h: sin cifra [NV]. SOC 2: **no ahora** (US$25.000–60.000, cifras de quien lo vende [P]).
- Multas Ley 8968: 5 a 30 salarios base, ~₡2,3 a ₡13,9 millones [V el rango].

## Riesgos

1. **Llave perdida = plan perdido.** Más probable que un robo.
2. **Robo de tus cuentas:** alguien publica código que roba llaves.
3. **Inventar criptografía:** solo lo que trae el teléfono, con pruebas.
4. **Inyección de HTML:** con llaves se vuelve robo. `esc()` pasa a ser regla de seguridad.
5. **Pareja y control:** al separarse, el otro conserva versiones viejas; salir tiene que ser fácil.
6. **Ley:** si deudas y salario son «dato sensible» [NV], guardarlos sin consentimiento es falta gravísima [V]. Plazo de aviso e inscripción [NV]; no usar el canon de US$300.
7. **La promesa se rompe sola** con comprobantes en servidor, analítica, correos de PRO o cifras para cooperativas.

## Lo que tenés que decidir

- **D1.** ¿Números cerrados (recomendado) o un servidor que los pueda leer?
- **D2.** ¿Clave de rescate una vez + otro teléfono o pareja? ¿O «si perdés todo, se pierde»?
- **D3.** Respaldo automático: ¿gratis o PRO?
- **D4.** ¿Entrar con correo y código, o con passkey?
- **D5.** ¿Cloudflare (US$5, más código) o Supabase (US$25, cuentas hechas)?
- **D6.** ¿Correos de PRO? ¿Cifras para cooperativas? Cada «sí» cambia la promesa.
- **D7.** ¿CSP, con un paso más en cada versión?
- **D8.** Pareja: qué pasa al separarse. ¿Solo mayores de 18?
- **D9.** Abogado: ¿deudas y salario son dato sensible? ¿Conviene una sociedad? (Apple no la exige a una PWA [V].)
- **Hoy:** doble factor en tus cuentas y probar en tu iPhone el enlace en Safari contra la app instalada.

## Fuentes

Abiertas: precios de Cloudflare y Supabase en su GitHub (vendedores); OWASP (sin fines de lucro); MDN (neutral, se atrasa); blog de WebKit (Apple); Signal, Actual, Bitwarden (propias); guías de Apple del 8/6/2026 (juez y parte); CFPB y Wikipedia de casos (secundaria con referencias); La Nación y Delfino (las cifras de la filtración son del atacante). **No abiertas:** Ley 8968 y reglamento (bloqueadas), costos de auditoría (vendedores).

## Cómo llegué aquí

- **Supuse** que el servidor no calcula nada: el motor sigue en el teléfono.
- **Pesé más** lo que el veredicto abrió o midió y los incidentes reales.
- **Dudas:** no hay datos de cuánta gente guarda una clave de rescate; lo de Safari contra la app instalada es indirecto; el proyecto 23.097 pudo vencer en mayo de 2026 [P].
- **Sesgos:** los informes preferían punta a punta porque es elegante; el escéptico tendía a refutar. «El servidor es una copia» es inferencia mía.
