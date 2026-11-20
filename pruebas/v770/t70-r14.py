"""t70-r14 · spec 6q.2 R14 (T14 A, T15 A, T16 A; H1, H4, H8) y R6/R17: PRO apagado, ejemplos, «Borrar todo» y archivos.

  - Cargar un ejemplo con el PRO prendido: la lista vacía, la quincena sin anotar y prendido; con el PRO apagado o sin S.pro, sigue apagado.
  - H8: con gastos anotados y los datos del ejemplo sin cambiar (demoSig = dataSig), «Datos de ejemplo» pregunta antes; sin gastos, no pregunta.
  - dataSig no cambia al anotar un gasto (S.pro no está en dataSig, 70-Q14).
  - «Borrar todo»: sin gastos y apagado (desde el 20 nov, spec 6v8.45: sin gastos y prendido).
  - Prender y apagar el PRO no cambia freeCash(), las horas de Hoy ni monthParts() (R6).
Al día con 6u (v7.80):
  - B1c: cargar un ejemplo con el PRO prendido deja los nombres y los colores de los grupos y pone los montos en 0 (B0: la tarjeta vuelve a pedir repartir);
  - R17 cambia con 4B (6u.3: «Lo que te queda y Hoy ya no son siempre free»): con el PRO prendido, grupos guardados y algo en «Otros», «Por día» (dayAmount) baja con
    free − G (B7); con el PRO apagado, o sin grupos, es el de siempre. freeCash(), monthParts() y las horas siguen sin moverse (R6);
  - 6ad.2 (v7.87, «anotar gratis»; reemplaza B1d): con salario y lo básico, «Por día» baja con free − G también con el PRO apagado o sin grupos; con los
    mismos gastos G es el mismo con el PRO prendido (con grupos válidos), sin grupos y apagado (el invariante de 6ad.2); sin S.pro no hay gastos y G = 0;
  - los gastos llevan los k nuevos (B3).
Falla con la v7.70.4 (no hay bgState: ni grupos, ni free − G, ni los k nuevos: sus gastos no valen). Mutantes: m36 (loadDemo deja los gastos), m37 (H8 sin mirar
los gastos), b08 (cargar un ejemplo borra los nombres y colores de los grupos), b09 (dayAmount sin restar G).
"""
import datetime, json
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, abrir_ajustes, esperar, confirmacion_abierta, M

