"""q24 · «Pruebas de la v7.64», Siempre (reglas 3, 5 y 6; 6m): esc() en los nombres nuevos, sin «(?<», sin colores nuevos en :root, caché
homecoming-v7.64, letra de 14 px o más y toques de 44 × 44 o más.

Qué mide:
  - esc (regla 6): con dos deudas de nombre «<b>BAC</b>» y «<img src=x onerror=…>Visa», en Hoy, en Deudas (la lista de «Tus deudas»: desde la
    v7.114, spec 6bq.5b 1, es lo único que hay; ya no existen el carrusel ni «Ver todas en lista»), en «Pagos de este mes» y en Tu plata y
    Progreso: nada se ejecuta (window.__q24 sigue sin definir), no aparece ningún <img src="x"> ni un <b> con «BAC», y el nombre se ve como texto
    en la lista (cada nombre es una fila que se toca, leer_lista de _v764.py) y en las filas de «Pagos de este mes»;
  - regla 5: el index.html servido no tiene «(?<»;
  - :root: todos los tokens que la v7.63 declara en reglas de :root (con su @media) siguen con el mismo valor (raiz_v763.json, sacado del CSSOM
    de la v7.63 el 19 oct), y no hay tokens nuevos con valor de color en esas reglas (los nuevos que no son color se informan). Desde la v7.114
    (spec 6bp.4 punto 1, I2; Wilmer 11 nov 05:18:26Z) los 6 colores del anillo cambian de tono y hay 6 más: --ring-1 a --ring-12 con los valores
    de la tabla del spec, de día y de noche; cualquier otro valor sigue fallando;
  - regla 3: sw.js trae «homecoming-v7.64»;
  - letra y toques, en Hoy, Deudas, Tu plata y Progreso a 320 y 390 con EST: todo texto visible de la pantalla (#view, sin encabezado ni
    pestañas) mide 14 px o más, y todo botón o enlace visible mide 44 × 44 o más (se listan los que no). Desde la v8 (PASE-V8 fila 1, su sistema
    de letra 68 · 28 · 20 · 17 · 15 · 13 · 12) debajo de 14 px valen solo 12 y 13 px exactos;
  - v8: los tokens de la v7 que cambian y los colores nuevos tienen que ser los de la maqueta aprobada (raiz_v8_maqueta.json) o los de un voto
    posterior (--cr-num, fila 26; --fl-vidrio de día, 6v8.17). Sabotajes que tienen que fallar (V764_INIT): v764/sabotaje_q24_1.js (un token de la
    maqueta equivocado), _2.js (un color nuevo sin voto), _3.js (letra de 12,5 px), _4.js (un token de la maqueta con otro valor).
Control: con el nombre «<b>BAC</b>», el texto se encuentra en Hoy; el CSSOM trae tokens de :root; sw.js se baja.
Con la v7.63 falla: sw.js dice homecoming-v7.63. «(?<», :root y el esc de lo que existe ya pasan en la v7.63. Con la v7.113 falla: Deudas abre en
carrusel (no en la lista), los --ring-1 a --ring-6 tienen los tonos de antes, faltan --ring-7 a --ring-12 y sw.js dice homecoming-v7.113.

Supuestos: un carrusel sería algo con overflow-x auto o scroll, más ancho por dentro, con el nombre de una deuda, dentro de #view en Deudas; los toques se miden con
el rectángulo del botón (sin contar el relleno invisible que un botón pueda tener alrededor); un texto oculto para lector (clip 1 px) no cuenta.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (AQUI, BASE, EST, a_pestana, abierta, cerrar_hoja, deuda, esperar, js, leer_lista, solo_este, t, tocar_marcado)  # noqa: E402

MALO_IMG = '<img src=x onerror="window.__q24=1">Visa'
# v8 (PASE-V8 fila 1, Wil 12 nov 05:08:51Z; SISTEMA.md de la maqueta: letra 68 · 28 · 20 · 17 · 15 · 13 · 12): los rótulos van en 12 y lo chico en 13.
# Debajo de 14 solo valen esos dos tamaños exactos; 12,5, 11 o menos siguen fallando. Se informa cuántos hay (info_…_v8_12_13).
V8_CHICAS = [12, 13]
MALO_B = '<b>BAC</b>'

RAIZ_JS = r"""
const out={};const add=(cond,sel,st)=>{for(let i=0;i<st.length;i++){const p=st[i];if(p.startsWith('--'))out[cond+' '+sel+' '+p]=st.getPropertyValue(p).trim()}};
const walk=(rules,cond)=>{for(const r of rules){if(r.selectorText&&r.selectorText.includes(':root'))add(cond,r.selectorText,r.style);else if(r.cssRules&&r.media)walk(r.cssRules,(cond?cond+' & ':'')+'@media '+r.media.mediaText);else if(r.cssRules&&!r.selectorText)walk(r.cssRules,cond)}};
for(const s of document.styleSheets){try{walk(s.cssRules,'')}catch(e){}}return out"""

ESC_JS = r"""
const [b,img]=arg;const malos=[...document.querySelectorAll('img')].filter(i=>i.getAttribute('src')==='x').length+[...document.querySelectorAll('#view b,#sheet b')].filter(x=>x.textContent==='BAC').length;
return {xss:window.__q24===1,malos,b_como_texto:busca(raiz(),b,'contiene').length>0,img_como_texto:busca(raiz(),'onerror','contiene').length>0}"""

MEDIR_JS = r"""
const V=view();const chicos=[],toques=[],v8chicas=[];const V8_CHICAS=arg||[];
for(const e of V.querySelectorAll('*')){if(fueraDeVista(e)||!vis(e))continue;const q=getComputedStyle(e);
  if(q.clip==='rect(0px, 0px, 0px, 0px)'||(e.getBoundingClientRect().width<=1&&e.getBoundingClientRect().height<=1))continue;
  const own=[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim());const fs=parseFloat(q.fontSize);
  if(own&&fs<13.95){if(V8_CHICAS.includes(fs))v8chicas.push(n(e.textContent).slice(0,30)+' '+q.fontSize);else chicos.push(n(e.textContent).slice(0,30)+' '+q.fontSize);}
  if(e.matches('button,a[href],[role=button],input,select')){const r=e.getBoundingClientRect();if(r.width<43.5||r.height<43.5)toques.push(n(e.textContent||e.getAttribute('aria-label')||e.tagName).slice(0,30)+' '+Math.round(r.width)+'×'+Math.round(r.height))}}
