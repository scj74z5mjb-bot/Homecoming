# v7.44 · regla 6 ante datos de otro teléfono (spec 6j, cri-03): casos REALES de inyección por el respaldo cifrado y por «Restaurar» (usa assert).
# Teléfono A (atacante, tiene la clave o manda un código) sube un plan con datos maliciosos al servidor local (servidor/local.mjs).
# Teléfono B (víctima) se conecta desde la bienvenida con el código, o ya estaba conectado y recibe el cambio.
# Cada carga útil llama __h('nombre'); se anota en qué pantalla estaba B. Con v7.43 se ejecutan 6; tiene que dar 0.
# La misma app con datos válidos da el mismo HTML que antes del arreglo (se revisó aparte al hacerlo).
# v7.45 · lo que llega se valida: un plan con __proto__, un pago sin fecha válida o un archivo con un idioma raro no se aplican ni tumban
# la app; un plan bueno después vuelve a entrar; un monto de 400 dígitos no queda infinito.
import os, sys, json, subprocess, time, tempfile
from playwright.sync_api import sync_playwright

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
APP = 'file://' + RAIZ + '/app/index.html'
CHROME = os.environ.get('CHROME') or None
PORT = 8870
API = f'http://127.0.0.1:{PORT}'
HOOK = "window.__hits=[];window.__step='carga';window.__h=n=>{window.__hits.push(n+'@'+window.__step);};"

def img(n):
    return f"<img src=x onerror=\"__h('{n}')\">"

