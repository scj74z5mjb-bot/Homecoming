# Prueba del revisor · v7.66 (e7b0af2) · el borde del aviso «por hora» de la bienvenida (6o.3, U6 5; spec: «si una hora saldría en menos de ₡500 (o $1)»).
# Uso: V766=/ruta/e7b0af2/app/index.html CHROME=… python3 r66_aviso.py      Solo lee la app. Recorre la bienvenida tocando la pantalla.
# Con la hora justo en ₡500 (o $1) no hay aviso y se pasa a la revelación; con un colón (o un dólar) menos de ingreso, sale el aviso y se queda en el paso 5.
import os, sys, json, math
from playwright.sync_api import sync_playwright
V766 = os.environ['V766']; R = lambda x: math.floor(x + 0.5)
# (nombre, moneda, ingreso, horas: 'nose' o la tarjeta, ¿aviso?)
CASOS = [('500_justos_no_se', '₡', 86500, 'nose', False), ('499_99_no_se', '₡', 86499, 'nose', True),
         ('500_justos_48h', '₡', 104000, 48, False), ('499_99_48h', '₡', 103999, 48, True),
         ('1_dolar_justo', '$', 173, 'nose', False), ('0_99_dolar', '$', 172, 'nose', True)]
out = {'casos': 0, 'ok': 0, 'mal': [], 'errores': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for nom, cur, sal, hw, aviso in CASOS:
        ctx = b.new_context(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page()
        pg.on('pageerror', lambda e: out['errores'].append([nom, str(e)])); pg.on('console', lambda m: m.type == 'error' and out['errores'].append([nom, m.text]))
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(500)
        if cur != '₡': pg.evaluate("([c])=>{S.cur=c;save(true);render(true)}", [cur]); pg.wait_for_timeout(300)
        mal = []
        pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
        if pg.locator('#onbName').count(): pg.fill('#onbName', 'Ana'); pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
        for x in (500000 if cur == '₡' else 1000, 15000 if cur == '₡' else 30, sal):
            pg.fill('#onbIn', str(x)); pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
        if pg.evaluate("()=>onbStep") != 5: mal.append(['no_llega_al_paso_5'])
        if hw == 'nose': pg.click('[data-action="onb-h-skip"]')
        else: pg.click(f'[data-action="onb-hw"][data-h="{hw}"]'); pg.wait_for_timeout(200); pg.click('[data-action="onb-next"]')
        pg.wait_for_timeout(500)
        st = pg.evaluate("()=>({s:onbStep,err:(document.querySelector('#onbErr')||{}).textContent||'',cur:S.cur,sal:onbData.sal,hm:onbHm()})")
        hm = 173 if hw == 'nose' else R(hw * 52 / 12); hr = sal / hm
        esp = pg.evaluate("([hr])=>t('ob_warn_low',{hourly:money(hr)})", [hr]) if aviso else ''
        if st['cur'] != cur or st['sal'] != sal or st['hm'] != hm: mal.append(['armado', st, cur, sal, hm])
        if aviso and (st['s'] != 5 or st['err'] != esp): mal.append(['debia_avisar', st, esp])
        if not aviso and (st['s'] != 6 or st['err']): mal.append(['no_debia_avisar', st])
        out['casos'] += 1
        if mal: out['mal'].append([nom, mal])
        else: out['ok'] += 1
        ctx.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
