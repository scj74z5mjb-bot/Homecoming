import os
from playwright.sync_api import sync_playwright
import os
F='file://'+os.path.abspath(os.environ['APP'])  # APP=ruta a app/index.html de la versión que se prueba
C=[(1,1062000,17,96859.45,12),(2,1062000,17,26393.44,60),(3,5310000,17,108514.12,84),(4,531000,27,28875.90,24),(5,53500000,7.5,430992.36,240),(6,10000,24,287.68,60),(7,3000,28,206.02,18)]
with sync_playwright() as p:
  br=p.chromium.launch(executable_path=os.environ['CHROME']); pg=br.new_page(); pg.goto(F); pg.wait_for_timeout(1500)
  for k,P,a,q,n in C:
    for da in (0,-0.25,0.25):
      m,i=pg.evaluate('''([bal,apr,q])=>{const d={id:'x',name:'P',type:'loan',balance:bal,apr:apr,min:0,ins:0,due:15};const s=simulate([d],q,'snowball');return [s.months,s.interest]}''',[P,a+da,q])
      last=P+i-(m-1)*q if m!=float('inf') else None
      print(k,da,'meses',m,'n',n,'ultimo',None if last is None else round(last,2),'dif',None if last is None else round(last-q,2))
  br.close()
