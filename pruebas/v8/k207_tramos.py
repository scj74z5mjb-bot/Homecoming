"""K207 · medida del riesgo de owedAll (spec 6v8.108 convención 6, búsqueda por tramos de D1). La escribió quien construye (Constructor).
owedAll buscaba el monto más chico suponiendo que «paga todo este mes» va en orden con el monto. Con un pago de la bienvenida sin
respuesta, lo que se prueba cambia con el modo de D1 (cubierto, pregunta, reparte), y con K207 un monto en «pregunta» con dos o más
deudas posibles no cuenta. Para cada escenario al azar (el generador de v7116/k104_azar.py: 1 a 3 deudas, un pago de la bienvenida de
este mes), en la PRIMERA pasada del paso 2 (sin respuesta) mide en la página, con la regla de wizOwed:
  roto      · en todo el rango, «paga todo» deja de valer al subir el monto (el riesgo; se cuenta, no falla);
  tramo     · dentro de un tramo de D1 eso pasa (lo que el arreglo supone que no pasa; falla);
  minimo    · para 8 montos escritos al azar, wizOwed da un monto g hasta lo escrito con f(g) y no f(g − 1), no mayor que el primero de
              la rejilla que paga todo (116-Q56: el más chico hasta lo escrito, aunque lo escrito no pague todo); nada si lo escrito cae en
              «pregunta» con dos o más deudas posibles y sin respuesta (K207) (falla si no);
  distinto  · la búsqueda de antes (owedAll sin tramos) da otro monto (se cuenta).
Uso: N=60 SEMILLA=1 python3 v8/k207_tramos.py. Sale con 1 si «tramo» o «minimo» fallan.
"""
import asyncio, json, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7116'))
import _c116 as C  # noqa
import _campos as K  # noqa
import types  # noqa
src = open(os.path.join(AQUI, '..', 'v7116', 'k104_azar.py'), encoding='utf-8').read(); src = src[:src.index('async def main')]
A = types.ModuleType('A'); A.__file__ = os.path.join(AQUI, '..', 'v7116', 'k104_azar.py'); exec(src, A.__dict__)

RELOJ = '2026-11-13T10:00:00-06:00'
N = int(os.environ.get('N', '60')); SEMILLA = int(os.environ.get('SEMILLA', '1'))

MEDIR = r"""(sem)=>{let s=sem;const rnd=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};
 const W=wizAll(),mt=wiz.method||S.method||'snowball',m=wizMins(W),D0=d1State(W,0);
 const f=X=>{const to=wizToP2(X);if(!to){const D=d1State(W,X);if(D.mode==='ask'&&D.A.length>=2)return false;}return endsNow(W,X,mt,{to});};
 const memo=new Map(),F=X=>{if(!memo.has(X))memo.set(X,f(X));return memo.get(X);};
 const cuo=W.reduce((a,d)=>a+(d.type==='cuotas'?dueMin(d):0),0),sumA=D0.A.reduce((a,d)=>a+dueMin(d),0),T1=D0.P+cuo,T2=T1+sumA;
 const owe0=owedAll(F,5e7,W);const top=Math.max(owe0||0,T2)*1.6+5000;
 const xs=new Set();for(let i=0;i<=400;i++)xs.add(Math.round(top*i/400));
 [T1-1,T1,T1+1,Math.floor(T2)-1,Math.floor(T2),Math.ceil(T2),Math.ceil(T2)+1,m].forEach(x=>{if(x>=0)xs.add(Math.round(x))});
 const L=[...xs].sort((a,b)=>a-b).map(x=>[x,F(x),d1State(W,x).mode]);
 let roto=null,tramo=null,visto=null;const vt={};
 for(const [x,v,md] of L){if(v&&visto==null)visto=x;if(!v&&visto!=null&&!roto)roto={verdadero:visto,falso:x,modo:md};
   if(v&&vt[md]==null)vt[md]=x;if(!v&&vt[md]!=null&&!tramo)tramo={modo:md,verdadero:vt[md],falso:x};}
 const malos=[],dist=[];
 for(let i=0;i<8;i++){const hi=Math.round(m+rnd()*(top-m)),v=Math.max(0,hi-m);
   const g=wizOwed(v);
   const H=Math.ceil(m+v),Lh=L.filter(([x])=>x<=H),primero=(Lh.find(([x,t])=>t)||[null])[0];
   window.__k207tramos=false;const g0=wizOwed(v);window.__k207tramos=true;
   if(g!==g0)dist.push({hi:H,nuevo:g,antes:g0});
   const sinR=(()=>{if(wizToP2(H))return false;const D=d1State(W,H);return D.mode==='ask'&&D.A.length>=2;})();
   const ok=sinR?(g==null):(primero!=null?(g!=null&&g<=primero&&F(g)&&(g===0||!F(g-1))):(g==null||(g<=H&&F(g)&&!F(g-1))));
   if(!ok)malos.push({hi:H,g,fH:F(H),fg:g==null?null:F(g),fg1:g==null?null:F(g-1),primero});}
 return {n:L.length,A:D0.A.length,modo0:D0.mode,T1,T2,roto,tramo,malos,dist};}"""


