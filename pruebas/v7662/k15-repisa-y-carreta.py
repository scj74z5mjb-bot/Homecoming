"""k15-repisa-y-carreta · spec 6r.9 (v7.66.3; Wilmer, 27 oct, 00:34:54Z: «Esa carreta nunca la aprobé por aquello»; 00:35:59Z: «El horrible es por la
carreta y por intentar poner la foto de repisas en otro lugar mas allá de la tarjeta»).

Qué mide. Recorre todas las pantallas que puede abrir, de día y de noche, a 390 × 844:
  - la bienvenida, pasos 0 a 6 (onbStep; el paso 4 de 4, «¿Cómo es tu semana de trabajo?», es onbStep 5);
  - las 4 pestañas (Hoy, Deudas, Tu plata, Progreso);
  - las hojas de botonestest.py (la lista SHEETS se lee de ese archivo, sin correrlo) y las que no están ahí: «Por día», «Qué podés mover»,
    «Siguiente paso», «Tus cuotas», «¿Por qué esta?», «¿Y si…?», las entradas del ahorro, la moneda, instalar y la hoja de un sticker;
  - Armá tu plan, pasos 0 a 5 (como botonestest), y el álbum (shAlbum, en la lista).
En cada pantalla junta cada imagen visible: el src de <img>, el background-image calculado de cada elemento (también ::before y ::after) y el
href de <image> de SVG; saca el md5 del texto (data:… entero) y lo compara con el de la repisa (wallet de la v7.66.2, 298cb8a, día y noche) y
con el de la carreta (hourglass de la v7.66.2, 298cb8a, día y noche), escritos aquí a mano (sacados con `git show 298cb8a:app/index.html`).
Falla si la repisa sale fuera de #moneyCard o si la carreta sale en cualquier lado, o si una pantalla no se pudo abrir.
6r.10 (v7.66.4; Wilmer, tarjeta de Diseño 27 oct 01:15:21Z «3 Matas»): falla también si las matas (clave deudas, md5 de herramientas/tarjetas_v7664.py)
salen fuera de #totalCard (Deudas, «Debés en total»), por la misma regla de las 00:35:59Z; control: las matas sí se ven en #totalCard.
Controles (que no pase vacía): cuántas pantallas e imágenes revisó (50 pantallas o más y 100 imágenes o más por tema; con b6c6342 fueron 59 y 170; desde la v7.83, 6z.1, 59 y 118); la
bienvenida paso 4 tiene imagen; la repisa sí se ve dentro de
#moneyCard (así la medida reconoce la repisa); las hojas se abrieron (#sheet abierto) y Armá tu plan llegó a cada paso.
Con la v7.66.2 (298cb8a) falla: la repisa en «Por día», «Qué podés mover» y lo básico, la carreta en Deudas y en la bienvenida. Con b6c6342
(6r.8) falla: la carreta en Deudas. Con un mutante (la repisa puesta a mano en «Por día») falla.
Escrita por quien construye (regla 12): lo esperado sale del spec 6r.9, no del código de la app.

v7.114 · spec 6bq.5b 5 y 6 (M5-2 y M5-1, Wilmer 11 nov): «Lo que te queda» (#moneyCard) y «Debés en total» (#totalCard) ya no llevan dibujo. La repisa
y las matas no se ven en ninguna pantalla: ni fuera de su tarjeta (como antes) ni dentro (nuevo; antes el control pedía verlas ahí). Para que la
medida siga reconociéndolas, el control es ahora que los md5 escritos aquí son los de wallet y deudas del mapa WEBP de la app que se prueba.
Las vistas sobre Tu plata y Deudas traen una imagen menos cada una: el piso de imágenes baja de 100 a 50 (v7.114: 57 de día y 59 de noche; antes 118).
"""
import ast, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import carpeta_app, esperar, mapa_webp, solo_este, EST  # noqa: E402

REPISA = {'01d82490802126445d6416ebc772abd7': 'repisa_dia', '1ffef6f6f35084c975f330f868ea3a11': 'repisa_noche'}     # wallet, 298cb8a
CARRETA = {'48c376aa96c0cfdd9b41ddcd28339b4e': 'carreta_dia', 'fac779d55ef2f224561e92121b4455f5': 'carreta_noche'}   # hourglass, 298cb8a
MATAS = {'51da748a1d8e9e9864842cc7bfcc3b5d': 'matas_dia', '07cb2b0897edde90fa844f4673d16a99': 'matas_noche'}   # deudas, 6r.10

AQUI = os.path.dirname(os.path.abspath(__file__))


def hojas_de_botonestest():
    src = open(os.path.join(AQUI, '..', 'botonestest.py'), encoding='utf-8').read()
    linea = re.search(r'^SHEETS=(\[.*)$', src, re.M).group(1)
    for i in [i for i, c in enumerate(linea) if c == ']']:   # la lista termina en el primer «]» que deja un literal válido
        try:
            return ast.literal_eval(linea[:i + 1])
        except (SyntaxError, ValueError):
            continue
    raise ValueError('no encontré SHEETS en botonestest.py')