return {chicos:chicos.slice(0,25),n_chicos:chicos.length,toques:toques.slice(0,25),n_toques:toques.length,v8_12_13:v8chicas.slice(0,6),n_v8_12_13:v8chicas.length}"""


def est_malo(**k):
    e = EST(**k)
    e['debts'] = [deuda('a', MALO_B, 'card', 310000, 15000, 5, apr=36), deuda('b', 'Préstamo', 'loan', 900000, 40000, 15, apr=20),
                  deuda('c', MALO_IMG, 'card', 150000, 8000, 25, apr=40)]
    return e


async def esc_en(pg, R, k, donde):
    await esperar(pg, 500)
    d = await pg.evaluate(js(ESC_JS), [MALO_B, MALO_IMG])
    R[f'info_{k}_{donde}'] = d
    R[f'ok_{k}_{donde}_no_se_ejecuta'] = not d['xss'] and d['malos'] == 0
    return d


async def caso(nueva):
    R = {}
    for W, H, lang in ((390, 844, 'es'), (320, 568, 'en')):
        k = f'esc_{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=est_malo(lang=lang))
        await a_pestana(pg, 'today')
        d = await esc_en(pg, R, k, 'hoy')
        R[f'ok_control_{k}_nombre_como_texto_en_hoy'] = d['b_como_texto'] or d['img_como_texto']
        await a_pestana(pg, 'debts')
        d = await esc_en(pg, R, k, 'deudas')
        # v7.114 · spec 6bq.5b 1: «Tus deudas» es solo la lista (sin carrusel ni «Ver todas en lista»); cada nombre, como texto, es una fila
        l = await leer_lista(pg, lang, [MALO_B, 'Préstamo', MALO_IMG])
        R[f'info_{k}_lista'] = l
        R[f'ok_{k}_deudas_solo_en_lista'] = l['lista']
        R[f'ok_{k}_nombre_como_texto_en_la_lista'] = l['lista'] and d['b_como_texto'] and d['img_como_texto']
        await a_pestana(pg, 'today')
        if await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null", await t(pg, 'focus_list', n=3), espera=800):
            d = await esc_en(pg, R, k, 'pagos_del_mes')
            R[f'ok_{k}_nombre_como_texto_en_pagos_del_mes'] = await abierta(pg) and d['b_como_texto'] and d['img_como_texto']
            await cerrar_hoja(pg)
        for tb in ('savings', 'progress'):
            await a_pestana(pg, tb)
            await esc_en(pg, R, k, tb)
        R[f'errores_{k}'] = errs; await ctx.close()
    # archivos servidos, :root
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    html = await (await pg.request.get(BASE + '/index.html')).text()
    R['ok_sin_lookbehind'] = '(?<' not in html
    sw = await pg.request.get(BASE + '/sw.js')
    swt = await sw.text()
    R['ok_control_sw_se_baja'] = sw.ok and 'homecoming-v' in swt
    R['ok_cache_de_esta_version'] = "'homecoming-v8.0-vista4'" in swt  # Revisión 17 nov (8b298021): vista4. 6v8.9: vista previa 2 (APP_V alineada con el caché, Revisión 14 nov); vista previa 1 de la v8 (Wil 13 nov 21:30:26Z), caché homecoming-v8.0-vista1; antes v7.114   # v7.114 (regla 3, commit fe399f0f; antes v7.113); v7.112 (spec 6bk); v7.111 (spec 6bj); v7.110 (spec 6bi); v7.109 (spec 6bh); v7.105 (spec 6be); v7.104 (spec 6bd); v7.103 (spec 6bc); v7.102 (spec 6bb); v7.101 (spec 6ba); v7.100 (spec 6az); v7.99 (spec 6ay); v7.98 (el caché sube con cada versión); v7.97 (spec 6an.5); v7.96 (spec 6as); v7.95 (spec 6an); v7.94 (spec 6al); v7.92 (spec 6aj); v7.91 (spec 6ai); v7.90 (spec 6ah); v7.89 (spec 6ac; antes v7.85 a v7.88); v7.70.4 (spec 6t.8; antes v7.70.3, v7.70 y v7.66): la batería de la v7.64 sigue corriendo con la versión nueva (con las comillas, como en la v7.65.1)
    raiz = await pg.evaluate(js(RAIZ_JS))
    base = json.load(open(os.path.join(AQUI, 'raiz_v763.json'), encoding='utf-8'))['tokens']
    R['ok_control_raiz'] = len(raiz) > 20
    # v7.65: el único token que cambió con aprobación de Wilmer (20 oct 03:04:04Z, «A: rojo vivo»; spec «Rojo de noche y peso (20 oct)»)
    # v7.66.6: --serif empieza con «HC cifras» (Wilmer, 27 oct 07:35:51Z, tarjeta «Cambiarla»; spec 6r.12 c)
    APROBADOS = {' :root --red': '#E32C1E', ' :root --serif': "'HC cifras',Georgia,'Iowan Old Style','Palatino Linotype',serif"}
    # v7.114 (spec 6bp.4 punto 1, I2; Wilmer 11 nov 05:18:26Z: «usemos I2 en fila es la que vive»): 12 colores por deuda. Los 6 del anillo cambian de tono
    # (--ring-1 a --ring-6) y entran 6 más (--ring-7 a --ring-12). La tabla del spec, copiada aquí: (día, noche). Otro valor sigue fallando.
    ANILLO_6BP4 = [('#5277C7', '#7BA3F6'), ('#B95C3A', '#E98664'), ('#009276', '#21BFA0'), ('#9C5EAA', '#C889D7'), ('#9D7200', '#CA9D33'), ('#B25785', '#E181B0'),
                   ('#4D8C3E', '#77B868'), ('#BB565A', '#EB8182'), ('#008AAF', '#09B7DC'), ('#B16512', '#DF8F48'), ('#8168BE', '#AB93ED'), ('#009192', '#00BDBE')]
    for i, (dia, noche) in enumerate(ANILLO_6BP4[:6], 1):
        APROBADOS[f' :root --ring-{i}'] = noche
        APROBADOS[f' :root[data-theme="light"], :root.light --ring-{i}'] = dia
    R['ok_control_aprobado_existe'] = all(p in base for p in APROBADOS)
    # v8 (PASE-V8 fila 1, «Vidrio completo, con crema», Wil 12 nov 05:08:51Z): los tokens de la v7 pasan a apuntar a los de la maqueta (--ink: var(--cr-hoja)…)
    # y entran los --cr-* y --vd-*. Se comparan con la MAQUETA aprobada (raiz_v8_maqueta.json, sacado de sus .css con raiz_v8_maqueta.py), no con la app.
    # Después de la maqueta, con su voto: --cr-num sin Bricolage (PASE fila 26, spec 6v8.1 fila 26) y el vidrio de la bienvenida de día a .09 (spec 6v8.17,
    # Wil 14 nov 16:14:51Z). Cualquier otro valor, de un token de la v7 o de un color nuevo, sigue fallando.
    MAQ = json.load(open(os.path.join(AQUI, 'raiz_v8_maqueta.json'), encoding='utf-8'))['tokens']
    V8_APROBADOS = {':root--cr-num': "'PJS v8',-apple-system,BlinkMacSystemFont,sans-serif",
                    ':root.lightbody.onb-barrio,:root[data-theme="light"]body.onb-barrio--fl-vidrio': 'rgba(255,255,255,.09)'}
    K = lambda p: re.sub(r'\s+', '', p)
    def v8_ok(p, v):
        k = K(p)
        return v is not None and K(v) == K(V8_APROBADOS[k] if k in V8_APROBADOS else MAQ.get(k, '\0'))
    R['ok_control_maqueta_v8'] = len(MAQ) > 80 and K(MAQ.get(':root--ink', '')) == 'var(--cr-hoja)'
    cambiados = {p: [v, raiz.get(p)] for p, v in base.items() if raiz.get(p) != APROBADOS.get(p, v) and not v8_ok(p, raiz.get(p))}
    nuevos = {p: v for p, v in raiz.items() if p not in base}
    # v7.80 (spec 6u D4, paleta C; Wilmer 28 oct 06:42:29Z con Diseño): los cinco colores de los grupos del PRO, de noche en :root y de día en
    # :root[data-theme="light"]. Son los únicos colores nuevos aprobados; cualquier otro, o uno de estos con otro valor, sigue fallando.
    NUEVOS_APROBADOS = {}
    for k, noche, dia in (('dorado', '#B17F21', '#A77612'), ('verde', '#37875A', '#297A4F'), ('celeste', '#2794C6', '#3D93BF'),
                          ('rosado', '#D06C98', '#C0688E'), ('violeta', '#7B5FC3', '#8867DA')):
        NUEVOS_APROBADOS[f' :root --g-{k}'] = noche
        NUEVOS_APROBADOS[f' :root[data-theme="light"], :root.light --g-{k}'] = dia
    # v7.81.1 (spec 6x.1, K007; Wilmer «A · Rojo más claro en palabras», 29 oct 20:54:14Z): --red-text #F47C7C de noche (de día var(--red))
    NUEVOS_APROBADOS[' :root --red-text'] = '#F47C7C'
    for i, (dia, noche) in enumerate(ANILLO_6BP4[6:], 7):          # v7.114 · spec 6bp.4 punto 1: los 6 colores nuevos
        NUEVOS_APROBADOS[f' :root --ring-{i}'] = noche
        NUEVOS_APROBADOS[f' :root[data-theme="light"], :root.light --ring-{i}'] = dia
    R['ok_anillo_12_colores_del_spec'] = all(raiz.get(p) == v for p, v in list(APROBADOS.items()) + list(NUEVOS_APROBADOS.items()) if '--ring-' in p)
    color = {p: v for p, v in nuevos.items() if (v.startswith('#') or v.startswith('rgb') or v.startswith('hsl') or v.startswith('color(')) and NUEVOS_APROBADOS.get(p) != v
             and not v8_ok(p, v)}
    R['info_raiz_v8_igual_a_la_maqueta'] = sum(1 for p, v in nuevos.items() if v8_ok(p, v)) + sum(1 for p in base if v8_ok(p, raiz.get(p)))
    # v7.98 (spec 6av = 6p, 1 A; Wilmer 20 oct 21:39:29Z): --calle, el color de la calle del arte, va solo en la bienvenida (regla body.onb-barrio; la de día empieza
    # con :root.light). Solo con sus dos valores (#C7DFF7 de día, #323D5B de noche); se informa y no cuenta. Otro valor u otro lugar sigue fallando.
    R['info_raiz_calle_v798'] = {p: v for p, v in color.items() if 'body.onb-barrio' in p and p.endswith(' --calle') and v in ('#C7DFF7', '#323D5B')}
    color = {p: v for p, v in color.items() if p not in R['info_raiz_calle_v798']}
    R['info_raiz_cambiados'] = cambiados
    R['info_raiz_nuevos'] = nuevos
    R['ok_raiz_igual_a_la_v763'] = not cambiados
    R['ok_raiz_sin_colores_nuevos'] = not color
    R['errores_archivos'] = errs; await ctx.close()
    # letra y toques
    for W, H in ((320, 568), (390, 844)):
        for tema in ('light', 'dark'):
            if tema == 'dark' and W == 320:
                continue
            k = f'medidas_{W}_{tema}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
            for tb in ('today', 'debts', 'savings', 'progress'):
                await a_pestana(pg, tb)
                m = await pg.evaluate(js(MEDIR_JS), V8_CHICAS)
                R[f'info_{k}_{tb}'] = m
                R[f'ok_{k}_{tb}_letra_14_o_mas'] = m['n_chicos'] == 0
                R[f'ok_{k}_{tb}_toques_44'] = m['n_toques'] == 0
            R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q24', caso)
