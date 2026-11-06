"""v7105foco.py · v7.105, lo que pidió el revisor 2 (spec 6be.2 y 6be.3, notas del revisor 2: H1, H2 y H3).

Regla 12: la escribió el revisor 2, no quien construye la v7.105, desde el texto del spec (6be.2, 6be.3 y sus notas «revisor 2») y lo que
midió en la revisión. De la app se usa solo lo que ya existía para LLEGAR (el estado en localStorage, shBgSplit, closeSheet, save, render,
[data-action=pf-pro], [data-action=pf-toggle], [data-action=bg-save], [data-action=bg-split] de Tu plata, [data-action=full-back], #bgN_<grupo>,
#bgA_<grupo>) y para LEER (posiciones, elementFromPoint, el foco, la tarjeta del recorrido #tour/#tourT/#tourN con los textos del spec 6az.4).
Al lápiz se lo busca como «lo que está a la derecha del nombre dentro de su fila» (la etiqueta que no es el campo), sin depender de su clase
para medir.

  foco     6be.3 (nota del revisor 2, H1): «El nombre del grupo no se mueve al tocarlo: la fila tiene la misma altura con foco y sin foco».
           A 320, 390 y 440, de día y de noche, para cada uno de los 5 nombres: con el foco (sin desplazar la hoja), el nombre, los montos,
           los otros nombres y «Guardar» quedan donde estaban (≤ 1 px, medido dentro de la hoja). Falla con 919dc013 (salto de 6 a 8 px).
  toque    6be.3: «Tocar el lápiz es tocar el nombre (el área que se toca es el nombre y el lápiz juntos, 44 px de alto)» y la nota «El área
           que se toca del lápiz cubre todo el alto del nombre». En la x del centro del lápiz, cada 1 px desde 2 px debajo del borde de arriba
           del nombre hasta 3 px antes de su borde de abajo, lo que está encima da el foco al nombre (el lápiz se apoya en la línea base de las
           letras: según la letra del teléfono, esa línea se corre ~2 px; de ahí las orillas). Y el área no le quita el toque a nadie: dentro
           del monto de arriba (la fila anterior) y del monto de abajo, en esa misma x, lo que está encima es ese monto. Dos toques de
           verdad (Playwright touchscreen) 4 px adentro de cada orilla dan el foco al nombre. Falla con 919dc013 (abajo quedaban 6–8 px sin
           respuesta).
  h2       6be.2 (nota del revisor 2, H2): grupos guardados que ya no suman lo básico (lo básico ₡100,000 más), PRO apagado, el de Hoy visto:
           «Activar» abre «Cuánto va a cada grupo»; «Guardar» muestra el paso 1 del PRO en 1,5 s o menos. A 390, de día y de noche.
           Falla con 919dc013 (no salía).
  h2-viejo HALLAZGO del revisor 2 sobre 21410916 (no corre solo: SOLO=h2-viejo). La marca de H2 tiene que valer solo para el guardado que
           sigue a ese «Activar». Camino: «Activar» con grupos que no suman → «Atrás» sin guardar → lo básico vuelve a cuadrar (como si
           llegara de otro teléfono: S.essentials, que sí viaja) → apagar y prender: sale el del PRO (6be.2 a) y se ve hasta «Listo» →
           después, «Cambiar montos» en Tu plata y «Guardar»: no tiene que salir el del PRO otra vez.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7105foco.py [carpeta-de-la-app]          (sin nada: ../app)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7105foco.py      (la letra angosta: tiene que pasar con las dos)
  SOLO=foco,toque python v7105foco.py
Sale con error (assert) si algún caso falla. No comprobado en iPhone ni en WebKit.
"""
import asyncio, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v799'))
sys.path.insert(0, os.path.join(AQUI, 'v7100'))
from _v799 import nueva, PANTALLAS, esperar, ok, correr  # noqa: E402
import _v7100  # noqa: E402
from _v7100 import TX, est_base, grp_de, MAQUETA_A, norm  # noqa: E402

TAMANOS = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']
TOPE_MS = 1500

# posiciones dentro de la hoja (rect.top + scrollTop de #sheet): así un desplazamiento de la hoja no cuenta como salto
POS = r"""()=>{const sh=document.getElementById('sheet'),st=sh.scrollTop,y=e=>Math.round((e.getBoundingClientRect().top+st)*10)/10;const o={st};
  document.querySelectorAll('#sheetBody input[id^=bgN_]').forEach(i=>{const g=i.id.slice(4),a=document.getElementById('bgA_'+g);o['n_'+g]=y(i);if(a)o['a_'+g]=y(a)});
  const s=document.querySelector('#sheet [data-action=bg-save]');if(s)o.guardar=y(s);return o}"""

