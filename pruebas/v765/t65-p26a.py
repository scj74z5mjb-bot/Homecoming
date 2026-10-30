"""t65-p26a · spec 6n.4 d, solo el nombre de la fila del ahorro (L32 2c; X19): en «Tu mes» (Tu plata), la fila del ahorro se llama
«Ahorro de emergencia» (mn_o_fund) en vez de «Apartá tu ahorro de emergencia». El inglés, «Emergency savings» (para ver; LENGUAJE 32).

El estado de la línea chica («Por pagar», «Pagadas {n} de {m}», «Por apartar»; 6n.4 a, b y d) entra en la v7.65.1 y lo mide t65-p26. Aquí la
línea chica del ahorro solo tiene que ser una de las dos de 6n.4 d, y el monto el de la v7.64.

Qué mide, en español y en inglés, a 320, 375 y 390 px, con la letra que esté puesta:
  - la fila del ahorro de «Tu mes» (#payOrder) empieza con el nombre nuevo; a 375 y 390 el nombre va en un renglón (el viejo iba en dos) y a 320
    en dos como mucho (X19 del borrador pedía uno a 320: medido en Chromium con Inter, la columna del nombre es angosta y va en dos; se informa);
  - la línea chica de esa fila es «Por apartar» o mn_o_fund_done (6n.4 d, v7.65.1) y el monto, «₡20,000» con «al mes».
Control: la fila del ahorro está (se ubica por su acción: baja a la tarjeta del ahorro, data-scroll=fundProg; hasta la v7.82.1, fundCard en Tu plata; v7.83 · spec 6z.1: lleva a Progreso).
Con la v7.64 falla: dice «Apartá tu ahorro de emergencia» (dos renglones a 375 y 390).
Mutante que tiene que agarrar: el nombre viejo en inglés («Set aside your emergency savings»).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, RENGLONES_JS  # noqa: E402

NOMBRE = {'es': 'Ahorro de emergencia', 'en': 'Emergency savings'}


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for W, H in ((320, 568), (375, 667), (390, 844)):
            k = f'{lang}_{W}'
            ctx, pg, errs = await nueva(W, H, est=EST(lang=lang))
            await a_pestana(pg, 'savings')
            d = await pg.evaluate(js(RENGLONES_JS + r"""
const b=document.querySelector('#payOrder [data-scroll=fundProg]');if(!b)return null;b.scrollIntoView({block:'center'});const nm=b.querySelector('.name');
const sm=nm&&nm.querySelector('small');let lab='';const tn=[...nm.childNodes].filter(x=>x.nodeType===3).map(x=>x.textContent).join('');lab=n(tn);
const sp=document.createElement('span');const node=[...nm.childNodes].find(x=>x.nodeType===3);let ren=null;if(node){const rg=document.createRange();rg.selectNodeContents(node);const tops=[];for(const q of rg.getClientRects()){if(q.width>0&&!tops.some(t=>Math.abs(t-q.top)<3))tops.push(q.top)}ren=tops.length}
return {nombre:lab,renglones:ren,chica:sm?n(sm.textContent):null,monto:n((b.querySelector('.amt')||{}).textContent||'')}"""))
            R[f'info_{k}'] = d
            R[f'ok_control_{k}_fila_del_ahorro'] = d is not None
            if d:
                sub_ok = d['chica'] in ({'es': 'Por apartar', 'en': 'To set aside'}[lang], await t(pg, 'mn_o_fund_done'))
                R[f'ok_{k}_nombre_nuevo'] = d['nombre'] == NOMBRE[lang]
                if W == 320:
                    R[f'ok_{k}_nombre_en_dos_renglones_como_mucho'] = d['renglones'] is not None and d['renglones'] <= 2
                else:
                    R[f'ok_{k}_nombre_en_un_renglon'] = d['renglones'] == 1
                R[f'ok_{k}_linea_chica_de_6n4_d'] = sub_ok
                R[f'ok_{k}_monto_igual'] = '20,000' in d['monto']
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p26a', caso)