EXTRA = ["shPerDay()", "shMove()", "shSavNext()", "shCuotas()", "shWhy()", "shWhatIf()", "shWhatIf('raise')", "shFundLog()", "shCurrency()", "shInst()",
         "shStk(achievements()[0].id)", "shStk(achievements()[achievements().length-1].id)"]

# Las imágenes visibles: [md5, dónde (etiqueta e id o clase), si está dentro de #moneyCard]. El md5 se saca en Python (aquí solo el texto).
IMGS_JS = r"""()=>{const vis=e=>{const r=e.getBoundingClientRect();if(!(r.width>0&&r.height>0))return false;let x=e;while(x&&x.nodeType===1){const q=getComputedStyle(x);if(q.display==='none'||q.visibility==='hidden'||parseFloat(q.opacity)===0)return false;x=x.parentElement}return true};
 const out=[],donde=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).join('.'):''),
   ruta=e=>{const p=[];let x=e;for(let i=0;i<4&&x&&x.nodeType===1;i++){p.unshift(donde(x));x=x.parentElement}return p.join('>')},
   pon=(e,u,como)=>{if(u)out.push({u,como,donde:ruta(e),money:!!e.closest('#moneyCard'),total:!!e.closest('#totalCard')})};
 for(const e of document.querySelectorAll('img'))if(vis(e))pon(e,e.currentSrc||e.getAttribute('src')||'','img');
 for(const e of document.querySelectorAll('image'))if(vis(e))pon(e,e.getAttribute('href')||e.getAttribute('xlink:href')||'','svg-image');
 for(const e of document.querySelectorAll('*')){if(!vis(e))continue;for(const ps of [null,'::before','::after']){const b=getComputedStyle(e,ps).backgroundImage;if(!b||b==='none')continue;
   const re=/url\(\s*(?:"([^"]*)"|'([^']*)'|([^)]*))\s*\)/g;let m;while((m=re.exec(b)))pon(e,(m[1]||m[2]||m[3]||'').trim(),'fondo'+(ps||''))}}
 return out}"""

PREP = ("()=>{S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,progress:1};save(true);"
        "if(typeof applyTheme==='function')applyTheme();tab='today';render();window.scrollTo(0,0)}")


def vistas(con_pro=False):
    v = []
    for st in range(7):
        v.append((f'bienvenida:{st}', "()=>{closeSheet(true);wiz=null;S.onboarded=false;onbStep=%d;onbData.debt=1500000;onbData.pay=100000;onbData.sal=600000;"
                  "render();window.scrollTo(0,0)}" % st))
    v.append(('fin_bienvenida', "()=>{S.onboarded=true;save(true);render()}"))
    for tb in ('today', 'debts', 'savings', 'progress'):
        v.append((f'pestana:{tb}', "()=>{closeSheet(true);wiz=null;tab='%s';render();window.scrollTo(0,0)}" % tb))
        v.append((f'pestana:{tb}:abajo', "()=>{window.scrollTo(0,document.documentElement.scrollHeight)}"))
    for sh in hojas_de_botonestest() + EXTRA:
        v.append((f'hoja:{sh}', "()=>{closeSheet(true);wiz=null;tab='savings';render();%s}" % sh))
    if con_pro:   # PRO (rama proto/v770): spec 6r.9, la hoja «Por semana» lleva wallet_mini, no la repisa
        v.append(('hoja:shPxWeek()[PRO]', "()=>{closeSheet(true);wiz=null;tab='savings';S.pro=Object.assign({on:true,g:[],q:{on:false}},S.pro||{});S.pro.on=true;save(true);render();"
                  "if(!pfReady())throw new Error('el PRO no quedó listo (pfReady)');shPxWeek()}"))
    for st in range(6):
        v.append((f'arma:{st}', "()=>{closeSheet(true);wiz=null;wizOpen();for(let k=0;k<12&&wiz&&wiz.step<%d;k++){const s=wiz.step;if(s===4){const c=document.querySelector('.wiz [data-action=wiz-choose]');if(c)c.click();}else wizNext();if(!wiz||wiz.step===s)break;}}" % st))
    return v


