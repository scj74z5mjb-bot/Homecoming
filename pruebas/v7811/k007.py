"""v7.81.1 · spec 6x (K007). Las pruebas las definió Diseño en PARA-APP-rojo.md y PARA-APP-colores.md («Prueba que debería fallar»); esta las sigue.
6x.1 · de noche, el color de .warn es #F47C7C y su contraste contra lo que tiene detrás es ≥ 4,5:1; .btn.danger sigue con fondo #E32C1E;
       de día .warn sigue #B3261E; los dos «Quitar» (deuda y gasto del año) usan el mismo rojo que .warn.
6x.2 · con los colores de fábrica, la hoja de color de Casa muestra 4 marcas «en {grupo}» y ninguna en Dorado; con Comida y Pasajes en verde,
       la marca del verde nombra a los dos; en inglés dice «in {group}»; a 320 nada se sale y la marca no pasa de 2 renglones.
Falla con la v7.81 (b9e2ade2). Uso: python v7811/k007.py   (SOLO=rojo|colores)"""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
import v781test as T
from playwright.async_api import async_playwright

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
def hex_(rgb):
    import re
    n = [int(float(x)) for x in re.findall(r'[\d.]+', rgb)[:3]]
    return '#%02X%02X%02X' % tuple(n)
def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)

FONDO_REAL = """(e)=>{let n=e;while(n){const b=getComputedStyle(n).backgroundColor;if(b&&!/rgba\\(0, 0, 0, 0\\)|transparent/.test(b))return b;n=n.parentElement;}return getComputedStyle(document.body).backgroundColor}"""
ROJO = """async (FONDO)=>{const f=new Function('return '+FONDO)();const R={};
  const w=document.createElement('p');w.className='warn';w.textContent='Faltan ₡1';const card=document.querySelector('#view .card')||document.getElementById('view');card.appendChild(w);
  R.warn=getComputedStyle(w).color;R.warn_fondo=f(w);w.remove();
  const b=document.createElement('button');b.className='btn danger';b.textContent='x';document.getElementById('view').appendChild(b);R.danger_bg=getComputedStyle(b).backgroundColor;R.danger_txt=getComputedStyle(b).color;b.remove();
  return R}"""
QUITAR = """()=>{const b=document.querySelector('#sheet [data-action=debt-remove],#sheet [data-action=yearly-remove]');return b?{c:getComputedStyle(b).color,a:b.dataset.action}:null}"""
MARCAS = """()=>{const out=[];document.querySelectorAll('#sheet .bg-c').forEach(b=>{const u=b.querySelector('.bg-cu');const r=b.getBoundingClientRect();
  const sr=u&&u.nextElementSibling&&u.nextElementSibling.classList.contains('sr')?u.nextElementSibling:u; /* v7.81.1 · 6x.2: el texto entero va en .sr; lo visible puede ir cortado por palabras */
  out.push({c:b.dataset.c,marca:sr?sr.textContent.replace(/\\s+/g,' ').trim():'',visible:u?u.textContent.replace(/\\s+/g,' ').trim():'',lineas:u?Math.round(u.getBoundingClientRect().height/parseFloat(getComputedStyle(u).lineHeight)):0,
   cortada:u?u.scrollHeight>u.clientHeight+1:false,color:u?getComputedStyle(u).color:'',opacidad:u?getComputedStyle(u).opacity:'',dentro:r.left>=-0.5&&r.right<=innerWidth+0.5,
   ancho_ok:u?u.scrollWidth<=u.clientWidth+1:true})});return {m:out,sw:document.documentElement.scrollWidth,iw:innerWidth,muted:getComputedStyle(document.documentElement).getPropertyValue('--muted').trim()}}"""

def cortada_bien(x):
    """Lo visible es la marca entera, o sus primeras palabras enteras (sin coma al final) más «…»."""
    v, f = x.get('visible', ''), x.get('marca', '')
    if v == f:
        return True
    if not v.endswith('…'):
        return False
    w, F = v[:-1].split(' '), f.split(' ')
    n = len(w)
    return 0 < n < len(F) and F[:n - 1] == w[:-1] and F[n - 1].rstrip(',;:') == w[-1]


