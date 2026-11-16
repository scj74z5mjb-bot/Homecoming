# Prueba del revisor · v7.66 (e7b0af2) · arma los mutantes k01 a k14, cada uno en una copia de app/. Solo lee la app original.
# Uso: python3 hacer_mutantes66.py /ruta/e7b0af2/app /ruta/salida     →  salida/kNN/ (copia de app/ con un cambio chico)
# Cada texto viejo tiene que aparecer una sola vez en index.html (regla 4); si no, se para. No imprime nada de index.html.
import os, sys, shutil, json
APP, OUT = sys.argv[1], sys.argv[2]
M = [
 ('k01', 'C4 · la fila del medio de la hoja redondea al más cercano', "day_per',{amount:money(Math.floor(free/pd.days))", "day_per',{amount:money(Math.round(free/pd.days))"),
 ('k02', 'C5 · «Por día» sale aunque no haya lo básico', "dy=e>0?dayAmount():0", "dy=dayAmount()"),
 ('k03', 'C15 · «Al ahorro» sin el redondeo de afuera (lo básico con céntimos)', "toFund=Math.round(Math.min(Math.max(0,S.essentials*3-S.fund.balance),Math.round(A*.5)))", "toFund=Math.min(Math.max(0,S.essentials*3-S.fund.balance),Math.round(A*.5))"),
 ('k04', 'C15 · «A la deuda» con el saldo sin redondear', "Math.min(Math.round(tg.balance),Math.round(rest*.7))", "Math.min(tg.balance,Math.round(rest*.7))"),
 ('k05', 'C8 · «Por día» suma el aguinaldo ÷ 12', "function dayAmount(){const free=freeCash(),", "function dayAmount(){const free=freeCash()+(aguiOk()?S.aguinaldo/12:0),"),
 ('k06', 'C8 · la hora suma el aguinaldo ÷ 12', "const hourly=()=>S.hours>0?S.salary/S.hours:0;", "const hourly=()=>S.hours>0?(S.salary+(aguiOk()?S.aguinaldo/12:0))/S.hours:0;"),
 ('k07', 'U6 · Ajustes muestra las horas por semana con piso', "isFinite(h)&&h>0?Math.round(h*12/52):null;}", "isFinite(h)&&h>0?Math.floor(h*12/52):null;}"),
 ('k08', 'U6 · Ajustes acepta hasta 120 horas', "const h=Math.round(x);if(!(h>=1&&h<=112)){const f=$('sHrs')", "const h=Math.round(x);if(!(h>=1&&h<=120)){const f=$('sHrs')"),
 ('k09', 'U6 · la bienvenida usa piso en vez de redondear las horas', "function onbHm(){const h=Math.round(onbData.hw);", "function onbHm(){const h=Math.floor(onbData.hw);"),
 ('k10', '6o.1 · «Por día» en dólares redondeado a la centena', "st=(S.cur||'₡')==='₡'?100:1;return free>0?", "st=100;return free>0?"),
 ('k11', 'C32 · guardar el aguinaldo en la hoja no le pone el año', "S.aguiYear=today().getFullYear();} /* v7.51 · R2-08 · el monto queda con su año */save();render(true);shIng(false);}", "} /* v7.51 · R2-08 · el monto queda con su año */save();render(true);shIng(false);}"),
 ('k12', '6o.2 b · la hoja guarda el día de pago con tope 30', "S.salary=v;}if(edited('sPay'))S.payday=Math.min(31,", "S.salary=v;}if(edited('sPay'))S.payday=Math.min(30,"),
 ('k13', 'C13 · la cajita del día de pago muestra el día del próximo pago, no el escrito', "cajita('ingPay','','',t('f_payday'),setVal('pay'),'')", "cajita('ingPay','','',t('f_payday'),String(paydays().next.getDate()),'')"),
 ('k14', 'U6 · el aviso «por hora» sale también con ₡500 justos', "if(hr<((S.cur||'₡')==='₡'?500:1)){onbWarnedH=true;", "if(hr<=((S.cur||'₡')==='₡'?500:1)){onbWarnedH=true;"),
]
src = open(os.path.join(APP, 'index.html'), encoding='utf-8').read(); res = []
for mid, que, a, b in M:
    n = src.count(a)
    if n != 1: sys.exit(f'{mid}: el texto viejo aparece {n} veces')
    d = os.path.join(OUT, mid); shutil.rmtree(d, ignore_errors=True); shutil.copytree(APP, d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(src.replace(a, b)); res.append({'mutante': mid, 'que': que})
json.dump(res, open(os.path.join(OUT, 'lista.json'), 'w'), ensure_ascii=False, indent=1); print(len(res), 'mutantes')