async def caso(nueva):
    R = {}
    mapa = mapa_webp(os.path.join(carpeta_app(), 'index.html')) or {}   # v7.114 · spec 6bq.5b: el control de que la medida reconoce la repisa y las matas
    md5_de = lambda clave, h: hashlib.md5(((mapa.get(clave) or {}).get(h) or '').encode()).hexdigest()
    for tema in ('light', 'dark'):
        hora = 'noche' if tema == 'dark' else 'dia'
        h_mapa = 'night' if tema == 'dark' else 'day'
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(theme=tema), init=["window.HC_RESPALDO=true"])
        await pg.evaluate(PREP); await esperar(pg, 600)
        con_pro = await pg.evaluate("()=>typeof shPxWeek==='function'")
        pantallas, imagenes, distintas, repisa_fuera, carreta, repisa_en_tarjeta, no_abrio, sin_hoja, paso4 = 0, 0, set(), [], [], 0, [], [], 0
        matas_fuera, matas_en_tarjeta = [], 0   # 6r.10
        for nm, js in vistas(con_pro):
            try:
                await pg.evaluate(js)
            except Exception as ex:
                no_abrio.append(f'{nm}: {str(ex).splitlines()[0][:120]}')
                continue
            await esperar(pg, 500)
            if nm.startswith('hoja:') and not await pg.evaluate("()=>sheetOpen()"):
                sin_hoja.append(nm)
            if nm.startswith('arma:'):
                st = await pg.evaluate("()=>wiz?wiz.step:null")
                if st != int(nm[5:]):
                    no_abrio.append(f'{nm}: llegó al paso {st}')
            L = await pg.evaluate(IMGS_JS)
            pantallas += 1
            if nm == 'bienvenida:5':
                paso4 = len(L)
            for x in L:
                h = hashlib.md5(x['u'].encode()).hexdigest()
                imagenes += 1
                distintas.add(h)
                if h in REPISA:
                    if x['money']:
                        repisa_en_tarjeta += 1
                    else:
                        repisa_fuera.append([nm, x['como'], x['donde'], REPISA[h]])
                if h in MATAS:
                    if x['total']:
                        matas_en_tarjeta += 1
                    else:
                        matas_fuera.append([nm, x['como'], x['donde'], MATAS[h]])
                if h in CARRETA:
                    carreta.append([nm, x['como'], x['donde'], CARRETA[h]])
        await pg.evaluate("()=>{wiz=null;closeSheet(true);render()}")
        R[f'info_{hora}'] = {'pantallas': pantallas, 'imagenes': imagenes, 'imagenes_distintas': len(distintas), 'repisa_en_moneyCard': repisa_en_tarjeta, 'matas_en_totalCard': matas_en_tarjeta,
                             'hojas_que_no_abrieron': sin_hoja, 'shPxWeek_PRO': 'revisada' if con_pro else 'no existe en esta rama: se salta'}
        conocidas = {'hoja:shSettings()', 'hoja:shCuotas()'}   # shSettings es una página; el ejemplo no trae compras a cuotas
        R[f'ok_{hora}_solo_no_abren_las_conocidas'] = set(sin_hoja) <= conocidas
        R[f'ok_control_{hora}_50_pantallas_o_mas'] = pantallas >= 50
        R[f'ok_control_{hora}_50_imagenes_o_mas'] = imagenes >= 50   # v7.114 · spec 6bq.5b 5 y 6: sin la repisa ni las matas, una imagen menos en cada vista sobre Tu plata y Deudas (57 de día, 59 de noche). Antes 100: v7.83 · spec 6z.1: la tarjeta del ahorro (con el chanchito) se fue de Tu plata y las vistas sobre Tu plata traen una imagen menos (v7.82.1: 154 de día; v7.83: 118)
        R[f'ok_control_{hora}_bienvenida_paso4_con_imagen'] = paso4 > 0
        R[f'ok_control_{hora}_la_repisa_es_wallet_del_mapa'] = REPISA.get(md5_de('wallet', h_mapa)) == f'repisa_{hora}'   # v7.114 · spec 6bq.5b 5: ya no se ve; la medida la reconocería (el md5 de aquí es el del mapa)
        R[f'ok_{hora}_la_repisa_tampoco_en_moneyCard_6bq5b'] = repisa_en_tarjeta == 0
        R[f'ok_{hora}_todas_las_pantallas_se_abrieron'] = not no_abrio
        if no_abrio:
            R[f'info_{hora}_no_se_abrieron'] = no_abrio
        R[f'ok_{hora}_la_repisa_solo_en_moneyCard'] = not repisa_fuera
        if repisa_fuera:
            R[f'info_{hora}_repisa_fuera'] = repisa_fuera[:20]
        R[f'ok_{hora}_la_carreta_en_ningun_lado'] = not carreta
        R[f'ok_control_{hora}_las_matas_son_deudas_del_mapa'] = MATAS.get(md5_de('deudas', h_mapa)) == f'matas_{hora}'   # v7.114 · spec 6bq.5b 6: ya no se ven; la medida las reconocería
        R[f'ok_{hora}_las_matas_tampoco_en_totalCard_6bq5b'] = matas_en_tarjeta == 0
        R[f'ok_{hora}_las_matas_solo_en_totalCard'] = not matas_fuera
        if matas_fuera:
            R[f'info_{hora}_matas_fuera'] = matas_fuera[:20]
        if carreta:
            R[f'info_{hora}_carreta'] = carreta[:20]
        R[f'errores_{hora}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k15-repisa-y-carreta', caso)
