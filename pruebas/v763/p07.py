"""p07 · P7 (LENGUAJE 23; spec propuesto 6m.15): las barras de avance miden 18 px de alto en el camino, el ahorro de Tu plata y el álbum.

Qué mide: a 390×844 y 320×568, de día, el alto de la barra de avance (el riel) y el de su parte llena en tres lugares:
  - Tu plata, la tarjeta del ahorro de emergencia (la barra que trae el ahorro);
  - la hoja «Cuánto del camino llevás» (Progreso › data-action=way);
  - la hoja del álbum (Progreso › data-action=album).
Cada barra tiene que medir 18 px (±0,5) y su parte llena, el mismo alto que el riel. Además, si la pestaña Progreso trae una barra (P20 la pone
dentro de la fila «Cuánto del camino llevás» en la v7.64), también mide 18: hoy no hay ninguna y no cuenta.
Control: en cada lugar hay al menos una barra con su parte llena (si no, el caso no mide nada y falla por eso, no por el alto).

Supuestos (el plan no los fija):
  - «barra de avance» = un elemento .bar, [role=progressbar] o <progress> que se ve (el plan nombra .bar; los otros dos por si cambia el marcado),
    de 100 px de ancho o más; la parte llena = su primer hijo que se ve. Las barras del carrusel de Deudas (4 px) no se miden: PM13 sin decidir.
  - El alto no depende del tema: se mide de día. Se mide a 390 y a 320 porque la densidad compacta (P15) no puede achicar las barras.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, N_JS, VIS_JS, a_pestana, abrir_hoja, cerrar_hoja, solo_este  # noqa: E402

ALTO = 18

BARRAS_JS = "()=>{" + N_JS + VIS_JS + """const s=document.getElementById('sheet');const R=s&&s.classList.contains('open')?s:document.getElementById('view');
 return [...R.querySelectorAll('.bar,[role=progressbar],progress')].filter(b=>vis(b)&&b.getBoundingClientRect().width>=100).map(b=>{const r=b.getBoundingClientRect();
  const f=[...b.children].find(vis);const fr=f?f.getBoundingClientRect():null;const c=b.closest('.card')||b.parentElement;
  return {alto:Math.round(r.height*10)/10,ancho:Math.round(r.width),lleno:fr?Math.round(fr.height*10)/10:null,donde:n((c||{}).textContent).slice(0,40)}})}"""


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568)):
        # v7.113 · spec 6bl.2: el camino va hacia abajo; con el pago de EST (₡10,000 de capital de ₡1,360,000, 0.7 %) dice 0 % y su parte llena mide 0, así que la
        # prueba no mediría nada. Aquí el pago es de ₡60,000 (₡55,000 de capital, 3.9 % → 3 %); lo que se comprueba (18 px, parte llena del mismo alto) no cambia
        est = EST()
        est['payments'] = [dict(est['payments'][0], total=60000, interest=5000)]
        ctx, pg, errs = await nueva(W=W, H=H, est=est)
        lugares = {}
        await a_pestana(pg, 'progress')   # v7.82 · spec 6w.7: la barra del ahorro está en Progreso
        lugares['ahorro'] = await pg.evaluate(BARRAS_JS)
        await a_pestana(pg, 'progress')
        R[f'info_{W}_progreso_pestana'] = await pg.evaluate(BARRAS_JS)
        R[f'ok_control_{W}_hoja_camino_abre'] = await abrir_hoja(pg, 'el_camino')
        lugares['camino'] = await pg.evaluate(BARRAS_JS) if R[f'ok_control_{W}_hoja_camino_abre'] else []
        await cerrar_hoja(pg)
        R[f'ok_control_{W}_hoja_album_abre'] = await abrir_hoja(pg, 'el_album')
        lugares['album'] = await pg.evaluate(BARRAS_JS) if R[f'ok_control_{W}_hoja_album_abre'] else []
        for k, L in lugares.items():
            R[f'info_{W}_{k}'] = L
            R[f'ok_control_{W}_{k}_hay_barra'] = bool(L) and all(b['lleno'] is not None for b in L)
            R[f'ok_{W}_{k}_18_px'] = bool(L) and all(abs(b['alto'] - ALTO) <= 0.5 for b in L)
            R[f'ok_{W}_{k}_lleno_del_mismo_alto'] = bool(L) and all(b['lleno'] is not None and abs(b['lleno'] - b['alto']) <= 0.5 for b in L)
        pp = R[f'info_{W}_progreso_pestana']
        R[f'ok_{W}_progreso_si_hay_barra_18_px'] = all(abs(b['alto'] - ALTO) <= 0.5 for b in pp)
        R[f'errores_{W}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p07', caso)
