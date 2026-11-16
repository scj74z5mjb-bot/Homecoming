"""Revisión · v7.90 D1–D3 · lee los mismos textos con la app de antes (a41a34d5) y la de después (303d89e8).
numS (lo que se guarda), pegar en un campo de monto vacío (amtEdit con insertFromPaste, como amtApply) y proParse («Pegar lo del banco»).
Uso: CHROME=... python3 sonda.py > sonda.log"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
K=os.path.dirname(os.path.abspath(__file__)); CH=os.environ.get('CHROME')
TH,NB,NN=' ',' ',' '
CASOS=[
 # D1: punto o coma al final
 '₡350.000.','350.000.','350.000,','₡12.500,00.','₡12.500.','350,000.','₡350.000...','₡350.000.-','₡350.000;','₡350.000)','(₡350.000)','₡350.000.\n','₡ 350.000 .','350.000. Gracias',
 # D2: letras al lado
 'CRC 350.000,00','CRC 12.500,00','12.500,00 colones','Total: 12.500,00','CRC 12 500,00','CRC 12'+NB+'500,00','CRC 12'+TH+'500,00','CRC 1 250 000,00','350.000,00 CRC','CRC350.000,00','CRC.350.000,00',
 'Monto: ₡350.000,00 colones.','Saldo al corte: ₡350.000,00.','Total:\n₡350.000,00\nGracias','USD 15,50','$15.50','₡350,000.00','350 mil','₡350k',
 # dos números o más: queda como hoy
 '12.500 y 3.000','Total: 12.500,00 CRC 3.000,00','3 cuotas de ₡10.000','Cuota 3: ₡25.000','Pago ₡25.000 el 15/11','12/10/2026 ₡5.000','1 00','12 5000',
 # cosas que ya se leían bien (controles)
 '350.000','350,000','350000','₡350.000','₡ 350.000','12.500,00','1.234.567,89','1,234,567.89','5.000.000','5,000,000','50.00','50.000','50,00','12.5','12,5','0,5','0.5','.5',',5','36,48 %','36.48%','Tasa: 36,48%','1 000','12 500','12'+TH+'500','12'+NN+'500','-₡5.000','₡5.000-','40 horas','37,5','-5','abc','',
]
BANCO=['Compra ₡12'+TH+'500 en SODA LA ESQUINA','Compra en SODA ₡12'+TH+'500','Compra CRC 1'+TH+'250'+TH+'000,00 en FERRETERIA','Compra ₡12'+TH+'500. en SODA','Compra ₡ 12'+TH+'500 en SODA','Compra ₡12'+TH+'50 en SODA','Compra ₡1'+TH+'2500 en SODA','Compra ₡12 500 en SODA','Compra ₡12'+NB+'500 en SODA','Compra ₡12'+NN+'500 en SODA','Compra ₡350.000. en SODA','Compra por CRC 12.500,00 en SODA el 01/11']
JS="""(L)=>L.map(s=>{const r={s};try{r.numS=numS(s)}catch(e){r.numS='ERR '+e.message}
 try{const e=amtEdit('',s,s.length,'insertFromPaste',true,false);r.campo=e.t;r.campo_num=numS(e.t)}catch(e){r.campo='ERR '+e.message}
 try{r.banco=proParse(s)}catch(e){r.banco='ERR '+e.message}return r;})"""
COMP=[['','36.',3],['3','36.',3],['','12.',3],['1,250','1,250.',6],['','350.000.',8]]
JS2="""(L)=>L.map(([o,r,c])=>{const e=amtEdit(o,r,c,'insertCompositionText',true,false);return {old:o,raw:r,campo:e.t}})"""
async def main():
    out={}
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path=CH)
        for v in ('a41a34d5','303d89e8'):
            pg=await br.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+os.path.join(K,v,'app','index.html')); await pg.wait_for_timeout(600)
            out[v]={'casos':await pg.evaluate(JS,CASOS+BANCO),'comp':await pg.evaluate(JS2,COMP),'errs':errs}
            await pg.close()
        await br.close()
    A,B=out['a41a34d5'],out['303d89e8']; dif=0
    print('errores de página:',A['errs'],B['errs'])
    print('texto | numS antes→después | campo pegado antes→después | banco antes→después')
    for a,b in zip(A['casos'],B['casos']):
        ch=any(a[k]!=b[k] for k in ('numS','campo','banco'))
        dif+=ch
        print(('* ' if ch else '  ')+json.dumps(a['s'],ensure_ascii=True)+' | '+f"{a['numS']}→{b['numS']} | {a.get('campo')!r}→{b.get('campo')!r} | {a['banco']}→{b['banco']}")
    print('con diferencias:',dif,'de',len(A['casos']))
    print('teclado que compone (insertCompositionText):')
    for a,b in zip(A['comp'],B['comp']): print(('* ' if a!=b else '  ')+json.dumps(a,ensure_ascii=True)+' → '+json.dumps(b['campo'],ensure_ascii=True))
asyncio.run(main())
