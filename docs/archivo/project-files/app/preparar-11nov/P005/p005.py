"""p005.py · P005: «Este mes bajaste {n} h» en Progreso. Foto de hoy (v7.114) y una maqueta con la frase
en la tarjeta de las horas, debajo de «horas a casa». No cambia la app: la maqueta es una copia en /tmp con un cambio exacto.

Uso:  python p005.py [etiqueta_hoy etiqueta_con_frase]      (por defecto 1 2; K023b usa 3, 4 y 5)
Datos de ejemplo de la app (sample()), de día, 440×956. Reloj de las dos fotos que se comparan: 20 set 2026, porque los pagos del ejemplo
son de agosto y setiembre; con el reloj de hoy (11 nov) el ejemplo no tiene pagos «este mes» y la frase no saldría (se guarda esa foto aparte).
El número de la maqueta: la suma de las horas de los pagos del mes calendario, con la cuenta que ya existe (payHours: las mismas horas que
dice cada fila de «Historial de pagos» y que suman «56 h»). Las fotos de respaldo (no van a Wil) quedan en respaldo/.
"""
import asyncio, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..'))
from comun import copia, servir, abrir, ir, rotular, lado_a_lado, navegador, TMP

ET = sys.argv[1:3] if len(sys.argv) >= 3 else ['1', '2']
SET = '2026-09-20T10:00:00-06:00'
RESP = os.path.join(AQUI, 'respaldo'); os.makedirs(RESP, exist_ok=True)
FRASE = ("<div class=\"body\">${t('prog_hours')}</div>",
         "<div class=\"body\">${t('prog_hours')}</div>${(n=>n>0?`<p class=\"body\" id=\"mesH\" style=\"margin-top:10px\">Este mes bajaste ${hrs(n)}\\u00a0h.</p>`:'')"
         "((PH=>S.payments.filter(p=>p.date.slice(0,7)===localISO(today()).slice(0,7)).reduce((a,p)=>a+(PH[p.id]||0),0))(payHours()))}")
LEER = """()=>{const N=s=>String(s||'').replace(/\\s+/g,' ').trim(),PH=payHours(),ym=localISO(today()).slice(0,7),since=localISO(paydays().last),j=document.getElementById('jarHero');
  return {tarjeta:N(j.innerText),alto_tarjeta:Math.round(j.getBoundingClientRect().height),alto_pantalla:document.documentElement.scrollHeight,
    horas_a_casa:hoursFloor(),pagos:S.payments.map(p=>({fecha:p.date,total:p.total,h:PH[p.id]})),
    mes_calendario:S.payments.filter(p=>p.date.slice(0,7)===ym).reduce((a,p)=>a+(PH[p.id]||0),0),
    desde_el_dia_de_pago:S.payments.filter(p=>p.date>=since).reduce((a,p)=>a+(PH[p.id]||0),0),desde:since,
    frase:(e=>e?N(e.textContent):null)(document.getElementById('mesH'))}}"""
HIST = """()=>[...document.querySelectorAll('#sheet .row-btn')].map(r=>String(r.innerText).replace(/\\s+/g,' ').trim())"""


async def main():
    p, b = await navegador(); R = {}
    casos = [('0-hoy-reloj-11nov', None, 'hoy, 11 nov (ejemplo sin pagos este mes)', [], '2026-11-11T10:00:00-06:00'),
             ('1-hoy', ET[0], 'como está hoy · fecha: 20 set', [], SET), ('2-con-frase', ET[1], 'con la frase · fecha: 20 set', [FRASE], SET),
             ('2-con-frase-reloj-11nov', None, '', [FRASE], '2026-11-11T10:00:00-06:00')]
    for nombre, et, nota, cambios, reloj in casos:
        base = servir(copia('p005-' + nombre, cambios))
        ctx, pg, errs = await abrir(b, base, None, demo='base', reloj=reloj)
        await ir(pg, 'progress')
        R[nombre] = dict(await pg.evaluate(LEER), errores=[e for e in errs if '404' not in e])
        crudo = os.path.join(TMP, f'p005-{nombre}.png'); await pg.screenshot(path=crudo)
        if et:
            rotular(crudo, et, nota, os.path.join(AQUI, nombre + '.png'))
        elif nombre.startswith('0'):
            rotular(crudo, 'R1', 'respaldo · ' + nota, os.path.join(RESP, nombre + '.png'))
        if nombre == '2-con-frase':   # de dónde sale el número: las filas del historial
            await pg.evaluate("()=>document.querySelector('#paysRow button').click()"); await pg.wait_for_timeout(900)
            R[nombre]['historial'] = await pg.evaluate(HIST)
            crudo = os.path.join(TMP, 'p005-historial.png'); await pg.screenshot(path=crudo)
            rotular(crudo, 'R2', 'respaldo · Historial de pagos', os.path.join(RESP, 'historial-de-donde-sale.png'))
        await ctx.close()
    lado_a_lado([os.path.join(AQUI, '1-hoy.png'), os.path.join(AQUI, '2-con-frase.png')], os.path.join(AQUI, 'hoy-y-con-frase.jpg'))
    json.dump(R, open(os.path.join(AQUI, 'medidas.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(R, ensure_ascii=False, indent=1))
    await b.close(); await p.stop()

asyncio.run(main())
