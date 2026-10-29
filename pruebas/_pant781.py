"""Cerrar «tocando afuera» desde las pruebas (v7.81, spec 6v.2 d).

Una pantalla completa (la hoja con la clase `full`, las 15 de `PANT`) no tiene afuera: #shade queda tapado.
Se cierra con «‹ Atrás» (#fullBar button). Una hoja de las que no están en PANT se sigue cerrando tocando #shade.
Con una pregunta abierta (#confirm.open, por ejemplo «¿Salir sin guardar?») el fondo sube sobre todo (body.asking .shade) y el botón de la franja
queda tapado: ahí se toca #shade, que responde «no», como antes.
Una sola función para todas las pruebas viejas que cerraban con pg.click('#shade', ...).
"""

HOJA_PANTALLA = """()=>{const s=document.getElementById('sheet'),c=document.getElementById('confirm');
  return !!s&&s.classList.contains('open')&&s.classList.contains('full')&&!(c&&c.classList.contains('open'))}"""


async def toca_afuera(pg, **kw):
    # v7.81 · spec 6v.2 d: una pantalla completa no tiene afuera; se cierra con «‹ Atrás»
    if await pg.evaluate(HOJA_PANTALLA):
        await pg.click('#fullBar button')
    else:
        await pg.click('#shade', **kw)
