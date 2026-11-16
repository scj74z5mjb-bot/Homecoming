import json, os
from decimal import Decimal as D, ROUND_HALF_UP
from playwright.sync_api import sync_playwright
import os
F='file://'+os.path.abspath(os.environ['APP'])  # APP=ruta a app/index.html de la versión que se prueba
C=[(1,1062000,17,'96859.45',12),(2,1062000,17,'26393.44',60),(3,5310000,17,'108514.12',84),(4,531000,27,'28875.90',24),(5,53500000,7.5,'430992.36',240),(6,10000,24,'287.68',60),(7,3000,28,'206.02',18)]
def ref(P,a,q,n):  # C7: pagar la cuota exacta n meses, interés ÷1200 con céntimos
  b=D(P); r=D(str(a))/1200; q=D(q)
  for m in range(1,n+1):
    b=(b+(b*r).quantize(D('0.01'),ROUND_HALF_UP))
    if m<n: b-=q
  return b  # lo que se paga el mes n (último pago)
with sync_playwright() as p:
  br=p.chromium.launch(executable_path=os.environ['CHROME']); pg=br.new_page(); pg.goto(F); pg.wait_for_timeout(1500)
  for k,P,a,q,n in C:
    last=ref(P,a,q,n); ok=abs(last-D(q))<1
    r=pg.evaluate('''([bal,apr,q])=>{const d={id:'x',name:'P',type:'loan',balance:bal,apr:apr,min:q,ins:0,due:15};
      const dm=dueMin(d); const s=simulate([d],dm,'snowball'); const fl=Math.floor(q); const e={...d,min:fl};
      return {dueMin:dm,meses:s.months,ok:s.ok,sinCentimos:simulate([e],fl,'snowball').months}}''',[P,a,float(q)])
    print(k,'banco',n,'| C7 último pago',last,'vs',q,'ok' if ok else 'FALLA','| app con min=cuota',json.dumps(r))
  br.close()
