# Prueba del revisor, borrador v7.67 versión 6.2, R2 (dónde va la marca de la pregunta 6 B). 21 oct. Solo lee la app (PRO, proto/v770 @ 8c7d826).
# Emula la salida 2 del borrador (la marca dentro de S, `S.diaOk`, y en SH_KEYS) en copias temporales del PRO y la prueba con el servidor local del repo
# (servidor/local.mjs, como pruebas/synctest.py, con window.HC_RESPALDO=true). Copias:
#   vieja        el PRO tal cual: un teléfono que todavía no tiene la v7.67
#   s2_estricta  la salida 2 como la escribe el borrador: okShared acepta diaOk solo ausente o true; lo demás se rechaza
#   s2_normaliza la salida 2 sin rechazo: normPlan borra diaOk si no es true (como normPlan ya hace con el día de pago: «se normaliza, no se rechaza»)
#   libre        una versión futura que guarda otro valor en diaOk (aquí 'v2'), sin revisarlo
# Casos: S1 «Traer tus datos» con la clave (la bienvenida hecha, marca puesta, el respaldo trae el 30 sin marca); S2 una respuesta en un teléfono llega al otro;
#        S3 con un teléfono viejo en el mismo plan; S4 un valor raro en el respaldo (unirse y la sincronización de siempre); S5 restaurar archivos.
#        S6 unirse con un código de 10 caracteres, y dos mutantes de K7 (fuera_sh, s2_muestra) por las dos puertas.
# Uso: SERVIDOR=/ruta/servidor/local.mjs APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I marca_rev.py
import os, json, tempfile, subprocess, shutil, asyncio
from playwright.async_api import async_playwright
APP = os.environ['APP_HTML']; src = open(APP, encoding='utf-8').read(); PORT = 8797; API = f'http://127.0.0.1:{PORT}'
SH = ("const SH_KEYS=['salary',", "const SH_KEYS=['diaOk','salary',")
OK = ("return ob(o)&&rq(o,['salary','essentials','budget'])", "return ob(o)&&(o.diaOk===undefined||o.diaOk===true)&&rq(o,['salary','essentials','budget'])")
NP = ("function normPlan(o){const f=", "function normPlan(o){if(o&&typeof o==='object'&&o.diaOk!==undefined&&o.diaOk!==true)delete o.diaOk;const f=")
SM = ("function sample(){return{", "function sample(){return{diaOk:true,")
# dos mutantes de K7: fuera_sh = la marca dentro de S pero fuera de SH_KEYS; s2_muestra = sample() trae la marca (restaurar hace Object.assign(sample(),archivo))
COPIAS = {'vieja': [], 's2_estricta': [SH, OK], 's2_normaliza': [SH, NP], 'libre': [SH], 'fuera_sh': [NP], 's2_muestra': [SH, NP, SM]}
tmp = tempfile.mkdtemp(); URL = {}
for nom, ps in COPIAS.items():
    s = src
    for a, c in ps:
        assert src.count(a) == 1, a
        s = s.replace(a, c)
    os.makedirs(f'{tmp}/{nom}'); open(f'{tmp}/{nom}/index.html', 'w', encoding='utf-8').write(s); URL[nom] = 'file://' + f'{tmp}/{nom}/index.html'
