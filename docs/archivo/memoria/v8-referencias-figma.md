---
name: v8-referencias-figma
description: Referencias de Figma del rediseño v8 (11 nov 2026): cuáles abren, cómo se abrió Cushion, qué dice la guía de Apple sobre el vidrio
metadata:
  type: reference
  modified: 2026-11-12T00:45:29.083Z
---

- Capturas guardadas en `/mnt/project-files/diseno/v8-direccion-11nov/referencias/` (cushion, ibank, ai-finance).
- Abren con la cuenta de Figma conectada: Financy Qdctl1fcMOh6JCJeGnWa23 (4 pantallas), Financial Dashboard oGbu6U7iIEg2r4jxHr21eM (escritorio), PhonePe Dcc6PRT7SKEu2HvGeoLVAF (1 pantalla), iBank LQ3f6xUQlcmdYnCAXtwqWL (89 pantallas, vistas todas), «AI Powered Finance App» JabKoV7ZOcCMXsSjc4fRMV (6 pantallas; lavanda con chispas, lo que Wil llama AI-esque).
- Cushion RzvRw6UcCqFcSQuYCjrAnF («mi sueño», Wil 11 nov 23:01Z): la conexión de Figma la niega («no edit access»), pero abre como visitante en Chromium con Playwright (script `referencias/cushion/filas.js`: zoom con Ctrl+rueda y arrastre). El demo trae unas 35 de 120+ pantallas. ui8.net responde 403 (Cloudflare). Es un kit pagado: sirve de inspiración, no se copian sus mascotas.
- Cushion = resplandor azul que se funde en blanco, una cifra gigante con rótulo pequeño, mascotas, hojas de un solo propósito, barra de pestañas en píldora de vidrio, emojis 3D como iconos.
- Apple, HIG «Materials» (leída entera el 11 nov, https://developer.apple.com/design/human-interface-guidelines/materials.md): Liquid Glass es para controles y navegación; «Don't use Liquid Glass in the content layer»; «Use Liquid Glass effects sparingly». En la capa de contenido permite materiales estándar. El Liquid Glass real es de apps nativas; en la PWA solo se imita con `backdrop-filter` (no comprobado en iPhone).
- Fuentes con ₡ (U+20A1) y cifras tabulares: Plus Jakarta Sans, Bricolage Grotesque. SIN ₡: Figtree, Instrument Sans, Onest.

Ver [[v8-rediseno-direccion]].
