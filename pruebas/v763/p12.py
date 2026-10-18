"""p12 · P12 (LENGUAJE 10; spec propuesto 6m.8 y 6m.11): en las filas, el único ícono es el «?» de «¿Cómo funciona esta pantalla?».

Primero cuenta (info_*): cuántas filas hay en cada pantalla y cuáles llevan ícono hoy, y de qué tipo. Después exige:
  - ninguna fila lleva ícono, salvo la de ct_help («¿Cómo funciona esta pantalla?»);
  - la fila de ct_help, en cada una de las cuatro pestañas, lleva su «?» (6m.11: «con el «?»»; LENGUAJE 10: «solo dejale el signo a como
    funciona la pantalla»).
Pantallas: las cuatro pestañas, Ajustes y su hoja «Más», y las hojas «Lo que debés, deuda por deuda» y «Pagos de este mes», a 390×844, de día,
en español.
Control: en cada pantalla se encuentran filas (si no, falla por eso), y en cada pestaña la fila de ct_help.

Supuestos (el plan no los fija):
  - «Fila» = un botón, [role=button] o enlace que lleva una flechita «›» al final de un texto (las puertas, las filas de deudas, de Ajustes, de
    «Tu mes»), más el botón cuyo texto empieza con ct_help.
  - «Ícono» dentro de una fila (sin contar la «›»): un svg, img, canvas, picture o <i> que se ve; un ::before/::after con texto (que no sea «›»)
    o con imagen (url() en background-image o mask-image); un elemento con imagen url() de fondo; un elemento cuyo texto entero es un signo
    suelto («?», «？», «+», «★», un emoji); o un emoji en el texto de la fila. NO cuentan: los números de «Tus próximos pasos» (01, 02…), el
    «✓» de los textos aprobados, la «—» de un valor vacío, ni un punto o cuadrito de color sin imagen (la leyenda de la dona), ni lo que está
    dentro de una barra de avance (P20 pone una dentro de la fila del camino en la v7.64).
  - El «?» de ct_help: un ícono de esos que es un signo «?» (texto o ::before/::after) o un svg/img (no se puede leer qué dibuja: se acepta).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import CAJITAS_JS, EST, RAIZ_JS, a_pestana, abrir_ajustes, abrir_hoja, cerrar_hoja, solo_este, tocar  # noqa: E402

ICONOS_JS = "()=>{" + CAJITAS_JS + RAIZ_JS + r"""const R=raiz();const help=n(I18N[(S&&S.lang)||'es'].ct_help);
 const filas=new Set();for(const f of flechas(R)){const b=f.el.closest('button,[role=button],a');if(b&&R.contains(b))filas.add(b)}
 for(const b of R.querySelectorAll('button,[role=button],a'))if(vis(b)&&n(b.textContent).startsWith(help))filas.add(b);
 const EMO=/\p{Extended_Pictographic}/u;const SIGNO=/^(\?|？|❓|❔|\+|＋|★|☆|♥|❤|ⓘ|ℹ)$/u;
 const iconos=b=>{const L=[];for(const e of [b,...b.querySelectorAll('*')]){if(e!==b&&!vis(e))continue;if(e.closest('.bar,[role=progressbar],progress'))continue;
    if(e!==b&&e.matches('svg,img,canvas,picture,i'))L.push(['imagen',e.tagName.toLowerCase()]);
    for(const p of ['::before','::after']){const c=getComputedStyle(e,p);const ct=c.content;if(!ct||ct==='none'||ct==='normal')continue;
      const txt=ct.replace(/^["']|["']$/g,'').trim();const img=/url\(/.test(c.backgroundImage)||/url\(/.test(c.maskImage||c.webkitMaskImage||'');
      if(img)L.push(['seudo-imagen',p]);else if(txt&&txt!=='›')L.push(['seudo-texto',p+' '+txt.slice(0,6)])}
    const cs=getComputedStyle(e);if(/url\(/.test(cs.backgroundImage)||/url\(/.test(cs.maskImage||cs.webkitMaskImage||''))L.push(['fondo-imagen',e.tagName.toLowerCase()]);
    if(!e.children.length){const t=n(e.textContent);if(SIGNO.test(t))L.push(['signo',t])}}
  if(EMO.test(b.textContent.replace(/[›✓✔©®™#*0-9]/g,'')))L.push(['emoji','']);return L};
 return [...filas].filter(vis).map(b=>{const t=n(b.textContent);return {fila:t.slice(0,44),ayuda:t.startsWith(help),iconos:iconos(b)}})}"""


def es_signo_pregunta(ic):
    tipo, cual = ic
    return tipo in ('imagen', 'seudo-imagen', 'fondo-imagen') or '?' in cual or '？' in cual or '❓' in cual or '❔' in cual


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    pantallas = {}
    for tab in ('today', 'debts', 'savings', 'progress'):
        await a_pestana(pg, tab)
        pantallas[tab] = await pg.evaluate(ICONOS_JS)
    await abrir_ajustes(pg)
    pantallas['ajustes'] = await pg.evaluate(ICONOS_JS)
    if await tocar(pg, '#view [data-action=more]'):
        pantallas['ajustes_mas'] = await pg.evaluate(ICONOS_JS)
    await cerrar_hoja(pg)
    for h in ('debes_en_total', 'pagos_del_mes'):
        if await abrir_hoja(pg, h):
            pantallas['hoja_' + h] = await pg.evaluate(ICONOS_JS)
        await cerrar_hoja(pg)
    total = con_icono = 0
    for k, L in pantallas.items():
        R[f'ok_control_{k}_hay_filas'] = len(L) > 0
        R[f'info_{k}_filas'] = len(L)
        R[f'info_{k}_filas_con_icono'] = [[f['fila'], f['iconos']] for f in L if f['iconos']]
        total += len(L); con_icono += sum(1 for f in L if f['iconos'])
        otras = [f['fila'] for f in L if f['iconos'] and not f['ayuda']]
        R[f'ok_{k}_ninguna_otra_fila_con_icono'] = otras == []
        if k in ('today', 'debts', 'savings', 'progress'):
            ay = [f for f in L if f['ayuda']]
            R[f'ok_control_{k}_esta_la_fila_de_ayuda'] = len(ay) >= 1
            R[f'ok_{k}_la_fila_de_ayuda_lleva_su_signo'] = bool(ay) and all(any(es_signo_pregunta(i) for i in f['iconos']) for f in ay)
            R[f'ok_{k}_la_fila_de_ayuda_solo_el_signo'] = bool(ay) and all(len(f['iconos']) == 1 for f in ay)
    R['ok_control_pantallas_medidas'] = len(pantallas) == 8
    R['info_conteo'] = f'{con_icono} de {total} filas llevan ícono, en {len(pantallas)} pantallas'
    R['errores'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p12', caso)