D = datetime.date
H = D(2026, 10, 20)
GS = [gasto(1, '2026-10-18', 4000, 'gustos'), gasto(2, '2026-10-19', 9000, 'comida')]
PERSONAL = [dict(x, n=n, c=c) for x, n, c in zip(M.repartir(800000), ['Mi casa', '', 'Bus', '', 'Cine'], ['violeta', 'verde', 'dorado', 'celeste', 'rosado'])]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    await poner(pg, est_pro(GS, q={'on': True, 'a': 700000}, grp=PERSONAL))
    has = await pg.evaluate("()=>typeof proList==='function'&&typeof bgState==='function'")
    R['ok_hay'] = has
    if has:
        R['info_demo_on'] = await pg.evaluate("()=>{loadDemo('base');return [S.pro,bgState().ok,bgState().G];}")
        # B1c: la lista vacía, prendido, la quincena sin anotar; los 5 grupos con el mismo nombre y color y el monto en 0 (y por eso la tarjeta pide repartir, B0)
        p, ok_, g_ = R['info_demo_on']
        R['ok_demo_on'] = (p['on'] is True and p['g'] == [] and p['q'] == {'on': False, 'a': 0}
                           and [(x['id'], x['n'], x['c'], x['a']) for x in p['grp']] == [(x['id'], x['n'], x['c'], 0) for x in PERSONAL] and ok_ is False and g_ == 0)
        R['info_demo_off'] = await pg.evaluate("()=>{S.pro={on:false,g:[{id:'a',d:'2026-10-19',a:5,k:'otros',m:'',src:'mano'}],q:{on:true,a:5}};loadDemo('base');return [S.pro===undefined?'sin':S.pro,proOn(),proList().length];}")
        R['ok_demo_off'] = R['info_demo_off'][1:] == [False, 0]
        R['info_demo_sin'] = await pg.evaluate("()=>{delete S.pro;loadDemo('base');return [S.pro===undefined?'sin':S.pro,proOn()];}")
        R['ok_demo_sin'] = R['info_demo_sin'] == ['sin', False]
        # dataSig no mira S.pro
        R['ok_firma'] = await pg.evaluate("()=>{const a=dataSig();S.pro={on:true,g:[],q:{on:false,a:0}};proAdd(1000,'gustos','X','mano');return a===dataSig();}")
        # H8: con gastos y el ejemplo sin cambiar, pregunta; sin gastos, no
        await pg.evaluate("()=>{S.demoSig=dataSig();save();}")
        await abrir_ajustes(pg)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 650)
        await pg.click('#sheet [data-action=demo-load][data-k="base"]'); await esperar(pg, 600)
        R['ok_h8_pregunta'] = await confirmacion_abierta(pg)
        no = pg.locator('[data-action=confirm-no]')
        if R['ok_h8_pregunta'] and await no.count() and await no.first.is_visible():
            await no.first.click(); await esperar(pg, 500)
        await poner(pg, est_pro([]))
        await pg.evaluate("()=>{S.demoSig=dataSig();save();}")
        await abrir_ajustes(pg)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 650)
        await pg.click('#sheet [data-action=demo-load][data-k="base"]'); await esperar(pg, 700)
        R['ok_h8_sin_gastos'] = not await confirmacion_abierta(pg) and await pg.evaluate("()=>proOn()&&proList().length===0")
        # R6 y R17: prender y apagar no cambia nada fuera del PRO
        # R6 (free, monthParts y horas) no se mueve; R17 (6u.3, 4B): «Por día» baja con free − G. 6ad.2 (antes: solo con el PRO prendido y los grupos
        # guardados, B1d): con tarjeta baja igual con el PRO apagado (pa) y prendido sin grupos (pbb); el invariante de 6ad.2 pide el mismo G = ₡50,000
        # (lo de «Otros») en los tres; sin S.pro (pc) no hay nada anotado y G = 0
        await poner(pg, est_pro([], on=False, q={'on': True, 'a': 300000}, grp=None))
        R['info_igual'] = await pg.evaluate("""(grp)=>{const f=()=>JSON.stringify([freeCash(),monthParts(),typeof totalHours==='function'?totalHours():null]),
          pd=()=>({free:freeCash(),day:dayAmount(),G:bgState().G,ok:bgState().ok});
          S.pro={on:false,g:[{id:'a',d:localISO(),a:50000,k:'otros',m:'',src:'mano'}],q:{on:true,a:300000},grp};const a=f(),pa=pd();
          S.pro.on=true;const b=f(),pb=pd();delete S.pro.grp;const bb=f(),pbb=pd();delete S.pro;const c=f(),pc=pd();return {a:a===b&&b===bb&&bb===c,pa,pb,pbb,pc};}""", M.repartir(800000))
        i_ = R['info_igual']
        st_ = lambda free, G: (free - G) // 30 // 100 * 100 if free - G > 0 else 0
        R['ok_igual'] = i_['a'] is True
        R['ok_por_dia_con_G'] = (i_['pb']['ok'] is True and i_['pb']['G'] == 50000 and i_['pb']['day'] == st_(i_['pc']['free'], 50000)
                                 and i_['pc']['day'] == st_(i_['pc']['free'], 0) and i_['pb']['day'] < i_['pc']['day']
                                 # 6ad.2: antes pa, pbb y pc tenían el «Por día» de siempre y G = 0; ahora pa y pbb restan lo mismo que pb
                                 and i_['pa']['ok'] is False and i_['pbb']['ok'] is False
                                 and i_['pa']['G'] == i_['pbb']['G'] == i_['pb']['G'] == 50000 and i_['pa']['day'] == i_['pbb']['day'] == i_['pb']['day']
                                 and i_['pc']['G'] == 0)
        # «Borrar todo»
        await poner(pg, est_pro([gasto(9, '2026-10-20', 5)], q={'on': True, 'a': 5}, grp='auto'))
        await abrir_ajustes(pg)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 650)
        await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 500)
        await pg.click('[data-action=confirm-yes]'); await esperar(pg, 1500)
        R['info_borrar'] = await pg.evaluate("()=>[proOn(),proList().length,(()=>{try{const v=JSON.parse(localStorage.getItem(KEY)||'{}');return v.pro===undefined?'sin':v.pro;}catch(e){return 'x';}})()]")
        # 20 nov (spec 6v8.45 punto 1, sin PRO): después de «Borrar todo» el PRO vuelve prendido y sin gastos; antes se pedía apagado
        R['ok_borrar'] = R['info_borrar'][:2] == [True, 0] and (R['info_borrar'][2] == 'sin' or R['info_borrar'][2].get('g') == [])
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r14', caso)