R = {}
srv = subprocess.Popen(['node', RAIZ + '/servidor/local.mjs', str(PORT)], stdout=subprocess.PIPE, text=True)
assert 'listo' in srv.stdout.readline()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        errs = []

        def tel():
            ctx = b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica')
            ctx.add_init_script(f"window.HC_RESPALDO=true;window.HC_API='{API}';" + HOOK)  # v7.62 · U1: respaldo encendido
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(APP); pg.wait_for_timeout(300)
            return ctx, pg

        def step(pg, name, js=None, ms=250):
            pg.evaluate(f"window.__step={json.dumps(name)}")
            if js:
                try: pg.evaluate(js)
                except Exception: pass   # v7.45: si el plan malo no se conectó, la pantalla que busca no existe
            pg.wait_for_timeout(ms)

        def atacante(mut_js, r_js='b32(rnd(20))'):
            """A arma el plan (sample + cambios), activa el respaldo con la clave r y crea un código para conectar."""
            ca, A = tel()
            code = A.evaluate("""async (mut)=>{S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};
              (new Function(mut))();save(true);
              SY={r:%s,ver:null,base:null};syncSave();await syncNow();
              if(!SY||!SY.ver)return 'ERR '+syncMsg;
              const code=[...rnd(10)].map(x=>B32[x&31]).join(''),P=await pairKey(code);
              const q=await syncReq('PUT','/p/'+P.pid,await seal(P.key,{r:SY.r},P.pid));return q.s===201?code:'ERR pair '+q.s;}""" % r_js, mut_js)
            return ca, A, code

        def victima_une(code):
            cb, B = tel()
            step(B, 'bienvenida')
            B.click('[data-action=sync-join]'); B.wait_for_timeout(300)
            B.fill('#syIn', code)
            step(B, 'unirse→Hoy', "document.querySelector('[data-action=sync-join-go]').click()", 4000)
            return cb, B

        def hits(pg):
            return pg.evaluate("window.__hits.slice()")

        # 1) S.cur con HTML: se ejecuta al entrar a Hoy (money() lo pega sin esc)
        ca, A, code = atacante("S.cur=%s;" % json.dumps(img('cur')))
        cb, B = victima_une(code)
        R['1_cur_code'] = code[:3] + '…'
        R['1_cur_joined'] = B.evaluate("S.onboarded===true&&!!SY")
        R['1_cur_rechazado_al_conectar'] = not R['1_cur_joined'] and 'no existe' in B.evaluate("(($('syErr')||{}).textContent)||''")
        R['1_cur_hits'] = hits(B)
        ca.close(); cb.close()

        # 2) id de deuda con comillas: sale de data-id="…" en «Este mes» de Hoy
        bad = 'x">' + img('id') + '<b x="'
        ca, A, code = atacante("const o=S.debts[0].id,n=%s;S.debts[0].id=n;S.payments.forEach(p=>{if(p.debt===o)p.debt=n;});" % json.dumps(bad))
        cb, B = victima_une(code)
        R['2_id_hits'] = hits(B)
        R['2_id_rechazado'] = not B.evaluate("!!SY")
        R['2_id_dataset_roto'] = B.evaluate("[...document.querySelectorAll('[data-action=dhist]')].map(x=>x.dataset.id).filter(x=>x&&x.length<5)")
        ca.close(); cb.close()

        # 3) fecha de un pago con HTML: Progreso (historial) y la hoja de la deuda (fmtLong)
        ca, A, code = atacante("S.payments[0].date=%s;" % json.dumps(img('fecha')))
        cb, B = victima_une(code)
        step(B, 'Progreso', "document.querySelector('.tabs [data-tab=progress]').click()", 600)
        step(B, 'hoja historial', "(document.querySelector('#view [data-p=p1]')||(shPays(),document.querySelector('#paysList [data-p=p1]'))).click()", 600)  # v7.52 · Progreso B: en la pantalla quedan los tres últimos pagos; p1 puede estar en «Ver los N pagos»
        R['3_fecha_hits'] = hits(B)
        R['3_fecha_rechazado'] = not B.evaluate("!!SY")
        ca.close(); cb.close()

        # 4) S.method con comillas: data-m del paso 4 de «Revisar mi plan»
        ca, A, code = atacante("S.method=%s;" % json.dumps('"><img src=x onerror="__h(\'method\')">'))
        cb, B = victima_une(code)
        R['4_method_hits_hoy'] = hits(B)
        step(B, 'Deudas', "document.querySelector('.tabs [data-tab=debts]').click()", 500)
        step(B, 'Revisar mi plan', "document.querySelectorAll('#view [data-action=wiz-open]')[0].click()", 500)
        for i in range(4):
            step(B, f'paso {i+1}→{i+2}', "document.querySelector('.wiz [data-action=wiz-next]').click()", 500)
        R['4_method_paso'] = B.evaluate("wiz&&wiz.step")
        R['4_method_hits'] = hits(B)
        R['4_method_rechazado'] = not B.evaluate("!!SY")
        ca.close(); cb.close()

        # 5) el código para conectar trae una «clave de rescate» con HTML: Ajustes → Ver mi clave de rescate
        ca, A, code = atacante("", r_js=json.dumps(img('clave')))
        cb, B = victima_une(code)
        R['5_clave_joined'] = B.evaluate("!!SY&&!!SY.r&&SY.r.length")
        R['5_clave_syErr'] = B.evaluate("(($('syErr')||{}).textContent)||''") if B.evaluate("sheetOpen()") else '(no sheet)'
        if R['5_clave_joined']:
            step(B, 'Ajustes', "shSettings();shSync()", 300)
            step(B, 'Ver mi clave', "document.querySelector('[data-action=sync-show]').click()", 500)
        R['5_clave_hits'] = hits(B)
        ca.close(); cb.close()

        # 6) B ya estaba conectado con datos limpios; después A cambia el gasto del año (fecha pagada con HTML) y el aguinaldo.
        ca, A, code = atacante("")
        cb, B = victima_une(code)
        R['6_antes'] = hits(B)
        A.evaluate("""async (x)=>{S.yearly[0].paid=x.f;S.aguinaldo=x.a;save(true);await syncNow();}""",
                   {'f': img('pagado'), 'a': '"><img src=x onerror="__h(\'agui\')">'})
        step(B, 'vuelve a la app (visibilitychange→syncNow)', "document.dispatchEvent(new Event('visibilitychange'))", 1500)
        step(B, 'Tu plata', "document.querySelector('.tabs [data-tab=savings]').click()", 500)
        step(B, 'hoja gasto del año', "document.querySelector('#view [data-action=yearly-view]').click()", 500)
        R['6_merge_hits'] = hits(B)
        R['6_merge_aguinaldo'] = B.evaluate("typeof S.aguinaldo")
        ca.close(); cb.close()

        # 7) Restaurar desde archivo: el log del ahorro con una fecha con HTML
        cc, C = tel()
        C.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};save(true);render()")
        d = C.evaluate("(()=>{const d=sample();d.onboarded=true;d.toured=true;d.tips={today:1,debts:1,money:1,progress:1};return d;})()")
        d['fund']['log'][0]['date'] = img('ahorro')
        f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False)
        json.dump(d, f); f.close()
        step(C, 'Ajustes→Restaurar', "shSettings()", 300)
        C.set_input_files('#restoreFile', f.name); C.wait_for_timeout(400)
        step(C, 'confirmar restaurar', "document.querySelector('#confirmYes').click()", 500)
        step(C, 'Tu plata', "document.querySelector('.tabs [data-tab=savings]').click()", 500)
        step(C, 'Ver entradas y salidas', "document.querySelector('#view [data-action=fund-log]').click()", 500)
        R['7_restaurar_hits'] = hits(C)
        os.unlink(f.name)
        cc.close()

        # 8–9) v7.45 · el otro teléfono (con la clave) sube a mano un plan dañado: con __proto__, y con un pago sin fecha válida
        ca, A, code = atacante("")
        cb, B = victima_une(code)
        EMP = """async (evil)=>{const K=await syncKeys(SY.r),g=await syncReq('GET','/v/'+K.vid,null,K.tok),o=JSON.parse(evil);
          const p=await syncReq('PUT','/v/'+K.vid,Object.assign({base:g.d.ver},await seal(K.key,o,K.vid)),K.tok);return p.s;}"""
        base = json.loads(A.evaluate("JSON.stringify(shared())"))
        malo = json.dumps(base, ensure_ascii=False).replace('{', '{"__proto__":{"cur":' + json.dumps(img('proto')) + ',"extra":1},', 1)
        R['8_subio_proto'] = A.evaluate(EMP, malo)
        step(B, 'llega __proto__', "(async()=>{while(syncBusy)await new Promise(r=>setTimeout(r,20));await syncNow();render()})()", 1500)
        R['8_proto_hits'] = hits(B)
        R['8_proto_no_entra'] = B.evaluate("S.cur==='₡'&&Object.getPrototypeOf(S)===Object.prototype&&S.extra===undefined&&syncMsg==='err'")
        b2 = dict(base); b2['payments'] = [dict(base['payments'][0], date=123)] + base['payments'][1:]
        R['9_subio_fecha'] = A.evaluate(EMP, json.dumps(b2, ensure_ascii=False))
        n0 = len(errs)
        step(B, 'llega fecha mala', "(async()=>{while(syncBusy)await new Promise(r=>setTimeout(r,20));await syncNow();for(const x of ['today','debts','savings','progress']){tab=x;render();}})()", 1500)
        R['9_fecha_no_tumba'] = B.evaluate("typeof S.payments[0].date==='string'&&!!document.querySelector('#view')&&syncMsg==='err'") and len(errs) == n0
        R['9_subio_bueno'] = A.evaluate(EMP, json.dumps(dict(base, salary=1234567), ensure_ascii=False))
        step(B, 'llega uno bueno', "(async()=>{while(syncBusy)await new Promise(r=>setTimeout(r,20));await syncNow();})()", 1500)
        R['9_bueno_vuelve_a_entrar'] = B.evaluate("S.salary===1234567&&syncMsg===''")
        # 11) un monto de 400 dígitos no queda infinito
        B.evaluate("shIng(true);$('sSal').value='9'.repeat(400);document.querySelector('[data-action=ing-save]').click()")   # 16a (6l Q): la hoja chica del salario; v7.66 · spec 6o.2 b: sus campos (shIng(true), detrás de «Cambiar») y su «Guardar» (ing-save)
        R['11_monto_infinito'] = B.evaluate("isFinite(S.salary)&&S.salary===1234567")
        # v7.116 · 6bu.6 (Wil, b2-3): 400 nueves no caben en el rango del salario (₡10,000 a ₡50,000,000): además de no guardarse, sale `sal_range` en el `toast` (6bu.2 c)
        R['11_sal_range'] = B.evaluate("(()=>{const e=$('toast');return !!e&&e.classList.contains('on')&&e.textContent.trim()==='Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.'})()")
        ca.close(); cb.close()

        # 10) v7.45 · restaurar un archivo con un idioma que no existe: dice que no es un respaldo y la app sigue (también al recargar)
        cc, C = tel()
        C.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};save(true);render()")
        d = C.evaluate("(()=>{const d=sample();d.onboarded=true;d.lang='xx';return d;})()")
        f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False)
        json.dump(d, f); f.close()
        n0 = len(errs)
        step(C, 'Ajustes→Restaurar idioma raro', "shSettings()", 300)
        C.set_input_files('#restoreFile', f.name); C.wait_for_timeout(500)
        R['10_dice_que_no_es_respaldo'] = 'no es un respaldo' in C.evaluate("$('toast').textContent") and not C.evaluate("askOpen()")
        C.reload(); C.wait_for_timeout(400)
        R['10_sigue_al_recargar'] = C.evaluate("S.lang==='es'&&!!document.querySelector('#view')") and len(errs) == n0
        os.unlink(f.name)
        cc.close()

        # 12) segunda capa: aunque un dato malo ya esté adentro (sin pasar por la validación), esc() no deja que se ejecute
        cd, Dp = tel()
        Dp.evaluate("""(x)=>{S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};
          S.cur=x.a;S.debts[1].id=x.b;S.payments.forEach(p=>{if(p.debt==='d2')p.debt=x.b;});S.payments[0].date=x.c;S.aguinaldo=x.d;S.method=x.e;S.debts[0].apr=x.f;S.debts[0].due=x.g;S.yearly[0].paid=x.h;save(true);render();}""",
            {'a': img('c_cur'), 'b': 'x">' + img('c_id') + '<b x="', 'c': img('c_fecha'), 'd': '"><img src=x onerror="__h(\'c_agui\')">',
             'e': '"><img src=x onerror="__h(\'c_method\')">', 'f': img('c_apr'), 'g': img('c_due'), 'h': img('c_pagado')})
        for x in ['today', 'debts', 'savings', 'progress']:
            step(Dp, 'capa2 ' + x, f"document.querySelector('.tabs [data-tab={x}]').click()", 400)
        for h in ["shDebt('d1')", "shHist('d1')", "shSettings()", "shYearlyView(S.yearly[0].id)", "wizOpen();for(let i=0;i<4;i++)wizNext()"]:
            step(Dp, 'capa2 ' + h, "closeSheet(true);" + h, 400)
        R['12_capa2_hits'] = hits(Dp)
        cd.close()

        # 13) v7.46 · lo que encontró la verificación de v7.45
        ce, E = tel()
        E.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};save(true);render()")
        R['13_validador'] = E.evaluate("""(x)=>{const b=shared(),c=o=>JSON.parse(JSON.stringify(o)),v=f=>{const o=c(b);f(o);return okShared(o);};return{
          tipo_con_html:v(o=>o.debts[0].type=x.t), id_constructor:v(o=>o.payments[0].debt='constructor'), id_tostring:v(o=>o.debts[0].id='toString'),
          fecha_a_mano:v(o=>o.payments[0].date='29/09/2026'), moneda_futura:v(o=>o.cur='Q'), camino_futuro:v(o=>o.method='mixto'),
          moneda_html:v(o=>o.cur='<b>'), bueno:okShared(b)};}""", {'t': 'card"><img src=x onerror="__h(\'tipo\')">'})
        R['13_validador_ok'] = R['13_validador'] == {'tipo_con_html': False, 'id_constructor': False, 'id_tostring': False, 'fecha_a_mano': True,
                                                     'moneda_futura': True, 'camino_futuro': True, 'moneda_html': False, 'bueno': True}
        # T2 segunda capa y T1 con el dato ya adentro: nada se ejecuta y las pestañas no quedan en blanco
        E.evaluate("""(t)=>{S.debts[0].type=t;const h=new Date().toISOString().slice(0,10);S.payments.push({id:'px',debt:'constructor',date:h,total:1000,interest:0,ins:0});save(true);render();}""",
                   'card"><img src=x onerror="__h(\'tipo\')">')
        for x in ['today', 'debts', 'savings']:
            step(E, 't1 ' + x, f"document.querySelector('.tabs [data-tab={x}]').click()", 400)
            R['13_t1_no_en_blanco_' + x] = E.evaluate("document.getElementById('view').innerText.trim().length>20")
        step(E, 't2 hoja', "closeSheet(true);shDebt(S.debts[0].id)", 400)
        R['13_t2_hits'] = hits(E)
        ce.close()
        # B1) un dato viejo propio (nombre null) ya no traba el respaldo del mismo teléfono
        cf, F = tel()
        F.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};S.debts[0].name=null;save(true);render()")
        R['13_b1'] = F.evaluate("""async()=>{SY={r:b32(rnd(20)),ver:null,base:null};syncSave();await syncNow();const a=syncMsg;S.salary=1500001;save(true);await syncNow();const b=syncMsg;S.salary=1500002;save(true);await syncNow();return [a,b,syncMsg,SY.ver];}""")
        cf.close()

        R['errores_de_pagina'] = errs[:8]
        b.close()
