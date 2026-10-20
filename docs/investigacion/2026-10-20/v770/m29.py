# M29: ¿la suma de las partes de las filas que vencen el 15 o antes puede pasar de debt? Corre sobre proto/v764 (solo lectura).
import os, json, datetime
from playwright.sync_api import sync_playwright
APP=os.environ.get('APP_HTML','/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/w764/app/index.html')  # proto/v764 @ f4a47a6; APP_HTML=otra copia
st={"lang":"es","theme":"light","cur":"₡","salary":1000000,"hours":173,"essentials":400000,"payday":30,"budget":50000,"method":"snowball","planDone":True,
 "debts":[{"id":"d1","name":"Tarjeta","type":"card","balance":1000000,"apr":36,"min":20000,"due":20,"ins":0}],
 "fund":{"balance":0,"monthly":0,"log":[]},"yearly":[],"aguinaldo":0,
 "payments":[{"id":"p1","debt":"dx","name":"Préstamo","date":"2026-10-05","total":300000,"interest":0,"ins":0}]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME'))
    pg=b.new_page()
    pg.clock.set_fixed_time(datetime.datetime(2026,10,10,10,0,0))
    pg.goto('file://'+APP)
    r=pg.evaluate('''(st)=>{S=Object.assign(sample(),st);const rows=monthPayments(),p=monthParts();
      const le15=rows.filter(x=>x.d.due<=15);
      return {debt:p.debt,rows:rows.map(x=>({id:x.d.id,due:x.d.due,gone:!!x.d.gone,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part})),
        sumLe15:le15.reduce((a,x)=>a+(x.paid?x.paidTotal:x.amount+x.part),0),free:freeCash()};}''',st)
    print(json.dumps(r,ensure_ascii=False,indent=1))
    b.close()
