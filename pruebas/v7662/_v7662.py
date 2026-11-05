"""_v7662.py · lo que comparten las pruebas de la v7.66.2 (spec «6r, v7.66.2»). No es una prueba.

Se apoya en v766/_v766.py (y por ahí en v765 y v764): Playwright, reloj fijo, un JSON por caso, claves «ok_*» que deben ser verdaderas,
«ok_control_*» que demuestran que el caso mide algo, «info_*» que solo se leen, «errores*» vacíos, assert al final.

Ojo (regla 12): estas pruebas las escribió el mismo que construye la v7.66.2. Para que puedan fallar de verdad, cada una se vio fallar con la
v7.66.1 (19f379c) antes del arreglo, y lo esperado sale del spec 6r, no del código de la app.
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import *  # noqa: E402,F401,F403
from _v766 import correr_casos, solo_este, APP  # noqa: E402,F401
from _comun import FUENTE  # noqa: E402


def carpeta_app():
    """La carpeta de la app que se prueba (la misma que usa _comun: argumento, APP= o ../app)."""
    return FUENTE if os.path.isdir(FUENTE) else os.path.join(RAIZ, 'app')


def mapa_webp(ruta):
    """El mapa WEBP de index.html, sin imprimir la línea."""
    with open(ruta, encoding='utf-8') as f:
        for linea in f:
            if linea.startswith('const WEBP='):
                return json.loads(linea.rstrip('\n')[len('const WEBP='):-1])
    return None


# ---------------------------------------------------------------- 6r.4 · las cajitas de una hoja o de una tarjeta (k4 a k15)
# Lo que se mide de cada .cajita visible dentro de `root`: rótulo, número, línea chica, color (celeste = --accent-soft, papel = --ink con borde
# --hair, blanca = --card), si es botón o tiene «›», si entra en la pantalla y si el número o el rótulo se cortan. Las cajitas de una misma fila
# (mismo padre y mismo borde de arriba) deben tener el número a la misma altura (6r.4, «La forma»).
CAJ_JS = r"""(sel)=>{const root=typeof sel==='string'?document.querySelector(sel):sel;if(!root)return null;
 const n=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
 const tok=v=>{const d=document.createElement('div');d.style.backgroundColor='var('+v+')';document.body.appendChild(d);const c=getComputedStyle(d).backgroundColor;d.remove();return c};
 const T={celeste:tok('--accent-soft'),papel:tok('--ink'),blanca:tok('--card'),hair:(()=>{const d=document.createElement('div');d.style.borderTop='1px solid var(--hair)';document.body.appendChild(d);const c=getComputedStyle(d).borderTopColor;d.remove();return c})()};
 const caj=[...root.querySelectorAll('.cajita')].filter(vis).map(c=>{const r=c.getBoundingClientRect(),q=getComputedStyle(c),e=c.querySelector('.eyebrow'),u=c.querySelector('.num'),s=c.querySelector('.sub');
   const color=Object.keys(T).find(k=>k!=='hair'&&T[k]===q.backgroundColor)||q.backgroundColor;
   return {rot:e?n(e.textContent):'',num:u?n(u.textContent):'',sub:s?n(s.textContent):'',rect:[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10),color,
     borde_hair:parseFloat(q.borderTopWidth)>0&&q.borderTopStyle!=='none'&&q.borderTopColor===T.hair,boton:c.tagName==='BUTTON'||!!c.closest('button'),chev:!!c.querySelector('.chev'),
     num_top:u?Math.round(u.getBoundingClientRect().top*10)/10:null,num_cortado:u?u.scrollWidth>u.clientWidth+1:false,rot_cortado:e?e.scrollWidth>e.clientWidth+1:false,
     dentro:r.left>=-.5&&r.right<=innerWidth+.5,padre:c.parentElement.id||String(c.parentElement.className),es_cajita:c.classList.contains('cajita')}});
 const filas=[];caj.forEach((c,i)=>{const f=filas.find(f=>f.padre===c.padre&&Math.abs(f.top-c.rect[1])<2);if(f)f.i.push(i);else filas.push({padre:c.padre,top:c.rect[1],i:[i]})});
 const desalineadas=filas.filter(f=>f.i.length>1).filter(f=>{const T2=f.i.map(i=>caj[i].num_top).filter(x=>x!=null);return T2.length>1&&Math.max(...T2)-Math.min(...T2)>1.5}).map(f=>f.i.map(i=>caj[i].rot));
 const columnas=filas.map(f=>f.i.length);
 return {caj,columnas,desalineadas,vw:innerWidth,desborda:document.documentElement.scrollWidth>innerWidth+.5,texto:n(root.innerText)}}"""


async def medir_cajitas(pg, sel):
    return await pg.evaluate(CAJ_JS, sel)


def revisar_cajitas(R, k, m, color, esperado, columnas=None):
    """Pone en R las claves ok_ de una medida: las cajitas que se esperan (lista de (rótulo, número, línea chica o None) en orden), del color
    pedido, que no abren nada (sin «›»), dentro de la pantalla, sin cortarse, alineadas por fila y sin desborde de la página."""
    if not m:
        R[f'ok_{k}_hay_raiz'] = False
        return
    vistas = [(c['rot'], c['num'], c['sub']) for c in m['caj']]
    R[f'info_{k}'] = {'cajitas': vistas, 'columnas': m['columnas'], 'colores': [c['color'] for c in m['caj']], 'vw': m['vw']}
    bien = len(vistas) == len(esperado) and all(v[0].lower() == e[0].lower() and v[1] == e[1] and (e[2] is None or v[2] == e[2]) for v, e in zip(vistas, esperado))
    R[f'ok_{k}_cajitas_{"_".join(e[0].split()[0].lower() for e in esperado) or "ninguna"}'] = bien
    if not bien:
        R[f'info_{k}_esperado'] = esperado
    if esperado:
        R[f'ok_{k}_color_{color}'] = all(c['color'] == color for c in m['caj']) and (color != 'papel' or all(c['borde_hair'] for c in m['caj']))
        R[f'ok_{k}_sin_flechita_ni_boton'] = not any(c['chev'] or c['boton'] for c in m['caj'])
        R[f'ok_{k}_dentro_de_la_pantalla'] = all(c['dentro'] for c in m['caj']) and not m['desborda']
        R[f'ok_{k}_nada_cortado'] = not any(c['num_cortado'] or c['rot_cortado'] for c in m['caj'])
        R[f'ok_{k}_numeros_alineados_por_fila'] = not m['desalineadas']
        if m['desalineadas']:
            R[f'info_{k}_desalineadas'] = m['desalineadas']
        if columnas is not None:
            R[f'ok_{k}_filas_{"x".join(map(str, columnas))}'] = m['columnas'] == columnas


async def control_alineado(pg, sel):
    """Control: si al rótulo de la primera cajita se le agregan 14 px arriba, la medida ve la fila desalineada (así «alineadas» mide algo)."""
    await pg.evaluate("(s)=>{const r=document.querySelector(s);const e=r&&r.querySelector('.cajita .eyebrow');if(e){e.dataset.k='1';e.style.marginTop='14px'}}", sel)
    m = await medir_cajitas(pg, sel)
    await pg.evaluate("(s)=>{const r=document.querySelector(s);const e=r&&r.querySelector('.cajita .eyebrow[data-k]');if(e){e.style.marginTop='';delete e.dataset.k}}", sel)
    return bool(m and m['desalineadas'])


# ---------------------------------------------------------------- v7.101 · spec 6ba.9 1: las filas que reemplazan a las cajitas celestes (Siguiente paso, Cuánto del camino,
# Sus datos del gasto del año, Lo que te llega, Sus datos de una deuda). Cada fila es `.runway` (rótulo a la izquierda con su línea chica `.mx-sub` debajo, número
# en <strong> a la derecha) con una raya fina `--hair` abajo (y arriba la primera); sin caja ni color de fondo; una debajo de otra, a todo el ancho de la hoja.
FIL_JS = r"""(sel)=>{const root=typeof sel==='string'?document.querySelector(sel):sel;if(!root)return null;
 const n=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
 const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
 const hair=(()=>{const d=document.createElement('div');d.style.borderTop='1px solid var(--hair)';document.body.appendChild(d);const c=getComputedStyle(d).borderTopColor;d.remove();return c})();
 const filas=[...root.querySelectorAll('.runway')].filter(vis).map(f=>{const r=f.getBoundingClientRect(),q=getComputedStyle(f),sp=f.firstElementChild,st=f.querySelector('strong'),sb=f.querySelector('.mx-sub');
   const cl=sp.cloneNode(true);cl.querySelectorAll('.mx-sub').forEach(x=>x.remove());const sr=st.getBoundingClientRect();
   return {rot:n(cl.textContent),sub:sb?n(sb.textContent):'',num:n(st.textContent),rect:[r.left,r.top,r.right,r.bottom].map(x=>Math.round(x*10)/10),
     num_der:Math.round(sr.right*10)/10,num_cortado:st.scrollWidth>st.clientWidth+1,rot_cortado:sp.scrollWidth>sp.clientWidth+1,
     raya_abajo:parseFloat(q.borderBottomWidth)>0&&q.borderBottomStyle!=='none'&&q.borderBottomColor===hair,raya_arriba:parseFloat(q.borderTopWidth)>0&&q.borderTopStyle!=='none'&&q.borderTopColor===hair,
     fondo:q.backgroundColor,boton:f.tagName==='BUTTON'||!!f.closest('button'),chev:!!f.querySelector('.chev'),dentro:r.left>=-.5&&r.right<=innerWidth+.5&&sr.right<=innerWidth+.5}});
 const en_columna=filas.every((f,i)=>i===0||f.rect[1]>=filas[i-1].rect[3]-1.5);
 const num_der=filas.map(f=>f.num_der);const alineados=!filas.length||Math.max(...num_der)-Math.min(...num_der)<=1.5;
 const ancho=filas.length?filas.map(f=>f.rect[2]-f.rect[0]):[];
 return {filas,en_columna,alineados,mismo_ancho:!ancho.length||Math.max(...ancho)-Math.min(...ancho)<=1.5,vw:innerWidth,desborda:document.documentElement.scrollWidth>innerWidth+.5,texto:n(root.innerText)}}"""


async def medir_filas(pg, sel):
    return await pg.evaluate(FIL_JS, sel)


def revisar_filas(R, k, m, esperado, raya_final=True):
    """Pone en R las claves ok_ de una medida de filas: las que se esperan (lista de (rótulo, número, línea chica o None) en orden), sin caja ni color de fondo,
    con raya fina abajo (arriba la primera; la última sin raya abajo si raya_final es False: cuando es lo último de la hoja, 6ba.9 1), una debajo de otra, que no abren
    nada (sin «›»), dentro de la pantalla, sin cortarse, con los números en la misma columna a la derecha y sin desborde de la página."""
    if not m:
        R[f'ok_{k}_hay_raiz'] = False
        return
    vistas = [(f['rot'], f['num'], f['sub']) for f in m['filas']]
    R[f'info_{k}'] = {'filas': vistas, 'vw': m['vw']}
    bien = len(vistas) == len(esperado) and all(v[0].lower() == e[0].lower() and v[1] == e[1] and (e[2] is None or v[2] == e[2]) for v, e in zip(vistas, esperado))
    R[f'ok_{k}_filas_{"_".join(e[0].split()[0].lower() for e in esperado) or "ninguna"}'] = bien
    if not bien:
        R[f'info_{k}_esperado'] = esperado
    if esperado:
        fs = m['filas']
        R[f'ok_{k}_una_debajo_de_otra'] = m['en_columna']
        R[f'ok_{k}_sin_caja_ni_fondo'] = all(f['fondo'] in ('rgba(0, 0, 0, 0)', 'transparent') for f in fs)
        R[f'ok_{k}_rayas'] = fs[0]['raya_arriba'] and all(f['raya_abajo'] for f in fs[:-1]) and (fs[-1]['raya_abajo'] == bool(raya_final))
        R[f'ok_{k}_sin_flechita_ni_boton'] = not any(f['chev'] or f['boton'] for f in fs)
        R[f'ok_{k}_dentro_de_la_pantalla'] = all(f['dentro'] for f in fs) and not m['desborda']
        R[f'ok_{k}_nada_cortado'] = not any(f['num_cortado'] or f['rot_cortado'] for f in fs)
        R[f'ok_{k}_numeros_en_la_misma_columna'] = m['alineados']
        R[f'ok_{k}_mismo_ancho'] = m['mismo_ancho']


async def control_filas(pg, sel):
    """Control: si a un número se le corre el borde derecho 14 px, la medida ve los números desalineados (así «numeros_en_la_misma_columna» mide algo)."""
    await pg.evaluate("(s)=>{const r=document.querySelector(s);const e=r&&r.querySelector('.runway strong');if(e){e.dataset.k='1';e.style.marginRight='14px'}}", sel)
    m = await medir_filas(pg, sel)
    await pg.evaluate("(s)=>{const r=document.querySelector(s);const e=r&&r.querySelector('.runway strong[data-k]');if(e){e.style.marginRight='';delete e.dataset.k}}", sel)
    return bool(m and not m['alineados'])
