import asyncio, json, os, re, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from casos import hoja_int
def num(s):
    return int(s.replace(',','')) if s else None
async def main():
    rnd=random.Random(int(os.environ.get('SEED','3')));bad=[];n=0;cnt={'num':0,'never':0,'none':0,'same':0}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg, errs = await abrir(b)
        for k in range(int(os.environ.get('N','80'))):
            st,acts=gen(rnd);R=await correr_estado(pg,st,acts);V=R['V'];Y=R['Y']
            row,txt=await hoja_int(pg)
            await pg.evaluate("()=>{save();tab='debts';render(true);}");await pg.wait_for_timeout(120)
            t=await pg.evaluate("()=>document.getElementById('view').innerText.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ')")
            m=re.search(r'Terminás todo en (?:unos )?(\d+) mes',t);tn=int(m.group(1)) if m else None
            rm=re.search(r'₡([\d,]+)',row or '');
            if num(rm.group(1) if rm else None)!=Y['T']:bad.append((k,'fila',row,Y['T']))
            if not txt.startswith(f"₡{Y['T']:,} "):bad.append((k,'hero',txt[:80],Y['T']))
            if V is None:
                cnt['none']+=1
                if 'Lo que te ahorrás' in txt:bad.append((k,'sec sin V'))
                continue
            if V.get('never'):
                cnt['never']+=1
                if 'no termina' not in txt:bad.append((k,'never txt',txt[-200:]))
                continue
            cnt['num']+=1
            a=re.search(r'Con tu plan ₡([\d,]+)',txt);bb=re.search(r'Solo el mínimo ₡([\d,]+)',txt)
            if num(a.group(1))!=V['A'] or num(bb.group(1))!=V['B']:bad.append((k,'AB',a.group(1),bb.group(1),V))
            s=re.search(r'Lo que te ahorrás con tu plan ₡([\d,]+) menos en intereses',txt)
            if V['save']>0:
                if not s or num(s.group(1))!=num(bb.group(1))-num(a.group(1)):bad.append((k,'save',txt[:300]))
            else:
                cnt['same']+=1
                if 'paga lo mismo' not in txt:bad.append((k,'same'))
            if tn is not None and tn!=V['mA']:bad.append((k,'tu plan n',tn,V['mA']))
            if tn is None:bad.append((k,'tu plan sin n',t[t.find('Tu plan'):t.find('Tu plan')+400]))
        print(json.dumps(cnt),'bad',len(bad));[print(x) for x in bad[:8]];print('errs',errs[:3])
        await b.close()
asyncio.run(main())
