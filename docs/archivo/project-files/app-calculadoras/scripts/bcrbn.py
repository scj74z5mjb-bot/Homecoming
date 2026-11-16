import json, os
from playwright.sync_api import sync_playwright
F='file://'+os.path.abspath(os.environ['APP'])
def cuota(P,a,n,c):
    r=a/1200*(365/360 if c else 1); return P*r/(1-(1+r)**-n)
C=[('BN colones',2000000,16.52,98423.87,24),('BN dólares',4000,18.4,200.47,24),
   ('BCR consolidación',5000000,8.75,103480.36,60),('BCR unificación',5000000,9.25,104712.68,60),
   ('BCR auto fija 2',15000000,8.35,215620.11,96),('BCR auto fija 4',15000000,8.65,217968.74,96),('BCR auto sostenible',15000000,8.55,217184.25,96)]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ['CHROME']); pg=b.new_page(); pg.goto(F); pg.wait_for_timeout(1500)
  for name,P,a,q,n in C:
    r=pg.evaluate('''([bal,apr,q])=>{const d={id:'x',name:'P',type:'loan',balance:bal,apr:apr,min:0,ins:0,due:15};
      const s=simulate([d],q,'snowball'); return {months:s.months,ok:s.ok,interest:s.interest}}''',[P,a,q])
    print(name,'| fórmula ÷1200:',round(cuota(P,a,n,0),2),'| 365/360:',round(cuota(P,a,n,1),2),'| banco:',q,'| app meses',r['months'],'de',n,'| último pago',round(P+r['interest']-(r['months']-1)*q,2))
  b.close()