# el lápiz: lo que hay en la fila del nombre además del campo (a su derecha)
LAPIZ = r"""(g)=>{const i=document.getElementById('bgN_'+g);if(!i)return null;const f=i.parentElement;const otros=[...f.children].filter(x=>x!==i);
  const R=e=>{const r=e.getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}};const ir=R(i);
  const p=otros.map(x=>({x,r:R(x)})).filter(o=>o.r.l>=ir.r-1&&o.r.r-o.r.l>2)[0];if(!p)return {campo:ir,lapiz:null};
  const sp=i.closest('[data-g]'),prev=sp&&sp.previousElementSibling&&sp.previousElementSibling.querySelector?sp.previousElementSibling.querySelector('input[id^=bgA_]'):null,
    a=document.getElementById('bgA_'+g);
  return {campo:ir,lapiz:p.r,cx:(p.r.l+p.r.r)/2,monto:a?R(a):null,monto_arriba:prev?R(prev):null,arriba_id:prev?prev.id:null}}"""

QUE = r"""([x,y,g,otro])=>{const e=document.elementFromPoint(x,y);if(!e)return 'nada';const i=document.getElementById('bgN_'+g);
  if(e===i)return 'nombre';const l=e.closest&&e.closest('label');if(l&&l.htmlFor==='bgN_'+g)return 'nombre';if(otro&&e.id===otro)return 'monto';return (e.id?'#'+e.id:e.tagName.toLowerCase())}"""


async def abrir_split(pg):
    await pg.evaluate(PANTALLAS['bgsplit'][0]); await esperar(pg, 800)
    return await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody input[id^=bgN_]')].map(x=>x.id.slice(4))")


async def foco(b):
    R = {'errores': []}
    for W, H in TAMANOS:
        for tema in TEMAS:
            k = f'{W}_{tema}'
            ctx, pg, errs = await nueva(b, W, H, tema, 'es')
            try:
                ids = await abrir_split(pg)
                ok(R, f'control_{k}_cinco_nombres', len(ids) == 5, ids)
                for g in ids:
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 150)
                    a = await pg.evaluate(POS)
                    await pg.evaluate("(g)=>document.getElementById('bgN_'+g).focus({preventScroll:true})", g); await esperar(pg, 250)
                    tiene = await pg.evaluate("(g)=>document.activeElement&&document.activeElement.id==='bgN_'+g", g)
                    f = await pg.evaluate(POS)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 250)
                    c = await pg.evaluate(POS)
                    mov = {x: round(f[x] - a[x], 1) for x in a if x != 'st' and x in f and abs(f[x] - a[x]) > 1.0}
                    vuelve = {x: round(c[x] - a[x], 1) for x in a if x != 'st' and x in c and abs(c[x] - a[x]) > 1.0}
                    ok(R, f'control_{k}_{g}_foco', tiene)
                    ok(R, f'{k}_{g}_nada_se_mueve_con_el_foco', not mov, {'se_mueven': mov, 'sin_foco': a, 'con_foco': f})
                    ok(R, f'{k}_{g}_al_salir_vuelve_igual', not vuelve, vuelve)
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


async def toque(b):
    R = {'errores': []}
    for W, H in TAMANOS:
        for tema in TEMAS:
            k = f'{W}_{tema}'
            ctx, pg, errs = await nueva(b, W, H, tema, 'es')
            try:
                ids = await abrir_split(pg)
                for g in ids:
                    await pg.evaluate("(g)=>document.getElementById('bgN_'+g).scrollIntoView({block:'center'})", g); await esperar(pg, 200)
                    L = await pg.evaluate(LAPIZ, g)
                    ok(R, f'control_{k}_{g}_hay_lapiz', bool(L and L['lapiz']), L)
                    if not (L and L['lapiz']):
                        continue
                    c, x = L['campo'], L['cx']
                    ys = [c['t'] + 2 + j for j in range(int(c['b'] - 3 - (c['t'] + 2)) + 1)]
                    malos = []
                    for y in ys:
                        q = await pg.evaluate(QUE, [x, y, g, None])
                        if q != 'nombre':
                            malos.append([round(y - c['t'], 1), q])
                    ok(R, f'{k}_{g}_todo_el_alto_del_nombre', not malos, {'alto': round(c['b'] - c['t'], 1), 'sin_foco_en': malos[:8]})
                    roba = []
                    for nom, m, mid in (('arriba', L['monto_arriba'], L['arriba_id']), ('abajo', L['monto'], 'bgA_' + g)):
                        if not m:
                            continue
                        for y in [m['t'] + 0.5 + j for j in range(int(m['b'] - m['t']))]:
                            q = await pg.evaluate(QUE, [x, y, g, mid])
                            if q != 'monto':
                                roba.append([nom, round(y - m['t'], 1), round(m['b'] - y, 1), q])
                    ok(R, f'{k}_{g}_no_le_quita_el_toque_a_los_montos', not roba, {'puntos': roba[:8], 'cuantos': len(roba)})
                    for nom, y in (('arriba', c['t'] + 4), ('abajo', c['b'] - 4)):
                        await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()"); await esperar(pg, 120)
                        L2 = await pg.evaluate(LAPIZ, g)   # la hoja pudo correrse con el toque anterior: se mide otra vez
                        dy = L2['campo']['t'] - c['t']
                        await pg.touchscreen.tap(L2['cx'], y + dy); await esperar(pg, 250)
                        fo = await pg.evaluate("()=>document.activeElement&&document.activeElement.id")
                        ok(R, f'{k}_{g}_toque_{nom}_da_el_foco', fo == 'bgN_' + g, fo)
                    await pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
            finally:
                R['errores'] += errs[:3]
                await ctx.close()
    return R


