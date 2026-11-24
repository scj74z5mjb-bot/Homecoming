"""mutantes.py · cada prueba de la v7.70 «PRO» (spec 6q) tiene que agarrar su mutante (como v766/mutantes.py).

Cada mutante es un cambio chico en una copia de app/ (el texto viejo aparece una sola vez, regla 4); se corre la prueba que lo tiene que agarrar con
APP=la copia y se espera que FALLE. Si un mutante pasa, la prueba no mide lo que dice. Las escribió quien construye (regla 12: se dice aquí y en _v770.py).

Uso (desde pruebas/):  CHROME=... python v770/mutantes.py            todos
                       CHROME=... python v770/mutantes.py m01,m07    algunos
                       N=40 limita los escenarios al azar (por defecto 40 aquí)
Imprime un JSON por mutante ({mutante, prueba, falla, fallan, segundos}) y al final el resumen; termina con assert (todos tienen que fallar).
"""
import json, os, shutil, subprocess, sys, tempfile, time

AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app'))
RUNNER = os.path.join(AQUI, '..', 'v770test.py')

# (id, prueba que lo agarra, qué rompe, [(texto viejo, texto nuevo)])
MUTANTES = [
    ('m08', 't70-r10', 'N6 · sin mín(debt, …) (M29)',
     [("const dA=Math.min(p.debt,Math.round(w)),", "const dA=Math.round(w),")]),
    ('m09', 't70-r10', 'N6 · sin deudas con saldo, dA = 0 (M50)',
     [("let w=0;if(p.debt>0)monthPayments()", "let w=0;if(p.debt>0&&p.live)monthPayments()")]),
    ('m11', 't70-r10', 'N6 · K5: en una fila pagada, plan = lo pagado',
     [("paidTotal:paidR[i],part:0,target:false,clears:false,plan};", "paidTotal:paidR[i],part:0,target:false,clears:false,plan:paidR[i]};")]),
    ('m12', 't70-r10', 'N6 · el ahorro en la primera quincena',
     [("s1=e1+dA+y1,s2=e2+dB+y2+p.fund,", "s1=e1+dA+y1+p.fund,s2=e2+dB+y2,")]),
    ('m13', 't70-r10', 'N6 · a sin redondear',
     [("const a1=Math.min(Math.round(P.q.a),inc),", "const a1=Math.min(P.q.a,inc),")]),
    ('m14', 't70-r10', 'N6 · la mitad de lo básico hacia arriba en la primera',
     [("e1=Math.floor(p.ess/2),", "e1=Math.ceil(p.ess/2),")]),
    ('m15', 't70-r10b', 'N7 · el 15 cuenta como de la segunda',
     [("h=+hoy.slice(8,10)<=15?1:2,", "h=+hoy.slice(8,10)<15?1:2,")]),
    ('m17', 't70-r10b', 'N9 · «Pasá» siempre con el plan (sin q1\' hasta el 15, P3 2 B)',
     [("move=Gh>0&&h===1?pl(q1p,q2):pl(q1,q2),", "move=pl(q1,q2),")]),
    ('m18', 't70-r10b', 'N10 · «no alcanza» aunque salga «Pasá» (cajitas 12 A)',
     [("short=move==null&&qh>=0&&qhp<0?-qhp:null;", "short=qh>=0&&qhp<0?-qhp:null;")]),
    ('m26', 't70-r01', 'R1/R16 · un monto con decimales cuenta',
     [("Number.isInteger(x.a)&&x.a>=1&&x.a<1e12", "typeof x.a==='number'&&x.a>=1&&x.a<1e12")]),
    ('m29', 't70-r02', 'R2 · el número de antes de la marca primero (M2)',
     [("let v=w==='colon'?null:proAfter(s,i+L);if(v==null)v=proBefore(s,i);", "let v=proBefore(s,i);if(v==null&&w!=='colon')v=proAfter(s,i+L);")]),
    ('m30', 't70-r02', 'R2 · «colon» con el número de después (M3)',
     [("let v=w==='colon'?null:proAfter(s,i+L);", "let v=proAfter(s,i+L);")]),
    ('m31', 't70-r02', 'R2 · el número puede ir pegado a «/» o «:» (M4)',
     [("function proBad(c){return proLetter(c)||c==='/'||c===':'||c==='-';}", "function proBad(c){return proLetter(c)||c==='-';}")]),
    ('m32', 't70-r02', 'R2 · Math.floor en vez de Math.round (M5)',
     [("const a=Math.round(numS(v.replace(", "const a=Math.floor(numS(v.replace(")]),
    ('m33', 't70-r02', 'R2/R16 · tope 10¹³ (M7)',
     [("return a>=1&&a<1e12?a:0;}", "return a>=1&&a<1e13?a:0;}")]),
    ('m34', 't70-r02', 'R2 · el comercio no corta en « el {número}»',
     [("const e=/ el \\d/i.exec(r);", "const e=null;")]),
    ('m37', 't70-r14', 'H8 · «Datos de ejemplo» no pregunta aunque haya gastos',
     [("if(S.demoSig===dataSig()&&!proList().length)go();", "if(S.demoSig===dataSig())go();")]),
    ('m39', 't70-p8', 'P8 · el sticker sin margen (fundMonths() >= 3)',
     [("{id:'fund3',g:'cushion',done:()=>fundStep(3),", "{id:'fund3',g:'cushion',done:()=>fundMonths()>=3,")]),
    ('m40', 't70-p8', 'P8 · la tira sin margen («faltan ₡1»)',
     [("const m=fundStep(pr[1])?0:Math.ceil(pr[1]*e-S.fund.balance);", "const m=Math.ceil(pr[1]*e-S.fund.balance);")]),
    ('m41', 't70-p8', 'P8 · «Siguiente paso» sin margen',
     [("if(goal>0&&f>=goal-.005)line=t('sav_goal_done');", "if(goal>0&&f>=goal)line=t('sav_goal_done');")]),
    ('m42', 't70-p6', 'P6 · las cajitas con número aunque no se anote',
     [("setN('ypB',bad||over?'—':money(k));", "setN('ypB',bad?'—':money(k));")]),
    ('m43', 't70-p6', 'P6 · la frase «Sin intereses…» sigue',
     [("payIntText(d,r):over?'':t(ty==='cuotas'?'pay_hint_cuo':'pay_hint');", "payIntText(d,r):t(ty==='cuotas'?'pay_hint_cuo':'pay_hint');")]),
    ('m46', 't70-c01', 'N7 · la cajita de hoy sin restar lo anotado',
     [("t('pp_q2s'),pfSigned(Q.h===2?Q.qhp:Q.q2)", "t('pp_q2s'),pfSigned(Q.q2)")]),
    ('m47', 't70-c02', 'regla 6 · el comercio sin esc() en el título de la hoja del gasto',
     [("openSheet(`<h3>${x.m?esc(x.m):pfKName(x.k)}</h3>", "openSheet(`<h3>${x.m?x.m:pfKName(x.k)}</h3>")]),
    ('m48', 't70-c02', 'R2 · el grupo no viene marcado con el del último gasto del comercio',
     [("x=proAdd(a,proLastK(m),m,'pegado');", "x=proAdd(a,'',m,'pegado');")]),
    ('m49', 't70-c02', 'R11 · «Quitar» sin preguntar',
     [("ask(t('pp_rm_q',{amount:money(x.a)}),t('remove_short'),true).then(y=>{if(!y)return;", "Promise.resolve(true).then(y=>{if(!y)return;")]),
    ('m50', 't70-c03', '70-Q11 · la quincena guarda aunque sea lo de todo el mes o más',
     [("if(!(v>0&&v<inc)){if(f){f.classList.remove('shake');", "if(!(v>0)){if(f){f.classList.remove('shake');")]),
    ('m51', 't70-c03', '6q.4 10 · sin la cuarta cajita «Del 1 al 15»',
     [("${qa!=null?cajita('ingQ1','','',t('pp_q1'),money(qa),''):''}", "")]),
    # de la revisión de la matemática del 21 oct (C1: los 6 que ninguna prueba agarraba; el texto de cada uno es el de hacer_mutantes70.py del revisor)
    ('c1m28c', 't70-r10', 'N6 · y1 = ⌈yr ÷ 2⌉ (M28c)',
     [("y1=Math.floor(p.yr/2)", "y1=Math.ceil(p.yr/2)")]),
    ('c1m41', 't70-r10b', 'N8 · la hoja de la quincena con «Pasá…» del plan (M41)',
     [("const ph=pfQPhrase(Q);openSheet(", "const ph=pfQPhrase({move:(Q.q1<0&&Q.q2>=-Q.q1?-Q.q1:Q.q2<0&&Q.q1>=-Q.q2?-Q.q2:null),short:Q.short});openSheet(")]),
    ('c1m42', 't70-r10b', '70-Q21 · «desde el 16» en la primera quincena (M42)',
     [("t(k===1?'pf_q_since_1':'pf_q_since_16')", "t(k===2?'pf_q_since_1':'pf_q_since_16')")]),
    ('m52', 't70-c04', '23 A · la frase del ✓ sigue en «Tu mes»',
     [("${pro?pfMonthExtra():''}</section>`;", "${pro?pfMonthExtra():''}<p class=hint>${t('mn_o_hint')}</p></section>`;")]),
    ('c06pad', 't70-c06', '25 B · el rótulo de una palabra no baja al último renglón del otro («Spent» a 31 px)',
     [("if(d>.5&&eyeLines(e)<m)e.style.paddingTop=d+'px';", "")]),

    # ----- v7.80 (spec 6u): la cuenta de lo gastado (B4 a B7) y bgState; r05 y c01 los tienen que agarrar. Cada texto viejo aparece una vez en app/index.html
    ('b03', 't70-r05', 'B7 · G sin lo de «Otros»',
     [("G:ok?Math.max(0,Sg-M)+O:0,", "G:ok?Math.max(0,Sg-M):0,")]),
    ('b03c', 't70-c01', 'B7 · G sin lo de «Otros» (la fila de G, «Lo que te queda» y el total)',
     [("G:ok?Math.max(0,Sg-M)+O:0,", "G:ok?Math.max(0,Sg-M):0,")]),
    ('b04', 't70-r05', 'B4 · el período empieza el día después del día de pago',
     [("const s=bgSums(localISO(paydays().last),localISO()),M=ok?sum:p.ess,", "const s=bgSums(localISO(new Date(paydays().last.getTime()+864e5)),localISO()),M=ok?sum:p.ess,")]),
    ('b04b', 't70-r12', 'B4 · el período empieza el día después del día de pago',
     [("const s=bgSums(localISO(paydays().last),localISO()),M=ok?sum:p.ess,", "const s=bgSums(localISO(new Date(paydays().last.getTime()+864e5)),localISO()),M=ok?sum:p.ess,")]),
    ('b05', 't70-r05', 'B7 · G = (Sg − M) + O, sin el máx: lo que sobra de lo básico resta',
     [("G:ok?Math.max(0,Sg-M)+O:0,", "G:ok?(Sg-M)+O:0,")]),
    ('b06', 't70-r05', 'B6 · X = M − Sg − O (Otros baja también las cajitas)',
     [("X:M-Sg,", "X:M-Sg-O,")]),
    ('b06c', 't70-c01', 'B6 · X = M − Sg − O (Otros baja también las cajitas)',
     [("X:M-Sg,", "X:M-Sg-O,")]),
    ('b07', 't70-r05', 'B1d · G también sin cajitas (sin grupos o con montos que no suman)',
     [("G:ok?Math.max(0,Sg-M)+O:0,", "G:Math.max(0,Sg-M)+O,")]),
    ('b07c', 't70-c01', 'B1d · G también sin cajitas (sin grupos o con montos que no suman)',
     [("G:ok?Math.max(0,Sg-M)+O:0,", "G:Math.max(0,Sg-M)+O,")]),
    ('b09', 't70-r12', 'B7 · «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b09r', 't70-r14', 'B7 · «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b09c', 't70-c01', 'B7 · «Lo que te queda» y «Por día» sin restar G (leftNow = free)',
     [("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}")]),
    ('b11', 't70-c01', 'B7/80-Q1 · el total de «Tu mes» sin restar G',
     [("<span class=\"amt\">${free>=0?pfSigned(LN):money(-LN)}</span>", "<span class=\"amt\">${free>=0?pfSigned(free):money(-LN)}</span>")]),
    ('b12', 't70-c01', 'B6 · la barra grande pasa de 100 %',
     [("function bgPct(n,d){return d>0?Math.max(0,Math.min(100,n/d*100)):100;}", "function bgPct(n,d){return d>0?Math.max(0,n/d*100):100;}")]),
    ('b13', 't70-c01', 'D5 · «te pasaste» sin negrita',
     [("`<b>${t('bg_over')}</b>`", "`${t('bg_over')}`")]),
    # ----- B3 (los k): r01, r02, c02
    ('b01', 't70-r01', 'B3 · un gasto con cualquier k cuenta',
     [("PRO_K.includes(x.k)&&", "true&&")]),
    ('b02', 't70-r01', 'B3 · un archivo viejo no se pasa a los grupos nuevos (com, pas, rec, gus)',
     [("p.g.map(bgMigX).filter(proOk)", "p.g.filter(proOk)")]),
    ('b19', 't70-r02', 'B3 · sin uno igual, el grupo que viene marcado no es «Otros»',
     [("return 'otros';} /* v7.80 · sin uno igual", "return 'gustos';} /* v7.80 · sin uno igual")]),
    ('b14', 't70-c02', '6u.3 · tocar el grupo marcado no lo deja en «Otros»',
     [("x.k=x.k===k?'otros':k;", "x.k=k;")]),
    # ----- B1c y 6u.4: r14, c03
    ('b08', 't70-r14', 'B1c · cargar un ejemplo borra los nombres de los grupos',
     [("S.pro.grp=pg;} /* v7.80 · spec 6u B1c */", "S.pro.grp=pg.map(g=>({id:g.id,n:'',a:0,c:g.c}));} /* v7.80 · spec 6u B1c */")]),
    ('m36', 't70-r14', 'R14 · cargar un ejemplo deja los gastos',
     [("po=proOn(),pg=po&&S.pro", "po=proOn(),g0=proList(),pg=po&&S.pro"), ("S.pro={on:true,g:[],q:{on:false,a:0}};if(pg)", "S.pro={on:true,g:g0,q:{on:false,a:0}};if(pg)")]),
    ('b20', 't70-c03', '6u.4 5 · al activar el PRO no se abre «Cuánto va a cada grupo»',
     [("if(!was&&pfReady()&&!bgState().ok)setTimeout(shBgSplit,80);", "")]),
    ('b21', 't70-c03', '6u.4 6 / 80-Q5 · con el PRO, «Lo básico» sigue abriendo su hoja y no lleva a la tarjeta',
     [("case 'ess':if(pfReady())bgGo();else shEss();break;", "case 'ess':shEss();break;")]),
    # ----- la quincena (R10, N6 y B9): r10, r10b
    ('m10', 't70-r10', 'N6 · la parte del plan también sin deudas con saldo (M53)',
     [("w+=p.live&&!x.d.gone?(x.all?(x.paidTotal||0):(x.plan||0))", "w+=!x.d.gone?(x.all?(x.paidTotal||0):(x.plan||0))")]),
    ('b15', 't70-r10b', 'B9 · Gh = Sgh + Oh (lo de los grupos entero, sin el máx de eh)',
     [("Gh=bgState().ok?Math.max(0,Bh-eh)+Qh:0", "Gh=bgState().ok?Bh+Qh:0")]),
    ('b16', 't70-r10b', 'B9/B1d · la de hoy resta aunque no haya grupos guardados',
     [("Gh=bgState().ok?Math.max(0,Bh-eh)+Qh:0", "Gh=Math.max(0,Bh-eh)+Qh")]),
    ('b17', 't70-r10b', 'B9 · la de hoy sin lo de «Otros»',
     [("Gh=bgState().ok?Math.max(0,Bh-eh)+Qh:0", "Gh=bgState().ok?Math.max(0,Bh-eh):0")]),
    ('b18', 't70-r10b', 'B9 · la de hoy cuenta Gustitos entero (como en 6q) y no contra la mitad de lo básico',
     [("Gh=bgState().ok?Math.max(0,Bh-eh)+Qh:0", "Gh=bgState().ok?Math.max(0,Bh-bs.gustos-eh)+Qh+bs.gustos:0")]),
    ('b22', 't70-r10b', 'N7 · la de hoy cuenta desde el día de pago si es después del 1 o el 16 (no desde I)',
     [("bs=bgSums(I,hoy)", "bs=bgSums(I>localISO(paydays().last)?I:localISO(paydays().last),hoy)")]),
    # ----- las pantallas de 6u.4: c05
    ('b23', 't70-c05', '6u.4 1 · la tarjeta de lo básico en una sola columna',
     [("#bgCard .bg-caj{margin:0}", "#bgCard .bg-caj{margin:0;grid-template-columns:1fr}")]),
    ('b24', 't70-t01', '6u.3 · el consejo de Tu plata con el PRO sigue hablando de la semana',
     [("I18N.es.pp_ct_mn1_b = 'Es lo que te llega, menos lo que sale.", "I18N.es.pp_ct_mn1_b = 'Es lo que te llega, y cuánto es por semana con lo que anotaste.")]),  # desde 6v8.69 la frase vive en la capa 95 (arreglo de Revisión, 24 nov: el texto una sola vez)

]