async def main():
    r = random.Random(SEMILLA); cuenta = dict(escenarios=0, con_pago=0, roto=0, tramo=0, malos=0, distinto=0, sin_llegar=0, dos_o_mas=0)
    ejemplos = dict(roto=[], tramo=[], malos=[], distinto=[])
    async with C.async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        for i in range(N):
            e = A.escenario(r)
            ctx, pg, errs = await C.abrir(b, e, reloj=RELOJ)
            await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}", 500)
            llego = False
            for _ in range(10):
                if await pg.locator('#wBudget').count():
                    llego = True; break
                nx = pg.locator('.wiz [data-action=wiz-next]')
                if not await nx.count():
                    break
                await nx.first.click(); await C.esperar(pg, 400)
            cuenta['escenarios'] += 1
            if not llego or await pg.evaluate("()=>wiz.preTo||null"):
                cuenta['sin_llegar'] += 1; await ctx.close(); continue
            x = await pg.evaluate(MEDIR, i + 1)
            if x['modo0'] != 'none':
                cuenta['con_pago'] += 1
            if x['A'] >= 2:
                cuenta['dos_o_mas'] += 1
            for k, kk in (('roto', 'roto'), ('tramo', 'tramo')):
                if x[k]:
                    cuenta[kk] += 1; ejemplos[kk].append({'i': i, **x[k], 'T1': x['T1'], 'T2': x['T2'], 'A': x['A']})
            if x['malos']:
                cuenta['malos'] += 1; ejemplos['malos'].append({'i': i, 'malos': x['malos'][:2]})
            if x['dist']:
                cuenta['distinto'] += 1; ejemplos['distinto'].append({'i': i, 'A': x['A'], 'T1': x['T1'], 'T2': x['T2'], 'dist': x['dist'][:2]})
            if errs:
                print('errores de consola', i, errs[:2])
            await ctx.close()
        await b.close()
    print(json.dumps(cuenta, ensure_ascii=False))
    for k, v in ejemplos.items():
        for e in v[:4]:
            print(k, json.dumps(e, ensure_ascii=False))
    print(f"K207 tramos: «tramo» {cuenta['escenarios'] - cuenta['sin_llegar'] - cuenta['tramo']} de {cuenta['escenarios'] - cuenta['sin_llegar']} sin romperse; "
          f"«minimo» {cuenta['escenarios'] - cuenta['sin_llegar'] - cuenta['malos']} de {cuenta['escenarios'] - cuenta['sin_llegar']}")
    sys.exit(1 if cuenta['tramo'] or cuenta['malos'] else 0)

asyncio.run(main())
