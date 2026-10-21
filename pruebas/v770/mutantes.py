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
    ('m01', 't70-r05', 'R5 · G = Q + B − ess (sin el máx: lo básico de menos resta)',
     [("return {B,Q,G:Q+Math.max(0,B-e),ess:e};}", "return {B,Q,G:Q+B-e,ess:e};}")]),
    ('m02', 't70-r05', 'R1 · la cuenta lee el g guardado y no el de k',
     [("if(x.d>=a&&x.d<=b){if(proGrp(x.k)==='b')B+=x.a;else Q+=x.a;}", "if(x.d>=a&&x.d<=b){if(x.g==='b')B+=x.a;else Q+=x.a;}")]),
    ('m03', 't70-r05', 'R4 · el período empieza el día después del día de pago',
     [("proSum(localISO(paydays().last),localISO())", "proSum(localISO(new Date(paydays().last.getTime()+864e5)),localISO())")]),
    ('m04', 't70-r07', 'N2 · la semana redondeada al más cercano (M14)',
     [("return {k:'week',n:Math.floor(7*per/st)*st,", "return {k:'week',n:Math.round(7*per/st)*st,")]),
    ('m05', 't70-r07', 'N2 · sin el tope de 7 días (M15)',
     [("if(d<7)return {k:'until'", "if(d<1)return {k:'until'")]),
    ('m06', 't70-r07', 'N2 · r = free, sin restar lo gastado (M18)',
     [("const {G}=proSpent(),r=free-G,", "const {G}=proSpent(),r=free,")]),
    ('m07', 't70-r07', 'N2 · st = 100 en colones (M16)',
     [("r=free-G,st=(S.cur||'₡')==='₡'?1000:1,", "r=free-G,st=(S.cur||'₡')==='₡'?100:1,")]),
    ('m08', 't70-r10', 'N6 · sin mín(debt, …) (M29)',
     [("const dA=Math.min(p.debt,Math.round(w)),", "const dA=Math.round(w),")]),
    ('m09', 't70-r10', 'N6 · sin deudas con saldo, dA = 0 (M50)',
     [("let w=0;if(p.debt>0)monthPayments()", "let w=0;if(p.debt>0&&p.live)monthPayments()")]),
    ('m10', 't70-r10', 'N6 · la parte del plan también sin deudas con saldo (M53)',
     [("w+=p.live&&!x.d.gone?(x.plan||0):(x.paidTotal||0);", "w+=!x.d.gone?(x.plan||0):(x.paidTotal||0);")]),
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
    ('m16', 't70-r10b', 'N7 · Gh = Qh + Bh (lo básico entero resta)',
     [("Gh=Qh+Math.max(0,Bh-eh),", "Gh=Qh+Bh,")]),
    ('m17', 't70-r10b', 'N9 · «Pasá» siempre con el plan (sin q1\' hasta el 15, P3 2 B)',
     [("move=Gh>0&&h===1?pl(q1p,q2):pl(q1,q2),", "move=pl(q1,q2),")]),
    ('m18', 't70-r10b', 'N10 · «no alcanza» aunque salga «Pasá» (cajitas 12 A)',
     [("short=move==null&&qh>=0&&qhp<0?-qhp:null;", "short=qh>=0&&qhp<0?-qhp:null;")]),
    ('m19', 't70-r10b', 'N7 · la de hoy cuenta desde el día de pago si es después del 1 o el 16 (no desde I)',
     [("{B:Bh,Q:Qh}=proSum(I,hoy),", "{B:Bh,Q:Qh}=proSum(I>localISO(paydays().last)?I:localISO(paydays().last),hoy),")]),
    ('m20', 't70-r08', 'N4 · la semana empieza el domingo',
     [("mo.setDate(h.getDate()-((h.getDay()+6)%7));", "mo.setDate(h.getDate()-h.getDay());")]),
    ('m21', 't70-r08', 'N4 · «Esta semana» corta en el día de pago',
     [("const a=localISO(mo),b=localISO(h),L=proList()", "const a=localISO(mo)>localISO(paydays().last)?localISO(mo):localISO(paydays().last),b=localISO(h),L=proList()")]),
    ('m22', 't70-r08', 'N4 · n cuenta también los Gustitos',
     [("n:L.filter(x=>x.k==='').length", "n:L.filter(x=>proGrp(x.k)==='q').length")]),
    ('m23', 't70-r09', 'N5 · la barra de deudas pasa de 100 %',
     [("debt=p.live?Math.min(1,monthPayments()", "debt=p.live?Math.max(0,monthPayments()")]),
    ('m24', 't70-r09', 'N5 · el ahorro sin lo del día de pago',
     [("x.amount>0&&x.date>=L)", "x.amount>0&&x.date>L)")]),
    ('m25', 't70-r09', 'N5 · con G = free la línea dice «No alcanza»',
     [("(s.G>free?{k:'short'", "(s.G>=free?{k:'short'")]),
    ('m26', 't70-r01', 'R1/R16 · un monto con decimales cuenta',
     [("Number.isInteger(x.a)&&x.a>=1&&x.a<1e12", "typeof x.a==='number'&&x.a>=1&&x.a<1e12")]),
    ('m27', 't70-r01', 'R1/R14 · cleanPro deja el g del archivo (no lo saca de k)',
     [("a:x.a,k:x.k,g:proGrp(x.k),m:String(x.m||'').slice(0,60)", "a:x.a,k:x.k,g:x.g,m:String(x.m||'').slice(0,60)")]),
    ('m28', 't70-r01', 'R1 · proAdd escribe g fijo',
     [("d:localISO(),a,k,g:proGrp(k),", "d:localISO(),a,k,g:'q',")]),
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
    ('m35', 't70-r12', 'R12 · lo gastado desde el 1 del mes, no desde el día de pago',
     [("proSum(localISO(paydays().last),localISO())", "proSum(localISO().slice(0,8)+'01',localISO())")]),
    ('m36', 't70-r14', 'R14 · cargar un ejemplo deja los gastos',
     [("po=proOn();S=demoData(k);if(po)S.pro={on:true,g:[],", "po=proOn(),g0=proList();S=demoData(k);if(po)S.pro={on:true,g:g0,")]),
    ('m37', 't70-r14', 'H8 · «Datos de ejemplo» no pregunta aunque haya gastos',
     [("if(S.demoSig===dataSig()&&!proList().length)go();", "if(S.demoSig===dataSig())go();")]),
    ('m38', 't70-r07', 'N2 · por día con el período entero, no con los días que faltan (M13)',
     [("st=(S.cur||'₡')==='₡'?1000:1,d=daysToPayday();", "st=(S.cur||'₡')==='₡'?1000:1,d=paydays().days;")]),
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
    ('m44', 't70-c01', 'N2 · la cajita sin «con lo anotado»',
     [("money(bx.n),t('pp_logged')):''):", "money(bx.n),''):''):")]),
    ('m45', 't70-c01', 'N5 · la barra del total con --ring-1',
     [("${PB?pfBar('--ring-4',PB.tot):''}", "${PB?pfBar('--ring-1',PB.tot):''}")]),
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
    ('c1m17', 't70-r07', 'N2 · d desde la hora de ahora, sin la medianoche (M17)',
     [("st=(S.cur||'₡')==='₡'?1000:1,d=daysToPayday();", "st=(S.cur||'₡')==='₡'?1000:1,d=Math.max(1,Math.round((paydays().next-today())/864e5));")]),
    ('c1m18b', 't70-r07', 'N2 · «Hasta el» al millar más cercano (M18b)',
     [("return {k:'until',n:Math.floor(r/st)*st", "return {k:'until',n:Math.round(r/st)*st")]),
    ('c1m52', 't70-r09', 'N5 · la barra de deudas con las filas también sin deudas con saldo (M52)',
     [("if(p.debt>0)debt=p.live?", "if(p.debt>0)debt=true?")]),
    ('c1m28c', 't70-r10', 'N6 · y1 = ⌈yr ÷ 2⌉ (M28c)',
     [("y1=Math.floor(p.yr/2)", "y1=Math.ceil(p.yr/2)")]),
    ('c1m41', 't70-r10b', 'N8 · la hoja de la quincena con «Pasá…» del plan (M41)',
     [("const ph=pfQPhrase(Q);openSheet(", "const ph=pfQPhrase({move:(Q.q1<0&&Q.q2>=-Q.q1?-Q.q1:Q.q2<0&&Q.q1>=-Q.q2?-Q.q2:null),short:Q.short});openSheet(")]),
    ('c1m42', 't70-r10b', '70-Q21 · «desde el 16» en la primera quincena (M42)',
     [("t(k===1?'pf_q_since_1':'pf_q_since_16')", "t(k===2?'pf_q_since_1':'pf_q_since_16')")]),
    ('m52', 't70-c04', '23 A · la frase del ✓ sigue en «Tu mes»',
     [("${pro?pfMonthExtra():''}</section>`;", "${pro?pfMonthExtra():''}<p class=hint>${t('mn_o_hint')}</p></section>`;")]),    ('c06pad', 't70-c06', '25 B · el rótulo de una palabra no baja al último renglón del otro («Spent» a 31 px)',
     [("if(d>.5&&eyeLines(e)<m)e.style.paddingTop=d+'px';", "")]),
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