def aplicar(src, pares):
    s = open(src, encoding='utf-8').read()
    for a, b in pares:
        n = s.count(a)
        if n != 1:
            return None, f'el texto viejo aparece {n} veces: {a[:90]!r}'
        s = s.replace(a, b, 1)
    return s, None


def main():
    pedidos = set(x.strip() for x in (sys.argv[1] if len(sys.argv) > 1 else '').split(',') if x.strip())
    lista = [m for m in MUTANTES if not pedidos or m[0] in pedidos]
    res = []
    for mid, prueba, que, pares in lista:
        t0 = time.time()
        tmp = tempfile.mkdtemp(prefix='mut770-')
        dst = os.path.join(tmp, 'app')
        shutil.copytree(APP, dst)
        s, err = aplicar(os.path.join(APP, 'index.html'), pares)
        if err:
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': None, 'error': err}
        else:
            open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
            env = dict(os.environ, APP=dst, SOLO=prueba, N=os.environ.get('N', '40'))
            p = subprocess.run([sys.executable, RUNNER], env=env, capture_output=True, text=True, cwd=os.path.dirname(RUNNER))
            fallan = None
            for l in p.stdout.splitlines()[::-1]:
                if l.startswith('{"resumen"'):
                    fallan = json.loads(l).get('fallan'); break
            oks = []
            dec = json.JSONDecoder(); i = 0; txt = p.stdout
            while True:
                j = txt.find('{', i)
                if j < 0:
                    break
                try:
                    d, k = dec.raw_decode(txt, j)
                except Exception:
                    i = j + 1; continue
                i = k
                if isinstance(d, dict) and d.get('caso') == prueba:
                    oks = [kk for kk, v in d.items() if (kk.startswith('ok_') and v is False) or (kk.startswith('errores') and v)]
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': p.returncode != 0 and bool(fallan) and prueba in fallan, 'fallan': fallan,
                 'lo_que_agarra': oks[:12]}
        r['segundos'] = round(time.time() - t0)
        shutil.rmtree(tmp, ignore_errors=True)
        print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush()
        res.append(r)
    malos = [r['mutante'] for r in res if not r.get('falla')]
    print(json.dumps({'resumen': 'mutantes v770', 'total': len(res), 'no_agarrados': malos}, ensure_ascii=False))
    assert not malos, 'mutantes que ninguna prueba agarra: ' + ', '.join(malos)


if __name__ == '__main__':
    main()
