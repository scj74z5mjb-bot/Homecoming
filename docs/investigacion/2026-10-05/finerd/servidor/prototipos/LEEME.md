# Prototipos del frente del servidor (6 oct 2026)

Código que corrieron los agentes de S1–S5 y sus escépticos para probar lo que dicen los informes. **No es código de la app**: no se publica ni se usa en `app/`. Las dependencias (`node_modules`) y los textos de terceros bajados no se guardan aquí.

| Carpeta | Qué prueba | Cómo se corre |
|---|---|---|
| `S1/` | Buzón sellado: el servidor cierra el aviso con la llave pública del teléfono (P-256, HKDF, AES-GCM) y el navegador lo abre; llave equivocada y byte cambiado no abren | `node prueba-node.mjs` (34 casos) y `python prueba-chromium.py` (27 casos; `CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome`); `correr.sh` y `mutantes.sh` |
| `S1-esceptico/` | Ataques al buzón: 20 depósitos a la vez pasan el tope, carrera al cambiar el código | `node ataque.mjs` |
| `S2/` | Buzón y filtro de códigos de seguridad del atajo de iPhone | `node proto/test.mjs`; `python proto/navegador.py` |
| `S3/` | Correo reenviado: buzón, sobre, lector por banco, DKIM, Worker de correo | `cd proto && npm install && node test-buzon.mjs` (y `test-sobre`, `test-lector`, `dkim-test`) |
| `S3-esceptico/` | Pies de correo que el filtro de códigos bota por error; enlaces de confirmación | `node ataque.mjs` |
| `S4/` | Aviso push cifrado por el teléfono (RFC 8291) y descifrado con `http_ece` | `npm install && node prueba-node.mjs`; `python prueba-navegador.py` |
| `S4-esceptico/` | Clase A del aviso y tamaños | `node claseA.mjs`, `node rs.mjs` |
| `S5/`, `S5-esceptico/` | Modelo de costo de Netlify | `python costos.py` |
| `revisor-sintesis/` | Costo con 30 versiones al mes; cruce del sellado con llave ajena | `python c30.py`, `node cruce.mjs` (usa `../S1/sellado.mjs`) |

Las rutas dentro de algunos scripts apuntan al scratchpad de la sesión donde se corrieron; para correrlos de nuevo, ajustá esas rutas. Todo probado en Node 22 y Chromium 141; nada en Safari, iPhone ni Netlify real.
