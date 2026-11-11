"""p08 · P8 (LENGUAJE 11 y 29; W8 «a»; spec propuesto 6m.9): las flechitas «›» terminan en la misma línea, ancho − 43 px (347 a 390, 277 a 320);
en «Pagos de este mes», la flechita va pegada al nombre de la deuda.

Qué mide: a 390, 360 y 320 px de ancho (alto 844), de día, cada «›» que se ve en:
  - las cuatro pestañas, Ajustes y la hoja «Más» de Ajustes;
  - las hojas «Lo que debés, deuda por deuda» (data-action=total), una deuda (la fila de la lista de Deudas, #dList .row-btn; v7.114, spec 6bq.5b 1: ya no hay carrusel), ¿Y si…?, lo básico, entradas y salidas,
    el gasto del año (yearly-view) y el camino (way).
  Fuera de una cajita: el borde derecho del «›» = ancho − 43 (±1 px). Esto incluye «¿Cómo funciona esta pantalla?», que hoy está fuera de una
  tarjeta, y las filas de «Cuánto va a cada deuda este mes», que hoy terminan en 332 (la caja que «pierde borde y relleno»).
  Dentro de una cajita (6m.2: buscada por su forma, ver _v763.py): todas las de un grupo, a la misma distancia del borde derecho de su cajita
  (±1 px), y la de más a la derecha en ancho − 43 (LENGUAJE 11: «En cada columna, todas las flechitas terminan en la misma línea … Las cajitas
  llevan la flechita a la misma distancia de su borde derecho»).
  Si el grupo va DENTRO de una tarjeta (v7.64, 6m.2 b: las dos cajitas del ahorro, en papel): el relleno de la tarjeta mete el grupo, así que lo que se exige es que su
  borde derecho caiga en ancho − 43 (la línea que comparten las flechitas de las filas) y que cada flechita quede a 23 px de ese borde, no la flechita misma en ancho − 43.
  En «Pagos de este mes» (data-action=month): cada «›» empieza a 9 px o menos de la última letra del nombre de su deuda, en el mismo renglón.
Control: en cada pantalla se encuentra al menos una flechita (si una pantalla no trae ninguna, el caso lo dice y falla por eso); en «Pagos de
este mes» hay una flechita por deuda que vence en el mes (3, con EST).

Supuestos (el plan no los fija):
  - «›» = el carácter U+203A que es lo último (sin contar espacios) de su texto, en un elemento que se ve. Se mide la caja del carácter (Range),
    no la del elemento que lo envuelve. Un «›» en medio de una frase («Compartir › Agregar a inicio») no es una flechita y no se mide.
  - Un «›» puesto con ::before/::after no se puede medir así: si aparece alguno en una fila, el caso lo anota (ok_*_flechas_medibles).
  - Tolerancia: 1 px (las medidas de la maqueta son enteras). «Pegada» = de −1 a 9 px (un espacio, con cualquiera de las dos letras).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import CAJITAS_JS, EST, RAIZ_JS, a_pestana, abrir_ajustes, abrir_hoja, cerrar_hoja, tocar, solo_este  # noqa: E402

ANCHOS = (390, 360, 320)
HOJAS = ('debes_en_total', 'una_deuda', 'y_si', 'lo_basico', 'entradas_y_salidas', 'gasto_del_anio', 'el_camino')

FLECHAS_JS = "()=>{" + CAJITAS_JS + RAIZ_JS + """const R=raiz();const gs=grupos(R);const kids=gs.flatMap((g,gi)=>[...g.children].filter(vis).map(k=>({k,gi})));
 const seudo=[];for(const e of R.querySelectorAll('*')){if(!vis(e))continue;for(const p of ['::before','::after']){const c=getComputedStyle(e,p).content;if(c&&c.includes('\\u203a'))seudo.push(n(e.textContent).slice(0,30)+' '+p)}}
 return {seudo,flechas:flechas(R).map(f=>{const kk=kids.find(x=>x.k.contains(f.el));const fila=f.el.closest('button,[role=button],a,li,.row,div')||f.el;
   return {fila:n(fila.textContent).slice(0,40),right:Math.round(f.r.right*10)/10,left:Math.round(f.r.left*10)/10,grupo:kk?kk.gi:null,
     caja_right:kk?Math.round(kk.k.getBoundingClientRect().right*10)/10:null,en_tarjeta:!!(kk&&kk.k.closest('.card'))}})}}"""

# «Pagos de este mes»: para cada «›», la última letra que va antes (en el mismo texto o en el texto anterior) y si ese texto termina con el nombre de una deuda.
PEGADA_JS = "()=>{" + CAJITAS_JS + RAIZ_JS + """const R=raiz();let nombres=[];try{nombres=S.debts.map(d=>d.name)}catch(e){}
 const textos=[];const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode())if(n(t.textContent))textos.push(t);
 return flechas(R).map(f=>{let prev=f.prev,antes=f.nodo.textContent.slice(0,f.nodo.textContent.lastIndexOf('\\u203a'));
   if(!prev){const i=textos.indexOf(f.nodo);for(let j=i-1;j>=0;j--){const s=textos[j].textContent;const k=s.replace(/\\s+$/,'').length;if(!k||!vis(textos[j].parentElement))continue;
     const q=document.createRange();q.setStart(textos[j],k-1);q.setEnd(textos[j],k);const r=q.getBoundingClientRect();prev={right:r.right,top:r.top,bottom:r.bottom};antes=s;break}}
   const a=n(antes);const nombre=nombres.find(x=>a.endsWith(n(x)))||null;
   return {antes:a.slice(-30),nombre,gap:prev?Math.round((f.r.left-prev.right)*10)/10:null,
     mismo_renglon:!!prev&&Math.min(prev.bottom,f.r.bottom)-Math.max(prev.top,f.r.top)>0.4*(f.r.bottom-f.r.top)}})}"""


def revisar(R, k, d, W):
    meta = W - 43
    R[f'info_{k}'] = d['flechas']
    R[f'ok_control_{k}_hay_flechas'] = len(d['flechas']) > 0
    R[f'ok_{k}_flechas_medibles'] = d['seudo'] == []
    if d['seudo']:
        R[f'info_{k}_flechas_en_seudoelemento'] = d['seudo']
    fuera = [f for f in d['flechas'] if f['grupo'] is None and abs(f['right'] - meta) > 1]
    R[f'ok_{k}_en_ancho_menos_43'] = fuera == []
    if fuera:
        R[f'info_{k}_no_terminan_en_{meta}'] = [[f['fila'], f['right']] for f in fuera]
    grupos = {}
    for f in d['flechas']:
        if f['grupo'] is not None:
            grupos.setdefault(f['grupo'], []).append(f)
    for gi, L in grupos.items():
        offs = [f['caja_right'] - f['right'] for f in L]
        R[f'ok_{k}_cajitas_{gi}_misma_distancia_al_borde'] = max(offs) - min(offs) <= 1
        if any(f['en_tarjeta'] for f in L):
            # v7.64 (6m.2 b, P21): las dos cajitas del ahorro van DENTRO de su tarjeta, en color papel; el relleno de la tarjeta las mete: su borde derecho cae en la línea de las
            # flechitas de las filas (ancho − 43) y la flechita, a 23 px de ese borde (6m.2). Así en esa tarjeta ninguna flechita pasa de la línea de las demás filas.
            R[f'ok_{k}_cajitas_{gi}_en_tarjeta_borde_en_{meta}_y_flecha_a_23'] = abs(max(f['caja_right'] for f in L) - meta) <= 1 and all(abs(o - 23) <= 1 for o in offs)
        else:
            R[f'ok_{k}_cajitas_{gi}_la_de_la_derecha_en_{meta}'] = abs(max(f['right'] for f in L) - meta) <= 1
        R[f'info_{k}_cajitas_{gi}'] = [[f['fila'], f['right'], f['caja_right']] for f in L]


async def caso(nueva):
    R = {}
    for W in ANCHOS:
        ctx, pg, errs = await nueva(W=W, H=844, est=EST())
        for tab in ('today', 'debts', 'savings', 'progress'):
            await a_pestana(pg, tab)
            revisar(R, f'{W}_{tab}', await pg.evaluate(FLECHAS_JS), W)
        await abrir_ajustes(pg)
        revisar(R, f'{W}_ajustes', await pg.evaluate(FLECHAS_JS), W)
        R[f'ok_control_{W}_mas_abre'] = await tocar(pg, '#view [data-action=more]')
        if R[f'ok_control_{W}_mas_abre']:
            revisar(R, f'{W}_ajustes_mas', await pg.evaluate(FLECHAS_JS), W)
        await cerrar_hoja(pg)
        for h in HOJAS:
            ok = await abrir_hoja(pg, h)
            R[f'ok_control_{W}_{h}_abre'] = ok
            if ok:
                d = await pg.evaluate(FLECHAS_JS)
                if d['flechas'] or d['seudo']:
                    revisar(R, f'{W}_hoja_{h}', d, W)
                else:
                    R[f'info_{W}_hoja_{h}_sin_flechas'] = True     # una hoja sin filas que abren algo no tiene flechitas: no cuenta
            await cerrar_hoja(pg)
        ok = await abrir_hoja(pg, 'pagos_del_mes')
        R[f'ok_control_{W}_pagos_del_mes_abre'] = ok
        L = await pg.evaluate(PEGADA_JS) if ok else []
        R[f'info_{W}_pagos_del_mes'] = L
        R[f'ok_control_{W}_pagos_del_mes_tres_flechas'] = len(L) == 3
        R[f'ok_{W}_pagos_del_mes_flecha_pegada_al_nombre'] = bool(L) and all(f['nombre'] and f['gap'] is not None and -1 <= f['gap'] <= 9 and f['mismo_renglon'] for f in L)
        R[f'errores_{W}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p08', caso)