BASE = """(o)=>{S=sample();S.onboarded=true;S.toured=true;S.name='Ana';S.tips={today:1,debts:1,savings:1,progress:1,money:1};Object.assign(S,o);save();render();return true;}"""
VER = "()=>({payday:S.payday,diaOk:S.diaOk,tiene:Object.prototype.hasOwnProperty.call(S,'diaOk'),budget:S.budget,SY:!!SY,ver:SY&&SY.ver,msg:typeof syncMsg==='string'?syncMsg:null})"
res = {}
async def main():
    srv = subprocess.Popen(['node', os.environ['SERVIDOR'], str(PORT)], stdout=subprocess.PIPE, text=True); srv.stdout.readline()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=os.environ.get('CHROME'))
            async def tel(nom):
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica')
                await ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}'")
                await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text + ' @ ' + os.path.basename(m.location.get('url') or '')) if m.type == 'error' else None)
                await pg.goto(URL[nom]); await pg.wait_for_timeout(300); await pg.evaluate("()=>{window.ask=()=>Promise.resolve(true);}")
                return ctx, pg, errs
            async def w(pg, ms=400): await pg.wait_for_timeout(ms)
            async def activar(pg):
                await pg.evaluate("()=>{closeSheet(true);shSettings();shSync();}"); await w(pg)
                await pg.click('[data-action=sync-on]'); await w(pg); key = await pg.inner_text('#syncKey')
                await pg.click('[data-action=sync-saved]'); await w(pg); await pg.fill('#syConf', key); await pg.click('[data-action=sync-confirm]'); await w(pg, 1500)
                await pg.evaluate("()=>closeSheet(true)"); return key
            async def unir(pg, key):
                await pg.evaluate("()=>{closeSheet(true);shSyncJoin();}"); await w(pg); await pg.fill('#syIn', key)
                await pg.evaluate("()=>syncJoin()"); await w(pg, 1800)
                e = await pg.evaluate("()=>($('syErr')||{}).textContent||''"); await pg.evaluate("()=>closeSheet(true)"); return e
            async def sinc(pg): await pg.evaluate("async()=>{await syncIdle();await syncNow();await syncIdle();}"); await w(pg, 300)
            async def codigo(pg):
                await pg.evaluate("()=>{closeSheet(true);shSettings();shSync();}"); await w(pg)
                await pg.click('[data-action=sync-pair]'); await w(pg, 2500); c = await pg.inner_text('#syncCode'); await pg.evaluate("()=>closeSheet(true)"); return c
            async def unir_codigo(pg, c):
                await pg.evaluate("()=>{closeSheet(true);shSyncJoin();}"); await w(pg); await pg.fill('#syIn', c)
                await pg.click('[data-action=sync-join-go]'); await w(pg, 3500)
                e = await pg.evaluate("()=>($('syErr')||{}).textContent||''"); await pg.evaluate("()=>closeSheet(true)"); return e
            # S1 · la bienvenida hecha en el teléfono nuevo (día 15, marca puesta) y después «Traer tus datos» con la clave: el respaldo trae el 30 sin la marca
            for nom in ('s2_estricta', 's2_normaliza'):
                ca, A, ea = await tel('vieja'); await A.evaluate(BASE, {'payday': 30}); key = await activar(A)
                cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True})
                antes = await N.evaluate(VER); err = await unir(N, key)
                res[f'S1_{nom}'] = {'antes': antes, 'error_al_unir': err, 'despues': await N.evaluate(VER), 'errores': ea + en}; await ca.close(); await cn.close()
            # S2 · los dos teléfonos con la salida 2: «Sí» en uno llega al otro
            ca, A, ea = await tel('s2_normaliza'); await A.evaluate(BASE, {'payday': 30}); key = await activar(A)
            cn, N, en = await tel('s2_normaliza'); await N.evaluate(BASE, {'payday': 15, 'diaOk': True}); await unir(N, key)
            r = {'N_al_unir': await N.evaluate(VER)}
            await A.evaluate("()=>{S.diaOk=true;save();}"); await w(A, 2600); await sinc(A); await sinc(N); r['N_despues_del_si_en_A'] = await N.evaluate(VER)
            r['errores'] = ea + en; res['S2_una_respuesta'] = r; await ca.close(); await cn.close()
            # S3 · el mismo plan con un teléfono viejo (sin la v7.67): «Sí» en el nuevo y el viejo cambia algo dos veces
            ca, A, ea = await tel('vieja'); await A.evaluate(BASE, {'payday': 30}); key = await activar(A)
            cn, N, en = await tel('s2_normaliza'); await N.evaluate(BASE, {'payday': 15, 'diaOk': True}); await unir(N, key)
            r = {'N_al_unir': await N.evaluate(VER)}
            await N.evaluate("()=>{S.diaOk=true;save();}"); await w(N, 2600); await sinc(N); r['N_despues_del_si'] = await N.evaluate(VER)
            for i in (1, 2, 3):
                await sinc(A); await A.evaluate("()=>{S.budget=S.budget+1;save();}"); await w(A, 2600); await sinc(A); await sinc(N)
                r[f'N_despues_del_cambio_{i}_en_el_viejo'] = await N.evaluate(VER)
            r['errores'] = ea + en; res['S3_con_un_telefono_viejo'] = r; await ca.close(); await cn.close()
            # S4 · un valor raro en el respaldo (una versión futura guarda diaOk = 'v2')
            for nom in ('s2_estricta', 's2_normaliza'):
                cl, L, el = await tel('libre'); await L.evaluate(BASE, {'payday': 30, 'diaOk': 'v2'}); key = await activar(L)
                cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True}); err = await unir(N, key)
                r = {'error_al_unir': err, 'N_despues_de_unir': await N.evaluate(VER)}
                # la sincronización de siempre: el plan ya unido (sin valor raro) y después la versión futura escribe 'v2'
                cl2, L2, el2 = await tel('libre'); await L2.evaluate(BASE, {'payday': 30}); key2 = await activar(L2)
                cn2, N2, en2 = await tel(nom); await N2.evaluate(BASE, {'payday': 15, 'diaOk': True}); await unir(N2, key2); r['N2_unido'] = await N2.evaluate(VER)
                await L2.evaluate("()=>{S.diaOk='v2';S.budget=S.budget+5;save();}"); await w(L2, 2600); await sinc(L2)
                await N2.evaluate("()=>{S.essentials=S.essentials+7;save();}"); await w(N2, 2600); await sinc(N2)
                r['N2_despues_del_v2'] = await N2.evaluate(VER); r['N2_recibio_el_presupuesto_nuevo'] = (r['N2_despues_del_v2']['budget'] == r['N2_unido']['budget'] + 5)
                r['L2_recibio_lo_basico_nuevo'] = await L2.evaluate("async()=>{await syncIdle();await syncNow();await syncIdle();return S.essentials;}")
                r['errores'] = el + en + el2 + en2; res[f'S4_{nom}'] = r
                for c in (cl, cn, cl2, cn2): await c.close()
            # S5 · restaurar un archivo: sin la marca, con true, con 'v2' y con false (la bienvenida hecha antes: día 15 y marca puesta)
            for nom in ('s2_estricta', 's2_normaliza'):
                r = {}
                for etq, val in (('sin_marca', None), ('true', True), ('v2', 'v2'), ('false', False)):
                    cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True})
                    out = await N.evaluate("""async(val)=>{const d=JSON.parse(JSON.stringify(Object.assign(sample(),{payday:30,onboarded:true}),restOut));delete d.diaOk;if(val!==null)d.diaOk=val;
                      const f=new File([JSON.stringify(d)],'respaldo.json',{type:'application/json'});restoreFromFile(f);await new Promise(r=>setTimeout(r,900));
                      return {toast:(document.getElementById('toast')||{}).textContent||'',payday:S.payday,diaOk:S.diaOk,tiene:Object.prototype.hasOwnProperty.call(S,'diaOk')};}""", val)
                    out['errores'] = en; r[etq] = out; await cn.close()
                res[f'S5_{nom}'] = r
            # S6 · «Traer tus datos» con un código de 10 caracteres (la salida 2) y los dos mutantes de K7, cada uno por las dos puertas
            async def por_clave(nom):
                ca, A, ea = await tel('vieja'); await A.evaluate(BASE, {'payday': 30}); key = await activar(A)
                cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True}); err = await unir(N, key)
                out = {'error_al_unir': err, 'despues': await N.evaluate(VER), 'errores': ea + en}; await ca.close(); await cn.close(); return out
            async def por_codigo(nom):
                ca, A, ea = await tel('vieja'); await A.evaluate(BASE, {'payday': 30}); await activar(A); c = await codigo(A)
                cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True}); err = await unir_codigo(N, c)
                out = {'codigo_de_10': len(c.replace('-', '')) == 10, 'error_al_unir': err, 'despues': await N.evaluate(VER), 'errores': ea + en}; await ca.close(); await cn.close(); return out
            async def por_archivo(nom):
                cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15, 'diaOk': True})
                out = await N.evaluate("""async()=>{const d=JSON.parse(JSON.stringify(Object.assign(sample(),{payday:30,onboarded:true}),restOut));delete d.diaOk;
                  const f=new File([JSON.stringify(d)],'respaldo.json',{type:'application/json'});restoreFromFile(f);await new Promise(r=>setTimeout(r,900));
                  return {toast:(document.getElementById('toast')||{}).textContent||'',payday:S.payday,diaOk:S.diaOk,tiene:Object.prototype.hasOwnProperty.call(S,'diaOk')};}""")
                out['errores'] = en; await cn.close(); return out
            res['S6_codigo_s2_normaliza'] = await por_codigo('s2_normaliza')
            # S6a · la marca fuera de S (KEY+'.diaOk', la salida 1 sin borrarla): «Traer tus datos» la deja puesta (lo que App leyó en el código)
            ca, A, ea = await tel('vieja'); await A.evaluate(BASE, {'payday': 30}); key = await activar(A)
            cn, N, en = await tel('vieja'); await N.evaluate(BASE, {'payday': 15}); await N.evaluate("()=>localStorage.setItem(KEY+'.diaOk','1')")
            err = await unir(N, key)
            res['S6a_marca_fuera_de_S_clave'] = {'error_al_unir': err, 'payday': await N.evaluate("()=>S.payday"), 'marca_afuera': await N.evaluate("()=>localStorage.getItem(KEY+'.diaOk')"), 'errores': ea + en}
            await ca.close(); await cn.close()
            # S6b · un respaldo que ya trae la marca contestada llega a un teléfono sin la marca (con la clave y con el código)
            for nom in ('s2_estricta', 's2_normaliza'):
                r = {}
                for via in ('clave', 'codigo'):
                    ca, A, ea = await tel(nom); await A.evaluate(BASE, {'payday': 30, 'diaOk': True}); key = await activar(A)
                    cn, N, en = await tel(nom); await N.evaluate(BASE, {'payday': 15})
                    err = await unir(N, key) if via == 'clave' else await unir_codigo(N, await codigo(A))
                    r[via] = {'error_al_unir': err, 'despues': await N.evaluate(VER), 'errores': ea + en}; await ca.close(); await cn.close()
                res[f'S6b_respaldo_con_marca_{nom}'] = r
            for nom in ('fuera_sh', 's2_muestra'):
                res[f'S6_mutante_{nom}'] = {'a_archivo': await por_archivo(nom), 'b_clave': await por_clave(nom), 'b_codigo': await por_codigo(nom)}
            await b.close()
    finally:
        srv.terminate()
asyncio.run(main()); shutil.rmtree(tmp)
print(json.dumps(res, ensure_ascii=False, indent=1))