finally:
    srv.kill()
print(json.dumps(R, ensure_ascii=False, indent=1))
malos = [k for k, v in R.items() if k.endswith('_hits') and v] + (['errores_de_pagina'] if R.get('errores_de_pagina') else [])
if R.get('5_clave_joined'): malos.append('5_clave_joined')   # una clave de rescate con HTML no se acepta
malos += [k for k in ('1_cur_rechazado_al_conectar','2_id_rechazado','3_fecha_rechazado','4_method_rechazado') if R.get(k) is not True]   # v7.45: el plan malo no se conecta
malos += [k for k in ('8_proto_no_entra','9_fecha_no_tumba','9_bueno_vuelve_a_entrar','10_dice_que_no_es_respaldo','10_sigue_al_recargar','11_monto_infinito','11_sal_range') if R.get(k) is not True]   # v7.116 · 6bu.6: 11_sal_range
malos += [k for k in ('8_subio_proto','9_subio_fecha','9_subio_bueno') if R.get(k) != 200]
malos += [k for k,v in R.items() if k.startswith('13_t1_') and v is not True]
if R.get('13_validador_ok') is not True: malos.append('13_validador_ok')
if (R.get('13_b1') or [None])[:3] != ['','','']: malos.append('13_b1')
assert not malos, malos
