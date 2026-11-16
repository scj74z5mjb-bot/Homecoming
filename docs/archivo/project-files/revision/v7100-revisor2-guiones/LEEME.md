# Guiones del revisor 2 de la v7.100 (4 nov 2026)
Se corren desde cualquier carpeta con `CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python3 mN_....py`.
`rv.py` importa los ayudantes de `pruebas/v7100/_v7100.py` desde `/tmp/claude-0/w7100/pruebas` (cambiar `W7` si la rama está en otro lado). APP=carpeta prueba otra versión.
- m1_matriz.py: recorrido de cada pestaña (y el del PRO tras el de Tu plata) a 320×568, 375×667, 390×844, 440×956, día/noche, ES/EN. COMBO=320_dark_en, MOV=no-preference.
- m2_interrupciones.py: pestaña, girar, recargar, hoja, atrás y Ajustes a medias (SOLO=e03_recargar).
- m3_pro_vida.py: primera vez, otra pestaña, recargar, segunda vez, apagar/prender, saltar, «Ver el recorrido otra vez», Comida en 0, nombres. m3b_hoy_pendiente.py: hallazgo 1.
- m4_pegar.py: sin HC_PEGAR no hay camino a pegar; con HC_PEGAR=true 4 pasos.
- m5_bienvenida_noche.py y m5b_aparece.py: bienvenida de noche con dibujos lentos o rotos.
- m6_progreso_variantes.py, m7_bordes.py: Progreso sin deudas/pagos/básico; saltar en el último paso.
