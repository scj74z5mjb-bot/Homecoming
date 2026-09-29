# v7.44 · regla 6 ante datos de otro teléfono (spec 6j, cri-03): casos REALES de inyección por el respaldo cifrado y por «Restaurar» (usa assert).
# Teléfono A (atacante, tiene la clave o manda un código) sube un plan con datos maliciosos al servidor local (servidor/local.mjs).
# Teléfono B (víctima) se conecta desde la bienvenida con el código, o ya estaba conectado y recibe el cambio.
# Cada carga útil llama __h('nombre'); se anota en qué pantalla estaba B. Con v7.43 se ejecutan 6; tiene que dar 0.
# La misma app con datos válidos da el mismo HTML que antes del arreglo (se revisó aparte al hacerlo).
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
            ctx.add_init_script(f"window.HC_API='{API}';" + HOOK)
            pg = ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto(APP); pg.wait_for_timeout(300)
            return ctx, pg

        def step(pg, name, js=None, ms=250):
            pg.evaluate(f"window.__step={json.dumps(name)}")
            if js: pg.evaluate(js)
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
        R['1_cur_hits'] = hits(B)
        ca.close(); cb.close()

        # 2) id de deuda con comillas: sale de data-id="…" en «Este mes» de Hoy
        bad = 'x">' + img('id') + '<b x="'
        ca, A, code = atacante("const o=S.debts[0].id,n=%s;S.debts[0].id=n;S.payments.forEach(p=>{if(p.debt===o)p.debt=n;});" % json.dumps(bad))
        cb, B = victima_une(code)
        R['2_id_hits'] = hits(B)
        R['2_id_dataset_roto'] = B.evaluate("[...document.querySelectorAll('[data-action=dhist]')].map(x=>x.dataset.id).filter(x=>x&&x.length<5)")
        ca.close(); cb.close()

        # 3) fecha de un pago con HTML: Progreso (historial) y la hoja de la deuda (fmtLong)
        ca, A, code = atacante("S.payments[0].date=%s;" % json.dumps(img('fecha')))
        cb, B = victima_une(code)
        step(B, 'Progreso', "document.querySelector('.tabs [data-tab=progress]').click()", 600)
        step(B, 'hoja historial', "document.querySelector('#view [data-p=p1]').click()", 600)
        R['3_fecha_hits'] = hits(B)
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
        ca.close(); cb.close()

        # 5) el código para conectar trae una «clave de rescate» con HTML: Ajustes → Ver mi clave de rescate
        ca, A, code = atacante("", r_js=json.dumps(img('clave')))
        cb, B = victima_une(code)
        R['5_clave_joined'] = B.evaluate("!!SY&&!!SY.r&&SY.r.length")
        R['5_clave_syErr'] = B.evaluate("(($('syErr')||{}).textContent)||''") if B.evaluate("sheetOpen()") else '(no sheet)'
        if R['5_clave_joined']:
            step(B, 'Ajustes', "shSettings()", 300)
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

        R['errores_de_pagina'] = errs[:8]
        b.close()
finally:
    srv.kill()
print(json.dumps(R, ensure_ascii=False, indent=1))
malos = [k for k, v in R.items() if k.endswith('_hits') and v] + (['errores_de_pagina'] if R.get('errores_de_pagina') else [])
if R.get('5_clave_joined'): malos.append('5_clave_joined')   # una clave de rescate con HTML no se acepta
if not R.get('1_cur_joined'): malos.append('1_cur_joined')   # control: con una moneda rara igual se conecta
assert not malos, malos
