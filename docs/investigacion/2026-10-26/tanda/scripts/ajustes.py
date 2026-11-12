# Pregunta 3 · hojas de Ajustes. Copia de proto/v7661 (worktree wT26a). Las maquetas solo agregan CSS en la página abierta; el archivo no cambia.
import sys, json; sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/tanda26')
from comun import *
from playwright.sync_api import sync_playwright
APP = 'file://' + SP + '/wT26a/app/index.html'
# A: la hoja sale encima y las filas de Ajustes se quedan, con el fondo oscurecido (de noche el oscurecido de hoy casi no se ve: en la maqueta va más fuerte).
CSS_A = "body.set-dato .set-scr .set-rows{visibility:visible!important}.shade.open{background:rgba(10,12,18,.55)!important}"
# B: ventanita al centro (como las de iPhone), mismo contenido, sin la manija; filas de atrás visibles y fondo oscurecido.
CSS_B = CSS_A + ".sheet.t26pop{top:50%;bottom:auto;left:0;right:0;margin:0 auto;width:min(330px,calc(100% - 48px));max-width:none;box-sizing:border-box;border-radius:20px;border:1px solid var(--hair);padding:18px 18px 18px;transform:translateY(-50%) scale(1.04);opacity:0}.sheet.t26pop.open{transform:translateY(-50%);opacity:1}.sheet.t26pop .sheet-handle{display:none}"
res = {'fotos': {}, 'barrido': [], 'pestanas': []}

def css(pg, c):
    pg.evaluate("(c)=>{let st=document.getElementById('t26m');if(!st){st=document.createElement('style');st.id='t26m';document.head.appendChild(st);}st.textContent=c;}", c)

def ajustes(pg):
    pg.evaluate("()=>{closeSheet(true);setScr=null;tab='today';render(true);}"); pg.wait_for_timeout(200)
    pg.click('header [data-action=settings]'); pg.wait_for_timeout(500)

def filas_visibles(pg):
    return pg.evaluate("()=>{const r=document.querySelector('.set-scr .set-rows');return r?getComputedStyle(r).visibility:'(no hay)';}")

with sync_playwright() as p:
    for th in ['light', 'dark']:
        b, ctx, pg, errs = launch(p, th)
        pg.clock.set_fixed_time('2026-10-26T10:00:00' + CR); pg.goto(APP); pg.wait_for_timeout(500)
        pg.evaluate(SETUP, [th]); pg.wait_for_timeout(300)
        suf = 'dia' if th == 'light' else 'noche'
        # Hoy: Ajustes y la hoja de «Horas que trabajás a la semana»
        ajustes(pg)
        if th == 'light': res['fotos']['q3-ajustes-' + suf] = foto(pg, 'q3-ajustes-' + suf)
        pg.click('.set-rows [data-k=hrs]'); pg.wait_for_timeout(700)
        assert filas_visibles(pg) == 'hidden', 'hoy las filas deberían esconderse'
        res['fotos']['q3-hoy-' + suf] = foto(pg, 'q3-hoy-' + suf)
        # A
        css(pg, CSS_A); pg.wait_for_timeout(200)
        assert filas_visibles(pg) == 'visible'
        res['fotos']['q3-a-' + suf] = foto(pg, 'q3-a-' + suf)
        # B
        pg.evaluate("()=>{closeSheet();}"); pg.wait_for_timeout(450)
        css(pg, CSS_B); pg.evaluate("()=>document.getElementById('sheet').classList.add('t26pop')")
        pg.click('.set-rows [data-k=hrs]'); pg.wait_for_timeout(700)
        res['fotos']['q3-b-' + suf] = foto(pg, 'q3-b-' + suf)
        pg.evaluate("()=>{closeSheet(true);document.getElementById('sheet').classList.remove('t26pop');}"); css(pg, ''); pg.wait_for_timeout(450)
        if th == 'light':
            # Barrido: cada fila de Ajustes y lo que abre
            ajustes(pg)
            puertas = pg.evaluate("()=>[...document.querySelectorAll('.set-scr .set-rows > *')].map((e,i)=>({i,txt:e.innerText.split('\\n')[0],act:e.dataset.action,k:e.dataset.k||''}))")
            for d in puertas:
                ajustes(pg)
                pg.locator('.set-scr .set-rows > *').nth(d['i']).click(); pg.wait_for_timeout(700)
                h3 = pg.evaluate("()=>{const h=document.querySelector('#sheet.open h3');return h?h.textContent:'(sin hoja)';}")
                res['barrido'].append({'fila': d['txt'], 'abre': h3, 'clave': pg.evaluate("()=>SHCUR&&SHCUR.k"), 'filas_de_atras': filas_visibles(pg)})
                pg.evaluate("()=>closeSheet(true)"); pg.wait_for_timeout(450)
            # Hojas que se abren desde las pestañas: ¿queda lo de atrás?
            casos = [('today', "()=>shMonth()"), ('debts', "()=>shDebt(S.debts[0].id)"), ('savings', "()=>shSettings('sSal')"), ('savings', "()=>shEss()"), ('progress', "()=>shPays()")]
            for tb, js in casos:
                pg.evaluate("(tb)=>{closeSheet(true);setScr=null;tab=tb;render(true);}", tb); pg.wait_for_timeout(300)
                try:
                    pg.evaluate(js); pg.wait_for_timeout(600)
                    r = pg.evaluate("()=>({h3:(document.querySelector('#sheet.open h3')||{}).textContent||'(sin hoja)',setDato:document.body.classList.contains('set-dato'),view:getComputedStyle(document.getElementById('view')).visibility,hijosOcultos:[...document.querySelectorAll('#view *')].filter(e=>getComputedStyle(e).visibility==='hidden'&&e.getBoundingClientRect().height>20).length})")
                except Exception as e:
                    r = {'error': str(e)[:120]}
                r['pestana'] = tb; r['abre_con'] = js; res['pestanas'].append(r)
            pg.evaluate("()=>closeSheet(true)")
        res['errores_' + suf] = errs[:]
        ctx.close(); b.close()
json.dump(res, open(OUT + '/../ajustes.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
