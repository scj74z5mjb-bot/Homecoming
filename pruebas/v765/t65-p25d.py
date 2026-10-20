"""t65-p25d · spec 6n.9 d (65-Q7; anexo A, «Además se quitan dos líneas»): la hoja de una deuda ya no dice «Hoy todavía debés {balance}.»
(dh_left) ni lleva el rótulo de arriba «Tu deuda» (dv_eb). El saldo sigue en «Sus datos» (dv_balance).

Qué mide, en español y en inglés:
  - Deudas › tocar una deuda con saldo abre su hoja: no está el texto de dh_left ni el rótulo dv_eb («Tu deuda» / «Your debt») encima del nombre;
    «Sus datos» sigue con «Saldo» y el monto;
  - con una deuda en ₡0 la hoja sigue diciendo «Esta deuda ya está en cero.» (dh_zero);
  - en el diccionario ya no están dh_left ni dv_eb (6n.1 b: la clave que no se usa se borra, en los dos idiomas).
Control: la hoja abre con el nombre de la deuda como título.
Con la v7.64 falla: están los dos.
Mutante que tiene que agarrar: dh_left vacío («») en vez de quitar la línea (queda un párrafo vacío).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, diccionario, esperar, t, cerrar_hoja  # noqa: E402

VIEJO = {'es': ('Hoy todavía debés', 'Tu deuda'), 'en': ('You still owe', 'Your debt')}
HOJA_JS = """()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const h=s.querySelector('h3');
  const eb=[...s.querySelectorAll('.eyebrow')].map(e=>e.textContent.trim());const P=[...s.querySelectorAll('p')];
  return {titulo:h?h.textContent:null,eyebrows:eb,texto:s.innerText.replace(/[\\u00a0\\u202f]/g,' '),vacios:P.filter(p=>!p.textContent.trim()&&!p.children.length&&!p.id).length,
    antes_del_titulo:h?[...s.querySelectorAll('.eyebrow')].filter(e=>e.compareDocumentPosition(h)&Node.DOCUMENT_POSITION_FOLLOWING).map(e=>e.textContent.trim()):[]}}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        est = EST(lang=lang)
        est['debts'][2]['balance'] = 0
        ctx, pg, errs = await nueva(390, 844, est=est)
        d = await diccionario(pg)
        R[f'ok_{lang}_sin_claves_dh_left_dv_eb'] = bool(d) and 'dh_left' not in d[lang] and 'dv_eb' not in d[lang]
        await a_pestana(pg, 'debts')
        await pg.evaluate("()=>{try{S.tips.debts=true}catch(e){}}")
        for i, (did, nombre) in enumerate((('a', 'Tarjeta BAC'), ('c', 'Visa'))):
            await cerrar_hoja(pg)
            await pg.evaluate("(i)=>shHist(i)", did); await esperar(pg, 650)
            h = await pg.evaluate(HOJA_JS)
            k = f'{lang}_{did}'
            R[f'info_{k}'] = h and {x: h[x] for x in ('titulo', 'eyebrows', 'antes_del_titulo', 'vacios')}
            R[f'ok_control_{k}_hoja_abre'] = bool(h) and h['titulo'] == nombre
            if h:
                R[f'ok_{k}_sin_dh_left'] = VIEJO[lang][0] not in h['texto']
                R[f'ok_{k}_sin_rotulo_tu_deuda_arriba'] = VIEJO[lang][1] not in h['antes_del_titulo']
                R[f'ok_{k}_sin_parrafo_vacio'] = h['vacios'] == 0
                if did == 'a':
                    R[f'ok_{k}_saldo_en_sus_datos'] = (await t(pg, 'dv_balance')) in h['texto'] and '₡310,000' in h['texto']
                else:
                    R[f'ok_{k}_dice_en_cero'] = (await t(pg, 'dh_zero')) in h['texto']
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p25d', caso)