async def paso1(pg, tope=TOPE_MS + 1500):
    """ms desde ahora hasta que se ve el paso 1 del PRO (por su título del spec 6az.4), o None."""
    t0 = asyncio.get_event_loop().time()
    want = norm(TX['es']['pro_t1_t'])
    while asyncio.get_event_loop().time() - t0 < tope / 1000:
        x = await _v7100.leer(pg)
        if x and norm(x['t']) == want:
            return round((asyncio.get_event_loop().time() - t0) * 1000), x
        await esperar(pg, 50)
    return None, await _v7100.leer(pg)


def no_suman():
    e = est_base(grp=grp_de(MAQUETA_A), on=False)
    e['essentials'] = sum(MAQUETA_A.values()) + 100000
    return e


async def activar(pg):
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 400)
    await pg.click('#view [data-action=pf-pro]'); await esperar(pg, 650)
    await pg.click('#sheetBody [data-action=pf-toggle]'); await esperar(pg, 900)


async def guardar_split(pg, mas=100000):
    for g, v in MAQUETA_A.items():
        await pg.fill('#bgA_' + g, str(v + (mas if g == 'casa' else 0)))
    await pg.click('#sheet [data-action=bg-save]')


async def h2(b):
    R = {'errores': []}
    for tema in TEMAS:
        k = f'390_{tema}'
        ctx, pg, errs = await _v7100.abrir(b, 390, 844, no_suman(), tema, 'es')
        try:
            await activar(pg)
            s = await pg.evaluate("()=>({tab,on:!!(S.pro&&S.pro.on),split:!!document.getElementById('bgA_casa'),toured:!!S.toured})")
            ok(R, f'control_{k}_abre_cuanto_va', s['split'] and s['on'] and s['tab'] == 'savings' and s['toured'], s)
            await guardar_split(pg)
            ms, x = await paso1(pg)
            ok(R, f'{k}_guardar_muestra_el_paso1', ms is not None and ms <= TOPE_MS, {'ms': ms, 'se_ve': x and x['t']})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


async def h2_viejo(b):
    R = {'errores': []}
    for tema in TEMAS:
        k = f'390_{tema}'
        ctx, pg, errs = await _v7100.abrir(b, 390, 844, no_suman(), tema, 'es')
        try:
            await activar(pg)
            ok(R, f'control_{k}_abre_cuanto_va', await pg.evaluate("()=>!!document.getElementById('bgA_casa')"))
            await pg.click('#sheet [data-action=full-back]'); await esperar(pg, 700)
            ok(R, f'control_{k}_atras_sin_guardar', await pg.evaluate("()=>!document.getElementById('sheet').classList.contains('open')"))
            # lo básico vuelve a cuadrar (llega de otro teléfono: essentials viaja en el respaldo)
            await pg.evaluate("(v)=>{S.essentials=v;save();render(true)}", sum(MAQUETA_A.values())); await esperar(pg, 400)
            # apagar y prender: con grupos que suman, sale el del PRO (6be.2 a); se ve hasta «Listo»
            await activar(pg)          # apaga
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 400)
            await activar(pg)          # prende
            ms, x = await paso1(pg)
            ok(R, f'control_{k}_prender_muestra_el_paso1', ms is not None, {'ms': ms})
            if x:
                await _v7100.recorrer(pg, x); await esperar(pg, 600)
            # después: «Cambiar montos» en Tu plata y «Guardar» (sin «Activar» antes): no tiene que salir otra vez
            await pg.click('#view [data-action=bg-split]'); await esperar(pg, 800)
            ok(R, f'control_{k}_cambiar_montos_abre', await pg.evaluate("()=>!!document.getElementById('bgA_casa')"))
            await guardar_split(pg, mas=0)
            ms2, x2 = await paso1(pg, 3000)
            ok(R, f'{k}_otro_guardado_no_repite_el_recorrido', ms2 is None, {'ms': ms2, 'se_ve': x2 and x2['t']})
        finally:
            R['errores'] += errs[:3]
            await ctx.close()
    return R


CASOS = [('foco', foco), ('toque', toque), ('h2', h2)]
HALLAZGOS = [('h2-viejo', h2_viejo)]   # falla con 21410916 (la marca de H2 queda prendida); SOLO=h2-viejo

if __name__ == '__main__':
    _solo = [x for x in os.environ.get('SOLO', '').split(',') if x]
    asyncio.run(correr(CASOS + [c for c in HALLAZGOS if c[0] in _solo], 'v7105foco'))
