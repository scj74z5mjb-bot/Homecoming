import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R6-09 (docs/investigacion/2026-09-30/revision-codigo/R6.md): la columna de horas del CSV
# salía con decimal y punto («14.4») y con salario 0 decía «Infinity». Ahora sale de payHours():
# enteras, la suma cuadra con hoursFloor() y con salario 0 la celda va vacía. Falla con v7.50.
# No toca separador ni encabezados (decisión de Wilmer, R3-07).
import asyncio,json,re
from playwright.async_api import async_playwright

# lee el CSV tal como lo escribe csv(): campos entre comillas separados por coma
def filas(texto):
  out=[]
  for ln in texto.split('\n'):
    out.append([c[1:-1].replace('""','"') for c in re.findall(r'"(?:[^"]|"")*"',ln)])
  return out

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    # un pago que no da horas enteras, para que el caso no dependa del ejemplo
    await pg.evaluate("shPay(S.debts[0].id,123456)"); await pg.wait_for_timeout(350)
    await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)

    # 1 · horas enteras, iguales a las de la app, y la suma cuadra con hoursFloor()
    texto=await pg.evaluate("csv()")
    F=filas(texto); cab,cuerpo=F[0],F[1:]
    esperado=await pg.evaluate("(()=>{const PH=payHours();return S.payments.slice().sort((a,b)=>a.date.localeCompare(b.date)).map(p=>PH[p.id]||0)})()")
    piso=await pg.evaluate("hoursFloor()")
    exacto=await pg.evaluate("S.payments.map(p=>principalOf(p)/hourly())")
    col=[f[6] for f in cuerpo]
    R['r6_09']={'pagos':len(cuerpo),'columnas':len(cab),'horas_csv':col,'horas_app':esperado,'hoursFloor':piso,'suma_csv':sum(int(x) for x in col if x.isdigit()),'alguna_no_entera':any(abs(x-round(x))>1e-6 for x in exacto)}
    assert len(cuerpo)>=2 and len(cab)==7 and all(len(f)==7 for f in cuerpo),R['r6_09']
    assert R['r6_09']['alguna_no_entera'],R['r6_09']   # si todas fueran enteras, la prueba no probaría nada
    assert all(re.fullmatch(r'\d+',x) for x in col),R['r6_09']   # enteras, sin punto ni coma
    assert [int(x) for x in col]==esperado,R['r6_09']
    assert R['r6_09']['suma_csv']==piso,R['r6_09']
    assert not re.search(r'Infinity|NaN|undefined',texto),R['r6_09']

    # 2 · con salario 0 no sale «Infinity» ni «NaN»: la celda va vacía
    await pg.evaluate("S.salary=0;save()")
    texto0=await pg.evaluate("csv()")
    F0=filas(texto0); col0=[f[6] for f in F0[1:]]
    R['r6_09_salario0']={'horas_csv':col0,'infinity':'Infinity' in texto0,'nan':'NaN' in texto0}
    assert len(F0[0])==7 and all(len(f)==7 for f in F0[1:]),R['r6_09_salario0']
    assert not re.search(r'Infinity|NaN|undefined',texto0),R['r6_09_salario0']
    assert all(x=='' for x in col0),R['r6_09_salario0']

    # 3 · lo demás no cambia: separador coma, mismo encabezado en ES y EN
    R['r6_09_encabezado']={'es':cab}
    await pg.evaluate("S.salary=950000;S.lang='en';save();render()"); await pg.wait_for_timeout(200)
    R['r6_09_encabezado']['en']=filas(await pg.evaluate("csv()"))[0]
    assert texto.split('\n')[0].count('","')==6,texto.split('\n')[0]
    assert R['r6_09_encabezado']['es'][5]=='Capital' and R['r6_09_encabezado']['en'][5]=='Capital',R['r6_09_encabezado']

    R['errores_consola']=errs
    assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
