import json, os, math
from decimal import Decimal as D, ROUND_HALF_UP
from playwright.sync_api import sync_playwright
import os
F='file://'+os.path.abspath(os.environ['APP'])  # APP=ruta a app/index.html de la versión que se prueba
C=[(1,1062000,17,'96859.45',12),(2,1062000,17,'26393.44',60),(3,5310000,17,'108514.12',84),(4,531000,27,'28875.90',24),(5,53500000,7.5,'430992.36',240),(6,10000,24,'287.68',60),(7,3000,28,'206.02',18)]
def ref(P,a,q,n,f=D(1)):
  b=D(P); r=D(str(a))/1200*f; q=D(q)
  for m in range(1,n+1):
    b=(b+(b*r).quantize(D('0.01'),ROUND_HALF_UP))
    if m<n: b-=q
  return b
with sync_playwright() as p:
  br=p.chromium.launch(executable_path=os.environ['CHROME']); pg=br.new_page(); pg.goto(F); pg.wait_for_timeout(1500)
  for k,P,a,q,n in C:
    lo=ref(P,a-0.25,q,n); hi=ref(P,a+0.25,q,n); d365=ref(P,a,q,n,D(365)/D(360))
    def run(apr,bud,mn):
      return pg.evaluate('''([bal,apr,q,b])=>{const d={id:'x',name:'P',type:'loan',balance:bal,apr:apr,min:q,ins:0,due:15};const s=simulate([d],b,'snowball');return [s.months,s.interest]}''',[P,apr,mn,bud])
    fq=float(q); ce=math.ceil(fq); fl=math.floor(fq); ro=round(fq)
    m0,i0=run(a,ce,fq); last0=P+i0-(m0-1)*ce
    mfl,ifl=run(a,fl,fl); lastfl=P+ifl-(mfl-1)*fl
    mro,_=run(a,ro,ro)
    mlo,_=run(a-0.25,ce,fq); mhi,_=run(a+0.25,ce,fq)
    print(k,'n',n,'| ref -0.25 dif',round(float(lo-D(q)),2),'+0.25 dif',round(float(hi-D(q)),2),'365/360 dif',round(float(d365-D(q)),2),
      '| app ceil',ce,'meses',m0,'ultimo',round(last0,2),'| floor',fl,'meses',mfl,'ultimo',round(lastfl,2),'| round',ro,'meses',mro,'| app tasa-0.25',mlo,'+0.25',mhi)
  br.close()