async def main():
    R = {}; ERR = {}
    srv, T.URL = T.servir()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME)
        if not SOLO or 'rojo' in SOLO:
            for tema in ('dark', 'light'):
                ctx, pg, errs = await T.nueva(b, theme=tema); ERR['rojo_' + tema] = errs
                m = await pg.evaluate(ROJO, FONDO_REAL)
                m['warn_hex'] = hex_(m['warn']); m['fondo_hex'] = hex_(m['warn_fondo']); m['danger_hex'] = hex_(m['danger_bg'])
                m['contraste'] = round(contraste(m['warn_hex'], m['fondo_hex']), 2)
                R['info_rojo_' + tema] = m
                if tema == 'dark':
                    R['ok_noche_warn_F47C7C'] = m['warn_hex'] == '#F47C7C'
                    R['ok_noche_warn_contraste_4_5'] = m['contraste'] >= 4.5
                    R['ok_noche_boton_rojo_igual_E32C1E'] = m['danger_hex'] == '#E32C1E'
                else:
                    R['ok_dia_warn_B3261E'] = m['warn_hex'] == '#B3261E'
                    R['ok_dia_boton_rojo_B3261E'] = m['danger_hex'] == '#B3261E'
                for nombre, abrir in (('deuda', "shDebt('k1')"), ('gasto_del_ano', "shYearly&&shYearly(S.yearly[0]&&S.yearly[0].id)")):
                    try:
                        await pg.evaluate(f"()=>{{closeSheet(true);{abrir}}}"); await pg.wait_for_timeout(500)
                        q = await pg.evaluate(QUITAR)
                    except Exception as e:
                        q = {'error': str(e)[:120]}
                    R[f'info_quitar_{nombre}_{tema}'] = q
                    if q and 'c' in q:
                        R[f'ok_quitar_{nombre}_{tema}_mismo_rojo_que_warn'] = hex_(q['c']) == m['warn_hex']
                await ctx.close()
        if not SOLO or 'colores' in SOLO:
            for W, lang, tema in ((440, 'es', 'light'), (320, 'es', 'dark'), (320, 'en', 'light')):
                k = f'{W}_{lang}_{tema}'
                ctx, pg, errs = await T.nueva(b, W=W, H=700, lang=lang, theme=tema); ERR['colores_' + k] = errs
                await pg.evaluate("()=>{shBgSplit()}"); await pg.wait_for_timeout(500)
                await pg.evaluate("()=>{shBgColor('casa')}"); await pg.wait_for_timeout(500)
                a = await pg.evaluate(MARCAS); R['info_fabrica_' + k] = a
                M = {x['c']: x for x in a['m']}
                R[f'ok_control_{k}_cinco_colores'] = len(a['m']) == 5
                R[f'ok_{k}_cuatro_marcas'] = sum(1 for x in a['m'] if x['marca']) == 4
                R[f'ok_{k}_dorado_sin_marca'] = M.get('dorado', {}).get('marca') == ''
                pre = 'en ' if lang == 'es' else 'in '
                R[f'ok_{k}_marcas_dicen_{pre.strip()}'] = all(x['marca'].startswith(pre) for x in a['m'] if x['marca'])
                R[f'ok_{k}_max_2_renglones'] = all(x['lineas'] <= 2 for x in a['m'])
                # 6x.2 (30 oct): si no cabe, se corta por palabras con «…»; nada recortado de lado (con el corte de CSS: «Pasaje…», «fares o..»)
                R[f'ok_{k}_corte_por_palabras'] = all(cortada_bien(x) for x in a['m'] if x['marca'])
                R[f'ok_{k}_nada_recortado_de_lado'] = all(x['ancho_ok'] for x in a['m'])
                if W == 440:   # a 440 las cuatro marcas de fábrica caben enteras: lo visible tiene que ser la marca entera (un corte que siempre deja «en…» falla aquí)
                    R[f'ok_{k}_enteras_si_caben'] = all(x['visible'] == x['marca'] for x in a['m'])
                R[f'ok_{k}_nada_se_sale'] = a['sw'] <= a['iw'] and all(x['dentro'] for x in a['m'])
                R[f'ok_{k}_color_muted_sin_opacidad'] = all(x['opacidad'] == '1' for x in a['m'] if x['marca'])
                # dos grupos en verde: Pasajes también en verde
                await pg.evaluate("()=>{closeSheet(true);shBgSplit();const g=bgDraft.find(x=>x.id==='pasajes');g.c='verde';shBgColor('casa')}"); await pg.wait_for_timeout(500)
                d = await pg.evaluate(MARCAS); R['info_dos_verdes_' + k] = d
                V = {x['c']: x for x in d['m']}.get('verde', {})
                if lang == 'es':
                    R[f'ok_{k}_verde_nombra_a_los_dos'] = 'Comida' in V.get('marca', '') and 'Pasajes' in V.get('marca', '')
                R[f'ok_{k}_celeste_sin_marca_ya_nadie'] = {x['c']: x for x in d['m']}.get('celeste', {}).get('marca') == ''
                R[f'ok_{k}_dos_verdes_max_2_renglones'] = V.get('lineas', 9) <= 2 and d['sw'] <= d['iw']
                R[f'ok_{k}_dos_verdes_corte_por_palabras'] = all(cortada_bien(x) for x in d['m'] if x['marca']) and all(x['ancho_ok'] for x in d['m'])
                await ctx.close()
        await b.close()
    srv.shutdown()
    R['errores'] = ERR
    print(json.dumps(R, ensure_ascii=False, indent=1))
    F = [k for k, v in R.items() if k.startswith('ok_') and not v] + [k for k, v in ERR.items() if v]
    print(json.dumps({'resumen': 'v7811/k007', 'fallan': F}))
    assert not F, 'falla: ' + ', '.join(F)
asyncio.run(main())
