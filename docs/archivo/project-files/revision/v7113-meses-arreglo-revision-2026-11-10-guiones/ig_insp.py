"""Revisión 10 nov · mira con la app nueva los 12 estados donde igual7112 da distinto: el N del paso 4 contra la fecha del paso 5 (mismo lo de más,
mismo camino), y en «Tus intereses» si cada deuda ya pagó este mes. Usa los generadores de igual7112 (misma semilla). Uso: python3 ig_insp.py <pruebas>"""
import asyncio, json, os, re, sys
sys.path.insert(0, os.path.join(sys.argv[1], 'v7113'))
import igual7112 as I
from playwright.async_api import async_playwright
import random
OBJ = {'azar45', 'azar10', 'azar216', 'azar121', 'azar174'}
MES = {'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'setiembre':9,'septiembre':9,'octubre':10,'noviembre':11,'diciembre':12,
       'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,'August':8,'September':9,'October':10,'November':11,'December':12}
LEER = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const fuera=()=>{try{closeSheet(true)}catch(e){}};
 const o={wiz:{}};const rd=()=>N((document.getElementById('view')||{}).innerText);
 const abrir=()=>{fuera();try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};tab='today';render(true);wiz=null;wizOpen();return !!wiz;};
 for(const x of [0,30000,600000])for(const st of [4,5])for(const mth of ['snowball','avalanche']){const key='p'+st+'_'+x+'_'+mth;
   try{if(!abrir()){o.wiz[key]='(no abre)';continue;}wiz.more=x;wiz.budget=wizMins()+x;wiz.step=st;wiz.method=mth;render(true);o.wiz[key]=rd();}catch(e){o.wiz[key]='error:'+e.message;}}
 wiz=null;fuera();tab='today';render(true);
 try{const mp=monthPayments();o.diag={solo:S.debts.filter(d=>d.balance>.005).map(d=>[d.name,simulate([{...d,xc:0}],dueMin(d),S.method,{soloMin:1}).months,monthDone(d,mp)]),
   mvp:minVsPlan(),d1:d1State(S.debts,S.budget).mode,att:d1State(S.debts,S.budget).att.length,pq:(q=>q&&{m:q.m,sh:q.sh,q:q.q})(planEndQ(S.debts,S.budget,S.method,plan(),mp))};}catch(e){o.diag='error '+e.message}
 tab='progress';render(true);o.tulista=N((document.getElementById('tuLista')||{}).innerText);tab='today';render(true);return o;}"""

def n_cero(txt, hoy):
    m = re.search(r'(?:queda en cero en|reaches zero in) ([A-Za-záéíóú]+)(?: de)? (\d{4})', txt)
    if not m or m.group(1) not in MES: return None, None
    y, mo = int(hoy[:4]), int(hoy[5:7])
    nm = re.search(r'([^›\n]+?) (?:queda en cero en|reaches zero in)', txt)
    return (int(m.group(2)) * 12 + MES[m.group(1)]) - (y * 12 + mo), (nm.group(1).split(' ')[-1] if nm else None)

def n4(txt):
    m = re.search(r'(?:la ves en cero|you see it at zero) (este mes|this month|en 1 mes|in 1 month|en (\d+) meses|in (\d+) months)', txt)
    if not m: return None
    if m.group(2) or m.group(3): return int(m.group(2) or m.group(3))
    return 0 if m.group(1) in ('este mes', 'this month') else 1

async def main():
    rng = random.Random(I.SEMILLA); F = I.fijos(); casos = list(F)
    for i in range(I.N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]; html = open(I.HTML, 'rb').read(); out = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pg = await I.abrir(br, html, False, 'nueva', F0)
        for c in casos:
            nom, st, dia = c[0], c[1], c[2]
            if nom not in OBJ: continue
            await I.cargar(pg, st, dia, F0)
            r = await pg.evaluate(LEER)
            res = {}
            for x in (0, 30000, 600000):
                for mth in ('snowball', 'avalanche'):
                    a, b = r['wiz'][f'p4_{x}_{mth}'], r['wiz'][f'p5_{x}_{mth}']
                    nz, quien = n_cero(b, dia)
                    res[f"{x}_{mth}"] = {"p4_raw": a[:420], "p5_raw": b[-520:], 'p4': n4(a), 'p5_cero': nz, 'p5_quien': quien, 'p4_txt': (re.search(r'(empieza por|start with) ([^.]*?)(?= Es | It | Da | It hardly)', a) or [None, None, ''])[2]}
            out[nom] = {'dia': dia, 'wiz': res, 'diag': r['diag'], 'tulista': r['tulista']}
        await br.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))

asyncio.run(main())
